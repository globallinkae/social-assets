"""Item 20ba (20 Dec 2026): social image drafts -> the 19 Dec request flow.

Abrar 19 Dec 22:06/22:09: no self-booking by clients. Call to action =
"Request a free 20-minute online demo (Microsoft Teams) - our team will confirm a time
with you" (Monday to Thursday). This replaces every "Book a ... demo" / "book a ... call" /
«احجز عرضاً ...» line in the social IMAGE drafts (January 2027 set, bridge set 25 Dec - 3 Jan,
AI timesheet-pack posts). Videos (voice-over) are a later part.
Run once from src/: python3 social-cta-v2/apply.py  (idempotent; exits 1 if a pair is missing).
"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
REQ_IG = 'Request a free 20-minute online demo — link in bio.'
REQ_LI = ('Request a free 20-minute online demo on Microsoft Teams: https://global-link.ae — '
          'our team will confirm a time with you, Monday to Thursday.')
REQ_AR = 'اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة — الرابط في البايو.'
FOOT_OLD, FOOT_NEW = "foot='Book a free 20-minute demo · '", "foot='Request a free 20-minute online demo · '"
PAIRS = {
 'social-jan2027/content.py': [
   ('احجز عرضًا مجانيًا لمدة 20 دقيقة — الرابط في البايو.', REQ_AR, 1),
   ('Book a free 20-minute demo: https://global-link.ae', REQ_LI, 3),
   ('Book your demo — link in bio.', REQ_IG, 1),
   ('Book a demo — link in bio.', REQ_IG, 2),
   (FOOT_OLD, FOOT_NEW, 2),
   ('Book your free demo on WhatsApp — link in bio.',
    'Request your free 20-minute online demo on Microsoft Teams — form or WhatsApp, link in bio. '
    'Our team will confirm a time with you, Monday to Thursday.', 1),
 ],
 'social-bridge-dec/content.py': [
   ('نظام من جلوبال لينك. احجز عرضًا مجانيًا لمدة 20 دقيقة — الرابط في البايو.', 'نظام من جلوبال لينك. ' + REQ_AR, 1),
   ('احجز عرضًا مجانيًا — الرابط في البايو.', REQ_AR, 1),
   ("sub='Pick your business type in the live demo · book a free 20-minute call'",
    "sub='Pick your business type in the live demo · request a free <span style="white-space:nowrap">20-minute</span> online demo'", 1),
   ("Then book a free 20-minute call and we'll show you a system like yours running.",
    "Then request a free 20-minute online demo on Microsoft Teams and we'll show you a system like yours running.", 1),
   ('Then book a free 20-minute call: we show a system like yours running and answer your questions.',
    'Then request a free 20-minute online demo on Microsoft Teams — our team will confirm a time with you, Monday to Thursday. '
    'We show a system like yours running and answer your questions.', 1),
 ],
 'social-ai-pack/content.py': [
   ('Book a free demo — link in bio.', REQ_IG, 1),
   ('Book a free 20-minute demo: https://global-link.ae', REQ_LI, 1),
   ('احجز عرضاً مجانياً — الرابط في البايو.', REQ_AR, 1),
 ],
}
bad = 0
for f, pairs in PAIRS.items():
    p = os.path.join(D, f); s = open(p, encoding='utf-8').read(); o = s
    for old, new, n in pairs:
        c = s.count(old)
        if c == n: s = s.replace(old, new)
        elif c == 0 and new in s: pass          # already applied
        else: print(f'{f}: expected {n}x, found {c}x: {old[:60]}'); bad += 1
    if s != o: open(p, 'w', encoding='utf-8').write(s); print('patched', f)
sys.exit(1 if bad else 0)
