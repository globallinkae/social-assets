# python3 contact.py -> dist/contact-sheet.pdf (all gig + portfolio images, 6 per page, with file names)
from PIL import Image, ImageDraw, ImageFont; import json
jobs = json.load(open('out/jobs.json')); pages = []
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22) if __import__('os').path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') else ImageFont.load_default()
for k in range(0, len(jobs), 6):
    pg = Image.new('RGB', (2480, 1754), 'white'); d = ImageDraw.Draw(pg)
    for i, (n, w, h) in enumerate(jobs[k:k + 6]):
        im = Image.open(f'dist/images/{n}.jpg'); im.thumbnail((1180, 500))
        x = 40 + (i % 2) * 1220; y = 40 + (i // 2) * 570
        pg.paste(im, (x, y)); d.text((x, y + im.height + 8), f'{n}.jpg  ({w}x{h})', fill=(40, 40, 60), font=font)
    pages.append(pg)
pages[0].save('dist/contact-sheet.pdf', save_all=True, append_images=pages[1:], resolution=200)
print(len(pages), 'pages')
