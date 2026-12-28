# One voice in the Arabic flyers (phase 2 item 20cr, 27 Dec 2026)

> 20cv (28 Dec 2026): client messages stay in the respectful plural, print pieces singular; `check_msgs.py` guards against mixed messages — see README-20cv.md.

Follow-up to 20cq (website flyers W1–W13). Every Global Link flyer speaks to the owner in the **singular** in Arabic
(headline, lead, CTA band «اطلب … يؤكد فريقنا الموعد معك»). The same rule now covers the sales flyers 01–08 + services
overview and the business-portal flyers P1–P14 + overview. English unchanged; QR texts unchanged (the client writing to us).

- `ar_voice.py` — shared rule `plural_you(text)`: أنتم, suffix -كم, ت…ون, imperatives …وا / …ونا (words starting with ي =
  3rd person are allowed; «التحكم» etc. allowed). `python3 ar_voice.py` = self-test (3/3 faults, 4/4 clean texts).
  **Fix vs 20cq:** the old word pattern `[\u0600-\u06FF]` included «،» «؛» «؟», so a word with a comma after it
  («أعمالكم،») slipped through. All three flyer QA tools now import this module.
- `fix_20cr.py` — the copy fixes (idempotent):
  - sales flyer 01 (one-page website) lead: «من أنتم، وماذا تقدّمون، وأعمالكم، وكيف يتواصل معكم» → «من أنت، وماذا تقدّم، وأعمالك، وكيف يتواصل معك»;
  - portal flyers overview, card "Another industry?": «أخبرونا كيف تعملون، وسنعرض لكم بوابة مصممة حول عملكم …» → «أخبرنا كيف تعمل، وسنعرض لك بوابة مصممة حول عملك …».
- Wired into: `../sales-flyers/qa/qa_ar.py` (new kind `voice`, selftest 10/10), `../portal-flyers/qa.py` (selftest 10/10),
  `../website-flyers/qa.py` (selftest 12/12; website flyers still 0 with the fixed pattern).
- Rebuilt: `../sales-flyers/dist/Global-Link-Flyer-01-one-page-website.pdf`, `../portal-flyers/dist/Global-Link-Portal-Flyers-Overview-AR.pdf`
  (other PDFs unchanged). QA: qa_ar 271 pairs 0 problems (3 known length warnings), portal qa 0, website qa 0, render 0,
  print-qa 0 problems (2 known ppi warnings on flyer 01), cta-lint 0, name-sweep 0. Both Arabic pages reviewed visually.


## 20ct (28 Dec 2026) — landing pages
`check_lp.py <lp-folder> [<compare-folder>]`: plural "you" in the visible Arabic text of every *-ar.html (FAQ questions in the client's voice skipped). The 20cs survey read the page sources only; the form text added by src/lp-qa/cta_v2.py had «زيارة إلى مكتبكم» on all 36 Arabic pages → «مكتبك». all-v2.2 = 36 pages with plural words, all-v2.3 = 0.
