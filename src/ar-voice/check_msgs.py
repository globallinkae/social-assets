"""Item 20cv (28 Dec 2026) — one voice INSIDE each Arabic client message.

Rule (decided 20cv, see README-20cv.md): print pieces and sheets speak to the owner in the SINGULAR (20cq–20cu);
1-to-1 client MESSAGES (enquiry SOP, online demo kit, sales follow-up kit, delivery & hand-over kit) keep the
respectful PLURAL used by all four kits («شكراً لوقتكم», «أخبرونا بيوم يناسبكم»). What must never happen is a message
that mixes both. This tool reads every Arabic string in the kits' content.py and flags:
  - MIXED: a plural message that also has a singular "you" form (suffix -ك / أنت / singular imperative from SING_IMP);
Staff-facing welcome texts written for one employee/parent (delivery kit SYS welcome, «تسجّل حضورك») are singular by
design and are only checked for mixing too.
Item 20cw (28 Dec 2026): also a GUARD for the kits' own build / qa —
  - SINGULAR: a singular-only message in a plural kit, unless its path is in SINGULAR_OK (delivery-kit welcome texts);
  - check_kit(kit, module=None) -> list of problem strings, guard(kit) -> exits 1 on problems (called at the top of each kit's
    build.py, and by sales-kit/qa.py and delivery-kit/qa.py so the QA report counts them).
Usage: python3 check_msgs.py [--selftest] [--list] [--kit <kit>]"""
import sys, os, re, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ar_voice import plural_you, WORD

HERE = os.path.dirname(os.path.abspath(__file__))
KITS = ['enquiry-sop', 'online-demo-kit', 'sales-kit', 'delivery-kit']
# words ending in ك that are not "your/you"
K_OK = {'ذلك', 'لذلك', 'كذلك', 'تلك', 'هناك', 'هنالك', 'بذلك', 'وذلك', 'بنك', 'البنك', 'البنوك', 'بنوك', 'مشترك', 'المشترك',
        'المشتركة', 'شبابيك', 'سمك', 'ملك', 'الملك', 'مالك', 'المالك', 'ممالك', 'سلك', 'مسلك', 'شك', 'دون شك', 'بشك', 'فك',
        'تحريك', 'تشريك', 'ترك', 'يترك', 'نترك', 'يدرك', 'ندرك', 'يشارك', 'نشارك', 'تشارك', 'يمتلك', 'تمتلك', 'نمتلك', 'يملك',
        'تملك', 'نملك', 'سنشارك', 'وسنشارك', 'مبارك', 'ويشارك', 'يسلك', 'إدراك', 'اشتراك', 'الاشتراك', 'باشتراك', 'شريك',
        'الشريك', 'وكذلك', 'فذلك', 'كذلك،', 'ديك', 'البلوك', 'أولئك', 'هنالك', 'لك'}  # 'لك' handled below
PL_OK = {'ستكون', 'وستكون', 'فستكون'}   # 3rd-person fem. future «ستكون مستندات الجودة»
K_END_OK = ('كك', 'لينك', 'أملاك', 'شارك', 'ترك', 'درك', 'ملك', 'سلك', 'بنك', 'بنوك', 'شترك', 'شريك', 'تراك', 'سالك', 'حرك', 'فكك', 'ذلك', 'تلك', 'هناك')
K_SING = {'لك', 'بك', 'معك', 'إليك', 'منك', 'عليك', 'عنك', 'فيك', 'لديك', 'عندك', 'وإليك', 'ولك', 'فلك', 'ومعك', 'أنت', 'وأنت'}
SING_IMP = {'أخبرني', 'أخبرنا', 'اختر', 'راسلنا', 'اضغط', 'راجع', 'أضف', 'اطلب', 'احجز', 'تواصل', 'اتصل', 'ضع'}

def singular_you(text):
    out = []
    for w in WORD.findall(text):
        if w in K_SING or w in SING_IMP: out.append(w); continue
        if w in K_OK or len(w) < 4: continue
        if w.endswith('ك') and not w.endswith(K_END_OK):
            out.append(w)
    return out

def strings(obj, path, acc):
    if isinstance(obj, str):
        if re.search('[\u0621-\u064A]', obj): acc.append((path, obj))
    elif isinstance(obj, dict):
        for k, v in obj.items(): strings(v, f'{path}.{k}' if not isinstance(obj.get('id', obj.get('code')), str) else f"{obj.get('id', obj.get('code'))}.{k}", acc)
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj): strings(v, f'{path}[{i}]', acc)

def load(kit):
    d = os.path.join(HERE, '..', kit); sys.path.insert(0, d)
    spec = importlib.util.spec_from_file_location(f'c_{kit.replace("-", "_")}', os.path.join(d, 'content.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); sys.path.remove(d); return m

def scan(text):
    p, s = [w for w in plural_you(text) if w not in PL_OK], singular_you(text)
    return p, s

# kit -> paths (regex) that are singular on purpose (written to ONE employee / parent / user)
SINGULAR_OK = {'delivery-kit': [r'^SYS\[\d+\]\.welcome_ar$']}

def check_kit(kit, module=None):
    """Problems for one kit: MIXED (plural + singular in one string) and SINGULAR (singular-only string outside SINGULAR_OK)."""
    m = module or load(kit); acc, out, seen = [], [], set()
    for k, v in vars(m).items():
        if k.isupper(): strings(v, k, acc)
    for path, t in acc:
        if t in seen: continue
        seen.add(t); p, s = scan(t)
        if p and s: out.append(f'MIXED {kit} {path}: plural {p[:6]} / singular {s[:6]}')
        elif s and not any(re.match(r, path) for r in SINGULAR_OK.get(kit, [])):
            out.append(f'SINGULAR {kit} {path}: {s[:6]} — 1-to-1 client messages use the respectful plural (20cv)')
    return out

def guard(kit):
    """Call at the top of a kit's build.py: stop the build if a message mixes voices or drops the plural."""
    pr = check_kit(kit)
    for x in pr: print('ar-voice:', x, file=sys.stderr)
    if pr: sys.exit(f'ar-voice guard: {len(pr)} problem(s) in {kit} — fix content.py (see src/ar-voice/README-20cv.md)')

def selftest_guard():
    import types
    fake = lambda **kw: types.SimpleNamespace(**kw)
    cases = [  # (kit, module, expected problem kind or None)
        ('sales-kit', fake(MSG=[{'id': 'a', 'ar': 'شكراً لوقتكم، وأرسلنا إليك العرض'}]), 'MIXED'),
        ('online-demo-kit', fake(MSG=[{'id': 'b', 'ar': 'أخبرني بيوم يناسبك'}]), 'SINGULAR'),
        ('delivery-kit', fake(SYS=[{'key': 'hr', 'welcome_ar': 'تسجّل حضورك من هاتفك'}]), None),
        ('delivery-kit', fake(SYS_MSG=[{'id': 'c', 'ar': 'نرسل إليك الرابط'}]), 'SINGULAR'),
        ('enquiry-sop', fake(MSG=[{'id': 'd', 'ar': 'شكراً لتواصلكم، وسيرسل لكم فريقنا الدعوة'}]), None)]
    ok = 0
    for kit, m, want in cases:
        got = check_kit(kit, m); kind = got[0].split()[0] if got else None
        ok += kind == want
        if kind != want: print('guard selftest FAIL', kit, want, got)
    print(f'check_msgs guard selftest: {ok}/{len(cases)}')
    return ok == len(cases)

def selftest():
    bad = ['شكراً لوقتكم، وأرسلنا إليك العرض', 'مرحباً، يسعدنا العمل معكم. أخبرني بيوم يناسبك']
    good = ['شكراً لوقتكم اليوم، وسيرسل لكم فريقنا الدعوة', 'تسجّل حضورك وانصرافك من هاتفك', 'وكذلك ذلك البنك المشترك', 'رسوم سالك وستكون المستندات جاهزة ويسلّمك المسؤول']
    ok = all(all(scan(b)) for b in bad) and not any(all(scan(g)) for g in good)
    print(f'check_msgs selftest: {sum(all(scan(b)) for b in bad)}/{len(bad)} mixed caught, {sum(not all(scan(g)) for g in good)}/{len(good)} clean')
    return ok

def main(argv):
    if '--selftest' in argv: return 0 if (selftest() & selftest_guard()) else 1
    if '--kit' in argv:
        kit = argv[argv.index('--kit') + 1]; pr = check_kit(kit)
        print('\n'.join(pr) + ('\n' if pr else '') + f'check_msgs {kit}: {len(pr)} problem(s)'); return 1 if pr else 0
    problems = 0
    for kit in KITS:
        for x in check_kit(kit):
            if x.startswith('SINGULAR'): problems += 1; print(x)
        m = load(kit); acc = []
        for k, v in vars(m).items():
            if k.isupper(): strings(v, k, acc)
        seen = set(); n_pl = n_sg = n_mix = 0
        for path, t in acc:
            if t in seen: continue
            seen.add(t); p, s = scan(t)
            n_pl += bool(p and not s); n_sg += bool(s and not p)
            if p and s:
                n_mix += 1; problems += 1
                print(f'MIXED {kit} {path}: plural {p[:6]} / singular {s[:6]}')
            elif '--list' in argv and s:
                print(f'  singular {kit} {path}: {s[:6]}')
        print(f'{kit}: {len(seen)} Arabic strings · plural {n_pl} · singular {n_sg} · mixed {n_mix}')
    print(f'check_msgs: {problems} problem(s) (mixed + unexpected singular)')
    return 1 if problems else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
