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
 # part 3 (24 Dec 2026, 20bt)
 ('industry-lp-2', 'logistics',          'P11', 'logistics-0010.jpg',   'logistics.jpg',  'logistics-ph.jpg',
  'Hello Global Link, I would like a demo of the logistics system.', 'مرحباً، أود عرضاً لنظام الخدمات اللوجستية.'),
 ('industry-lp-2', 'trading',            'P12', 'trading-0006.jpg',     'trading.jpg',    'trading-ph.jpg',
  'Hello Global Link, I would like a demo of the trading system.', 'مرحباً، أود عرضاً لنظام شركات التجارة والتوزيع.'),
 ('industry-lp-3', 'security-services',  'P13', 'kit-security-01.jpg',  'security.jpg',   'security-ph.jpg',
  'Hello Global Link, I would like a demo of the security guarding system.', 'مرحباً، أود عرضاً لنظام شركات الحراسة الأمنية.'),
 # part 4 (25 Dec 2026, 20cc): schools & training centres; photo schools-0015 (adult learners from behind, no landmark,
 # no national dress)
 ('industry-lp-2', 'schools-training',   'P14', 'schools-0015.jpg',     'school.jpg',     'school-ph.jpg',
  'Hello Global Link, I would like a demo of the training centre system.', 'مرحباً، أود عرضاً لنظام مراكز التدريب والمدارس.'),
 # part 5 (29 Dec 2026, 20dc): accounting, audit & tax firms; photo finance-0018 (accountants at monitors, figures not
 # readable, generic towers, no landmark, no national dress; already cleared for the Quillmark demo site in 20cz).
 # Wording from the checked industry-lp-4 'accounting-firms' page (set-4 sample screens accounting / accounting-ph).
 ('industry-lp-4', 'accounting-firms',   'P15', 'finance-0018.jpg',     'accounting.jpg', 'accounting-ph.jpg',
  'Hello Global Link, I would like a demo of the system for accounting firms.', 'مرحباً، أود عرضاً لنظام مكاتب المحاسبة.'),
 # part 6 (29 Dec 2026, 20de): law firms & legal consultants; photo finance-0080 (team reviewing files around a meeting
 # table, business wear, no national dress, hazy generic towers, no recognisable landmark; papers not readable).
 # Wording from the checked industry-lp-5 'law-firms' page (set-5 sample screens legal / legal-ph).
 ('industry-lp-5', 'law-firms',          'P16', 'finance-0080.jpg',     'legal.jpg',      'legal-ph.jpg',
  'Hello Global Link, I would like a demo of the system for law firms.', 'مرحباً، أود عرضاً لنظام مكاتب المحاماة.'),
 # part 7 (29 Dec 2026, 20dg): recruitment agencies; photo manpower-0004 (recruiters interviewing a candidate across a
 # table, business wear, no national dress, hazy generic towers, no recognisable landmark; already cleared for the
 # recruitment starter preset). Wording from the checked industry-lp-5 'recruitment-agencies' page (set-5 sample
 # screens recruit / recruit-ph).
 ('industry-lp-5', 'recruitment-agencies', 'P17', 'manpower-0004.jpg',  'recruit.jpg',    'recruit-ph.jpg',
  'Hello Global Link, I would like a demo of the system for recruitment agencies.', 'مرحباً، أود عرضاً لنظام مكاتب التوظيف.'),
 # part 8 (29 Dec 2026, 20di): catering & central kitchens; photo restaurant-0034 (kitchen staff in hairnets and gloves
 # prepping vegetables at a steel counter, work wear, no national dress, generic residential towers through the window,
 # no recognisable landmark; already cleared as the catering starter preset hero in 20aj). Wording from the checked
 # industry-lp-5 'catering' page (set-5 sample screens catering / catering-ph). No food-safety certification claimed.
 ('industry-lp-5', 'catering',           'P18', 'restaurant-0034.jpg', 'catering.jpg',   'catering-ph.jpg',
  'Hello Global Link, I would like a demo of the system for catering companies.', 'مرحباً، أود عرضاً لنظام شركات التموين.'),
]

# 20cc: module lines changed on the flyer only. The schools landing page says students "enrol and pay" online; the
# schools Q&A sheet (20bz) leaves paying online out on purpose (payment links wait for go-live), so the flyer does too.
MOD_OVERRIDE = {
 ('schools-training', 'en', 'Online enrolment'): 'Students enrol from your website or a WhatsApp link.',
 ('schools-training', 'ar', 'التسجيل عبر الإنترنت'): 'يسجّل الطالب من موقعك أو من رابط واتساب.',
}

F = []
_cache = {}
for src, key, num, photo, wide, phone, wa_en, wa_ar in SERIES:
    if src not in _cache: _cache[src] = _load(src)
    p = _cache[src].P[key]
    fl = dict(slug=key, num=num, photo=photo, src=src, shots=[(wide, 'wide'), (phone, 'phone')], wa_text=wa_en, wa_ar=wa_ar)
    for lang in ('en', 'ar'):
        t = p[lang]
        assert len(t['mods']) == 6, (key, lang)
        mods = [(h, MOD_OVERRIDE.get((key, lang, h), d)) for h, d in t['mods']]
        fl[lang] = dict(tag=t['tag'], h1=t['h1'], lead=t['lead'], feats=mods, proof=PROOF[lang], note=NOTE[lang])
    F.append(fl)

# ---------------------------------------------------------------- overview sheet (item 20bs, 24 Dec 2026)
# One A4 page per language listing all flyers in SERIES (tag, headline, 6 modules read from the landing pages above).
# The "includes" lines reuse the checked services-overview wording (../sales-flyers/content.py OV 'why'); no prices.
OVERVIEW = {
 'en': dict(lbl='Business portals · Overview',
  h1='A business portal <em>built for your industry.</em>',
  lead='Your workflow, your forms and your reports in one portal, in English and Arabic. Each industry below has its own one-page flyer (<span class="ltr">{RANGE}</span>).',
  grid_h='Choose your industry', inc_h='Every portal includes',
  inc=[('English and Arabic', 'Every screen, document and message in both, with proper right-to-left Arabic.'),
       ('Built around you', 'Your workflow, your forms, your reports, not a generic package.'),
       ('Your data, protected', 'Access by role, audit log, daily backups; you own your data.'),
       ('One clear quote', 'A fixed quote in writing, after a free online demo.')],
  more=('Another industry?', 'Tell us how you work and we will show you a portal built around it, in a free online demo.'),
  wa='Hello Global Link, I would like a demo of a business portal.'),
 'ar': dict(lbl='بوابات الأعمال · نظرة عامة',
  h1='بوابة أعمال <em>مصممة لقطاعك.</em>',
  lead='سير عملك ونماذجك وتقاريرك في بوابة واحدة، بالعربية والإنجليزية. لكل قطاع أدناه نشرة خاصة به من صفحة واحدة (<span class="ltr">{RANGE}</span>).',
  grid_h='اختر قطاعك', inc_h='ما تتضمنه كل بوابة',
  inc=[('العربية والإنجليزية', 'كل شاشة ومستند ورسالة باللغتين، مع عربية صحيحة من اليمين إلى اليسار.'),
       ('مصممة حول عملك', 'سير عملك ونماذجك وتقاريرك، لا حزمة جاهزة عامة.'),
       ('بياناتك محمية', 'صلاحيات حسب الدور، وسجل تدقيق، ونسخ احتياطي يومي؛ والبيانات ملك لك.'),
       ('عرض سعر واحد وواضح', 'عرض سعر ثابت ومكتوب، بعد عرض مجاني عبر الإنترنت.')],
  more=('قطاع آخر؟', 'أخبرنا كيف تعمل، وسنعرض لك بوابة مصممة حول عملك في عرض مجاني عبر الإنترنت.'),
  wa='مرحباً، أود عرضاً لبوابة أعمال.'),
}
