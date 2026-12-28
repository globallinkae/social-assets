"""Item 20cu (28 Dec 2026): Arabic one voice (singular "you") in the website demo set (v2.4) and the starter-kit presets (v1.13).

Found by check_sites.py over the BUILT pages: two sites mixed singular («احجز زيارة», «يصلك يوم طفلك», «احجز طاولة») with plural.
Only these strings change; English is untouched. Run once from src/: python3 ar-voice/fix_20cu.py (idempotent)."""
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
FIXES = {
    'website-demos/sites_a.py': [   # Little Lanterns Nursery
        ("'تفضّلوا بزيارتنا'", "'تفضّل بزيارتنا'"),
        ('تعرّفوا على المعلمات وشاهدوا الصفوف واسألوا ما تشاؤون.', 'تعرّف على المعلمات وشاهد الصفوف واسأل ما تشاء.'),
        ("'زورونا أو تواصلوا معنا'", "'زرنا أو تواصل معنا'"),
        ('للزيارة اختاروا صباح أحد أيام العمل.', 'للزيارة اختر صباح أحد أيام العمل.'),
    ],
    'website-demos/sites_b.py': [   # Saffron & Salt
        ("'لديكم مناسبة؟'", "'لديك مناسبة؟'"),
        ('اسألوا عن صيد اليوم.', 'اسأل عن صيد اليوم.'),
    ],
    'starter-onepage/presets.py': [
        ('يصلكم منا خبر كل يوم', 'يصلك منا خبر كل يوم'),                     # nursery about
        ("cta_h='تفضلوا بزيارتنا', cta_p='احجزوا زيارة وتعرّفوا على المعلمات، وسنريكم الغرف ونجيب عن كل أسئلتكم.'",
         "cta_h='تفضّل بزيارتنا', cta_p='احجز زيارة وتعرّف على المعلمات، وسنريك الغرف ونجيب عن كل أسئلتك.'"),
        ('واسألونا عن أطباق اليوم.', 'واسألنا عن أطباق اليوم.'),             # restaurant services
    ],
}
for rel, pairs in FIXES.items():
    p = os.path.join(D, rel); s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        if n == 0 and new in s: continue
        assert n >= 1, (rel, old)
        s = s.replace(old, new); print(f'{rel}: {n} × {old[:30]}… → {new[:30]}…')
    open(p, 'w', encoding='utf-8').write(s)
