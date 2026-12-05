"""v3 subtitles: font and on-screen animation copied from the third reference edit.

Font: Montserrat ExtraBold, ALL CAPS.
  - white words: upright, off-white, short dark extrude down-right + soft shadow
  - coloured words: italic, vertical gradient (light top -> colour), darker
    colour extrude and a wide colour glow
Animation (30 fps):
  - the whole subtitle chunk is laid out first; each word appears in its final
    place: 1st frame ~45% opacity with a horizontal smear, 2nd ~80% and less
    smear, then solid
  - the chunk leaves in 3 frames: fading out while it blurs
  - *NOTES* use the same in/out, smaller, italic with letter spacing
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import make_short as ms

HERE = os.path.dirname(os.path.abspath(__file__))
F_UP = os.path.join(HERE, "assets", "fonts", "Montserrat-ExtraBold.ttf")
F_IT = os.path.join(HERE, "assets", "fonts", "Montserrat-ExtraBoldItalic.ttf")

FILL = {  # gradient bottom colour, glow, extrude
    "y": ((255, 222, 20), (255, 190, 0), (110, 80, 0)),
    "g": ((60, 225, 70), (25, 210, 45), (10, 85, 20)),
    "r": ((255, 62, 52), (240, 30, 25), (105, 15, 10)),
    "c": ((45, 205, 255), (0, 165, 255), (0, 70, 110)),
    "p": ((255, 85, 215), (235, 45, 200), (100, 15, 85)),
}
WORD_IN = [(0.45, 13), (0.8, 5)]          # (opacity, horizontal smear px) per frame, then solid
CHUNK_OUT = [(0.8, 2.5), (0.5, 5.5), (0.2, 9)]  # (opacity, blur px) on the last 3 frames
PAD = 60
_fonts, _sprites = {}, {}


def font(size, italic):
    k = (size, italic)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(F_IT if italic else F_UP, size)
    return _fonts[k]


def text_w(text, col, size, track=0):
    f = font(size, col != "w")
    return f.getlength(text) + track * max(len(text) - 1, 0)


def sprite(text, col, size, track=0, italic=None):
    """RGBA image of one word with all its effects; the text origin is at (PAD, PAD)."""
    key = (text, col, size, track, italic)
    if key in _sprites:
        return _sprites[key]
    it = (col != "w") if italic is None else italic
    f = font(size, it)
    w = int(text_w(text, col, size, track)) + 2 * PAD + 10
    h = int(size * 1.35) + 2 * PAD
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    if track:
        x = PAD
        for ch in text:
            d.text((x, PAD), ch, font=f, fill=255)
            x += f.getlength(ch) + track
    else:
        d.text((PAD, PAD), text, font=f, fill=255)
    s = size / 78  # effect sizes are tuned at the 78 px subtitle size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    # soft drop shadow
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 255), (round(3 * s), round(6 * s)), mask)
    sh = sh.filter(ImageFilter.GaussianBlur(7 * s))
    sh.putalpha(sh.getchannel("A").point(lambda v: int(v * 0.55)))
    img.alpha_composite(sh)
    if col == "w":
        fill_rgb, ext = (250, 250, 248), (58, 58, 66)
    else:
        fill_rgb, glow, ext = FILL[col]
        g = Image.new("RGBA", (w, h), glow + (0,))
        g.putalpha(mask.filter(ImageFilter.GaussianBlur(17 * s)).point(lambda v: min(255, int(v * 1.5))))
        img.alpha_composite(g)
        g2 = Image.new("RGBA", (w, h), glow + (0,))
        g2.putalpha(mask.filter(ImageFilter.GaussianBlur(6 * s)).point(lambda v: min(255, int(v * 0.9))))
        img.alpha_composite(g2)
    # short hard extrude down-right
    steps = max(2, round(4 * s))
    for k in range(steps, 0, -1):
        img.paste(Image.new("RGBA", (w, h), ext + (255,)), (round(k * 0.7), k), mask)
    # face
    if col == "w":
        face = Image.new("RGBA", (w, h), fill_rgb + (255,))
    else:
        top = tuple(int(c + (255 - c) * 0.55) for c in fill_rgb)
        y0, y1 = PAD + size * 0.25, PAD + size * 1.0
        t = np.clip((np.arange(h) - y0) / (y1 - y0), 0, 1)[:, None]
        grad = (np.array(top)[None, :] * (1 - t) + np.array(fill_rgb)[None, :] * t).astype(np.uint8)
        arr = np.zeros((h, w, 4), np.uint8)
        arr[..., :3] = grad[:, None, :]
        arr[..., 3] = 255
        face = Image.fromarray(arr, "RGBA")
    img.alpha_composite(_masked(face, mask))
    _sprites[key] = img
    return img


def _masked(img, mask):
    out = img.copy()
    out.putalpha(mask)
    return out


def hsmear(img, r, alpha):
    """horizontal box blur (premultiplied) + opacity"""
    a = np.asarray(img, np.float32) / 255
    a[..., :3] *= a[..., 3:4]
    if r > 0:
        k = 2 * r + 1
        p = np.pad(a, ((0, 0), (r + 1, r), (0, 0)), mode="constant")
        c = np.cumsum(p, axis=1)
        a = (c[:, k:, :] - c[:, :-k, :]) / k
    a *= alpha
    rgb = np.where(a[..., 3:4] > 1e-4, a[..., :3] / np.maximum(a[..., 3:4], 1e-4), 0)
    out = np.concatenate([rgb, a[..., 3:4]], axis=2)
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA")


def fade_blur(img, alpha, r):
    out = img.filter(ImageFilter.GaussianBlur(r)) if r > 0 else img.copy()
    out.putalpha(out.getchannel("A").point(lambda v: int(v * alpha)))
    return out


# ---------------------------------------------------------------- layout
def layout(words, size, cx, top, maxw=880, line_h=None):
    """words [(text, col)] -> [(x, y, text, col)], centred lines; wraps to 2 balanced lines."""
    line_h = line_h or int(size * 1.08)
    space = font(size, False).getlength(" ")
    ws = [text_w(t, c, size) for t, c in words]

    def width(a, b):
        return sum(ws[a:b]) + space * (b - a - 1)

    n = len(words)
    if width(0, n) <= maxw or n == 1:
        lines = [(0, n)]
    else:  # most balanced split into 2 lines (3 if still too wide)
        best = min(range(1, n), key=lambda k: max(width(0, k), width(k, n)))
        lines = [(0, best), (best, n)]
        if max(width(0, best), width(best, n)) > maxw and n >= 3:
            cands = [(i, j) for i in range(1, n - 1) for j in range(i + 1, n)]
            i, j = min(cands, key=lambda c: max(width(0, c[0]), width(c[0], c[1]), width(c[1], n)))
            lines = [(0, i), (i, j), (j, n)]
    out = []
    for li, (a, b) in enumerate(lines):
        x = cx - width(a, b) / 2
        for k in range(a, b):
            out.append((x, top + li * line_h, words[k][0], words[k][1]))
            x += ws[k] + space
    return out


def draw_line(img, words, size, cx, top):
    """static line (hook title)"""
    for x, y, t, c in layout(words, size, cx, top, maxw=1040):
        sp = sprite(t, c, size)
        img.alpha_composite(sp, (round(x) - PAD, round(y) - PAD))


# ---------------------------------------------------------------- animation
def chunk_layer(placed, size, n, newest_fx, out_fx):
    """compose the first n words of a laid-out chunk on a W x H layer"""
    layer = Image.new("RGBA", (ms.W, ms.H), (0, 0, 0, 0))
    for i in range(n):
        x, y, t, c = placed[i]
        sp = sprite(t, c, size)
        if i == n - 1 and newest_fx:
            sp = hsmear(sp, newest_fx[1], newest_fx[0])
        layer.alpha_composite(sp, (round(x) - PAD, round(y) - PAD))
    if out_fx:
        bb = layer.getbbox()
        if bb:
            bb = (max(bb[0] - 30, 0), max(bb[1] - 30, 0), min(bb[2] + 30, ms.W), min(bb[3] + 30, ms.H))
            part = fade_blur(layer.crop(bb), *out_fx)
            layer = Image.new("RGBA", (ms.W, ms.H), (0, 0, 0, 0))
            layer.alpha_composite(part, bb[:2])
    return layer


def note_layer(text, col, size, cy, in_fx, out_fx):
    t = text.upper()
    track = round(size * 0.12)
    w = text_w(t, col, size, track)
    sp = sprite(t, col, size, track=track, italic=True)
    if in_fx:
        sp = hsmear(sp, in_fx[1], in_fx[0])
    if out_fx:
        sp = fade_blur(sp, *out_fx)
    layer = Image.new("RGBA", (ms.W, ms.H), (0, 0, 0, 0))
    layer.alpha_composite(sp, (round(ms.W / 2 - w / 2) - PAD, round(cy) - PAD))
    return layer


def phase_in(t, t0):
    k = int((t - t0) * ms.FPS + 1e-6)
    return WORD_IN[k] if 0 <= k < len(WORD_IN) else None


def phase_out(t, t1):
    left = int((t1 - t) * ms.FPS + 1e-6)  # whole frames left before t1
    n = len(CHUNK_OUT)
    return CHUNK_OUT[n - 1 - left] if 0 <= left < n else None


def render_overlay(spec, dur, tmp, base, chunks_notes):
    chunks, notes = chunks_notes
    size = ms.CAP_SIZE
    placed = [layout([(w[1], w[2]) for w in ch[2]], size, ms.W / 2, ms.CAP_Y) for ch in chunks]
    nframes = int(round(dur * ms.FPS))
    keys = []
    for fi in range(nframes):
        t = (fi + 0.5) / ms.FPS
        ck = None
        for ci, (s, e, ws) in enumerate(chunks):
            if s <= t < e:
                n = sum(1 for w in ws if w[0] <= t)
                newest = phase_in(t, ws[n - 1][0])
                out = phase_out(t, e)
                if out:
                    newest = None
                ck = (ci, n, newest, out)
                break
        nk = None
        for ni, (s, e, txt, col) in enumerate(notes):
            if s <= t < e:
                nk = (ni, phase_in(t, s), phase_out(t, e))
                break
        keys.append((ck, nk))

    cache, entries = {}, []
    for k in keys:
        if entries and entries[-1][0] == k:
            entries[-1][1] += 1
        else:
            entries.append([k, 1])

    def render(k):
        if k in cache:
            return cache[k]
        ck, nk = k
        img = base.copy()
        if ck:
            ci, n, newest, out = ck
            img.alpha_composite(chunk_layer(placed[ci], size, n, newest, out))
        if nk:
            ni, nin, nout = nk
            s, e, txt, col = notes[ni]
            img.alpha_composite(note_layer(txt, col, ms.NOTE_SIZE, ms.CAP_Y - ms.NOTE_SIZE - 34, nin, nout))
        p = os.path.join(tmp, f"o{len(cache):05d}.png")
        img.save(p, compress_level=1)
        cache[k] = p
        return p

    lst = os.path.join(tmp, "overlay.ffconcat")
    with open(lst, "w") as f:
        f.write("ffconcat version 1.0\n")
        last = None
        for k, cnt in entries:
            last = render(k)
            f.write(f"file '{last}'\nduration {cnt / ms.FPS:.5f}\n")
        f.write(f"file '{last}'\n")
    print(f"  overlay: {len(cache)} images, {len(entries)} entries")
    return lst
