# Global Link proposal templates: single source of truth.
# Every service in the Sales Plan "Full service list" (8 Dec 2026), one proposal template each,
# plus the price-list lines that the portal price list / proposal builder needs.
#
# price_status:
#   agreed     = Abrar agreed the price (8 Dec 2026, Sales Plan decisions 1-2)
#   sales-plan = price written in the Sales Plan, not yet confirmed by Abrar
#   guidance   = rough floor discussed 5 Nov 2026 (starter-kits doc), not confirmed
#   suggested  = Claude's suggestion only (9 Dec 2026), Abrar to set; NOT put in list_price
#
# Brand/legal: "Global Link" brand; legal name Global Link Technology Solutions L.L.C - S.P.C, Abu Dhabi licence CN-6932282 (applied 22 Dec 2026).

COMPANY = "Global Link Technology Solutions L.L.C – S.P.C"
LICENCE = "Licence CN-6932282"

# ---------------------------------------------------------------- price-list lines
# portal_section maps to the portal v1.2 price list: package | module | monthly plan | rate
# list/floor in AED; None = empty (Abrar fills in). suggested = text shown in "suggested" column only.
PRICE_LINES = [
 # code, group, portal_section, name, unit, list, floor, status, suggested, note
 ("WEB-1P", "Websites & online selling", "package", "One-page website (EN+AR)", "one-time", 3000, 2500, "agreed", "", "On the client's own hosting. Range 2,500-3,000."),
 ("WEB-STARTER", "Websites & online selling", "package", "Business website - Starter (EN+AR)", "one-time", 6500, 5000, "agreed", "", "List 6,500, lowest 5,000."),
 ("WEB-BUSINESS", "Websites & online selling", "package", "Business website - Business (EN+AR)", "one-time", 9500, 7500, "agreed", "", "List 9,500, lowest 7,500."),
 ("WEB-PREMIUM", "Websites & online selling", "package", "Business website - Premium (EN+AR)", "one-time", 15000, 12000, "agreed", "", "List 15,000, lowest 12,000."),
 ("WEB-SHOP", "Websites & online selling", "package", "Online shop (e-commerce, EN+AR)", "one-time", None, None, "suggested", "list 18,000 / lowest 15,000", "New activity. Payment-gateway fees are the client's."),
 ("WEB-REDESIGN", "Websites & online selling", "package", "Website redesign (mobile-first, EN+AR)", "one-time", None, None, "suggested", "use website tiers 6,500 / 9,500 / 15,000", "Priced on the same tiers as a new website."),
 ("WEB-ARABIC", "Websites & online selling", "package", "Arabic version of an existing website", "one-time", 6000, 3000, "sales-plan", "", "Sales Plan range 3,000-6,000 by number of pages."),
 ("WEB-LP", "Websites & online selling", "package", "Landing page for ad campaigns (EN+AR)", "per page", None, None, "suggested", "2,500 per page / lowest 2,000", "Same build as the month-1 landing pages."),
 ("HOST-YEAR", "Websites & online selling", "monthly plan", "Hosting on Global Link servers (client's domain)", "per year", 1000, 500, "agreed", "", "+AED 500-1,000 per year."),
 ("UPD-Y1", "Websites & online selling", "rate", "Updates and changes, first year (launch offer)", "first year", 0, 0, "agreed", "", "Free for the first year on our first proposals."),
 ("SUP-JOB", "Websites & online selling", "rate", "Support after year 1 - pay per service", "per job", None, None, "suggested", "AED 250 per hour, minimum 1 hour; fixed quote for bigger jobs", "Agreed: pay per service after year 1. Rate not set."),
 ("SUP-PLAN", "Websites & online selling", "monthly plan", "Website care plan (optional)", "per month", 500, 500, "agreed", "", "Optional, for clients who prefer a fixed cost."),
 ("AI-DOC", "AI & automation", "module", "AI document reading (Claude API)", "one-time", None, None, "suggested", "setup 12,000 / lowest 8,000 + usage plan from 500/month", "Module range 8,000-15,000 discussed 5 Nov. API usage depends on volume."),
 ("AI-CHAT", "AI & automation", "module", "AI chat assistant (website / WhatsApp)", "one-time", None, None, "suggested", "setup 5,000 + 300/month", "WhatsApp needs an approved WhatsApp Business API provider (client's account)."),
 ("API-LINK", "AI & automation", "module", "API connection between systems", "per connection", None, None, "suggested", "3,000-8,000 per connection", "WPS files, e-invoicing provider, Zoho, payment links, WhatsApp."),
 ("AUTO-ALERTS", "AI & automation", "module", "Automated reports and alerts", "one-time", None, None, "suggested", "4,000 / lowest 3,000", "Expiring visas, licences, contracts, overdue invoices."),
 ("DASH", "AI & automation", "module", "Excel to live management dashboard", "one-time", None, None, "suggested", "6,000 / lowest 4,000 per dashboard", ""),
 ("SYS-HR", "Business systems", "package", "HR, payroll & attendance with WPS", "one-time", 25000, 25000, "sales-plan", "", "From 25,000 (first stage). Full builds 40,000-80,000 (guidance 5 Nov)."),
 ("SYS-OPS", "Business systems", "package", "Operations portal (jobs, field teams, quotes, invoices)", "one-time", None, 25000, "guidance", "from 25,000", "Business-system floor ~25,000 (5 Nov)."),
 ("SYS-NURSERY", "Business systems", "package", "Nursery & school platform with parent app", "one-time", 30000, 30000, "sales-plan", "", "From 30,000."),
 ("SYS-QMS", "Business systems", "package", "ISO 9001 / 14001 quality portal (QMS)", "one-time", None, 25000, "guidance", "from 25,000", ""),
 ("SYS-ACC", "Business systems", "package", "Accounting & invoicing portal with VAT reports", "one-time", None, None, "suggested", "from 20,000", ""),
 ("EINV-CHECK", "Business systems", "package", "E-invoicing readiness check", "one-time", 3000, 1500, "sales-plan", "", "Sales Plan range 1,500-3,000."),
 ("SYS-BOOK", "Business systems", "package", "Booking system (clinic, salon, gym, training)", "one-time", None, None, "suggested", "from 15,000", ""),
 ("SYS-CPORTAL", "Business systems", "module", "Customer portal (invoices, orders, progress)", "one-time", None, 8000, "guidance", "8,000-15,000 as an add-on module", "Extra modules 8,000-15,000 (5 Nov)."),
 ("SYS-STOCK", "Business systems", "package", "Inventory & stock system", "one-time", None, None, "suggested", "from 20,000", ""),
 ("SYS-PROPERTY", "Business systems", "package", "Property management (leases, cheques, tenants)", "one-time", None, 40000, "guidance", "from 40,000", "Private-office floor ~40,000 (5 Nov)."),
 ("SYS-TRAINING", "Business systems", "package", "Training centre system", "one-time", None, None, "suggested", "from 20,000", ""),
 ("SYS-APP", "Business systems", "module", "Staff / customer phone app (installs from the browser)", "one-time", None, 8000, "guidance", "8,000-15,000 per app", "App Store publishing is a separate later step."),
 ("SYS-CARE", "Business systems", "monthly plan", "System care plan (hosting, backups, support, updates)", "per month", None, 1500, "guidance", "from 1,500/month", "5 Nov guidance: systems >= 1,500/month. Past deals were lower - Abrar to set."),
 ("SOC-MANAGED", "Marketing & documents", "monthly plan", "Managed social media EN+AR (AI-assisted)", "per month", 4000, 2500, "sales-plan", "", "Sales Plan 2,500-4,000/month. Pilot price not agreed."),
 ("DOC-PROFILE", "Marketing & documents", "package", "Company profile / proposal design", "one-time", 5000, 2000, "sales-plan", "", "Sales Plan 2,000-5,000."),
 ("GBP-SETUP", "Marketing & documents", "package", "Google Business Profile + local SEO setup", "one-time", 1500, 1500, "sales-plan", "", "Easy add-on to any website."),
]

# ---------------------------------------------------------------- shared text
SECURITY = ["Free SSL certificate (https)", "Daily off-server backups", "Uptime monitoring",
            "Strong passwords and two-step sign-in on the hosting and admin accounts"]

PAY_WEB = "50% on signing, 50% on launch."
PAY_SYS = "40% on signing, 40% when the test version is handed over, 20% at go-live."
PAY_MONTHLY = "Monthly in advance; first month on signing."
PAY_SMALL = "100% on signing."

WEB_AFTER = [
    "Launch offer: all updates and changes in the first year are free.",
    "After the first year you pay only when you ask us for a service (pay per service).",
    "Optional care plan: AED 500 per month for a fixed monthly cost.",
    "Hosting on Global Link servers with your own domain: AED 500-1,000 per year (or we install on your hosting).",
]
SYS_AFTER = [
    "Bug fixes free for 60 days after go-live.",
    "Monthly care plan: hosting, daily backups, security updates, support and improvements to the system.",
    "New features outside this scope are quoted separately before any work starts.",
]

COMMON_EXCLUDED = [
    "Domain name and third-party fees (payment gateways, SMS/WhatsApp providers, app-store fees), unless listed above.",
    "Data migration from old systems (not offered); we give you an Excel template to import lists.",
]

PROOF = {
    "web": "Websites we built include AACC, Eastwinds Marine Consultancy and LumiTech - bilingual, mobile-first and fast.",
    "hr": "UEC runs payroll for 650 staff in under 2 hours on a Global Link system, with WPS files and payslips.",
    "ai": "UEC uploads 400-450 handwritten timesheets; AI fills the timesheets, client sheets and payroll hours, and flags unclear entries.",
    "nursery": "CKA Connect: nursery platform with a parent app, daily reports, attendance and fees.",
    "qms": "Eastwinds Marine Consultancy runs its ISO 9001 quality system on a Global Link portal.",
    "ops": "Our operations portal handles jobs, field teams, quotes, invoices and profit per job for service companies.",
    "own": "Global Link runs its own quotes, invoices, VAT reports and proposals on the same portal.",
    "doc": "We design our own company profiles and proposals in-house, in English and Arabic.",
}

# ---------------------------------------------------------------- templates
# Each template: code, title, group, intro (the client's goal), scope list, options (rows: name, detail, price text),
# timeline, payment, after (list), excluded (list, + COMMON_EXCLUDED unless no_common), proof key, lines (price codes)
T = []
def tpl(**k):
    k.setdefault("excluded", []); k.setdefault("after", []); k.setdefault("no_common", False)
    T.append(k)

tpl(code="WEB-1P", title="One-page website", group="Websites & online selling",
    intro="A clean, professional one-page website in English and Arabic that tells customers who you are, what you do and how to reach you - live within a week.",
    scope=["One long page: hero, about, services, why choose us, gallery, contact",
           "English and Arabic (right-to-left), with a language switch",
           "WhatsApp button and contact form that emails you",
           "Mobile-first design, fast loading, Google-ready (titles, descriptions, sitemap)",
           "Google Maps location and social media links",
           "Installed on your own hosting; free SSL"],
    options=[("One-page website", "Everything above, 2 rounds of changes", "AED 2,500-3,000")],
    timeline="5-7 working days from receiving your logo, text and photos.",
    payment=PAY_WEB,
    after=["Updates and changes in the first year are free (launch offer).", "After that, pay per service."],
    excluded=["Hosting (on your own hosting account). Hosting on Global Link servers can be added: AED 500-1,000 per year."],
    proof="web", lines=["WEB-1P"])

tpl(code="WEB-BUSINESS", title="Business website (English & Arabic)", group="Websites & online selling",
    intro="A bilingual company website that wins trust on the first visit, works perfectly on phones and turns visitors into WhatsApp messages and enquiries.",
    scope=["Custom design in your brand colours, English and Arabic (right-to-left)",
           "Pages: Home, About, Services (one page per service), Projects/Gallery, Contact, Privacy, Terms",
           "WhatsApp button, enquiry forms that email you, Google Maps",
           "Google-ready: page titles, descriptions, sitemap, Search Console and Google Analytics set up",
           "Security standard: " + "; ".join(SECURITY).lower(),
           "Training: a short session on how to read enquiries and request changes"],
    options=[("Starter", "Up to 6 pages, 2 rounds of changes, live in 2 weeks", "AED 6,500"),
             ("Business", "Up to 12 pages, service pages, projects gallery, news, 3 rounds of changes, live in 2-3 weeks", "AED 9,500"),
             ("Premium", "Up to 20 pages, fully custom design, case studies, forms per service, lead tracking for ads, 4 rounds of changes, live in 3-4 weeks", "AED 15,000")],
    timeline="Starter 2 weeks · Business 2-3 weeks · Premium 3-4 weeks, from receiving your content.",
    payment=PAY_WEB, after=WEB_AFTER, proof="web",
    lines=["WEB-STARTER", "WEB-BUSINESS", "WEB-PREMIUM", "HOST-YEAR", "UPD-Y1", "SUP-PLAN"])

tpl(code="WEB-SHOP", title="Online shop (e-commerce)", group="Websites & online selling",
    intro="An online shop in English and Arabic where customers browse your catalogue, pay by card and track their orders.",
    scope=["Product catalogue with categories, photos, prices, stock status and search",
           "Cart and checkout with card payments through your payment-gateway account",
           "Order management: new, packed, shipped, delivered; order emails to you and the customer",
           "Delivery areas and charges; order tracking page for customers",
           "Discount codes, VAT on invoices, sales reports and Excel export",
           "English and Arabic, mobile-first; security standard as for all our websites"],
    options=[("Online shop", "Everything above, up to 200 products loaded from your Excel list", "[price]")],
    timeline="4-5 weeks from receiving your product list and payment-gateway account.",
    payment=PAY_WEB, after=WEB_AFTER,
    excluded=["Payment-gateway setup fees and per-transaction fees (paid by you to the gateway)", "Product photography"],
    proof="web", lines=["WEB-SHOP", "HOST-YEAR", "SUP-PLAN"])

tpl(code="WEB-REDESIGN", title="Website redesign", group="Websites & online selling",
    intro="Your current website is rebuilt so it looks modern, loads fast and works properly on phones - keeping your domain and your Google ranking.",
    scope=["Review of the current site: what to keep, what to fix, what is missing",
           "New mobile-first design in your brand, English and Arabic",
           "Content moved across and tidied; old page addresses redirected so Google rankings are kept",
           "WhatsApp button, enquiry forms, Google Analytics and Search Console",
           "Security standard: " + "; ".join(SECURITY).lower()],
    options=[("Starter", "Up to 6 pages", "AED 6,500"), ("Business", "Up to 12 pages", "AED 9,500"), ("Premium", "Up to 20 pages, fully custom", "AED 15,000")],
    timeline="2-4 weeks depending on the package.",
    payment=PAY_WEB, after=WEB_AFTER, proof="web", lines=["WEB-REDESIGN", "HOST-YEAR", "SUP-PLAN"])

tpl(code="WEB-ARABIC", title="Arabic version of your website", group="Websites & online selling",
    intro="A proper right-to-left Arabic version of your existing website, written for Arabic readers rather than machine-translated.",
    scope=["Arabic translation of your pages, checked for business tone",
           "Right-to-left layout, Arabic fonts, mirrored menus and forms",
           "Language switch on every page; Google set up to show the right language (hreflang)",
           "Arabic contact form and WhatsApp messages"],
    options=[("Arabic version", "Up to 6 pages", "AED 3,000"), ("Arabic version", "7-15 pages", "AED 4,500"), ("Arabic version", "16-25 pages", "AED 6,000")],
    timeline="1-2 weeks.",
    payment=PAY_WEB,
    after=["Updates in the first year are free (launch offer); after that, pay per service."],
    excluded=["Changes to the English website beyond the language switch"],
    proof="web", lines=["WEB-ARABIC"])

tpl(code="WEB-LP", title="Landing pages for ad campaigns", group="Websites & online selling",
    intro="Focused landing pages for your Google and Meta ads that turn clicks into WhatsApp chats and enquiries, with tracking so you know which ad pays.",
    scope=["One page per offer, English and Arabic",
           "Enquiry form and WhatsApp button, both tracked as leads in Google Analytics / Google Ads",
           "Campaign links (UTM) so every lead shows its source",
           "Fast, mobile-first, no menu to distract visitors"],
    options=[("Landing page", "Per page, English + Arabic", "[price]")],
    timeline="3-5 working days per page.",
    payment=PAY_SMALL,
    after=["Text and image changes in the first year are free (launch offer)."],
    excluded=["Ad spend and running the ad accounts"],
    proof="web", lines=["WEB-LP"])

tpl(code="CARE", title="Hosting and support", group="Websites & online selling",
    intro="Simple, fair after-sales support: your site or system stays online, backed up and up to date, and you pay only for what you use.",
    scope=["Hosting on Global Link servers with your own domain",
           "Free SSL, daily off-server backups, uptime monitoring, security updates",
           "First year: updates and changes free (launch offer)",
           "After the first year: pay per service, or an optional fixed monthly plan"],
    options=[("Hosting", "Per year, your domain", "AED 500-1,000"),
             ("Updates, first year", "Launch offer", "Free"),
             ("Support after year 1", "Pay per service", "[rate]"),
             ("Care plan (optional)", "Fixed monthly cost: hosting, backups, updates and small changes", "AED 500 / month")],
    timeline="Starts on launch day.", payment="Hosting yearly in advance; care plan monthly in advance.",
    no_common=True, proof="web", lines=["HOST-YEAR", "UPD-Y1", "SUP-JOB", "SUP-PLAN"])

tpl(code="AI-DOC", title="AI document reading", group="AI & automation",
    intro="Stop typing paper into the computer. Upload handwritten, scanned or photographed documents and AI turns them into records in your portal - and flags anything unclear for a person to check.",
    scope=["Upload from phone or scanner: timesheets, attendance sheets, delivery notes, job cards, invoices, receipts, forms, ID details",
           "AI (Claude API) reads each page into fields you choose",
           "Checks: hours against in/out times minus breaks, long shifts, missing or unclear entries - flagged, never guessed",
           "A person reviews and approves before anything is saved",
           "Results flow into your timesheets, payroll, client sheets or accounts; Excel export",
           "Uploaded images stored securely or deleted after reading - your choice"],
    options=[("Setup", "One document type, connected to your portal", "[price]"),
             ("Each extra document type", "Same process, new layout", "[price]"),
             ("Usage plan", "Monthly, by number of pages read", "[price] / month")],
    timeline="2-3 weeks including testing on your real documents.",
    payment=PAY_SYS, after=SYS_AFTER,
    excluded=["Very poor scans may need a re-scan; AI accuracy depends on handwriting and image quality"],
    proof="ai", lines=["AI-DOC", "SYS-CARE"])

tpl(code="AI-CHAT", title="AI chat assistant", group="AI & automation",
    intro="An assistant on your website (and WhatsApp, if you wish) that answers customers from your own information, day and night, and hands warm leads to your team.",
    scope=["Trained on your services, prices you choose to share, FAQs and policies",
           "English and Arabic replies; polite hand-over to a person when unsure",
           "Collects name, phone and need, and emails the lead to you",
           "Monthly report of questions asked, so you can improve your offer"],
    options=[("Setup", "Website chat", "[price]"), ("WhatsApp add-on", "Through your WhatsApp Business API provider", "[price]"), ("Monthly", "AI usage, updates and monitoring", "[price] / month")],
    timeline="2 weeks.", payment=PAY_SYS, after=SYS_AFTER,
    excluded=["WhatsApp Business API provider fees (your account)"],
    proof="ai", lines=["AI-CHAT"])

tpl(code="API-LINK", title="System connections (API integration)", group="AI & automation",
    intro="Your systems talk to each other, so data is entered once - no copying between payroll, banks, accounts and invoicing.",
    scope=["Agreed connection(s), for example: WPS salary files for your bank, your accredited e-invoicing provider, Zoho, payment links, WhatsApp messages",
           "Field mapping document you approve before we build",
           "Error log and alerts when a transfer fails",
           "Test run with your real data before go-live"],
    options=[("Per connection", "One system to one system, one direction", "[price]")],
    timeline="1-3 weeks per connection, depending on the other system's access.",
    payment=PAY_SYS, after=SYS_AFTER,
    excluded=["Fees or licences of the other system", "Delays caused by the other system's provider giving access"],
    proof="hr", lines=["API-LINK"])

tpl(code="AUTO-ALERTS", title="Automated reports and alerts", group="AI & automation",
    intro="Never miss an expiry or an unpaid invoice again: the system watches your dates and numbers and tells the right person in time.",
    scope=["Alerts for expiring visas, Emirates IDs, labour cards, trade licences, contracts, insurance",
           "Overdue invoice reminders and weekly receivables summary",
           "Alert timing you choose (for example 30 / 14 / 7 days), by email",
           "Daily or weekly management summary"],
    options=[("Alerts and reports", "Up to 10 alert types and 3 scheduled reports", "[price]")],
    timeline="1-2 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="hr", lines=["AUTO-ALERTS"])

tpl(code="DASH", title="Live management dashboards", group="AI & automation",
    intro="Your Excel reports become a live dashboard: management sees sales, costs, jobs and cash at a glance, on any device.",
    scope=["Workshop to agree the numbers that matter",
           "Dashboard with charts and filters (month, branch, client, project)",
           "Data from your portal, or from Excel files you upload",
           "Download as PDF or Excel; access by user and role"],
    options=[("Dashboard", "One dashboard, up to 12 charts", "[price]")],
    timeline="2 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="own", lines=["DASH"])

tpl(code="SYS-HR", title="HR, payroll and attendance with WPS", group="Business systems",
    intro="One system for your people: staff check in by phone, timesheets fill themselves, payroll runs in minutes and the WPS file is ready for your bank.",
    scope=["Employees, documents and expiry alerts; Excel import of your staff list",
           "Phone check-in with site location (geofence) and PIN",
           "Monthly timesheets, overtime rules, leave balances, adjustments (bonus, deduction, advance)",
           "Payroll run with approval by PIN; WPS SIF file for your bank; payslips PDF with QR check",
           "Gratuity estimate; bill clients from site hours (contracting and manpower)",
           "Roles: HR, site supervisor, accounts, management; English and Arabic",
           "Option: AI document reading for handwritten timesheets"],
    options=[("First stage", "Employees, attendance, payroll, WPS, payslips", "from AED 25,000"),
             ("Full system", "Plus client billing, leave, documents, apps and reports for larger teams", "[price]"),
             ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="Test version in 3-4 weeks, then one parallel payroll month before go-live.",
    payment=PAY_SYS, after=SYS_AFTER,
    excluded=["Bank fees; the bank submits the WPS file - we generate it. Test the first SIF with your bank."],
    proof="hr", lines=["SYS-HR", "AI-DOC", "SYS-APP", "SYS-CARE"])

tpl(code="SYS-OPS", title="Operations portal", group="Business systems",
    intro="Run jobs from enquiry to invoice in one place: quotes, job cards, field teams, invoices and the profit on every job.",
    scope=["Clients and sites; quotes that become jobs in one click",
           "Job cards and tickets with status, photos and customer sign-off",
           "Field team app: today's jobs, check-in, photos, notes",
           "Invoices, receipts, statements of account; profit per job and per client",
           "Contracts and renewals (AMC), equipment register",
           "English and Arabic PDFs with QR check"],
    options=[("Operations portal", "Everything above", "from AED 25,000"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="Test version in 3-4 weeks; go-live after 2 weeks of trial use.",
    payment=PAY_SYS, after=SYS_AFTER, proof="ops", lines=["SYS-OPS", "SYS-APP", "SYS-CARE"])

tpl(code="SYS-NURSERY", title="Nursery and school platform with parent app", group="Business systems",
    intro="Parents see their child's day, teachers save hours of paperwork and the office collects fees on time - in English and Arabic.",
    scope=["Children, classes and places; care and allergy flags",
           "Daily register: arrived, collected by, absent with reason",
           "Daily reports: meals, nap, mood, activities, notes",
           "Announcements to all parents or one class",
           "Parent app (child code + PIN): today, reports, news, fees",
           "Term fee invoices, fees owed list; teacher role without fee access",
           "Children's data protected: role-based access, audit log, daily backups"],
    options=[("Nursery platform", "Everything above", "from AED 30,000"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="Test version in 3-4 weeks; staff training and go-live at the start of a month or term.",
    payment=PAY_SYS, after=SYS_AFTER,
    excluded=["App Store / Google Play publishing (the parent app installs from the browser)"],
    proof="nursery", lines=["SYS-NURSERY", "SYS-CARE"])

tpl(code="SYS-QMS", title="ISO 9001 / 14001 quality portal", group="Business systems",
    intro="Your quality management system, live and audit-ready: documents, risks, audits, corrective actions and management review in one portal.",
    scope=["Controlled documents with revisions, change requests and record index",
           "Risk register, objectives and management of change",
           "Internal audit schedule and checklists; non-conformities and corrective actions (5-Why)",
           "Training records, approved suppliers, client feedback and complaints",
           "Management review pack as PDF; read-only auditor access",
           "Optional environmental module (ISO 14001): aspects, legal register, monitoring"],
    options=[("Quality portal", "ISO 9001", "from AED 25,000"), ("Environmental module", "ISO 14001 add-on", "[price]"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="Test version in 3-4 weeks, set up with your own manual and forms.",
    payment=PAY_SYS, after=SYS_AFTER,
    excluded=["Certification audits and consultancy; we build the system, your certification body audits it"],
    proof="qms", lines=["SYS-QMS", "SYS-CARE"])

tpl(code="SYS-ACC", title="Accounting and invoicing portal", group="Business systems",
    intro="Quotes, invoices, expenses, bank and VAT reports in one place - and ready for the UAE e-invoicing rules.",
    scope=["Quotes, invoices, receipts, credit notes; English and Arabic PDFs with QR check",
           "Expenses with photo of the bill, supplier bills, bank and cash accounts",
           "VAT reports, profit and loss, balance sheet, cash flow; Excel export",
           "Recurring invoices and overdue reminders",
           "Prepared to connect to your accredited e-invoicing provider (UAE mandate from July 2027)"],
    options=[("Accounting portal", "Everything above", "[price]"), ("E-invoicing readiness check", "See separate template", "AED 1,500-3,000"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="Test version in 2-3 weeks.",
    payment=PAY_SYS, after=SYS_AFTER,
    excluded=["Bookkeeping and tax filing (your accountant)", "Global Link is not an e-invoicing provider (ASP); we connect to yours"],
    proof="own", lines=["SYS-ACC", "EINV-CHECK", "SYS-CARE"])

tpl(code="EINV-CHECK", title="E-invoicing readiness check", group="Business systems",
    intro="UAE e-invoicing starts in July 2027 and businesses must appoint an accredited provider by 31 March 2027. We check where you stand and give you a clear plan.",
    scope=["Review of how you issue invoices today (software, templates, volumes)",
           "Gap list against the e-invoicing data requirements",
           "Shortlist questions for choosing your accredited provider (ASP)",
           "Written action plan with dates, and the cost of connecting your system",
           "One-hour meeting to walk through the findings"],
    options=[("Readiness check", "Up to 2 invoicing systems", "AED 1,500-3,000")],
    timeline="5-7 working days.", payment=PAY_SMALL,
    excluded=["Tax or legal advice (please confirm with your tax adviser)", "Building the connection (quoted separately)"],
    no_common=True, proof="own", lines=["EINV-CHECK"])

tpl(code="SYS-BOOK", title="Booking system", group="Business systems",
    intro="Customers book online in English or Arabic, your team sees the day at a glance, and reminders cut no-shows.",
    scope=["Services, staff, rooms and opening hours",
           "Online booking page on your website; booking from phone",
           "Email reminders; WhatsApp reminders through your provider (optional)",
           "Customer records and visit history; deposits or full payment by card (optional)",
           "Daily schedule, reports and Excel export"],
    options=[("Booking system", "Everything above", "[price]"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="3 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="ops", lines=["SYS-BOOK", "SYS-CARE"])

tpl(code="SYS-CPORTAL", title="Customer portal", group="Business systems",
    intro="Your clients sign in to see their invoices, orders and project progress themselves - fewer calls and faster payments.",
    scope=["Secure sign-in for each client company",
           "Invoices, statements and payment status; download PDFs",
           "Orders or project progress with photos and documents",
           "Requests and tickets from clients to your team",
           "Connected to your Global Link portal"],
    options=[("Customer portal", "Add-on to your Global Link system", "[price]")],
    timeline="2-3 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="ops", lines=["SYS-CPORTAL"])

tpl(code="SYS-STOCK", title="Inventory and stock system", group="Business systems",
    intro="Know what you have, where it is and what it is worth - for trading companies and warehouses.",
    scope=["Items, units, barcodes, locations and minimum levels",
           "Purchases, goods received, sales and deliveries; transfers between stores",
           "Stock value and movement reports; low-stock alerts",
           "Linked to quotes and invoices; Excel import of your item list"],
    options=[("Inventory system", "Everything above", "[price]"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="3-4 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="own", lines=["SYS-STOCK", "SYS-CARE"])

tpl(code="SYS-PROPERTY", title="Property management system", group="Business systems",
    intro="Leases, cheques and tenants under control: every rent date, cheque and renewal tracked, with reminders before anything is missed.",
    scope=["Properties, units and tenants; lease contracts with documents",
           "Post-dated cheques register: due, deposited, cleared, bounced",
           "Renewal and expiry reminders; rent statements per tenant and owner",
           "Maintenance requests and costs per unit; income per property",
           "Confidential access by role; full audit log"],
    options=[("Property system", "Everything above", "from AED 40,000"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="Test version in 4 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="own", lines=["SYS-PROPERTY", "SYS-CARE"])

tpl(code="SYS-TRAINING", title="Training centre system", group="Business systems",
    intro="Courses, batches, attendance and certificates in one system - with certificates students and employers can verify.",
    scope=["Courses, batches, trainers and rooms",
           "Student registration, fees and invoices",
           "Attendance by class; results and assessments",
           "Certificates as PDF with QR verification",
           "Reports per course and trainer"],
    options=[("Training system", "Everything above", "[price]"), ("Care plan", "Hosting, backups, support and updates", "[price] / month")],
    timeline="3-4 weeks.", payment=PAY_SYS, after=SYS_AFTER, proof="own", lines=["SYS-TRAINING", "SYS-CARE"])

tpl(code="SYS-APP", title="Staff and customer phone apps", group="Business systems",
    intro="A phone app for your staff or customers that installs straight from the browser - no app store wait - and works with your Global Link system.",
    scope=["App icon on the home screen (Android and iPhone), English and Arabic",
           "Staff app: check-in, tasks, photos, requests; or customer app: orders, status, invoices, news",
           "Sign-in by code and PIN; stays signed in on the user's phone",
           "Works with your existing Global Link system"],
    options=[("Phone app", "One app (staff or customer)", "[price]")],
    timeline="2-3 weeks.", payment=PAY_SYS, after=SYS_AFTER,
    excluded=["App Store / Google Play publishing (a separate later step, needs your developer accounts)"],
    proof="hr", lines=["SYS-APP"])

tpl(code="SOC-MANAGED", title="Managed social media (English & Arabic)", group="Marketing & documents",
    intro="Your social media handled every month: posts and short videos in English and Arabic, planned, designed and scheduled - you approve before anything goes out.",
    scope=["Monthly content plan agreed with you",
           "Posts and short videos (reels) in English and Arabic, in your brand style",
           "Scheduling on Instagram, Facebook, LinkedIn and TikTok",
           "Monthly report: reach, engagement and best posts",
           "AI-assisted production; every post approved by you; AI-generated images and presenters are labelled"],
    options=[("Managed social media", "Monthly, minimum 3 months", "AED 2,500-4,000 / month")],
    timeline="First month's plan within 5 working days of signing.",
    payment=PAY_MONTHLY,
    excluded=["Paid ad spend", "Professional photo or video shoots on location", "Replying to comments and messages, unless agreed"],
    no_common=True, proof="doc", lines=["SOC-MANAGED"])

tpl(code="DOC-PROFILE", title="Company profile and proposal design", group="Marketing & documents",
    intro="A company profile or proposal template that looks like a big company made it - in English and Arabic, ready to print and send as PDF.",
    scope=["Content structure and copy editing from your information",
           "Design in your brand: cover, pages, icons, charts",
           "English, Arabic or both; print-ready PDF and a lighter PDF for email",
           "Editable source on request"],
    options=[("Proposal template", "Up to 8 pages", "AED 2,000"), ("Company profile", "Up to 16 pages", "AED 3,500-5,000")],
    timeline="7-10 working days.", payment=PAY_WEB,
    excluded=["Printing", "Professional photography"], no_common=True, proof="doc", lines=["DOC-PROFILE"])

tpl(code="GBP-SETUP", title="Google Business Profile and local SEO", group="Marketing & documents",
    intro="Be found on Google Maps and local searches: a complete, verified Google Business Profile linked to your website.",
    scope=["Profile created or cleaned up: categories, services, hours, areas served",
           "Photos, description in English and Arabic",
           "Linked to your website and WhatsApp; review link to share with happy customers",
           "Website checked for local search basics (titles, location page, schema)"],
    options=[("Profile setup", "One location", "AED 1,500")],
    timeline="5 working days, plus Google's verification time.",
    payment=PAY_SMALL,
    excluded=["Google's verification steps are done by you (postcard, call or video)", "Paid Google Ads"],
    no_common=True, proof="web", lines=["GBP-SETUP"])
