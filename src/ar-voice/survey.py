"""Voice survey (item 20cs, 27 Dec 2026): for every Arabic client-facing source, count plural-"you" words
(ar_voice.plural_you) and singular-"you" words (suffix -ك / أنت / لك / معك ...) per Arabic string, so mixed voice
inside one piece is visible. Report only; fixes are separate. Usage: python3 survey.py [src-dir ...] > report.md"""
import ast, re, sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ar_voice import plural_you, WORD
AR = re.compile(r'[\u0621-\u064A]')
# words that end in ك but are not "your"
NOT_YOU = {'ذلك','تلك','هناك','لذلك','كذلك','البنك','بنك','شريك','الشريك','مالك','المالك','ملك','الملك','سمك','مبارك',
           'كذلك','بذلك','وذلك','فذلك','لك' and '', 'المشترك','مشترك','الاشتراك','اشتراك','الإدراك','إدراك','تحرك','المحرك',
           'شبك','الشبك','سلك','السلك','ديك','فلك','الفلك','مسلك','سماك','بنوك','المتهالك','الاستهلاك','استهلاك','انتهاك',
           'التماسك','تماسك','المسالك','دك','بالبنك','للبنك','والبنك','شريكك'}
SING = [r'[وف]?(?:ب|ل)?أنت', r'\S{2,}ك', r'(?:ل|و|ف|ب)?(?:لك|معك|بك|عليك|إليك|منك|عنك|فيك|لديك|عندك)']
def singular_you(t):
    out = []
    for w in WORD.findall(t):
        if w in NOT_YOU or w.endswith('كم'): continue
        if any(re.fullmatch(p, w) for p in SING) and w.endswith(('ك','أنت')): out.append(w)
    return out

def strings(path):
    tree = ast.parse(open(path, encoding='utf-8').read())
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and AR.search(n.value):
            yield n.lineno, n.value

def survey(path):
    P, S, rows = collections.Counter(), collections.Counter(), []
    for ln, s in strings(path):
        p, q = plural_you(s), singular_you(s)
        P.update(p); S.update(q)
        if p or q: rows.append((ln, p, q, s))
    return P, S, rows

if __name__ == '__main__':
    for d in sys.argv[1:]:
        f = os.path.join(d, 'content.py')
        if not os.path.exists(f): continue
        P, S, rows = survey(f)
        print(f'## {d}\nplural-you {sum(P.values())} · singular-you {sum(S.values())}')
        print('plural:', ' '.join(f'{w}×{c}' for w, c in P.most_common(25)))
        print('singular:', ' '.join(f'{w}×{c}' for w, c in S.most_common(25)), '\n')
