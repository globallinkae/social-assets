"""Item 20cq (27 Dec 2026): one voice in the Arabic of the website flyers W1–W13 + overview.

The flyers speak to the owner in the singular (headline «موقع لحضانتك», lead «مشاريعك», CTA band «اطلب … معك»,
«ماذا تحصل عليه»), but some feature lines and the overview's closing card switched to the plural «-كم / -ون».
Same rule as the month-1 ad copy (ads-month1/ar_fixes_m1.py "one voice"): one form of address per piece —
here the singular, because the headline, lead and CTA band already use it. English unchanged.
Run from this folder: python3 ar_voice_20cq.py  (idempotent; exits if a pair matches 0 or 2+ times).
"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
FIXES = [
 # W1 nurseries
 ('content.py', 'وكيف تحافظون على سلامة الأطفال', 'وكيف تحافظ على سلامة الأطفال'),
 # W2 contracting
 ("('طريقة عملكم'", "('طريقة عملك'"),
 ('content.py', 'نهجكم في الصحة والسلامة والبيئة', 'نهجك في الصحة والسلامة والبيئة'),
 # W3 clinics
 ('content.py', 'يجدكم المراجعون في جوجل', 'يجدك المراجعون في جوجل'),
 ('content.py', 'مع أطبائكم وخدماتكم', 'مع أطبائك وخدماتك'),
 # W6 cleaning
 ('content.py', 'وتردّون بعرض سعر ثابت', 'وتردّ بعرض سعر ثابت'),
 ('content.py', 'والتزامكم بجودة الخدمة', 'والتزامك بجودة الخدمة'),
 # W7 salon & spa
 ('content.py', 'صور أعمالكم ومكانكم', 'صور أعمالك ومكانك'),
 # W8 gym
 ('content.py', 'وجدولكم الأسبوعي', 'وجدولك الأسبوعي'),
 ('content.py', 'مدرّبوكم وتخصصاتهم وخيارات العضوية لديكم', 'مدرّبوك وتخصصاتهم وخيارات العضوية لديك'),
 # W9 logistics
 ('content.py', 'على خطوطكم وخدماتكم', 'على خطوطك وخدماتك'),
 ('content.py', 'خطوطكم والإمارات التي تغطونها، مع رابط لصفحة التتبع لديكم', 'خطوطك والإمارات التي تغطيها، مع رابط لصفحة التتبع لديك'),
 # W11 IT companies
 ('content.py', 'شراكاتكم مع الموردين، ومهندسوكم المعتمدون، وطريقة عمل مكتب الدعم لديكم',
                'شراكاتك مع الموردين، ومهندسوك المعتمدون، وطريقة عمل مكتب الدعم لديك'),
 # W12 marine
 ('content.py', 'على قدراتكم', 'على قدراتك'),
 ('content.py', 'ومرافقكم، ونهجكم في السلامة', 'ومرافقك، ونهجك في السلامة'),
 # W13 training centres
 ('content.py', 'مدربوكم وقاعاتكم التدريبية', 'مدربوك وقاعاتك التدريبية'),
 # Overview closing card
 ('content.py', 'حدّثونا عن عملكم، وسنعرض لكم مواقع نموذجية مشابهة', 'حدّثنا عن عملك، وسنعرض لك مواقع نموذجية مشابهة'),
]
FIXES = [f if len(f) == 3 else ('content.py',) + f for f in FIXES]

def main():
    n = 0
    for f, old, new in FIXES:
        p = os.path.join(D, f); s = open(p, encoding='utf-8').read()
        if new in s and old not in s: continue
        c = s.count(old)
        if c != 1: sys.exit(f'{f}: expected 1 match, found {c}: {old}')
        open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
    print(f'applied {n} of {len(FIXES)} fixes')

if __name__ == '__main__': main()
