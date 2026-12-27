# 20cs — Arabic in one voice: buyer Q&A sheets, how-a-project-works, project start checklist (27 Dec 2026)

Survey (`survey.py`) of every Arabic client-facing source: the Q&A sheets, the how-a-project-works sheet and the project
start checklist mixed voices — CTA band, «اطلب» and «أخبرنا» in the singular (as on the flyers), body text in the plural.
Industry landing pages 1–6 and the AI-reading Q&A were already singular (one leak in the clinics FAQ answer).
Fixed to the singular (house rule since 20aa / 20cq / 20cr), English unchanged — `fix_20cs.py`, 70 phrases:

- Websites & portals Q&A (services-faq), Schools & training centres Q&A, Nursery platform Q&A
- How a project works (project-steps), Project start checklist (project-intake)
- industry-lp clinics FAQ answer «الذي تستخدمونه» → «الذي تستخدمه» (source only — reaches the landing-page bundle at
  its next rebuild; bundle all-v2.2 unchanged)

Kept on purpose: questions in the client's voice that address Global Link («ماذا تحتاجون منا؟», «هل تستبدلون …؟»,
«هل نفّذتم ذلك …؟»); the delivery-kit messages to staff (one employee, singular) and to the client contact (plural,
consistent inside each message) — report only.

Shared rule `ar_voice.py` extended: past plural «احتجتم / أردتم», «ستواصلون», object suffix «تضيفوننا»; allowed
«تكون», «تتم», «وكم», 3rd-person «ليسألوا / ليتم» (selftest 6/6 faults, 10/10 clean). New `check_sheets.py`
(12 pieces; skips «؟» questions; selftest 3/3 + 3/3): 0 problems.
QA: render 0 problems for all 10 PDFs (2 A4 pages each), website flyers qa 0 (12/12), portal flyers qa 0 (10/10),
sales qa_ar 0 (10/10), cta-lint 0, name-sweep 0. English PDFs unchanged.
