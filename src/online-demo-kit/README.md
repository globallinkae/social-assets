# P6 · Online demo kit (v1.0 · 19 Dec 2026)

Abrar's decision 19 Dec: sales by online meetings first. Every call to action becomes "Book a free 20-minute online demo (Microsoft Teams)", booked through Microsoft Bookings. `{BOOKING_URL}` is a placeholder (one constant `BOOKING` in content.py) until the Bookings page exists.

## What is in dist/
- `Global-Link-Online-Demo-Kit-v1.0.pdf` (A4, 14 pages): ground rules, demo flow, one-page pre-demo checklist, three 20-minute scripts (nursery & school platform, AI document reading & payroll, business website: pain questions EN + AR, tabs to open, what to show in order, proof line, objections EN + AR, close), messages, check-before-use list.
- `online-demo-kit.md`: the same content as Markdown. `demo-messages.csv`: all messages (WhatsApp + email, EN + AR).
- Messages: booking confirmation (Bookings email + WhatsApp), no-show, same-day thank-you + recap + next step, proposal follow-up day 2 and day 5.
- 5-screen intro to share at the start of the call: `Global-Link-Intro-EN.pdf` / `-AR.pdf` (16:9) and `intro-en-1..5.png` / `intro-ar-1..5.png` (1920 × 1080): who we are, what we offer (sample screens), trusted by (approved client names, no figures), how a project works, next step.

## Build
`sh make.sh` (Python 3 + Pillow, Node + Playwright). Fonts from ../website-demos/fonts (OFL); sample screens from ../industry-lp/img and ../website-demos/shots (invented data only).

## Rules followed
No prices except "one-page websites from AED 2,500"; no client figures; sample screens only; approved client names only (17 Dec list); legal name Global Link International LLC; Arabic checked by Claude (MSA). Nothing sent, nothing uploaded to any server.
