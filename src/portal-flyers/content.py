# -*- coding: utf-8 -*-
"""Business-portal flyers per industry (item 20bq, 24 Dec 2026; services first per Abrar 23 Dec 21:34).
One A4 flyer per industry: English front + Arabic back, same layout, CTA band, contact row and legal line as the
sales flyers (../sales-flyers, v1.4 request flow). ALL headline / lead / module wording is read straight from the
checked industry landing pages (../industry-lp*/content.py, Arabic reviewed in 20z / 20al), so the flyer and the
page always say the same thing. Screens = the landing pages' SAMPLE screens (invented companies and people).
Hero photos = Global Link Image Library (AI-generated; contact sheet checked: no national dress, no landmark).
Rules: no prices, no client figures, no client screens, no person named, request-demo CTA only."""
import importlib.util, os
D = os.path.dirname(os.path.abspath(__file__))

def _load(rel):
    s = importlib.util.spec_from_file_location('m' + rel.replace('-', '_'), os.path.join(D, '..', rel, 'content.py'))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

# proof boxes: same claims as flyer 07 / the landing pages' offer line ("Business systems trusted across the UAE
# and Saudi Arabia") — no counts, no client names
PROOF = {
 'en': [('UAE · KSA', 'Business systems in daily use'), ('EN + AR', 'Screens, PDFs and messages'), ('Fixed quote', 'In writing, after a free online demo')],
 'ar': [('الإمارات · السعودية', 'أنظمة أعمال تُستخدم يومياً'), ('عربي + إنجليزي', 'الشاشات والمستندات والرسائل'), ('عرض سعر ثابت', 'مكتوب، بعد عرض مجاني عبر الإنترنت')],
}
NOTE = {'en': 'Sample screens with an invented company and invented names.',
        'ar': 'شاشات نموذجية لشركة افتراضية وبأسماء افتراضية.'}
TAGLINE = {'en': 'Business portal', 'ar': 'بوابة أعمال'}

# (landing-page source dir, page key, flyer number, hero photo, wide screen, phone screen, WhatsApp EN, WhatsApp AR)
SERIES = [
 ('industry-lp',   'clinics',            'P1', 'clinic-0006.jpg',       'clinic.jpg',     'clinic-ph.jpg',
  'Hello Global Link, I would like a demo of the clinic system.', 'مرحباً، أود عرضاً لنظام العيادات.'),
 ('industry-lp-2', 'real-estate',        'P2', 'construction-0002.jpg', 'realestate.jpg', 'realestate-ph.jpg',
  'Hello Global Link, I would like a demo of the property management portal.', 'مرحباً، أود عرضاً لبوابة إدارة العقارات.'),
 ('industry-lp-4', 'ac-mep-maintenance', 'P3', 'mep-0009.jpg',          'acmep.jpg',      'acmep-ph.jpg',
  'Hello Global Link, I would like a demo of the maintenance system.', 'مرحباً، أود عرضاً لنظام شركات الصيانة.'),
 ('industry-lp-3', 'interior-fitout',    'P4', 'mep-0050.jpg',          'fitout.jpg',     'fitout-ph.jpg',
  'Hello Global Link, I would like a demo of the fit-out system.', 'مرحباً، أود عرضاً لنظام شركات التشطيبات.'),
 # part 2 (24 Dec 2026, 20br)
 ('industry-lp-3', 'car-rental',         'P5', 'kit-carrental-01.jpg',  'carrental.jpg',  'carrental-ph.jpg',
  'Hello Global Link, I would like a demo of the car rental system.', 'مرحباً، أود عرضاً لنظام تأجير السيارات.'),
 ('industry-lp-3', 'auto-garages',       'P6', 'kit-garage-04.jpg',     'garage.jpg',     'garage-ph.jpg',
  'Hello Global Link, I would like a demo of the garage system.', 'مرحباً، أود عرضاً لنظام ورش السيارات.'),
 ('industry-lp-3', 'laundry',            'P7', 'kit-laundry-01.jpg',    'laundry.jpg',    'laundry-ph.jpg',
  'Hello Global Link, I would like a demo of the laundry system.', 'مرحباً، أود عرضاً لنظام المغاسل.'),
 ('industry-lp-4', 'pest-control',       'P8', 'kit-pest-03.jpg',       'pest.jpg',       'pest-ph.jpg',
  'Hello Global Link, I would like a demo of the pest control system.', 'مرحباً، أود عرضاً لنظام شركات مكافحة الآفات.'),
 ('industry-lp-3', 'events',             'P9', 'hotel-0049.jpg',        'events.jpg',     'events-ph.jpg',
  'Hello Global Link, I would like a demo of the events system.', 'مرحباً، أود عرضاً لنظام شركات الفعاليات.'),
 ('industry-lp-5', 'engineering-consultancies', 'P10', 'construction-0010.jpg', 'eng.jpg', 'eng-ph.jpg',
  'Hello Global Link, I would like a demo of the consultancy system.', 'مرحباً، أود عرضاً لنظام المكاتب الاستشارية.'),
]

F = []
_cache = {}
for src, key, num, photo, wide, phone, wa_en, wa_ar in SERIES:
    if src not in _cache: _cache[src] = _load(src)
    p = _cache[src].P[key]
    fl = dict(slug=key, num=num, photo=photo, src=src, shots=[(wide, 'wide'), (phone, 'phone')], wa_text=wa_en, wa_ar=wa_ar)
    for lang in ('en', 'ar'):
        t = p[lang]
        assert len(t['mods']) == 6, (key, lang)
        fl[lang] = dict(tag=t['tag'], h1=t['h1'], lead=t['lead'], feats=list(t['mods']), proof=PROOF[lang], note=NOTE[lang])
    F.append(fl)
