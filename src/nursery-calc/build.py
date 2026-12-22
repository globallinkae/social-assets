#!/usr/bin/env python3
"""Global Link · Nursery admin time calculator (item 20bf, 22 Dec 2026).

One self-contained HTML page (fonts + logo embedded, works offline, noindex) to share on screen during the
20-minute online demo for the nursery & school platform (online demo kit script `nursery`, minutes 2–5).
The nursery's own numbers go in; staff hours now / with the platform / saved come out. EN + AR toggle.
No prices, no client names, no client figures: every default is an editable example, labelled as an estimate.
Feature lines only from the platform's checked feature list (daily care on the class tablet, notices in the
parents' app, invoices from fee tables + reminders + paid marking, observations into learning journals with
AI writing help, staff clock-in by location + leave + payroll with WPS). The product name is not used here.

Shared look (fonts, logo, CSS) comes from ../payroll-calc/build.py (item 20bd).
Output: dist/Global-Link-Nursery-Admin-Time-Calculator.html
"""
import importlib.util, json, os

D = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('pc', D + '/../payroll-calc/build.py')
pc = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(pc)
DIST = D + '/dist'; os.makedirs(DIST, exist_ok=True)
WA, WA_SHOW, EMAIL, SITE, LOGO = pc.WA, pc.WA_SHOW, pc.EMAIL, pc.SITE, pc.LOGO
VERSION = '1.0'
OUT = 'Global-Link-Nursery-Admin-Time-Calculator.html'

# (section, id, default, min, max, step) — defaults are EXAMPLES to change with the nursery on the call.
FIELDS = [
    ('A', 'children', 80, 0, 5000, 1),
    ('A', 'days', 22, 0, 31, 1),
    ('A', 't_rep_now', 4, 0, 60, 0.5),
    ('A', 't_rep_app', 1.5, 0, 60, 0.5),
    ('B', 'notices', 20, 0, 1000, 1),
    ('B', 't_not_now', 20, 0, 600, 1),
    ('B', 't_not_app', 5, 0, 600, 1),
    ('C', 'invoices', 80, 0, 5000, 1),
    ('C', 't_fee_now', 8, 0, 120, 0.5),
    ('C', 't_fee_app', 2, 0, 120, 0.5),
    ('D', 'obs', 4, 0, 100, 1),
    ('D', 't_obs_now', 10, 0, 120, 0.5),
    ('D', 't_obs_app', 5, 0, 120, 0.5),
    ('E', 'h_pay_now', 8, 0, 1000, 0.5),
    ('E', 'h_pay_new', 3, 0, 1000, 0.5),
    ('F', 'rate', '', 0, 100000, 1),        # optional, the nursery's own figure
]
SECTIONS = 'ABCDEF'

T = {
 'en': dict(
   dir='ltr', lang='en', other='العربية', title='Nursery admin time calculator',
   kicker='Nursery & school platform',
   h1='How much staff time do daily reports, parent notices, fees and records take each month?',
   lead='A quick estimate from your own numbers. Change any value; the results update as you type.',
   secA='Daily reports to parents', secB='Notices and reminders to families', secC='Fees and invoices',
   secD='Learning journals and observations', secE='Staff attendance and payroll', secF='Value of time (optional)',
   children='Children enrolled', days='Nursery days each month',
   t_rep_now='Minutes per child for the daily report today (paper or WhatsApp)',
   t_rep_app='Minutes per child when logged on the class tablet',
   notices='Notices and reminders each month', t_not_now='Minutes to send one today and follow up the replies',
   t_not_app='Minutes to send one in the app',
   invoices='Fee invoices each month', t_fee_now='Minutes per invoice today, including payment follow-up',
   t_fee_app='Minutes per invoice in the platform',
   obs='Observations per child each month', t_obs_now='Minutes to write one today and file it',
   t_obs_app='Minutes per observation in the app',
   h_pay_now='Hours each month today', h_pay_new='Hours each month in the platform (your estimate)',
   rate='Cost of one staff hour (AED)', rate_ph='optional',
   hintA='Teachers log meals, naps, nappies and activities on the class tablet as they happen; the daily report reaches each family\'s app.',
   hintB='One notice reaches every family in a class or the whole nursery at once, in the app, with a phone notification.',
   hintC='Invoices come from the fee table for each class, with reminders and paid marking.',
   hintD='Observations with photos and learning areas go straight into each child\'s learning journal; AI writing help tidies the wording.',
   hintE='Staff clock in by location, leave requests are online, and payroll runs with the WPS file.',
   resH='Your estimate', now='Staff hours now each month', withgl='Staff hours with the platform',
   saved='Staff hours saved each month', year='Hours saved each year', days_saved='Working days saved each year (8 hours a day)',
   value='Value of time saved each month', aed='AED', hrs='h',
   colItem='Work', colNow='Now', colWith='With the platform', colSaved='Saved',
   rowA='Daily reports', rowB='Notices', rowC='Fees', rowD='Learning journals', rowE='Staff and payroll', rowT='Total',
   note='Estimate only, from the numbers entered above. It is not a quote or a guarantee. We agree the real figures together on the online demo.',
   ctaH='See how it would work in your nursery', cta='Request a free 20-minute online demo (Microsoft Teams)',
   ctaNote='Our team will confirm a time with you, Monday to Thursday.', wa='WhatsApp', mail='Email',
   reset='Reset the examples', print='Print / save as PDF',
   msgHead='Hello Global Link, I would like to request a free 20-minute online demo (Microsoft Teams) of the nursery & school platform.',
   msgEst='My estimate from your calculator', msgTail='Preferred day: Monday to Thursday.',
   foot='Global Link · Nursery & school platform: parent app, daily reports, fees, staff and payroll'),
 'ar': dict(
   dir='rtl', lang='ar', other='English', title='حاسبة الوقت الإداري للحضانات',
   kicker='منصة الحضانات والمدارس',
   h1='كم ساعة من وقت الموظفين تستغرقها التقارير اليومية وإشعارات أولياء الأمور والرسوم والسجلات كل شهر؟',
   lead='تقدير سريع من أرقامكم أنتم. غيّروا أي قيمة، وتتحدّث النتائج أثناء الكتابة.',
   secA='التقارير اليومية لأولياء الأمور', secB='الإشعارات والتذكيرات للعائلات', secC='الرسوم والفواتير',
   secD='ملفات التعلّم والملاحظات', secE='حضور الموظفين والرواتب', secF='قيمة الوقت (اختياري)',
   children='عدد الأطفال المسجَّلين', days='أيام الدوام في الحضانة كل شهر',
   t_rep_now='الدقائق اللازمة اليوم للتقرير اليومي لكل طفل (ورقياً أو عبر واتساب)',
   t_rep_app='الدقائق لكل طفل عند التسجيل على جهاز الصف اللوحي',
   notices='عدد الإشعارات والتذكيرات في الشهر', t_not_now='الدقائق اللازمة اليوم لإرسال إشعار واحد ومتابعة الردود',
   t_not_app='الدقائق اللازمة لإرسال إشعار واحد عبر التطبيق',
   invoices='عدد فواتير الرسوم في الشهر', t_fee_now='الدقائق اللازمة اليوم لكل فاتورة، مع متابعة الدفع',
   t_fee_app='الدقائق لكل فاتورة في المنصة',
   obs='عدد الملاحظات لكل طفل في الشهر', t_obs_now='الدقائق اللازمة اليوم لكتابة ملاحظة واحدة وحفظها في الملف',
   t_obs_app='الدقائق لكل ملاحظة في التطبيق',
   h_pay_now='الساعات الشهرية اليوم', h_pay_new='الساعات الشهرية في المنصة (تقديركم)',
   rate='تكلفة ساعة عمل الموظف (درهم)', rate_ph='اختياري',
   hintA='يسجّل المعلمون الوجبات والقيلولة وتغيير الحفاضات والأنشطة على جهاز الصف اللوحي أولاً بأول، ويصل التقرير اليومي إلى تطبيق كل عائلة.',
   hintB='يصل الإشعار الواحد إلى جميع عائلات الصف أو الحضانة كلها دفعة واحدة داخل التطبيق، مع تنبيه على الهاتف.',
   hintC='تُنشأ الفواتير من جدول الرسوم لكل صف، مع التذكيرات وتسجيل الدفعات المستلمة.',
   hintD='تُحفظ الملاحظات مع الصور ومجالات التعلّم مباشرة في ملف تعلّم كل طفل، ويساعد الذكاء الاصطناعي في تحسين الصياغة.',
   hintE='يسجّل الموظفون الحضور حسب الموقع، وتُقدَّم طلبات الإجازة إلكترونياً، وتُعدّ الرواتب مع ملف نظام حماية الأجور (WPS).',
   resH='تقديركم', now='ساعات الموظفين الحالية كل شهر', withgl='ساعات الموظفين مع المنصة',
   saved='ساعات الموظفين الموفَّرة كل شهر', year='الساعات الموفَّرة كل سنة', days_saved='أيام العمل الموفَّرة كل سنة (8 ساعات لليوم)',
   value='قيمة الوقت الموفَّر كل شهر', aed='درهم', hrs='ساعة',
   colItem='العمل', colNow='الآن', colWith='مع المنصة', colSaved='الموفَّر',
   rowA='التقارير اليومية', rowB='الإشعارات', rowC='الرسوم', rowD='ملفات التعلّم', rowE='الموظفون والرواتب', rowT='المجموع',
   note='هذا تقدير فقط بناءً على الأرقام المُدخلة أعلاه، وليس عرض سعر ولا ضماناً. نتفق معاً على الأرقام الفعلية خلال العرض التوضيحي عبر الإنترنت.',
   ctaH='شاهدوا كيف ستعمل المنصة في حضانتكم', cta='اطلب عرضاً توضيحياً مجانياً عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams)',
   ctaNote='سيؤكد فريقنا الموعد معك، من الإثنين إلى الخميس.', wa='واتساب', mail='البريد الإلكتروني',
   reset='إعادة الأمثلة', print='طباعة / حفظ PDF',
   msgHead='مرحباً جلوبال لينك، أود طلب عرض توضيحي مجاني عبر الإنترنت لمدة 20 دقيقة (Microsoft Teams) لمنصة الحضانات والمدارس.',
   msgEst='تقديري من الحاسبة', msgTail='اليوم المفضّل: من الإثنين إلى الخميس.',
   foot='جلوبال لينك · منصة الحضانات والمدارس: تطبيق أولياء الأمور، والتقارير اليومية، والرسوم، والموظفون والرواتب'),
}
assert set(T['en']) == set(T['ar'])

def field_html(fid, default, mn, mx, step):
    ph = ' data-ph="rate_ph"' if fid == 'rate' else ''
    return (f'<div class="f"><label for="{fid}" data-t="{fid}"></label>'
            f'<input id="{fid}" type="number" inputmode="decimal" min="{mn}" max="{mx}" step="{step}" value="{default}"{ph}></div>')

def section(code, n):
    rows = ''.join(field_html(*f[1:]) for f in FIELDS if f[0] == code)
    hint = f'<p class="hint" data-t="hint{code}"></p>' if f'hint{code}' in T['en'] else ''
    return f'<div class="sec"><h2><span class="n">{n}</span><span data-t="sec{code}"></span></h2>{rows}{hint}</div>'

JS = r"""
const T = __T__, DEF = __DEF__, WA = '__WA__', EMAIL = '__EMAIL__';
let L = 'en';
try { const q = new URLSearchParams(location.search).get('lang'); if (q === 'ar' || q === 'en') L = q; } catch (e) {}
const $ = id => document.getElementById(id);
function num(id) { const v = parseFloat(($(id).value || '').toString().replace(',', '.')); return isFinite(v) && v > 0 ? v : 0; }
// The model (test.js checks it against an independent copy):
//  daily reports  = children x days x minutes / 60   (today vs class tablet)
//  notices        = notices x minutes / 60           (today vs app)
//  fees           = invoices x minutes / 60          (today vs platform)
//  journals       = children x obs x minutes / 60    (today vs app)
//  staff/payroll  = hours today vs hours in the platform
//  saved = max(0, now - with) per line; year = month x 12; days = year / 8
function calc(v) {
  const s = (n, w) => Math.max(0, n - w);
  const aN = v.children * v.days * v.t_rep_now / 60, aW = v.children * v.days * v.t_rep_app / 60;
  const bN = v.notices * v.t_not_now / 60, bW = v.notices * v.t_not_app / 60;
  const cN = v.invoices * v.t_fee_now / 60, cW = v.invoices * v.t_fee_app / 60;
  const dN = v.children * v.obs * v.t_obs_now / 60, dW = v.children * v.obs * v.t_obs_app / 60;
  const eN = v.h_pay_now, eW = v.h_pay_new;
  const r = { aN, aW, aS: s(aN, aW), bN, bW, bS: s(bN, bW), cN, cW, cS: s(cN, cW), dN, dW, dS: s(dN, dW), eN, eW, eS: s(eN, eW) };
  r.now = aN + bN + cN + dN + eN; r.wth = aW + bW + cW + dW + eW; r.saved = r.aS + r.bS + r.cS + r.dS + r.eS;
  r.year = r.saved * 12; r.days = r.year / 8; r.value = v.rate > 0 ? r.saved * v.rate : null;
  return r;
}
function vals() { const o = {}; for (const k of Object.keys(DEF)) o[k] = num(k); return o; }
const fmt = (x, d) => (Math.round(x * Math.pow(10, d)) / Math.pow(10, d)).toLocaleString('en-US', { maximumFractionDigits: d, minimumFractionDigits: 0 });
const fh = x => fmt(x, x < 10 ? 1 : 0);
function render() {
  const t = T[L], r = calc(vals());
  $('now').textContent = fh(r.now) + ' ' + t.hrs; $('with').textContent = fh(r.wth) + ' ' + t.hrs;
  $('saved').textContent = fh(r.saved) + ' ' + t.hrs; $('year').textContent = fmt(r.year, 0) + ' ' + t.hrs;
  $('dsaved').textContent = fmt(r.days, 0);
  const vb = $('valbox');
  if (r.value === null) vb.hidden = true; else { vb.hidden = false; $('value').textContent = L === 'ar' ? fmt(r.value, 0) + ' ' + t.aed : t.aed + ' ' + fmt(r.value, 0); }
  for (const p of ['A', 'B', 'C', 'D', 'E', 'T']) {
    const lc = p.toLowerCase(), n = p === 'T' ? r.now : r[lc + 'N'], w = p === 'T' ? r.wth : r[lc + 'W'], sv = p === 'T' ? r.saved : r[lc + 'S'];
    $('n' + p).textContent = fh(n); $('w' + p).textContent = fh(w); $('s' + p).textContent = fh(sv);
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
                    f'<td class="num" id="w{p}"></td><td class="num sv" id="s{p}"></td></tr>' for p in 'ABCDET')
    secs = ''.join(section(c, i + 1) for i, c in enumerate(SECTIONS))
    html = f"""<!doctype html>
<html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Global Link · {T['en']['title']}</title>
<!-- Global Link nursery admin time calculator v{VERSION} (item 20bf). Estimate tool for the online demo. No prices, no client data. -->
<style>{pc.CSS}</style></head><body>
<header><div class="wrap"><div class="brand"><img src="{LOGO}" alt="Global Link"><span>Global Link</span></div>
<button class="lang" id="lang" type="button">العربية</button></div></header>
<section class="hero"><div class="wrap"><span class="kick" data-t="kicker"></span><h1 data-t="h1"></h1><p class="lead" data-t="lead"></p></div></section>
<main class="wrap grid">
<div class="card">{secs}
<div class="tools"><button type="button" id="reset" data-t="reset"></button><button type="button" id="print" data-t="print"></button></div></div>
<aside class="card res"><h2 data-t="resH"></h2>
<div class="kpis"><div class="k big"><div class="v" id="saved"></div><div class="l" data-t="saved"></div></div>
<div class="k"><div class="v" id="now"></div><div class="l" data-t="now"></div></div>
<div class="k"><div class="v" id="with"></div><div class="l" data-t="withgl"></div></div>
<div class="k"><div class="v" id="year"></div><div class="l" data-t="year"></div></div>
<div class="k"><div class="v" id="dsaved"></div><div class="l" data-t="days_saved"></div></div>
<div class="k val" id="valbox" hidden><div class="v" id="value"></div><div class="l" data-t="value"></div></div></div>
<table><thead><tr><th data-t="colItem"></th><th data-t="colNow"></th><th data-t="colWith"></th><th data-t="colSaved"></th></tr></thead><tbody>{trows}</tbody></table>
<p class="note" data-t="note"></p>
<div class="cta"><h3 data-t="ctaH"></h3><a class="btn" id="ctab" href="mailto:{EMAIL}" data-t="cta"></a>
<div class="row"><a id="wa" href="https://wa.me/{WA}" target="_blank" rel="noopener" data-t="wa"></a><a id="mail" href="mailto:{EMAIL}" data-t="mail"></a></div>
<p data-t="ctaNote"></p></div></aside></main>
<footer><div class="wrap"><div data-t="foot"></div><div><span>{SITE}</span> · <span>{EMAIL}</span> · <span>{WA_SHOW}</span></div></div></footer>
<script>{js}</script></body></html>"""
    out = DIST + '/' + OUT
    with open(out, 'w', encoding='utf-8') as f: f.write(html)
    with open(DIST + '/defaults.json', 'w') as f: json.dump(defs, f, indent=1)
    print(out, os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    build()
