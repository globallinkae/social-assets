# Item 20cu (28 Dec 2026) — Arabic one voice in the sample websites

New `check_sites.py` reads the visible Arabic text of BUILT sample websites (website demo set `<site>/ar/*.html`, starter-kit
samples `<site>/ar.html`, galleries `*-ar.html`) and flags plural "you" (shared rule `ar_voice.py`), with `SITE_OK` for
3rd-person past verbs in the "our story" texts, "our staff" nouns, 3rd-person feminine verbs and «تاون هاوس». `--selftest` 4/4 + 5/5.

Before: website demos v2.3 = 7 pages (Little Lanterns Nursery ×4, Saffron & Salt ×3); starter samples v1.12 = 2 pages
(little-acorns nursery, cedar-ember restaurant). Both sites mixed singular («احجز زيارة», «احجز طاولة», «لطفلك») with plural.
Fixes (`fix_20cu.py`, idempotent): see website-demos/README.md v2.4 and starter-onepage/README.md v1.13. After: 0 / 82 pages.
Only those 9 Arabic pages differ from the previous build; all English pages and the other Arabic pages are byte-identical.
