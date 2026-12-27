"""Item 20ct (28 Dec 2026): landing-pages bundle all-v2.3 = all-v2.2 + Arabic one voice (singular).

Takes dist/global-link-landing-pages-all-v2.2.zip as the base and replaces ONLY:
  - the pages in out/lp (fresh rebuild: bundle.py + cta_v2.py) whose bytes differ from v2.2,
  - contact-php-v2/contact_mail_v2.php (self-test sample text),
  - README-UPLOAD.txt and QA-REPORT.md (v2.3 section on top; the rest kept word for word).
Before writing, every differing page is checked: v2.2 text + the two allowed word replacements must equal the new page exactly; anything else stops the build.
Usage: python3 make_v23.py   (after bundle.py + cta_v2.py; writes dist/global-link-landing-pages-all-v2.3.zip)
"""
import zipfile, difflib, os, sys
D = os.path.dirname(os.path.abspath(__file__))
BASE = D + '/dist/global-link-landing-pages-all-v2.2.zip'; NEW = D + '/dist/global-link-landing-pages-all-v2.3.zip'
ALLOWED = {('مكتبكم', 'مكتبك'), ('تستخدمونه', 'تستخدمه')}   # (old word, new word)

def only_allowed(old, new):
    """True if new == old with the allowed word replacements applied (and nothing else changed)."""
    for a, b in ALLOWED: old = old.replace(a, b)
    return old == new

README_V23 = """WHAT CHANGED IN v2.3 (28 Dec 2026) - Arabic in one voice (singular "you"), text only
- All 36 Arabic pages: the form's meeting-type option «زيارة إلى مكتبكم (حسب التوفر)» -> «زيارة إلى مكتبك (حسب التوفر)»
  (label and the value sent to contact.php). The rest of each form already spoke to one person («أجب … معك»).
- clinics-ar.html FAQ answer: «… بالنظام الطبي الذي تستخدمونه» -> «… الذي تستخدمه».
- Nothing else changed: the 36 English pages, pages.csv and all 87 images are byte-identical to v2.2 (checked file by
  file). contact.php: the meeting value still contains «زيارة», so contact_mail_v2.php still marks it as an office
  visit (only its self-test sample text changed).
- ON THE SERVER: if v2.2 (or older) is live, upload the 36 *-ar.html pages (or the whole lp/ folder). Not uploaded.

"""
QA_V23 = """## v2.3 (28 Dec 2026) — Arabic in one voice (singular)

Fresh rebuild (ads-month1 lp.py, industry sets 1–6 build.py, bundle.py, cta_v2.py) diffed against all-v2.2 page by
page: **36 Arabic pages changed, only in the meeting option «مكتبكم» → «مكتبك» (label + value), clinics-ar also
«تستخدمونه» → «تستخدمه»; 36 English pages, pages.csv and 87 images byte-identical** (make_v23.py stops on any other change).
New check `python3 ../ar-voice/check_lp.py out/lp` (plural "you" in the visible Arabic text; FAQ questions in the client's
voice skipped): v2.2 = 36 pages with plural words, **v2.3 = 0**. lint.py 72 pages **0 problems**; check_request.js 72 pages
**0 problems**; check.js (1440 + 390 px, WhatsApp, form empty / OK / failing): **{CHECK}**; `php contact_mail_v2.php --preview`
self-test OK (the new visit value is still recognised as an office visit).

"""

def main(check_summary):
    zin = zipfile.ZipFile(BASE); out_lp = D + '/out/lp'; changed = []; bad = []
    for n in zin.namelist():
        if n.startswith('lp/') and n.endswith('.html'):
            new = open(out_lp + '/' + n[3:], 'rb').read(); old = zin.read(n)
            if new != old:
                if not only_allowed(old.decode(), new.decode()): bad.append((n, 'other text changed'))
                changed.append(n)
        elif n.startswith('lp/img/') and not n.endswith('/'):
            if open(out_lp + '/' + n[3:], 'rb').read() != zin.read(n): bad.append((n, 'image differs'))
    if bad: print('UNEXPECTED CHANGES:', bad); sys.exit(1)
    php = open(D + '/contact_mail_v2.php', 'rb').read()
    readme = zin.read('README-UPLOAD.txt').decode()
    head, rest = readme.split('\n', 1)
    readme = head.replace('v2.2 (built 22 Dec 2026', 'v2.3 (built 28 Dec 2026') + '\n' + rest.replace('WHAT CHANGED IN v2.2', README_V23 + 'WHAT CHANGED IN v2.2', 1)
    qa = zin.read('QA-REPORT.md').decode()
    marker = '## v2.1 '
    qa = qa.replace(marker, QA_V23.replace('{CHECK}', check_summary) + marker, 1)
    with zipfile.ZipFile(NEW, 'w', zipfile.ZIP_DEFLATED) as zo:
        for info in zin.infolist():
            n = info.filename
            if n == 'README-UPLOAD.txt': data = readme.encode()
            elif n == 'QA-REPORT.md': data = qa.encode()
            elif n == 'contact-php-v2/contact_mail_v2.php': data = php
            elif n in changed: data = open(out_lp + '/' + n[3:], 'rb').read()
            else: data = zin.read(n)
            if n in changed or n in ('README-UPLOAD.txt', 'QA-REPORT.md', 'contact-php-v2/contact_mail_v2.php'):
                info = zipfile.ZipInfo(n, date_time=(2026, 12, 28, 2, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED
            zo.writestr(info, data)
    for f, data in (('README-UPLOAD.txt', readme.encode()), ('QA-REPORT.md', qa.encode())):
        open(D + '/dist/' + f, 'wb').write(data)
    print(f'changed pages {len(changed)}; wrote {NEW} {os.path.getsize(NEW)} B')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'not run')
