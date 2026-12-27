"""Item 20ct (28 Dec 2026): one-voice check (singular "you") over the built Arabic landing pages.

Usage: python3 check_lp.py <lp-folder> [<lp-folder-to-compare>]
Reads the visible text of every *-ar.html page (scripts, styles and attributes skipped). FAQ questions (<summary>,
ending in «؟») are the CLIENT speaking to Global Link («هل تستبدلون …؟») and are skipped, as in check_sheets.py.
Prints every plural-"you" word per page; exit 1 if any. With a second folder, prints both counts side by side.
"""
import sys, os, glob
from html.parser import HTMLParser
from ar_voice import plural_you

class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.skip = 0; self.summary = 0; self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
        if tag == 'summary': self.summary += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip -= 1
        if tag == 'summary': self.summary -= 1
    def handle_data(self, d):
        if not self.skip and not self.summary: self.parts.append(d)

def page_hits(path):
    p = Text(); p.feed(open(path, encoding='utf-8').read())
    return plural_you(' '.join(p.parts))

def scan(folder):
    return {os.path.basename(f): page_hits(f) for f in sorted(glob.glob(os.path.join(folder, '*-ar.html')))}

if __name__ == '__main__':
    a = scan(sys.argv[1]); b = scan(sys.argv[2]) if len(sys.argv) > 2 else None
    bad = 0
    for name, hits in a.items():
        if hits: bad += 1; print(f'{name}: {hits}')
        if b is not None and b.get(name) != hits: print(f'  compare {name}: {b.get(name)} -> {hits}')
    print(f'arabic pages {len(a)} with plural-you words {bad}' + (f' (compare folder: {sum(bool(h) for h in b.values())})' if b else ''))
    sys.exit(1 if bad else 0)
