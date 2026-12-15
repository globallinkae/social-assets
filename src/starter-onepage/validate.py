#!/usr/bin/env python3
"""Global Link · starter one-page kit v1.8 — client file check (phase 2 item 20w, 15 Dec 2026).

Catches the mistakes that would otherwise go live on a client site: template placeholders left in
(phone +971 2 000 0000, "Company name", clientdomain.ae, the "(optional) replace…" override example),
a WhatsApp number in local format (05… → wa.me link that opens nothing), a PHP form with no email,
a GA4 ID that is not G-…, unknown override keys (silently ignored before), wrong list lengths
(3 facts, 6 services, 3 points), unknown icons, missing photo / logo files, fewer than 4 gallery photos.

  python3 validate.py clients/<slug>.json [...]     -> problems + warnings, exit 1 if any problem
  python3 build.py --check clients/<slug>.json      -> same
build.py runs the same check before every build; a real client file (sample: false) with problems is
NOT built (set FORCE=1 to build anyway, e.g. for a rough internal preview).
"""
import os, re, sys, json
from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from presets import PRESETS
from themes import THEMES

LIST_LEN = {'facts': 3, 'points': 3, 'services': 6}
PLACEHOLDER = re.compile(r'000 ?0000|X{3,}|clientdomain|yourcompany|client-slug|^\(optional\)|^Company name$|^اسم الشركة$|^Area$|^المنطقة$'
                         r'|^Office / building|^المكتب / المبنى|^Company name, Area', re.I)


def norm_domain(d):
    """'https://www.Client.ae/ar.html' -> 'www.client.ae' (scheme, path and trailing dot removed)."""
    d = (d or '').strip().lower()
    d = re.sub(r'^[a-z]+://', '', d).split('/')[0].split('?')[0].rstrip('.')
    return d


def norm_wa(s):
    """WhatsApp number -> digits with country code. '+971 50 123 4567', '00971501234567' -> '971501234567';
    '050 123 4567' (UAE local) -> '971501234567' (returned with a note)."""
    d = re.sub(r'\D', '', s or '')
    note = ''
    if d.startswith('00'): d = d[2:]
    if re.fullmatch(r'05\d{8}', d): d, note = '971' + d[1:], 'local 05… number turned into 9715…'
    return d, note


def img_src():
    for p in (os.environ.get('IMG_SRC'), os.path.join(D, 'img'), os.path.join(D, '..', 'website-demos', 'img')):
        if p and os.path.isdir(p): return p
    return os.path.join(D, 'img')


def check(cfg, cfg_path=''):
    """Return (problems, warnings) for a client config dict."""
    P_, W = [], []
    sample = bool(cfg.get('sample'))
    ph_bad = (lambda v: False) if sample else (lambda v: isinstance(v, str) and bool(PLACEHOLDER.search(v.strip())))
    pr = cfg.get('preset')
    if pr not in PRESETS:
        return [f'preset "{pr}" unknown — use one of: {", ".join(PRESETS)}'], W
    P = PRESETS[pr]
    th = cfg.get('theme') or P['theme']
    if th not in THEMES: P_.append(f'theme "{th}" unknown — use one of: {", ".join(THEMES)} (or leave empty for the preset default "{P["theme"]}")')
    slug = cfg.get('slug', '')
    if slug and not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug): P_.append(f'slug "{slug}" — use lower-case letters, digits and hyphens only')
    if ph_bad(slug): P_.append('slug is still "client-slug"')
    # names and text fields
    for k in ('company', 'area', 'city'):
        v = cfg.get(k)
        if not v: P_.append(f'{k} is empty'); continue
        for lang in ('en', 'ar'):
            t = v.get(lang, '') if isinstance(v, dict) else v
            if not t.strip(): P_.append(f'{k}.{lang} is empty')
            elif ph_bad(t): P_.append(f'{k}.{lang} still has the template text "{t}"')
            if lang == 'ar' and t and isinstance(v, dict) and not re.search('[؀-ۿ]', t): W.append(f'{k}.ar has no Arabic letters ("{t}") — fine for a Latin brand name, otherwise add the Arabic')
    for k in ('address', 'hours'):
        v = cfg.get(k)
        for lang in ('en', 'ar'):
            t = (v.get(lang, '') if isinstance(v, dict) else (v or ''))
            if ph_bad(t): P_.append(f'{k}.{lang} still has the template text')
        if not v: W.append(f'{k} is empty — the contact block will not show it')
    if not sample and isinstance(cfg.get('hours'), dict) and cfg['hours'].get('en', '').startswith('Saturday – Thursday, 8:00 am – 8:00 pm'):
        W.append('hours are the template default (Sat–Thu 8 am–8 pm) — confirm with the client')
    # contact details
    phone = cfg.get('phone', '')
    if ph_bad(phone): P_.append(f'phone is still the placeholder "{phone}"')
    elif phone and len(re.sub(r'\D', '', phone)) < 7: P_.append(f'phone "{phone}" has fewer than 7 digits')
    if phone and not phone.strip().startswith('+') and not sample: W.append(f'phone "{phone}" has no +971 country code — the tel: link works only inside the UAE')
    wa_raw = cfg.get('whatsapp', '')
    wa, note = norm_wa(wa_raw)
    if not wa_raw: P_.append('whatsapp is empty — the WhatsApp buttons and the default contact form need it')
    elif ph_bad(wa_raw): P_.append(f'whatsapp is still the placeholder "{wa_raw}"')
    elif wa.startswith('0'): P_.append(f'whatsapp "{wa_raw}" is in local format — write it with the country code, e.g. 9715XXXXXXXX')
    elif not 10 <= len(wa) <= 15: P_.append(f'whatsapp "{wa_raw}" → {len(wa)} digits; expected 10–15 with the country code')
    elif note: W.append(f'whatsapp: {note} (built as {wa})')
    email = cfg.get('email', '')
    if email and not re.fullmatch(r"[^@\s'\"<>]+@[^@\s'\"<>]+\.[a-z]{2,}", email, re.I): P_.append(f'email "{email}" is not a valid address')
    elif ph_bad(email): P_.append(f'email is still the placeholder "{email}"')
    form = cfg.get('form', 'whatsapp') or 'whatsapp'
    if form not in ('whatsapp', 'php'): P_.append(f'form "{form}" — use "whatsapp" or "php"')
    if form == 'php' and not email: P_.append('form is "php" but email is empty — send.php would have nowhere to send')
    dom_raw = cfg.get('domain', '') or ''
    dom = norm_domain(dom_raw)
    if ph_bad(dom): P_.append(f'domain is still the placeholder "{dom_raw}"')
    elif dom and not re.fullmatch(r'([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}', dom): P_.append(f'domain "{dom_raw}" is not a domain name')
    elif dom_raw.strip() and dom != dom_raw.strip(): W.append(f'domain "{dom_raw}" will be used as "{dom}"')
    if not dom and not sample: W.append('domain is empty — no canonical / hreflang links and no sitemap.xml')
    mq = cfg.get('map_query', '')
    if ph_bad(mq): P_.append(f'map_query is still the template text "{mq}"')
    ga = (cfg.get('ga4') or '').strip()
    if ga and not re.fullmatch(r'G-[A-Z0-9]{6,12}', ga): P_.append(f'ga4 "{ga}" — a GA4 measurement ID looks like G-XXXXXXXXXX')
    for k, v in (cfg.get('social') or {}).items():
        if k not in ('instagram', 'facebook', 'tiktok', 'linkedin'): P_.append(f'social.{k} unknown — use instagram, facebook, tiktok, linkedin')
        elif v and not re.match(r'https://', v): P_.append(f'social.{k} "{v}" — give the full https:// link')
    if not isinstance(cfg.get('credit', True), bool): P_.append('credit must be true or false')
    for k, v in (cfg.get('colors') or {}).items():
        if k not in THEMES['clean']['colors']: P_.append(f'colors.{k} unknown — keys: {", ".join(THEMES["clean"]["colors"])}')
        elif not re.fullmatch(r'#[0-9a-fA-F]{6}|#[0-9a-fA-F]{3}', str(v)): P_.append(f'colors.{k} "{v}" — use a hex colour like #12355b')
    # photos and logo
    src = img_src()
    ph = cfg.get('photos') or {}
    for k in ph:
        if k not in ('hero', 'about', 'gallery'): P_.append(f'photos.{k} unknown — keys: hero, about, gallery')
    names = [ph.get('hero'), ph.get('about')] + list(ph.get('gallery') or [])
    for n in [x for x in names if x]:
        f = os.path.join(src, n)
        if not os.path.exists(f): P_.append(f'photo "{n}" not found in {os.path.relpath(src, D)}/'); continue
        try:
            w = Image.open(f).width
            if n == ph.get('hero') and w < 1600: W.append(f'hero photo "{n}" is {w} px wide — 1600 px or more looks sharp on large screens')
        except Exception: P_.append(f'photo "{n}" cannot be opened as an image')
    g = ph.get('gallery')
    if g and len(g) < 4: W.append(f'gallery has {len(g)} photo(s) — the rest are taken from the preset (4 are shown)')
    if g and len(g) > 4: W.append(f'gallery has {len(g)} photos — only the first 4 are shown')
    if cfg.get('logo'):
        lp = cfg['logo'] if os.path.isabs(cfg['logo']) else os.path.join(os.path.dirname(os.path.abspath(cfg_path or D + '/x')), cfg['logo'])
        if not os.path.exists(lp): P_.append(f'logo "{cfg["logo"]}" not found (path is relative to the client file)')
        else:
            if not lp.lower().endswith(('.png', '.svg', '.jpg', '.jpeg', '.webp')): P_.append(f'logo "{cfg["logo"]}" — use PNG, SVG, JPG or WebP')
            if os.path.getsize(lp) > 300_000: W.append(f'logo is {os.path.getsize(lp)//1000} KB — shrink it (under ~100 KB) so the header loads fast')
            if re.search(r'[^\w.\-]', os.path.basename(lp)): W.append(f'logo file name "{os.path.basename(lp)}" has spaces or special characters — it is renamed in the build')
    # overrides
    ov = cfg.get('overrides') or {}
    for lang, d in ov.items():
        if lang.startswith('_'): continue
        if lang not in ('en', 'ar'): P_.append(f'overrides.{lang} — only "en" and "ar"'); continue
        for k, v in (d or {}).items():
            if k.startswith('_'): continue
            if k not in P['en']: P_.append(f'overrides.{lang}.{k} unknown — keys: {", ".join(P["en"])}'); continue
            ref = P['en'][k]
            if isinstance(ref, str):
                if not isinstance(v, str) or not v.strip(): P_.append(f'overrides.{lang}.{k} must be non-empty text')
                elif PLACEHOLDER.search(v.strip()): P_.append(f'overrides.{lang}.{k} still has the template example "{v[:40]}…" — delete it or write the real text')
            else:
                if not isinstance(v, list) or not v: P_.append(f'overrides.{lang}.{k} must be a list'); continue
                if k in LIST_LEN and len(v) != LIST_LEN[k]: P_.append(f'overrides.{lang}.{k} has {len(v)} items — the layout needs exactly {LIST_LEN[k]}')
                if k == 'services':
                    from build import ICONS
                    for n, s in enumerate(v):
                        if not (isinstance(s, (list, tuple)) and len(s) == 3): P_.append(f'overrides.{lang}.services[{n}] must be [icon, title, text]'); continue
                        if s[0] not in ICONS: P_.append(f'overrides.{lang}.services[{n}] icon "{s[0]}" unknown')
            if lang == 'ar' and isinstance(v, str) and v.strip() and not re.search('[؀-ۿ]', v): W.append(f'overrides.ar.{k} has no Arabic letters')
        other = 'ar' if lang == 'en' else 'en'
        miss = [k for k in (d or {}) if not k.startswith('_') and k in P['en'] and k not in (ov.get(other) or {})]
        if miss and lang in ('en', 'ar'): W.append(f'overrides.{lang} changes {", ".join(miss)} but overrides.{other} does not — the two languages will say different things')
    if not sample:
        W.append('reminder: read the preset text with the client — no invented reviews, awards, years or numbers (DELIVERY-CHECKLIST step 3)')
    return P_, W


def check_file(path):
    cfg = json.load(open(path, encoding='utf-8'))
    return check(cfg, path)


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        pr, wr = check_file(p)
        print(f'{p}: {len(pr)} problem(s), {len(wr)} warning(s)')
        for x in pr: print('  PROBLEM  ' + x)
        for x in wr: print('  warning  ' + x)
        bad += bool(pr)
    sys.exit(1 if bad else 0)
