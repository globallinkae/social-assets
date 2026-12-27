"""Item 20cr (27 Dec 2026): one voice (singular) in the Arabic of the sales flyers and the portal flyers overview.
English unchanged. Idempotent; exits if a pair matches 0 or 2+ times. Run from src/: python3 ar-voice/fix_20cr.py"""
import os, sys
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXES = [
 # sales flyer 01 (one-page website) lead — same singular as its headline and the CTA band
 ('sales-flyers/content.py', 'من أنتم، وماذا تقدّمون، وأعمالكم، وكيف يتواصل معكم.', 'من أنت، وماذا تقدّم، وأعمالك، وكيف يتواصل معك.'),
 # portal flyers overview, closing card "Another industry?"
 ('portal-flyers/content.py', 'أخبرونا كيف تعملون، وسنعرض لكم بوابة مصممة حول عملكم في عرض مجاني عبر الإنترنت.',
                              'أخبرنا كيف تعمل، وسنعرض لك بوابة مصممة حول عملك في عرض مجاني عبر الإنترنت.'),
]
n = 0
for f, old, new in FIXES:
    p = os.path.join(S, f); s = open(p, encoding='utf-8').read()
    if new in s and old not in s: continue
    if s.count(old) != 1: sys.exit(f'{f}: expected 1 match, found {s.count(old)}: {old}')
    open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
print(f'applied {n} of {len(FIXES)} fixes')
