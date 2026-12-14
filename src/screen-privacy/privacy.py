"""Real-client screens with every readable personal name / real figure blurred (phase 2 item 20o).

python3 privacy.py  -> safe/<name>.jpg   (masters every deliverable should copy from)

Start images: read from git commit b79a768 (before the safe copies replaced them in the img/ folders, item 20o part 2),
so running this again never blurs an already-blurred copy: social-jan2027/img (item 20n blurred greetings) where present,
else sales-flyers/img or industry-lp/img.
Boxes are (x0, y0, x1, y1) in the image's own pixels.
"""
import io
import os
import subprocess
from PIL import Image, ImageFilter, ImageDraw

D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, '..')
BASE = 'b79a768'  # last commit with the original screens in the img/ folders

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
    # CKA class tablet "Who are you?" (910x625): teachers' first names + initial under each avatar (item 20o part 2)
    'cka-checkin-tablet': dict(src='industry-lp/img/cka-checkin-tablet.jpg', boxes=[
        # one box per card so the card borders stay clean
    ] + [(x + 10, 205, x + 147, 231) for x in (30, 203, 376, 550, 723)]
      + [(x + 10, 385, x + 147, 411) for x in (30, 203, 376, 550)]),
    # UEC overview dashboard (1000x625): real money figures + client company names (item 20o part 2)
    'uec-overview': dict(src='industry-lp/img/uec-overview.jpg', boxes=[
        (838, 8, 995, 42),         # signed-in user (top right)
        (522, 124, 662, 168),      # payroll this month + gross
        (679, 124, 815, 182),      # receivable + overdue line
        (835, 124, 972, 166),      # sales this month + collected
        (366, 228, 500, 284),      # cash in hand + holders line + change
        (210, 360, 296, 510),      # client company names (headcount chart)
        (500, 595, 640, 615),      # receivable / cash changes
    ]),
    # UEC staff phone, r06 video (545x1298): worker's first name under the header (header already blurred at source) (item 20p)
    'uec-staff-phone': dict(src='social-v2/img/uec-staff-phone.jpg', boxes=[
        (0, 108, 300, 205),
    ]),
    # Operations dashboard with real AED figures (836x625), r13 video: every amount blurred (item 20p; the video now uses a sample screen instead)
    'ops-dashboard-aed': dict(src='social-v2/img/ops-dashboard-aed.jpg', boxes=[
        (30, 128, 800, 182),       # sales / spent / profit band + 12-month line
        (28, 222, 300, 262), (296, 222, 545, 262), (565, 222, 815, 262),
        (28, 295, 300, 335), (296, 295, 545, 335), (565, 295, 815, 335),
        (740, 386, 812, 460),      # money out amounts
        (735, 520, 812, 625),      # latest expenses amounts
    ]),
    # Eastwinds invoice (1000x625), r10-daily-pdf-ig video: real project line, subject and every amount (item 20q; bill-to already blurred at source)
    'ew-invoice': dict(src='social-v2/img/ew-invoice.jpg', boxes=[
        (360, 338, 720, 380),      # project
        (780, 338, 930, 380),      # total (header band)
        (130, 398, 450, 426),      # subject
        (600, 484, 925, 512),      # qty / unit price / amount
        (820, 530, 925, 558),      # subtotal
        (800, 568, 925, 604),      # total AED
        (68, 576, 340, 600),       # amount in words
    ]),
    # Eastwinds QMS chat phone (520x1184): three staff names + @mention (item 20q)
    'qms-chat-phone': dict(src='social-v2/img/qms-chat-phone.jpg', boxes=[
        (0, 112, 250, 158), (0, 308, 225, 352), (0, 462, 200, 508), (212, 358, 305, 394),
    ]),
    # UEC timesheets grid (1000x625): employee names / IDs / pay type and the signed-in HR user (item 20q)
    'uec-attendance': dict(src='social-v2/img/uec-attendance.jpg', boxes=[
        (866, 8, 1000, 44),
        (218, 122, 380, 522),
    ]),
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
        raw = subprocess.run(['git', 'show', BASE + ':src/' + spec['src']], cwd=D, check=True, capture_output=True).stdout
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        for b in spec['boxes']:
            blur(im, b)
        out = os.path.join(D, 'safe', name + '.jpg')
        im.save(out, quality=90)
        print(name, im.size, len(spec['boxes']), 'boxes')


if __name__ == '__main__':
    main()
