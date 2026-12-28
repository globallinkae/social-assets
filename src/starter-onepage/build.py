#!/usr/bin/env python3
"""Global Link · Starter one-page website kit v1.0 (phase 2 item 19, 11 Dec 2026)

One client file (JSON) -> a finished bilingual one-page website (index.html EN + ar.html AR),
self-hosted fonts, resized photos, favicon, SEO + LocalBusiness schema, WhatsApp button,
contact form (WhatsApp or PHP mail), robots.txt / sitemap.xml, and an upload zip.

  python3 build.py clients/acme.json          -> out/<slug>/ + dist/<slug>-website.zip
  python3 build.py --samples                  -> the sample sites + gallery out/index.html
  python3 build.py --kit                      -> dist/global-link-starter-onepage-kit-v<VERSION>.zip
  python3 build.py --check clients/acme.json  -> v1.8: only check the client file (placeholders, WhatsApp format, overrides, photos)
  python3 build.py --samples-zip              -> dist/global-link-starter-onepage-samples-v<VERSION>.zip (needs out/shots from check.js)

Nothing here uploads anything. Upload the client zip to the client's hosting only after the client approves.
"""
import os, re, sys, json, shutil, zipfile, html as H, urllib.parse, datetime
from PIL import Image
from presets import PRESETS, ORDER
from themes import THEMES
from validate import check as check_client, norm_domain, norm_wa  # v1.8

D = os.path.dirname(os.path.abspath(__file__))
OUT, DIST = D + '/out', D + '/dist'
def _first(*ps): return next((p for p in ps if os.path.isdir(p)), ps[-1])
# kit zip ships img/ and fonts/ next to build.py; in the GitHub repo they are shared with src/website-demos/
IMG_SRC = os.environ.get('IMG_SRC') or _first(D + '/img', os.path.join(D, '..', 'website-demos', 'img'))
FONT_SRC = os.environ.get('FONT_SRC') or _first(D + '/fonts', os.path.join(D, '..', 'website-demos', 'fonts'))
VERSION = '1.13'
e = H.escape

UI = {
 'en': dict(dir='ltr', lang='en', other='العربية', nav=[('services', 'Services'), ('about', 'About'), ('gallery', 'Gallery'), ('contact', 'Contact')],
   call='Call', wa='WhatsApp', email='Email', addr='Address', hours='Opening hours', form_h='Send us a message',
   f_name='Your name', f_phone='Mobile number', f_topic='Subject', f_msg='Message', f_send_wa='Send on WhatsApp', f_send='Send message',
   f_note_wa='Your message opens in WhatsApp, ready to send.', f_ok='Thank you — we will get back to you shortly.', f_err='Sorry, the message could not be sent. Please WhatsApp or call us.', f_bad='Please add your name and a valid mobile number.', brand='Global Link',
   map_ph='Map', rights='All rights reserved.', credit='Website by', sample='Sample website · fictional company · AI-generated photos',
   menu='Menu', chat='Chat on WhatsApp', follow='Follow us', top='Back to top'),
 'ar': dict(dir='rtl', lang='ar', other='English', nav=[('services', 'الخدمات'), ('about', 'من نحن'), ('gallery', 'الصور'), ('contact', 'تواصل معنا')],
   call='اتصل', wa='واتساب', email='البريد الإلكتروني', addr='العنوان', hours='أوقات العمل', form_h='أرسل لنا رسالة',
   f_name='الاسم', f_phone='رقم الهاتف المتحرك', f_topic='الموضوع', f_msg='الرسالة', f_send_wa='أرسل عبر واتساب', f_send='أرسل الرسالة',
   f_note_wa='تُفتح رسالتك في واتساب جاهزة للإرسال.', f_ok='شكراً لك، سنتواصل معك قريباً.', f_err='عذراً، تعذّر إرسال الرسالة. تواصل معنا عبر واتساب أو الهاتف.', f_bad='يرجى كتابة الاسم ورقم هاتف متحرك صحيح.', brand='جلوبال لينك',
   map_ph='الخريطة', rights='جميع الحقوق محفوظة.', credit='تصميم الموقع:', sample='موقع نموذجي · شركة افتراضية · صور مُولَّدة بالذكاء الاصطناعي',
   menu='القائمة', chat='تحدّث معنا عبر واتساب', follow='تابعنا', top='إلى الأعلى'),
}
SCHEMA_TYPE = dict(nursery='ChildCare', clinic='MedicalClinic', cleaning='HomeAndConstructionBusiness', contracting='GeneralContractor',
                   restaurant='Restaurant', salon='BeautySalon', realestate='RealEstateAgent', trading='HardwareStore',
                   gym='ExerciseGym', it='ProfessionalService', logistics='LocalBusiness', marine='LocalBusiness',
                   garage='AutoRepair', fitout='HomeAndConstructionBusiness', events='ProfessionalService', laundry='DryCleaningOrLaundry', carrental='AutoRental', security='ProfessionalService',
                   mep='HVACBusiness', accounting='AccountingService', pest='LocalBusiness', printing='LocalBusiness',
                   travel='TravelAgency', pharmacy='Pharmacy',
                   catering='FoodEstablishment', engineering='ProfessionalService', recruitment='EmploymentAgency', law='LegalService',
                   joinery='HomeAndConstructionBusiness')

# ------------------------------------------------------------------ icons (own 24px stroke drawings)
ICONS = {
 'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/>',
 'plus': '<rect x="3" y="3" width="18" height="18" rx="5"/><path d="M12 8v8M8 12h8"/>',
 'spark': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>',
 'block': '<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/>',
 'cup': '<path d="M4 9h13v5a5 5 0 01-5 5H9a5 5 0 01-5-5zM17 11h1.5a2.5 2.5 0 010 5H17M8 3v3M12 3v3"/>',
 'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2L20 20M8.2 15.8L20 4"/>',
 'key': '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M17 12v3M20 12v2"/>',
 'box': '<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>',
 'baby': '<circle cx="12" cy="9" r="5"/><path d="M10 9h.01M14 9h.01M10.5 11.5a2 2 0 003 0M7 20a5 5 0 0110 0"/>',
 'blocks': '<rect x="3" y="13" width="8" height="8" rx="1"/><rect x="13" y="13" width="8" height="8" rx="1"/><rect x="8" y="3" width="8" height="8" rx="1"/>',
 'book': '<path d="M4 5a2 2 0 012-2h6v18H6a2 2 0 01-2-2zM12 3h6a2 2 0 012 2v14a2 2 0 01-2 2h-6"/>',
 'star': '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M19 5l-1.5 1.5M6.5 17.5L5 19"/>',
 'apple': '<path d="M12 7c-2-2-7-1.5-7 4 0 4 3 9 5 9 1 0 1.3-.5 2-.5s1 .5 2 .5c2 0 5-5 5-9 0-5.5-5-6-7-4z"/><path d="M12 7c0-2 1-4 3-4"/>',
 'steth': '<path d="M6 3v6a4 4 0 008 0V3M10 13v3a5 5 0 0010 0v-2"/><circle cx="20" cy="12" r="2"/>',
 'tooth': '<path d="M7 3c-2.5 0-4 2-4 4.5 0 3 1.5 4.5 2 7 .5 3 1 6.5 2.5 6.5S9.5 16 12 16s3 5 4.5 5 2-3.5 2.5-6.5c.5-2.5 2-4 2-7C21 5 19.5 3 17 3c-2 0-3 1-5 1S9 3 7 3z"/>',
 'flask': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 002 3h10a2 2 0 002-3l-5-9V3M7.5 15h9"/>',
 'shield': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 'home': '<path d="M3 11l9-7 9 7M5 9.5V20h14V9.5M10 20v-5h4v5"/>',
 'building': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2M10 21v-3h4v3"/>',
 'sofa': '<path d="M5 11V8a2 2 0 012-2h10a2 2 0 012 2v3M3 13a2 2 0 014 0v2h10v-2a2 2 0 014 0v5H3zM5 18v2M19 18v2"/>',
 'window': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M4 12h16"/>',
 'ruler': '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
 'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 'bolt': '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 'wrench': '<path d="M14.5 6.5a4 4 0 005 5L21 13l-8 8-3-3 6.5-6.5a4 4 0 01-5-5L13 5z"/><path d="M3 21l6-6"/>',
 'doc': '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 'grill': '<path d="M4 10h16a8 8 0 01-16 0zM8 6c0-1 1-1 1-2M12 6c0-1 1-1 1-2M16 6c0-1 1-1 1-2M8 18l-2 3M16 18l2 3"/>',
 'bowl': '<path d="M3 11h18a9 9 0 01-18 0zM8 7c0-2 2-2 2-4M14 7c0-2 2-2 2-4"/>',
 'people': '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20a6 6 0 0112 0M15 20a4.5 4.5 0 016-4"/>',
 'bag': '<path d="M5 8h14l-1 13H6zM9 8V6a3 3 0 016 0v2"/>',
 'hand': '<path d="M8 13V5a1.5 1.5 0 013 0v6M11 11V4a1.5 1.5 0 013 0v7M14 11V5.5a1.5 1.5 0 013 0V14a7 7 0 01-7 7 6 6 0 01-5-3l-2.5-4.5a1.5 1.5 0 012.5-1.5L8 15"/>',
 'leaf': '<path d="M5 19c0-9 6-14 15-14 0 9-5 15-14 15"/><path d="M5 19l8-8"/>',
 'spa': '<path d="M12 20c-4 0-8-2-9-6 3-1 6 0 9 3 3-3 6-4 9-3-1 4-5 6-9 6zM12 17c-2-3-2-7 0-11 2 4 2 8 0 11z"/>',
 'chart': '<path d="M4 20V4M4 20h16M8 16v-4M12 16V8M16 16v-6"/>',
 'drop': '<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
 'truck': '<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 'dumbbell': '<path d="M6.5 6.5v11M17.5 6.5v11M3.5 9v6M20.5 9v6M6.5 12h11"/>',
 'monitor': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'headset': '<path d="M4 14v-2a8 8 0 0116 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M19 20a3 3 0 01-3 2h-3"/>',
 'wifi': '<path d="M2.5 9a14 14 0 0119 0M5.5 12.5a9.5 9.5 0 0113 0M8.5 16a5 5 0 017 0"/><circle cx="12" cy="19.5" r=".8"/>',
 'cloud': '<path d="M7 18a4.5 4.5 0 01-.6-9A6 6 0 0118 9.5a4.3 4.3 0 01-.5 8.5z"/>',
 'lock': '<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7a4 4 0 018 0v3.5M12 14.5v2.5"/>',
 'server': '<rect x="4" y="3.5" width="16" height="7" rx="1.5"/><rect x="4" y="13.5" width="16" height="7" rx="1.5"/><path d="M8 7h.01M8 17h.01M12 7h4M12 17h4"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>',
 'anchor': '<circle cx="12" cy="5" r="2"/><path d="M12 7v14M8 11h8M4 14a8 8 0 0016 0M4 14l-1.5 1.5M20 14l1.5 1.5"/>',
 'gear': '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M18.7 5.3l-2.1 2.1M7.4 16.6l-2.1 2.1"/>',
 'car': '<path d="M3 16v-3l2.2-5h13.6l2.2 5v3z"/><path d="M3 13h18"/><circle cx="7.5" cy="17.5" r="2"/><circle cx="16.5" cy="17.5" r="2"/>',
 'tyre': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 3v5.5M12 15.5V21M3 12h5.5M15.5 12H21"/>',
 'bug': '<ellipse cx="12" cy="14" rx="5" ry="6"/><path d="M12 8v12M9 6.5L7.5 4M15 6.5L16.5 4M7 12H3M7 16l-3.5 2M17 12h4M17 16l3.5 2M9.5 8.5a2.5 2.5 0 015 0"/>',
 'plane': '<path d="M10.5 21l1.5-1 1.5 1v-3.5L20 13v-2l-6.5 2V5.5a1.5 1.5 0 00-3 0V13L4 11v2l6.5 4.5z"/>',
 'scale': '<path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 6a3 3 0 006 0zM19 7l-3 6a3 3 0 006 0z"/>',
 'pill': '<rect x="3.5" y="8.5" width="17" height="7" rx="3.5" transform="rotate(-45 12 12)"/><path d="M9.5 9.5l5 5"/>',
 'printer': '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/><path d="M17 12h.01"/>',
 'fan': '<circle cx="12" cy="12" r="1.5"/><path d="M12 10.5C11 7 12 3 15 4s1 5.5-1.5 7M13.5 12c3.5-1 7.5 0 6.5 3s-5.5 1-7-1.5M12 13.5c1 3.5 0 7.5-3 6.5s-1-5.5 1.5-7M10.5 12C7 13 3 12 4 9s5.5-1 7 1.5"/>',
 'shirt': '<path d="M8 3L3 6l2 4 2-1v12h10V9l2 1 2-4-5-3a4 4 0 01-8 0z"/>',
 'hanger': '<path d="M10 5a2 2 0 112 2v2l-8.6 6.6A1.5 1.5 0 004.3 18h15.4a1.5 1.5 0 00.9-2.4L12 9"/>',
 'iron': '<path d="M3 18h18v-4a6 6 0 00-6-6H9a6 6 0 00-6 6z"/><path d="M9 8V5h7M8 14h.01M12 14h.01"/>',
 'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M8 14h2M14 14h2M8 17h2"/>',
 'mic': '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3M8 21h8"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'pin': '<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 'wa': '<path d="M4 20l1.3-4A8 8 0 1112 20a8 8 0 01-3.9-1z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 01-1.8-1.8l.8-1-1-2z"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
 'ig': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
 'fb': '<path d="M14 8h3V4h-3a4 4 0 00-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>',
 'tt': '<path d="M14 3v11.5a3.5 3.5 0 11-3.5-3.5M14 3c.5 2.5 2.5 4.5 5 4.5"/>',
 'in': '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 014 0v4M12 10v7"/>',
}
def ico(n, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'

# ------------------------------------------------------------------ helpers
def L(v, lang):
    """A client value can be a plain string or {"en":..,"ar":..}."""
    if isinstance(v, dict): return v.get(lang) or v.get('en') or ''
    return v or ''

def fill(s, ctx):
    if isinstance(s, str):
        for k, v in ctx.items(): s = s.replace('{' + k + '}', v)
        return s
    if isinstance(s, (list, tuple)): return type(s)(fill(x, ctx) for x in s)
    if isinstance(s, dict): return {k: fill(v, ctx) for k, v in s.items()}
    return s

def font_files(theme, lang, fdir):
    css, used = [], set()
    for role in ('head', 'body'):
        fam, pre, weights = THEMES[theme][lang][role]
        for w in weights:
            for sub in ('latin', 'arabic'):
                cands = [f'{pre}-{w}-normal.woff2'] if pre.endswith('-latin') and sub == 'latin' else [f'{pre}-{sub}-{w}-normal.woff2']
                for fn in cands:
                    src = os.path.join(FONT_SRC, fn)
                    if not os.path.exists(src) or (fam, w, sub) in used: continue
                    used.add((fam, w, sub)); shutil.copy(src, os.path.join(fdir, fn))
                    ur = ('U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212' if sub == 'latin'
                          else 'U+0600-06FF,U+0750-077F,U+0870-08FF,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FEFC')
                    css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(assets/fonts/{fn}) format('woff2');unicode-range:{ur}}}")
    return '\n'.join(css)

def put_img(name, dst_dir, width, quality=80):
    src = os.path.join(IMG_SRC, name)
    if not os.path.exists(src): raise SystemExit(f'missing photo {src}')
    base = os.path.splitext(os.path.basename(name))[0] + f'-{width}.jpg'
    dst = os.path.join(dst_dir, base)
    if not os.path.exists(dst):
        im = Image.open(src).convert('RGB')
        if im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(dst, quality=quality, optimize=True, progressive=True)
    return 'assets/img/' + base

def tel(s): return re.sub(r'[^\d+]', '', s)

# ------------------------------------------------------------------ CSS
CSS = r"""
:root{--pri:%(pri)s;--acc:%(acc)s;--bg:%(bg)s;--alt:%(alt)s;--ink:%(ink)s;--muted:%(muted)s;--line:%(line)s;--dark:%(dark)s;--r:%(radius)s}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16.5px/1.65 var(--fb),system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{max-width:100%%;display:block}a{color:inherit}
h1,h2,h3{font-family:var(--fh),var(--fb),serif;line-height:1.15;margin:0 0 .5em;font-weight:var(--hw)}
.wrap{width:min(1160px,100%% - 40px);margin-inline:auto}
.i{width:22px;height:22px;flex:none}
.btn{display:inline-flex;align-items:center;gap:.55em;padding:.85em 1.4em;border-radius:var(--r);font-weight:600;text-decoration:none;border:2px solid transparent;cursor:pointer;font:inherit;font-weight:600;transition:transform .15s,background .15s}
.btn:hover{transform:translateY(-1px)}
.btn.p{background:var(--acc);color:var(--btn-ink,#fff)}.btn.g{border-color:currentColor;color:#fff}
.btn.d{background:var(--pri);color:#fff}
.sample{background:#111;color:#fff;font-size:13px;text-align:center;padding:6px 12px}
header{position:sticky;top:0;z-index:50;background:color-mix(in srgb,var(--bg) 94%%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;gap:20px;min-height:68px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:var(--fh),var(--fb);font-weight:var(--hw);font-size:1.12rem;line-height:1.15;margin-inline-end:auto}
.brand .mono{width:40px;height:40px;border-radius:calc(var(--r) * .8);background:var(--pri);color:#fff;display:grid;place-items:center;flex:none}
.brand .mono .i{width:22px;height:22px}.brand img{height:44px;width:auto}
nav.main{display:flex;gap:22px}nav.main a{text-decoration:none;color:var(--muted);font-weight:600;font-size:.95rem}nav.main a:hover{color:var(--pri)}
.lang{font-weight:700;text-decoration:none;color:var(--pri);font-size:.95rem}
header .btn{padding:.6em 1em;font-size:.92rem}
.mbtn{display:none;background:none;border:0;color:var(--ink);padding:6px;cursor:pointer}
.hero{position:relative;color:#fff;min-height:min(86vh,720px);display:flex;align-items:center;overflow:hidden;background:var(--dark)}
.hero>img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.hero:before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(var(--hdir),rgba(0,0,0,.72) 0%%,rgba(0,0,0,.45) 55%%,rgba(0,0,0,.12) 100%%)}
.hero .wrap{position:relative;z-index:2;padding:96px 0 80px}
.hero .tag{display:inline-block;background:color-mix(in srgb,var(--acc) 85%%,transparent);color:var(--btn-ink,#fff);padding:.3em .9em;border-radius:99px;font-size:.88rem;font-weight:600;margin-bottom:18px}
.hero h1{font-size:clamp(2.1rem,5vw,3.6rem);max-width:15em;text-wrap:balance}
.hero p{font-size:clamp(1.05rem,1.6vw,1.22rem);max-width:36em;opacity:.95;margin:0 0 28px}
.hero .ctas{display:flex;gap:12px;flex-wrap:wrap}
.facts{display:flex;flex-wrap:wrap;gap:10px 26px;margin-top:38px;padding:0;list-style:none}
.facts li{display:flex;align-items:center;gap:8px;font-weight:600;font-size:.98rem}.facts .i{color:var(--acc)}
section{padding:88px 0}section.alt{background:var(--alt)}
.sh{max-width:640px;margin-bottom:40px}.sh h2{font-size:clamp(1.8rem,3.4vw,2.5rem)}.sh p{color:var(--muted);margin:0;font-size:1.08rem}
.kick{display:block;color:var(--acc);font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:.8rem;margin-bottom:10px}
[dir=rtl] .kick{letter-spacing:0;font-size:.92rem}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:var(--bg);border:1px solid var(--line);border-radius:var(--r);padding:26px 24px}
section.alt .card{background:#fff}
.card .ic{width:50px;height:50px;border-radius:calc(var(--r) * .8);display:grid;place-items:center;background:color-mix(in srgb,var(--acc) 16%%,transparent);color:var(--pri);margin-bottom:16px}
.card .ic .i{width:26px;height:26px}.card h3{font-size:1.2rem;margin-bottom:.35em}.card p{margin:0;color:var(--muted);font-size:.98rem}
.about{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.about img{border-radius:var(--r);aspect-ratio:4/3.4;object-fit:cover;width:100%%}
.about h2{font-size:clamp(1.8rem,3.4vw,2.5rem)}.about p{color:var(--muted);font-size:1.08rem}
.points{list-style:none;padding:0;margin:24px 0 0;display:grid;gap:12px}
.points li{display:flex;gap:12px;align-items:flex-start;font-weight:600}.points .i{color:#fff;background:var(--acc);border-radius:50%%;padding:4px;width:26px;height:26px}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:230px 230px;gap:14px}
.gal img{width:100%%;height:100%%;object-fit:cover;border-radius:var(--r)}.gal img:first-child{grid-row:span 2}.gal img:nth-child(4){grid-column:span 2}
.band{background:var(--pri);color:#fff;padding:64px 0}
.band .wrap{display:flex;align-items:center;justify-content:space-between;gap:30px;flex-wrap:wrap}
.band h2{font-size:clamp(1.7rem,3vw,2.3rem);margin-bottom:.25em}.band p{margin:0;opacity:.9;max-width:34em}
.contact{display:grid;grid-template-columns:1fr 1.1fr;gap:44px}
.cinfo{display:grid;gap:14px;align-content:start}
.ci{display:flex;gap:14px;align-items:flex-start;text-decoration:none;padding:16px 18px;border:1px solid var(--line);border-radius:var(--r);background:var(--bg)}
.ci .i{color:var(--pri);margin-top:3px}.ci b{display:block;font-size:.85rem;color:var(--muted);font-weight:600}.ci span{font-weight:600;overflow-wrap:anywhere}
.ci span.ltr{direction:ltr;unicode-bidi:isolate}
.map{border-radius:var(--r);overflow:hidden;border:1px solid var(--line);min-height:220px;background:repeating-linear-gradient(45deg,var(--alt),var(--alt) 12px,var(--bg) 12px,var(--bg) 24px);display:grid;place-items:center;color:var(--muted);font-weight:600}
.map iframe{width:100%%;height:260px;border:0;display:block}
form.cf{background:var(--bg);border:1px solid var(--line);border-radius:var(--r);padding:28px;display:grid;gap:14px;align-content:start}
section.alt form.cf,section.alt .ci{background:#fff}
form.cf h3{font-size:1.4rem;margin:0}form.cf label{display:grid;gap:6px;font-weight:600;font-size:.92rem}
form.cf input,form.cf select,form.cf textarea{font:inherit;padding:.75em .9em;border:1px solid var(--line);border-radius:calc(var(--r) * .7);background:#fff;color:var(--ink);width:100%%}
form.cf textarea{min-height:110px;resize:vertical}form.cf .two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
form.cf small{color:var(--muted)}form.cf{position:relative}form.cf .hp{position:absolute;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none;padding:0;border:0}.fmsg{font-weight:600}form.cf [aria-invalid=true]{border-color:#c62828;box-shadow:0 0 0 2px rgba(198,40,40,.18)}
footer{background:var(--dark);color:rgba(255,255,255,.82);padding:44px 0 28px;font-size:.93rem}
footer .wrap{display:flex;flex-wrap:wrap;gap:18px 40px;justify-content:space-between;align-items:center}
footer a{color:#fff;text-decoration:none}footer .soc{display:flex;gap:12px}footer .soc a{display:grid;place-items:center;width:38px;height:38px;border-radius:50%%;background:rgba(255,255,255,.1)}
footer .fine{flex-basis:100%%;border-top:1px solid rgba(255,255,255,.12);padding-top:18px;display:flex;flex-wrap:wrap;gap:8px 24px;justify-content:space-between;opacity:.75}
.fwa{position:fixed;inset-inline-end:18px;bottom:18px;z-index:60;width:58px;height:58px;border-radius:50%%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.fwa .i{width:30px;height:30px}
@media (max-width:960px){.cards{grid-template-columns:1fr 1fr}.about,.contact{grid-template-columns:1fr;gap:32px}nav.main{display:none}
 nav.main.open{display:grid;position:absolute;top:100%%;inset-inline:0;background:var(--bg);padding:12px 20px 18px;border-bottom:1px solid var(--line);gap:4px}
 nav.main.open a{padding:10px 0;font-size:1.05rem;color:var(--ink)}.mbtn{display:block}header .btn span{display:none}}
@media (max-width:640px){section{padding:64px 0}.cards{grid-template-columns:1fr}.gal{grid-template-columns:1fr 1fr;grid-template-rows:180px 140px 140px}
 .gal img:first-child{grid-column:span 2;grid-row:auto}.gal img:nth-child(4){grid-column:span 2}form.cf .two{grid-template-columns:1fr}
 .hero{min-height:auto}.hero .wrap{padding:72px 0 56px}.brand{font-size:1rem}.brand .mono{width:34px;height:34px}header .wrap{gap:12px}form.cf{padding:20px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}
"""

JS_WA = """<script>
(function(){var f=document.getElementById('cf');if(!f)return;function ok(){var n=f.name.value.trim(),d=f.phone.value.replace(/\\D/g,'');f.name.setAttribute('aria-invalid',!n);f.phone.setAttribute('aria-invalid',d.length<7);if(!n||d.length<7){var m=f.querySelector('.fmsg');if(m)m.textContent=%(bad)s;(n?f.phone:f.name).focus();return false}var m2=f.querySelector('.fmsg');if(m2)m2.textContent='';return true}f.addEventListener('submit',function(ev){ev.preventDefault();
if(f.website&&f.website.value)return;if(!ok())return;var t=[%(intro)s,'',%(ln)s+': '+f.name.value,%(lp)s+': '+f.phone.value,%(lt)s+': '+f.topic.value,'',f.message.value].join('\\n');
window.open('https://wa.me/%(wa)s?text='+encodeURIComponent(t),'_blank','noopener');});})();
</script>"""
JS_PHP = """<script>
(function(){var f=document.getElementById('cf');if(!f)return;var m=f.querySelector('.fmsg');function ok(){var n=f.name.value.trim(),d=f.phone.value.replace(/\\D/g,'');f.name.setAttribute('aria-invalid',!n);f.phone.setAttribute('aria-invalid',d.length<7);if(!n||d.length<7){var m=f.querySelector('.fmsg');if(m)m.textContent=%(bad)s;(n?f.phone:f.name).focus();return false}var m2=f.querySelector('.fmsg');if(m2)m2.textContent='';return true}f.addEventListener('submit',function(ev){ev.preventDefault();
if(!ok())return;var b=f.querySelector('button');b.disabled=true;fetch(f.action,{method:'POST',body:new FormData(f)}).then(function(r){return r.json()}).then(function(j){
m.textContent=j.ok?%(ok)s:%(err)s;if(j.ok)f.reset();}).catch(function(){m.textContent=%(err)s;}).finally(function(){b.disabled=false;});});})();
</script>"""
JS_NAV = """<script>(function(){var b=document.querySelector('.mbtn'),n=document.querySelector('nav.main');if(!b)return;
b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
n.addEventListener('click',function(e){if(e.target.tagName==='A'){n.classList.remove('open');b.setAttribute('aria-expanded','false')}});})();</script>"""

SEND_PHP = r"""<?php
// Global Link starter site · contact form mailer. Set $TO before going live. Uses PHP mail() of the hosting account.
$TO = '%(to)s';
$SUBJECT_PREFIX = '%(site)s · website enquiry';
header('Content-Type: application/json');
if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !empty($_POST['website'])) { echo json_encode(['ok' => false]); exit; }
$f = function ($k, $n = 300) { return trim(mb_substr(strip_tags($_POST[$k] ?? ''), 0, $n)); };
$name = $f('name', 120); $phone = $f('phone', 40); $topic = $f('topic', 120); $msg = $f('message', 3000);
if ($name === '' || !preg_match('/^[0-9+\s()-]{7,40}$/', $phone) || preg_match_all('/\d/', $phone) < 7) { echo json_encode(['ok' => false]); exit; }
$body = "Name: $name\nPhone: $phone\nSubject: $topic\n\n$msg\n\nPage: " . ($_POST['page'] ?? '') . "\nTime: " . date('Y-m-d H:i');
$headers = "From: website@" . preg_replace('/^www\./', '', $_SERVER['HTTP_HOST'] ?? 'localhost') . "\r\nContent-Type: text/plain; charset=UTF-8";
$ok = @mail($TO, '=?UTF-8?B?' . base64_encode("$SUBJECT_PREFIX: $topic") . '?=', $body, $headers);
echo json_encode(['ok' => (bool)$ok]);
"""

# ------------------------------------------------------------------ page
def page(cfg, lang, P, ctx, files):
    u = UI[lang]; c = fill(P[lang], ctx); ov = cfg.get('overrides', {}).get(lang, {})
    c.update({k: fill(v, ctx) for k, v in ov.items()})
    T = THEMES[cfg['_theme']]; tf = T[lang]
    company = ctx['company']; other_file = 'ar.html' if lang == 'en' else 'index.html'
    wa = norm_wa(cfg.get('whatsapp', ''))[0]; phone = cfg.get('phone', ''); email = cfg.get('email', '')
    wa_link = f'https://wa.me/{wa}?text=' + urllib.parse.quote(c['wa_msg'])
    hero_img, about_img, gal = files['hero'], files['about'], files['gallery']
    domain = norm_domain(cfg.get('domain', '')); canonical = (f'https://{domain}/' + ('' if lang == 'en' else 'ar.html')) if domain else ''
    title = f"{company} · {c['tag'].split('·')[0].strip()} · {ctx['city']}"
    desc = c['hero_p']
    logo = (f'<img src="{files["logo"]}" alt="{e(company)}">' if files.get('logo')
            else f'<span class="mono">{ico(P["icon"])}</span><span>{e(company)}</span>')
    nav = ''.join(f'<a href="#{a}">{e(t)}</a>' for a, t in u['nav'])
    facts = ''.join(f'<li>{ico("check")}{e(x)}</li>' for x in c['facts'])
    cards = ''.join(f'<div class="card"><div class="ic">{ico(i)}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, t, d in c['services'])
    points = ''.join(f'<li>{ico("check")}<span>{e(x)}</span></li>' for x in c['points'])
    gal_html = ''.join(f'<img src="{g}" alt="{e(company)} — {e(c["gallery_h"])} {n+1}" loading="lazy">' for n, g in enumerate(gal))
    topics = ''.join(f'<option>{e(t)}</option>' for t in c['topics'])
    addr, hours = L(cfg.get('address'), lang), L(cfg.get('hours'), lang)
    info = []
    if phone: info.append(f'<a class="ci" href="tel:{tel(phone)}">{ico("phone")}<div><b>{u["call"]}</b><span class="ltr">{e(phone)}</span></div></a>')
    if wa: info.append(f'<a class="ci" href="{e(wa_link)}" target="_blank" rel="noopener">{ico("wa")}<div><b>{u["wa"]}</b><span class="ltr">+{wa[:3]} {wa[3:5]} {wa[5:8]} {wa[8:]}</span></div></a>')
    if email: info.append(f'<a class="ci" href="mailto:{e(email)}">{ico("mail")}<div><b>{u["email"]}</b><span class="ltr">{e(email)}</span></div></a>')
    if addr: info.append(f'<div class="ci">{ico("pin")}<div><b>{u["addr"]}</b><span>{e(addr)}</span></div></div>')
    if hours: info.append(f'<div class="ci">{ico("clock")}<div><b>{u["hours"]}</b><span>{e(hours)}</span></div></div>')
    mq = cfg.get('map_query', '').strip()
    mapb = (f'<div class="map"><iframe src="https://www.google.com/maps?q={urllib.parse.quote(mq)}&amp;output=embed" loading="lazy" title="{u["map_ph"]}" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
            if mq else f'<div class="map" aria-hidden="true">{ico("pin")}&nbsp;{u["map_ph"]}</div>')
    mode = cfg.get('form', 'whatsapp')
    if mode == 'php':
        form_attr, send, note = 'action="send.php" method="post"', u['f_send'], ''
        js = JS_PHP % dict(ok=json.dumps(u['f_ok'], ensure_ascii=False), err=json.dumps(u['f_err'], ensure_ascii=False), bad=json.dumps(u['f_bad'], ensure_ascii=False))
    else:
        form_attr, send, note = 'action="#"', u['f_send_wa'], f'<small>{u["f_note_wa"]}</small>'
        js = JS_WA % dict(intro=json.dumps(c['wa_msg'], ensure_ascii=False), ln=json.dumps(u['f_name'], ensure_ascii=False),
                          lp=json.dumps(u['f_phone'], ensure_ascii=False), lt=json.dumps(u['f_topic'], ensure_ascii=False), wa=wa,
                          bad=json.dumps(u['f_bad'], ensure_ascii=False))
    soc = cfg.get('social', {}) or {}
    soc_html = ''.join(f'<a href="{e(soc[k])}" target="_blank" rel="noopener" aria-label="{k}">{ico(ic)}</a>'
                       for k, ic in (('instagram', 'ig'), ('facebook', 'fb'), ('tiktok', 'tt'), ('linkedin', 'in')) if soc.get(k))
    year = datetime.date.today().year
    credit = (f'<span>{u["credit"]} <a href="https://global-link.ae" target="_blank" rel="noopener">{u["brand"]}</a></span>' if cfg.get('credit', True) else '')
    schema = {'@context': 'https://schema.org', '@type': SCHEMA_TYPE.get(cfg['preset'], 'LocalBusiness'), 'name': company,
              'description': desc, 'telephone': phone or None, 'email': email or None, 'image': (f'https://{domain}/' + hero_img) if domain else None,
              'url': f'https://{domain}/' if domain else None,
              'address': {'@type': 'PostalAddress', 'streetAddress': addr, 'addressLocality': ctx['city'], 'addressCountry': 'AE'} if addr else None,
              'sameAs': [v for v in soc.values() if v] or None}
    schema = {k: v for k, v in schema.items() if v}
    robots = '<meta name="robots" content="noindex,nofollow">' if cfg.get('sample') else ''
    alt_links = (f'<link rel="alternate" hreflang="en" href="https://{domain}/"><link rel="alternate" hreflang="ar" href="https://{domain}/ar.html">'
                 f'<link rel="canonical" href="{canonical}">' if domain else '')
    ga = cfg.get('ga4', '').strip()
    ga_html = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={e(ga)}"></script><script>window.dataLayer=window.dataLayer||[];'
               f'function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{e(ga)}");'
               'document.addEventListener("click",function(ev){var a=ev.target.closest("a[href*=\\"wa.me\\"],a[href^=\\"tel:\\"]");if(a)gtag("event","generate_lead",{method:a.href.indexOf("tel:")===0?"phone":"whatsapp"})});</script>') if ga else ''
    cols = dict(T['colors']); cols.update(cfg.get('colors') or {})
    btn_ink = '#1d1f24' if cfg['_theme'] == 'bold' and not cfg.get('colors', {}).get('acc') else '#fff'
    css = CSS % dict(cols, radius=T['radius'])
    fh, fb = tf['head'][0], tf['body'][0]; hw = max(tf['head'][2])
    hdir = 'to right' if lang == 'en' else 'to left'
    sample = f'<div class="sample">{u["sample"]}</div>' if cfg.get('sample') else ''
    return f"""<!doctype html>
<html lang="{u['lang']}" dir="{u['dir']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{robots}{alt_links}
<meta property="og:type" content="website"><meta property="og:title" content="{e(company)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{(f'https://{domain}/' if domain else '') + hero_img}"><meta name="theme-color" content="{cols['pri']}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" as="image" href="{hero_img}">
<style>{files['fontcss_' + lang]}
{css}
body{{--fh:'{fh}';--fb:'{fb}';--hw:{hw};--hdir:{hdir};--btn-ink:{btn_ink}}}</style>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
{ga_html}
</head>
<body>
{sample}
<header><div class="wrap">
<a class="brand" href="#top">{logo}</a>
<nav class="main" id="nav">{nav}</nav>
<a class="lang" href="{other_file}" hreflang="{'ar' if lang == 'en' else 'en'}">{u['other']}</a>
<a class="btn p" href="{e(wa_link)}" target="_blank" rel="noopener">{ico('wa')}<span>{u['wa']}</span></a>
<button class="mbtn" aria-label="{u['menu']}" aria-controls="nav" aria-expanded="false">{ico('menu')}</button>
</div></header>
<main id="top">
<section class="hero"><img src="{hero_img}" alt="" fetchpriority="high"><div class="wrap">
<span class="tag">{e(c['tag'])}</span>
<h1>{e(c['hero_h'])}</h1>
<p>{e(c['hero_p'])}</p>
<div class="ctas"><a class="btn p" href="#contact">{e(c['cta1'])} {ico('arrow')}</a><a class="btn g" href="#services">{e(c['cta2'])}</a></div>
<ul class="facts">{facts}</ul>
</div></section>
<section id="services"><div class="wrap">
<div class="sh"><span class="kick">{e(company)}</span><h2>{e(c['services_h'])}</h2><p>{e(c['services_p'])}</p></div>
<div class="cards">{cards}</div>
</div></section>
<section id="about" class="alt"><div class="wrap about">
<img src="{about_img}" alt="{e(company)}" loading="lazy">
<div><h2>{e(c['about_h'])}</h2><p>{e(c['about_p'])}</p><ul class="points">{points}</ul></div>
</div></section>
<section id="gallery"><div class="wrap">
<div class="sh"><h2>{e(c['gallery_h'])}</h2></div>
<div class="gal">{gal_html}</div>
</div></section>
<div class="band"><div class="wrap"><div><h2>{e(c['cta_h'])}</h2><p>{e(c['cta_p'])}</p></div>
<a class="btn p" href="{e(wa_link)}" target="_blank" rel="noopener">{ico('wa')} {u['chat']}</a></div></div>
<section id="contact" class="alt"><div class="wrap contact">
<div class="cinfo">{''.join(info)}{mapb}</div>
<form class="cf" id="cf" {form_attr}>
<h3>{u['form_h']}</h3>
<div class="two"><label>{u['f_name']}<input name="name" required autocomplete="name"></label>
<label>{u['f_phone']}<input name="phone" type="tel" required autocomplete="tel" dir="ltr"></label></div>
<label>{u['f_topic']}<select name="topic">{topics}</select></label>
<label>{u['f_msg']}<textarea name="message"></textarea></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><input type="hidden" name="page" value="{lang}">
<button class="btn d" type="submit">{ico('wa') if mode != 'php' else ico('arrow')} {send}</button>{note}
<p class="fmsg" role="status"></p>
</form>
</div></section>
</main>
<footer><div class="wrap">
<a class="brand" href="#top" style="color:#fff">{e(company)}</a>
{f'<div class="soc" aria-label="{u["follow"]}">{soc_html}</div>' if soc_html else ''}
<div class="fine"><span>© {year} {e(company)}. {u['rights']}</span>{credit}</div>
</div></footer>
<a class="fwa" href="{e(wa_link)}" target="_blank" rel="noopener" aria-label="{u['chat']}">{ico('wa')}</a>
{JS_NAV}
{js}
</body></html>"""

# ------------------------------------------------------------------ build one site
def build(cfg_path, out_root=OUT, zip_it=True):
    cfg = json.load(open(cfg_path, encoding='utf-8'))
    probs, warns = check_client(cfg, cfg_path)  # v1.8: check the client file first
    for x in warns: print(f'  warning  {x}', file=sys.stderr)
    for x in probs: print(f'  PROBLEM  {x}', file=sys.stderr)
    if probs and not cfg.get('sample') and not os.environ.get('FORCE'):
        raise SystemExit(f'{cfg_path}: {len(probs)} problem(s) — not built. Fix them (or FORCE=1 for an internal preview).')
    if probs and cfg.get('preset') not in PRESETS: raise SystemExit(f'{cfg_path}: unknown preset')
    P = PRESETS[cfg['preset']]
    cfg['_theme'] = cfg.get('theme') or P['theme']
    slug = cfg.get('slug') or re.sub(r'[^a-z0-9]+', '-', L(cfg['company'], 'en').lower()).strip('-')
    od = os.path.join(out_root, slug); shutil.rmtree(od, ignore_errors=True)
    for sub in ('assets/img', 'assets/fonts'): os.makedirs(os.path.join(od, sub))
    ph = dict(P['photos']); ph.update({k: v for k, v in (cfg.get('photos') or {}).items() if v})
    ph['gallery'] = (list(ph['gallery']) + [g for g in P['photos']['gallery'] if g not in ph['gallery']])[:4]  # v1.8: always 4 (fewer broke the grid)
    files = dict(hero=put_img(ph['hero'], od + '/assets/img', 1920, 78), about=put_img(ph['about'], od + '/assets/img', 1000),
                 gallery=[put_img(g, od + '/assets/img', 1000 if n in (0, 3) else 700) for n, g in enumerate(ph['gallery'][:4])])
    if cfg.get('logo'):
        lp = cfg['logo'] if os.path.isabs(cfg['logo']) else os.path.join(os.path.dirname(os.path.abspath(cfg_path)), cfg['logo'])
        stem, ext = os.path.splitext(os.path.basename(lp).lower())
        ln = 'logo-' + (re.sub(r'[^a-z0-9]+', '-', stem).strip('-') or 'client') + ext  # v1.8: safe file name in the HTML
        shutil.copy(lp, od + '/assets/img/' + ln); files['logo'] = 'assets/img/' + ln
    for lang in ('en', 'ar'): files['fontcss_' + lang] = font_files(cfg['_theme'], lang, od + '/assets/fonts')
    for lang, fn in (('en', 'index.html'), ('ar', 'ar.html')):
        ctx = {k: L(cfg.get(k), lang) for k in ('company', 'area', 'city')}
        open(os.path.join(od, fn), 'w', encoding='utf-8').write(page(cfg, lang, P, ctx, files))
    cols = dict(THEMES[cfg['_theme']]['colors']); cols.update(cfg.get('colors') or {})
    open(od + '/favicon.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="6" fill="{cols["pri"]}"/>'
        f'<g transform="translate(3 3) scale(.75)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[P["icon"]]}</g></svg>')
    dom = norm_domain(cfg.get('domain', ''))
    if cfg.get('sample'): open(od + '/robots.txt', 'w').write('User-agent: *\nDisallow: /\n')
    else:
        open(od + '/robots.txt', 'w').write('User-agent: *\nAllow: /\n' + (f'Sitemap: https://{dom}/sitemap.xml\n' if dom else ''))
        if dom:
            today = datetime.date.today().isoformat()
            open(od + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + ''.join(f'<url><loc>https://{dom}/{p}</loc><lastmod>{today}</lastmod></url>' for p in ('', 'ar.html')) + '</urlset>\n')
    if cfg.get('form') == 'php':
        open(od + '/send.php', 'w').write(SEND_PHP % dict(to=cfg.get('email', ''), site=L(cfg['company'], 'en').replace("'", '')))
    if zip_it:
        os.makedirs(DIST, exist_ok=True); zp = os.path.join(DIST, f'{slug}-website.zip')
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for r, _, fs in os.walk(od):
                for f in sorted(fs): z.write(os.path.join(r, f), os.path.relpath(os.path.join(r, f), od))
    return slug, cfg

# ------------------------------------------------------------------ samples gallery
def gallery(built):
    cards = ''.join(f'<a class="g" href="{s}/index.html"><img src="shots/{s}.jpg" alt=""><b>{e(L(c["company"], "en"))}</b>'
                    f'<span>{e(c["preset"])} · theme {e(c["_theme"])} · <span lang="ar" dir="rtl">{e(L(c["company"], "ar"))}</span></span>'
                    f'<em><span>EN</span> · <span onclick="event.preventDefault();location.href=\'{s}/ar.html\'">AR</span></em></a>' for s, c in built)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><meta name="description" content="Global Link starter one-page websites: sample sites for fictional companies, each in English and Arabic on one page."><title>Starter one-page websites · samples</title><style>
body{{margin:0;font:16px/1.5 system-ui,sans-serif;background:#f4f6f8;color:#14202e}}.w{{width:min(1160px,100% - 32px);margin:auto;padding:40px 0}}
h1{{margin:0 0 6px}}p{{color:#5b6b7c;margin:0 0 28px}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}}
.g{{background:#fff;border-radius:12px;overflow:hidden;text-decoration:none;color:inherit;border:1px solid #dfe6ee;display:grid}}
.g img{{aspect-ratio:16/10;object-fit:cover;object-position:top;width:100%}}.g b,.g span,.g em{{padding:0 14px}}.g b{{padding-top:12px}}
.g>span{{color:#5b6b7c;font-size:14px}}.g em{{font-style:normal;padding-bottom:14px;color:#0f6e6a;font-weight:600}}</style></head><body><div class="w">
<h1>Starter one-page websites · {len(built)} samples</h1><p>Global Link starter kit v{VERSION} · fictional companies · AI-generated photos · each site EN + AR on one page.</p>
<div class="grid">{cards}</div></div></body></html>"""

def kit_zip():
    os.makedirs(DIST, exist_ok=True); zp = os.path.join(DIST, f'global-link-starter-onepage-kit-v{VERSION}.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in ('build.py', 'presets.py', 'themes.py', 'check.js', 'README.md', 'INTAKE.md', 'DELIVERY-CHECKLIST.md', 'HANDOVER.md', 'clients/_template.json', 'validate.py', 'qa_presets.py', 'qa_docs.py'):
            z.write(os.path.join(D, f), 'starter-onepage/' + f)
        for f in sorted(os.listdir(D + '/samples')): z.write(os.path.join(D, 'samples', f), 'starter-onepage/samples/' + f)
        need, heroes = set(), {p['photos']['hero'] for p in PRESETS.values()}
        for p in PRESETS.values(): need |= {p['photos']['hero'], p['photos']['about'], *p['photos']['gallery']}
        for f in sorted(need):  # v1.3: photos over 120 KB are re-saved at quality 76 to keep the kit zip under 20 MB
            src = os.path.join(IMG_SRC, f)  # v1.4: non-hero photos are also shipped at 1000 px wide (the widest size build.py makes from them)
            if os.path.getsize(src) > 120_000:
                import io; buf = io.BytesIO(); im = Image.open(src).convert('RGB')
                if f not in heroes and im.width > 1000: im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
                im.save(buf, 'JPEG', quality=70, optimize=True, progressive=True)  # v1.11: q70 (28 presets)
                if buf.tell() < os.path.getsize(src): z.writestr('starter-onepage/img/' + f, buf.getvalue()); continue
            z.write(src, 'starter-onepage/img/' + f)
        fd = os.path.normpath(FONT_SRC)
        pres = {THEMES[t][l][r][1] for t in THEMES for l in ('en', 'ar') for r in ('head', 'body')}
        for f in sorted(os.listdir(fd)):
            if f == 'OFL.txt' or any(f.startswith(p + '-') for p in pres): z.write(os.path.join(fd, f), 'starter-onepage/fonts/' + f)
    return zp

def samples_zip():
    """v1.7: zip out/ (sample sites + gallery) WITH the gallery thumbnails out/shots/<slug>.jpg.
    Make the thumbnails first: (cd out && python3 -m http.server 8741 &) ; node check.js http://localhost:8741 out/shots"""
    shots = os.path.join(OUT, 'shots'); built = [s for s in sorted(os.listdir(OUT)) if os.path.exists(os.path.join(OUT, s, 'index.html'))]
    missing = [s for s in built if not os.path.exists(os.path.join(shots, s + '.jpg'))]
    if missing: sys.exit('gallery thumbnails missing (run check.js with out/shots first): ' + ', '.join(missing))
    # v1.11: two parts (each < 20 MB, the repo limit); unzip both into the same folder. Part 1 = gallery + all thumbnails + first half of the sites.
    os.makedirs(DIST, exist_ok=True); half = (len(built) + 1) // 2; zps = []
    for part, sites in ((1, built[:half]), (2, built[half:])):
        zp = os.path.join(DIST, f'global-link-starter-onepage-samples-v{VERSION}-part{part}.zip'); zps.append(zp)
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            if part == 1:
                z.write(os.path.join(OUT, 'index.html'), 'index.html')
                for s in built:
                    im = Image.open(os.path.join(shots, s + '.jpg')).convert('RGB'); im = im.resize((640, round(im.height * 640 / im.width)), Image.LANCZOS)
                    tmp = os.path.join(shots, f'.{s}-640.jpg'); im.save(tmp, quality=68, optimize=True); z.write(tmp, f'shots/{s}.jpg'); os.remove(tmp)
            for s in sites:
                for r, _, fs in os.walk(os.path.join(OUT, s)):
                    for f in sorted(fs): z.write(os.path.join(r, f), os.path.relpath(os.path.join(r, f), OUT))
    return ', '.join(zps)

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    if '--check' in a:  # v1.8
        from validate import check_file
        bad = 0
        for p in [x for x in a if x.endswith('.json')]:
            pr, wr = check_file(p); bad += bool(pr)
            print(f'{p}: {len(pr)} problem(s), {len(wr)} warning(s)')
            for x in pr: print('  PROBLEM  ' + x)
            for x in wr: print('  warning  ' + x)
        sys.exit(1 if bad else 0)
    if '--samples' in a:
        built = [build(os.path.join(D, 'samples', p + '.json')) for p in ORDER]
        open(OUT + '/index.html', 'w', encoding='utf-8').write(gallery(built)); print('samples:', ', '.join(s for s, _ in built))
        # 20cx: Arabic voice guard over the built samples (singular "you"; src/ar-voice/check_sites.py)
        sys.path.insert(0, os.path.join(D, '..', 'ar-voice')); from check_sites import guard as _ar_guard; _ar_guard(OUT, 'starter-onepage samples')
    if '--kit' in a: print('kit:', kit_zip())
    if '--samples-zip' in a: print('samples zip:', samples_zip())
    for p in a:
        if p.endswith('.json'): print('built:', build(p)[0])
