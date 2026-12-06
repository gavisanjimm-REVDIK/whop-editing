#!/usr/bin/env python3
"""Render a 9:16 Aspire x IShowSpeed short from a clip spec (aspire/clips/*.json).

Look (same subtitle form as the reference edits, own grade and framing):
  - full-frame 9:16 crop that follows the face in each camera shot
  - softer grade: LESS saturated than the reference edits
  - ASPIRE logo (official white logo) top right, always on
  - 2-line ALL CAPS hook title at the top, key words in colour
  - ALL CAPS word-by-word subtitles, Montserrat ExtraBold, soft dark glow,
    key words in colour with a matching glow, each new word rises in
  - optional *ITALIC NOTE* above the subtitle, like the reference

Spec format (times are seconds in the full episode):
{
  "source": "footage/speed_2160.mp4",
  "segs": [[start, end], ...],              # joined in order
  "hook": ["HOW SPEED {y:HIT 1 MILLION}", "IN {r:ONE WEEK}"],
  "words": [[start, end, "WORD"], ...],      # from tools/words.py, edited by hand
  "notes": [[start, end, "*IN 7 DAYS*", "y"]],
  "crop": {"<shot start>": x_center_0_to_1}  # optional manual crop overrides
}
In "words", add a colour with "WORD|g" (g y r c p), and end a word with "/" to
force a new subtitle chunk after it.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = os.path.join(HERE, "assets", "fonts", "Montserrat-ExtraBold.ttf")
FONT_I = os.path.join(HERE, "assets", "fonts", "Montserrat-ExtraBoldItalic.ttf")
LOGO = os.path.join(HERE, "assets", "aspire-logo-white.png")
W, H, FPS = 1080, 1920, 30  # text/overlay space (v5 renders the picture at OW x OH and scales the overlay)
OW, OH = W, H

COLORS = {  # fill, glow
    "w": ((255, 255, 255), (0, 0, 0)),
    "y": ((255, 214, 10), (255, 170, 0)),
    "g": ((80, 230, 90), (20, 200, 40)),
    "r": ((255, 64, 64), (230, 20, 20)),
    "c": ((60, 205, 255), (0, 150, 255)),
    "p": ((255, 90, 210), (230, 40, 190)),
}

CAP_SIZE = 62          # subtitle font size
CAP_Y = 1395           # top of subtitle block
CAP_MAXW = 860
HOOK_SIZE = 50
HOOK_Y = 175
NOTE_SIZE = 44
GLOW_R, GLOW_A, WHITE_GLOW = 9, 0.75, 0.0
STYLE = "v1"


def apply_style(name):
    """v1: first campaign look. v2: second reference look (narrow bold italic font,
    big colour glow, dark bottom, vignette, grain) with our own zoom-punch transition."""
    global FONT, FONT_I, CAP_SIZE, CAP_Y, HOOK_SIZE, HOOK_Y, NOTE_SIZE, GLOW_R, GLOW_A, WHITE_GLOW, STYLE
    STYLE = name
    if name == "v2":
        FONT = FONT_I = os.path.join(HERE, "assets", "fonts", "BarlowSemiCondensed-ExtraBoldItalic.ttf")
        CAP_SIZE, CAP_Y = 86, 1240
        HOOK_SIZE, HOOK_Y = 70, 165
        NOTE_SIZE = 62
        GLOW_R, GLOW_A, WHITE_GLOW = 13, 1.0, 0.35
    elif name in ("v3", "v4", "v5"):
        # v3: third reference; v4: same edit, text from TEXT_STYLE_GUIDE.md (v4text.py)
        # third reference: same font + same on-screen animation (see v3text.py)
        CAP_SIZE, CAP_Y = 78, 1310  # lower third: under the faces
        HOOK_SIZE, HOOK_Y = 58, 165
        NOTE_SIZE = 40


# ---------------------------------------------------------------- text drawing
def parse_markup(line):
    """'SPEED MADE {y:6 FIGURES} AT 15' -> [('SPEED','w'),('MADE','w'),('6','y'),('FIGURES','y'),...]"""
    out, i = [], 0
    while i < len(line):
        if line[i] == "{":
            j = line.index("}", i)
            col, txt = line[i + 1:j].split(":", 1)
            out += [(t, col) for t in txt.split()]
            i = j + 1
        else:
            j = line.find("{", i)
            j = len(line) if j < 0 else j
            out += [(t, "w") for t in line[i:j].split()]
            i = j
    return out


def draw_words(layer, words, font, cx, y, line_h, rises=None, maxw=CAP_MAXW, shadow=10, glow=True):
    """Draw centred, wrapped words [(text, colour)] on an RGBA layer.
    rises: optional per-word y offset in px (the newest word rises into place)."""
    d = ImageDraw.Draw(layer)
    space = d.textlength(" ", font=font)
    # wrap
    lines, cur, curw = [], [], 0
    for idx, (t, c) in enumerate(words):
        tw = d.textlength(t, font=font)
        if cur and curw + space + tw > maxw:
            lines.append(cur)
            cur, curw = [], 0
        cur.append((idx, t, c, tw))
        curw += (space if len(cur) > 1 else 0) + tw
    if cur:
        lines.append(cur)

    shadow_l = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    glow_l = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    text_l = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    sd, gd, td = ImageDraw.Draw(shadow_l), ImageDraw.Draw(glow_l), ImageDraw.Draw(text_l)
    for li, ln in enumerate(lines):
        lw = sum(w for *_, w in ln) + space * (len(ln) - 1)
        x = cx - lw / 2
        ly = y + li * line_h
        for idx, t, c, tw in ln:
            f = font
            ox = x
            oy = ly + (rises[idx] if rises else 0)
            fill, gcol = COLORS[c]
            sd.text((ox, oy), t, font=f, fill=(0, 0, 0, 255))
            if glow and c != "w":
                gd.text((ox, oy), t, font=f, fill=gcol + (255,))
            elif glow and WHITE_GLOW:
                gd.text((ox, oy), t, font=f, fill=(255, 255, 255, int(255 * WHITE_GLOW)))
            td.text((ox, oy), t, font=f, fill=fill + (255,))
            x += tw + space
    sh = shadow_l.filter(ImageFilter.GaussianBlur(shadow))
    sh = Image.alpha_composite(sh, sh)  # denser shadow
    layer.alpha_composite(sh)
    if glow:
        g = glow_l.filter(ImageFilter.GaussianBlur(GLOW_R))
        a = g.getchannel("A").point(lambda v: min(255, int(v * GLOW_A * (1.6 if STYLE == "v2" else 1))))
        g.putalpha(a)
        layer.alpha_composite(g)
    layer.alpha_composite(text_l)
    return len(lines)


def static_layer(hook_lines):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if STYLE == "v2":  # dark bottom so the subtitles pop
        grad = np.zeros((H, W, 4), np.uint8)
        ys = np.clip((np.arange(H) - H * 0.5) / (H * 0.5), 0, 1) ** 1.4
        grad[..., 3] = (ys * 170).astype(np.uint8)[:, None]
        img.alpha_composite(Image.fromarray(grad, "RGBA"))
    logo_layer(img)
    # hook title
    font = ImageFont.truetype(FONT, HOOK_SIZE)
    for i, line in enumerate(hook_lines):
        lh = int(HOOK_SIZE * (1.05 if STYLE == "v2" else 1.2))
        draw_words(img, parse_markup(line), font, W / 2, HOOK_Y + i * lh, lh, maxw=1040, shadow=8)
    return img


def logo_layer(img):
    """ASPIRE logo, top right, clearly visible"""
    logo = Image.open(LOGO).convert("RGBA")
    lw = 250
    logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    a = logo.getchannel("A").point(lambda v: min(255, int(v * 2.3)))  # source alpha is 40%
    logo.putalpha(a)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lx, ly = W - lw - 52, 58
    sh.paste((0, 0, 0, 255), (lx, ly), a)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    sh.putalpha(sh.getchannel("A").point(lambda v: int(v * 0.6)))
    img.alpha_composite(sh)
    img.alpha_composite(logo, (lx, ly))


def static_layer_v3(hook_lines):
    import v3text
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    logo_layer(img)
    # one size for all lines, shrunk so every line fits on one row
    size = HOOK_SIZE
    for line in hook_lines:
        ws = parse_markup(line)
        lw = sum(v3text.text_w(t, c, HOOK_SIZE) for t, c in ws) + v3text.font(HOOK_SIZE, False).getlength(" ") * (len(ws) - 1)
        size = min(size, int(HOOK_SIZE * 1000 / lw))
    for i, line in enumerate(hook_lines):
        v3text.draw_line(img, parse_markup(line), size, W / 2, HOOK_Y + i * int(size * 1.12))
    return img


# ---------------------------------------------------------------- captions
def build_chunks(words, max_words=4, max_chars=18):
    chunks, cur = [], []
    for i, (s, e, raw) in enumerate(words):
        brk = raw.endswith("/")
        raw = raw.rstrip("/")
        t, _, col = raw.partition("|")
        cur.append((s, e, t.upper(), col or "w"))
        nxt = words[i + 1] if i + 1 < len(words) else None
        chars = sum(len(w[2]) + 1 for w in cur)
        end_punct = t[-1:] in ".?!,"
        gap = nxt and nxt[0] - e > 0.45
        if brk or not nxt or end_punct or gap or len(cur) >= max_words or chars >= max_chars:
            chunks.append(cur)
            cur = []
    return chunks


def map_time(t, segs):
    """episode time -> clip time (None if outside the segments)"""
    acc = 0.0
    for s, e in segs:
        if s - 0.05 <= t <= e + 0.05:
            return acc + min(max(t - s, 0), e - s)
        acc += e - s
    return None


def clip_words(spec):
    segs = spec["segs"]
    words = []
    for s, e, t in spec["words"]:
        cs, ce = map_time(s, segs), map_time(e, segs)
        if cs is None:
            continue
        words.append((cs, ce if ce is not None else cs + 0.3, t))
    return words


def clip_notes(spec):
    segs = spec["segs"]
    notes = []
    for s, e, txt, col in spec.get("notes", []):
        cs = map_time(s, segs)
        if cs is None:
            continue
        # a note whose end falls in a cut-out gap stops at the end of its segment
        seg_end = next(map_time(se_, segs) for ss_, se_ in segs if ss_ - 0.05 <= s <= se_ + 0.05)
        ce = map_time(e, segs)
        notes.append((cs, ce if ce is not None else seg_end, txt, col))
    return notes


def caption_chunks(spec, dur):
    """v3/v4: chunks [(start, end, [(t0, text, col), ...])] in clip time, plus notes"""
    if STYLE in ("v4", "v5"):  # guide: max 6 words, ~18 characters a line, 1-2 lines
        chunks = build_chunks(clip_words(spec), max_words=6, max_chars=34)
    else:
        chunks = build_chunks(clip_words(spec), max_words=5, max_chars=24)
    out = []
    for i, ch in enumerate(chunks):
        start = ch[0][0]
        nxt = chunks[i + 1][0][0] if i + 1 < len(chunks) else dur
        end = min(nxt, ch[-1][1] + 0.6, dur)
        out.append((start, max(end, start + 0.2), [(w[0], w[2], w[3]) for w in ch]))
    return out, clip_notes(spec)


def caption_states(spec, dur):
    """list of (t0, t1, words_shown[(text,col)], newest_index, note)"""
    segs = spec["segs"]
    words = []
    for s, e, t in spec["words"]:
        cs, ce = map_time(s, segs), map_time(e, segs)
        if cs is None:
            continue
        words.append((cs, ce if ce is not None else cs + 0.3, t))
    chunks = build_chunks(words)
    events = []  # (time, chunk_idx, n_words)
    for ci, ch in enumerate(chunks):
        for k, w in enumerate(ch):
            events.append((w[0], ci, k + 1))
    states = []
    for i, (t, ci, n) in enumerate(events):
        ch = chunks[ci]
        if i + 1 < len(events):
            t_next = events[i + 1][0]
        else:
            t_next = dur
        if n == len(ch):  # chunk complete: hold until the next chunk or a short tail
            t_end = min(t_next, ch[-1][1] + 0.6)
        else:
            t_end = t_next
        states.append((t, max(t_end, t + 1 / FPS), [(w[2], w[3]) for w in ch[:n]], n - 1))
    notes = []
    for s, e, txt, col in spec.get("notes", []):
        cs = map_time(s, segs)
        if cs is None:
            continue
        # a note whose end falls in a cut-out gap stops at the end of its segment
        seg_end = next(map_time(se_, segs) for ss_, se_ in segs if ss_ - 0.05 <= s <= se_ + 0.05)
        ce = map_time(e, segs)
        notes.append((cs, ce if ce is not None else seg_end, txt, col))
    return states, notes


def render_overlay(spec, dur, tmp):
    """Writes PNG states + an ffconcat list (v4: an alpha video); returns the path."""
    if STYLE in ("v4", "v5"):
        import v4text
        return v4text.render_overlay(spec, dur, tmp, caption_chunks(spec, dur))
    if STYLE in ("v3", "v4", "v5"):
        import v3text
        return v3text.render_overlay(spec, dur, tmp, static_layer_v3(spec["hook"]), caption_chunks(spec, dur))
    base = static_layer(spec["hook"])
    font = ImageFont.truetype(FONT, CAP_SIZE)
    nfont = ImageFont.truetype(FONT_I, NOTE_SIZE)
    states, notes = caption_states(spec, dur)

    # timeline of (t0, t1, state_or_None) covering [0, dur]
    timeline, t = [], 0.0
    for st in states:
        if st[0] > t + 1e-3:
            timeline.append((t, st[0], None))
        timeline.append((max(st[0], t), st[1], st))
        t = st[1]
    if t < dur:
        timeline.append((t, dur, None))

    cache = {}
    entries = []

    def frame(st, pop, note):
        key = (id(st) if st else None, pop, note[2] if note else None)
        if key in cache:
            return cache[key]
        img = base.copy()
        if st:
            words, newest = st[2], st[3]
            rises = [0] * len(words)
            rises[newest] = pop
            draw_words(img, words, font, W / 2, CAP_Y, CAP_SIZE * 1.08, rises=rises)
        if note:
            ntxt = note[2].upper()
            draw_words(img, [(ntxt, note[3])], nfont, W / 2, CAP_Y - NOTE_SIZE - 26,
                       NOTE_SIZE, maxw=1000, shadow=8)
        p = os.path.join(tmp, f"o{len(cache):05d}.png")
        img.save(p, compress_level=1)
        cache[key] = p
        return p

    def note_at(t):
        for n in notes:
            if n[0] <= t < n[1]:
                return n
        return None

    pops = [16, 7, 0]  # px: newest word rises into place over 3 frames
    for t0, t1, st in timeline:
        # split on note boundaries
        cuts = sorted({t0, t1} | {x for n in notes for x in n[:2] if t0 < x < t1})
        for a, b in zip(cuts, cuts[1:]):
            note = note_at((a + b) / 2)
            if st and a == t0:
                for i, pscale in enumerate(pops):
                    fa = a + i / FPS
                    if fa >= b:
                        break
                    fb = b if pscale == 0 else min(b, a + (i + 1) / FPS)
                    entries.append((frame(st, pscale, note), fb - fa))
                    if pscale == 0:
                        break
            else:
                entries.append((frame(st, 0, note), b - a))

    lst = os.path.join(tmp, "overlay.ffconcat")
    with open(lst, "w") as f:
        f.write("ffconcat version 1.0\n")
        for p, d in entries:
            if d > 1e-4:
                f.write(f"file '{p}'\nduration {d:.4f}\n")
        f.write(f"file '{entries[-1][0]}'\n")
    return lst


# ---------------------------------------------------------------- framing
def probe(path):
    out = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "json", path]))
    return out["streams"][0]["width"], out["streams"][0]["height"]


def refine_cut(src, t0, span, sw, sh, fps=24000 / 1001):
    """exact time of a camera cut known to lie in (t0, t0+span]: the frame with the biggest change.
    Returns a time a quarter frame before that frame starts: an input seeked (-ss) there starts on
    that frame (ffmpeg keeps frames at or after the seek point), and the shot before ends just before it."""
    import re
    aw, ah = 128, round(sh * 128 / sw)
    a = round(t0 - 1 / fps, 3)
    p = subprocess.run([  # pts relative to the seek point = the same grid the shot inputs (-ss) use
        "ffmpeg", "-hide_banner", "-ss", f"{a:.3f}", "-t", f"{span + 2.5 / fps:.3f}",
        "-i", src, "-vf", f"scale={aw}:{ah},showinfo", "-f", "rawvideo", "-pix_fmt", "gray", "-"],
        capture_output=True, check=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, ah, aw).astype(np.float32)
    pts = [float(x) for x in re.findall(rb"pts_time:([0-9.]+)", p.stderr)]
    if len(fr) < 2 or len(pts) != len(fr):
        return t0 + span
    k = int(np.argmax(np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2)))) + 1  # first frame of the new shot
    return a + pts[k] - 0.25 / fps


def analyse_shots(src, s, e, sw, sh):
    """Find camera cuts in [s,e] and the face x-centre (0..1) of each shot."""
    import cv2
    step = 0.1
    aw = 640
    ah = round(sh * aw / sw)
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-ss", f"{s:.3f}", "-i", src, "-t", f"{e - s:.3f}",
        "-vf", f"fps={1 / step},scale={aw}:{ah}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
    frames = np.frombuffer(raw, np.uint8).reshape(-1, ah, aw, 3)
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    prof = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
    cuts, prev = [0], None
    faces = []
    for i, fr in enumerate(frames):
        small = cv2.resize(fr, (64, 36)).astype(np.float32)
        if prev is not None and np.mean(np.abs(small - prev)) > 22:
            cuts.append(i)
        prev = small
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
        det = list(casc.detectMultiScale(g, 1.1, 5, minSize=(40, 40)))
        if not det:
            det = list(prof.detectMultiScale(g, 1.1, 5, minSize=(40, 40)))
            det += [(aw - x - w, y, w, h) for x, y, w, h in prof.detectMultiScale(cv2.flip(g, 1), 1.1, 5, minSize=(40, 40))]
        if det:
            x, y, w, h = max(det, key=lambda r: r[2] * r[3])
            faces.append(((x + w / 2) / aw, (y + h / 2) / ah, w / aw))
        else:
            faces.append(None)
    cuts.append(len(frames))
    times = [s] + [refine_cut(src, s + (c - 1) * step, step, sw, sh) for c in cuts[1:-1]] + [e]
    shots = []
    for (a, b), ta, tb in zip(zip(cuts, cuts[1:]), times, times[1:]):
        fs = [f for f in faces[a:b] if f]
        cx = float(np.median([f[0] for f in fs])) if fs else None
        cy = float(np.median([f[1] for f in fs])) if fs else None
        shots.append([ta, tb, cx, cy])
    shots[-1][1] = e
    # fill shots with no face from neighbours
    for i, sh_ in enumerate(shots):
        if sh_[2] is None:
            nb = [x for x in shots if x[2] is not None]
            sh_[2], sh_[3] = (nb[0][2], nb[0][3]) if nb else (0.5, 0.4)
    # merge tiny shots (detector flicker)
    merged = []
    for sh_ in shots:
        if merged and sh_[1] - sh_[0] < (0.12 if STYLE in ("v3", "v4", "v5") else 0.35):  # v3: cuts are frame-exact
            merged[-1][1] = sh_[1]
        else:
            merged.append(sh_)
    return merged


SRC_FPS = 24000 / 1001
TAIL, END_FADE = 0.6, 0.8  # v3 ending


def whip_chain(whips, starts, punch="0"):
    """v3 transition on the joined timeline: at each cut in `whips` the new shot drops in from
    above (eased over 0.2 s, zoomed in a bit) with a vertical motion blur that clears in 4 frames;
    every shot also gets a slow push-in from its own start."""
    fr = 1 / FPS
    whips = [round(c * FPS) * fr for c in whips]  # the output frame where the new shot first shows
    ease = "+".join(f"between(t,{c - 0.3 * fr:.4f},{c + 0.2:.4f})*pow(max(0,1-(t-{c:.4f})/0.2),2)"
                    for c in whips) or "0"
    bounds = starts + [1e9]
    push = "+".join(f"between(t,{a:.4f},{b:.4f})*min(t-{a:.4f},5)" for a, b in zip(bounds, bounds[1:])) or "0"
    z = f"(1.0+0.10*({ease})+0.005*({push})+({punch}))"  # v5: + zoom punches (fx.py)
    k = OW / W
    chain = (f"scale=w='trunc({OW}*{z}/2)*2':h='trunc({OH}*{z}/2)*2':eval=frame:flags=bicubic,"
             f"crop={OW}:{OH}:x='(in_w-out_w)/2':y='(in_h-out_h)/2*(1-0.95*({ease}))'")
    for sig, a_, b_ in ((26, -0.4, 0.4), (11, 0.6, 2.4), (4, 2.6, 3.4)):  # by frame after the cut
        en = "+".join(f"between(t,{c + a_ * fr:.4f},{c + b_ * fr:.4f})" for c in whips)
        if en:
            chain += f",gblur=sigma={0.5 * k:g}:sigmaV={sig * k:g}:enable='{en}'"
    return chain + ",setsar=1"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    ap.add_argument("--zoom", type=float, default=None,
                    help="crop tighter than full height (default 1.22; v3: 1.03, a light crop)")
    ap.add_argument("--sat", type=float, default=0.86, help="saturation (1 = source; reference edits are boosted)")
    ap.add_argument("--preview", action="store_true", help="fast low-quality encode")
    a = ap.parse_args()

    spec = json.load(open(a.spec))
    apply_style(spec.get("style", "v1"))
    src = spec["source"]
    if not os.path.isabs(src):
        src = os.path.join(ROOT, src)
    segs = spec["segs"]
    talk = sum(e - s for s, e in segs)
    # v3 ends softly: the picture runs on TAIL s past the last word and fades out, the sound stops
    tail = TAIL if STYLE in ("v3", "v4", "v5") else 0.0
    if STYLE == "v5":  # clear ending: hold the last frame 1.3 s while it fades to black
        tail = 1.3
    dur = talk + tail
    if a.zoom is None:
        a.zoom = 1.03 if STYLE in ("v3", "v4", "v5") else 1.22
    sw, sh = probe(src)
    global OW, OH
    fxo = None
    if STYLE == "v5":  # v4 edit + fx add-ons, rendered in 4K
        import fx
        OW, OH = 2160, 3840
        fxo = spec["_fx"] = fx.FX(spec, dur, map_time, src)
    overrides = {float(k): v for k, v in spec.get("crop", {}).items()}

    ch = round(sh / a.zoom / 2) * 2
    cw = round(ch * 9 / 16 / 2) * 2

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        # One input per shot / audio segment (seeked with -ss/-t): avoids buffering
        # a whole 4K stream for many trim branches, which runs out of memory.
        inputs, parts, vl, al = [], [], "", ""
        n = 0
        whips, shot_starts, vt = [], [], 0.0  # v3: cut times on the joined timeline
        for si, (s, e) in enumerate(segs):
            last = si == len(segs) - 1
            ve = e + (tail if last and STYLE != "v5" else 0)  # picture runs into the tail (v5: freeze)
            shots = analyse_shots(src, s, ve, sw, sh)
            # a crop override that falls inside a shot (not at its start) reframes there: split the shot
            split = []
            for ss, se, cx, cy in shots:
                ks = sorted(k for k in overrides if ss + 0.3 < k < se - 0.3) if STYLE in ("v3", "v4", "v5") else []
                for a_, b_ in zip([ss] + ks, ks + [se]):
                    split.append([a_, b_, cx, cy])
            shots = split
            lead = 0.0  # v5: a sliver of another camera at the very start is replaced by a held first frame
            if STYLE == "v5" and si == 0 and len(shots) > 1 and shots[0][1] - shots[0][0] < 0.3:
                lead = shots[0][1] - shots[0][0]
                shots = shots[1:]
            for ss, se, cx, cy in shots:
                for k, v in overrides.items():
                    if ss - 0.2 <= k < se:
                        cx = v
                x = int(min(max(cx * sw - cw / 2, 0), sw - cw))
                y = int(min(max(cy * sh - ch * 0.38, 0), sh - ch))
                print(f"  shot {ss:8.2f}-{se:8.2f}  face x={cx:.2f}", file=sys.stderr)
                inputs += ["-ss", f"{ss:.3f}", "-t", f"{se - ss:.3f}", "-i", src]
                k = len(inputs) // 6 - 1
                if STYLE == "v2":
                    # our transition: zoom punch + quick shake on every cut, then a slow push-in
                    z = "(1+0.16*max(0,1-t/0.22)+0.012*min(t,4))"
                    sk = "max(0,1-t/0.22)"
                    parts.append(f"[{k}:v]setpts=PTS-STARTPTS,crop={cw}:{ch}:{x}:{y},fps={FPS},"
                                 f"scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame:flags=bicubic,"
                                 f"crop={W}:{H}:x='(in_w-out_w)/2+22*sin(t*75)*{sk}':y='(in_h-out_h)/2+12*cos(t*60)*{sk}',"
                                 f"setsar=1[v{n}]")
                elif STYLE in ("v3", "v4", "v5"):
                    # exact source frames, no per-shot fps: the transition runs on the joined
                    # timeline (see below), so it lands on the cut frame
                    # input pts stay relative to the seek point (no STARTPTS shift), so the
                    # joined video keeps the same timing as the audio segments
                    if n > 0 and se - ss >= 0.5:  # no whip into a tiny shot
                        whips.append(vt + 0.25 / SRC_FPS)
                    shot_starts.append(vt)
                    pad = lead if n == 0 else 0.0
                    vt += se - ss + pad
                    if fxo is not None and n == 0:  # outline cutout follows the opening shot
                        fxo.setup_cutout(src, ss, x, y, cw, ch, FPS, W, H, pad, se - ss + pad)
                    hold = f",tpad=start_duration={pad:.4f}:start_mode=clone" if pad else ""
                    if STYLE == "v5" and last and (ss, se) == tuple(shots[-1][:2]):
                        hold += f",tpad=stop_duration={tail:.4f}:stop_mode=clone"
                    parts.append(f"[{k}:v]trim=end={se - ss:.4f},"
                                 f"crop={cw}:{ch}:{x}:{y},scale={OW}:{OH}:flags=lanczos,setsar=1{hold}[v{n}]")
                else:
                    parts.append(f"[{k}:v]setpts=PTS-STARTPTS,crop={cw}:{ch}:{x}:{y},"
                                 f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[v{n}]")
                vl += f"[v{n}]"
                n += 1
            inputs += ["-ss", f"{s:.3f}", "-t", f"{e - s:.3f}", "-i", src]
            k = len(inputs) // 6 - 1
            parts.append(f"[{k}:a]asetpts=PTS-STARTPTS[a{si}]")
            al += f"[a{si}]"
        ov = len(inputs) // 6
        parts.append(f"{vl}concat=n={n}:v=1:a=0[cv]")
        parts.append(f"{al}concat=n={len(segs)}:v=0:a=1[ca]")
        fo = max(dur - 0.25, 0)
        if STYLE == "v2":  # static grain (moving grain bloats files)
            look = (f"eq=saturation={a.sat}:contrast=1.07:gamma=1.0,vignette=angle=PI/4.2,"
                    "unsharp=5:5:0.35,noise=alls=5")
        elif STYLE in ("v3", "v4", "v5"):  # soft, slightly cool, gentle top/bottom darkening
            look = (f"eq=saturation={a.sat}:contrast=1.05:gamma=0.98,"
                    "colorbalance=bs=0.03:rh=-0.015,vignette=angle=PI/5,unsharp=5:5:0.3")
        else:
            look = f"eq=saturation={a.sat}:contrast=1.03:gamma=1.04,unsharp=5:5:0.35"
        if STYLE in ("v3", "v4", "v5"):
            punch = fxo.punch_expr() if fxo is not None else "0"
            parts.append(f"[cv]fps={FPS}:start_time=0,{whip_chain(whips, shot_starts, punch)}[cv3]")
            parts.append(f"[cv3]{look},fade=t=in:st=0:d=0.15[g]")
            ovl = f"[{ov}:v]"
            if OW != W:  # overlay drawn at 1080x1920: premultiply, scale up, composite premultiplied
                parts.append(f"{ovl}format=rgba,premultiply=inplace=1,scale={OW}:{OH}:flags=bicubic[ovs]")
                ovl, mode = "[ovs]", ":alpha=premultiplied"
            else:
                mode = ""
            # whole frame (subtitles and logo too) fades to black over the last END_FADE s
            parts.append(f"[g]{ovl}overlay=0:0:eof_action=repeat{mode},"
                         f"fade=t=out:st={dur - (1.1 if fxo else END_FADE):.3f}:d={1.1 if fxo else END_FADE},format=yuv420p[v]")
            aout = 0.25 if fxo is not None else 0.12  # v5: softer sound tail
            speech = (f"[ca]afade=t=in:st=0:d=0.08,afade=t=out:st={talk - aout:.3f}:d={aout},"
                      f"apad=whole_dur={dur:.3f},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000")
            if fxo is not None:  # speech normalised first, SFX laid under it at fixed levels
                parts.append(speech + "[sp]")
                parts.append(f"[{ov + 1}:a]aresample=48000,aformat=channel_layouts=mono[sx]")
                parts.append("[sp]aformat=channel_layouts=mono[spm];[spm][sx]amix=inputs=2:normalize=0:duration=first,"
                             "alimiter=limit=0.84:level=false[a]")
            else:
                parts.append(speech + "[a]")
        else:
            parts.append(f"[cv]{look},fade=t=in:st=0:d=0.15[g]")
            parts.append(f"[g][{ov}:v]overlay=0:0:eof_action=repeat,format=yuv420p[v]")
            parts.append(f"[ca]afade=t=in:st=0:d=0.08,afade=t=out:st={fo:.2f}:d=0.25,"
                         "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")

        lst = render_overlay(spec, dur, tmp)
        filt = ";".join(parts)
        cmd = ["ffmpeg", "-y", "-v", "error", "-stats"] + inputs
        cmd += ["-i", lst] if lst.endswith(".mov") else ["-f", "concat", "-safe", "0", "-i", lst]
        if fxo is not None:
            cmd += ["-i", fxo.sfx_wav(dur, os.path.join(tmp, "sfx.wav"))]
        cmd += ["-filter_complex", filt, "-map", "[v]", "-map", "[a]"]
        if a.preview:
            cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "26"]
        else:
            big = OW > 1080  # 4K: medium preset keeps a set of renders inside the hour
            cmd += ["-c:v", "libx264", "-preset", "medium" if big else "slow", "-crf", "18", "-profile:v", "high",
                    "-maxrate", "45M" if big else "16M", "-bufsize", "90M" if big else "32M"]
        cmd += ["-c:a", "aac", "-b:a", "192k", "-r", str(FPS), "-t", f"{dur:.3f}",
                "-movflags", "+faststart", a.out]
        subprocess.run(cmd, check=True)
    print(f"wrote {a.out} ({dur:.1f}s)")


if __name__ == "__main__":
    sys.modules.setdefault("make_short", sys.modules[__name__])  # v3text reads the live style settings
    sys.exit(main())
