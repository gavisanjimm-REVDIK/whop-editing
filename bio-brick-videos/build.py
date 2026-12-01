"""Render a module video: TTS -> timelines -> parallel frame render -> mix -> mux.

usage: python build.py 7 [--preview] [--only 0,3,5] [--workers 4] [--out DIR]
"""
import argparse
import importlib
import json
import math
import multiprocessing as mp
import os
import random
import re
import subprocess
import sys
import time

import cairo
import numpy as np

import audio
import engine
from engine import W, H, FPS, C, THEMES, brick, text, font, set_c, rrect, alpha, shade, clamp
from engine import make_background, mascot, ease_in_out, wrap, text_w, stud_top
import scenes as sc

HERE = os.path.dirname(os.path.abspath(__file__))
G = {}   # globals shared with forked workers


# ------------------------------------------------------------------ overlays
def hud(ctx, mod, scene, gt, total, idx, nscenes):
    th = THEMES[mod]
    # module chip
    brick(ctx, 24, 26, 330, 58, th['chip'], stud_w=22, radius=8)
    text(ctx, f"{th['title']} · {th['topic']}", 189, 36, 28, C['black'], heavy=True,
         shadow=False, max_w=310)
    if scene.lesson:
        font(ctx, 28, heavy=True)
        w = text_w(ctx, scene.lesson) + 50
        brick(ctx, W - 24 - w, 26, w, 58, C['white'], stud_w=22, radius=8)
        text(ctx, scene.lesson, W - 24 - w / 2, 36, 28, C['black'], heavy=True, shadow=False)
    # progress: brick track along the top edge
    n = 40
    done = gt / total
    for i in range(n):
        x = 380 + i * ((W - 380 - 360) / n)
        on = (i + 0.5) / n <= done
        set_c(ctx, alpha(th['chip'] if on else C['black'], 0.9 if on else 0.35))
        rrect(ctx, x, 46, (W - 740) / n - 4, 16, 4)
        ctx.fill()


def caption(ctx, s):
    if not s:
        return
    s = s.replace('**', '')
    s = re.sub(r'10\^-(\d)', lambda m: '10⁻' + '⁰¹²³⁴⁵⁶⁷⁸⁹'[int(m.group(1))], s)
    font(ctx, 31, bold=True)
    lines = wrap(ctx, s, 1500)
    if len(lines) > 2:
        # keep last two lines readable: shrink
        font(ctx, 27, bold=True)
        lines = wrap(ctx, s, 1560)
        size = 27
    else:
        size = 31
    h = len(lines) * size * 1.22 + 22
    y = 1062 - h
    set_c(ctx, (0.05, 0.07, 0.1, 0.78))
    rrect(ctx, W / 2 - 820, y, 1640, h, 16)
    ctx.fill()
    for i, ln in enumerate(lines[:3]):
        text(ctx, ln, W / 2, y + 10 + i * size * 1.22, size, C['white'], bold=True,
             shadow=False)


_AMB = None


def ambient(ctx, gt):
    """Slowly drifting translucent bricks behind content (keeps frames alive)."""
    global _AMB
    if _AMB is None:
        rnd = random.Random(5)
        cols = ['red', 'yellow', 'blue', 'green', 'orange', 'white', 'lime']
        _AMB = [(rnd.uniform(0, W), rnd.uniform(0, H + 200), rnd.uniform(12, 30),
                 rnd.uniform(-0.4, 0.4), rnd.uniform(0.6, 1.4), C[rnd.choice(cols)])
                for _ in range(14)]
    for (x, y, sp, rot, sc, col) in _AMB:
        yy = (y - gt * sp) % (H + 200) - 100
        xx = x + math.sin(gt * 0.3 + y) * 30
        ctx.save()
        ctx.translate(xx, yy)
        ctx.rotate(rot + gt * 0.05 * (1 if sp > 20 else -1))
        ctx.scale(sc, sc)
        brick(ctx, -40, -20, 80, 40, col, stud_w=20, a=0.16, radius=6, outline=False)
        ctx.restore()


_WALL = None


def wall_bricks():
    global _WALL
    if _WALL is None:
        rnd = random.Random(42)
        cols = ['red', 'yellow', 'blue', 'green', 'orange', 'white', 'azure', 'lime']
        bw, bh = 192, 80
        out = []
        rows = H // bh + 2
        for r in range(rows):
            off = -bw / 2 if r % 2 else 0
            for c in range(W // bw + 2):
                out.append((c * bw + off, r * bh - 10, bw, bh, r, c, C[rnd.choice(cols)]))
        _WALL = (out, rows)
    return _WALL


def wall(ctx, t, T, first=False, last=False):
    bricks, rows = wall_bricks()
    dur = 0.32
    if t < 0.62 and not first:
        for (x, y, w, h, r, c, col) in bricks:
            d = c * 0.018 + (rows - r) * 0.012
            p = clamp((t - d) / dur)
            if p >= 1:
                continue
            yy = y + (p ** 2) * (H + 200)
            brick(ctx, x + 2, yy + 2, w - 4, h - 4, col, stud_w=34, radius=6)
    if T - t < 0.62 and not last:
        for (x, y, w, h, r, c, col) in bricks:
            d = c * 0.018 + r * 0.012
            p = clamp((t - (T - 0.6 + d)) / dur)
            if p <= 0:
                continue
            yy = y - (1 - engine.ease_out_bounce(p)) * (H + 200)
            brick(ctx, x + 2, yy + 2, w - 4, h - 4, col, stud_w=34, radius=6)


# ------------------------------------------------------------------ render one scene
def render_scene(i):
    mod, scenes_, starts, total, env, scale, outdir = (G['mod'], G['scenes'], G['starts'],
                                                       G['total'], G['env'], G['scale'],
                                                       G['outdir'])
    scene = scenes_[i]
    nfr = G['nframes'][i]
    w, h = int(W * scale), int(H * scale)
    out = os.path.join(outdir, f'scene_{i:03d}.mp4')
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
           '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset',
           G['preset'], '-crf', str(G['crf']), '-pix_fmt', 'yuv420p', '-g', str(FPS * 2),
           out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surf)
    bg = make_background(THEMES[mod])
    T = nfr / FPS
    first, last = (i == 0), (i == len(scenes_) - 1)
    for f in range(nfr):
        t = f / FPS
        gt = starts[i] + t
        ctx.save()
        ctx.scale(scale, scale)
        ctx.set_source_surface(bg, 0, 0)
        ctx.paint()
        ambient(ctx, gt)
        sh = scene.shake(t)
        if sh:
            ctx.translate(math.sin(t * 91) * sh, math.cos(t * 77) * sh)
        # camera: slow push-in over the scene + small punch on each new beat
        z = 1.0 + 0.03 * engine.ease_in_out(t / T)
        for st in scene.tl.starts:
            dt_ = t - st
            if 0 <= dt_ < 0.45:
                z += 0.012 * math.sin(math.pi * dt_ / 0.45)
        ctx.save()
        ctx.translate(W / 2, H * 0.52)
        ctx.scale(z, z)
        ctx.translate(-W / 2, -H * 0.52)
        scene.draw(ctx, t)
        ctx.restore()
        if scene.mascot_pos:
            mx, my, ms = scene.mascot_pos
            gf = int(gt * FPS)
            talk = float(env[gf]) if gf < len(env) else 0.0
            pin = engine.ease_out_back(clamp((t - 0.5) / 0.5))
            mood, jump = scene.mascot_state(t)
            mascot(ctx, mx, my + (1 - pin) * 500 - jump, ms, gt, talk=talk, mood=mood,
                   wave=1.0 if t < 1.6 else 0.0)
        ctx.restore()
        ctx.save()
        ctx.scale(scale, scale)
        hud(ctx, mod, scene, gt, total, i, len(scenes_))
        caption(ctx, scene.caption(t))
        wall(ctx, t, T, first=first, last=last)
        if last:
            fo = clamp((t - (T - 0.8)) / 0.8)
            if fo > 0:
                set_c(ctx, (0, 0, 0, fo))
                ctx.paint()
        if first:
            fi = clamp(1 - t / 0.5)
            if fi > 0:
                set_c(ctx, (0, 0, 0, fi))
                ctx.paint()
        ctx.restore()
        surf.flush()
        proc.stdin.write(bytes(surf.get_data()))
    proc.stdin.close()
    proc.wait()
    return i, list(engine.OVERFLOW_LOG)


# ------------------------------------------------------------------ main build
def build(mod, preview=False, only=None, workers=4, outdir=None, crf=None):
    t0 = time.time()
    m = importlib.import_module(f'm{mod}')
    scenes_ = m.SCENES
    if only:
        scenes_ = [scenes_[k] for k in only]
    outdir = outdir or os.path.join(HERE, 'out', f'm{mod}' + ('_preview' if preview else ''))
    os.makedirs(outdir, exist_ok=True)
    # 1) narration
    print(f'[m{mod}] TTS for {len(scenes_)} scenes...', flush=True)
    for s in scenes_:
        paths = [audio.tts(s.spoken(k)) for k in range(len(s.beats))]
        s._wavs = paths
        s.build_timeline([audio.duration(p) for p in paths])
    # 2) frame-quantised timeline
    nframes = [int(round(s.tl.total * FPS)) for s in scenes_]
    starts = []
    acc = 0
    for n in nframes:
        starts.append(acc / FPS)
        acc += n
    total = acc / FPS
    print(f'[m{mod}] total {total/60:.2f} min', flush=True)
    # 3) audio mix
    N = int(total * audio.SR) + audio.SR
    voice = np.zeros(N, np.float32)
    sfx = np.zeros(N, np.float32)
    SFX = audio.make_sfx()
    for s, st in zip(scenes_, starts):
        for k, p in enumerate(s._wavs):
            a, _ = audio.read_wav(p)
            audio.place(voice, a, st + s.tl.starts[k], 1.0)
        for (t, name, vol) in s.sfx:
            audio.place(sfx, SFX[name], st + t, 0.42 * vol)
        # transition whoosh + stack clicks
        audio.place(sfx, SFX['whoosh'], st + 0.05, 0.25)
    mood = {7: 'bright', 8: 'mystery', 9: 'ocean'}[mod]
    music = audio.make_music(total + 1, seed=mod, mood=mood)[:N]
    if len(music) < N:
        music = np.pad(music, (0, N - len(music)))
    # duck music under voice
    env_v = np.abs(voice)
    k = int(0.25 * audio.SR)
    sm = np.convolve(env_v, np.ones(k) / k, mode='same')
    duck = 1.0 - 0.6 * np.clip(sm / 0.05, 0, 1)
    mix = voice * 1.0 + sfx + music * 0.55 * duck
    # fade in/out
    fi = int(0.5 * audio.SR)
    mix[:fi] *= np.linspace(0, 1, fi)
    mix[-2 * audio.SR:] *= np.linspace(1, 0, 2 * audio.SR)
    peak = np.abs(mix).max() or 1
    mix = mix / peak * 0.89
    wav_path = os.path.join(outdir, 'mix.wav')
    audio.write_wav(wav_path, mix[:int(total * audio.SR)])
    audio.write_wav(os.path.join(outdir, 'voice.wav'), voice[:int(total * audio.SR)])
    env = audio.envelope(voice, FPS)
    # timeline json for QA
    meta = {'module': mod, 'total': total, 'fps': FPS, 'scenes': []}
    for s, st, n in zip(scenes_, starts, nframes):
        meta['scenes'].append({
            'kind': type(s).__name__, 'lesson': s.lesson, 'start': st, 'frames': n,
            'beats': [{'text': b['text'], 'say': s.spoken(j), 'start': st + s.tl.starts[j],
                       'dur': s.tl.durs[j]} for j, b in enumerate(s.beats)],
        })
    with open(os.path.join(outdir, 'timeline.json'), 'w') as f:
        json.dump(meta, f, indent=1)
    # 4) frames
    G.update(mod=mod, scenes=scenes_, starts=starts, total=total, env=env,
             scale=0.5 if preview else 1.0, outdir=outdir, nframes=nframes,
             preset='ultrafast' if preview else 'veryfast', crf=crf or (28 if preview else 21))
    order = sorted(range(len(scenes_)), key=lambda i: -nframes[i])
    overflow = set()
    ctxmp = mp.get_context('fork')
    with ctxmp.Pool(workers) as pool:
        for i, ov in pool.imap_unordered(render_scene, order):
            overflow.update(ov)
            print(f'  scene {i} done ({time.time()-t0:.0f}s)', flush=True)
    if overflow:
        print('TEXT OVERFLOW:', overflow)
    with open(os.path.join(outdir, 'overflow.json'), 'w') as f:
        json.dump(sorted(overflow), f, indent=1)
    # 5) concat + mux
    lst = os.path.join(outdir, 'list.txt')
    with open(lst, 'w') as f:
        for i in range(len(scenes_)):
            f.write(f"file 'scene_{i:03d}.mp4'\n")
    silent = os.path.join(outdir, 'video_silent.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i',
                    lst, '-c', 'copy', silent], check=True)
    name = getattr(m, 'FILENAME', f'module{mod}.mp4')
    final = os.path.join(outdir, name)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', wav_path,
                    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart',
                    final], check=True)
    print(f'[m{mod}] wrote {final} in {time.time()-t0:.0f}s', flush=True)
    return final


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('module', type=int)
    ap.add_argument('--preview', action='store_true')
    ap.add_argument('--only', type=str, default=None)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--out', type=str, default=None)
    a = ap.parse_args()
    only = [int(x) for x in a.only.split(',')] if a.only else None
    build(a.module, a.preview, only, a.workers, a.out)
