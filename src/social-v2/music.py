#!/usr/bin/env python3
"""Original background music in several styles (FluidSynth, GM soundfont). compose(style, seconds, out_wav, seed)."""
import numpy as np, fluidsynth, wave
SR = 44100
SF = '/usr/share/sounds/sf2/TimGM6mb.sf2'
KICK, SN, CLAP, HH, OH, CRASH, SHAK, BONG_HI, BONG_LO, CONGA = 36, 38, 39, 42, 46, 49, 70, 60, 61, 63
STYLES = {
 'pop':      dict(bpm=118, prog=[(48,[60,64,67,72]),(45,[57,60,64,69]),(41,[57,60,65,69]),(43,[55,59,62,67])], lead=81, pad=89, arp=84, bass=38, drums='pop', scale=[0,2,4,7,9]),
 'piano':    dict(bpm=92,  prog=[(41,[53,57,60,65]),(48,[55,60,64,67]),(50,[53,57,62,65]),(46,[53,58,62,65])], lead=0, pad=48, arp=0, bass=32, drums='soft', scale=[0,2,4,5,7,9]),
 'marimba':  dict(bpm=108, prog=[(43,[55,59,62,67]),(48,[55,60,64,67]),(40,[52,55,59,64]),(50,[54,57,62,66])], lead=12, pad=88, arp=12, bass=33, drums='light', scale=[0,2,4,7,9]),
 'lofi':     dict(bpm=84,  prog=[(50,[53,57,60,64]),(43,[53,55,59,62]),(48,[52,55,59,64]),(45,[52,55,60,64])], lead=4, pad=89, arp=4, bass=33, drums='lofi', scale=[0,3,5,7,10]),
 'electro':  dict(bpm=124, prog=[(45,[57,60,64,69]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])], lead=80, pad=90, arp=81, bass=38, drums='pop', scale=[0,3,5,7,10]),
 'oud':      dict(bpm=100, prog=[(38,[50,54,57,62]),(43,[50,55,58,62]),(38,[50,54,57,62]),(36,[48,52,55,60])], lead=24, pad=49, arp=24, bass=32, drums='hand', scale=[0,1,4,5,7,8,10]),
}
def compose(style, seconds, out, seed=1, root_shift=0):
    st = STYLES[style]; rng = np.random.default_rng(seed)
    fs = fluidsynth.Synth(samplerate=SR, gain=0.5); sf = fs.sfload(SF)
    LEAD, PAD, ARP, BASS, DR = 0, 1, 2, 3, 9
    for ch, pg in [(LEAD, st['lead']), (PAD, st['pad']), (ARP, st['arp']), (BASS, st['bass'])]: fs.program_select(ch, sf, 0, pg)
    fs.program_select(DR, sf, 128, 0); fs.set_reverb(roomsize=.55, damping=.4, width=.8, level=.3)
    for ch, v in [(LEAD, 72), (PAD, 52), (ARP, 62), (BASS, 98), (DR, 104)]: fs.cc(ch, 7, v)
    beat = 60 / st['bpm']; bar = 4 * beat; nb = int(np.ceil(seconds / bar)) + 1
    ev = []
    def note(t, ch, n, d, v): ev.append((t, 1, ch, int(n), int(max(1, min(127, v))))); ev.append((t + d, 0, ch, int(n), 0))
    # melody motif (random but repeating every 2 bars)
    sc = st['scale']; motif = []
    for b2 in range(2):
        pos = 0
        while pos < 8:
            ln = rng.choice([.5, .5, 1, 1, 1.5])
            if rng.random() < .8: motif.append((b2, pos, 72 + root_shift + sc[rng.integers(0, len(sc))] + 12 * (rng.random() < .2), ln))
            pos += ln
    for b in range(nb):
        t0 = b * bar; root, tones = st['prog'][b % 4]; root += root_shift; tones = [x + root_shift for x in tones]
        intro = b < 1
        for n in tones: note(t0, PAD, n, bar * .98, 46 if intro else 54)
        # arp
        step = beat / (2 if st['bpm'] < 100 else 4) if style != 'piano' else beat / 2
        k = 0; tt = t0
        while tt < t0 + bar - 1e-6:
            note(tt, ARP, tones[[0, 2, 1, 3][k % 4]] + 12, step * .9, 58 + (10 if k % 4 == 0 else 0)); tt += step; k += 1
        if not intro:
            pat = [0, 2] if style in ('piano', 'lofi') else [0, 1, 2, 3]
            for i in pat: note(t0 + i * beat + (beat / 2 if style == 'oud' and i % 2 else 0), BASS, root, beat * .8, 96)
        d = st['drums']
        if not intro or d == 'hand':
            for i in range(8):
                tt = t0 + i * beat / 2
                if d in ('pop', 'light'): note(tt, DR, HH, .1, 60 + 16 * (i % 2 == 0))
                if d == 'lofi' and i % 2 == 0: note(tt + rng.uniform(0, .03), DR, HH, .1, 50)
                if d == 'hand': note(tt, DR, [BONG_HI, BONG_LO, CONGA, BONG_HI][i % 4], .1, 70 + 20 * (i % 4 == 0))
                if d == 'soft' and i % 2 == 1: note(tt, DR, SHAK, .1, 45)
            if d == 'pop':
                for i in range(4): note(t0 + i * beat, DR, KICK, .2, 116)
                for i in (1, 3): note(t0 + i * beat, DR, CLAP, .2, 92)
            if d in ('light', 'lofi', 'soft'):
                note(t0, DR, KICK, .2, 100); note(t0 + 2.5 * beat, DR, KICK, .2, 85)
                note(t0 + beat, DR, SN if d != 'soft' else SHAK, .2, 70); note(t0 + 3 * beat, DR, SN if d != 'soft' else SHAK, .2, 70)
            if b % 4 == 0 and d in ('pop',): note(t0, DR, CRASH, .5, 90)
        if b >= 1:
            for (b2, pos, m, ln) in motif:
                if b2 == b % 2: note(t0 + pos * beat, LEAD, m, ln * beat * .9, 82)
    tf = nb * bar; ev.sort(key=lambda e: (e[0], e[1])); outb = []; ei = 0; blk = 256; total = seconds + .2
    for bi in range(int(total * SR / blk) + 1):
        te = (bi + 1) * blk / SR
        while ei < len(ev) and ev[ei][0] < te:
            t, kind, ch, n, v = ev[ei]; fs.noteon(ch, n, v) if kind else fs.noteoff(ch, n); ei += 1
        outb.append(fs.get_samples(blk))
    a = np.concatenate(outb).astype(np.float32).reshape(-1, 2) / 32768.0
    n = a.shape[0]; t = np.arange(n) / SR; env = np.ones(n)
    m = t > total - 1.2; env[m] = np.clip((total - t[m]) / 1.2, 0, 1); fi = t < .3; env[fi] = t[fi] / .3
    a *= env[:, None]; a *= .8 / (np.abs(a).max() + 1e-9)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
