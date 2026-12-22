# Nursery admin time calculator (item 20bf, 22 Dec 2026)

One self-contained HTML page (fonts + logo embedded, works offline, `noindex`) for the **nursery & school platform**
online demo (online demo kit script `nursery`, minutes 2–5 "Discover"). Share the screen, type in the nursery's own
numbers, and the page shows staff hours now / with the platform / saved per month and year, plus working days.
English + Arabic (button top right, or `?lang=ar`). Optional cost of one staff hour → value of time saved (AED).
Same look as the payroll time calculator (src/payroll-calc, item 20bd): fonts, logo and CSS are imported from its build.py.

Model (all inputs editable; defaults are examples, not any nursery's figures):
- daily reports = children × nursery days × minutes per child (today on paper / WhatsApp vs on the class tablet) ÷ 60
- notices and reminders = notices × minutes (today vs in the app) ÷ 60
- fees = invoices × minutes (today incl. payment follow-up vs in the platform) ÷ 60
- learning journals = children × observations per child × minutes (today vs in the app) ÷ 60
- staff attendance and payroll = hours today vs hours in the platform (the nursery's own estimate)
- each saving is clamped at 0; year = month × 12; days = year ÷ 8
- defaults: 80 children, 22 days → 196 h now, 78 h with the platform, 118 h saved a month (1,416 h / 177 days a year)

Feature lines only from the platform's checked feature list (class tablet daily care → daily report in each family's
app; one notice to a class or the whole nursery with a phone notification; invoices from the fee table per class with
reminders and paid marking; observations with photos and learning areas into each child's learning journal with AI
writing help; staff clock in by location, online leave requests, payroll with the WPS file). No online-payment claim
(payment links wait for go-live), no trial offer, no product name (trademark not filed yet), no prices, no client names.
CTA = "Request a free 20-minute online demo (Microsoft Teams)" → email info@global-link.ae / WhatsApp with the estimate
in the message; "Our team will confirm a time with you, Monday to Thursday." Nothing is uploaded to any server.

Build: `python3 build.py` → `dist/Global-Link-Nursery-Admin-Time-Calculator.html`.
Test: `node test.js` → defaults worked by hand, 40 random input sets vs an independent copy of the model, bad input
(negative / empty / huge → 0, never NaN), saving clamp, rate → AED value, EN/AR × 1440/390 px (labels filled, dir,
no horizontal scroll, no clipped text, no Latin words left in Arabic, WhatsApp/mail links + message text, banned
wording), screenshots in `dist/shots/`. Result 22 Dec: **0 problems**.
Repo checks before push: `src/cta-lint/lint.py` 0, `src/name-sweep/scan.py` 0.
