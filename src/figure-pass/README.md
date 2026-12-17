# Item 20ao — UEC figure removed from the remaining sources (18 Dec 2026)

Rule (Abrar, 17 Dec): no real client figures; UEC may be named only as "in daily use"; cold messages name no client.
The landing pages (P1, 20am), flyers (P4) and January social drafts (20an) were already clean. This pass covers the rest:

| Source | Change |
|---|---|
| src/ads-month1/copy.py (+ Global-Link-Ad-Copy-Month1.md) | Google RSA description 2 EN + AR → self-check line ("Every page is checked against the total written on the sheet. In daily use in the UAE."); Meta 2 primary text EN + AR → "In daily use at a UAE manpower company: whole monthly timesheet packs, every page checked against the total written on the sheet." RSA limits still met. |
| src/ads-month1/vid/specs.py | s1-payroll-tt stat scene → "1 click · from approved hours to the WPS file" (spec only; the ad videos are not in the repo, rebuild needed if used). |
| src/sales-kit (v1.3) | manpower demo path: no figure, "name UEC only as 'in daily use'". |
| src/target-lists/messages.md (v1.2) | contracting + manpower WhatsApp EN + AR and email: proof → "in daily use at a UAE manpower company" (+ reads whole monthly packs, self-check in the WhatsApp texts). |
| src/target-lists-2/messages.md (v1.2) | cleaning WhatsApp EN + AR and email: same. |
| QA | target-msg-qa, sales-kit qa.py and ads-month1 qa_ar.py now flag the figure. |

`fixes_20ao.py` holds every old → new pair (idempotent). Not changed here: the proposal-template sources in src/proposal-templates (the private v1.3 in OneDrive is already clean).
