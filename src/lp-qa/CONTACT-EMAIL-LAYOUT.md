# Enquiry email layout v2 — what contact.php should send (landing pages v2.1, 20 Dec 2026)

BUILD ONLY. Nothing on the server was changed. Installing this is a server change and needs Abrar's OK.

## Where it goes
- To: **info@global-link.ae** (the support team reads it; Abrar is not on it — booked demos reach him through his calendar, per the P8 SOP).
- From: `Global Link website <no-reply@global-link.ae>` · Reply-To: the client's email when it is valid (so "Reply" answers the client).
- One email per enquiry, plain text + HTML. No password or SMTP secret in the code.

## Subject (read at a glance in the inbox)
`<Demo request | VISIT request | Website quote request> · <industry> · <company or name> (<Online demo | Office visit>) · LP <page type>`
Example: `Demo request · Nursery · Sunrise Kids Nursery (Online demo) · LP nurseries`

## Body — answers in this order (same as the enquiry log)
| Label in the email | Form field | Notes |
|---|---|---|
| Name | name | required on the page |
| Company | company | |
| Industry | industry | pre-filled with the page's industry, visitor can change it |
| Number of staff / children | size | only on pages whose "need" list does not already ask the size |
| What they need | need | page-specific list |
| Meeting type | meeting | Online demo on Microsoft Teams (default) / Office visit (subject to availability) — bold |
| Preferred day | day | Any day Mon–Thu / Monday … Thursday — bold |
| Preferred time (UAE) | time | 10:00–12:00 / 12:00–15:00 / Either — bold |
| Mobile / WhatsApp | phone | required (≥ 7 digits); HTML version adds a WhatsApp link |
| Email | email | optional |
| Message | message | optional, multi-line |

Then: landing page + type, source / channel / campaign (UTM, "Google Ads click" when gclid), received time (UAE).
Last line **NEXT STEP** for the support team:
- online demo → reply within 2 working hours with T1 (private Bookings link) or T1b (2 slots near the preferred day/time), Mon–Thu 10:00–15:00, log New → Replied;
- office visit → do NOT confirm; send T7 and ask Abrar (U1);
- Arabic answers → "reply in Arabic".

## Drop-in code
`contact_mail_v2.php` → `gl_send_enquiry($_POST)` (cleans every field, strips line breaks from one-line fields and the subject so no header injection, validates Reply-To).
`php contact_mail_v2.php --preview <dir>` prints a sample and writes `<dir>/preview.html`; built-in self-test (visit + injection) passes.

Fields the pages POST (v2.1): name, company, industry, size, phone, email, need, meeting, day, time, message, type, page, source, channel, campaign, gclid.
