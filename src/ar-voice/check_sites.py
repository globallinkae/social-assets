"""Item 20cu (28 Dec 2026): one-voice check (singular "you") over BUILT Arabic sample websites.

Usage: python3 check_sites.py <folder> [...]      # website demo set out/ and/or unpacked starter-kit samples
       python3 check_sites.py --selftest
Reads the visible text (scripts, styles, attributes and FAQ <summary> questions skipped, as check_lp.py) of every Arabic
page: <site>/ar/*.html (website demos), <site>/ar.html (starter kit), *-ar.html (gallery / landing pages).
SITE_OK lists words in these sites that match the plural-"you" patterns but are not "you":
3rd-person plural past verbs in the "our story" texts (the fictional companies' starters «أرادوا», «آمنوا», «قضوا», «سئموا»), "our staff" nouns
(«مهندسونا», «ممرضونا», «مدرّبونا», «فنيونا»), 3rd-person feminine present («تهتم», «تتراكم»), «تلاكم» (you box — singular)
and the loan word «تاون هاوس». Exit 1 if any page has a plural-"you" word."""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_lp import Text
from ar_voice import plural_you

SITE_OK = {'أرادوا', 'وأرادوا', 'آمنوا', 'قضوا', 'سئموا',
           'مهندسونا', 'ومهندسونا', 'ممرضونا', 'وممرضونا', 'مدرّبونا', 'فنيونا',
           'تهتم', 'تتراكم', 'تلاكم', 'وتاون'}

def hits(html):
    p = Text(); p.feed(html)
    return [w for w in plural_you(' '.join(p.parts)) if w not in SITE_OK]

def pages(folder):
    fs = glob.glob(os.path.join(folder, '*', 'ar', '*.html')) + glob.glob(os.path.join(folder, '*', 'ar.html')) \
         + glob.glob(os.path.join(folder, '*-ar.html'))
    return sorted(set(fs))

def scan(folder):
    """20cx: {relative page: [plural-"you" words]} for every Arabic page of a built folder (only pages with hits)."""
    out = {}
    for f in pages(folder):
        h = hits(open(f, encoding='utf-8').read())
        if h: out[os.path.relpath(f, folder)] = h
    return out, len(pages(folder))

def guard(folder, name):
    """20cx: called at the end of website-demos build() and starter-onepage --samples: a built Arabic page with a
    plural "you" stops the build with exit 1 (before the zips are packed)."""
    bad, total = scan(folder)
    for k, v in bad.items(): print(f'ARABIC VOICE {name} {k}: {v}')
    if bad:
        print(f'{name}: build stopped — {len(bad)} of {total} Arabic pages use plural "you" (sample sites speak in the singular; see src/ar-voice)')
        sys.exit(1)
    print(f'{name}: Arabic voice OK ({total} Arabic pages, singular)')

def selftest():
    bad = ['<p>تفضّلوا بزيارتنا</p>', '<h2>لديكم مناسبة؟</h2>', '<p>يصلكم منا خبر</p>', '<p>زورونا أو تواصلوا معنا</p>']
    good = ['<p>تفضّل بزيارتنا</p>', '<p>أسّسها مهندسون أرادوا شركة سريعة</p>', '<p>فنيونا مدرّبون</p>',
            '<details><summary>هل تقدّمون التوصيل؟</summary></details>', '<script>var x="تواصلوا"</script>']
    ok_b = sum(bool(hits(b)) for b in bad); ok_g = sum(not hits(g) for g in good)
    print(f'check_sites selftest: {ok_b}/{len(bad)} faults caught, {ok_g}/{len(good)} clean pages pass')
    return ok_b == len(bad) and ok_g == len(good)

if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(0 if selftest() else 1)
    total = bad = 0
    for folder in sys.argv[1:]:
        for f in pages(folder):
            total += 1; h = hits(open(f, encoding='utf-8').read())
            if h: bad += 1; print(f'{os.path.relpath(f, folder)}: {h}')
    print(f'arabic pages {total} with plural-you words {bad}')
    sys.exit(1 if bad or not total else 0)
