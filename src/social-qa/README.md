# Social drafts QA (phase 2 item 20n)

`python3 qa.py` checks the January 2027 social drafts in `../social-jan2027` (content.py + dist/) and writes `dist/QA-RESULTS.md` (problems, warnings, one line per caption) and `dist/posts.csv`. Exit code 1 if any problem.

Checks: Instagram ≤ 5 hashtags per post (Instagram's limit, announced 18 Dec 2025), caption length (Instagram 2,200, LinkedIn 3,000), LinkedIn 3–6 hashtags, emoji (Instagram ≤ 3, LinkedIn ≤ 1, none in image headlines), duplicate hashtags, URLs in Instagram captions, "link in bio" call to action, Instagram first line ≤ 125 characters, banned terms (Al Falaj, Dubai, Burj, Mr Cleaner, Darsgah, Rs, wrong Arabic brand spellings, new legal name, hype words, placeholders), prices, Urdu-only letters, named people only from the facts bank, Latin leftovers on Arabic captions/images, Arabic glossary shared with the landing pages / flyers / sales kit (sample = «نموذجية», «إكسل», «بخط اليد», «جاهز للظهور في جوجل», «ملف نظام حماية الأجور», …; `python3 qa.py --selftest`), sample screens labelled, alt text length; images 1080×1350 RGB JPEG < 8 MB; calendar 40 rows, weekdays only, 09:00, each post once per channel, never the same post on both channels the same day; calendar.csv, captions.md and the xlsx match content.py.

See dist/QA-REPORT.md for the 13 Dec 2026 run and the fixes made.
