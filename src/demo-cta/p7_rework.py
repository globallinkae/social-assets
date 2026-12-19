"""P7 rework (20 Dec 2026) after Abrar's 22:06 / 22:09 flow change (19 Dec) and the 20 Dec standing rule.
- No public booking link: every {BOOKING_URL} goes. The ask becomes "a free 20-minute online demo on Microsoft Teams —
  reply with a day that suits you (Monday to Thursday) and our team will send the invite".
- 20 Dec rule: Abrar is never named in Global Link material -> client-facing sign-offs read "Global Link team".
Covers target-list first-message drafts sets 1-5 (messages.md) and the sales follow-up kit (content.py -> v1.6).
Run once from src/demo-cta: python3 p7_rework.py  (idempotent). Then: signature.py, ../sales-kit/build.py + qa.py, ../target-msg-qa/qa.py."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
B = '{BOOKING_URL}'
EN_ASK = 'Reply with a day that suits you (Monday to Thursday) and our team will send the invite.'
AR_ASK = 'أخبرونا بيوم يناسبكم (من الإثنين إلى الخميس) وسيرسل لكم فريقنا الدعوة.'

MSG_REP = [
    ('Book a time that suits you: ' + B, EN_ASK),
    ('احجزوا الوقت المناسب لكم من هنا: ' + B, AR_ASK),
    ('Could I show you a 20-minute online demo', 'Could we show you a free 20-minute online demo'),
    ('Could we have a 20-minute online call on Microsoft Teams?', 'Could we have a free 20-minute online call on Microsoft Teams?'),
    ('I can show a live demo.', 'We can show a live demo.'),
    ('عرض توضيحي عبر الإنترنت لمدة 20 دقيقة', 'عرض توضيحي مجاني عبر الإنترنت لمدة 20 دقيقة'),
    ('اتصال عبر الإنترنت لمدة 20 دقيقة', 'اتصال مجاني عبر الإنترنت لمدة 20 دقيقة'),
    ('This is Muhammad Abrar from Global Link International in Abu Dhabi.', 'This is Global Link International in Abu Dhabi.'),
    ("I'm Muhammad Abrar from Global Link International in Abu Dhabi.", 'We are Global Link International in Abu Dhabi.'),
    ('معكم محمد أبرار من جلوبال لينك إنترناشيونال في أبوظبي.', 'معكم جلوبال لينك إنترناشيونال في أبوظبي.'),
    ('Muhammad Abrar · Global Link · global-link.ae', 'Global Link team · global-link.ae'),
    ('محمد أبرار · جلوبال لينك · global-link.ae', 'فريق جلوبال لينك · global-link.ae'),
    ('Kind regards,\nMuhammad Abrar\n', 'Kind regards,\nGlobal Link team\n'),
    ("just let me know and I won't message again", "just let us know and we won't message again"),
    ("just tell me and I won't message again", "just tell us and we won't message again"),
    ('يكفي أن تخبروني ولن أراسلكم مجدداً', 'يكفي أن تخبرونا ولن نراسلكم مجدداً'),
    ('- Sign-off everywhere: Muhammad Abrar · Global Link International, Abu Dhabi · +971 50 524 2292 · global-link.ae',
     '- Sign-off everywhere: Global Link team · Global Link International, Abu Dhabi · +971 50 524 2292 · global-link.ae (20 Dec rule: never name Abrar in Global Link material).'),
]
NOTE_OLD = re.compile(r'Since 19 Dec every draft offers a 20-minute online demo on Microsoft Teams with the booking link \{BOOKING_URL\} \(fill in once the Microsoft Bookings page exists\)\.')
NOTE_NEW = ('Since 20 Dec (v1.3) every draft offers a free 20-minute online demo on Microsoft Teams: the prospect replies with a day '
            '(Monday to Thursday) and the Global Link support team sends the Teams invitation (enquiry-to-meeting SOP). '
            'No booking link in first messages.')

changed = {}
for d in ['target-lists', 'target-lists-2', 'target-lists-3', 'target-lists-4', 'target-lists-5']:
    p = R / d / 'messages.md'; t = p.read_text(encoding='utf-8'); n = t
    for a, b in MSG_REP: n = n.replace(a, b)
    n = NOTE_OLD.sub(NOTE_NEW, n)
    n = re.sub(r'^(# Global Link · first-message drafts[^(]*\()v1\.2, 18 Dec 2026', r'\1v1.3, 20 Dec 2026 — online demo request, team sign-off; v1.2, 18 Dec 2026', n, count=1, flags=re.M)
    if n != t: p.write_text(n, encoding='utf-8')
    changed[d] = dict(booking=n.count(B), abrar_client=len(re.findall(r'Muhammad Abrar|محمد أبرار', n)))

# ---------------------------------------------------------------- sales follow-up kit -> v1.6
p = R / 'sales-kit' / 'content.py'; t = p.read_text(encoding='utf-8')
REP = [
 ('VERSION = "v1.5 · 19 Dec 2026"', 'VERSION = "v1.6 · 20 Dec 2026"'),
 ('Sign-off: Muhammad Abrar · Global Link."""', 'Sign-off: Global Link team (20 Dec rule: Abrar is never named in Global Link material)."""'),
 ('SIGN_EN = "Muhammad Abrar · Global Link · +971 50 524 2292 · global-link.ae"', 'SIGN_EN = "Global Link team · +971 50 524 2292 · global-link.ae"'),
 ('SIGN_AR = "محمد أبرار · جلوبال لينك · ‎+971 50 524 2292‎ · global-link.ae"', 'SIGN_AR = "فريق جلوبال لينك · ‎+971 50 524 2292‎ · global-link.ae"'),
 ('EMAIL_SIGN = "Kind regards,\\nMuhammad Abrar\\nGlobal Link International, Abu Dhabi\\n+971 50 524 2292 · global-link.ae"',
  'EMAIL_SIGN = "Kind regards,\\nGlobal Link team\\nGlobal Link International, Abu Dhabi\\n+971 50 524 2292 · info@global-link.ae · global-link.ae\\nOnline demos Monday to Thursday"'),
 ('("Demo booked", "Booked through Microsoft Bookings (the Teams link and reminders go out automatically). Send the WhatsApp confirmation from the online demo kit."),',
  '("Demo booked", "The Global Link support team has scheduled the Teams call (private Bookings link or Teams invitation from Abrar\'s calendar, Monday to Thursday 10:00–15:00; see the enquiry-to-meeting SOP). Confirmation and reminder come from the SOP messages."),'),
 ('Would a 20-minute online demo on Microsoft Teams suit you? Book a time that suits you here: ' + B,
  'Would a free 20-minute online demo on Microsoft Teams suit you? ' + EN_ASK),
 ('هل يناسبكم عرض توضيحي عبر الإنترنت مدته 20 دقيقة على Microsoft Teams؟ يمكنكم حجز الوقت المناسب لكم من هنا: ' + B,
  'هل يناسبكم عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams؟ ' + AR_ASK),
 ("If it's easier, book a free 20-minute online demo on Microsoft Teams at a time that suits you: " + B,
  "If it's easier, we can show you in a free 20-minute online demo on Microsoft Teams — reply with a day that suits you (Monday to Thursday) and our team will send the invite."),
 ('I can go through it in 15 minutes on Microsoft Teams with you and whoever else will decide. Pick a time here: ' + B,
  'I can go through it in 15 minutes on Microsoft Teams with you and whoever else will decide. Reply with a day from Monday to Thursday that suits you and our team will send the invitation.'),
 ('يمكنني شرحه في 15 دقيقة عبر Microsoft Teams لكم ولمن سيشارك في القرار. اختاروا الوقت المناسب من هنا: ' + B,
  'يمكنني شرحه في 15 دقيقة عبر Microsoft Teams لكم ولمن سيشارك في القرار. أخبروني بيوم يناسبكم من الإثنين إلى الخميس وسيرسل لكم فريقنا الدعوة.'),
 ('You can book a 20-minute online slot on Microsoft Teams that suits you: ' + B,
  'A free 20-minute online demo on Microsoft Teams works well for this — reply with a day that suits you (Monday to Thursday) and our team will send the invite.'),
 ('يمكنكم حجز موعد مدته 20 دقيقة عبر Microsoft Teams في الوقت الذي يناسبكم: ' + B,
  'ويناسب ذلك عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams، ' + AR_ASK),
 # sequence C: website enquiries are now answered by the support team; the form already asks the qualifying questions (22:09)
 ("Hello {name}, thank you for contacting Global Link about a website. I'm Muhammad Abrar. To suggest the right option, could you tell me: what does your business do, and do you have a website today (link)? Our one-page websites start from AED 2,500, in English and Arabic. Happy to call you if that's easier.\\n",
  "Hello {name}, thank you for contacting Global Link about a website. To suggest the right option, could you tell us what your business does and whether you have a website today (link)? (If you used our enquiry form, we already have this.) Our one-page websites start from AED 2,500, in English and Arabic. We can also show you examples in a free 20-minute online demo on Microsoft Teams — reply with a day that suits you (Monday to Thursday) and our team will send the invite.\\n"),
 ('مرحباً {name}، شكراً لتواصلكم مع جلوبال لينك بخصوص الموقع الإلكتروني. معكم محمد أبرار. حتى أقترح عليكم الخيار المناسب، هل يمكنكم إخباري بنشاط شركتكم، وهل لديكم موقع حالياً (الرابط)؟ تبدأ مواقع الصفحة الواحدة لدينا من 2,500 درهم، بالعربية والإنجليزية. ويسعدني الاتصال بكم إن كان ذلك أسهل.\\n',
  'مرحباً {name}، شكراً لتواصلكم مع جلوبال لينك بخصوص الموقع الإلكتروني. حتى نقترح عليكم الخيار المناسب، هل يمكنكم إخبارنا بنشاط شركتكم، وهل لديكم موقع حالياً (الرابط)؟ (إن استخدمتم نموذج الاستفسار، فهذه المعلومات لدينا بالفعل.) تبدأ مواقع الصفحة الواحدة لدينا من 2,500 درهم، بالعربية والإنجليزية. ويمكننا أيضاً أن نريكم أمثلة في عرض توضيحي مجاني عبر الإنترنت مدته 20 دقيقة على Microsoft Teams، ' + AR_ASK + '\\n'),
 ('dict(day="Within 1 working hour", goal="Reply fast; one question; offer a call."',
  'dict(day="Within 2 working hours (support team)", goal="Reply fast; one question only if the form did not carry it; offer the online demo."'),
]
miss = []
for a, b in REP:
    if a in t: t = t.replace(a, b)
    elif b not in t: miss.append(a[:70])
p.write_text(t, encoding='utf-8')
changed['sales-kit'] = dict(booking=t.count(B), abrar_sign=len(re.findall(r'Muhammad Abrar|محمد أبرار', t)))
print(changed); print('MISSING:', miss)
