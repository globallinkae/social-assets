#!/usr/bin/env python3
"""P7 part 2 (19 Dec 2026): landing pages bundle v2.0 - every call to action becomes
"Book a free 20-minute online demo (Microsoft Teams)" with the booking link {BOOKING_URL};
the enquiry form stays as the second option and WhatsApp stays (floating button + form section).

Run after bundle.py, on out/lp (in place):
    python3 cta_v2.py                         # placeholder {BOOKING_URL}: booking buttons fall back to the page's form
    BOOKING_URL=https://outlook.office365.com/book/... python3 cta_v2.py    # once the Microsoft Bookings page exists
    python3 cta_v2.py --dir /some/copy/lp     # transform another folder (used by check_book.js self-test)

ONE constant: BOOKING (below, or the BOOKING_URL environment variable). Each page carries it once, in the small
booking script at the end of <body>. While it is still the placeholder, the buttons point to #demo / #quote (the
form) so nothing is broken; when it is a real https:// link, the buttons open it in a new tab and GA4 gets
generate_lead {method: 'booking'} + book_demo_click.
"""
import os, re, sys, json, glob

BOOKING = os.environ.get('BOOKING_URL', '{BOOKING_URL}')
D = os.path.dirname(os.path.abspath(__file__))
LP = sys.argv[sys.argv.index('--dir') + 1] if '--dir' in sys.argv else D + '/out/lp'

T = {
 'en': dict(book='Book a free 20-minute online demo (Microsoft Teams)', nav='Book a free demo', enquiry='Send an enquiry',
            h2='Book a free 20-minute online demo',
            sub='Pick a time for a free 20-minute online demo on Microsoft Teams, or send the form and we will arrange a time with you. We reply within working hours, usually within the hour.',
            sub_q='Prefer to see it first? Book a free 20-minute online demo on Microsoft Teams, or tell us a little about your business below. We reply within working hours, usually within the hour.',
            note='On Microsoft Teams · at a time that suits you · no visit needed'),
 'ar': dict(book='احجز عرضاً توضيحياً مجانياً لمدة 20 دقيقة عبر الإنترنت (Microsoft Teams)', nav='احجز عرضاً مجانياً', enquiry='أرسل استفساراً',
            h2='احجز عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة',
            sub='اختر وقتاً لعرض توضيحي مجاني لمدة 20 دقيقة على Microsoft Teams، أو أرسل النموذج وسنرتّب الموعد معك. نرد خلال ساعات العمل، وعادةً خلال ساعة.',
            sub_q='تفضّل أن تراه أولاً؟ احجز عرضاً توضيحياً مجانياً لمدة 20 دقيقة على Microsoft Teams، أو أخبرنا قليلاً عن نشاطك أدناه. نرد خلال ساعات العمل، وعادةً خلال ساعة.',
            note='على Microsoft Teams · في الوقت الذي يناسبك · دون الحاجة إلى زيارة'),
}

EN_BOOK = 'to book a free 20-minute online demo (Microsoft Teams)'
AR_BOOK = 'حجز عرض توضيحي مجاني عبر الإنترنت (20 دقيقة على Microsoft Teams)'

def wa_text(s, ar):
    """WhatsApp pre-filled message: ask for the online demo."""
    if not ar:
        s2 = re.sub(r'I would like a confidential demo of ', 'I would like to book a free, confidential 20-minute online demo (Microsoft Teams) of ', s)
        s2 = re.sub(r'I would like a demo of ', 'I would like ' + EN_BOOK + ' of ', s2)
        s2 = s2.replace('I would like to talk about a website or system', 'I would like ' + EN_BOOK + ' about a website or system')
        s2 = s2.replace('I would like a quote for a website.', 'I would like ' + EN_BOOK + ' and a quote for a website.')
    else:
        s2 = s.replace('أرغب في عرض توضيحي سري ل', 'أرغب في حجز عرض توضيحي سري ومجاني عبر الإنترنت (20 دقيقة على Microsoft Teams) ل')
        s2 = s2.replace('أرغب في عرض توضيحي ل', 'أرغب في ' + AR_BOOK + ' ل')
        s2 = s2.replace('أرغب في التحدث عن موقع أو نظام', 'أرغب في ' + AR_BOOK + ' عن موقع أو نظام')
        s2 = s2.replace('أرغب في عرض سعر لموقع إلكتروني.', 'أرغب في ' + AR_BOOK + ' وعرض سعر لموقع إلكتروني.')
    assert s2 != s, ('WhatsApp text not converted', s)
    return s2

CSS = ('<style>.btn.bk{background:var(--cy);color:#03222A;white-space:normal;text-align:center;line-height:1.3}'
       '.bk-note{margin:10px 0 0;font-size:14px;opacity:.85}.bk-row{margin:14px 0 6px}</style>')

def book_js():
    return """<script>
(function(){
 var B=%s, ok=/^https:\\/\\//.test(B), P=location.pathname.split('/').pop().replace('.html','');
 function g(){try{window.gtag&&gtag.apply(null,arguments)}catch(e){}}
 document.querySelectorAll('a[data-book]').forEach(function(a){
   if(ok){a.href=B;a.target='_blank';a.rel='noopener';}
   a.addEventListener('click',function(){g('event','book_demo_click',{page:P,ready:ok});if(ok)g('event','generate_lead',{method:'booking',page:P});});
 });
})();
</script>""" % json.dumps(BOOKING)

def convert(path):
    t = open(path, encoding='utf-8').read()
    if 'data-book' in t: raise SystemExit(f'{path}: already converted - run bundle.py first')
    ar = path.endswith('-ar.html'); L = T['ar' if ar else 'en']
    form = 'quote' if 'href="#quote"' in t and 'id="quote"' in t else 'demo'
    assert f'id="{form}"' in t, path
    n0 = t.count('data-wa')
    # 1. hero: booking button first, enquiry form second (WhatsApp stays on the floating button)
    t, n = re.subn(r'<div class="cta"><a class="btn wa" data-wa href="#">[^<]*</a><a class="btn gh" href="#(demo|quote)">([^<]*)</a></div>',
                   lambda m: (f'<div class="cta"><a class="btn bk" data-book href="#{m.group(1)}">{L["book"]}</a>'
                              f'<a class="btn gh" href="#{m.group(1)}">{m.group(2) if m.group(1) == "quote" else L["enquiry"]}</a></div>'
                              f'<p class="bk-note">{L["note"]}</p>'), t)
    assert n == 1, (path, 'hero', n)
    # 2. header: WhatsApp us -> Book a free demo
    t, n = re.subn(r'<a class="btn wa sm" data-wa href="#">[^<]*</a></nav>', f'<a class="btn pr sm" data-book href="#{form}">{L["nav"]}</a></nav>', t)
    assert n == 1, (path, 'nav', n)
    # 3. form section: heading + intro + booking button above the form
    def sec(m):
        h2, sub = m.group(2), m.group(3)
        if form == 'demo':
            h2 = L['h2']
            sub = L['sub'] if not sub.startswith(('Send us one real', 'أرسل لنا صفحة')) else sub
        else:
            sub = L['sub_q']
        return f'{m.group(1)}<h2>{h2}</h2><p class="sub">{sub}</p><p class="bk-row"><a class="btn bk" data-book href="#lead">{L["book"]}</a></p>'
    t, n = re.subn(r'(<section id="' + form + r'"><div class="w split"><div>)<h2>([^<]*)</h2><p class="sub">([^<]*)</p>', sec, t)
    assert n == 1, (path, 'form section', n)
    # 4. WhatsApp pre-filled text
    m = re.search(r'WT=("(?:[^"\\]|\\.)*")', t); s = json.loads(m.group(1))
    t = t[:m.start(1)] + json.dumps(wa_text(s, ar)) + t[m.end(1):]
    # 5. style + booking script (the one place the link lives)
    t = t.replace('</head>', CSS + '</head>', 1)
    i = t.rindex('</body>'); t = t[:i] + book_js() + '\n' + t[i:]
    assert t.count('data-wa') == n0 - 2 and t.count('data-wa') >= 1, (path, 'whatsapp links', n0, t.count('data-wa'))
    assert t.count('data-book href') == 3, (path, t.count('data-book href'))
    open(path, 'w', encoding='utf-8').write(t)
    return form

if __name__ == '__main__':
    pages = sorted(glob.glob(LP + '/*.html'))
    assert pages, LP
    forms = {}
    for p in pages: forms[os.path.basename(p)] = convert(p)
    print(f'{len(pages)} pages converted, booking link = {BOOKING!r}', '(placeholder: buttons fall back to the form)' if not BOOKING.startswith('https://') else '')
    rd = os.path.join(os.path.dirname(LP), 'README-UPLOAD.txt')
    if os.path.exists(rd):
        r = open(rd, encoding='utf-8').read()
        head, rest = r.split('\n', 1)
        new = ['Global Link - ALL landing pages in one bundle v2.0 (built 19 Dec 2026, NOT uploaded)', rest.split('\n\n', 1)[0].lstrip('\n'), '',
               'WHAT CHANGED IN v2.0 (19 Dec, night) - sales by online demo first (Abrar, 19 Dec)',
               '- Every page (74): the main button is now "Book a free 20-minute online demo (Microsoft Teams)" /',
               '  «احجز عرضاً توضيحياً مجانياً لمدة 20 دقيقة عبر الإنترنت (Microsoft Teams)», with a line under it: on Microsoft',
               '  Teams, at a time that suits you, no visit needed. The enquiry form is the second button ("Send an enquiry";',
               '  websites keeps "Get a free quote"). The header button "WhatsApp us" became "Book a free demo".',
               '- Form section: heading "Book a free 20-minute online demo" + a booking button above the form; the form itself,',
               '  its checks and the WhatsApp fallback are unchanged.',
               '- WhatsApp stays (floating green button, and on ai-payroll the "send one timesheet page" button). Its pre-filled',
               '  message now asks to book a free 20-minute online demo (Microsoft Teams).',
               '- BOOKING LINK: still the placeholder {BOOKING_URL}. It sits ONCE per page, in the small script at the end of',
               '  <body> (var B=...). While it is the placeholder, the booking buttons simply scroll to the form, so the pages',
               '  work as they are. When the Microsoft Bookings page exists: rebuild with',
               '  BOOKING_URL=<link> python3 src/lp-qa/cta_v2.py (after bundle.py), or replace {BOOKING_URL} in the 74 files.',
               '  GA4: book_demo_click (every click) + generate_lead {method: booking} once the link is real.',
               '- Text, pictures and prices otherwise the same as v1.12.', '']
        open(rd, 'w', encoding='utf-8').write('\n'.join(new) + '\n' + rest.split('\n\n', 1)[1])
