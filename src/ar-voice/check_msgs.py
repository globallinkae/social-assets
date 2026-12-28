"""Item 20cv (28 Dec 2026) — one voice INSIDE each Arabic client message.

Rule (decided 20cv, see README-20cv.md): print pieces and sheets speak to the owner in the SINGULAR (20cq–20cu);
1-to-1 client MESSAGES (enquiry SOP, online demo kit, sales follow-up kit, delivery & hand-over kit) keep the
respectful PLURAL used by all four kits («شكراً لوقتكم», «أخبرونا بيوم يناسبكم»). What must never happen is a message
that mixes both. This tool reads every Arabic string in the kits' content.py and flags:
  - MIXED: a plural message that also has a singular "you" form (suffix -ك / أنت / singular imperative from SING_IMP);
Staff-facing welcome texts written for one employee/parent (delivery kit SYS welcome, «تسجّل حضورك») are singular by
design and are only checked for mixing too.
Usage: python3 check_msgs.py [--selftest] [--list]"""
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

def selftest():
    bad = ['شكراً لوقتكم، وأرسلنا إليك العرض', 'مرحباً، يسعدنا العمل معكم. أخبرني بيوم يناسبك']
    good = ['شكراً لوقتكم اليوم، وسيرسل لكم فريقنا الدعوة', 'تسجّل حضورك وانصرافك من هاتفك', 'وكذلك ذلك البنك المشترك', 'رسوم سالك وستكون المستندات جاهزة ويسلّمك المسؤول']
    ok = all(all(scan(b)) for b in bad) and not any(all(scan(g)) for g in good)
    print(f'check_msgs selftest: {sum(all(scan(b)) for b in bad)}/{len(bad)} mixed caught, {sum(not all(scan(g)) for g in good)}/{len(good)} clean')
    return ok

def main(argv):
    if '--selftest' in argv: return 0 if selftest() else 1
    problems = 0
    for kit in KITS:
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
    print(f'check_msgs: {problems} mixed')
    return 1 if problems else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
