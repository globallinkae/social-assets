# Target client lists v1.0 (break work, 9 Dec 2026) — NOT CONTACTED

80 UAE companies, public business info only, with first-message drafts.

- **dist/Global-Link-Target-Clients-v1.0.xlsx** — About + one sheet per segment (status drop-down, date, reply, per-row draft WhatsApp EN) + Messages sheet (EN/AR WhatsApp, EN email).
- **dist/target-clients-all.csv** — all 80 rows in one CSV (UTF-8 BOM, opens in Excel).
- **messages.md** — message drafts per segment: WhatsApp EN + AR, email EN.
- data/{nursery,contracting,manpower,it}.csv — source rows with `source_url`; `python3 build.py` rebuilds dist/.

| Segment | Rows | Where | Contacts checked on own site? |
|---|---|---|---|
| Nurseries | 20 | 8 Abu Dhabi, 9 Al Ain, 3 Dubai | No — directories (Edarabia, edcare, Bayut); sites could not be opened |
| Contracting | 20 | 15 Abu Dhabi (incl. 3 Al Ain), 5 Dubai/Sharjah | Yes |
| Manpower | 20 | 15 Abu Dhabi (incl. Musaffah/ICAD/Al Ain), 5 Dubai/Sharjah | Mostly yes (Al Sadaq = directory only) |
| IT / security integrators | 20 | 17 Abu Dhabi, 3 Dubai/Sharjah | Mostly no — directories; only 3 emails found |

Excluded: CKA, UEC, Eastwinds (clients), Al Falaj, giant chains/groups, web/software agencies, HR-software vendors.
Rules: nothing sent; Abrar sends each message himself; stop on any "not interested"/"stop".
