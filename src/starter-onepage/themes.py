# Themes: colours + fonts. A client file can pick any theme and override "colors".
# fonts: (css family, fontsource file prefix, weights) — files live in ../website-demos/fonts (SIL OFL)
THEMES = {
 'clean': dict(
   colors=dict(pri='#12355b', acc='#1aa39a', bg='#ffffff', alt='#f3f6f9', ink='#14202e', muted='#5b6b7c', line='#dfe6ee', dark='#0d2742'),
   radius='12px',
   en=dict(head=('Manrope', 'manrope-latin', [600, 800]), body=('Manrope', 'manrope-latin', [400, 600])),
   ar=dict(head=('IBM Plex Sans Arabic', 'ibm-plex-sans-arabic', [600, 700]), body=('IBM Plex Sans Arabic', 'ibm-plex-sans-arabic', [400, 600]))),
 'fresh': dict(
   colors=dict(pri='#0f6e6a', acc='#3bb273', bg='#ffffff', alt='#eef7f5', ink='#12302e', muted='#56706d', line='#d7e8e4', dark='#0a4d4a'),
   radius='16px',
   en=dict(head=('Poppins', 'poppins-latin', [600, 700]), body=('Poppins', 'poppins-latin', [400, 600])),
   ar=dict(head=('Readex Pro', 'readex-pro', [500]), body=('Readex Pro', 'readex-pro', [400, 500]))),
 'bold': dict(
   colors=dict(pri='#1d1f24', acc='#f2b705', bg='#ffffff', alt='#f4f4f1', ink='#16181c', muted='#5d6066', line='#e2e2dc', dark='#111215'),
   radius='6px',
   en=dict(head=('Archivo', 'archivo-latin', [800]), body=('Inter', 'inter-latin', [400, 600])),
   ar=dict(head=('Cairo', 'cairo', [800]), body=('Cairo', 'cairo', [400, 700]))),
 'warm': dict(
   colors=dict(pri='#7a3b1d', acc='#d98b3a', bg='#fffaf4', alt='#f6ece0', ink='#2c1d14', muted='#75604f', line='#eadccb', dark='#3a2217'),
   radius='14px',
   en=dict(head=('Fraunces', 'fraunces-latin', [500, 700]), body=('Mulish', 'mulish-latin', [400, 600])),
   ar=dict(head=('El Messiri', 'el-messiri', [600, 700]), body=('Tajawal', 'tajawal', [400, 500, 700]))),
 'soft': dict(
   colors=dict(pri='#3d5a98', acc='#f28c6b', bg='#fffdf8', alt='#f1f5fd', ink='#26324a', muted='#66708a', line='#e3e8f3', dark='#2c4374'),
   radius='22px',
   en=dict(head=('Baloo Bhaijaan 2', 'baloo-bhaijaan-2', [600, 800]), body=('Nunito', 'nunito-latin', [400, 700])),
   ar=dict(head=('Baloo Bhaijaan 2', 'baloo-bhaijaan-2', [600, 800]), body=('Baloo Bhaijaan 2', 'baloo-bhaijaan-2', [400, 600]))),
 'elegant': dict(
   colors=dict(pri='#5b3a4a', acc='#c79a5b', bg='#fffbf9', alt='#f7eeea', ink='#2d1f26', muted='#7a6670', line='#eddfd9', dark='#3b2530'),
   radius='4px',
   en=dict(head=('Cormorant Garamond', 'cormorant-garamond-latin', [500, 600]), body=('Jost', 'jost-latin', [300, 400, 500])),
   ar=dict(head=('Amiri', 'amiri', [700]), body=('Tajawal', 'tajawal', [300, 400, 500]))),
}
