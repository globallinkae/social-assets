# 20dh QA (29 Dec 2026)
- Sales kit qa.py: 0 problems / 0 warnings (28 segments, 273 rows). New checks: recruitment → P17 in PORTAL_FLYERS, manpower never gets a portal flyer, recruitment day-5 flyer line EN + AR, call prep names P17 and recruitment agencies in the business-portal segment list; every P flyer in portal-flyers/dist used. Fault test (P17 row removed) → 3 problems caught.
- qa_flyers.py: 0 problems; selftest 34/34 (new: recruitment P17 / manpower rule dropped, old "16 industries" FLYER-ADD count, P17 row dropped).
- Arabic voice guard (check_msgs) 0 mixed / 0 unexpected singular; cta-lint 0; name-sweep scan 0.
- Visual: SOP portal-flyer table page (7/18, P17 row + recruitment rule) and demo-kit pre-demo checklist (3/26, still one page) reviewed.
