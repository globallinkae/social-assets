# 20df QA (29 Dec 2026)
- Sales kit qa.py: 0 problems / 0 warnings (28 segments, 273 rows). New checks: law → P16 in PORTAL_FLYERS, law day-5 flyer line EN + AR, call prep names P16 and law firms in the business-portal segment list, every P flyer in portal-flyers/dist is used by a segment (P11 logistics inbound only). Fault test (P16 row removed) → 3 problems caught. The accounting call-prep check now reads the segment list itself (it broke on the new list wording).
- qa_flyers.py: 0 problems; selftest 31/31 (new: law-firm P16 rule dropped, old "15 industries" FLYER-ADD count; the old-count test now uses 16).
- Arabic voice guard (check_msgs) 0 mixed / 0 unexpected singular; cta-lint 0; name-sweep scan 0.
- PDFs: "P1–P15" only left in the version-history notes. Visual: SOP portal-flyer table page (7/18, P16 row + law-firm rule) and demo-kit pre-demo checklist (3/26, still one page) reviewed.
