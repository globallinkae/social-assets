# Payroll time calculator (item 20bd, 21 Dec 2026)

One self-contained HTML page (fonts + logo embedded, works offline, `noindex`) for the **AI document reading & payroll**
online demo (online demo kit script `ai-payroll`, minutes 2–5 "Discover"). Share the screen, type in the client's own
numbers, and the page shows hours now / with AI reading and the portal / saved per month and year, plus working days.
English + Arabic (button top right, or `?lang=ar`). Optional cost of one office hour → value of time saved (AED).

Model (all inputs editable; defaults are examples, not any client's figures):
- timesheets now = workers × timesheets per month × minutes per sheet ÷ 60
- timesheets with AI = workers × timesheets per month × (review minutes + flagged % × correction minutes) ÷ 60
- documents now = documents × minutes to type ÷ 60; with AI = documents × minutes to confirm ÷ 60
- payroll / payslips / WPS file = hours today vs hours in the portal (client's own estimate)
- each saving is clamped at 0; year = month × 12; days = year ÷ 8

Claims used only from the demo kit: AI flags missing days, overtime over the limit and unclear cells; a person checks
only the flagged lines; approved hours flow into payroll and the WPS file. No prices, no client names, no figures.
CTA = "Request a free 20-minute online demo (Microsoft Teams)" → email info@global-link.ae / WhatsApp with the estimate
in the message; "Our team will confirm a time with you, Monday to Thursday." Nothing is uploaded to any server.

Build: `python3 build.py` → `dist/Global-Link-Payroll-Time-Calculator.html`.
Test: `node test.js` → defaults worked by hand, 40 random input sets vs an independent copy of the model, bad input
(negative / empty / huge → 0, never NaN), saving clamp, EN/AR × 1440/390 px (labels filled, dir, no horizontal scroll,
no clipped text, WhatsApp/mail links + message text), screenshots in `dist/shots/`. Result 21 Dec: **0 problems**.
Repo checks before push: `src/cta-lint/lint.py` 0, `src/name-sweep/scan.py` 0.
