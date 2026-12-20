#!/usr/bin/env python3
"""python3 make.py <name>...  (style v2 social videos, batch3 rebuild)
voice (Kokoro, local) -> scene timings -> original music -> 60 fps frames (engine.html via rec.js) -> mix -> out/<name>.mp4
Env: TTS=<dir with kokoro-v1.0.onnx + voices-v1.0.bin> (github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0)
     SNAP=t1,t2  -> preview stills only."""
import sys, os, json, subprocess, html
import soundfile as sf, numpy as np
from specs_b3 import VIDEOS
from specs_b4 import VIDEOS as V4; VIDEOS.update(V4)
from specs_b5 import VIDEOS as V5; VIDEOS.update(V5)
from specs_b6 import VIDEOS as V6; VIDEOS.update(V6)
from specs_b8 import VIDEOS as V8; VIDEOS.update(V8)
from music import compose
D = os.path.dirname(os.path.abspath(__file__)); os.makedirs(D + '/out', exist_ok=True); os.makedirs(D + '/tmp', exist_ok=True)
TTS = os.environ.get('TTS', D + '/tts/')
from kokoro_onnx import Kokoro
K = Kokoro(TTS + '/kokoro-v1.0.onnx', TTS + '/voices-v1.0.bin')
for name in sys.argv[1:]:
    v = json.loads(json.dumps(VIDEOS[name]))
    t = 0; vos = []
    for i, s in enumerate(v['scenes']):
        a, sr = K.create(s['vo'], voice=v['voice'], speed=v.get('speed', 1.0), lang='en-gb' if v['voice'].startswith('b') else 'en-us')
        a = np.asarray(a, dtype=np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - 200): nz[-1] + 1200] if len(nz) else a
        f = f"{D}/tmp/{name}-{i}.wav"; sf.write(f, a, sr); dur = len(a) / sr
        lead = 0.15
        s['dur'] = round(max(2.0, dur + lead + (1.6 if s['type'] == 'end' else 0.35)), 2)
        s['vs'] = lead; s['vd'] = dur * 0.92
        if 'cap' not in s: s['cap'] = html.unescape(s['vo'])
        vos.append((f, t + lead)); t += s['dur']
    v['total'] = t
    compose(v['music'], t, f"{D}/tmp/{name}-music.wav", seed=v['seed'], root_shift=v.get('shift', 0))
    json.dump(v, open(f"{D}/tmp/{name}.json", 'w'))
    subprocess.run(['node', D + '/rec.js', name], check=True)
    if os.environ.get('SNAP'): print([(sc['type'], sc['dur']) for sc in v['scenes']]); continue
    ins = ['-i', f"{D}/tmp/{name}-v.mp4", '-i', f"{D}/tmp/{name}-music.wav"]; fc = []; lab = []
    for k, (f, st) in enumerate(vos):
        ins += ['-i', f]; ms = int(st * 1000)
        fc.append(f"[{k+2}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms},volume=1.6[v{k}]"); lab.append(f"[v{k}]")
    fc.append(f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{t:.2f}[vo]")
    fc.append("[vo]asplit=2[vo1][vo2];[1:a]volume=0.55[m];[m][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];[md][vo2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', f"{D}/out/{name}.mp4"], check=True)
    print(name, round(t, 1), 's', flush=True)
