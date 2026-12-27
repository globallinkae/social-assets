"""One voice in Arabic print pieces (item 20cr, 27 Dec 2026) — shared by the website, portal and sales flyers QA.

The flyers address the owner in the SINGULAR (headline, lead, CTA band «اطلب … يؤكد فريقنا الموعد معك»), so plural
"you" forms are flagged: the pronoun أنتم, the suffix -كم, 2nd-person plural present ت…ون and plural imperatives …وا / …ونا.
Words starting with ي (3rd person, e.g. «قبل أن يتصلوا بك») are allowed. WhatsApp QR texts are the CLIENT writing to us,
so they are not checked.

20cr fix: the word pattern of 20cq used [\\u0600-\\u06FF], which includes the Arabic comma «،», «؛» and «؟», so a word
followed by a comma («أعمالكم،», «تقدّمون،») was never matched. Words are now letters + harakat only."""
import re
VOICE_OK = {'حكم', 'تحكم', 'التحكم', 'بالتحكم', 'محكم', 'بحكم', 'وتحكم', 'للتحكم',
            'تكون', 'وتكون', 'فتكون', 'لتكون', 'وكم', 'فكم',          # 20cs: 3rd-person fem. «تكون», «وكم» = how much
            'خاتم', 'الخاتم', 'حتم', 'تتم', 'وتتم', 'لتتم', 'فتتم', 'تم', 'وتم'}
VOICE = [r'[وف]?أنتم', r'\S+كم', r'[وف]?س?ت\S+ون(?:ها|ه|هم|نا|ني)?', r'(?![وفل]?ي)\S+(?:وا|ونا)',
         r'(?![وفل]?ي)\S+تم']   # 20cs: object suffix «تضيفوننا», past plural «احتجتم»
WORD = re.compile(r'[\u0621-\u065F\u0670-\u06D3]+')   # letters + harakat; no ، ؛ ؟ ٪ digits

def plural_you(text):
    """Return the plural-"you" words in an Arabic text (empty list = one voice)."""
    return [w for w in WORD.findall(text) if w not in VOICE_OK and any(re.fullmatch(v, w) for v in VOICE)]

def selftest():
    bad = ['من أنتم، وماذا تقدّمون، وأعمالكم، وكيف يتواصل معكم.', 'أخبرونا كيف تعملون؟', 'حدّثونا عن عملكم',
           'إذا احتجتم إلى استضافة', 'أو تضيفوننا كمستخدم', 'التي ستواصلون استخدامها']
    good = ['من أنت، وماذا تقدّم، وأعمالك، وكيف يتواصل معك.', 'التحكم في الصلاحيات', 'قبل أن يتصلوا بك', 'يؤكد فريقنا الموعد معك',
            'تكون معظم المواقع جاهزة', 'وكم يستغرق العمل', 'إذا احتجت إلى استضافة', 'يتم الحفظ', 'ليتم الحفظ', 'يتصل العملاء ليسألوا']
    ok = all(plural_you(b) for b in bad) and not any(plural_you(g) for g in good)
    print(f'ar_voice selftest: {sum(bool(plural_you(b)) for b in bad)}/{len(bad)} faults caught, '
          f'{sum(not plural_you(g) for g in good)}/{len(good)} clean texts pass')
    return ok

if __name__ == '__main__':
    import sys; sys.exit(0 if selftest() else 1)
