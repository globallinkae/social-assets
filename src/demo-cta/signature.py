"""P7 email signature block (EN + AR), v1.1 (20 Dec 2026). python3 signature.py -> dist/
- No booking link (Abrar 19 Dec 22:06): the button asks for a free 20-minute online demo by email to info@global-link.ae;
  the Global Link support team confirms a time, Monday to Thursday.
- Rule 20 Dec: Abrar is never named in Global Link material -> signed "Global Link team".
- Legal name Global Link Technology Solutions L.L.C – S.P.C, licence CN-6932282 (switched 22 Dec 2026)."""
import pathlib, urllib.parse
D = pathlib.Path(__file__).parent / 'dist'; D.mkdir(exist_ok=True)
INFO = 'info@global-link.ae'
MAILTO = 'mailto:' + INFO + '?subject=' + urllib.parse.quote('Online demo request')
MAILTO_AR = 'mailto:' + INFO + '?subject=' + urllib.parse.quote('طلب عرض توضيحي عبر الإنترنت')
TXT_EN = f"""Global Link team
Global Link Technology Solutions L.L.C – S.P.C · Abu Dhabi, UAE
+971 50 524 2292 · {INFO} · global-link.ae
Request a free 20-minute online demo (Microsoft Teams): reply to this email — online demos Monday to Thursday."""
TXT_AR = f"""فريق جلوبال لينك
جلوبال لينك لحلول تقنية المعلومات · أبوظبي، الإمارات
\u200e+971 50 524 2292\u200e · {INFO} · global-link.ae
اطلبوا عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة على Microsoft Teams بالرد على هذه الرسالة، والعروض من الإثنين إلى الخميس."""
F = "font-family:Segoe UI,Arial,sans-serif"
def block(lang):
    rtl = lang == 'ar'
    d = 'rtl' if rtl else 'ltr'; al = 'right' if rtl else 'left'
    name, co = ('فريق جلوبال لينك', 'جلوبال لينك لحلول تقنية المعلومات · أبوظبي، الإمارات') if rtl else ('Global Link team', 'Global Link Technology Solutions L.L.C – S.P.C · Abu Dhabi, UAE')
    btn = 'اطلبوا عرضاً توضيحياً مجانياً مدته 20 دقيقة · Microsoft Teams' if rtl else 'Request a free 20-minute online demo · Microsoft Teams'
    hours = 'العروض التوضيحية عبر الإنترنت من الإثنين إلى الخميس' if rtl else 'Online demos Monday to Thursday'
    href = MAILTO_AR if rtl else MAILTO
    return f"""<table dir="{d}" cellpadding="0" cellspacing="0" style="{F};font-size:13px;color:#1B2333;text-align:{al};border-collapse:collapse">
<tr><td style="border-{'right' if rtl else 'left'}:4px solid #5B2EE0;padding:2px 12px">
<div style="font-size:15px;font-weight:700;color:#0B1330">{name}</div>
<div style="color:#5B6478">{co}</div>
<div style="margin-top:4px"><a href="tel:+971505242292" style="color:#1B2333;text-decoration:none" dir="ltr">+971 50 524 2292</a> · <a href="mailto:{INFO}" style="color:#5B2EE0;text-decoration:none">{INFO}</a> · <a href="https://global-link.ae" style="color:#5B2EE0;text-decoration:none">global-link.ae</a></div>
<div style="margin-top:8px"><a href="{href}" style="display:inline-block;background:#5B2EE0;color:#ffffff;text-decoration:none;font-weight:700;padding:7px 14px;border-radius:6px">{btn}</a></div>
<div style="margin-top:4px;color:#5B6478;font-size:12px">{hours}</div>
</td></tr></table>"""
(D / 'email-signature-en.txt').write_text(TXT_EN + '\n', encoding='utf-8')
(D / 'email-signature-ar.txt').write_text(TXT_AR + '\n', encoding='utf-8')
(D / 'email-signature-en.html').write_text(block('en'), encoding='utf-8')
(D / 'email-signature-ar.html').write_text(block('ar'), encoding='utf-8')
page = f"""<!doctype html><html lang=en><head><meta charset=utf-8><title>Email signature preview</title></head><body style="{F};max-width:760px;margin:30px auto;padding:0 16px;color:#1B2333">
<h2>Global Link · email signature v1.1 (online demo request)</h2>
<p>For Outlook (Microsoft 365): open this file in a browser, select one block, copy, then Outlook → Settings → Mail → Compose and reply → Email signature → paste. No booking link: the button opens an email to {INFO} with the subject "Online demo request", and the Global Link support team confirms a time (Monday to Thursday). Signed "Global Link team" (no personal name). Nothing has been changed in Outlook.</p>
<h3>English</h3>{block('en')}<h3 style="margin-top:28px">Arabic</h3>{block('ar')}
<h3 style="margin-top:28px">Bilingual (for clients who write in Arabic)</h3>{block('en')}<div style="height:10px"></div>{block('ar')}
<h3 style="margin-top:28px">Plain text (WhatsApp Business profile, plain-text email)</h3><pre style="background:#F6F7FB;padding:12px;border-radius:8px;white-space:pre-wrap">{TXT_EN}</pre><pre dir=rtl style="background:#F6F7FB;padding:12px;border-radius:8px;text-align:right;white-space:pre-wrap">{TXT_AR}</pre>
</body></html>"""
(D / 'email-signature-preview.html').write_text(page, encoding='utf-8')
print('ok')
