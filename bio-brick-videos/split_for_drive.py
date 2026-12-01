"""Cut finished modules into 720p parts under 7 MB (Drive connector upload limit). Run from out/."""
import json, os, subprocess
LIM = 7.0e6
names = {7: 'Bacteria', 8: 'Archaea', 9: 'Protista'}
os.makedirs("drive7", exist_ok=True)

def enc(src, a, b, out):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src,
                    '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation',
                    '-crf', '30', '-r', '24', '-c:a', 'aac', '-b:a', '64k', '-ac', '1',
                    '-movflags', '+faststart', out], check=True)
    return os.path.getsize(out)

for m in (7, 8, 9):
    meta = json.load(open(f'm{m}/timeline.json'))
    src = [f'm{m}/' + f for f in os.listdir(f'm{m}') if f.startswith('Module')][0]
    sc = meta['scenes']
    bounds = [s['start'] for s in sc] + [meta['total']]
    lessons = [s['lesson'] or '' for s in sc]
    # greedy groups of scenes <= 150 s, always break at a new lesson card
    groups, cur = [], [0]
    for i in range(1, len(sc)):
        if sc[i]['kind'] == 'LessonScene' or bounds[i + 1] - bounds[cur[0]] > 150:
            groups.append(cur); cur = []
        cur.append(i)
    groups.append(cur)
    stack = list(reversed(groups))
    k = 0
    while stack:
        g = stack.pop()
        a, b = bounds[g[0]], bounds[g[-1] + 1]
        tagl = next((l.split()[0] for l in (lessons[j] for j in g) if l[:1].isdigit()), f'{m}.0')
        out = f'drive7/tmp.mp4'
        size = enc(src, a, b, out)
        if size > LIM and len(g) > 1:
            h = len(g) // 2
            stack.append(g[h:]); stack.append(g[:h]); continue
        k += 1
        final = f'drive7/Module {m} {names[m]} – Part {k:02d} (Lesson {tagl}).mp4'
        os.rename(out, final)
        print(final, round(size / 1e6, 2), 'MB', round(b - a), 's', flush=True)
