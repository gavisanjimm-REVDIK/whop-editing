#!/usr/bin/env python3
"""Render a Popdarts Christmas-CTA short in the reference style.

Layout (1080x1920, white canvas, like the reference video):
  - title line on top: black bold text, key words in red, emoji
  - 3:4 gameplay box in the middle (1080x1440)
  - word-pop captions in the lower part of the box
  - "GET POPDARTS FOR CHRISTMAS 🎁" under the box (POPDARTS red, CHRISTMAS green)
  - a small extra Christmas CTA in the bottom-left corner of the box

Suspense tools (per segment in clips.py): cold-open payoff, tape rewind, push-in zoom,
slow motion with pitched-down audio, freeze frame + white flash + shake on impact,
vignette during the build-up, and synthesized SFX (heartbeat, riser, boom, whoosh).
The SFX are generated here from sine waves and noise: no AI voice, no third-party audio.

Usage:
  python3 popdarts/make_short.py --clip one_throw --out out/popdarts/01_one_throw.mp4
  python3 popdarts/make_short.py --list
"""
import argparse
import math
import os
import subprocess
import sys
import tempfile
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from clips import CLIPS, SOURCES  # noqa: E402

W, H = 1080, 1920
BOX_Y, BOX_W, BOX_H = 240, 1080, 1440
# Safe zone for Shorts/Reels/TikTok on 1080x1920: top ~260 px = tabs/search, bottom ~480 px =
# caption/username/music, right ~140 px = like/comment/share buttons. All full-layout text stays inside.
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 60, 940, 270, 1440
SAFE_CX, SAFE_W = (SAFE_X0 + SAFE_X1) // 2, SAFE_X1 - SAFE_X0
HEAD_Y, SUB_Y, HOOK_Y, MID_Y = 315, 395, 530, 1300   # main CTA, small CTA, hook, mid words
FPS = 30
SR = 48000

FONTS = os.path.join(ROOT, "assets", "fonts")
F_BLACK = os.path.join(FONTS, "Montserrat-Black.otf")
F_XBOLD = os.path.join(FONTS, "Montserrat-ExtraBold.otf")
F_BOLD = os.path.join(FONTS, "Montserrat-Bold.otf")
F_COND = os.path.join(FONTS, "BebasNeue-Bold.otf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
F_VCR = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"  # has ◀ ▶

BLACK = (17, 17, 17)
RED = (226, 27, 35)
GREEN = (38, 178, 52)
WHITE = (255, 255, 255)
YELLOW = (255, 230, 0)
LIME = (120, 255, 60)
BLUE = (60, 140, 255)
ORANGE = (255, 140, 30)
PURPLE = (190, 110, 255)
XRED = (255, 45, 45)
COLORS = {"black": BLACK, "red": RED, "green": GREEN, "white": WHITE,
          "yellow": YELLOW, "lime": LIME, "blue": BLUE, "orange": ORANGE, "purple": PURPLE, "xred": XRED}


# ---------------------------------------------------------------- text helpers
def is_emoji(ch):
    o = ord(ch)
    return o >= 0x1F000 or 0x2600 <= o <= 0x27BF or 0x23E9 <= o <= 0x23FA or o in (0x2B50, 0x2705)


_emoji_cache = {}


def emoji_img(ch, height):
    key = (ch, height)
    if key not in _emoji_cache:
        f = ImageFont.truetype(EMOJI, 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
        im = im.crop(im.getbbox())
        w = round(im.width * height / im.height)
        _emoji_cache[key] = im.resize((w, height), Image.LANCZOS)
    return _emoji_cache[key]


def render_rich(runs, size, font=F_BLACK, stroke=0, stroke_fill=BLACK, emoji_scale=1.0):
    """runs: list of (text, color). Returns a tight RGBA image of one line."""
    f = ImageFont.truetype(font, size)
    asc, desc = f.getmetrics()
    eh = round(size * 0.95 * emoji_scale)
    pieces = []  # (kind, text, color)
    for text, color in runs:
        color = COLORS.get(color, color)
        buf = ""
        for ch in text:
            if ch == "️":
                continue
            if is_emoji(ch):
                if buf:
                    pieces.append(("t", buf, color))
                    buf = ""
                pieces.append(("e", ch, None))
            else:
                buf += ch
        if buf:
            pieces.append(("t", buf, color))
    gap = round(size * 0.06)
    widths = []
    for kind, text, _ in pieces:
        widths.append(f.getlength(text) if kind == "t" else emoji_img(text, eh).width + gap)
    tw = math.ceil(sum(widths)) + 2 * stroke + 4
    th = asc + desc + 2 * stroke
    im = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = stroke + 2
    cap_mid = stroke + asc - round(size * 0.36)  # vertical centre of capitals
    for (kind, text, color), w in zip(pieces, widths):
        if kind == "t":
            d.text((x, stroke), text, font=f, fill=color,
                   stroke_width=stroke, stroke_fill=stroke_fill)
        else:
            e = emoji_img(text, eh)
            im.alpha_composite(e, (round(x + gap / 2), round(cap_mid - e.height / 2)))
        x += w
    return im.crop(im.getbbox())


def pill(text, size, bg, fg, pad=(26, 12), radius=None, font=F_XBOLD):
    t = render_rich([(text, fg)], size, font=font)
    w, h = t.width + 2 * pad[0], t.height + 2 * pad[1]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius or h // 4, fill=bg)
    im.alpha_composite(t, (pad[0], pad[1]))
    return im


def fit_width(im, maxw):
    if im.width <= maxw:
        return im
    return im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)


# ---------------------------------------------------------------- base layers
def build_base(clip):
    base = Image.new("RGB", (W, H), WHITE)
    title = fit_width(render_rich(clip["title"], 52, font=F_BOLD), W - 60)
    base.paste(title, ((W - title.width) // 2, 191 - title.height // 2), title)
    cta = fit_width(render_rich([("GET ", "black"), ("POPDARTS", "red"), (" FOR ", "black"),
                                 ("CHRISTMAS", "green"), (" 🎁", "black")], 58, font=F_XBOLD), W - 60)
    base.paste(cta, ((W - cta.width) // 2, 1742 - cta.height // 2), cta)
    return np.array(base)


def corner_cta(text):
    return pill(text, 27, (0, 0, 0, 165), WHITE, pad=(18, 10))


# ---------------------------------------------------------------- media io
def probe_duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", path])
    return float(out)


def load_audio(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR),
                                   "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def read_frames(path, t0, t1, slow=None):
    """Decode [t0,t1) at 30 fps as RGB arrays. slow=0.35 gives motion-interpolated slow motion."""
    vf = "fps=30"
    if slow and SOURCES_FPS.get(path, 30) * slow >= 29.5:  # high-fps source: real frames, no interpolation
        vf = f"setpts=PTS/{slow},fps=30"
    elif slow:
        vf = (f"setpts=PTS/{slow},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:"
              f"me_mode=bidir:vsbmc=1")
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", path,
           "-an", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    sw, sh = SOURCES_SIZE[path]
    n = sw * sh * 3
    frames = []
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        frames.append(np.frombuffer(b, np.uint8).reshape(sh, sw, 3))
    p.wait()
    return frames


SOURCES_SIZE = {}
SOURCES_FPS = {}


def probe_fps(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                   "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", path])
    a, b = out.decode().strip().split("/")
    return float(a) / float(b)


def probe_size(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                   "-show_entries", "stream=width,height", "-of", "csv=p=0", path])
    w, h = out.decode().strip().split(",")
    return int(w), int(h)


# ---------------------------------------------------------------- segment logic
def seg_frames(seg):
    """Number of output frames for a segment."""
    if seg.get("freeze"):
        return round(seg["freeze"] * FPS)
    dur = (seg["out"] - seg["in"]) / seg.get("speed", 1.0)
    return max(1, round(dur * FPS))


def source_frames(seg, path):
    n = seg_frames(seg)
    if seg.get("freeze"):
        fr = read_frames(path, seg["at"], seg["at"] + 0.1)[:1]
        return fr * n
    sp = seg.get("speed", 1.0)
    if sp < 1:
        fr = read_frames(path, seg["in"], seg["out"], slow=sp)
    else:
        raw = read_frames(path, seg["in"], seg["out"])
        if seg.get("reverse"):
            raw = raw[::-1]
        fr = [raw[min(len(raw) - 1, round(i * sp))] for i in range(n)]
    if not fr:
        raise RuntimeError(f"no frames for {seg}")
    while len(fr) < n:
        fr.append(fr[-1])
    return fr[:n]


def ease(t, kind="inout"):
    t = min(max(t, 0.0), 1.0)
    if kind == "out":
        return 1 - (1 - t) ** 3
    if kind == "in":
        return t ** 2
    if kind == "lin":
        return t
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


_vig = None


def vignette_mask():
    global _vig
    if _vig is None:
        y, x = np.mgrid[0:BOX_H, 0:BOX_W].astype(np.float32)
        d = np.sqrt(((x - BOX_W / 2) / (BOX_W / 2)) ** 2 + ((y - BOX_H / 2) / (BOX_H / 2)) ** 2)
        _vig = np.clip((d - 0.55) / 0.75, 0, 1)[..., None] ** 1.5
    return _vig


def render_box(src, seg, i, n):
    t = i / max(n - 1, 1)
    sec = i / FPS
    z0, z1 = seg.get("zoom", (1.0, 1.0)) if isinstance(seg.get("zoom"), (tuple, list)) else (seg.get("zoom", 1.0),) * 2
    c0, c1 = seg.get("center", ((540, 1080), (540, 1080)))
    if isinstance(c0, (int, float)):
        c0 = c1 = seg["center"]
    k = ease(t, seg.get("ease", "inout"))
    z = lerp(z0, z1, k)
    cx, cy = lerp(c0[0], c1[0], k), lerp(c0[1], c1[1], k)
    sh = seg.get("shake")
    if sh:
        amp, decay = sh
        a = amp * math.exp(-decay * sec)
        cx += a * math.sin(2 * math.pi * 13 * sec) / z
        cy += a * math.cos(2 * math.pi * 11 * sec + 1.3) / z
    bb = seg.get("blurband")
    if bb:  # smear + darken source rows (hides the reels' burned-in hook text)
        a_, b_ = bb
        src = src.copy()
        lo = max(0, a_ - 40)
        bl = cv2.GaussianBlur(src[lo:b_ + 40], (0, 0), 28)
        src[a_:b_] = (bl[a_ - lo:b_ - lo] * 0.5).astype(np.uint8)
    sh_h, sw_w = src.shape[:2]
    cw, ch = BOX_W / z, BOX_H / z
    ymin = seg.get("ymin", 0)
    cx = min(max(cx, cw / 2), sw_w - cw / 2)
    cy = min(max(cy, ymin + ch / 2), sh_h - ch / 2)
    drop = seg.get("drop", 0)  # push the picture down by `drop` output px; black band behind the CTAs
    if drop and ymin:  # keep rows above ymin (burned-in reel text) out of the band
        src = src.copy()
        src[:int(ymin)] = 0
    x0, y0 = cx - cw / 2, cy - ch / 2 - drop / z
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    box = cv2.warpAffine(src, M, (BOX_W, BOX_H), flags=cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_CONSTANT if drop else cv2.BORDER_REPLICATE, borderValue=(0, 0, 0))
    box = box.astype(np.float32)
    fx = seg.get("fx", [])
    if "vhs" in fx:
        box = vhs(box, sec)
    if "desat" in fx:
        g = box.mean(axis=2, keepdims=True)
        box = g * 0.75 + box * 0.25
        box = box * np.float32([0.92, 0.98, 1.1])
        box[::4] *= 0.82  # scanlines for the tape-rewind look
    if "dim" in fx:  # tension freeze: half colour, darker
        g = box.mean(axis=2, keepdims=True)
        box = (g * 0.55 + box * 0.45) * 0.8
    v = seg.get("vignette")
    if v:
        s = lerp(v[0], v[1], t)
        box *= 1 - vignette_mask() * s
    fl = seg.get("flash")
    if fl:
        a = fl * math.exp(-sec / 0.10)
        box = box * (1 - a) + 255 * a
    cf = seg.get("camflash")
    if cf:  # camera flash: double strobe that over-exposes the frame
        a = math.exp(-sec / 0.05)
        if sec >= 0.11:
            a += 0.7 * math.exp(-(sec - 0.11) / 0.07)
        a *= cf
        box = box * (1 + 1.6 * a) + 255 * 0.75 * a
    return np.clip(box, 0, 255).astype(np.uint8), (z, x0, y0)


_rng = np.random.default_rng(3)


def vhs(box, sec):
    """Grey tape-rewind look: B&W, scanlines, grain, row jitter and a rolling tracking band."""
    g = box.mean(axis=2)
    g = (g - 128) * 1.15 + 128
    h = g.shape[0]
    # horizontal jitter in bands of rows
    for y in range(0, h, 24):
        g[y:y + 24] = np.roll(g[y:y + 24], int(_rng.integers(-6, 7)), axis=1)
    # rolling tracking band (bright, noisy, smeared)
    band_y = int((sec * 900) % (h + 200)) - 100
    b0, b1 = max(0, band_y), min(h, band_y + 70)
    if b1 > b0:
        g[b0:b1] = np.roll(g[b0:b1], 40, axis=1) * 0.6 + 110 + _rng.normal(0, 40, (b1 - b0, g.shape[1]))
    thin = int((sec * 1700 + 400) % h)
    g[thin:thin + 6] += 70
    g += _rng.normal(0, 14, g.shape)
    g[::3] *= 0.78
    return np.repeat(g[..., None], 3, axis=2)


# ---------------------------------------------------------------- overlays
def pop_scale(dt):
    """Scale for a caption that appeared dt seconds ago (overshoot pop)."""
    if dt >= 0.16:
        return 1.0
    x = dt / 0.16
    return 0.55 + 0.45 * (1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2) if x < 1 else 1.0


def make_overlay(ov):
    kind = ov.get("kind", "cap")
    if kind == "cap":
        im = render_rich(ov["runs"], ov.get("size", 96), font=F_BLACK, stroke=ov.get("stroke", 7))
        return fit_width(im, W - 80), ov.get("pos", (540, BOX_Y + 1250))
    if kind == "pill":
        bg = COLORS.get(ov.get("bg", "yellow"), ov.get("bg"))
        fg = COLORS.get(ov.get("fg", "black"), ov.get("fg"))
        return pill(ov["text"], ov.get("size", 44), bg, fg), ov.get("pos", (540, BOX_Y + 70))
    if kind == "icon":
        im = render_rich(ov["runs"], ov.get("size", 150), font=F_BLACK, stroke=6)
        return im, ov.get("pos", (540, BOX_Y + BOX_H // 2))
    if kind == "narr":
        im = narration(ov["text"], ov.get("hl", ()), ov.get("size", 44))
        return im, ov.get("pos", (540, BOX_Y + 1215))
    if kind == "osd":  # VCR on-screen display, top-left of the box
        im = render_rich([(ov["text"], "white")], ov.get("size", 58), font=F_VCR, stroke=4)
        return im, (40 + im.width / 2, BOX_Y + 60 + im.height / 2)
    if kind in ("ring", "alert"):
        return None, None
    if kind == "hook":  # 2-line hook, colored key words
        lines = [render_rich(ln, ov.get("size", 70), font=F_BLACK, stroke=6) for ln in ov["lines"]]
        lines = [fit_width(l, W - 70) for l in lines]
        gap = 8
        im = Image.new("RGBA", (max(l.width for l in lines), sum(l.height for l in lines) + gap * (len(lines) - 1)))
        y = 0
        for l in lines:
            im.alpha_composite(l, ((im.width - l.width) // 2, y))
            y += l.height + gap
        return fit_width(im, SAFE_W), ov.get("pos", (SAFE_CX, HOOK_Y))
    if kind == "mid":  # context word(s) on the table, like a spoken aside
        im = render_rich(ov["runs"], ov.get("size", 64), font=F_BLACK, stroke=6)
        return fit_width(im, SAFE_W), ov.get("pos", (SAFE_CX, MID_Y))
    if kind == "tag":  # small label pinned to a point in the footage
        im = render_rich(ov["runs"], ov.get("size", 44), font=F_BLACK, stroke=5)
        return im, None
    raise ValueError(kind)


def narration(text, hl=(), size=44, maxw=900):
    """Story line in a white box with soft shadow (reads like voice-over subtitles)."""
    words = text.split()
    f = ImageFont.truetype(F_XBOLD, size)

    def wrap(limit):
        out, cur = [], []
        for w_ in words:
            if cur and f.getlength(" ".join(cur + [w_])) > limit:
                out.append(cur)
                cur = [w_]
            else:
                cur.append(w_)
        out.append(cur)
        return out

    lines = wrap(maxw)
    if len(lines) > 1:  # balance the lines so no word is left alone
        limit = f.getlength(text) / len(lines)
        while len(wrap(limit)) > len(lines):
            limit += 10
        lines = wrap(limit)
    hl = {h.strip(".,!?…:").lower() for h in hl}
    ims = []
    for ln in lines:
        runs = []
        for k, w_ in enumerate(ln):
            col = "red" if w_.strip(".,!?…:").lower() in hl else "black"
            runs.append((w_ + (" " if k < len(ln) - 1 else ""), col))
        ims.append(render_rich(runs, size, font=F_XBOLD))
    lh = round(size * 1.28)
    tw = max(i.width for i in ims)
    pad_x, pad_y = 30, 20
    bw, bh = tw + 2 * pad_x, lh * len(ims) + 2 * pad_y - (lh - ims[-1].height)
    out = Image.new("RGBA", (bw + 16, bh + 16), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((8, 12, bw + 8, bh + 12), radius=22, fill=(0, 0, 0, 110))
    from PIL import ImageFilter
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(out).rounded_rectangle((8, 6, bw + 8, bh + 6), radius=22, fill=(255, 255, 255, 250))
    y = 6 + pad_y
    for im in ims:
        out.alpha_composite(im, (8 + (bw - im.width) // 2, y))
        y += lh
    return out


def draw_ring(img, ov, tr, dt):
    """Pulsing ring (and optional label) around a point given in source pixels."""
    z, x0, y0 = tr
    sx, sy = ov["at"]
    cx, cy = (sx - x0) * z, (sy - y0) * z + BOX_Y
    r = ov.get("r", 70) * z * (1 + 0.06 * math.sin(dt * 2 * math.pi * 2.2))
    grow = min(1.0, dt / 0.18)
    r *= 0.6 + 0.4 * grow
    d = ImageDraw.Draw(img)
    col = COLORS.get(ov.get("color", "red"), ov.get("color"))
    for wdt, c in ((14, (0, 0, 0, 90)), (9, col + (255,))):
        d.ellipse((cx - r, cy - r * 0.75, cx + r, cy + r * 0.75), outline=c, width=wdt)
    if ov.get("label"):
        lab = ov.setdefault("_lab", render_rich([(ov["label"], "white")], 44, font=F_BLACK, stroke=6))
        side = ov.get("side", 1)
        lx = cx + side * (r + 30 + lab.width / 2)
        paste_center(img, lab, (lx, cy))


def src_to_canvas(pt, tr):
    z, x0, y0 = tr
    return (pt[0] - x0) * z, (pt[1] - y0) * z + BOX_Y


def draw_alert(img, ov, tr, dt):
    """Red circle with a '!' above it, pinned to a source point (reaction call-out)."""
    cx, cy = src_to_canvas(ov["at"], tr)
    r = ov.get("r", 60) * tr[0] * (1 + 0.05 * math.sin(dt * 2 * math.pi * 2.5))
    r *= 0.5 + 0.5 * min(1.0, dt / 0.15)
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(0, 0, 0, 110), width=11)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=XRED + (255,), width=7)
    ex = ov.setdefault("_ex", render_rich([("!", "xred")], 70, font=F_BLACK, stroke=5, stroke_fill=WHITE))
    bob = 6 * math.sin(dt * 2 * math.pi * 2.5)
    paste_center(img, ex, (cx, cy - r - ex.height / 2 - 6 + bob), pop_scale(dt))


# ---------------------------------------------------------------- face-aware text placement
_face_det = None
FACE_MODEL = os.path.join(HERE, "models", "blaze_face_short_range.tflite")
FACE_MIN = 40       # px on the canvas; smaller = far-away crowd, fine to sit behind text


def face_boxes(canvas):
    """Faces on a 1080x1920 canvas as (x0, y0, x1, y1). Tiled so far/small faces are found too."""
    global _face_det
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions, vision
    if _face_det is None:
        _face_det = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(
            base_options=BaseOptions(model_asset_path=FACE_MODEL), min_detection_confidence=0.72))
    out = []
    tiles = [(0, 0, W, H)] + [(x, y, x + 540, y + 640) for x in (0, 270, 540) for y in range(0, H - 639, 320)]
    for x0, y0, x1, y1 in tiles:
        sub = np.ascontiguousarray(canvas[y0:y1, x0:x1])
        for d in _face_det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=sub)).detections:
            b = d.bounding_box
            big = 0.7 if (x1 - x0) == W else 0.4   # in a tile, a huge "face" is a false hit
            if FACE_MIN <= b.height <= big * (y1 - y0) and d.categories[0].score >= 0.72:
                # grow the box to cover hair/forehead and chin
                out.append((x0 + b.origin_x - 0.2 * b.width, y0 + b.origin_y - 0.45 * b.height,
                            x0 + b.origin_x + 1.2 * b.width, y0 + b.origin_y + 1.25 * b.height))
    return out


def overlap(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def place_auto(timed, faces_at):
    """For overlays with "auto": [y, ...], take the first y whose text box stays off every face."""
    res = []
    for t0, t1, im, pos, pop, ov in timed:
        if im is not None and ov.get("auto"):
            best = None
            for y in ov["auto"]:
                hw, hh = im.width * 0.55 + 12, im.height * 0.55 + 12   # pop overshoot + margin
                box = (pos[0] - hw, y - hh, pos[0] + hw, y + hh)
                hit = sum(overlap(box, f) for t, fs in faces_at.items() if t0 - 0.05 <= t < t1 for f in fs)
                if best is None or hit < best[0]:
                    best = (hit, y)
                if hit == 0:
                    break
            print(f"  text {ov.get('kind')} @{t0:.1f}s -> y={best[1]}" + (" (face overlap!)" if best[0] else ""))
            pos = (pos[0], best[1])
        res.append((t0, t1, im, pos, pop, ov))
    return res


def check_faces(faces_at, bands):
    """Warn when a face sits under fixed text (the CTAs)."""
    for (y0, y1, t_from, name) in bands:
        ts = [t for t, fs in faces_at.items() if t >= t_from and any(overlap((60, y0, 1020, y1), f) for f in fs)]
        if ts:
            print(f"  WARN face under {name} at {', '.join(f'{t:.1f}' for t in ts[:8])}s")


def paste_center(frame_img, im, pos, scale=1.0, alpha=1.0):
    if scale != 1.0:
        im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.BILINEAR)
    if alpha < 1.0:
        a = im.getchannel("A").point(lambda p: round(p * alpha))
        im = im.copy()
        im.putalpha(a)
    x, y = round(pos[0] - im.width / 2), round(pos[1] - im.height / 2)
    frame_img.alpha_composite(im, (x, y))


# ---------------------------------------------------------------- full-screen layout extras
class FullLayout:
    """Full-bleed 9:16 look: dark top gradient, light-line reveal of the top CTA, light snow."""

    def __init__(self, clip):
        self.hook_until = clip.get("hook_until", 2.8)
        self.with_snow = clip.get("snow", True)
        f = ImageFont.truetype(F_COND, 70)
        txt = "GET POPDARTS FOR CHRISTMAS"
        tw = math.ceil(f.getlength(txt))
        self.cta_y = HEAD_Y
        pad = 40
        self.cta = Image.new("RGBA", (tw + 2 * pad, 110), (0, 0, 0, 0))
        ImageDraw.Draw(self.cta).text((pad, 18), txt, font=f, fill=(238, 238, 238, 255))
        from PIL import ImageFilter
        sh = Image.new("RGBA", self.cta.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((pad + 3, 21), txt, font=f, fill=(0, 0, 0, 200))
        self.cta_shadow = sh.filter(ImageFilter.GaussianBlur(3))
        gl = Image.new("RGBA", self.cta.size, (0, 0, 0, 0))
        ImageDraw.Draw(gl).text((pad, 18), txt, font=f, fill=(60, 255, 120, 255))
        self.cta_glow = gl.filter(ImageFilter.GaussianBlur(9))
        self.line_w = tw + 120
        rng = np.random.default_rng(11)
        self.snow = [(rng.uniform(0, W), rng.uniform(0, 420), rng.uniform(40, 110), rng.uniform(1.5, 3.5),
                      rng.uniform(0, 6.28)) for _ in range(40)]
        y = np.arange(H, dtype=np.float32)
        self.grad_hook = np.clip(1 - y / 820, 0, 1)[:, None, None] ** 1.3 * 0.82
        self.grad_main = np.clip(1 - y / 500, 0, 1)[:, None, None] ** 1.4 * 0.62

    def shade(self, frame, t):
        k = min(1.0, max(0.0, (t - self.hook_until) / 0.3))
        g = self.grad_hook * (1 - k) + self.grad_main * k
        return (frame.astype(np.float32) * (1 - g)).astype(np.uint8)

    def draw(self, img, t):
        d = ImageDraw.Draw(img)
        for x, y0, v, r, ph in (self.snow if self.with_snow else ()):  # light snow in the top band
            y = (y0 + v * t) % 420
            x2 = x + 14 * math.sin(t * 1.3 + ph)
            a = int(170 * (1 - y / 420))
            d.ellipse((x2 - r, y - r, x2 + r, y + r), fill=(255, 255, 255, a))
        cx, cy = SAFE_CX, self.cta_y
        gold = (255, 205, 80)
        if t < 1.7:  # light-line reveal
            # dot
            dr = 10 * min(1.0, t / 0.2)
            line = min(1.0, max(0.0, (t - 0.15) / 0.35)) * self.line_w / 2
            fade = 1.0 if t < 1.1 else max(0.0, 1 - (t - 1.1) / 0.6)
            ly = cy + 44
            for w_, a_ in ((14, 50), (8, 110), (3, 255)):
                col = gold + (int(a_ * fade),)
                if line > 0:
                    d.line((cx - line, ly, cx + line, ly), fill=col, width=w_)
                d.ellipse((cx - dr - w_ / 2, ly - dr - w_ / 2, cx + dr + w_ / 2, ly + dr + w_ / 2), fill=col)
            reveal = min(1.0, max(0.0, (t - 0.4) / 0.45))
            if reveal > 0:
                wv = int(self.cta.width * reveal)
                x0 = (self.cta.width - wv) // 2
                box = (x0, 0, x0 + wv, self.cta.height)
                pos = (int(cx - self.cta.width / 2) + x0, int(cy - self.cta.height / 2))
                glow_a = 1.0 if t < 1.0 else max(0.0, 1 - (t - 1.0) / 0.7)
                if glow_a > 0:
                    g = self.cta_glow.crop(box)
                    g.putalpha(g.getchannel("A").point(lambda p: int(p * glow_a)))
                    img.alpha_composite(g, pos)
                img.alpha_composite(self.cta_shadow.crop(box), pos)
                img.alpha_composite(self.cta.crop(box), pos)
        else:
            pos = (int(cx - self.cta.width / 2), int(cy - self.cta.height / 2))
            img.alpha_composite(self.cta_shadow, pos)
            img.alpha_composite(self.cta, pos)


# ---------------------------------------------------------------- audio
def butter_sos(kind, freq):
    return butter(4, freq, btype=kind, fs=SR, output="sos")


def resample(x, n):
    if len(x) == n:
        return x
    src = np.linspace(0, len(x) - 1, n)
    return np.stack([np.interp(src, np.arange(len(x)), x[:, c]) for c in range(2)], 1).astype(np.float32)


def seg_audio(seg, audio):
    n_out = round(seg_frames(seg) / FPS * SR)
    if seg.get("freeze"):
        a = np.zeros((n_out, 2), np.float32)
    else:
        a0 = seg.get("ain", seg["in"])  # "ain": take the audio from another time (J/L cut)
        i0, i1 = round(a0 * SR), round((a0 + seg["out"] - seg["in"]) * SR)
        a = audio[i0:i1]
        if seg.get("reverse"):
            a = a[::-1]
        a = resample(a, n_out)  # speed change = pitch change (deep slow-mo / tape rewind)
        if seg.get("speed", 1.0) < 1:
            a = sosfilt(butter_sos("lowpass", 900), a, axis=0).astype(np.float32) * 1.3
        if "vhs" in seg.get("fx", []):
            a = sosfilt(butter_sos("bandpass", [250, 2800]), a, axis=0).astype(np.float32) * 0.8
    a = a * (10 ** (seg.get("gain", 0) / 20))
    f = min(240, n_out // 4)
    if f:
        ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
        a[:f] *= ramp
        a[-f:] *= ramp[::-1]
    return a


def sfx(kind, dur, **kw):
    n = round(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(7)
    if kind == "heartbeat":
        out = np.zeros(n)
        interval = kw.get("interval", 0.8)
        for b in np.arange(0, dur, interval):
            for off, amp in ((0.0, 1.0), (0.24, 0.65)):
                s = round((b + off) * SR)
                if s >= n:
                    continue
                tt = np.arange(n - s) / SR
                out[s:] += amp * np.sin(2 * np.pi * 52 * tt) * np.exp(-tt / 0.09) * (1 - np.exp(-tt / 0.004))
        y = out * 0.9
    elif kind == "riser":
        f = 140 + 900 * (t / dur) ** 2
        ph = 2 * np.pi * np.cumsum(f) / SR
        noise = sosfilt(butter_sos("bandpass", [800, 5000]), rng.standard_normal(n))
        y = (0.5 * np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.35 * noise) * (t / dur) ** 2.2
    elif kind == "boom":
        f = 35 + 70 * np.exp(-t / 0.12)
        ph = 2 * np.pi * np.cumsum(f) / SR
        crack = sosfilt(butter_sos("lowpass", 3500), rng.standard_normal(n)) * np.exp(-t / 0.035)
        y = (np.sin(ph) * np.exp(-t / 0.55) * 1.1 + crack * 0.9) * (1 - np.exp(-t / 0.002))
    elif kind == "whoosh":
        noise = rng.standard_normal(n)
        lo = sosfilt(butter_sos("bandpass", [300, 2500]), noise)
        hi = sosfilt(butter_sos("bandpass", [2500, 9000]), noise)
        k = t / dur
        y = (lo * (1 - k) + hi * k) * np.sin(np.pi * k) ** 2 * 1.6
    elif kind == "tick":  # clock tick for countdowns
        y = (np.sin(2 * np.pi * 1800 * t) * 0.6 + rng.standard_normal(n) * 0.4) * np.exp(-t / 0.012)
        y += np.sin(2 * np.pi * 60 * t) * np.exp(-t / 0.08) * 0.8
    elif kind == "shutter":  # camera shutter: two short clicks
        y = np.zeros(n)
        for off, amp in ((0.0, 1.0), (0.055, 0.7)):
            j = round(off * SR)
            tt = np.arange(n - j) / SR
            click = sosfilt(butter_sos("highpass", 2500), rng.standard_normal(n - j)) * np.exp(-tt / 0.004)
            thunk = np.sin(2 * np.pi * 180 * tt) * np.exp(-tt / 0.012) * 0.5
            y[j:] += amp * (click + thunk)
    elif kind == "pop":
        f = 900 * np.exp(-t / 0.03) + 300
        ph = 2 * np.pi * np.cumsum(f) / SR
        y = np.sin(ph) * np.exp(-t / 0.035) * 0.6
    else:
        raise ValueError(kind)
    return np.stack([y, y], 1).astype(np.float32) * kw.get("level", 1.0)


def write_wav(path, a):
    a = np.clip(a, -1, 1)
    pcm = (a * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ---------------------------------------------------------------- main render
def render(clip_name, out_path, sfx_level=0.28, preview=False):
    global BOX_Y, BOX_H, _vig
    clip = CLIPS[clip_name]
    full = clip.get("layout") == "full"
    BOX_Y, BOX_H = (0, H) if full else (240, 1440)
    _vig = None
    sfx_level = clip.get("sfx_level", sfx_level)
    used = {s["src"] for s in clip["segments"]}
    footage = {k: os.path.join(ROOT, v) for k, v in SOURCES.items() if k in used}
    for k, p in footage.items():
        if not os.path.exists(p):
            sys.exit(f"missing footage {p} (see popdarts/README.md)")
        SOURCES_SIZE[p] = probe_size(p)
        SOURCES_FPS[p] = probe_fps(p)
    audios = {k: load_audio(p) for k, p in footage.items()}

    segs = clip["segments"]
    starts, total = [], 0
    for s in segs:
        starts.append(total)
        total += seg_frames(s)
    n_samples = round(total / FPS * SR)

    # ---- audio
    track = np.zeros((n_samples + SR, 2), np.float32)
    fx_track = np.zeros_like(track)
    for s, f0 in zip(segs, starts):
        a = seg_audio(s, audios[s["src"]])
        i = round(f0 / FPS * SR)
        track[i:i + len(a)] += a
        events = list(s.get("sfx", []))
        if clip.get("audio") == "original":  # only the game audio + a shutter click on camera flashes
            events = [e for e in events if e[0] in ("whoosh", "pop", "tick", "boom", "shutter")]  # simple seg sfx allowed
            if s.get("camflash"):
                events.append(("shutter", 0.0, 0.15, {"level": 0.6 * s["camflash"]}))
        for ev in events:
            kind, off = ev[0], ev[1]
            dur = ev[2] if len(ev) > 2 else {"boom": 1.4, "whoosh": 0.7, "pop": 0.12, "tick": 0.15, "shutter": 0.15}.get(kind, 1.0)
            kw = ev[3] if len(ev) > 3 else {}
            y = sfx(kind, dur, **kw)
            j = i + round(off * SR)
            fx_track[j:j + len(y)] += y[:len(fx_track) - j]
    # caption pops
    for s, f0 in zip(segs, starts):
        for ov in s.get("overlays", []):
            if ov.get("kind", "cap") in ("cap", "narr", "mid", "tag") and ov.get("pop_sfx", True) \
                    and clip.get("audio") != "original":
                j = round((f0 / FPS + ov["t"]) * SR)
                y = sfx("pop", 0.12, level=ov.get("pop_level", 0.35 if ov.get("kind", "cap") in ("cap", "mid") else 0.2))
                fx_track[j:j + len(y)] += y[:len(fx_track) - j]
    mix = track[:n_samples] + fx_track[:n_samples] * sfx_level / max(1e-6, np.abs(fx_track).max())
    peak = np.abs(mix).max()
    if peak > 0.97:
        mix *= 0.97 / peak

    # ---- overlays in absolute time
    timed = []
    for s, f0 in zip(segs, starts):
        for ov in s.get("overlays", []):
            im, pos = make_overlay(ov)
            t0 = f0 / FPS + ov["t"]
            timed.append((t0, t0 + ov["d"], im, pos, ov.get("pop", True), ov))
    corner = corner_cta(clip["corner_cta"])
    if full:  # small CTA tucked under the main CTA, inside the safe zone, away from the action
        corner_pos = (SAFE_CX, SUB_Y)
    else:
        corner_pos = (24 + corner.width / 2, BOX_Y + BOX_H - 24 - corner.height / 2)

    if full and clip.get("face_check", True):  # sample frames, keep text off faces
        faces_at = {}
        for s, f0 in zip(segs, starts):
            frames = source_frames(s, footage[s["src"]])
            for i in range(0, len(frames), 5):
                box, _ = render_box(frames[i], s, i, len(frames))
                faces_at[(f0 + i) / FPS] = face_boxes(box)
            del frames
        timed = place_auto(timed, faces_at)
        check_faces(faces_at, [(HEAD_Y - 50, HEAD_Y + 50, 0.0, "main CTA"), (SUB_Y - 25, SUB_Y + 25, max(1.2, clip.get("hook_until", 0)), "small CTA")])

    base = np.zeros((H, W, 3), np.uint8) if full else build_base(clip)
    sub_t = max(1.2, clip.get("hook_until", 0)) if full else 0
    fl = FullLayout(clip) if full else None
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "a.wav")
        write_wav(wav, mix)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
               "-r", str(FPS), "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a",
               "-c:v", "libx264", "-preset", "veryfast" if preview else "slow", "-crf", "18",
               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
               "-shortest", out_path]
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for s, f0 in zip(segs, starts):
            src = footage[s["src"]]
            frames = source_frames(s, src)
            n = len(frames)
            for i, fr in enumerate(frames):
                tabs = (f0 + i) / FPS
                frame = base.copy()
                frame[BOX_Y:BOX_Y + BOX_H], tr = render_box(fr, s, i, n)
                if fl:
                    frame = fl.shade(frame, tabs)
                img = Image.fromarray(frame).convert("RGBA")
                if fl:
                    fl.draw(img, tabs)
                if not full or tabs >= sub_t:  # full layout: small CTA lands after the CTA reveal and the hook
                    paste_center(img, corner, corner_pos, alpha=min(1.0, (tabs - sub_t) / 0.3) if full else 1.0)
                for t0, t1, im, pos, pop, ov in timed:
                    if t0 <= tabs < t1 and ov.get("kind") == "ring":
                        draw_ring(img, ov, tr, tabs - t0)
                    if t0 <= tabs < t1 and ov.get("kind") == "alert":
                        draw_alert(img, ov, tr, tabs - t0)
                for t0, t1, im, pos, pop, ov in timed:
                    if t0 <= tabs < t1 and ov.get("kind") == "tag":
                        cx, cy = src_to_canvas(ov["at"], tr)
                        pos = (cx + ov.get("dx", 0), cy + ov.get("dy", 0))
                    if t0 <= tabs < t1 and im is not None:
                        sc = pop_scale(tabs - t0) if pop else 1.0
                        al = 1.0 if t1 - tabs > 0.08 else max(0.0, (t1 - tabs) / 0.08)
                        paste_center(img, im, pos, sc, al)
                enc.stdin.write(img.convert("RGB").tobytes())
        enc.stdin.close()
        enc.wait()
        if enc.returncode:
            sys.exit("ffmpeg failed")
    print(f"wrote {out_path} ({total / FPS:.1f}s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clip", help="clip name from clips.py")
    ap.add_argument("--out")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--preview", action="store_true", help="fast encode")
    ap.add_argument("--sfx-level", type=float, default=0.28, help="peak level of the added SFX (0-1)")
    a = ap.parse_args()
    if a.list or not a.clip:
        for k, c in CLIPS.items():
            print(k, "-", c.get("name") or "".join(r[0] for r in c["title"]))
        return
    render(a.clip, a.out or os.path.join(ROOT, "out", "popdarts", f"{a.clip}.mp4"), a.sfx_level, a.preview)


if __name__ == "__main__":
    main()
