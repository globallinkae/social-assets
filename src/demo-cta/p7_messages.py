"""P7 (19 Dec 2026): every call to action -> "Book a free 20-minute online demo (Microsoft Teams)" with {BOOKING_URL}.
Part 1: target-list first-message drafts (sets 1-5 messages.md) and the sales follow-up kit (content.py -> v1.5).
Run once from src/demo-cta: python3 p7_messages.py  (idempotent: skips text that already has the booking link)."""
import re, pathlib
B = '{BOOKING_URL}'
R = pathlib.Path(__file__).resolve().parent.parent
EN_LINK = 'Book a time that suits you: ' + B
AR_LINK = 'احجزوا الوقت المناسب لكم من هنا: ' + B

def en_line(l):
    if B in l or not re.search(r'20-minute (demo|call)', l): return l
    l = l.replace(' at a time that suits you?', '?')
    l = re.sub(r' next week, online or at [^?]+\?', '?', l).replace('20-minute demo next week?', '20-minute demo?').replace('20-minute call next week?', '20-minute call?')
    l = l.replace('20-minute demo', '20-minute online demo on Microsoft Teams').replace('20-minute call', '20-minute online call on Microsoft Teams')
    i = l.index('Microsoft Teams'); j = l.index('?', i) + 1
    rest = l[j:].strip()
    return l[:j] + '\n' + EN_LINK + ('\n' + rest if rest else '')

def ar_line(l):
    if B in l or not re.search(r'(عرض توضيحي|اتصال) لمدة 20 دقيقة', l): return l
    l = l.replace(' في الوقت الذي تختارونه؟', '؟')
    l = l.replace('عرض توضيحي لمدة 20 دقيقة', 'عرض توضيحي عبر الإنترنت لمدة 20 دقيقة على Microsoft Teams').replace('اتصال لمدة 20 دقيقة', 'اتصال عبر الإنترنت لمدة 20 دقيقة على Microsoft Teams')
    i = l.index('Microsoft Teams'); j = l.index('؟', i) + 1
    rest = l[j:].strip()
    return l[:j] + '\n' + AR_LINK + ('\n' + rest if rest else '')

changed = {}
for d in ['target-lists', 'target-lists-2', 'target-lists-3', 'target-lists-4', 'target-lists-5']:
    p = R / d / 'messages.md'; t = p.read_text(encoding='utf-8')
    n = '\n'.join(ar_line(en_line(l)) for l in t.split('\n'))
    n = n.replace('Abrar sends every message himself after checking the company.',
                  'Abrar sends every message himself after checking the company. Since 19 Dec every draft offers a 20-minute online demo on Microsoft Teams with the booking link ' + B + ' (fill in once the Microsoft Bookings page exists).', 1)
    if n != t: p.write_text(n, encoding='utf-8'); changed[str(p.relative_to(R))] = n.count(B)

# sales follow-up kit
p = R / 'sales-kit' / 'content.py'; t = p.read_text(encoding='utf-8')
REP = [
 ('VERSION = "v1.4 · 18 Dec 2026"', 'VERSION = "v1.5 · 19 Dec 2026"'),
 ('("Demo booked", "Date and time agreed. Send the calendar invite and the confirmation message."),',
  '("Demo booked", "Booked through Microsoft Bookings (the Teams link and reminders go out automatically). Send the WhatsApp confirmation from the online demo kit."),'),
 ("Would a 20-minute demo this week or next suit you? I'm happy to fit around your schedule, online or at your office.",
  "Would a 20-minute online demo on Microsoft Teams suit you? Book a time that suits you here: " + B),
 ('هل يناسبكم عرض توضيحي مدته 20 دقيقة هذا الأسبوع أو الأسبوع القادم؟ نرتّب الموعد حسب وقتكم، عبر الإنترنت أو في مكتبكم.',
  'هل يناسبكم عرض توضيحي عبر الإنترنت مدته 20 دقيقة على Microsoft Teams؟ يمكنكم حجز الوقت المناسب لكم من هنا: ' + B),
 ("If it's easier, reply with a day and time that suits you and I'll send a calendar invite for a 20-minute demo.",
  "If it's easier, book a free 20-minute online demo on Microsoft Teams at a time that suits you: " + B),
 ('I can go through it in 15 minutes with you and whoever else will decide — online or at your office.',
  'I can go through it in 15 minutes on Microsoft Teams with you and whoever else will decide. Pick a time here: ' + B),
 ('يمكنني شرحه في 15 دقيقة لكم ولمن سيشارك في القرار، عبر الإنترنت أو في مكتبكم.',
  'يمكنني شرحه في 15 دقيقة عبر Microsoft Teams لكم ولمن سيشارك في القرار. اختاروا الوقت المناسب من هنا: ' + B),
 ('Would Tuesday or Wednesday suit you?', 'You can book a 20-minute online slot on Microsoft Teams that suits you: ' + B),
 ('هل يناسبكم يوم الثلاثاء أو الأربعاء؟', 'يمكنكم حجز موعد مدته 20 دقيقة عبر Microsoft Teams في الوقت الذي يناسبكم: ' + B),
 ('"Phone on silent, camera on for online calls, a clean browser with no other client tabs."',
  '"Microsoft Teams ready: camera and screen share tested, phone on silent, notifications off, a clean browser with no other client tabs (full checklist in the online demo kit)."'),
]
miss = []
for a, b in REP:
    if a in t: t = t.replace(a, b)
    elif b not in t: miss.append(a[:60])
p.write_text(t, encoding='utf-8'); changed['sales-kit/content.py'] = t.count(B)
print(changed); print('MISSING:', miss)
