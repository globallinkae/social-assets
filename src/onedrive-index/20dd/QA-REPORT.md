# 20dd QA (29 Dec 2026)
- Sales kit qa.py: 0 problems / 0 warnings (28 segments, 273 rows). New checks: accounting → P15 in PORTAL_FLYERS (day-5 flyer line EN + AR via the existing segment check), call prep names P15, "Just send me the details" range = P1–P<flyers in portal-flyers/dist>. Fault test (P15 row removed) → caught.
- qa_flyers.py: 0 problems; selftest 29/29 (new: P15 row dropped, old "14 industries" FLYER-ADD count, accounting system rule back to the overview). SOP table must list every P flyer in portal-flyers/dist; demo kit must name the full P range.
- Arabic voice guard (check_msgs) 0 mixed / 0 unexpected singular; cta-lint 0; name-sweep scan 0.
- Visual: SOP portal-flyer table page (7/18) and demo-kit pre-demo checklist (3/26, still one page) reviewed.
