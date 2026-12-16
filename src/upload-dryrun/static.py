#!/usr/bin/env python3
"""Upload dry run, static part (16 Dec 2026).

Unpacks the two upload zips exactly as their README-UPLOAD.txt says and checks, without a browser:
  landing pages  -> <root>/site/lp/           (README: "upload the CONTENTS of lp/ into public_html/lp/")
  website demos  -> <root>/demo/websites/     (README: "CONTENTS of website-demos/ into .../websites/")
Checks: zip layout and junk files, file names safe for a case-sensitive Linux server, every local
reference resolves inside the uploaded folder, root-relative references (they depend on the live site),
absolute global-link.ae URLs (canonical / hreflang / og:image) map to a file in the bundle,
pages.csv and the README "type" list agree with the pages, demo pages all carry noindex.
Usage: python3 static.py <landing-zip> <demos-zip> <root>  -> <root>/static.json
"""
import csv, html.parser, io, json, os, re, shutil, sys, zipfile
from urllib.parse import urlparse, unquote

LPZ, WDZ, ROOT = sys.argv[1:4]
P, W, INFO = [], [], {}  # problems, warnings, facts

def unpack(zp, prefix, dest):
    z = zipfile.ZipFile(zp)
    names = z.namelist()
    junk = [n for n in names if re.search(r'(^|/)(\.DS_Store|__MACOSX|Thumbs\.db|\.git|__pycache__)|\.py$|~$', n)]
    if junk: P.append(f'{os.path.basename(zp)}: junk files {junk[:5]}')
    top = sorted({n.split('/')[0] for n in names})
    INFO[os.path.basename(zp)] = {'files': len(names), 'top': top}
    if prefix + '/' not in [n[:len(prefix) + 1] for n in names]:
        P.append(f'{os.path.basename(zp)}: no {prefix}/ folder at the top (README upload step would not match)')
    bad = [n for n in names if re.search(r'[^A-Za-z0-9._/\-]', n)]
    if bad: P.append(f'{os.path.basename(zp)}: file names with spaces/special characters {bad[:5]}')
    low = {}
    for n in names:
        low.setdefault(n.lower(), []).append(n)
    clash = [v for v in low.values() if len(v) > 1]
    if clash: P.append(f'{os.path.basename(zp)}: names differing only by case {clash[:3]}')
    if os.path.exists(dest): shutil.rmtree(dest)
    os.makedirs(dest)
    for n in names:
        if n.startswith(prefix + '/') and not n.endswith('/'):
            out = os.path.join(dest, n[len(prefix) + 1:])
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, 'wb') as fh: fh.write(z.read(n))
    return z

class Refs(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.meta = {}; self.links = []
    def handle_starttag(self, tag, a):
        a = dict(a)
        for k in ('href', 'src', 'action', 'poster'):
            if a.get(k): self.refs.append((tag, k, a[k]))
        if a.get('srcset'):
            for part in a['srcset'].split(','):
                if part.strip(): self.refs.append((tag, 'srcset', part.strip().split()[0]))
        if tag == 'meta':
            key = a.get('name') or a.get('property')
            if key: self.meta[key] = a.get('content', '')
        if tag == 'link' and a.get('rel') in ('canonical', 'alternate'):
            self.links.append((a.get('rel'), a.get('hreflang', ''), a.get('href', '')))

def scan(base, site_prefix, site_host):
    """base = local folder that will be <site_prefix> on the server."""
    pages, rootrel, external = {}, {}, set()
    for dp, _, fs in os.walk(base):
        for f in fs:
            fp = os.path.join(dp, f); rel = os.path.relpath(fp, base).replace(os.sep, '/')
            if f.endswith('.css'):
                for u in re.findall(r'url\(\s*[\'"]?([^\'")]+)', open(fp, encoding='utf-8', errors='replace').read()):
                    check_ref(base, rel, u, site_prefix, site_host, rootrel, external)
            if not f.endswith('.html'): continue
            s = open(fp, encoding='utf-8').read(); r = Refs(); r.feed(s)
            pages[rel] = r
            for tag, k, u in r.refs:
                check_ref(base, rel, u, site_prefix, site_host, rootrel, external)
            for m in re.findall(r"fetch\('([^']+)'", s):
                check_ref(base, rel, m, site_prefix, site_host, rootrel, external)
    return pages, rootrel, external

def check_ref(base, rel, u, site_prefix, site_host, rootrel, external):
    u = u.strip()
    if not u or u.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'data:')): return
    pu = urlparse(u)
    if pu.scheme in ('http', 'https'):
        if pu.netloc == site_host and pu.path.startswith(site_prefix):
            target = pu.path[len(site_prefix):]
            if not os.path.isfile(os.path.join(base, unquote(target))):
                P.append(f'{rel}: absolute URL {u} has no file in the bundle')
        else:
            external.add(pu.netloc)
        return
    if u.startswith('//'): external.add(pu.netloc); return
    path = unquote(pu.path)
    if path.startswith('/'):
        if path.startswith(site_prefix):
            if not os.path.isfile(os.path.join(base, path[len(site_prefix):])):
                P.append(f'{rel}: {u} not in the bundle')
        else:
            rootrel.setdefault(path, set()).add(rel)
        return
    if not path: return
    tgt = os.path.normpath(os.path.join(base, os.path.dirname(rel), path))
    if os.path.isdir(tgt): tgt = os.path.join(tgt, 'index.html')
    if not tgt.startswith(os.path.abspath(base)) and not tgt.startswith(base):
        P.append(f'{rel}: {u} points outside the uploaded folder')
    elif not os.path.isfile(tgt):
        P.append(f'{rel}: {u} -> missing file')

# ---------- landing pages ----------
site = os.path.join(ROOT, 'site'); lp = os.path.join(site, 'lp')
z = unpack(LPZ, 'lp', lp)
readme = z.read('README-UPLOAD.txt').decode('utf-8')
pcsv = list(csv.DictReader(io.StringIO(z.read('pages.csv').decode('utf-8'))))
pages, rootrel, ext = scan(lp, '/lp/', 'global-link.ae')
html_pages = sorted(p for p in pages)
INFO['lp_pages'] = len(html_pages)
INFO['lp_images'] = len(os.listdir(os.path.join(lp, 'img')))
INFO['lp_root_relative'] = {k: len(v) for k, v in sorted(rootrel.items())}
INFO['lp_external_hosts'] = sorted(ext)
m = re.search(r'it must accept ALL of these:\s*\n\s*(.+)', readme)
readme_types = [t.strip() for t in m.group(1).split(',')] if m else []
if not readme_types: P.append('README-UPLOAD.txt: type list not found')
page_types = {}
for f in html_pages:
    s = open(os.path.join(lp, f), encoding='utf-8').read()
    t = re.search(r'name="type" value="([^"]+)"', s)
    page_types[f] = t.group(1) if t else None
    if not t: P.append(f'lp/{f}: no hidden type field')
    pv = re.search(r'var P="([^"]+)"', s)
    if pv and pv.group(1) + ('-ar' if f.endswith('-ar.html') else '') + '.html' != f and pv.group(1) + '.html' != f.replace('-ar.html', '.html'):
        P.append(f'lp/{f}: script page id {pv.group(1)} does not match the file name')
    meta = pages[f].meta
    if 'noindex' in meta.get('robots', ''): P.append(f'lp/{f}: landing page is noindex')
    canon = [h for r, l, h in pages[f].links if r == 'canonical']
    if canon != [f'https://global-link.ae/lp/{f}']: P.append(f'lp/{f}: canonical {canon}')
    alts = {l: h for r, l, h in pages[f].links if r == 'alternate'}
    en = f.replace('-ar.html', '.html'); ar = en.replace('.html', '-ar.html')
    if alts.get('en') != f'https://global-link.ae/lp/{en}' or alts.get('ar') != f'https://global-link.ae/lp/{ar}':
        P.append(f'lp/{f}: hreflang {alts}')
missing_in_readme = sorted({t for t in page_types.values() if t} - set(readme_types))
unused_in_readme = sorted(set(readme_types) - set(page_types.values()))
if missing_in_readme: P.append(f'type values sent by pages but not in README list: {missing_in_readme}')
if unused_in_readme: W.append(f'README lists type values no page sends: {unused_in_readme}')
csv_pages = {r['page']: r for r in pcsv}
if set(csv_pages) != set(html_pages): P.append(f'pages.csv vs zip differ: {sorted(set(csv_pages) ^ set(html_pages))[:6]}')
for f, r in csv_pages.items():
    if f in page_types and r['form_type'] != page_types[f]:
        P.append(f'pages.csv form_type {r["form_type"]} != page {page_types[f]} ({f})')
INFO['readme_types'] = len(readme_types)
INFO['page_types'] = page_types
# images in img/ nobody uses
used = set()
for f in html_pages:
    used |= set(re.findall(r'img/([A-Za-z0-9._-]+)', open(os.path.join(lp, f), encoding='utf-8').read()))
unused = sorted(set(os.listdir(os.path.join(lp, 'img'))) - used)
if unused: W.append(f'lp/img files no page uses: {unused}')

# ---------- website demos ----------
demo = os.path.join(ROOT, 'demo'); wd = os.path.join(demo, 'websites')
unpack(WDZ, 'website-demos', wd)
dpages, drootrel, dext = scan(wd, '/websites/', 'demo.global-link.ae')
INFO['demo_pages'] = len(dpages)
INFO['demo_root_relative'] = {k: sorted(v)[:3] for k, v in drootrel.items()}
INFO['demo_external_hosts'] = sorted(dext)
for k in drootrel: P.append(f'website demos: root-relative link {k} would break inside /websites/ (used on {len(drootrel[k])} pages)')
for f, r in dpages.items():
    if 'noindex' not in r.meta.get('robots', ''): P.append(f'websites/{f}: missing noindex')
# folder size per README note (Abrar uploads through cPanel File Manager: the zip itself)
INFO['zip_bytes'] = {os.path.basename(LPZ): os.path.getsize(LPZ), os.path.basename(WDZ): os.path.getsize(WDZ)}

open(os.path.join(ROOT, 'types.txt'), 'w').write(','.join(readme_types))
json.dump({'problems': P, 'warnings': W, 'info': INFO}, open(os.path.join(ROOT, 'static.json'), 'w'), indent=1, ensure_ascii=False)
print(f'static: {len(P)} problems, {len(W)} warnings; lp pages {INFO["lp_pages"]}, demo pages {INFO["demo_pages"]}')
for x in P[:30]: print(' P', x)
for x in W: print(' W', x)
print(' root-relative (lp):', INFO['lp_root_relative'])
print(' external (lp):', INFO['lp_external_hosts'], '(demo):', INFO['demo_external_hosts'])
