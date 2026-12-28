# Item 20cv (28 Dec 2026) — Arabic voice in 1-to-1 client messages: decision + check

Open question from 20cs–20cu: "delivery-kit client messages — decide one voice (plural today) to match the sheets".

**Decision (taken by the run, change if Abrar prefers otherwise):**
- Print pieces, sheets, landing pages and sample websites address the owner in the **singular** (20cq–20cu, unchanged).
- 1-to-1 client **messages** (WhatsApp / email) keep the respectful **plural** — «شكراً لوقتكم», «أخبرونا بيوم يناسبكم»,
  «سيرسل لكم فريقنا الدعوة». They are written to a company contact on behalf of the company, and all four message kits
  already use it: enquiry SOP (T1–T9, kick-invite), online demo kit (enquiry → accept-web, scripts' closes), sales
  follow-up kit (sequences A–C, segments, objections) and delivery & hand-over kit (kick-off, website, system messages).
  Switching only the delivery kit to singular would break that match; switching all four would rewrite ~200 approved
  messages with no gain. So the delivery kit stays plural — **no copy change, no rebuild**.
- Welcome texts the client's administrator sends to ONE employee (delivery kit HR / operations / quality / AI reading,
  «مرحباً {staff_name}، … تسجّل حضورك») stay singular; the nursery welcome to all parents («أولياء الأمور الكرام») stays plural.
- The real defect to prevent is a message that MIXES both voices.

**New check:** `check_msgs.py` reads every Arabic string in the four kits' `content.py` (shared `ar_voice.plural_you`
+ a singular "you" rule: suffix -ك with a list of non-"you" words such as ذلك / بنك / جلوبال لينك / سالك / يشارك, and
لك / معك / إليك / أنت). `--selftest` 2/2 mixed caught, 4/4 clean; `--list` also shows singular-only texts.

Result (`check_msgs-report-20cv.txt`): 472 unique Arabic strings — enquiry SOP 87, online demo kit 210, sales kit 142,
delivery kit 33 — **0 mixed**; singular-only = the 3 staff welcome texts by design. Two false positives found and
allowed while building the check: «سالك» (Salik toll, sales kit car-rental segment) and «ستكون» (3rd-person "will be").

Run after any change to those kits: `python3 src/ar-voice/check_msgs.py` (exit 1 on a mixed message).
