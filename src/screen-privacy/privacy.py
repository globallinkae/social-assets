"""Real-client screens with every readable personal name / real figure blurred (phase 2 item 20o).

python3 privacy.py  -> safe/<name>.jpg   (masters every deliverable should copy from)

Start images: ../social-jan2027/img (item 20n blurred greetings) where present, else ../sales-flyers/img.
Boxes are (x0, y0, x1, y1) in the image's own pixels.
"""
import os
from PIL import Image, ImageFilter, ImageDraw

D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, '..')

BOXES = {
    # UEC payroll laptop (1400x875): admin user, net-pay total tile, totals line, employee names / IDs / branch / client company, earnings and net pay per row
    'uec-pay': dict(src='sales-flyers/img/uec-pay.jpg', boxes=[
        (1222, 12, 1372, 62),      # avatar initials + admin name + role
        (565, 138, 735, 192),      # net pay total (SAR)
        (296, 602, 552, 624),      # "55 shown · net … · balance"
        (330, 716, 590, 875),      # employee names, IDs, branch, status, client company
        (825, 740, 925, 875),      # earnings
        (1045, 735, 1170, 875),    # net pay + paid
    ]),
    # CKA dashboard (1000x625): greeting already blurred in 20n; signed-in user bottom left
    'cka-dashboard': dict(src='social-jan2027/img/cka-dashboard.jpg', boxes=[
        (338, 76, 418, 104),
        (12, 580, 128, 612),
    ]),
    # CKA staff phone (520x1184): greeting already blurred in 20n; task "from <name>" line at the bottom
    'cka-staff-phone': dict(src='social-jan2027/img/cka-staff-phone.jpg', boxes=[
        (70, 1150, 380, 1184),
    ]),
    # UEC staff phone: 20n version is complete (header name + greeting)
    'uec-phone': dict(src='social-jan2027/img/uec-phone.jpg', boxes=[]),
    # UEC payslip: employee name already blurred at source
    'uec-payslip': dict(src='sales-flyers/img/uec-payslip.jpg', boxes=[]),
}


def blur(im, box, r=9):
    x0, y0, x1, y1 = box
    reg = im.crop(box)
    for _ in range(3):
        reg = reg.filter(ImageFilter.GaussianBlur(r))
    # soft white veil so no letter shapes survive
    veil = Image.new('RGB', reg.size, (236, 239, 244))
    reg = Image.blend(reg, veil, 0.35)
    im.paste(reg, (x0, y0))


def main():
    os.makedirs(os.path.join(D, 'safe'), exist_ok=True)
    for name, spec in BOXES.items():
        im = Image.open(os.path.join(SRC, spec['src'])).convert('RGB')
        for b in spec['boxes']:
            blur(im, b)
        out = os.path.join(D, 'safe', name + '.jpg')
        im.save(out, quality=90)
        print(name, im.size, len(spec['boxes']), 'boxes')


if __name__ == '__main__':
    main()
