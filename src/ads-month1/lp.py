#!/usr/bin/env python3
"""Build the month-1 ad landing pages (EN + AR) into ads/lp/. Upload the lp/ folder to public_html/lp/ on global-link.ae."""
import os, shutil, json
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
# 13 Dec: OUT defaults to src/ads-month1/lp (the committed pages); IMG = original screens (not in the repo) or, if missing,
# the already-resized lp/img (then images are kept as they are and only the HTML is rebuilt).
OUT = os.path.abspath(os.environ.get('OUT', D + '/lp')); IMG = os.path.abspath(os.environ.get('IMG', D + '/../../prof/img'))
os.makedirs(OUT + '/img', exist_ok=True)
for f, w in ([] if not os.path.isdir(IMG) else [('logo.png', 0), ('aacc-web.jpg', 1400), ('ew-phone.jpg', 600), ('lt-phone.jpg', 600), ('lt-web.jpg', 1400), ('ew-web.jpg', 1400),
             ('uec-pay.jpg', 1400), ('uec-phone.jpg', 600), ('ts-camera.jpg', 600), ('ts-filled.jpg', 1400)]):
    if w == 0: shutil.copy(f"{IMG}/{f}", f"{OUT}/img/{f}"); continue
    im = Image.open(f"{IMG}/{f}").convert('RGB'); im.thumbnail((w, w * 3)); im.save(f"{OUT}/img/{f}", quality=80, optimize=True, progressive=True)

WA = '971505242292'
GA = 'G-LHDRMET5RN'

CSS = """
:root{--navy:#0B1330;--ink:#141A33;--pur:#5B2EE0;--cy:#22D3EE;--am:#F5B82E;--bg:#F6F7FB;--tx:#1B2333;--mu:#5B6478;--ln:#E5E8F0}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font-family:Inter,'IBM Plex Sans Arabic',system-ui,sans-serif;color:var(--tx);background:#fff;line-height:1.6;font-size:17px}
[dir=rtl] body,body[dir=rtl]{font-family:'IBM Plex Sans Arabic',Inter,system-ui,sans-serif}
a{color:inherit}img{max-width:100%;display:block}
.w{max-width:1160px;margin:0 auto;padding:0 20px}
.top{position:sticky;top:0;z-index:20;background:rgba(11,19,48,.92);backdrop-filter:blur(8px);color:#fff}
.top .w{display:flex;align-items:center;justify-content:space-between;height:64px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:19px;text-decoration:none}.brand img{width:34px;height:34px}
.top nav{display:flex;gap:10px;align-items:center}.lang{font-size:14px;opacity:.85;text-decoration:none;padding:6px 10px}
.btn{display:inline-flex;align-items:center;gap:8px;border:0;cursor:pointer;font:inherit;font-weight:700;text-decoration:none;border-radius:12px;padding:14px 22px;font-size:16px}
.btn.wa{background:#25D366;color:#06301A}.btn.pr{background:var(--cy);color:#03222A}.btn.gh{background:rgba(255,255,255,.1);color:#fff;border:1px solid rgba(255,255,255,.25)}
.btn.sm{padding:9px 14px;font-size:14px;border-radius:10px}
.hero{background:radial-gradient(900px 600px at 85% 10%,rgba(91,46,224,.55),transparent 60%),radial-gradient(700px 500px at 0% 100%,rgba(34,211,238,.25),transparent 60%),var(--navy);color:#fff;padding:70px 0 80px;overflow:hidden}
.hero .w{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center}
.tag{display:inline-block;font-size:13px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:var(--cy);margin-bottom:14px}
[dir=rtl] .tag{letter-spacing:0}
h1{font-size:clamp(34px,5vw,54px);line-height:1.1;font-weight:800;letter-spacing:-.5px;margin-bottom:18px}h1 em{font-style:normal;color:var(--cy)}
[dir=rtl] h1{letter-spacing:0;line-height:1.3}
.hero p.lead{font-size:19px;color:#C9D0E6;max-width:560px;margin-bottom:26px}
.cta{display:flex;flex-wrap:wrap;gap:12px}
.offer{margin-top:22px;display:inline-flex;gap:10px;align-items:center;background:rgba(245,184,46,.14);border:1px solid rgba(245,184,46,.45);color:#FDE3A7;border-radius:12px;padding:10px 14px;font-size:15px}
.shot{position:relative}.shot .lap{border-radius:14px;box-shadow:0 30px 80px rgba(0,0,0,.5);border:8px solid #0d1017}
.shot .ph{position:absolute;width:30%;bottom:-30px;right:-10px;border-radius:26px;border:7px solid #0d1017;box-shadow:0 20px 50px rgba(0,0,0,.5)}
[dir=rtl] .shot .ph{right:auto;left:-10px}
section{padding:72px 0}section.alt{background:var(--bg)}
h2{font-size:clamp(26px,3.4vw,38px);line-height:1.2;font-weight:800;margin-bottom:12px}.sub{color:var(--mu);max-width:720px;margin-bottom:34px}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.card{background:#fff;border:1px solid var(--ln);border-radius:16px;padding:24px}.card h3{font-size:19px;margin-bottom:8px}.card p{color:var(--mu);font-size:15.5px}
.num{width:38px;height:38px;border-radius:10px;background:var(--navy);color:var(--cy);display:grid;place-items:center;font-weight:800;margin-bottom:14px}
.work{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.work figure{background:#fff;border:1px solid var(--ln);border-radius:16px;overflow:hidden}
.work img{aspect-ratio:16/10;object-fit:cover;object-position:top;width:100%}.work figcaption{padding:14px 18px;font-weight:600}.work figcaption span{display:block;color:var(--mu);font-weight:400;font-size:14px}
.pk{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.pk .card{display:flex;flex-direction:column}.pk .card.hi{border:2px solid var(--pur);box-shadow:0 14px 40px rgba(91,46,224,.15)}
.price{font-size:28px;font-weight:800;margin:6px 0 14px}.price small{font-size:14px;color:var(--mu);font-weight:500}
ul.ck{list-style:none;margin:0 0 20px;flex:1}ul.ck li{padding:6px 0 6px 28px;position:relative;font-size:15.5px}
[dir=rtl] ul.ck li{padding:6px 28px 6px 0}
ul.ck li:before{content:"✓";position:absolute;left:0;top:6px;color:#0E9F6E;font-weight:800}[dir=rtl] ul.ck li:before{left:auto;right:0}
.band{background:var(--navy);color:#fff;border-radius:20px;padding:34px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px;text-align:center}
.band b{display:block;font-size:30px;color:var(--cy)}.band span{color:#C9D0E6;font-size:15px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;counter-reset:s}
.flow .card{position:relative}
.note{background:#FFF7E6;border:1px solid #F7D9A0;border-radius:14px;padding:18px 20px;color:#6B4A0E;font-size:15.5px}
form{background:#fff;border:1px solid var(--ln);border-radius:18px;padding:26px;display:grid;gap:14px;box-shadow:0 20px 50px rgba(20,26,51,.08)}
label{font-size:14px;font-weight:600;display:grid;gap:6px}input,select,textarea{font:inherit;font-size:16px;padding:12px 14px;border:1px solid #CBD2E0;border-radius:10px;background:#fff;width:100%}
textarea{min-height:90px}.row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.err{display:none;color:#B42318;font-size:14px;font-weight:600;margin:0 0 10px}#lead .bad{border-color:#D92D20!important;box-shadow:0 0 0 3px rgba(217,45,32,.15)}
.ok{display:none;background:#E7F8EF;border:1px solid #9FDDB9;color:#0B5A33;border-radius:12px;padding:14px}
.faq details{border-bottom:1px solid var(--ln);padding:16px 0}.faq summary{font-weight:700;cursor:pointer}.faq p{color:var(--mu);margin-top:8px}
footer{background:var(--navy);color:#AEB6CF;padding:34px 0;font-size:14px}footer .w{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
.float{position:fixed;right:18px;bottom:18px;z-index:30;width:60px;height:60px;border-radius:50%;background:#25D366;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.25)}
[dir=rtl] .float{right:auto;left:18px}.float svg{width:32px;height:32px;fill:#fff}
@media(max-width:900px){.hero .w,.split{grid-template-columns:1fr}.g3,.work,.pk,.band{grid-template-columns:1fr}.g4,.flow{grid-template-columns:1fr 1fr}.top .btn.sm{display:none}.shot .ph{width:34%;bottom:-20px}}
@media(max-width:520px){.g4,.flow,.row2{grid-template-columns:1fr}section{padding:56px 0}.hero{padding:44px 0 64px}}
"""
WA_SVG = '<svg viewBox="0 0 32 32"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.9.8a3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.4z"/></svg>'

def js(page, wa_text):
    return """
<script>
(function(){
 var P=%s, WA='%s', WT=%s;
 function g(){try{window.gtag&&gtag.apply(null,arguments)}catch(e){}}
 var q=new URLSearchParams(location.search);
 ['utm_source','utm_medium','utm_campaign','utm_term','gclid','fbclid'].forEach(function(k){var v=q.get(k);if(v){try{sessionStorage.setItem(k,v)}catch(e){}}});
 function gv(k){try{return q.get(k)||sessionStorage.getItem(k)||''}catch(e){return q.get(k)||''}}
 document.querySelectorAll('a[data-wa]').forEach(function(a){
   a.href='https://wa.me/'+WA+'?text='+encodeURIComponent(WT);a.target='_blank';a.rel='noopener';
   a.addEventListener('click',function(){g('event','generate_lead',{method:'whatsapp',page:P});g('event','whatsapp_click',{page:P});});
 });
 var f=document.getElementById('lead');if(!f)return;
 f.addEventListener('submit',function(ev){
   ev.preventDefault();
   var ar=document.documentElement.lang==='ar',bad=[],nm=f.elements['name'],ph=f.elements['phone'],em=f.elements['email'];
   [nm,ph,em].forEach(function(x){x&&x.classList.remove('bad')});
   if(!nm.value.trim())bad.push(nm);
   if((ph.value.match(/\\d/g)||[]).length<7)bad.push(ph);
   if(em&&em.value.trim()&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em.value.trim()))bad.push(em);
   var er=f.querySelector('.err');if(!er){er=document.createElement('p');er.className='err';er.setAttribute('role','alert');f.querySelector('button').insertAdjacentElement('beforebegin',er);}
   if(bad.length){bad.forEach(function(x){x.classList.add('bad')});er.textContent=ar?'\u064a\u0631\u062c\u0649 \u0643\u062a\u0627\u0628\u0629 \u0627\u0644\u0627\u0633\u0645 \u0648\u0631\u0642\u0645 \u0647\u0627\u062a\u0641 \u0635\u062d\u064a\u062d (\u0648\u0627\u0644\u0628\u0631\u064a\u062f \u0627\u0644\u0625\u0644\u0643\u062a\u0631\u0648\u0646\u064a \u0625\u0646 \u0648\u064f\u062c\u062f).':'Please add your name and a valid phone number (and email, if given).';er.style.display='block';bad[0].focus();return;}
   er.style.display='none';var fd=new FormData(f);
   fd.set('source',gv('utm_source')||'landing');fd.set('channel',gv('utm_medium')||(gv('gclid')?'google-ads':(gv('fbclid')?'meta-ads':'direct')));
   fd.set('campaign',gv('utm_campaign')||P);fd.set('page','lp/'+P);fd.set('gclid',gv('gclid'));
   g('event','generate_lead',{method:'form',page:P});
   var msg=WT+'\\n\\n'+['name','company','phone','email','need','message'].map(function(k){var v=fd.get(k);return v?k+': '+v:''}).filter(Boolean).join('\\n');
   var done=function(){f.querySelector('.ok').style.display='block';f.querySelector('button').disabled=true;};
   fetch('/contact.php',{method:'POST',body:fd}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(t){var j=null;try{j=JSON.parse(t)}catch(e){}if(j&&typeof j==='object'&&(j.ok===false||j.success===false||j.status==='error'||j.error))throw 0;done();}).catch(function(){done();window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(msg),'_blank');});
 });
})();
</script>""" % (json.dumps(page), WA, json.dumps(wa_text))

def head(title, desc, lang, alt_href, page):
    d = ' dir="rtl"' if lang == 'ar' else ''
    return f"""<!doctype html><html lang="{lang}"{d}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="index,follow">
<link rel="canonical" href="https://global-link.ae/lp/{page}{'-ar' if lang=='ar' else ''}.html">
<link rel="alternate" hreflang="{lang}" href="https://global-link.ae/lp/{page}{'-ar' if lang=='ar' else ''}.html"><link rel="alternate" hreflang="{'en' if lang=='ar' else 'ar'}" href="https://global-link.ae/lp/{alt_href}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://global-link.ae/lp/img/{'aacc-web' if page=='websites' else 'ts-filled'}.jpg">
<link rel="icon" href="img/logo.png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
<style>{CSS}</style></head><body{d}>"""

def topbar(lang, alt_href, wa_label, lang_label):
    return f"""<header class="top"><div class="w"><a class="brand" href="/"><img src="img/logo.png" alt="">Global Link</a>
<nav><a class="lang" href="{alt_href}">{lang_label}</a><a class="btn wa sm" data-wa href="#">{wa_label}</a></nav></div></header>"""

def foot(lang):
    if lang == 'ar':
        return f"""<footer><div class="w"><div>© 2026 جلوبال لينك · أبوظبي، الإمارات العربية المتحدة</div><div><a href="/">global-link.ae</a> · <a href="/privacy.html">الخصوصية</a></div></div></footer><a class="float" data-wa href="#" aria-label="واتساب">{WA_SVG}</a>"""
    return f"""<footer><div class="w"><div>© 2026 Global Link · Abu Dhabi, United Arab Emirates</div><div><a href="/">global-link.ae</a> · <a href="/privacy.html">Privacy</a></div></div></footer><a class="float" data-wa href="#" aria-label="WhatsApp">{WA_SVG}</a>"""

# ---------------- WEBSITES ----------------
T = {
 'en': dict(
  title='Business websites in English & Arabic | Global Link', desc='Websites that make your business look established. English and Arabic, fast on every phone, live in about two weeks. Free first year of updates.',
  wa='WhatsApp us', lang='العربية', tag='Websites · UAE', h1='Websites that make your business look <em>established.</em>',
  lead='English and Arabic, fast on every phone, with enquiries going straight to your inbox and WhatsApp. Designed, built and launched in about two weeks.',
  cta1='Chat on WhatsApp', cta2='Get a free quote', offer='<b>Launch offer:</b> first year of updates and changes free',
  work_h='Recent work', work_s='Shopping centres, marine consultancies and technology brands trust Global Link with their websites.',
  work=[('aacc-web.jpg', 'Al Ain Community Center', 'Shopping centre website, English & Arabic'), ('ew-web.jpg', 'Eastwinds Marine', 'Marine consultancy, Abu Dhabi'), ('lt-web.jpg', 'LumiTech LED', 'Technology brand, UAE')],
  pk_h='Choose your website', pk_s='Every website is fully bilingual, mobile-first and yours to keep. Tell us what you need and we send a clear fixed quote.',
  pk=[('One-page website', 'from AED 2,500', ['One elegant page: who you are, services, contact', 'English + Arabic', 'WhatsApp button and enquiry form', 'On your own hosting'], False),
      ('Business website', 'Fixed quote', ['Up to 10 pages', 'Services, projects and gallery', 'Quote form to your inbox', 'Google search basics + Google Maps profile'], True),
      ('Premium website', 'Fixed quote', ['Up to 15+ pages', 'Product or project catalogue you can edit', 'Speed and SEO tuning', 'Online shop option'], False)],
  pk_btn='Ask for this', inc_h='Included in every website',
  inc=[('Proper Arabic', 'True right-to-left Arabic, not a plug-in translation.'), ('Fast on phones', 'Built mobile-first and tested on real devices.'), ('Enquiries to you', 'Form and WhatsApp leads land in your inbox and phone.'), ('Secure', 'SSL, daily backups and strong admin passwords.')],
  how_h='From first call to launch', how=[('Short call', 'We understand your business and what the site must do.'), ('Design', 'You see the look before we build.'), ('Build & content', 'We write, translate and build both languages.'), ('Launch', 'Live in about two weeks, with training.')],
  band=[('UAE · KSA · UK · USA', 'Clients across four countries'), ('EN + AR', 'Every site fully bilingual'), ('~2 weeks', 'Typical time to launch')],
  form_h='Get a free quote', form_s='Tell us a little about your business. We reply within working hours, usually within the hour.',
  f=dict(name='Your name', company='Company', phone='WhatsApp / phone', email='Email (optional)', need='What do you need?', needs=['One-page website', 'Business website', 'Premium website / online shop', 'Redesign my current website', 'Not sure yet'], msg='Anything else? (optional)', send='Send request', ok='Thank you. We have your request and will contact you shortly.'),
  faq_h='Questions', faq=[('Who hosts the website?', 'Your choice: on your own hosting, or we host it on your domain for a yearly fee.'), ('What happens after launch?', 'The first year of updates and changes is free. After that you only pay when you need something done, or choose an optional monthly care plan.'), ('Do you write the Arabic?', 'Yes. We write and check both languages, with proper right-to-left layout.'), ('Can I edit it myself?', 'Yes, on Business and Premium sites you can update projects, products and news from a simple admin.')],
  wa_text='Hello Global Link, I would like a quote for a website.'),
 'ar': dict(
  title='مواقع إلكترونية للشركات بالعربية والإنجليزية | جلوبال لينك', desc='مواقع تمنح شركتك حضوراً احترافياً. بالعربية والإنجليزية، سريعة على كل الهواتف، وجاهزة خلال أسبوعين تقريباً. تحديثات مجانية للسنة الأولى.',
  wa='تواصل عبر واتساب', lang='English', tag='المواقع الإلكترونية · الإمارات', h1='مواقع تمنح شركتك <em>حضوراً راسخاً.</em>',
  lead='بالعربية والإنجليزية، سريعة على كل الهواتف، وتصلك الاستفسارات مباشرة على بريدك وواتساب. تصميم وبناء وإطلاق خلال أسبوعين تقريباً.',
  cta1='تحدّث معنا على واتساب', cta2='اطلب عرض سعر مجاني', offer='<b>عرض الإطلاق:</b> التحديثات والتعديلات مجانية للسنة الأولى',
  work_h='من أعمالنا', work_s='مراكز تسوق وشركات استشارات بحرية وعلامات تقنية تثق بجلوبال لينك في مواقعها.',
  work=[('aacc-web.jpg', 'مركز العين المجتمعي', 'موقع مركز تسوق بالعربية والإنجليزية'), ('ew-web.jpg', 'Eastwinds Marine', 'استشارات بحرية، أبوظبي'), ('lt-web.jpg', 'LumiTech LED', 'علامة تقنية، الإمارات')],
  pk_h='اختر موقعك', pk_s='كل موقع ثنائي اللغة بالكامل، مصمم للهاتف أولاً، وملك لك. أخبرنا بما تحتاجه ونرسل لك عرض سعر ثابت وواضح.',
  pk=[('موقع من صفحة واحدة', 'ابتداءً من 2,500 درهم', ['صفحة واحدة أنيقة: نبذة عن شركتك، الخدمات، التواصل', 'العربية + الإنجليزية', 'زر واتساب ونموذج استفسار', 'على استضافتك الخاصة'], False),
      ('موقع الأعمال', 'عرض سعر ثابت', ['حتى 10 صفحات', 'الخدمات والمشاريع ومعرض الصور', 'نموذج طلب عرض سعر يصل إلى بريدك', 'أساسيات الظهور في بحث جوجل وملف خرائط جوجل'], True),
      ('الموقع المتميز', 'عرض سعر ثابت', ['15 صفحة أو أكثر', 'كتالوج منتجات أو مشاريع يمكنك تعديله', 'تحسين السرعة والظهور في البحث', 'خيار متجر إلكتروني'], False)],
  pk_btn='اطلب هذا', inc_h='مشمول في كل موقع',
  inc=[('عربية سليمة', 'تنسيق صحيح من اليمين إلى اليسار، وليست ترجمة آلية عبر إضافة جاهزة.'), ('سريع على الهواتف', 'مصمم للهاتف أولاً ومُختبر على أجهزة حقيقية.'), ('الاستفسارات تصلك', 'طلبات النموذج وواتساب تصل إلى بريدك وهاتفك.'), ('آمن', 'شهادة SSL ونسخ احتياطي يومي وكلمات مرور قوية للوحة التحكم.')],
  how_h='من أول مكالمة حتى الإطلاق', how=[('مكالمة قصيرة', 'نفهم نشاطك وما يجب أن يقدمه الموقع.'), ('التصميم', 'ترى الشكل قبل أن نبدأ البناء.'), ('البناء والمحتوى', 'نكتب المحتوى ونترجمه ونبني الموقع باللغتين.'), ('الإطلاق', 'جاهز خلال أسبوعين تقريباً، مع التدريب.')],
  band=[('الإمارات · السعودية · بريطانيا · أمريكا', 'عملاء في أربع دول'), ('عربي + إنجليزي', 'كل موقع ثنائي اللغة'), ('~ أسبوعان', 'المدة المعتادة للإطلاق')],
  form_h='اطلب عرض سعر مجاني', form_s='أخبرنا قليلاً عن نشاطك. نرد خلال ساعات العمل، وعادةً خلال ساعة.',
  f=dict(name='الاسم', company='الشركة', phone='واتساب / الهاتف', email='البريد الإلكتروني (اختياري)', need='ماذا تحتاج؟', needs=['موقع من صفحة واحدة', 'موقع الأعمال', 'موقع متميز / متجر إلكتروني', 'إعادة تصميم موقعي الحالي', 'لست متأكداً بعد'], msg='ملاحظات أخرى؟ (اختياري)', send='أرسل الطلب', ok='شكراً لك. استلمنا طلبك وسنتواصل معك قريباً.'),
  faq_h='أسئلة شائعة', faq=[('من يستضيف الموقع؟', 'حسب اختيارك: على استضافتك الخاصة، أو نستضيفه نحن على نطاقك مقابل رسوم سنوية.'), ('ماذا بعد الإطلاق؟', 'التحديثات والتعديلات مجانية في السنة الأولى. بعدها تدفع فقط مقابل ما تطلبه من أعمال، أو تختار خطة صيانة شهرية اختيارية.'), ('هل تكتبون المحتوى العربي؟', 'نعم. نكتب ونراجع اللغتين، مع تخطيط صحيح من اليمين إلى اليسار.'), ('هل يمكنني التعديل بنفسي؟', 'نعم، في موقع الأعمال والموقع المتميز يمكنك تحديث المشاريع والمنتجات والأخبار من لوحة تحكم بسيطة.')],
  wa_text='مرحباً جلوبال لينك، أرغب في عرض سعر لموقع إلكتروني.'),
}

def websites(lang):
    t = T[lang]; alt = 'websites.html' if lang == 'ar' else 'websites-ar.html'
    work = ''.join(f'<figure><img src="img/{i}" alt="{n}" loading="lazy"><figcaption>{n}<span>{c}</span></figcaption></figure>' for i, n, c in t['work'])
    pk = ''.join(f'<div class="card{" hi" if hi else ""}"><h3>{n}</h3><div class="price">{p}</div><ul class="ck">{"".join(f"<li>{x}</li>" for x in l)}</ul><a class="btn pr" href="#quote">{t["pk_btn"]}</a></div>' for n, p, l, hi in t['pk'])
    inc = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['inc'])
    how = ''.join(f'<div class="card"><div class="num">{k+1}</div><h3>{a}</h3><p>{b}</p></div>' for k, (a, b) in enumerate(t['how']))
    band = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['band'])
    f = t['f']; opts = ''.join(f'<option>{o}</option>' for o in f['needs'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    html = head(t['title'], t['desc'], lang, alt, 'websites') + topbar(lang, alt, t['wa'], t['lang']) + f"""
<section class="hero"><div class="w"><div><span class="tag">{t['tag']}</span><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<div class="cta"><a class="btn wa" data-wa href="#">{t['cta1']}</a><a class="btn gh" href="#quote">{t['cta2']}</a></div><div class="offer">★ {t['offer']}</div></div>
<div class="shot"><img class="lap" src="img/aacc-web.jpg" alt=""><img class="ph" src="img/ew-phone.jpg" alt=""></div></div></section>
<section><div class="w"><h2>{t['work_h']}</h2><p class="sub">{t['work_s']}</p><div class="work">{work}</div></div></section>
<section class="alt" id="packages"><div class="w"><h2>{t['pk_h']}</h2><p class="sub">{t['pk_s']}</p><div class="pk">{pk}</div></div></section>
<section><div class="w"><h2>{t['inc_h']}</h2><div class="g4" style="margin-top:26px">{inc}</div><div class="band" style="margin-top:34px">{band}</div></div></section>
<section class="alt"><div class="w"><h2>{t['how_h']}</h2><div class="flow" style="margin-top:26px">{how}</div></div></section>
<section id="quote"><div class="w split"><div><h2>{t['form_h']}</h2><p class="sub">{t['form_s']}</p><div class="faq"><h3 style="margin:10px 0 4px">{t['faq_h']}</h3>{faq}</div></div>
<form id="lead" novalidate><div class="row2"><label>{f['name']}<input name="name" required autocomplete="name"></label><label>{f['company']}<input name="company" autocomplete="organization"></label></div>
<div class="row2"><label>{f['phone']}<input name="phone" required type="tel" autocomplete="tel" inputmode="tel"></label><label>{f['email']}<input name="email" type="email" autocomplete="email"></label></div>
<label>{f['need']}<select name="need">{opts}</select></label><label>{f['msg']}<textarea name="message"></textarea></label>
<input type="hidden" name="type" value="website"><button class="btn pr" type="submit">{f['send']}</button><div class="ok">{f['ok']}</div></form></div></section>
""" + foot(lang) + js('websites', t['wa_text']) + '</body></html>'
    open(f"{OUT}/websites{'-ar' if lang == 'ar' else ''}.html", 'w').write(html)

# ---------------- AI READING + PAYROLL ----------------
A = {
 'en': dict(
  title='AI reads your handwritten timesheets | HR & payroll UAE | Global Link', desc='Upload your monthly timesheet pack. AI reads every page, checks it against the written totals and flags what needs a person. Then payroll and WPS.',
  wa='WhatsApp us', lang='العربية', tag='AI document reading · HR & payroll', h1='Stop typing <em>handwritten timesheets.</em>',
  lead='Upload the whole month’s scanned timesheet pack, one page or hundreds. AI reads the handwriting page by page in the background, checks each page against the total written on it and fills the client sheet and the payroll hours. Your team only checks what is flagged.',
  cta1='See a demo on WhatsApp', cta2='Book a demo', offer='In daily use at UEC, a UAE manpower and contracting company',
  flow_h='How it works', flow=[('Upload', 'Upload the month’s scanned pack as one PDF, or supervisors snap sheets on a phone. It is read in the background, so nobody waits at the screen.'), ('AI reads', 'Handwritten and partly bilingual forms, rotated pages, days across or one row per date. It reads each day’s total hours, and overtime where the sheet has its own overtime column.'), ('You check', 'If the hours read do not match the total written on the sheet, the page is read again. Cells it cannot read for sure are flagged for a person to confirm.'), ('Approve & pay', 'Hours go to the client sheet as a draft. Once the client approves, they flow to payroll, the WPS file and payslips, and to QuickBooks Online.')],
  proof=[('Whole month', 'one PDF pack, one page or hundreds'), ('Self-checked', 'against the total written on each sheet'), ('1 click', 'WPS salary file for the bank')],
  proof_s='AI timesheet reading is in daily use at UEC, a UAE manpower and contracting client. Screens on this page are samples with invented workers.',
  smart_h='Built for real paperwork', smart_s='What the AI reading handles, so your team does not have to.',
  smart=[('Whole monthly packs', 'Scan the month’s sheets into one PDF. Every page is read in the background and you see when it is done.'),
         ('Real-world sheets', 'Handwriting, forms partly in two languages, rotated pages, and both layouts: days across in columns or one row per date.'),
         ('Checks its own work', 'When the hours it read do not add up to the total written on the sheet, it reads the page again and keeps the read that matches.'),
         ('Flags, never guesses', 'Cells it cannot read for sure are flagged for a person to confirm. Pages from another month are flagged too.'),
         ('Overtime counted once', 'Overtime forms and applications are read as overtime and never double-counted with the timesheet.'),
         ('Right person, right rate', 'People are matched by ID or name, with close name matches offered, never matched silently. New workers are added automatically; their billing rate is never guessed.')],
  any_h='Not only timesheets', any_s='The same AI reads almost any handwritten, scanned or photographed document and turns it into records in your portal.',
  any=['Attendance sheets', 'Job cards and daily reports', 'Delivery notes', 'Invoices and receipts', 'Application and HR forms', 'Inspection checklists'],
  hr_h='Behind it: a complete HR & payroll system', hr_s='Built for UAE companies with site teams, in English and Arabic.',
  hr=[('Phone check-in', 'Staff check in at the site from their phones, with location.'), ('Payroll & WPS', 'Allowances, overtime and deductions, then the WPS SIF file in one click.'), ('Payslips EN + AR', 'Bilingual payslips, approved with a PIN before release.'), ('Client billing', 'Approved hours become client timesheets and invoices, and can be sent to QuickBooks Online.')],
  pack_alt='Sample screen: a monthly timesheet pack read by AI, with matched, re-read and flagged pages',
  note='<b>Straight answers:</b> very messy writing can be misread, so the system never guesses silently: unclear entries are flagged for a person. AI reading runs on your own Claude API account (you pay Anthropic directly and set your own spend limit), or we bill AI usage monthly. The records stay in your own portal; this is written into your agreement.',
  form_h='Book a 20-minute demo', form_s='Send us one real timesheet page on WhatsApp and we will show you the result, or book a call below.',
  f=dict(name='Your name', company='Company', phone='WhatsApp / phone', email='Email (optional)', need='Number of staff', needs=['Under 50', '50 – 200', '200 – 500', '500+'], msg='What paperwork takes your team the longest? (optional)', send='Book my demo', ok='Thank you. We will contact you shortly to arrange your demo.'),
  wa_text='Hello Global Link, I would like a demo of AI reading for our monthly timesheet pack.'),
 'ar': dict(
  title='الذكاء الاصطناعي يقرأ جداول الدوام المكتوبة بخط اليد | الموارد البشرية والرواتب | جلوبال لينك', desc='ارفع ملف جداول الدوام الشهري، فيقرأ الذكاء الاصطناعي كل صفحة ويطابقها مع المجموع المكتوب عليها ويميّز ما يحتاج إلى مراجعة شخص، ثم الرواتب ونظام حماية الأجور.',
  wa='تواصل عبر واتساب', lang='English', tag='قراءة المستندات بالذكاء الاصطناعي · الموارد البشرية والرواتب', h1='توقف عن إدخال <em>جداول الدوام المكتوبة بخط اليد.</em>',
  lead='ارفع ملف جداول الدوام الشهري الممسوح ضوئياً كاملاً، من صفحة واحدة إلى مئات الصفحات. يقرأ الذكاء الاصطناعي الخط صفحةً صفحة في الخلفية، ويطابق كل صفحة مع المجموع المكتوب عليها، ويعبّئ كشف العميل وساعات الرواتب. ولا يراجع فريقك إلا ما يُميَّز للمراجعة.',
  cta1='شاهد عرضاً على واتساب', cta2='احجز عرضاً توضيحياً', offer='يُستخدم يومياً لدى UEC، شركة توريد عمالة ومقاولات في الإمارات',
  flow_h='كيف يعمل', flow=[('الرفع', 'ارفع ملف الشهر الممسوح ضوئياً في ملف PDF واحد، أو يصوّر المشرفون الجداول بالهاتف. تتم القراءة في الخلفية، فلا ينتظر أحد أمام الشاشة.'), ('القراءة', 'نماذج مكتوبة بخط اليد وبعضها بلغتين، وصفحات ممسوحة باتجاه خاطئ، والأيام في أعمدة أو سطر لكل تاريخ. يقرأ إجمالي ساعات كل يوم، والعمل الإضافي حيث يوجد له عمود خاص في الجدول.'), ('المراجعة', 'إذا لم تطابق الساعات المقروءة المجموع المكتوب على الجدول، تُقرأ الصفحة مرة أخرى. والخانات التي لا يمكن قراءتها بثقة تُميَّز ليؤكدها شخص.'), ('الاعتماد والصرف', 'تنتقل الساعات إلى كشف العميل كمسودة، وبعد اعتماد العميل تنتقل إلى الرواتب وملف نظام حماية الأجور وقسائم الرواتب، وإلى QuickBooks Online.')],
  proof=[('الشهر كاملاً', 'ملف PDF واحد، من صفحة واحدة إلى مئات الصفحات'), ('تدقيق ذاتي', 'مقابل المجموع المكتوب على كل جدول'), ('نقرة واحدة', 'لإعداد ملف نظام حماية الأجور للبنك')],
  proof_s='قراءة جداول الدوام بالذكاء الاصطناعي تُستخدم يومياً لدى UEC، أحد عملائنا في توريد العمالة والمقاولات في الإمارات. الشاشات في هذه الصفحة نموذجية ببيانات عمال افتراضيين.',
  smart_h='مصمَّم للأوراق الحقيقية', smart_s='ما تتولاه القراءة بالذكاء الاصطناعي بدلاً من فريقك.',
  smart=[('ملف الشهر كاملاً', 'امسح جداول الشهر ضوئياً في ملف PDF واحد. تُقرأ كل صفحة في الخلفية وترى متى تنتهي القراءة.'),
         ('جداول من الواقع', 'خط اليد، ونماذج بعضها بلغتين، وصفحات ممسوحة باتجاه خاطئ، وكلا التنسيقين: الأيام في أعمدة أو سطر لكل تاريخ.'),
         ('يدقّق عمله بنفسه', 'عندما لا يطابق مجموع الساعات المقروءة المجموع المكتوب على الجدول، يعيد قراءة الصفحة ويعتمد القراءة المطابقة.'),
         ('يميّز ولا يخمّن', 'الخانات التي لا يمكن قراءتها بثقة تُميَّز ليؤكدها شخص، وكذلك الصفحات التي تخص شهراً آخر.'),
         ('العمل الإضافي يُحتسب مرة واحدة', 'تُقرأ نماذج العمل الإضافي وطلباته كعمل إضافي، ولا تُحتسب مرتين مع جدول الدوام.'),
         ('الشخص الصحيح والسعر الصحيح', 'يُطابَق الأشخاص بالرقم الوظيفي أو الاسم مع اقتراح الأسماء القريبة، ولا تتم أي مطابقة دون تأكيد. ويُضاف العمال الجدد تلقائياً، ولا يُخمَّن سعر الفوترة الخاص بهم أبداً.')],
  any_h='ليس جداول الدوام فقط', any_s='يقرأ الذكاء الاصطناعي نفسه أغلب المستندات المكتوبة بخط اليد أو الممسوحة ضوئياً أو المصوّرة، ويحوّلها إلى سجلات في بوابتك.',
  any=['كشوف الحضور', 'بطاقات العمل والتقارير اليومية', 'إشعارات التسليم', 'الفواتير والإيصالات', 'نماذج الطلبات والموارد البشرية', 'قوائم الفحص'],
  hr_h='ووراءه نظام متكامل للموارد البشرية والرواتب', hr_s='مصمَّم للشركات في الإمارات التي تعمل فرقها في المواقع، بالعربية والإنجليزية.',
  hr=[('تسجيل الحضور بالهاتف', 'يسجّل الموظفون حضورهم في الموقع من هواتفهم مع تحديد المكان.'), ('الرواتب وحماية الأجور', 'البدلات والعمل الإضافي والخصومات، ثم ملف SIF لنظام حماية الأجور بنقرة واحدة.'), ('قسائم رواتب بلغتين', 'قسائم بالعربية والإنجليزية تُعتمد برمز PIN قبل إصدارها.'), ('فوترة العملاء', 'تتحول الساعات المعتمدة إلى جداول دوام وفواتير للعملاء، ويمكن إرسالها إلى QuickBooks Online.')],
  pack_alt='شاشة نموذجية: ملف جداول دوام شهري قرأه الذكاء الاصطناعي، مع الصفحات المطابقة والمُعاد قراءتها والمميَّزة للمراجعة',
  note='<b>بوضوح:</b> الخط غير الواضح جداً قد يُقرأ بشكل خاطئ، لذلك لا يخمّن النظام بصمت: الإدخالات غير الواضحة تُميَّز ليراجعها شخص. تعمل القراءة بالذكاء الاصطناعي على حسابك الخاص في Claude API (تدفع لشركة Anthropic مباشرة وتحدد سقف الإنفاق بنفسك)، أو نُضيف تكلفة استخدام الذكاء الاصطناعي إلى فاتورة شهرية منّا. وتبقى السجلات في بوابتك الخاصة، وهذا منصوص عليه في اتفاقيتك.',
  form_h='احجز عرضاً توضيحياً لمدة 20 دقيقة', form_s='أرسل لنا صفحة حقيقية واحدة من جداول الدوام على واتساب وسنريك النتيجة، أو احجز مكالمة أدناه.',
  f=dict(name='الاسم', company='الشركة', phone='واتساب / الهاتف', email='البريد الإلكتروني (اختياري)', need='عدد الموظفين', needs=['أقل من 50', '50 – 200', '200 – 500', 'أكثر من 500'], msg='ما الأوراق التي تستغرق معظم وقت فريقك؟ (اختياري)', send='احجز العرض', ok='شكراً لك. سنتواصل معك قريباً لترتيب العرض.'),
  wa_text='مرحباً جلوبال لينك، أرغب في عرض توضيحي لقراءة ملف جداول الدوام الشهري بالذكاء الاصطناعي.'),
}

def ai(lang):
    t = A[lang]; alt = 'ai-payroll.html' if lang == 'ar' else 'ai-payroll-ar.html'
    flow = ''.join(f'<div class="card"><div class="num">{k+1}</div><h3>{a}</h3><p>{b}</p></div>' for k, (a, b) in enumerate(t['flow']))
    proof = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['proof'])
    anyl = ''.join(f'<li>{x}</li>' for x in t['any'])
    hr = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['hr'])
    smart = ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['smart'])
    f = t['f']; opts = ''.join(f'<option>{o}</option>' for o in f['needs'])
    html = head(t['title'], t['desc'], lang, alt, 'ai-payroll') + topbar(lang, alt, t['wa'], t['lang']) + f"""
<section class="hero"><div class="w"><div><span class="tag">{t['tag']}</span><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<div class="cta"><a class="btn wa" data-wa href="#">{t['cta1']}</a><a class="btn gh" href="#demo">{t['cta2']}</a></div><div class="offer">● {t['offer']}</div></div>
<div class="shot"><img class="lap" src="img/ts-filled.jpg" alt=""><img class="ph" src="img/ts-camera.jpg" alt=""></div></div></section>
<section><div class="w"><h2>{t['flow_h']}</h2><div class="flow" style="margin-top:26px">{flow}</div>
<div class="band" style="margin-top:34px">{proof}</div><p class="sub" style="margin:14px 0 0;font-size:14px">{t['proof_s']}</p></div></section>
<section class="alt"><div class="w"><h2>{t['smart_h']}</h2><p class="sub">{t['smart_s']}</p><div class="g3">{smart}</div></div></section>
<section><div class="w split"><div><h2>{t['any_h']}</h2><p class="sub">{t['any_s']}</p><ul class="ck">{anyl}</ul></div><img src="img/ts-camera.jpg" alt="" style="max-width:320px;margin:auto;border-radius:28px;border:8px solid #0d1017"></div></section>
<section class="alt"><div class="w"><h2>{t['hr_h']}</h2><p class="sub">{t['hr_s']}</p><div class="g4">{hr}</div>
<div class="split" style="margin-top:34px"><img src="img/ai-pack.jpg" alt="{t['pack_alt']}" style="border-radius:14px;border:1px solid var(--ln)"><div class="note">{t['note']}</div></div></div></section>
<section id="demo"><div class="w split"><div><h2>{t['form_h']}</h2><p class="sub">{t['form_s']}</p><a class="btn wa" data-wa href="#">{t['cta1']}</a></div>
<form id="lead" novalidate><div class="row2"><label>{f['name']}<input name="name" required autocomplete="name"></label><label>{f['company']}<input name="company" autocomplete="organization"></label></div>
<div class="row2"><label>{f['phone']}<input name="phone" required type="tel" autocomplete="tel" inputmode="tel"></label><label>{f['email']}<input name="email" type="email" autocomplete="email"></label></div>
<label>{f['need']}<select name="need">{opts}</select></label><label>{f['msg']}<textarea name="message"></textarea></label>
<input type="hidden" name="type" value="ai-payroll"><button class="btn pr" type="submit">{f['send']}</button><div class="ok">{f['ok']}</div></form></div></section>
""" + foot(lang) + js('ai-payroll', t['wa_text']) + '</body></html>'
    open(f"{OUT}/ai-payroll{'-ar' if lang == 'ar' else ''}.html", 'w').write(html)

for l in ('en', 'ar'): websites(l); ai(l)
print('built', sorted(os.listdir(OUT)))
