import sys,os,json,subprocess
D=os.path.dirname(os.path.abspath(__file__))
for name in sys.argv[1:]:
    v=json.load(open(f"{D}/tmp/{name}.json")); t=v['total']; vos=[]; tt=0
    for i,sc in enumerate(v['scenes']): vos.append((f"{D}/tmp/{name}-{i}.wav", tt+sc['vs'])); tt+=sc['dur']
    # mix
    ins = ['-i', f"{D}/tmp/{name}-v.mp4", '-i', f"{D}/tmp/{name}-music.wav"]; fc = []; lab = []
    for k, (f, st) in enumerate(vos):
        ins += ['-i', f]; ms = int(st * 1000)
        fc.append(f"[{k+2}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms},volume=1.6[v{k}]"); lab.append(f"[v{k}]")
    fc.append(f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{t:.2f}[vo]")
    fc.append("[vo]asplit=2[vo1][vo2];[1:a]volume=0.55[m];[m][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];[md][vo2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', f"{D}/out/{name}.mp4"], check=True)
    print(name,'remixed')
