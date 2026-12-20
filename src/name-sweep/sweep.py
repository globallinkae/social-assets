"""P10 name sweep (20 Dec 2026) — standing rule from Abrar (20 Dec 2026):
never Abrar's photo, face or likeness in any Global Link video, ad, post or design; never name him or call anyone
"founder" in Global Link material. Client-facing text says "Global Link team" / «فريق جلوبال لينك».
Internal staff instructions (the SOP steps that tell the support team whose calendar to use) may still say "Abrar":
they are not Global Link material shown to clients.

Run from src/name-sweep: python3 sweep.py  (idempotent), then rebuild:
  enquiry-sop: python3 build.py && node render.js            -> v1.1
  online-demo-kit: ./make.sh (or build.py + render.js)       -> v1.2
  sales-kit: python3 build.py && python3 qa.py
  target-lists: python3 build.py (set 1 per-row drafts from messages.md v1.3)
Then: python3 scan.py  (fails if a client-facing file still names Abrar / founder)."""
import pathlib, re
S = pathlib.Path(__file__).resolve().parent.parent
AB_AR = 'الأستاذ محمد أبرار'

def sub(path, pairs, version=None):
    p = S / path; t = p.read_text(encoding='utf-8'); n = t; miss = []
    for a, b in pairs:
        if a in n: n = n.replace(a, b)
        elif b not in n: miss.append(a[:60])
    if version:
        n = re.sub(version[0], version[1], n, count=1, flags=re.M)
    if n != t: p.write_text(n, encoding='utf-8')
    print(path, 'changed' if n != t else 'unchanged', 'MISSING:' if miss else '', miss or '')

# ---- P8 SOP client messages (T1, T1b, T1c, T2, T7) -> v1.1
sub('enquiry-sop/content.py', [
    ("free 20-minute online demo with Muhammad Abrar on Microsoft Teams here:", "free 20-minute online demo with our team on Microsoft Teams here:"),
    ("(20 دقيقة) مع " + AB_AR + " على Microsoft Teams", "(20 دقيقة) مع فريقنا على Microsoft Teams"),
    ("free 20-minute online demo on Microsoft Teams with Muhammad Abrar.", "free 20-minute online demo on Microsoft Teams."),
    ("مدته 20 دقيقة على Microsoft Teams مع " + AB_AR + ".", "مدته 20 دقيقة على Microsoft Teams."),
    ("your free 20-minute online demo with Muhammad Abrar is confirmed:", "your free 20-minute online demo with Global Link is confirmed:"),
    ("لمدة 20 دقيقة مع " + AB_AR + ":", "لمدة 20 دقيقة مع جلوبال لينك:"),
    ("We\\'ll check Muhammad Abrar\\'s schedule for a visit", "We\\'ll check our team\\'s schedule for a visit"),
    ("سنراجع جدول " + AB_AR + " بخصوص الزيارة", "سنراجع جدول فريقنا بخصوص الزيارة"),
    ("V = 'v1.0'", "V = 'v1.1'"),
    ("on Microsoft Teams with '\n           'Muhammad Abrar, in a free slot of his calendar.", "on Microsoft Teams, in a free slot of '\n           'Abrar\\'s calendar (internal: clients only ever see \"Global Link team\")."),
])
sub('enquiry-sop/build.py', [('Global-Link-Enquiry-Log-v1.0.xlsx', 'Global-Link-Enquiry-Log-v1.1.xlsx'),
                             ('Global-Link-Enquiry-to-Meeting-SOP-v1.0.pdf', 'Global-Link-Enquiry-to-Meeting-SOP-v1.1.pdf')])
sub('enquiry-sop/render.js', [('SOP-v1.0.pdf', 'SOP-v1.1.pdf'), ('enquiry-to-meeting SOP v1.0', 'enquiry-to-meeting SOP v1.1')])

# ---- P6 online demo kit -> v1.2 (signatures, intro screen 5 contact line)
sub('online-demo-kit/content.py', [
    ("SIG_EN = 'Muhammad Abrar · Global Link · +971 50 524 2292 · global-link.ae'", "SIG_EN = 'Global Link team · +971 50 524 2292 · global-link.ae'"),
    ("SIG_AR = 'محمد أبرار · جلوبال لينك · \\u200e+971 50 524 2292\\u200e · global-link.ae'", "SIG_AR = 'فريق جلوبال لينك · \\u200e+971 50 524 2292\\u200e · global-link.ae'"),
    ("MAIL_SIG_EN = 'Kind regards,\\nMuhammad Abrar\\nGlobal Link International, Abu Dhabi\\n+971 50 524 2292 · global-link.ae'",
     "MAIL_SIG_EN = 'Kind regards,\\nGlobal Link team\\nGlobal Link International, Abu Dhabi\\n+971 50 524 2292 · info@global-link.ae · global-link.ae'"),
    ("MAIL_SIG_AR = 'مع أطيب التحيات،\\nمحمد أبرار\\nجلوبال لينك إنترناشيونال، أبوظبي\\n\\u200e+971 50 524 2292\\u200e · global-link.ae'",
     "MAIL_SIG_AR = 'مع أطيب التحيات،\\nفريق جلوبال لينك\\nجلوبال لينك إنترناشيونال، أبوظبي\\n\\u200e+971 50 524 2292\\u200e · info@global-link.ae · global-link.ae'"),
    ("contact='Muhammad Abrar · +971 50 524 2292 · global-link.ae'", "contact='Global Link team · +971 50 524 2292 · info@global-link.ae · global-link.ae'"),
    ("contact='محمد أبرار · +971 50 524 2292 · global-link.ae'", "contact='فريق جلوبال لينك · +971 50 524 2292 · info@global-link.ae · global-link.ae'"),
    ("V = 'v1.1'", "V = 'v1.2'"),
    ("# Global Link · P6 Online demo kit (v1.1, 19 Dec 2026)", "# Global Link · P6 Online demo kit (v1.2, 20 Dec 2026 — name sweep: Global Link team sign-off; v1.1, 19 Dec 2026)"),
])
sub('online-demo-kit/render.js', [('Online-Demo-Kit-v1.1.pdf', 'Online-Demo-Kit-v1.2.pdf'), ('online demo kit v1.1', 'online demo kit v1.2')])

# ---- sales follow-up kit PDF footer note
sub('sales-kit/build.py', [('<br>Muhammad Abrar · Global Link · +971 50 524 2292 · global-link.ae</div>',
                            '<br>Global Link team · +971 50 524 2292 · info@global-link.ae · global-link.ae</div>')])
