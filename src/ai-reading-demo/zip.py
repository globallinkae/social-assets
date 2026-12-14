#!/usr/bin/env python3
"""Pack demo/ + the empty private config into dist/global-link-ai-reading-demo-v1.1.zip."""
import os, zipfile
D = os.path.dirname(os.path.abspath(__file__)); V = '1.1'
os.makedirs(D + '/dist', exist_ok=True)
out = f"{D}/dist/global-link-ai-reading-demo-v{V}.zip"
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(D + '/demo/README-INSTALL.txt', 'README-INSTALL.txt')
    for root, _, files in os.walk(D + '/demo'):
        for f in sorted(files):
            if f == 'README-INSTALL.txt': continue
            p = os.path.join(root, f); z.write(p, 'ai-demo/' + os.path.relpath(p, D + '/demo'))
    z.write(D + '/config-sample/ai-demo-config.php', 'private/ai-demo-config.php')
print(out, os.path.getsize(out))
