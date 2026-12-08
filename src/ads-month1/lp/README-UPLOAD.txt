Global Link - month-1 ad landing pages (built 8 Dec 2026)

UPLOAD (Monday)
1. cPanel > File Manager > public_html. Create a folder named: lp
2. Upload the contents of this zip into public_html/lp/ (4 .html files + img folder).
3. Open and check:
   https://global-link.ae/lp/websites.html      https://global-link.ae/lp/websites-ar.html
   https://global-link.ae/lp/ai-payroll.html    https://global-link.ae/lp/ai-payroll-ar.html

FORM
- The form posts to https://global-link.ae/contact.php (fields: name, company, phone, email, need, message, type, source, channel, campaign, page, gclid).
- If contact.php rejects it, the page automatically opens WhatsApp with the details filled in, so no lead is lost.
- Test once on Monday: submit the form and check the enquiry arrives (email / leads list).

TRACKING (GA4 G-LHDRMET5RN)
- Event "generate_lead" fires on every form submit and every WhatsApp click (plus "whatsapp_click").
- In GA4: Admin > Events > mark generate_lead as a Key event. In Google Ads: Goals > Conversions > Import from GA4 > generate_lead.
- UTM tags and gclid are kept and sent with the form.

NOTES
- The one-page price "from AED 2,500" is shown on the websites page; other packages say "Fixed quote". Remove or change in websites.html if you prefer.
- Pages are standalone (do not change the main site). Screens use sample data only; the AI page names UEC as a client with results you approved.
