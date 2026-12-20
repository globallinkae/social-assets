#!/usr/bin/env python3
"""Global Link · Timesheets, invoices & payroll time calculator (item 20bd, 21 Dec 2026).

One self-contained HTML page (fonts + logo embedded, works offline) to share on screen during the
20-minute online demo for "AI document reading & payroll" (online demo kit script `ai-payroll`).
The client's own numbers go in; hours now / with AI reading + the portal / saved come out. EN + AR toggle.
No prices, no client names, no client figures: every default is an editable example, labelled as an estimate.

Output: dist/Global-Link-Payroll-Time-Calculator.html
Fonts: ../website-demos/fonts (OFL). Logo: ../sales-flyers/img/logo.png.
"""
import base64, json, os

D = os.path.dirname(os.path.abspath(__file__))
DIST = D + '/dist'; os.makedirs(DIST, exist_ok=True)
FONTDIR = D + '/../website-demos/fonts'
WA = '971505242292'; WA_SHOW = '+971 50 524 2292'; EMAIL = 'info@global-link.ae'; SITE = 'global-link.ae'
VERSION = '1.0'

def b64(p):
    with open(p, 'rb') as f: return base64.b64encode(f.read()).decode()

AR_RANGE = 'unicode-range:U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E;'
def face(fam, f, w, rng=''):
    return (f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b64(f'{FONTDIR}/{f}.woff2')}) "
            f"format('woff2');font-weight:{w};font-display:swap;{rng}}}")
FACES = ''.join([face('Man', 'manrope-latin-400-normal', 400), face('Man', 'manrope-latin-600-normal', 600),
                 face('Man', 'manrope-latin-800-normal', 800),
                 face('Plex', 'ibm-plex-sans-arabic-arabic-400-normal', 400, AR_RANGE),
                 face('Plex', 'ibm-plex-sans-arabic-arabic-600-normal', 600, AR_RANGE),
                 face('Plex', 'ibm-plex-sans-arabic-arabic-700-normal', 700, AR_RANGE),
                 face('Plex', 'ibm-plex-sans-arabic-latin-400-normal', 400),
                 face('Plex', 'ibm-plex-sans-arabic-latin-600-normal', 600),
                 face('Plex', 'ibm-plex-sans-arabic-latin-700-normal', 700)])
LOGO = 'data:image/png;base64,' + b64(D + '/../sales-flyers/img/logo.png')

# ---------------------------------------------------------------- inputs (id, default, min, max, step)
# Defaults are EXAMPLES to change with the client on the call — not figures from any client.
FIELDS = [
    ('A', 'workers', 150, 0, 100000, 1),
    ('A', 'periods', 4, 1, 4, 1),            # select: 1 / 2 / 4
    ('A', 't_manual', 4, 0, 120, 0.5),
    ('A', 't_review', 0.5, 0, 60, 0.5),
    ('A', 'flag_pct', 15, 0, 100, 1),
    ('A', 't_fix', 3, 0, 120, 0.5),
    ('B', 'docs', 200, 0, 100000, 1),
    ('B', 't_doc', 5, 0, 120, 0.5),
    ('B', 't_conf', 1, 0, 120, 0.5),
    ('C', 'h_pay_now', 10, 0, 1000, 0.5),
    ('C', 'h_pay_new', 3, 0, 1000, 0.5),
    ('D', 'rate', '', 0, 100000, 1),         # optional, client's own figure
]

T = {
 'en': dict(
   dir='ltr', lang='en', other='العربية', title='Timesheets, invoices and payroll: time calculator',
   kicker='AI document reading & payroll',
   h1='How much office time do timesheets, invoices and payroll take each month?',
   lead='A quick estimate from your own numbers. Change any value; the results update as you type.',
   secA='Timesheets', secB='Supplier invoices and documents', secC='Payroll, payslips and the WPS file', secD='Value of time (optional)',
   workers='Workers on timesheets', periods='Timesheets per worker each month',
   p1='Monthly', p2='Twice a month', p4='Weekly',
   t_manual='Minutes to type and check one sheet today', t_review='Minutes to review one sheet read by AI',
   flag_pct='Sheets with a flagged line (%)', t_fix='Minutes to correct one flagged sheet',
   docs='Invoices and documents each month', t_doc='Minutes to type one today', t_conf='Minutes to confirm one read by AI',
   h_pay_now='Hours each month today', h_pay_new='Hours each month in the portal (your estimate)',
   rate='Cost of one office hour (AED)', rate_ph='optional',
   hint_flag='The AI flags missing days, overtime over the limit and unclear cells. A person checks only the flagged lines.',
   resH='Your estimate', now='Hours now each month', withgl='Hours with AI reading and the portal',
   saved='Hours saved each month', year='Hours saved each year', days='Working days saved each year (8 hours a day)',
   value='Value of time saved each month', aed='AED', hrs='h',
   colItem='Work', colNow='Now', colWith='With Global Link', colSaved='Saved',
   rowA='Timesheets', rowB='Invoices and documents', rowC='Payroll and WPS', rowT='Total',
   note='Estimate only, from the numbers entered above. It is not a quote or a guarantee. We agree the real figures together on the online demo.',
   ctaH='See it with your own sample sheets', cta='Request a free 20-minute online demo (Microsoft Teams)',
   ctaNote='Our team will confirm a time with you, Monday to Thursday.', wa='WhatsApp', mail='Email',
   reset='Reset the examples', print='Print / save as PDF',
   msgHead='Hello Global Link, I would like to request a free 20-minute online demo (Microsoft Teams) for AI document reading and payroll.',
   msgEst='My estimate from your calculator', msgTail='Preferred day: Monday to Thursday.',
   foot='Global Link · AI document reading, HR & payroll with WPS'),
 'ar': dict(
   dir='rtl', lang='ar', other='English', title='حاسبة الوقت: كشوف الدوام والفواتير والرواتب',
   kicker='قراءة المستندات بالذكاء الاصطناعي والرواتب',
   h1='كم ساعة من وقت المكتب تستغرقها كشوف الدوام والفواتير والرواتب كل شهر؟',
   lead='تقدير سريع من أرقامكم أنتم. غيّروا أي قيمة، وتتحدّث النتائج أثناء الكتابة.',
   secA='كشوف الدوام', secB='فواتير الموردين والمستندات', secC='الرواتب وقسائم الراتب وملف نظام حماية الأجور (WPS)',
   secD='قيمة الوقت (اختياري)',
   workers='عدد العمال على كشوف الدوام', periods='عدد كشوف الدوام لكل عامل في الشهر',
   p1='شهرياً', p2='مرتين شهرياً', p4='أسبوعياً',
   t_manual='الدقائق اللازمة اليوم لإدخال كشف واحد ومراجعته', t_review='الدقائق اللازمة لمراجعة كشف قرأه الذكاء الاصطناعي',
   flag_pct='نسبة الكشوف التي فيها سطر عليه تنبيه (%)', t_fix='الدقائق اللازمة لتصحيح كشف عليه تنبيه',
   docs='عدد الفواتير والمستندات في الشهر', t_doc='الدقائق اللازمة اليوم لإدخال مستند واحد',
   t_conf='الدقائق اللازمة لتأكيد مستند قرأه الذكاء الاصطناعي',
   h_pay_now='الساعات الشهرية اليوم', h_pay_new='الساعات الشهرية في البوابة (تقديركم)',
   rate='تكلفة ساعة العمل المكتبي (درهم)', rate_ph='اختياري',
   hint_flag='ينبّه الذكاء الاصطناعي إلى الأيام الناقصة، والساعات الإضافية فوق الحد، والخانات غير الواضحة. ويراجع الموظف الأسطر التي عليها تنبيه فقط.',
   resH='تقديركم', now='الساعات الحالية كل شهر', withgl='الساعات مع القراءة بالذكاء الاصطناعي والبوابة',
   saved='الساعات الموفَّرة كل شهر', year='الساعات الموفَّرة كل سنة', days='أيام العمل الموفَّرة كل سنة (8 ساعات لليوم)',
   value='قيمة الوقت الموفَّر كل شهر', aed='درهم', hrs='ساعة',
   colItem='العمل', colNow='الآن', colWith='مع جلوبال لينك', colSaved='الموفَّر',
   rowA='كشوف الدوام', rowB='الفواتير والمستندات', rowC='الرواتب وملف WPS', rowT='المجموع',
   note='هذا تقدير فقط بناءً على الأرقام المُدخلة أعلاه، وليس عرض سعر ولا ضماناً. نتفق معاً على الأرقام الفعلية خلال العرض التوضيحي عبر الإنترنت.',
   ctaH='شاهدوها على نماذج من كشوفكم', cta='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
   ctaNote='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.', wa='واتساب', mail='البريد الإلكتروني',
   reset='إعادة الأمثلة', print='طباعة / حفظ PDF',
   msgHead='مرحباً جلوبال لينك، أود طلب عرض توضيحي مجاني عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams) لقراءة المستندات بالذكاء الاصطناعي والرواتب.',
   msgEst='تقديري من الحاسبة', msgTail='اليوم المفضّل: من الإثنين إلى الخميس.',
   foot='جلوبال لينك · قراءة المستندات بالذكاء الاصطناعي، والموارد البشرية والرواتب مع WPS'),
}

CSS = FACES + r"""
*{box-sizing:border-box;margin:0;padding:0}
:root{--navy:#0B1330;--tx:#1B2333;--mu:#5B6478;--ln:#E5E8F0;--bg:#F6F7FB;--card:#fff;--pur:#5B2EE0;--pur2:#EFEAFF;--cy:#22D3EE;--am:#F5B82E;--ok:#0E8A5F}
html{-webkit-text-size-adjust:100%}
body{font-family:'Man','Plex',system-ui,sans-serif;color:var(--tx);background:var(--bg);line-height:1.45}
[dir=rtl] body,html[dir=rtl] body{font-family:'Plex','Man',system-ui,sans-serif}
.wrap{max-width:1120px;margin:0 auto;padding:0 16px}
header{background:var(--navy);color:#fff}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:14px;padding-bottom:14px}
.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:17px}
.brand img{height:30px;width:auto;display:block}
.lang{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.45);border-radius:999px;padding:7px 14px;font:inherit;font-weight:600;font-size:14px;cursor:pointer}
.hero{background:linear-gradient(135deg,#0B1330 0%,#2A1A7A 70%,#5B2EE0 100%);color:#fff;padding:26px 0 30px}
.kick{display:inline-block;background:rgba(34,211,238,.16);color:#9BEFFB;border-radius:999px;padding:4px 12px;font-size:13px;font-weight:600}
h1{font-size:clamp(22px,3.4vw,34px);line-height:1.2;margin:12px 0 8px;font-weight:800;max-width:860px}
.lead{color:rgba(255,255,255,.8);max-width:760px}
.grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:18px;margin:-14px auto 24px;align-items:start}
.card{background:var(--card);border:1px solid var(--ln);border-radius:16px;padding:18px;box-shadow:0 6px 20px rgba(11,19,48,.06)}
.sec+.sec{margin-top:16px;padding-top:16px;border-top:1px solid var(--ln)}
h2{font-size:16px;font-weight:800;color:var(--navy);margin-bottom:10px;display:flex;align-items:center;gap:8px}
h2 .n{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:7px;background:var(--pur2);color:var(--pur);font-size:13px}
.f{display:grid;grid-template-columns:minmax(0,1fr) 128px;gap:10px;align-items:center;padding:6px 0}
.f label{font-size:14px;color:var(--tx)}
.f input,.f select{width:100%;font:inherit;font-size:15px;padding:8px 10px;border:1px solid #CBD2E1;border-radius:10px;background:#fff;color:var(--tx);direction:ltr;text-align:center}
.f select{direction:inherit;text-align:start}
.f input:focus,.f select:focus{outline:2px solid var(--pur);outline-offset:1px;border-color:var(--pur)}
.hint{font-size:12.5px;color:var(--mu);background:var(--bg);border-radius:10px;padding:8px 10px;margin-top:6px}
.res{position:sticky;top:12px}
.res h2{font-size:17px}
.kpis{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.k{background:var(--bg);border-radius:12px;padding:10px 12px}
.k .v{font-size:24px;font-weight:800;color:var(--navy)}
.k .l{font-size:12.5px;color:var(--mu)}
.k.big{grid-column:1/-1;background:linear-gradient(135deg,#EFEAFF,#E0FAFF);border:1px solid #D9CFFF}
.k.big .v{font-size:34px;color:var(--pur)}
.k.val{grid-column:1/-1;background:#FFF8E6;border:1px solid #F7DE9C}
table{width:100%;border-collapse:collapse;margin-top:14px;font-size:13.5px}
th,td{padding:7px 6px;border-bottom:1px solid var(--ln);text-align:end}
th:first-child,td:first-child{text-align:start}
th{color:var(--mu);font-weight:600;font-size:12.5px}
td.num{direction:ltr;unicode-bidi:isolate;font-variant-numeric:tabular-nums}
tr.t td{font-weight:800;color:var(--navy);border-bottom:0}
td.sv{color:var(--ok);font-weight:700}
.note{font-size:12.5px;color:var(--mu);margin-top:12px}
.cta{margin-top:16px;border-radius:14px;background:var(--navy);color:#fff;padding:16px}
.cta h3{font-size:15px;margin-bottom:10px}
.btn{display:block;text-align:center;background:var(--am);color:#1b1300;font-weight:800;text-decoration:none;border-radius:12px;padding:12px 14px;font-size:15px}
.cta .row{display:flex;gap:8px;margin-top:8px}
.cta .row a{flex:1;text-align:center;border:1px solid rgba(255,255,255,.35);color:#fff;text-decoration:none;border-radius:10px;padding:9px 8px;font-weight:600;font-size:14px}
.cta p{font-size:13px;color:rgba(255,255,255,.75);margin-top:8px}
.tools{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}
.tools button{font:inherit;font-size:13px;border:1px solid var(--ln);background:#fff;border-radius:999px;padding:7px 12px;cursor:pointer;color:var(--tx)}
footer{color:var(--mu);font-size:12.5px;padding:8px 0 28px}
footer .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
footer span{direction:ltr;unicode-bidi:isolate}
@media (max-width:860px){.grid{grid-template-columns:minmax(0,1fr)}.res{position:static}}
@media (max-width:420px){.f{grid-template-columns:minmax(0,1fr) 112px}.k .v{font-size:21px}.k.big .v{font-size:29px}}
@media print{body{background:#fff}.lang,.tools,.cta .row{display:none}.hero{padding:14px 0}.grid{margin-top:8px}.card{box-shadow:none}.res{position:static}}
"""

def field_html(fid, default, mn, mx, step):
    if fid == 'periods':
        return (f'<div class="f"><label for="{fid}" data-t="{fid}"></label><select id="{fid}">'
                f'<option value="1" data-t="p1"></option><option value="2" data-t="p2"></option>'
                f'<option value="4" data-t="p4" selected></option></select></div>')
    ph = ' data-ph="rate_ph"' if fid == 'rate' else ''
    return (f'<div class="f"><label for="{fid}" data-t="{fid}"></label>'
            f'<input id="{fid}" type="number" inputmode="decimal" min="{mn}" max="{mx}" step="{step}" value="{default}"{ph}></div>')

def section(code, n):
    rows = ''.join(field_html(*f[1:]) for f in FIELDS if f[0] == code)
    hint = '<p class="hint" data-t="hint_flag"></p>' if code == 'A' else ''
    return f'<div class="sec"><h2><span class="n">{n}</span><span data-t="sec{code}"></span></h2>{rows}{hint}</div>'

JS = r"""
const T = __T__, DEF = __DEF__, WA = '__WA__', EMAIL = '__EMAIL__';
let L = 'en';
try { const q = new URLSearchParams(location.search).get('lang'); if (q === 'ar' || q === 'en') L = q; } catch (e) {}
const $ = id => document.getElementById(id);
function num(id) { const v = parseFloat(($(id).value || '').toString().replace(',', '.')); return isFinite(v) && v > 0 ? v : 0; }
// The model (same formulas as test.js checks):
//  timesheets now  = workers x periods x t_manual / 60
//  timesheets with = workers x periods x (t_review + flag% x t_fix) / 60
//  documents now   = docs x t_doc / 60 ; with = docs x t_conf / 60
//  payroll now     = h_pay_now ; with = h_pay_new
//  saved = max(0, now - with) per line; year = month x 12; days = year / 8
function calc(v) {
  const sheets = v.workers * v.periods;
  const aN = sheets * v.t_manual / 60, aW = sheets * (v.t_review + Math.min(v.flag_pct, 100) / 100 * v.t_fix) / 60;
  const bN = v.docs * v.t_doc / 60, bW = v.docs * v.t_conf / 60;
  const cN = v.h_pay_now, cW = v.h_pay_new;
  const s = (n, w) => Math.max(0, n - w);
  const now = aN + bN + cN, wth = aW + bW + cW, saved = s(aN, aW) + s(bN, bW) + s(cN, cW);
  return { aN, aW, aS: s(aN, aW), bN, bW, bS: s(bN, bW), cN, cW, cS: s(cN, cW), now, wth, saved,
           year: saved * 12, days: saved * 12 / 8, value: v.rate > 0 ? saved * v.rate : null };
}
function vals() { const o = {}; for (const k of Object.keys(DEF)) o[k] = num(k); return o; }
const fmt = (x, d) => (Math.round(x * Math.pow(10, d)) / Math.pow(10, d)).toLocaleString('en-US', { maximumFractionDigits: d, minimumFractionDigits: 0 });
const fh = x => fmt(x, x < 10 ? 1 : 0);
function render() {
  const t = T[L], r = calc(vals());
  $('now').textContent = fh(r.now) + ' ' + t.hrs; $('with').textContent = fh(r.wth) + ' ' + t.hrs;
  $('saved').textContent = fh(r.saved) + ' ' + t.hrs; $('year').textContent = fmt(r.year, 0) + ' ' + t.hrs;
  $('days').textContent = fmt(r.days, 0);
  const vb = $('valbox');
  if (r.value === null) vb.hidden = true; else { vb.hidden = false; $('value').textContent = L === 'ar' ? fmt(r.value, 0) + ' ' + t.aed : t.aed + ' ' + fmt(r.value, 0); }
  for (const [p, n, w, s] of [['A', r.aN, r.aW, r.aS], ['B', r.bN, r.bW, r.bS], ['C', r.cN, r.cW, r.cS], ['T', r.now, r.wth, r.saved]]) {
    $('n' + p).textContent = fh(n); $('w' + p).textContent = fh(w); $('s' + p).textContent = fh(s);
  }
  const msg = [t.msgHead, '', t.msgEst + ':', '- ' + t.now + ': ' + fh(r.now) + ' ' + t.hrs, '- ' + t.withgl + ': ' + fh(r.wth) + ' ' + t.hrs,
               '- ' + t.saved + ': ' + fh(r.saved) + ' ' + t.hrs, '', t.msgTail].join('\n');
  $('wa').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
  const mailto = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(t.cta) + '&body=' + encodeURIComponent(msg);
  $('mail').href = mailto; $('ctab').href = mailto;
  window.__last = r;
}
function setLang(l) {
  L = l; const t = T[l];
  document.documentElement.lang = t.lang; document.documentElement.dir = t.dir; document.title = 'Global Link · ' + t.title;
  document.querySelectorAll('[data-t]').forEach(e => { e.textContent = t[e.dataset.t]; });
  document.querySelectorAll('[data-ph]').forEach(e => { e.placeholder = t[e.dataset.ph]; });
  $('lang').textContent = t.other; render();
}
function reset() { for (const [k, v] of Object.entries(DEF)) $(k).value = v; render(); }
document.addEventListener('input', render); document.addEventListener('change', render);
$('lang').addEventListener('click', () => setLang(L === 'en' ? 'ar' : 'en'));
$('reset').addEventListener('click', reset); $('print').addEventListener('click', () => window.print());
window.GL = { calc, vals, setLang, reset };
setLang(L);
"""

def build():
    defs = {f[1]: f[2] for f in FIELDS}
    js = (JS.replace('__T__', json.dumps(T, ensure_ascii=False)).replace('__DEF__', json.dumps(defs))
            .replace('__WA__', WA).replace('__EMAIL__', EMAIL))
    trows = ''.join(f'<tr{" class=t" if p == "T" else ""}><td data-t="row{p}"></td><td class="num" id="n{p}"></td>'
                    f'<td class="num" id="w{p}"></td><td class="num sv" id="s{p}"></td></tr>' for p in 'ABCT')
    html = f"""<!doctype html>
<html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Global Link · {T['en']['title']}</title>
<!-- Global Link payroll time calculator v{VERSION} (item 20bd). Estimate tool for the online demo. No prices, no client data. -->
<style>{CSS}</style></head><body>
<header><div class="wrap"><div class="brand"><img src="{LOGO}" alt="Global Link"><span>Global Link</span></div>
<button class="lang" id="lang" type="button">العربية</button></div></header>
<section class="hero"><div class="wrap"><span class="kick" data-t="kicker"></span><h1 data-t="h1"></h1><p class="lead" data-t="lead"></p></div></section>
<main class="wrap grid">
<div class="card">{section('A', 1)}{section('B', 2)}{section('C', 3)}{section('D', 4)}
<div class="tools"><button type="button" id="reset" data-t="reset"></button><button type="button" id="print" data-t="print"></button></div></div>
<aside class="card res"><h2 data-t="resH"></h2>
<div class="kpis"><div class="k big"><div class="v" id="saved"></div><div class="l" data-t="saved"></div></div>
<div class="k"><div class="v" id="now"></div><div class="l" data-t="now"></div></div>
<div class="k"><div class="v" id="with"></div><div class="l" data-t="withgl"></div></div>
<div class="k"><div class="v" id="year"></div><div class="l" data-t="year"></div></div>
<div class="k"><div class="v" id="days"></div><div class="l" data-t="days"></div></div>
<div class="k val" id="valbox" hidden><div class="v" id="value"></div><div class="l" data-t="value"></div></div></div>
<table><thead><tr><th data-t="colItem"></th><th data-t="colNow"></th><th data-t="colWith"></th><th data-t="colSaved"></th></tr></thead><tbody>{trows}</tbody></table>
<p class="note" data-t="note"></p>
<div class="cta"><h3 data-t="ctaH"></h3><a class="btn" id="ctab" href="mailto:{EMAIL}" data-t="cta"></a>
<div class="row"><a id="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" data-t="wa"></a><a id="mail" href="mailto:{EMAIL}" data-t="mail"></a></div>
<p data-t="ctaNote"></p></div></aside></main>
<footer><div class="wrap"><div data-t="foot"></div><div><span>{SITE}</span> · <span>{EMAIL}</span> · <span>{WA_SHOW}</span></div></div></footer>
<script>{js}</script></body></html>"""
    out = DIST + '/Global-Link-Payroll-Time-Calculator.html'
    with open(out, 'w', encoding='utf-8') as f: f.write(html)
    with open(DIST + '/defaults.json', 'w') as f: json.dump(defs, f, indent=1)
    print(out, os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    build()
