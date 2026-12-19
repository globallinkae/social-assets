#!/usr/bin/env python3
"""Item 20aw: website screens for the s3-website ad videos, taken from the Global Link
website DEMO set (fictional companies, src/website-demos). No client website is shown.
python3 ../../website-demos/build.py first (builds ../../website-demos/out), then:
python3 shots_s3.py  -> img/web-*.jpg (phone 600x1298, desktop 1400x875)"""
import os, asyncio
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, '..', '..', 'website-demos', 'out')
SHOTS = [  # (file, site path, kind)
    ('web-nursery-ph.jpg', 'little-lanterns-nursery/index.html', 'phone'),
    ('web-clinic-ar-ph.jpg', 'meadowcare-medical/ar/index.html', 'phone'),
    ('web-salon-ph.jpg', 'amberleaf-salon-spa/index.html', 'phone'),
    ('web-contracting.jpg', 'sandline-contracting/index.html', 'desktop'),
    ('web-marine.jpg', 'harbourline-marine/index.html', 'desktop'),
    ('web-restaurant-ar-ph.jpg', 'saffron-and-salt/ar/index.html', 'phone'),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for fn, path, kind in SHOTS:
            if kind == 'phone':
                ctx = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=600 / 390, is_mobile=True, has_touch=True)
            else:
                ctx = await b.new_context(viewport={'width': 1400, 'height': 875}, device_scale_factor=1)
            pg = await ctx.new_page()
            await pg.goto('file://' + os.path.abspath(os.path.join(OUT, path)))
            await pg.wait_for_timeout(1200)
            await pg.screenshot(path=os.path.join(D, 'img', fn), type='jpeg', quality=88)
            await ctx.close(); print(fn)
        await b.close()
asyncio.run(main())
