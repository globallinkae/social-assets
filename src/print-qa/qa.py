#!/usr/bin/env python3
"""Print QA for the Global Link sales flyers, services overview and proposal-template book.

Checks every page of every PDF:
  - page size A4 (210 x 297 mm, 1 mm tolerance)
  - all fonts embedded; Type 3 fonts reported (print-shop risk)
  - text: banned terms (Al Falaj, Urdu-only letters, the wrong Arabic brand spelling, Rs prices),
    AED amounts (flyers: only 2,500 allowed), legal name, phone + website on flyer pages
  - Arabic pages: share of Arabic letters, Latin words left over (brand / product names allowed)
  - QR codes: decoded with zbar; must open wa.me/971505242292 with a pre-filled text in the page language;
    module size at print size (fail < 0.3 mm, warn < 0.4 mm)
  - images: effective print resolution at placed size (warn < 150 ppi, fail < 100 ppi)
  - link annotations: http(s) / wa.me / tel / mailto only
  - proposal book: every list price in price-list.csv appears in the book; [price] placeholders counted

Usage: python3 qa.py <pdf> [<pdf> ...]  ->  out/report.json + out/pages.csv + prints a summary
Needs: pip install pymupdf pyzbar pillow ; apt libzbar0
"""
import sys, os, re, io, json, csv, urllib.parse, subprocess
import fitz
from PIL import Image
from pyzbar.pyzbar import decode

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('OUT', D + '/out'); os.makedirs(OUT, exist_ok=True)
WA = '971505242292'
A4 = (595.28, 841.89)
AR = re.compile(r'[؀-ۿ]')
URDU = re.compile(r'[ٹڈڑںھہےۓ]')  # ٹ ڈ ڑ ں ھ ہ ے ۓ
BANNED = [(re.compile(r'civic\s*cent', re.I), 'old client name (Al Ain Community Center)'), (re.compile(r'al[\s-]*falaj', re.I), 'Al Falaj'), (re.compile('فلج'), 'Falaj (AR)'),
          (re.compile('غلوبال'), 'wrong AR brand spelling غلوبال'), (re.compile(r'\bRs\.?\s?\d|\bPKR\b|\bINR\b'), 'Rs/PKR/INR price'),
          (re.compile(r'Technology Solutions', re.I), 'new legal name (not applied yet)'),
          (re.compile(r'lorem|ipsum|TODO|FIXME|\{\{?\s*\w+\s*\}?\}', re.I), 'placeholder text')]
# Latin words allowed on Arabic pages (brands, products, standards, units)
ALLOWED_LATIN = set('''global link ae www com wa me whatsapp iso uec cka connect eastwinds lumitech al ain civic community center centre
llc aed wps pdf excel ai qms ims vat pin qr gps nfc it api sms ksa uk usa uae seo m365 ios android app store google play
linkedin instagram tiktok facebook claude dsr ncr hr pro gl international abu dhabi'''.split())
AED = re.compile(r'(?:AED|د\.إ|درهم)\s?([\d][\d,\.]*)|([\d][\d,\.]*)\s?(?:AED|درهم)')

def page_lang(text):
    letters = re.findall(r'[A-Za-z؀-ۿ]', text)
    if not letters: return 'none', 0
    ar = sum(1 for c in letters if AR.match(c)) / len(letters)
    return ('ar' if ar > 0.5 else 'en'), round(ar, 2)

def qr_codes(page, dpi=200):
    """-> [(data, module size in mm)]; module size = symbol width / modules (re-encoded with the same data)"""
    import qrcode
    pix = page.get_pixmap(dpi=dpi)
    img = Image.open(io.BytesIO(pix.tobytes('png'))).convert('L')
    out = []
    for d in decode(img):
        data = d.data.decode('utf-8', 'replace')
        q = qrcode.QRCode(border=0); q.add_data(data); q.make(fit=True)
        out.append((data, round(d.rect.width / dpi * 25.4 / q.modules_count, 2)))
    return out

def check_qr(url, lang):
    probs = []
    u = urllib.parse.urlparse(url)
    if u.netloc != 'wa.me' or u.path.strip('/') != WA: probs.append(f'QR does not open WhatsApp {WA}: {url[:60]}')
    t = urllib.parse.parse_qs(u.query).get('text', [''])[0]
    if not t: probs.append('QR has no pre-filled text')
    elif lang == 'ar' and not AR.search(t): probs.append('QR text is English on an Arabic page')
    elif lang == 'en' and AR.search(t): probs.append('QR text is Arabic on an English page')
    return probs, t

def image_ppi(doc, page):
    res = []
    for info in page.get_image_info(xrefs=True):
        # xref 0 = inline images Chromium/Skia writes for CSS gradients and shadows (always 72 ppi, smooth, not photos)
        if info['xref'] == 0: continue
        w, h = info['width'], info['height']; b = fitz.Rect(info['bbox'])
        vis = b & page.rect
        if vis.is_empty or b.width < 20 or b.height < 20: continue
        ppi = min(w / (b.width / 72), h / (b.height / 72))
        res.append((round(ppi), int(b.width / 72 * 25.4), int(b.height / 72 * 25.4), w, h))
    return res

def run(paths):
    report, rows = {}, []
    price_csv = os.path.join(D, '../proposal-templates/dist/price-list.csv')
    for p in paths:
        name = os.path.basename(p); doc = fitz.open(p)
        kind = 'proposals' if 'Proposal' in name else ('overview' if 'Overview' in name else 'flyer')
        fails, warns = [], []
        # fonts
        fonts = {}  # from poppler pdffonts: name -> (embedded, type)
        for ln in subprocess.run(['pdffonts', p], capture_output=True, text=True).stdout.splitlines()[2:]:
            m = re.match(r'(\S+)\s+(Type 3|CID TrueType|TrueType|Type 1C?|CID Type 0C?)\s+\S+\s+(yes|no)', ln)
            if m: fonts[m.group(1)] = (m.group(3), m.group(2))
        t3 = sorted({n.split('+')[-1] for n, (e, t) in fonts.items() if t == 'Type 3'})
        nonemb = sorted({n for n, (e, t) in fonts.items() if e == 'no'})
        if nonemb: fails.append(f'fonts not embedded: {nonemb}')
        if t3: warns.append(f'Type 3 fonts (text drawn as glyph procedures; fine on screen, some print RIPs render them soft): {t3}')
        alltext = ''
        for i, pg in enumerate(doc):
            pf, pw = [], []
            w, h = pg.rect.width, pg.rect.height
            if abs(w - A4[0]) > 3 or abs(h - A4[1]) > 3: pf.append(f'not A4: {w/72*25.4:.0f}x{h/72*25.4:.0f} mm')
            text = pg.get_text(); alltext += text + '\n'
            lang, arshare = page_lang(text)
            for rx, label in BANNED:
                m = rx.search(text)
                if m and not (label == 'placeholder text' and kind == 'proposals'):
                    pf.append(f'{label}: "{m.group(0)}"')
            if URDU.search(text): pf.append(f'Urdu-only letter: {URDU.search(text).group(0)}')
            amounts = sorted({(a or b).rstrip('.,') for a, b in AED.findall(text)})
            contact_page = kind == 'flyer' or (kind == 'overview' and i == len(doc) - 1)
            if kind != 'proposals':
                bad = [a for a in amounts if a.replace(',', '') not in ('2500',)]
                if bad: pf.append(f'AED amounts other than 2,500: {bad}')
                if 'Global Link International LLC' not in text and 'جلوبال لينك' not in text:
                    pf.append('legal name / brand line missing')
                flat = re.sub(r'\s', '', text)
                if contact_page and '+971505242292' not in flat and '971505242292' not in flat and '٩٧١' not in flat:
                    pf.append('WhatsApp number missing')
                if 'global-link.ae' not in text: pf.append('website missing')
            if lang == 'ar':
                latin = [x for x in re.findall(r'[A-Za-z][A-Za-z\-]+', text) if x.lower() not in ALLOWED_LATIN and not x.isupper()]
                if len(latin) > 6: pw.append(f'{len(latin)} Latin words on an Arabic page: {sorted(set(latin))[:12]}')
            qrs = qr_codes(pg) if kind != 'proposals' else []
            qtexts = []
            if contact_page and not qrs: pf.append('no readable QR code')
            for q, mod in qrs:
                pr, t = check_qr(q, lang); pf += pr; qtexts.append(f'{t} [{mod} mm]')
                if mod < 0.3: pf.append(f'QR modules {mod} mm (< 0.3 mm: too dense to scan reliably in print)')
                elif mod < 0.4: pw.append(f'QR modules {mod} mm (< 0.4 mm: shorten the pre-filled text)')
            for l in pg.get_links():
                uri = l.get('uri') or ''
                if uri and not re.match(r'^(https?://|tel:|mailto:)', uri): pf.append(f'odd link: {uri[:60]}')
            imgs = image_ppi(doc, pg)
            for ppi, wmm, hmm, pw_, ph_ in imgs:
                if ppi < 100: pf.append(f'image {pw_}x{ph_} px placed at {wmm}x{hmm} mm = {ppi} ppi (< 100)')
                elif ppi < 150: pw.append(f'image {pw_}x{ph_} px placed at {wmm}x{hmm} mm = {ppi} ppi (< 150)')
            rows.append(dict(file=name, page=i + 1, lang=lang, arabic_share=arshare, images=len(imgs),
                             min_ppi=min([x[0] for x in imgs], default=''), qr=' | '.join(qtexts),
                             aed=' '.join(amounts), problems=' ; '.join(pf), warnings=' ; '.join(pw)))
            fails += [f'p{i+1}: {x}' for x in pf]; warns += [f'p{i+1}: {x}' for x in pw]
        if kind == 'proposals' and os.path.exists(price_csv):
            flat = alltext.replace(' ', ' ')
            with open(price_csv, encoding='utf-8-sig') as fh:
                for r in csv.DictReader(fh):
                    lp = r['list_price_aed']
                    if lp and lp != '0':
                        s = f'{int(lp):,}'
                        if s not in flat: fails.append(f'price list {r["code"]} {s} not found in the book')
            n = flat.count('[price]'); warns.append(f'{n} [price] placeholders still open (expected: prices Abrar has to set)')
        report[name] = dict(pages=len(doc), kind=kind, fonts=sorted(n.split('+')[-1] for n in fonts), fails=fails, warnings=warns)
    with open(OUT + '/report.json', 'w') as fh: json.dump(report, fh, indent=1, ensure_ascii=False)
    with open(OUT + '/pages.csv', 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    nf = sum(len(v['fails']) for v in report.values()); nw = sum(len(v['warnings']) for v in report.values())
    for k, v in report.items():
        print(f"{k}: {v['pages']} p, {len(v['fails'])} problems, {len(v['warnings'])} warnings")
        for x in v['fails']: print('   FAIL', x)
        for x in v['warnings']: print('   warn', x)
    print(f'TOTAL: {len(report)} PDFs, {len(rows)} pages, {nf} problems, {nw} warnings')
    return nf

if __name__ == '__main__':
    sys.exit(1 if run(sys.argv[1:]) else 0)
