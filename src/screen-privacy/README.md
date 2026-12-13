# Real-screen privacy pass (phase 2 item 20o)

`python3 privacy.py` writes `safe/<screen>.jpg`: the real client screens (UEC, CKA Connect) with every readable personal name and every real pay figure blurred. Every deliverable that shows these screens should copy its image from `safe/`.

| Screen | Blurred |
|---|---|
| uec-pay (UEC payroll, laptop) | signed-in admin user, net-pay total tile, totals line, employee names / IDs / branch / client company, earnings and net pay per row |
| cka-dashboard (CKA office dashboard) | greeting name (item 20n) + signed-in user name bottom left |
| cka-staff-phone (CKA staff app) | greeting name (item 20n) + "from <name>" on the task line |
| uec-phone (UEC staff app) | header name + greeting (item 20n, unchanged) |
| uec-payslip | employee name (already blurred at source, unchanged) |

## Where the safe screens are used (13 Dec 2026)
- **Done:** src/gig-refresh (Fiverr / Upwork images g1-hr-1/-2/-thumb, g6-nur-1/-2/-thumb, g8-soc-1/-2/-thumb; the g8 social-post cards now use the v1.1 post images p07 / p19).
- **Still using the old copies** (same file names in their own img/ folders, to be swapped in a later run): src/sales-flyers (flyers 04 HR + 05 nursery, overview), src/industry-lp + src/ads-month1/lp (landing pages), src/social-v2 (videos), src/social-jan2027 (dashboard bottom-left name, staff-phone task line).

Not blurred on purpose: screen labels, menu items, counts of released payslips, sample dates. The CKA class-tablet "Who are you?" grid (teachers' first names) is not used in the gig images; it is in the social post p07 and the flyers — check in the follow-up run.
