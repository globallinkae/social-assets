"""P7 email signature block (EN + AR) with the online-demo booking link. python3 signature.py -> dist/
Legal name stays Global Link International LLC until Abrar says to switch (rebrand rule 8 Dec)."""
import pathlib
B = '{BOOKING_URL}'
D = pathlib.Path(__file__).parent / 'dist'; D.mkdir(exist_ok=True)
TXT_EN = f"""Muhammad Abrar
Global Link International LLC · Abu Dhabi, UAE
+971 50 524 2292 · global-link.ae
Book a free 20-minute online demo (Microsoft Teams): {B}"""
TXT_AR = f"""محمد أبرار
جلوبال لينك إنترناشيونال · أبوظبي، الإمارات
\u200e+971 50 524 2292\u200e · global-link.ae
احجزوا عرضاً توضيحياً مجانياً عبر الإنترنت مدته 20 دقيقة على Microsoft Teams:
{B}"""
F = "font-family:Segoe UI,Arial,sans-serif"
def block(lang):
    rtl = lang == 'ar'
    d = 'rtl' if rtl else 'ltr'; al = 'right' if rtl else 'left'
    name, co = ('محمد أبرار', 'جلوبال لينك إنترناشيونال · أبوظبي، الإمارات') if rtl else ('Muhammad Abrar', 'Global Link International LLC · Abu Dhabi, UAE')
    btn = 'احجزوا عرضاً توضيحياً مجانياً مدته 20 دقيقة · Microsoft Teams' if rtl else 'Book a free 20-minute online demo · Microsoft Teams'
    return f"""<table dir="{d}" cellpadding="0" cellspacing="0" style="{F};font-size:13px;color:#1B2333;text-align:{al};border-collapse:collapse">
<tr><td style="border-{'right' if rtl else 'left'}:4px solid #5B2EE0;padding:2px 12px">
<div style="font-size:15px;font-weight:700;color:#0B1330">{name}</div>
<div style="color:#5B6478">{co}</div>
<div style="margin-top:4px"><a href="tel:+971505242292" style="color:#1B2333;text-decoration:none" dir="ltr">+971 50 524 2292</a> · <a href="https://global-link.ae" style="color:#5B2EE0;text-decoration:none">global-link.ae</a></div>
<div style="margin-top:8px"><a href="{B}" style="display:inline-block;background:#5B2EE0;color:#ffffff;text-decoration:none;font-weight:700;padding:7px 14px;border-radius:6px">{btn}</a></div>
</td></tr></table>"""
(D / 'email-signature-en.txt').write_text(TXT_EN + '\n', encoding='utf-8')
(D / 'email-signature-ar.txt').write_text(TXT_AR + '\n', encoding='utf-8')
(D / 'email-signature-en.html').write_text(block('en'), encoding='utf-8')
(D / 'email-signature-ar.html').write_text(block('ar'), encoding='utf-8')
page = f"""<!doctype html><html lang=en><head><meta charset=utf-8><title>Email signature preview</title></head><body style="{F};max-width:760px;margin:30px auto;padding:0 16px;color:#1B2333">
<h2>Global Link · email signature with the online-demo link</h2>
<p>For Outlook (Microsoft 365, abrar@): open this file in a browser, select one block, copy, then Outlook → Settings → Mail → Compose and reply → Email signature → paste. Replace <code>{B}</code> with the Microsoft Bookings page link first (P8). Nothing has been changed in Outlook.</p>
<h3>English</h3>{block('en')}<h3 style="margin-top:28px">Arabic</h3>{block('ar')}
<h3 style="margin-top:28px">Bilingual (for clients who write in Arabic)</h3>{block('en')}<div style="height:10px"></div>{block('ar')}
<h3 style="margin-top:28px">Plain text (WhatsApp Business profile, plain-text email)</h3><pre style="background:#F6F7FB;padding:12px;border-radius:8px">{TXT_EN}</pre><pre dir=rtl style="background:#F6F7FB;padding:12px;border-radius:8px;text-align:right">{TXT_AR}</pre>
</body></html>"""
(D / 'email-signature-preview.html').write_text(page, encoding='utf-8')
print('ok')
