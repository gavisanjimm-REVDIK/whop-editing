#!/usr/bin/env python3
"""Backyard Breaks / Trevor Lawrence short-form renderer.

Rebuilds the house style seen in the reference shorts:
  * 1080x1920 black canvas, 2-line white Montserrat title with a skull emoji on top
  * square 1080x1080 video box at y=417 (punch-in crops of the 16:9 raw stream = "cuts")
  * one-word-at-a-time captions in the centre of the box (white / yellow / cyan / green, black outline),
    shown only while the word is being spoken
  * *action text*, red "*TREVOR LAWRENCE*" label with curved arrow, split-screen opener with arrows
  * green / red / white flashes, image pop-ups (white silhouette entry), keyed money-rain overlay
  * graded (contrast / saturation / warmth), denoised and sharpened footage
  * original dialogue up front, background song underneath, SFX on visual events

A video is described by a spec dict (see specs.py) and rendered with render(spec).
"""
import json, math, os, random, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SCR = os.environ.get("TL_WORK", "/tmp/claude-0/s/472689347689/scratchpad")
RAW = os.path.join(SCR, "raw")
RES = os.path.join(SCR, "res")
TX = os.path.join(SCR, "tx")
FONT = os.path.join(SCR, "fonts", "Montserrat_wght_.ttf")
FONT_I = os.path.join(SCR, "fonts", "Montserrat-Italic_wght_.ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

W, H = 1080, 1920
BOX_Y, BOX = 417, 1080
FPS = 60
SRC_W, SRC_H = 1920, 1080

PALETTE = [(255, 255, 255), (255, 236, 30), (60, 240, 240), (80, 240, 85)]
LIME = np.array([170, 247, 0], np.float32)   # same colour as the green.png flash plate
RED = np.array([255, 20, 30], np.float32)
GRADE = ("hqdn3d=1.2:1.2:5:5,"
         "eq=contrast=1.08:brightness=0.02:saturation=1.30:gamma=0.97,"
         "colorbalance=rs=0.03:gs=-0.01:bs=-0.02:rm=0.02:bm=-0.01")


# ----------------------------------------------------------------------------- text helpers
_font_cache = {}


def font(size, weight=800, italic=False):
    key = (size, weight, italic)
    if key not in _font_cache:
        f = ImageFont.truetype(FONT_I if italic else FONT, size)
        f.set_variation_by_axes([weight])
        _font_cache[key] = f
    return _font_cache[key]


def emoji_img(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * size / im.height), size), Image.LANCZOS)


def text_img(text, size, fill=(255, 255, 255), stroke=0, stroke_fill=(0, 0, 0), weight=800,
             italic=False, shadow=None, outer=0, outer_fill=(0, 0, 0)):
    """Render one line of text to a tight RGBA image (optionally with a 2nd outer stroke + shadow)."""
    f = font(size, weight, italic)
    pad = stroke + outer + 20
    bb = f.getbbox(text, stroke_width=stroke + outer)
    w, h = bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    xy = (pad - bb[0], pad - bb[1])
    if shadow:
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((xy[0] + shadow[0], xy[1] + shadow[1]), text, font=f, fill=(0, 0, 0, shadow[2]),
                                stroke_width=stroke + outer, stroke_fill=(0, 0, 0, shadow[2]))
        sh = sh.filter(ImageFilter.GaussianBlur(shadow[3] if len(shadow) > 3 else 3))
        im.alpha_composite(sh)
    if outer:
        d.text(xy, text, font=f, fill=outer_fill, stroke_width=stroke + outer, stroke_fill=outer_fill)
    d.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return im.crop(im.getbbox())


YELLOW = (255, 222, 0)


def title_line(ln, size):
    """Title line; a {keyword} in braces is drawn in highlight yellow."""
    parts = [p for p in re.split(r"(\{[^}]*\})", ln) if p]
    if len(parts) == 1 and not parts[0].startswith("{"):
        return text_img(ln, size, weight=700)
    f = font(size, 700)
    asc = f.getmetrics()[0]
    w = int(f.getlength(ln.replace("{", "").replace("}", ""))) + 40
    im = Image.new("RGBA", (w, int(size * 1.6)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 10
    for p in parts:
        hi = p.startswith("{")
        p = p.strip("{}")
        d.text((x, 10), p, font=f, fill=YELLOW if hi else (255, 255, 255))
        x += f.getlength(p)
    return im.crop(im.getbbox())


def title_layer(lines, emoji="\U0001F480"):
    """Static title layer (white, Montserrat Bold, skull emoji after the last line)."""
    lay = Image.new("RGBA", (W, BOX_Y), (0, 0, 0, 0))
    size, lh = 58, 64
    widest = max(font(size, 700).getbbox(ln.replace("{", "").replace("}", ""))[2] for ln in lines) + 60  # + room for the emoji
    if widest > 1010:  # long titles shrink to fit the 1080 canvas instead of running off the edge
        size = int(size * 1010 / widest)
        lh = int(size * 1.1)
    ims = []
    for i, ln in enumerate(lines):
        t = title_line(ln, size)
        if i == len(lines) - 1 and emoji:
            e = emoji_img(emoji, 50)
            c = Image.new("RGBA", (t.width + e.width + 4, max(t.height, e.height)), (0, 0, 0, 0))
            c.alpha_composite(t, (0, c.height - t.height))
            c.alpha_composite(e, (t.width + 4, c.height - e.height + 2))
            t = c
        ims.append(t)
    bottom = BOX_Y - 22
    y = bottom - lh * (len(ims) - 1) - ims[-1].height
    for t in ims:
        lay.alpha_composite(t, ((W - t.width) // 2, y))
        y += lh
    return lay


# ----------------------------------------------------------------------------- arrows
def _bez(p0, p1, p2, n=60):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in np.linspace(0, 1, n)]


def arrow_img(points, width=34):
    """Thick red arrow along a polyline (last point = tip), white border + thin black edge, like the refs."""
    S = 2
    pts = [(x * S, y * S) for x, y in points]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    pad = 140 * S
    ox, oy = min(xs) - pad, min(ys) - pad
    im = Image.new("RGBA", (int(max(xs) - ox + pad), int(max(ys) - oy + pad)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [(x - ox, y - oy) for x, y in pts]
    tip, prev = pts[-1], pts[-6]
    ang = math.atan2(tip[1] - prev[1], tip[0] - prev[0])
    hl, hw = 70 * S, 62 * S
    base = (tip[0] - hl * math.cos(ang), tip[1] - hl * math.sin(ang))
    head = [tip, (base[0] + hw * math.cos(ang + math.pi / 2), base[1] + hw * math.sin(ang + math.pi / 2)),
            (base[0] - hw * math.cos(ang + math.pi / 2), base[1] - hw * math.sin(ang + math.pi / 2))]
    shaft = [p for p in pts if math.hypot(p[0] - tip[0], p[1] - tip[1]) > hl * 0.8]
    for col, extra in (((0, 0, 0, 255), 16 * S), ((255, 255, 255, 255), 11 * S), ((232, 22, 40, 255), 0)):
        wdt = width * S + extra
        d.line(shaft, fill=col, width=int(wdt), joint="curve")
        r = wdt / 2
        d.ellipse([shaft[0][0] - r, shaft[0][1] - r, shaft[0][0] + r, shaft[0][1] + r], fill=col)
        if extra:
            d.polygon(head, fill=col, outline=col, width=int(extra))
        else:
            d.polygon(head, fill=col)
    im = im.resize((im.width // S, im.height // S), Image.LANCZOS)
    return im, (ox / S, oy / S)


def curved_arrow(tip, length=260, side="left"):
    """Curved arrow that rises from below and hooks into `tip` (box coords)."""
    tx, ty = tip
    sgn = -1 if side == "left" else 1
    p0 = (tx + sgn * length * 0.55, ty + length)
    p1 = (tx + sgn * length * 0.85, ty + length * 0.15)
    p2 = (tx, ty)
    return arrow_img(_bez(p0, p1, p2))


def straight_arrow(tail, tip):
    return arrow_img([(tail[0] + (tip[0] - tail[0]) * t, tail[1] + (tip[1] - tail[1]) * t)
                      for t in np.linspace(0, 1, 30)], width=30)


# ----------------------------------------------------------------------------- media readers
class SegReader:
    """Reads graded frames of a source time range at FPS."""

    def __init__(self, src, t0, nframes, vf=GRADE, size=(SRC_W, SRC_H), pix="rgb24"):
        self.n = nframes
        self.size = size
        self.bpp = 4 if pix == "rgba" else 3
        dur = nframes / FPS + 0.5
        self.p = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", src, "-t", f"{dur:.4f}",
             "-vf", f"{vf},fps={FPS}" if vf else f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", pix, "-"],
            stdout=subprocess.PIPE)
        self.last = None

    def read(self):
        nb = self.size[0] * self.size[1] * self.bpp
        buf = self.p.stdout.read(nb)
        if len(buf) == nb:
            self.last = np.frombuffer(buf, np.uint8).reshape(self.size[1], self.size[0], self.bpp)
        return self.last

    def close(self):
        self.p.stdout.close()
        self.p.kill()
        self.p.wait()


def load_words(name):
    return json.load(open(os.path.join(TX, name + ".words.json")))


# ----------------------------------------------------------------------------- timeline
class Timeline:
    def __init__(self, segments):
        self.segs = []
        t = 0.0
        for s in segments:
            d = (s["out"] - s["in"]) / s.get("speed", 1.0)
            self.segs.append(dict(s, t0=t, t1=t + d))
            t += d
        self.dur = t

    def o(self, src_t):
        """Map a source time to output time (first segment that contains it)."""
        for s in self.segs:
            if s["in"] - 1e-6 <= src_t <= s["out"] + 1e-6:
                return s["t0"] + (src_t - s["in"]) / s.get("speed", 1.0)
        return None

    def snap(self, src_t):
        """Like o(), but a time inside a cut gap snaps to the start of the next kept segment."""
        r = self.o(src_t)
        if r is not None:
            return r
        nxt = [s for s in self.segs if s["in"] > src_t]
        return nxt[0]["t0"] if nxt else self.dur

    def at(self, t):
        for s in self.segs:
            if s["t0"] <= t < s["t1"]:
                return s
        return self.segs[-1]


def ease(p, kind="inout"):
    p = min(max(p, 0.0), 1.0)
    if kind == "linear":
        return p
    if kind == "out":
        return 1 - (1 - p) ** 3
    return p * p * (3 - 2 * p)


def crop_box(img, cx, cy, S, out=(BOX, BOX)):
    ar = out[0] / out[1]
    w, h = S, S / ar
    w = min(w, SRC_W)
    h = min(h, SRC_H)
    x0 = min(max(cx - w / 2, 0), SRC_W - w)
    y0 = min(max(cy - h / 2, 0), SRC_H - h)
    return img.resize(out, Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))


# ----------------------------------------------------------------------------- split styles + intro animations
INTRO_D = 0.45


def _circle(img, d, ring=8):
    img = img.resize((d, d), Image.BICUBIC).convert("RGBA")
    m = Image.new("L", (d * 4, d * 4), 0)
    ImageDraw.Draw(m).ellipse([0, 0, d * 4 - 1, d * 4 - 1], fill=255)
    img.putalpha(m.resize((d, d), Image.LANCZOS))
    out = Image.new("RGBA", (d + 2 * ring, d + 2 * ring), (0, 0, 0, 0))
    r = Image.new("L", ((d + 2 * ring) * 4,) * 2, 0)
    ImageDraw.Draw(r).ellipse([0, 0, (d + 2 * ring) * 4 - 1, (d + 2 * ring) * 4 - 1], fill=255)
    out.paste((255, 255, 255, 255), mask=r.resize(out.size, Image.LANCZOS))
    out.alpha_composite(img, (ring, ring))
    return out


def split_frame(fimg, split, style="h"):
    """h: top/bottom panels (default); v: side-by-side panels; pip: speaker full + asker in a round inset."""
    (tx, ty, tw), (bx, by, bw) = split
    if style == "v":
        box = Image.new("RGB", (BOX, BOX))
        box.paste(crop_box(fimg, tx, ty - 125 + 260, 440, (BOX // 2, BOX)), (0, 0))
        box.paste(crop_box(fimg, bx, by - 125 + 260, 440, (BOX // 2, BOX)), (BOX // 2, 0))
        ImageDraw.Draw(box).rectangle([BOX // 2 - 4, 0, BOX // 2 + 4, BOX], fill=(255, 255, 255))
        return box
    if style == "pip":
        box = crop_box(fimg, bx, by - 125 + 170, 900).convert("RGBA")
        c = _circle(crop_box(fimg, tx, ty - 125 + 70, 430, (300, 300)), 300)
        box.alpha_composite(c, (26, 26))
        return box.convert("RGB")
    box = Image.new("RGB", (BOX, BOX))
    box.paste(crop_box(fimg, tx, ty, tw, (BOX, BOX // 2)), (0, 0))
    box.paste(crop_box(fimg, bx, by, bw, (BOX, BOX // 2)), (0, BOX // 2))
    ImageDraw.Draw(box).rectangle([0, BOX // 2 - 4, BOX, BOX // 2 + 4], fill=(255, 255, 255))
    return box


def intro_fx(box, kind, p):
    """Opening animations, p goes 0 -> 1 over INTRO_D seconds."""
    e = 1 - (1 - p) ** 3
    if kind == "slide":    # top half from the left, bottom half from the right
        out = Image.new("RGB", (BOX, BOX))
        dx = int(BOX * (1 - e))
        out.paste(box.crop((0, 0, BOX, BOX // 2)), (-dx, 0))
        out.paste(box.crop((0, BOX // 2, BOX, BOX)), (dx, BOX // 2))
        return out
    if kind == "iris":     # circle opens from the centre
        r = int(e * BOX * 0.75)
        m = Image.new("L", (BOX, BOX), 0)
        ImageDraw.Draw(m).ellipse([BOX // 2 - r, BOX // 2 - r, BOX // 2 + r, BOX // 2 + r], fill=255)
        out = Image.new("RGB", (BOX, BOX))
        out.paste(box, mask=m.filter(ImageFilter.GaussianBlur(6)))
        return out
    if kind == "whitefade":
        return Image.blend(Image.new("RGB", (BOX, BOX), (255, 255, 255)), box, e)
    if kind == "glitch":   # RGB split + sliced jitter that settles
        a = np.asarray(box).copy()
        k = 1 - e
        sh = int(40 * k)
        if sh:
            a[..., 0] = np.roll(a[..., 0], sh, axis=1)
            a[..., 2] = np.roll(a[..., 2], -sh, axis=1)
            rng = np.random.default_rng(int(p * 100))
            for _ in range(6):
                y0 = int(rng.integers(0, BOX - 60))
                a[y0:y0 + 60] = np.roll(a[y0:y0 + 60], int(rng.integers(-80, 80) * k), axis=1)
        return Image.fromarray(a)
    if kind == "blinds":   # 8 horizontal bars open
        out = Image.new("RGB", (BOX, BOX))
        m = Image.new("L", (BOX, BOX), 0)
        d = ImageDraw.Draw(m)
        bh = BOX / 8
        for i in range(8):
            c = (i + 0.5) * bh
            h = bh * e / 2 + 1
            d.rectangle([0, c - h, BOX, c + h], fill=255)
        out.paste(box, mask=m)
        return out
    if kind == "drop":     # falls in from the top with a small bounce
        q = p * 1.25
        y = -BOX * (1 - q) ** 2 if q < 1 else -40 * math.sin((q - 1) * 4 * math.pi) * (1.25 - q) * 4
        out = Image.new("RGB", (BOX, BOX))
        out.paste(box, (0, int(y)))
        return out
    if kind == "pixel":    # big blocks resolve into the sharp frame
        n = max(1, int(round(60 * (1 - e) ** 1.5)))
        if n > 1:
            sm = box.resize((max(1, BOX // n), max(1, BOX // n)), Image.BILINEAR)
            return sm.resize((BOX, BOX), Image.NEAREST)
        return box
    if kind == "zoomout":  # starts punched in 60 %, eases back out, no blur
        z = 1.6 - 0.6 * e
        bw = BOX / z
        return box.resize((BOX, BOX), Image.BICUBIC, box=((BOX - bw) / 2, (BOX - bw) / 2, (BOX + bw) / 2, (BOX + bw) / 2))
    if kind == "shake":    # hard camera shake that settles
        k = (1 - e) * 46
        dx, dy = int(k * math.sin(p * 47)), int(k * math.cos(p * 39))
        big = box.resize((int(BOX * 1.1), int(BOX * 1.1)), Image.BICUBIC)
        o = int(BOX * 0.05)
        return big.crop((o + dx, o + dy, o + dx + BOX, o + dy + BOX))
    if kind == "wipe":     # diagonal wipe from the top-left
        m = Image.new("L", (BOX, BOX), 0)
        d = int(e * BOX * 2.2)
        ImageDraw.Draw(m).polygon([(0, 0), (d, 0), (0, d)], fill=255)
        out = Image.new("RGB", (BOX, BOX))
        out.paste(box, mask=m)
        return out
    if kind == "letterbox":  # black bars pull open from the middle
        h = int(BOX / 2 * e)
        out = Image.new("RGB", (BOX, BOX))
        out.paste(box.crop((0, BOX // 2 - h, BOX, BOX // 2 + h)), (0, BOX // 2 - h))
        return out
    if kind == "slideup":
        out = Image.new("RGB", (BOX, BOX))
        out.paste(box, (0, int(BOX * (1 - e))))
        return out
    if kind == "flashblack":  # black, then a white pop into the frame
        if p < 0.35:
            return Image.new("RGB", (BOX, BOX))
        q = (p - 0.35) / 0.65
        return Image.blend(Image.new("RGB", (BOX, BOX), (255, 255, 255)), box, min(1, q * 1.4))
    if kind == "spin":     # small turn + scale up from 70 %
        sc = 0.7 + 0.3 * e
        im = box.rotate(-14 * (1 - e), Image.BICUBIC).resize((int(BOX * sc), int(BOX * sc)), Image.BICUBIC)
        out = Image.new("RGB", (BOX, BOX))
        out.paste(im, ((BOX - im.width) // 2, (BOX - im.height) // 2))
        return out
    return box


# ----------------------------------------------------------------------------- hook cards (one per hook style)
def _font(size, italic=False, fam="mont", wt=800):
    from styletext import get_font
    return get_font(fam, size, wt, italic)


def hook_card(ov):
    """box: white sticker, black text | sticker: yellow sticker | stamp: red rubber stamp |
    banner: red bar + tag | lower: dark lower-third with small yellow kicker | blank: white box with a ___ blank."""
    st = ov.get("style", "box")
    lines = ov["text"].split("\n")
    size = ov.get("size", 54)
    f = _font(size)
    pad_x, pad_y, gap = 34, 20, 8
    ws = [f.getlength(l) for l in lines]
    lh = int(size * 1.12)
    if st in ("box", "sticker", "blank"):
        w, h = int(max(ws) + 2 * pad_x), int(len(lines) * lh + 2 * pad_y)
        bg = (255, 255, 255) if st != "sticker" else (255, 222, 0)
        im = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([14, 16, w + 14, h + 16], 22, fill=(0, 0, 0, 120))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([10, 10, w + 10, h + 10], 22, fill=bg + (255,))
        for i, l in enumerate(lines):
            d.text((10 + (w - ws[i]) / 2, 10 + pad_y + i * lh), l, font=f, fill=(12, 12, 12))
        return im.rotate(ov.get("rot", -3), Image.BICUBIC, expand=True)
    if st == "stamp":
        f = _font(size, fam="lemon", wt=700)
        ws = [f.getlength(l) for l in lines]
        w, h = int(max(ws) + 60), int(len(lines) * lh + 40)
        im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        red = (235, 30, 40, 255)
        d.rounded_rectangle([10, 10, w + 10, h + 10], 14, outline=red, width=9)
        for i, l in enumerate(lines):
            d.text((10 + (w - ws[i]) / 2, 10 + 22 + i * lh), l, font=f, fill=red)
        a = np.asarray(im).copy()  # rough ink texture
        rng = np.random.default_rng(3)
        a[..., 3] = (a[..., 3] * (rng.random(a.shape[:2]) > 0.12)).astype(np.uint8)
        return Image.fromarray(a).rotate(ov.get("rot", 8), Image.BICUBIC, expand=True)
    if st == "banner":
        tag = ov.get("tag", "JUST IN")
        ft = _font(int(size * 0.7))
        tw = ft.getlength(tag) + 36
        w, h = int(tw + max(ws) + 3 * pad_x), int(len(lines) * lh + 2 * pad_y)
        im = Image.new("RGBA", (min(w, BOX), h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, w, h], fill=(220, 20, 30, 245))
        d.rectangle([0, 0, tw, h], fill=(255, 255, 255, 255))
        d.text((18, (h - size * 0.7) / 2 - 4), tag, font=ft, fill=(220, 20, 30))
        for i, l in enumerate(lines):
            d.text((tw + pad_x, pad_y + i * lh - 4), l, font=f, fill=(255, 255, 255))
        return im
    if st == "lower":
        kick = ov.get("kicker", "")
        fk = _font(int(size * 0.62))
        w = int(max(max(ws), fk.getlength(kick)) + 2 * pad_x + 14)
        h = int(size * 0.62 * 1.2 + len(lines) * lh + 2 * pad_y)
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, w, h], fill=(10, 10, 14, 215))
        d.rectangle([0, 0, 12, h], fill=(255, 222, 0, 255))
        d.text((12 + pad_x, pad_y - 6), kick, font=fk, fill=(255, 222, 0))
        for i, l in enumerate(lines):
            d.text((12 + pad_x, pad_y + size * 0.62 * 1.2 + i * lh - 6), l, font=f, fill=(255, 255, 255))
        return im
    raise ValueError(st)


def tint(arr, color, k):
    """Flash: push the frame towards a flat colour while keeping some luminance detail."""
    a = arr.astype(np.float32)
    lum = a.mean(axis=2, keepdims=True) / 255.0
    flashed = color[None, None, :] * (0.55 + 0.45 * lum)
    return np.clip(a * (1 - k) + flashed * k, 0, 255).astype(np.uint8)


def flick(arr, off, blur, zoom):
    """Camera-flick frame: whip-pan offset (wrapping), horizontal motion blur and a small zoom punch."""
    if zoom > 1.001:
        im = Image.fromarray(arr)
        w = BOX / zoom
        im = im.resize((BOX, BOX), Image.BILINEAR, box=((BOX - w) / 2, (BOX - w) / 2, (BOX + w) / 2, (BOX + w) / 2))
        arr = np.asarray(im)
    a = np.roll(arr, int(off), axis=1).astype(np.float32)
    k = int(blur)
    if k > 1:
        pad = np.concatenate([a[:, -k:], a, a[:, :k]], axis=1)
        c = np.cumsum(pad, axis=1)
        c = np.concatenate([np.zeros_like(c[:, :1]), c], axis=1)
        a = (c[:, 2 * k:2 * k + BOX] - c[:, 0:BOX]) / (2 * k)
    return np.clip(a, 0, 255).astype(np.uint8)


# Text layout inside the 1080 box: everything lives in the lower third so faces stay clear.
CAP_Y = 850        # word captions + *action* text (centre)
BIG_Y = 715        # big money / name text (centre)
LOW_BOTTOM = 1064  # italic lower text block is bottom-anchored here
LABEL_Y = 995      # red *TREVOR LAWRENCE* label (centre)

TOP_Y = 92         # speed-style *action* text at the top of the box
BOT_Y = 985        # speed-style *action* text under the captions


def styled(text, tok, preset, size, base_font, italic=False):
    """One-line text in a TEXT_STYLE_GUIDE preset (back glow + core composited, tight crop)."""
    from styletext import word_image
    if italic and "italic" not in tok:
        tok = tok + ":italic"
    wi = word_image(text, tok, preset, size, base_font)
    im = wi["back"].copy()
    im.alpha_composite(wi["core"])
    bb = im.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()
    return im.crop(bb) if bb else im


def fade_im(im, k):
    im = im.copy()
    a = np.asarray(im.getchannel("A"), np.float32) * max(0.0, min(1.0, k))
    im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return im


def glow_sticker(im, col):
    """Emoji with the soft coloured glow + dark shadow seen in the speed-edit refs."""
    pad = 60
    a = Image.new("L", (im.width + 2 * pad, im.height + 2 * pad), 0)
    a.paste(im.getchannel("A"), (pad, pad))
    out = Image.new("RGBA", a.size, (0, 0, 0, 0))
    sh = a.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.55))
    out.paste(Image.new("RGBA", a.size, (0, 0, 0, 255)), (0, 8), sh)
    g = a.filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(255, int(v * 0.95)))
    gl = Image.new("RGBA", a.size, col + (255,))
    gl.putalpha(g)
    out.alpha_composite(gl)
    out.alpha_composite(im, (pad, pad))
    return out


FLICK_OUT, FLICK_IN, FLICK_DIST, FLICK_BLUR = 0.10, 0.14, 0.45, 110


def flick_cuts(spec, tl):
    """Output times of cuts that get a camera flick (all cuts when spec['transition'] == 'flick')."""
    if spec.get("transition") != "flick":
        return []
    return [(sg["t0"], 1 if i % 2 else -1) for i, sg in enumerate(tl.segs) if i and sg.get("cut") != "hard"]


def white_flash(arr, k):
    a = arr.astype(np.float32)
    out = 255 - (255 - a) * (1 - k) * 0.6
    return np.clip(out, 0, 255).astype(np.uint8)


# ----------------------------------------------------------------------------- render
def render(spec, out_path, preview=False):
    tl = Timeline(spec["segments"])
    dur = tl.dur
    nfr = int(round(dur * FPS))
    src = os.path.join(RAW, spec["src"] + ".mp4")
    rng = random.Random(spec.get("seed", 7))
    overlays = spec.get("overlays", [])

    # ---- captions (one word at a time, hidden as soon as the speaker stops)
    caps = []
    if spec.get("captions", True):
        words = load_words(spec["src"])
        fixes = spec.get("word_fix", {})
        skip = spec.get("caption_skip", [])
        prev_col = None
        for i, (a, b, w) in enumerate(words):
            if any(s0 <= a <= s1 for s0, s1 in skip):
                continue
            ta, tb = tl.o(a), tl.o(min(b, a + 0.9))
            if ta is None:
                continue
            if tb is None or tb < ta:
                tb = ta + 0.25
            nxt = words[i + 1][0] if i + 1 < len(words) else b + 1
            tn = tl.o(nxt)
            end = min(tb + 0.12, tn) if tn is not None and tn > ta else tb + 0.12
            end = max(end, ta + 0.14)
            end = min(end, tl.at(ta)["t1"])  # never carry a word across a cut
            txt = fixes.get(w, w).strip(" ,.?!\"")
            if not txt:
                continue
            col = rng.choice([c for c in PALETTE if c != prev_col])
            prev_col = col
            caps.append((ta, end, txt, col))
        for o in spec.get("caption_add", []):
            caps.append((o[0], o[1], o[2], o[3] if len(o) > 3 else (255, 255, 255)))
    cap_cache = {}
    speed = spec.get("style") == "speed"
    dz = speed and spec.get("dz")
    if speed:  # TEXT_STYLE_GUIDE phrase captions replace the one-word captions
        from captions import build_captions
        caps = []
        pcaps = build_captions(spec, tl, load_words(spec["src"])) if spec.get("captions", True) else []

    def cap_img(txt, col):
        k = (txt, col)
        if k not in cap_cache:
            cap_cache[k] = text_img(txt, 64, fill=col, stroke=7, shadow=(0, 5, 150, 4))
        return cap_cache[k]

    # ---- static layers
    canvas_bg = Image.new("RGB", (W, H), (0, 0, 0))
    title = title_layer(spec["title"])

    # ---- prepare overlay assets
    prepared = []
    for ov in overlays:
        ov = dict(ov)
        k = ov["type"]
        if k == "image":
            im = Image.open(os.path.join(RES, ov["file"])).convert("RGBA")
            fx, fy = ov.get("focus", (0.5, 0.5))
            if ov.get("fit", "cover") == "cover":
                sc = max(BOX / im.width, BOX / im.height) * ov.get("zoom", 1.0)
                im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
                x0 = int((im.width - BOX) * fx)
                y0 = int((im.height - BOX) * fy)
                im = im.crop((x0, y0, x0 + BOX, y0 + BOX))
            else:
                sc = ov.get("scale", 0.8) * BOX / max(im.width, im.height)
                im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
            im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=130, threshold=2))  # popups get extra sharpening
            ov["img"] = im
            sil = Image.new("RGBA", im.size, (255, 255, 255, 255))
            sil.putalpha(im.getchannel("A"))
            ov["sil"] = sil
        if spec.get("mirror") and k in ("trevor", "split_arrows"):
            if k == "trevor":
                ov["tip"] = (BOX - ov["tip"][0], ov["tip"][1])
                ov["side"] = "right" if ov.get("side", "left") == "left" else "left"
            else:
                ov["arrows"] = [((BOX - a[0], a[1]), (BOX - b[0], b[1])) for a, b in ov["arrows"]]
        if dz and k in ("trevor", "action", "bigtext", "lowtext"):
            from deagzzz import DText
            life = ov["t1"] - ov["t0"]
            sd = spec.get("seed", 0) + len(prepared)
            if k == "trevor":
                ov["dz"] = DText([ov.get("text", "*TREVOR LAWRENCE*").split()], "aura_crimson_bevel", life=life,
                                 seed=sd, entry="fade")
                ov["arrow"] = curved_arrow(ov["tip"], ov.get("len", 250), ov.get("side", "left"))
            else:
                lines = [l.split() for l in ov["text"].split("\n")]
                if k == "action":
                    typed = len(ov["text"]) > 12 or ov["t0"] < 1.0
                    st = ov.get("dz_style") or ("checking_orange_type" if typed or sd % 2 else "money_lime")
                    if ov.get("pos") == "bottom" and ov["t0"] > dur - 5:
                        st = ("ending_gold_sweep", "aura_crimson_bevel")[sd % 2]
                    ov["dz"] = DText(lines, st, life=life, seed=sd)
                elif k == "bigtext":
                    st = ov.get("dz_style") or ("aura_crimson_bevel", "ending_gold_sweep", "money_lime")[spec.get("seed", 0) % 3]
                    ov["dz"] = DText(lines, st, life=life, seed=sd, size_mul=ov.get("dz_mul", 1.3))
                else:
                    st = ov.get("dz_style") or ("white_yellow_accent", "yellow_shine")[spec.get("seed", 0) % 2]
                    acc = {(len(lines) - 1, j) for j in range(len(lines[-1]))} if len(lines) > 1 else {(0, len(lines[0]) - 1)}
                    ov["dz"] = DText(lines, st, life=life, seed=sd, accent=acc)
            prepared.append(ov)
            continue
        if k == "trevor" and speed:
            ov["label"] = styled(ov.get("text", "*TREVOR LAWRENCE*"), "red_outline", "vipfx_text_stroke",
                                 ov.get("size", 64), "lemon")
            ov["arrow"] = curved_arrow(ov["tip"], ov.get("len", 250), ov.get("side", "left"))
        elif k == "trevor":
            ov["label"] = text_img(ov.get("text", "*TREVOR LAWRENCE*"), ov.get("size", 70), fill=(236, 28, 44),
                                   stroke=5, stroke_fill=(255, 255, 255), outer=2, outer_fill=(30, 0, 0),
                                   shadow=(0, 5, 140, 4))
            ov["arrow"] = curved_arrow(ov["tip"], ov.get("len", 250), ov.get("side", "left"))
        elif k == "split_arrows":
            ov["arrows"] = [straight_arrow(a, b) for a, b in ov["arrows"]]
        elif k == "action" and speed:
            ov["subs"] = {}
        elif k == "bigtext" and speed:
            lines = [styled(l, ov.get("tok", "green"), ov.get("preset", "vipfx_text_money"), ov.get("size", 92),
                            ov.get("font", "lemon")) for l in ov["text"].split("\n")]
            if len(lines) == 1:
                ov["img"] = lines[0]
            else:  # stack lines (glow padding overlaps), each scaled to fit the box
                lines = [im if im.width <= BOX else im.resize((BOX, round(im.height * BOX / im.width)), Image.BICUBIC)
                         for im in lines]
                step = -int(lines[0].height * 0.45)
                h = sum(im.height for im in lines) + step * (len(lines) - 1)
                img = Image.new("RGBA", (max(im.width for im in lines), h), (0, 0, 0, 0))
                y = 0
                for im in lines:
                    img.alpha_composite(im, ((img.width - im.width) // 2, y))
                    y += im.height + step
                ov["img"] = img
        elif k == "hookcard":
            ov["img"] = hook_card(ov)
        elif k == "lowtext" and speed:
            toks = ov.get("toks", ["white:italic", "yellow:italic"])
            ov["imgs"] = [styled(l, toks[min(i, len(toks) - 1)], "se_text1", ov.get("size", 52), "mont")
                          for i, l in enumerate(ov["text"].split("\n"))]
        elif k == "action":
            ov["img"] = text_img(ov["text"], ov.get("size", 62), fill=ov.get("color", (80, 235, 85)), stroke=7,
                                 italic=ov.get("italic", False), shadow=(0, 5, 150, 4))
        elif k == "bigtext":
            ov["img"] = text_img(ov["text"], ov.get("size", 78), fill=ov.get("color", (70, 235, 70)), stroke=7,
                                 shadow=(0, 6, 160, 5))
        elif k == "lowtext":
            lines = ov["text"].split("\n")
            ov["imgs"] = [text_img(l, ov.get("size", 54), fill=(255, 255, 255), stroke=6, italic=True,
                                   shadow=(0, 5, 150, 4)) for l in lines]
        elif k == "emoji":
            im = Image.open(os.path.join(RES, ov["file"])).convert("RGBA")
            sc = ov.get("size", 300) / max(im.size)
            ov["img"] = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        elif k == "emojichar":
            ov["img"] = emoji_img(ov["char"], ov.get("size", 200))
            if speed and ov.get("glow", True):
                ov["img"] = glow_sticker(ov["img"], ov.get("glow_color", (255, 196, 40)))
        elif k == "money":
            n = int(round((ov["t1"] - ov["t0"]) * FPS)) + 2
            ov["reader"] = None
            ov["n"] = n
        elif k == "meme":
            ov["n"] = int(round((ov["t1"] - ov["t0"]) * FPS)) + 2
            ov["reader"] = None
        prepared.append(ov)

    def active(kind, t):
        kinds = kind if isinstance(kind, tuple) else (kind,)
        return [o for o in prepared if o["type"] in kinds and o["t0"] <= t < o["t1"]]

    # ---- encoder
    tmpd = tempfile.mkdtemp(prefix="tl_", dir=SCR)
    audio = os.path.join(tmpd, "mix.wav")
    cuts = flick_cuts(spec, tl)
    if cuts:
        spec = dict(spec, sfx=list(spec.get("sfx", [])) + [
            {"file": "sfx_swoosh.mp3", "t": max(c - 0.09, 0), "gain_db": spec.get("flick_gain_db", -10)} for c, _ in cuts])
    build_audio(spec, tl, audio, src)
    vf = "unsharp=5:5:0.45:5:5:0.0"
    uhd = os.environ.get("TL_UHD") == "1"
    if uhd:  # 4K delivery: 2160x3840
        vf += ",scale=2160:3840:flags=lanczos"
    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", audio, "-vf", vf, "-c:v", "libx264", "-preset", "medium" if not preview else "ultrafast",
         "-crf", "18" if uhd else "19", "-maxrate", "45M" if uhd else "14M", "-bufsize", "90M" if uhd else "28M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-t", f"{dur:.4f}", "-movflags", "+faststart", out_path],
        stdin=subprocess.PIPE)

    reader, cur_seg = None, None
    for fi in range(nfr):
        t = fi / FPS
        seg = tl.at(t)
        if seg is not cur_seg:
            if reader:
                reader.close()
            n = int(round((seg["t1"] - seg["t0"]) * FPS)) + 3
            spd = seg.get("speed", 1.0)
            vf_seg = GRADE + spec.get("grade_extra", "") + (f",setpts=PTS/{spd}" if spd != 1.0 else "")
            reader = SegReader(src, seg["in"], n, vf=vf_seg)
            cur_seg = seg
        frame = reader.read()
        fimg = Image.fromarray(frame)
        p = (t - seg["t0"]) / max(seg["t1"] - seg["t0"], 1e-6)

        # -- framing
        if "split" in seg:
            box = split_frame(fimg, seg["split"], spec.get("split_style", "h"))
        else:
            c0 = seg["crop"]
            c1 = seg.get("crop_end", c0)
            e = ease(p, seg.get("ease", "inout"))
            cx, cy, S = [c0[i] + (c1[i] - c0[i]) * e for i in range(3)]
            box = crop_box(fimg, cx, cy, S)

        if spec.get("mirror"):
            box = box.transpose(Image.FLIP_LEFT_RIGHT)

        # -- intro
        intro = spec.get("intro", "zoomblur")
        if intro != "zoomblur" and t < INTRO_D:
            box = intro_fx(box, intro, t / INTRO_D)
        elif intro == "zoomblur" and t < 0.3:
            k = 1 - t / 0.3
            z = 1 + 0.35 * k
            bw = BOX / z
            box = box.resize((BOX, BOX), Image.BICUBIC, box=((BOX - bw) / 2, (BOX - bw) / 2, (BOX + bw) / 2, (BOX + bw) / 2))
            box = box.filter(ImageFilter.GaussianBlur(14 * k))

        # -- meme clip replaces the box
        for o in active("meme", t):
            if o["reader"] is None:
                o["reader"] = SegReader(os.path.join(SCR, o["file"]), o["src_in"], o["n"],
                                        vf=GRADE + ",scale=1080:1920,crop=1080:1080:0:" + str(o.get("y", 420)),
                                        size=(BOX, BOX))
            fr = o["reader"].read()
            if fr is not None:
                box = Image.fromarray(fr)

        for c, d in cuts:
            if c - FLICK_OUT <= t < c:
                q = (t - (c - FLICK_OUT)) / FLICK_OUT
                box = Image.fromarray(flick(np.asarray(box), -d * BOX * FLICK_DIST * q * q, FLICK_BLUR * q, 1 + 0.07 * q))
            elif c <= t < c + FLICK_IN:
                q = 1 - (t - c) / FLICK_IN
                box = Image.fromarray(flick(np.asarray(box), d * BOX * FLICK_DIST * q * q, FLICK_BLUR * q, 1 + 0.07 * q))

        boxa = box.convert("RGBA")

        # -- image pop-ups
        for o in active("image", t):
            lt = t - o["t0"]
            im = o["img"]
            if o.get("entry", "white") == "white" and lt < 0.05:
                im = o["sil"]
            sc = 1.0 + 0.07 * (1 - ease(lt / 0.15, "out")) if o.get("pop", True) else 1.0
            sc *= 1 + o.get("drift", 0.04) * (lt / max(o["t1"] - o["t0"], 0.1))
            if sc != 1.0:
                im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BICUBIC)
            if o.get("fit", "cover") == "cover":
                x, y = (BOX - im.width) // 2, (BOX - im.height) // 2
            else:
                cx, cy = o.get("pos", (BOX // 2, BOX // 2))
                x, y = int(cx - im.width / 2), int(cy - im.height / 2)
            boxa.alpha_composite(im, (x, y)) if x >= 0 and y >= 0 else _paste(boxa, im, x, y)

        # -- money rain (green-screen plate keyed out)
        for o in active("money", t):
            if o["reader"] is None:
                o["reader"] = SegReader(os.path.join(RES, "ov_money_fall.mp4"), o.get("src_in", 3.0), o["n"],
                                        vf="crop=1080:1080:0:420,colorkey=0x00FF00:0.32:0.12,despill=type=green",
                                        size=(BOX, BOX), pix="rgba")
            fr = o["reader"].read()
            if fr is not None:
                m = Image.fromarray(fr, "RGBA")
                lt, ld = t - o["t0"], o["t1"] - o["t0"]
                fade = min(1.0, lt / 0.1, (ld - lt) / 0.25)
                if fade < 1:
                    a = np.array(m.getchannel("A"), np.float32) * max(fade, 0)
                    m.putalpha(Image.fromarray(a.astype(np.uint8)))
                if o.get("behind_image"):
                    pass
                boxa.alpha_composite(m)

        # -- flashes
        arr = np.array(boxa.convert("RGB"))
        for o in prepared:
            if o["type"] != "flash":
                continue
            d = o.get("dur", 0.15)
            lt = t - o["t0"]
            if 0 <= lt < d:
                k = 0.9 * (1 - lt / d) ** 0.6
                if o["color"] == "green":
                    arr = tint(arr, LIME, k)
                elif o["color"] == "red":
                    arr = tint(arr, RED, k)
                else:
                    arr = white_flash(arr, k)
        boxa = Image.fromarray(arr).convert("RGBA")

        # -- emoji / sticker pop-ups
        for o in active(("emoji", "emojichar"), t):
            lt = t - o["t0"]
            sc = 0.6 + 0.4 * ease(lt / 0.12, "out")
            im = o["img"].resize((max(1, round(o["img"].width * sc)), max(1, round(o["img"].height * sc))), Image.BICUBIC)
            cx, cy = o.get("pos", (BOX // 2, BOX // 2))
            _paste(boxa, im, int(cx - im.width / 2), int(cy - im.height / 2))

        # -- arrows + labels
        for o in active("split_arrows", t):
            lt = t - o["t0"]
            wob = 10 * math.sin(lt * 9)
            for im, (ox, oy) in o["arrows"]:
                _paste(boxa, im, int(ox + wob), int(oy + wob))
        for o in active("trevor", t):
            lt = t - o["t0"]
            im, (ox, oy) = o["arrow"]
            sc = 0.7 + 0.3 * ease(lt / 0.12, "out")
            a2 = im.resize((round(im.width * sc), round(im.height * sc)), Image.BICUBIC)
            tip = o["tip"]
            _paste(boxa, a2, int(tip[0] + (ox - tip[0]) * sc), int(tip[1] + (oy - tip[1]) * sc))
            if o.get("dz"):
                from deagzzz import paste_centered
                paste_centered(boxa, o["dz"], lt, BOX / 2, 1030)
                continue
            lab = o["label"]
            if lt < 0.1:
                s2 = 0.8 + 2 * lt
                lab = lab.resize((round(lab.width * s2), round(lab.height * s2)), Image.BICUBIC)
            _paste(boxa, lab, (BOX - lab.width) // 2, int((1030 if speed else LABEL_Y) - lab.height / 2))

        # -- texts
        acts = active("action", t)
        for o in acts:
            if o.get("dz"):
                from deagzzz import paste_centered
                y = {"top": TOP_Y + 20, "bottom": BOT_Y}.get(o.get("pos", "cap"), CAP_Y)
                paste_centered(boxa, o["dz"], t - o["t0"], BOX / 2, y)
                continue
            if speed:
                lt = t - o["t0"]
                txt = o["text"]
                n = len(txt) if lt >= o.get("type_dur", min(0.45, 0.03 * len(txt))) else \
                    max(1, int(len(txt) * lt / o.get("type_dur", min(0.45, 0.03 * len(txt)))) + 1)
                if n not in o["subs"]:
                    o["subs"][n] = styled(txt[:n], o.get("tok", "white"), o.get("preset", "se_text5"),
                                          o.get("size", 62), "poppins", italic=True)
                im = o["subs"][n]
                full = o["subs"].get(len(txt))
                if full is None:
                    full = o["subs"][len(txt)] = styled(txt, o.get("tok", "white"), o.get("preset", "se_text5"),
                                                        o.get("size", 62), "poppins", italic=True)
                rem = o["t1"] - t
                if rem < 0.12:
                    im = fade_im(im, rem / 0.12)
                y = {"top": TOP_Y, "bottom": BOT_Y}.get(o.get("pos", "cap"), CAP_Y)
                _paste(boxa, im, (BOX - full.width) // 2, int(y - full.height / 2))
                continue
            im = o["img"]
            _paste(boxa, im, (BOX - im.width) // 2, int(CAP_Y - im.height / 2))
        for o in active("bigtext", t):
            lt = t - o["t0"]
            if o.get("dz"):
                from deagzzz import paste_centered
                paste_centered(boxa, o["dz"], lt, BOX / 2, o.get("y", BIG_Y))
                continue
            im = o["img"]
            if speed:
                from styletext import preset_enter
                s2, _ = preset_enter(o.get("preset", "vipfx_text_money"), lt, o["t1"] - o["t0"])
            else:
                s2 = 0.75 + 0.25 * ease(lt / 0.12, "out")
            im = im.resize((round(im.width * s2), round(im.height * s2)), Image.BICUBIC)
            _paste(boxa, im, (BOX - im.width) // 2, int(o.get("y", BIG_Y) - im.height / 2))
        for o in active("hookcard", t):
            lt, d = t - o["t0"], o["t1"] - o["t0"]
            im = o["img"]
            st = o.get("style", "box")
            x = (BOX - im.width) // 2
            y = int(o.get("cy", 410) - im.height / 2)
            op = min(1.0, (o["t1"] - t) / 0.12)
            if st == "stamp":       # slams down from 1.8x
                sc = 1 + 0.8 * max(0.0, 1 - lt / 0.14) ** 2
            elif st in ("banner", "lower"):  # slides in from the left
                x = int(x - BOX * (1 - ease(min(1, lt / 0.25), "out")))
                sc = 1.0
            else:                   # pop with a little overshoot
                q = min(1.0, lt / 0.22)
                sc = 0.6 + 0.4 * q + 0.08 * math.sin(q * math.pi)
            if abs(sc - 1) > 0.002:
                w2, h2 = round(im.width * sc), round(im.height * sc)
                im = im.resize((w2, h2), Image.BICUBIC)
                x, y = x - (w2 - o["img"].width) // 2, y - (h2 - o["img"].height) // 2
            if op < 0.999:
                im = fade_im(im, max(op, 0))
            _paste(boxa, im, x, y)
        for o in active("lowtext", t):
            if o.get("dz"):
                from deagzzz import paste_centered
                d = o["dz"]
                cy = o.get("cy") or (LOW_BOTTOM - d.H / 2 + d.P)
                paste_centered(boxa, d, t - o["t0"], BOX / 2, cy)
                continue
            y = LOW_BOTTOM - sum(im.height + 4 for im in o["imgs"]) + 4
            step = 4
            if o.get("cy"):  # glow padding makes the images tall: overlap them so the lines read as one block
                step = -40
                y = int(o["cy"] - (sum(im.height for im in o["imgs"]) + step * (len(o["imgs"]) - 1)) / 2)
            for im in o["imgs"]:
                _paste(boxa, im, (BOX - im.width) // 2, y)
                y += im.height + step
        if (speed and not any(o.get("pos", "cap") == "cap" for o in acts) and t >= spec.get("caps_after", 0)
                and not (spec.get("one_text") and (active("bigtext", t) or active("hookcard", t)
                                                  or active("lowtext", t)))):
            cur = [c for c in pcaps if c.t0 <= t < c.t1]
            if cur:
                c = cur[-1]
                im, fx, fy, cy = c.frame(t)
                _paste(boxa, im, int((BOX - im.width) / 2 + fx), int(CAP_Y - cy + fy))
        if not acts and not speed:  # *action* text takes the caption slot while it is up
            for (a, b, txt, col) in caps:
                if a <= t < b:
                    im = cap_img(txt, col)
                    lt = t - a
                    if lt < 0.06:
                        s2 = 1.12 - 2 * lt
                        im = im.resize((round(im.width * s2), round(im.height * s2)), Image.BICUBIC)
                    _paste(boxa, im, (BOX - im.width) // 2, int(CAP_Y - im.height / 2))
                    break

        # -- compose canvas
        canvas = canvas_bg.copy()
        canvas.paste(boxa.convert("RGB"), (0, BOX_Y))
        if t < 0.25:
            k = 1 - t / 0.25
            s2 = 1 + 0.12 * k
            tt = title.resize((round(W * s2), round(BOX_Y * s2)), Image.BICUBIC)
            canvas.paste(tt, ((W - tt.width) // 2, BOX_Y - tt.height + int(10 * k)), tt)
        else:
            canvas.paste(title, (0, 0), title)
        enc.stdin.write(canvas.tobytes())
        if fi % 120 == 0:
            print(f"  {spec['name']}: {t:5.1f}/{dur:.1f}s", flush=True)

    reader.close()
    for o in prepared:
        if o.get("reader"):
            o["reader"].close()
    enc.stdin.close()
    enc.wait()
    return dur


def _paste(base, im, x, y):
    """alpha_composite that tolerates negative / out-of-bounds offsets."""
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + im.width, base.width), min(y + im.height, base.height)
    if x1 <= x0 or y1 <= y0:
        return
    base.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


# ----------------------------------------------------------------------------- audio
def build_audio(spec, tl, out, src):
    """Dialogue (segments, denoised, levelled) + background song + SFX, then loud master like the refs."""
    inputs = ["-i", src]
    parts, labels = [], []
    for i, s in enumerate(tl.segs):
        sp = s.get("speed", 1.0)
        f = f"[0:a]atrim={s['in']:.4f}:{s['out']:.4f},asetpts=PTS-STARTPTS"
        if sp != 1.0:
            f += f",atempo={sp}"
        prev = tl.segs[i - 1] if i else None
        if prev is None or abs(prev["out"] - s["in"]) > 0.02:
            f += ",afade=t=in:d=0.012"
        nxt = tl.segs[i + 1] if i + 1 < len(tl.segs) else None
        if nxt is None or abs(nxt["in"] - s["out"]) > 0.02:
            f += f",afade=t=out:st={max((s['out'] - s['in']) / sp - 0.015, 0):.4f}:d=0.015"
        parts.append(f + f"[v{i}]")
        labels.append(f"[v{i}]")
    vol_duck = []
    for o in spec.get("overlays", []):
        if o["type"] == "meme" and o.get("duck", True):
            vol_duck.append(f"volume=enable='between(t,{o['t0']:.3f},{o['t1']:.3f})':volume=0.15")
    duck = ("," + ",".join(vol_duck)) if vol_duck else ""
    # pass 1: dialogue alone -> measure integrated loudness, so a fixed gain (not a riding AGC that
    # pumps room tone up in pauses) brings speech to the reference level (~ -13 LUFS before the master)
    vpre = "".join(labels) + f"concat=n={len(labels)}:v=0:a=1,highpass=f=70,afftdn=nr=10:nf=-44"
    spans = []
    for a, b, _w in load_words(spec["src"]):
        ta, tb = tl.o(a), tl.o(b)
        if ta is not None and tb is not None and tb > ta:
            spans.append(f"between(t,{ta:.2f},{tb:.2f})")
    gate = f",volume=0:enable='not({'+'.join(spans)})'" if spans else ""
    meas = subprocess.run(["ffmpeg", "-nostats", "-i", src, "-filter_complex", ";".join(parts + [vpre + gate + ",ebur128[o]"]),
                           "-map", "[o]", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)[-1])
    gain = max(min(-13.0 - I, 24.0), -12.0)
    print(f"  dialogue {I:.1f} LUFS -> gain {gain:+.1f} dB", flush=True)
    parts.append(vpre + f",volume={gain:.2f}dB,dynaudnorm=f=200:g=9:p=0.6:m=3:t=0.04,volume=-1dB"
                 + duck + f",apad=whole_dur={tl.dur + 0.2:.3f}[voice]")
    mix = ["[voice]"]
    idx = 1
    m = spec["music"]
    inputs += ["-i", os.path.join(RES, m["file"])]
    md = tl.dur + 0.1
    parts.append(f"[{idx}:a]atrim={m['start']:.3f}:{m['start'] + md:.3f},asetpts=PTS-STARTPTS,"
                 f"aformat=channel_layouts=stereo,loudnorm=I=-24:TP=-3:LRA=11,volume={m.get('gain_db', -6)}dB,"
                 f"afade=t=in:d=0.08,afade=t=out:st={max(md - 0.45, 0):.3f}:d=0.45[mus]")
    mix.append("[mus]")
    idx += 1
    for j, s in enumerate(spec.get("sfx", [])):
        inputs += ["-i", os.path.join(RES, s["file"])]
        trim = f"atrim=0:{s['len']}," if "len" in s else ""
        fade = f"afade=t=out:st={max(s['len'] - 0.15, 0)}:d=0.15," if "len" in s else ""
        d_ms = int(max(s["t"], 0) * 1000)
        parts.append(f"[{idx}:a]{trim}{fade}aformat=channel_layouts=stereo,volume={s.get('gain_db', -8)}dB,"
                     f"adelay={d_ms}|{d_ms}[s{j}]")
        mix.append(f"[s{j}]")
        idx += 1
    for j, o in enumerate([o for o in spec.get("overlays", []) if o["type"] == "meme" and o.get("audio", True)]):
        inputs += ["-i", os.path.join(SCR, o["file"])]
        d_ms = int(o["t0"] * 1000)
        parts.append(f"[{idx}:a]atrim={o['src_in']:.3f}:{o['src_in'] + o['t1'] - o['t0']:.3f},asetpts=PTS-STARTPTS,"
                     f"aformat=channel_layouts=stereo,volume={o.get('gain_db', -3)}dB,adelay={d_ms}|{d_ms}[m{j}]")
        mix.append(f"[m{j}]")
        idx += 1
    parts.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,"
                 "volume=1dB,alimiter=limit=0.93:attack=3:release=60,aresample=48000[out]")
    pre = out + ".pre.wav"
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", ";".join(parts), "-map", "[out]",
                                                      "-t", f"{tl.dur:.4f}", "-ac", "2", pre]
    subprocess.run(cmd, check=True)
    # master: one static gain to -13 LUFS integrated (the refs are loud), brick-wall limiter at ~-0.6 dBFS
    m = subprocess.run(["ffmpeg", "-nostats", "-i", pre, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af",
                    f"volume={-13.0 - I:.2f}dB,alimiter=limit=0.93:attack=2:release=50:level=disabled", out], check=True)
    print(f"  master {I:.1f} -> -13 LUFS", flush=True)
