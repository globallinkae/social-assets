#!/usr/bin/env python3
"""P7 part 2 REWORK (20 Dec 2026) -> landing pages bundle v2.1. Replaces the 19 Dec v2.0 script (public booking link,
retired by Abrar's 22:06 change). Flow now: the client REQUESTS a free 20-minute online demo on Microsoft Teams through
the page's enquiry form (or WhatsApp); the form asks the qualifying questions (Abrar 22:09); the enquiry reaches
info@global-link.ae as one email (layout: contact_mail_v2.php + CONTACT-EMAIL-LAYOUT.md, build only - no server change);
the Global Link support team confirms a time Monday-Thursday 10:00-15:00. No booking link anywhere.

Run after bundle.py, on out/lp (in place):
    python3 cta_v2.py                 # or: python3 cta_v2.py --dir /some/copy/lp
Per page:
 1. hero: main button "Request a free 20-minute online demo (Microsoft Teams)" -> the form; WhatsApp second;
    line under it "Our team will confirm a time with you, Monday to Thursday."
 2. header: "WhatsApp us" -> "Request a free demo" (-> the form).
 3. form section: heading + intro about the demo request.
 4. form: + industry (pre-filled with the page's industry), + number of staff (or children) where the existing
    "need" list is not already a size list, + meeting type (online demo default / office visit), + preferred day
    (Mon-Thu) + preferred time (10-12 / 12-15); submit "Request my online demo"; thank-you text = team will confirm.
 5. WhatsApp pre-filled text and the WhatsApp fallback message carry the request + all answers.
"""
import os, re, sys, json, glob

D = os.path.dirname(os.path.abspath(__file__))
LP = sys.argv[sys.argv.index('--dir') + 1] if '--dir' in sys.argv else D + '/out/lp'

# page type -> (English industry, Arabic industry) pre-filled in the form (the visitor can change it)
IND = {
 'ac-mep-maintenance': ('AC & MEP maintenance', 'صيانة التكييف والأعمال الكهروميكانيكية'),
 'accounting-firms': ('Accounting & audit firm', 'مكتب محاسبة وتدقيق'),
 'ai-payroll': ('Contracting / manpower', 'مقاولات / توريد عمالة'),
 'auto-garages': ('Garage & auto workshop', 'كراج وورشة سيارات'),
 'car-rental': ('Car rental & leasing', 'تأجير السيارات'),
 'catering': ('Catering & central kitchen', 'التموين والمطابخ المركزية'),
 'cleaning': ('Cleaning company', 'شركة تنظيف'),
 'clinics': ('Clinic / medical centre', 'عيادة / مركز طبي'),
 'contracting': ('Contracting', 'مقاولات'),
 'engineering-consultancies': ('Engineering consultancy', 'مكتب استشارات هندسية'),
 'equipment-rental': ('Crane & equipment rental', 'تأجير الرافعات والمعدات'),
 'events': ('Events & exhibitions', 'الفعاليات والمعارض'),
 'furniture-joinery': ('Furniture & joinery', 'الأثاث والنجارة'),
 'gyms': ('Gym & fitness', 'نادٍ رياضي ولياقة'),
 'interior-fitout': ('Interior fit-out', 'التشطيبات الداخلية'),
 'it-companies': ('IT company', 'شركة تقنية معلومات'),
 'laundry': ('Laundry & dry cleaning', 'مغسلة وتنظيف جاف'),
 'law-firms': ('Law firm', 'مكتب محاماة'),
 'logistics': ('Logistics & delivery', 'الخدمات اللوجستية والتوصيل'),
 'manpower': ('Manpower supply', 'توريد العمالة'),
 'marine': ('Marine services', 'الخدمات البحرية'),
 'nurseries': ('Nursery', 'حضانة'),
 'pest-control': ('Pest control', 'مكافحة الآفات'),
 'pharmacies': ('Pharmacy', 'صيدلية'),
 'printing-signage': ('Printing & signage', 'الطباعة واللوحات الإعلانية'),
 'private-offices': ('Private / family office', 'مكتب خاص / مكتب عائلي'),
 'real-estate': ('Real estate & property management', 'العقارات وإدارة الأملاك'),
 'recruitment-agencies': ('Recruitment agency', 'مكتب توظيف'),
 'restaurants': ('Restaurant & café', 'مطاعم ومقاهٍ'),
 'retail': ('Retail / shopping centre', 'تجزئة / مركز تسوق'),
 'salons-spas': ('Salon & spa', 'صالون وسبا'),
 'schools-training': ('Training centre / school', 'مركز تدريب / مدرسة'),
 'security-services': ('Security services', 'خدمات الحراسة الأمنية'),
 'trading': ('Trading company', 'شركة تجارية'),
 'travel-agencies': ('Travel agency', 'وكالة سفر وسياحة'),
 'veterinary-clinics': ('Veterinary clinic', 'عيادة بيطرية'),
 'website': ('', ''),           # websites page: any industry -> empty, visitor types it
}
SIZE_RE = re.compile(r'children|staff|cleaners|workers|Under 50|طفل|موظف|عامل|أقل من 50')

T = {
 'en': dict(
   req='Request a free 20-minute online demo (Microsoft Teams)', nav='Request a free demo', wa='WhatsApp us',
   note='Our team will confirm a time with you, Monday to Thursday.',
   h2='Request a free 20-minute online demo',
   sub='Answer a few quick questions and our team will confirm a time with you for a free 20-minute online demo on Microsoft Teams, Monday to Thursday. We reply within working hours.',
   sub_q='Prefer to see examples first? Request a free 20-minute online demo on Microsoft Teams, or ask for a quote below. Our team will confirm a time with you, Monday to Thursday.',
   industry='Industry', industry_ph='e.g. trading, clinic', size='Number of staff', size_n='Number of children',
   sizes=['1 – 10', '11 – 50', '51 – 200', 'More than 200'],
   meet='Meeting type', online='Online demo on Microsoft Teams', visit='Office visit (subject to availability)',
   day='Preferred day', days=['Any day (Mon – Thu)', 'Monday', 'Tuesday', 'Wednesday', 'Thursday'],
   time='Preferred time (UAE)', times=['Morning, 10:00 – 12:00', 'Early afternoon, 12:00 – 15:00', 'Either'],
   hours='Online demos run Monday to Thursday, 10:00 – 15:00 (UAE time).',
   submit='Request my online demo', submit_q='Send request',
   ok='Thank you. Our team will contact you shortly to confirm a time for your online demo (Monday to Thursday).',
   ok_q='Thank you. Our team will contact you shortly with your quote and to confirm a time if you asked for a demo.',
   wa_head='Hello Global Link, I would like to request a free 20-minute online demo (Microsoft Teams)',
   keys=dict(name='Name', company='Company', industry='Industry', size='Staff / children', phone='Mobile / WhatsApp', email='Email',
             need='Need', meeting='Meeting', day='Preferred day', time='Preferred time', message='Message')),
 'ar': dict(
   req='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)', nav='اطلب عرضاً مجانياً', wa='تواصل عبر واتساب',
   note='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
   h2='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة',
   sub='أجب عن بضعة أسئلة سريعة وسيؤكد فريقنا معك موعد عرض توضيحي مجاني لمدة 20 دقيقة على Microsoft Teams، من الإثنين إلى الخميس. نرد خلال ساعات العمل.',
   sub_q='تفضّل أن ترى أمثلة أولاً؟ اطلب عرضاً توضيحياً مجانياً لمدة 20 دقيقة على Microsoft Teams، أو اطلب عرض سعر أدناه. سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.',
   industry='مجال العمل', industry_ph='مثلاً: تجارة، عيادة', size='عدد الموظفين', size_n='عدد الأطفال',
   sizes=['1 – 10', '11 – 50', '51 – 200', 'أكثر من 200'],
   meet='نوع الاجتماع', online='عرض توضيحي عبر الإنترنت على Microsoft Teams', visit='زيارة إلى مكتبكم (حسب التوفر)',
   day='اليوم المفضل', days=['أي يوم (الإثنين – الخميس)', 'الإثنين', 'الثلاثاء', 'الأربعاء', 'الخميس'],
   time='الوقت المفضل (بتوقيت الإمارات)', times=['صباحاً، 10:00 – 12:00', 'بعد الظهر، 12:00 – 15:00', 'أي وقت منهما'],
   hours='العروض التوضيحية عبر الإنترنت من الإثنين إلى الخميس، 10:00 – 15:00 (بتوقيت الإمارات).',
   submit='اطلب العرض التوضيحي', submit_q='أرسل الطلب',
   ok='شكراً لك. سيتواصل معك فريقنا قريباً لتأكيد موعد العرض التوضيحي (من الإثنين إلى الخميس).',
   ok_q='شكراً لك. سيتواصل معك فريقنا قريباً بعرض السعر ولتأكيد موعد العرض التوضيحي إن طلبته.',
   wa_head='مرحباً جلوبال لينك، أرغب في طلب عرض توضيحي مجاني عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
   keys=dict(name='الاسم', company='الشركة', industry='المجال', size='الموظفون / الأطفال', phone='الجوال / واتساب', email='البريد',
             need='المطلوب', meeting='الاجتماع', day='اليوم المفضل', time='الوقت المفضل', message='الرسالة')),
}

def wa_text(s, ar):
    """WhatsApp pre-filled message: request the online demo (keeps the page's subject)."""
    if not ar:
        s2 = re.sub(r'I would like a confidential demo of ', 'I would like to request a free, confidential 20-minute online demo (Microsoft Teams) of ', s)
        s2 = re.sub(r'I would like a demo of ', 'I would like to request a free 20-minute online demo (Microsoft Teams) of ', s2)
        s2 = s2.replace('I would like to talk about a website or system', 'I would like to request a free 20-minute online demo (Microsoft Teams) about a website or system')
        s2 = s2.replace('I would like a quote for a website.', 'I would like a quote for a website and a free 20-minute online call (Microsoft Teams).')
    else:
        R = 'أرغب في طلب عرض توضيحي مجاني عبر الإنترنت (20 دقيقة على Microsoft Teams)'
        s2 = s.replace('أرغب في عرض توضيحي سري ل', 'أرغب في طلب عرض توضيحي سري ومجاني عبر الإنترنت (20 دقيقة على Microsoft Teams) ل')
        s2 = s2.replace('أرغب في عرض توضيحي ل', R + ' ل')
        s2 = s2.replace('أرغب في التحدث عن موقع أو نظام', R + ' عن موقع أو نظام')
        s2 = s2.replace('أرغب في عرض سعر لموقع إلكتروني.', 'أرغب في عرض سعر لموقع إلكتروني ومكالمة مجانية عبر الإنترنت (20 دقيقة على Microsoft Teams).')
    assert s2 != s, ('WhatsApp text not converted', s)
    return s2

CSS = ('<style>.btn.rq{background:var(--cy);color:#03222A;white-space:normal;text-align:center;line-height:1.3}'
       '.rq-note{margin:10px 0 0;font-size:14px;opacity:.85}'
       'fieldset.mt{border:0;padding:0;margin:0;display:grid;gap:6px;min-width:0}'
       'fieldset.mt legend{font-size:14px;font-weight:600;padding:0;margin-bottom:6px}'
       'fieldset.mt label{display:flex;align-items:center;gap:8px;font-weight:500}'
       'fieldset.mt input{width:auto;margin:0;accent-color:var(--pur)}'
       '.hrs{font-size:13px;color:var(--mu);margin:-4px 0 0}</style>')

def opts(xs): return ''.join(f'<option>{x}</option>' for x in xs)

def form_fields(L, typ, need_is_size, ar):
    ind_en, ind_ar = IND[typ]; ind = ind_ar if ar else ind_en
    ind_in = (f'<label>{L["industry"]}<input name="industry" value="{ind}" autocomplete="off"></label>' if ind else
              f'<label>{L["industry"]}<input name="industry" placeholder="{L["industry_ph"]}" autocomplete="off"></label>')
    if need_is_size:
        row = ind_in
    else:
        lab = L['size_n'] if typ == 'nurseries' else L['size']
        row = f'<div class="row2">{ind_in}<label>{lab}<select name="size">{opts(L["sizes"])}</select></label></div>'
    return row

def meeting_fields(L):
    return (f'<fieldset class="mt"><legend>{L["meet"]}</legend>'
            f'<label><input type="radio" name="meeting" value="{L["online"]}" checked>{L["online"]}</label>'
            f'<label><input type="radio" name="meeting" value="{L["visit"]}">{L["visit"]}</label></fieldset>'
            f'<div class="row2"><label>{L["day"]}<select name="day">{opts(L["days"])}</select></label>'
            f'<label>{L["time"]}<select name="time">{opts(L["times"])}</select></label></div>'
            f'<p class="hrs">{L["hours"]}</p>')

def convert(path):
    t = open(path, encoding='utf-8').read()
    if 'class="btn rq"' in t or 'data-book' in t: raise SystemExit(f'{path}: already converted - run bundle.py first')
    ar = path.endswith('-ar.html'); L = T['ar' if ar else 'en']
    form = 'quote' if 'href="#quote"' in t and 'id="quote"' in t else 'demo'
    assert f'id="{form}"' in t, path
    typ = re.search(r'name="type" value="([^"]*)"', t).group(1); assert typ in IND, (path, typ)
    n0 = t.count('data-wa')
    # 1. hero: request button (-> form) first, WhatsApp second, note under it
    t, n = re.subn(r'<div class="cta"><a class="btn wa" data-wa href="#">[^<]*</a><a class="btn gh" href="#(demo|quote)">[^<]*</a></div>',
                   lambda m: (f'<div class="cta"><a class="btn rq" data-req href="#{m.group(1)}">{L["req"]}</a>'
                              f'<a class="btn gh" data-wa href="#">{L["wa"]}</a></div><p class="rq-note">{L["note"]}</p>'), t)
    assert n == 1, (path, 'hero', n)
    # 2. header
    t, n = re.subn(r'<a class="btn wa sm" data-wa href="#">[^<]*</a></nav>', f'<a class="btn pr sm" data-req href="#{form}">{L["nav"]}</a></nav>', t)
    assert n == 1, (path, 'nav', n)
    # 3. form section heading + intro
    def sec(m):
        h2, sub = m.group(2), m.group(3)
        if form == 'demo':
            h2 = L['h2']
            sub = L['sub'] if not sub.startswith(('Send us one real', 'أرسل لنا صفحة')) else sub + ' ' + L['note']
        else:
            sub = L['sub_q']
        return f'{m.group(1)}<h2>{h2}</h2><p class="sub">{sub}</p>'
    t, n = re.subn(r'(<section id="' + form + r'"><div class="w split"><div>)<h2>([^<]*)</h2><p class="sub">([^<]*)</p>', sec, t)
    assert n == 1, (path, 'form section', n)
    # 4. form fields: industry/size after the email row; meeting type + day/time before the hidden type field
    fm = re.search(r'<form id="lead".*?</form>', t, re.S); f = fm.group(0)
    need = re.search(r'<select name="need">(.*?)</select>', f).group(1)
    f, n = re.subn(r'(<input name="email"[^>]*></label></div>\n?)', lambda m: m.group(1) + form_fields(L, typ, bool(SIZE_RE.search(need)), ar), f)
    assert n == 1, (path, 'email row', n)
    f, n = re.subn(r'(<input type="hidden" name="type")', lambda m: meeting_fields(L) + m.group(1), f); assert n == 1, (path, 'type', n)
    f, n = re.subn(r'type="submit">[^<]*</button>', f'type="submit">{L["submit_q"] if form == "quote" else L["submit"]}</button>', f); assert n == 1
    f, n = re.subn(r'<div class="ok">[^<]*</div>', f'<div class="ok">{L["ok_q"] if form == "quote" else L["ok"]}</div>', f); assert n == 1
    t = t[:fm.start()] + f + t[fm.end():]
    # 5. WhatsApp pre-filled text + fallback message with every answer (labelled in the page language)
    m = re.search(r'WT=("(?:[^"\\]|\\.)*")', t); s = json.loads(m.group(1))
    t = t[:m.start(1)] + json.dumps(wa_text(s, ar), ensure_ascii=False) + t[m.end(1):]
    old = "var msg=WT+'\\n\\n'+['name','company','phone','email','need','message'].map(function(k){var v=fd.get(k);return v?k+': '+v:''})"
    assert old in t, (path, 'fallback msg')
    t = t.replace(old, "var K=" + json.dumps(L['keys'], ensure_ascii=False) + ";var msg=WT+'\\n\\n'+['name','company','industry','size','phone','email','need','meeting','day','time','message'].map(function(k){var v=fd.get(k);return v?K[k]+': '+v:''})")
    t = t.replace('or book a call below.', 'or request a free online demo below.').replace('أو احجز مكالمة أدناه.', 'أو اطلب عرضاً توضيحياً مجانياً عبر الإنترنت أدناه.')
    t = t.replace('</head>', CSS + '</head>', 1)
    assert t.count('data-wa') == n0 - 1 and t.count('data-req') == 2, (path, n0, t.count('data-wa'), t.count('data-req'))
    for bad in ('{BOOKING_URL}', 'data-book', 'Book a', 'احجز', 'Muhammad Abrar', 'founder', 'محمد أبرار', 'مؤسس'):
        assert bad not in t, (path, bad)
    open(path, 'w', encoding='utf-8').write(t)
    return form

README_V21 = [
 'WHAT CHANGED IN v2.1 (20 Dec 2026, early morning) - online demo by REQUEST (Abrar 19 Dec 22:06 + 22:09)',
 '- Replaces v2.0 (19 Dec night, DO NOT USE: it had a public "Book a time" link {BOOKING_URL}, retired by Abrar).',
 '- Every page (74): main button "Request a free 20-minute online demo (Microsoft Teams)" /',
 '  «اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)» -> opens the page\'s enquiry form;',
 '  second button WhatsApp; line under them "Our team will confirm a time with you, Monday to Thursday."',
 '  Header button "WhatsApp us" -> "Request a free demo". No booking link anywhere; no booking script.',
 '- Form section heading "Request a free 20-minute online demo"; the form now asks the qualifying questions:',
 '  name, company, mobile/WhatsApp, email (optional), industry (pre-filled with the page\'s industry, can be changed),',
 '  number of staff (or children on the nursery page; skipped where the "need" list already asks the size),',
 '  what they need, meeting type (online demo on Microsoft Teams = default / office visit subject to availability),',
 '  preferred day (any / Monday-Thursday) and time (10:00-12:00 / 12:00-15:00), message. Button "Request my online',
 '  demo" (websites: "Send request"). Thank-you: our team will confirm a time (Mon-Thu).',
 '- The form posts the new fields industry, size, meeting, day, time to /contact.php together with the old ones.',
 '  How the live contact.php treats unknown fields cannot be seen from outside (the PHP is only on the server).',
 '  Before or with this upload, contact.php should build the email to info@global-link.ae as described in',
 '  CONTACT-EMAIL-LAYOUT.md (drop-in code: contact_mail_v2.php, both in this zip, NOT uploaded; the server change',
 '  needs Abrar\'s OK). Until then the new answers may be missing from the email.',
 '- WhatsApp pre-filled text asks to request the online demo; if contact.php fails, WhatsApp opens with every',
 '  answer labelled in the page language.',
 '- Text, pictures and prices otherwise the same as v1.12.', '']

if __name__ == '__main__':
    pages = sorted(glob.glob(LP + '/*.html')); assert pages, LP
    for p in pages: convert(p)
    print(f'{len(pages)} pages converted (request flow, no booking link)')
    rd = os.path.join(os.path.dirname(LP), 'README-UPLOAD.txt')
    if os.path.exists(rd):
        r = open(rd, encoding='utf-8').read(); head, rest = r.split('\n', 1)
        intro, tail = rest.lstrip('\n').split('\n\n', 1)
        new = ['Global Link - ALL landing pages in one bundle v2.1 (built 20 Dec 2026, NOT uploaded)', intro, ''] + README_V21
        open(rd, 'w', encoding='utf-8').write('\n'.join(new) + '\n' + tail)
