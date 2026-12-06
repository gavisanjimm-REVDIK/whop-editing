"""v5 add-ons on top of the v4 edit (see PIPELINE.md):
  - outline cutout intro: the speaker cut out with a white outline over a darkened frame (0-1.1 s)
  - early VFX card 0-4 s: counter + bar graph (money), line graph (numbers), versus (claims), empty slots
  - 1-3 B-roll cards (episode stills, tilted, white border), 1 stat card on the reveal
  - WAIT FOR IT pill after the thinking pause, end comment question
  - kinetic SFX (whoosh / pop / riser / impact), synthesised here, written as one wav for the mix
  - zoom punches for the video chain (intro, card entry, reveal)

Spec block ("fx"), episode times unless noted:
  "ask":   "COULD YOU FIND SPEED?"                  typed under the title, 0.2-3.0 s clip time
  "card":  {"type": "counter"|"graph"|"versus"|"slots", ...}  shown 0.45-3.9 s clip time
  "broll": [[t0, t1, trailer_second], ...]
  "wait":  t   "reveal": t   "stat": ["$250,000", "IF YOU FIND SPEED"]
  "fill":  t   (slots card: comes back at "wait" and fills here)
  "end_q": "WOULD YOU JOIN THE HUNT?"
"""
import math
import os
import subprocess
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "assets", "fonts")
SEG_MODEL = os.path.join(HERE, "assets", "models", "selfie_multiclass_256x256.tflite")
BLACK = os.path.join(FD, "Montserrat-Black.ttf")
BLACK_I = os.path.join(FD, "Montserrat-BlackItalic.ttf")
YEL, RED, GRN, INK = (253, 244, 24), (255, 31, 20), (22, 240, 20), (14, 14, 16)
CARD_Y = 1080          # card centre (1080x1920 overlay space): under the faces, over the subtitles
INTRO = 1.1            # outline cutout length
SR = 48000


def F(size, italic=False):
    return ImageFont.truetype(BLACK_I if italic else BLACK, size)


# ---------------------------------------------------------------- small drawing helpers
def rounded(w, h, r, fill, border=None, bw=0):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill, outline=border, width=bw)
    return im


def text_c(d, xy, s, f, fill, anchor="mm", stroke=0, sfill=None):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)


def shadowed(im, r=18, off=10, a=0.55):
    """card + soft drop shadow, as premultiplied float RGBA"""
    pad = r * 2 + off
    w, h = im.size
    out = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.float32)
    al = np.asarray(im, np.float32)[..., 3] / 255
    sh = np.zeros(out.shape[:2], np.float32)
    sh[pad + off:pad + off + h, pad:pad + w] = al
    sh = cv2.GaussianBlur(sh, (0, 0), r) * a
    out[..., 3] = sh
    c = np.asarray(im, np.float32) / 255
    c[..., :3] *= c[..., 3:4]
    d = out[pad:pad + h, pad:pad + w]
    d *= 1 - c[..., 3:4]
    d += c
    return out


def premult(im):
    a = np.asarray(im, np.float32) / 255
    a[..., :3] *= a[..., 3:4]
    return a


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def back_out(x, s=2.2):
    x = min(max(x, 0.0), 1.0) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def transform(layer, scale, rot=0.0, alpha=1.0):
    if alpha <= 0.002 or scale <= 0.01:
        return None
    h, w = layer.shape[:2]
    if abs(scale - 1) > 1e-3 or abs(rot) > 1e-3:
        M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
        layer = cv2.warpAffine(layer, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    return layer * alpha if alpha < 1 else layer


def enter_exit(t, t0, t1, tin=0.28, tout=0.2):
    """scale, alpha for a pop-in / shrink-out element alive in [t0, t1)"""
    if t < t0 or t >= t1:
        return 0, 0
    a = t - t0
    sc = 0.55 + 0.45 * back_out(a / tin)
    al = min(1.0, a / 0.1)
    b = t1 - t
    if b < tout:
        k = b / tout
        sc *= 0.85 + 0.15 * k
        al *= k
    return sc, al


def fmt_num(v, prefix=""):
    return prefix + f"{int(round(v)):,}"


# ---------------------------------------------------------------- cards
class Card:
    """a card drawn per frame by draw(t_local) -> PIL RGBA; cached when static"""
    W_, H_ = 760, 330

    def __init__(self, t0, t1, cx=540, cy=CARD_Y, rot=0.0):
        self.t0, self.t1, self.cx, self.cy, self.rot = t0, t1, cx, cy, rot
        self._static = None

    def draw(self, u):
        raise NotImplementedError

    def static(self):
        return False

    def layer(self, t):
        sc, al = enter_exit(t, self.t0, self.t1)
        if al <= 0:
            return None
        if self.static():
            if self._static is None:
                self._static = shadowed(self.draw(1e9))
            lay = self._static
        else:
            lay = shadowed(self.draw(t - self.t0))
        lay = transform(lay, sc, self.rot, al)
        if lay is None:
            return None
        h, w = lay.shape[:2]
        return lay, (int(self.cx - w / 2), int(self.cy - h / 2))


def card_base(w, h, title):
    im = rounded(w, h, 30, (255, 255, 255, 250))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((26, 22, 26 + F(30).getlength(title) + 34, 70), 14, fill=INK)
    text_c(d, (43, 47), title, F(30), YEL, "lm")
    return im, d


class Counter(Card):
    """money: number counts up while a bar graph climbs"""

    def __init__(self, t0, t1, title, value, prefix="$", bars=7):
        super().__init__(t0, t1)
        self.title, self.value, self.prefix, self.bars = title, value, prefix, bars

    def draw(self, u):
        k = ease_out((u - 0.15) / 1.6)
        im, d = card_base(self.W_, self.H_, self.title)
        num = fmt_num(self.value * k, self.prefix)
        text_c(d, (36, 190), num, F(86), INK, "lm")
        # bars, right side
        bx, by, bw, gap, top = 508, 290, 24, 10, 110
        for i in range(self.bars):
            g = ease_out((u - 0.15 - i * 0.12) / 0.5)
            hh = (by - top) * (0.22 + 0.78 * (i + 1) / self.bars) * g
            if hh > 1:
                d.rounded_rectangle((bx + i * (bw + gap), by - hh, bx + i * (bw + gap) + bw, by), 5,
                                    fill=GRN if i == self.bars - 1 else (40, 40, 44))
        if k > 0.98:  # arrow up once it lands
            ax = bx + (self.bars - 1) * (bw + gap) + bw / 2
            d.polygon([(ax, 58), (ax + 24, 94), (ax - 24, 94)], fill=GRN)
        return im


class Graph(Card):
    """numbers: a line that shoots up, with a counter"""

    def __init__(self, t0, t1, title, value, xlab=("DAY 1", "DAY 7")):
        super().__init__(t0, t1)
        self.title, self.value, self.xlab = title, value, xlab

    def draw(self, u):
        k = ease_out((u - 0.15) / 1.7)
        im, d = card_base(self.W_, self.H_, self.title)
        text_c(d, (self.W_ - 34, 47), fmt_num(self.value * k), F(46), INK, "rm")
        x0, x1, y0, y1 = 44, self.W_ - 44, 285, 100
        d.line((x0, y0, x1, y0), fill=(200, 200, 205), width=4)
        pts = []
        n = 40
        for i in range(int(n * k) + 1):
            x = i / n
            pts.append((x0 + (x1 - x0) * x, y0 - (y0 - y1) * (x ** 3.2)))
        if len(pts) > 1:
            d.line(pts, fill=GRN, width=10, joint="curve")
            px, py = pts[-1]
            d.ellipse((px - 11, py - 11, px + 11, py + 11), fill=GRN, outline=INK, width=4)
        f = F(24)
        text_c(d, (x0, y0 + 24), self.xlab[0], f, (120, 120, 128), "lm")
        text_c(d, (x1, y0 + 24), self.xlab[1], f, (120, 120, 128), "rm")
        return im


class Versus(Card):
    def __init__(self, t0, t1, left, right):
        super().__init__(t0, t1)
        self.left, self.right = left, right

    def static(self):
        return True

    def draw(self, u):
        w, h = self.W_, 250
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w // 2 - 14, h - 1), 28, fill=YEL + (255,))
        d.rounded_rectangle((w // 2 + 14, 0, w - 1, h - 1), 28, fill=(255, 255, 255, 250))
        room = w // 2 - 14 - 62 - 16  # each half minus the VS circle and a margin
        for (txt, sub), cx in ((self.left, 16 + room / 2), (self.right, w - 16 - room / 2)):
            size = 66 if len(txt) < 7 else 46
            while F(size).getlength(txt) > room and size > 24:  # fit beside the VS circle
                size -= 2
            ss = 26
            while F(ss).getlength(sub) > room and ss > 16:
                ss -= 1
            text_c(d, (cx, 108), txt, F(size), INK)
            text_c(d, (cx, 178), sub, F(ss), (70, 70, 76))
        d.ellipse((w // 2 - 54, h // 2 - 54, w // 2 + 54, h // 2 + 54), fill=RED, outline=(255, 255, 255), width=7)
        text_c(d, (w // 2, h // 2 + 2), "VS", F(46, True), (255, 255, 255))
        return im


class Slots(Card):
    """fill-in-the-blank: "I GO [_][_][_] %"; digits pop into the slots at `fill`"""

    def __init__(self, spans, lead, answer, tail, fill):
        super().__init__(spans[0][0], spans[-1][1])
        self.spans, self.lead, self.answer, self.tail, self.fill = spans, lead, answer, tail, fill

    def layer(self, t):
        for a, b in self.spans:
            if a <= t < b:
                self.t0, self.t1 = a, b
                return super().layer(t)
        return None

    def draw(self, u):
        t = self.t0 + u
        w, h = self.W_, 230
        im = rounded(w, h, 30, (255, 255, 255, 250))
        d = ImageDraw.Draw(im)
        f = F(92)
        n = len(self.answer)
        sw, sg = 108, 16
        lw, tw = f.getlength(self.lead + " "), f.getlength(" " + self.tail)
        x = (w - (lw + n * sw + (n - 1) * sg + tw)) / 2
        text_c(d, (x, h / 2), self.lead, f, INK, "lm")
        x += lw
        for i, ch in enumerate(self.answer):
            k = (t - self.fill - i * 0.09) / 0.22
            box = (x, 38, x + sw, h - 38)
            d.rounded_rectangle(box, 16, fill=YEL if k >= 0 else (236, 236, 240), outline=INK, width=6)
            if k >= 0:
                s = 0.6 + 0.4 * back_out(k)
                ff = F(int(96 * min(s, 1.25)))
                text_c(d, (x + sw / 2, h / 2 + 2), ch, ff, INK)
            else:
                d.line((x + 22, h - 66, x + sw - 22, h - 66), fill=(150, 150, 156), width=7)
            x += sw + sg
        text_c(d, (x - sg + tw - f.getlength(self.tail), h / 2), self.tail, f, INK, "lm")
        return im


class Stat(Card):
    """the one stat card, on the reveal: yellow, big number, label"""

    def __init__(self, t0, t1, big, small):
        super().__init__(t0, t1, cy=CARD_Y - 10, rot=-3)
        self.big, self.small = big, small

    def static(self):
        return True

    def draw(self, u):
        fb = F(132 if len(self.big) <= 8 else 104)
        fs = F(36)
        w = int(max(fb.getlength(self.big), fs.getlength(self.small)) + 90)
        im = rounded(w, 270, 32, YEL + (255,), border=INK, bw=8)
        d = ImageDraw.Draw(im)
        text_c(d, (w / 2, 120), self.big, fb, INK)
        text_c(d, (w / 2, 220), self.small, fs, INK)
        return im


class Broll(Card):
    def __init__(self, t0, t1, img, rot, cx):
        super().__init__(t0, t1, cx=cx, rot=rot)
        self.img = img

    def static(self):
        return True

    def draw(self, u):
        w = 640
        im = self.img.resize((w, round(self.img.height * w / self.img.width)), Image.LANCZOS)
        b = 12
        card = rounded(w + 2 * b, im.height + 2 * b, 22, (255, 255, 255, 255))
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 14, fill=255)
        card.paste(im, (b, b), m)
        return card

    def layer(self, t):
        if not (self.t0 <= t < self.t1):
            return None
        if self._static is None:
            self._static = shadowed(self.draw(0), r=22, off=14)
        a, b = t - self.t0, self.t1 - t
        dx = (1 - ease_out(a / 0.3)) * 700  # slides in from the right
        al = min(1, a / 0.08, b / 0.18)
        sc = 1.0 if b >= 0.18 else 0.9 + 0.1 * b / 0.18
        lay = transform(self._static, sc, self.rot + (1 - ease_out(a / 0.3)) * 8, al)
        if lay is None:
            return None
        h, w = lay.shape[:2]
        return lay, (int(self.cx + dx - w / 2), int(self.cy - h / 2))


class Pill(Card):
    """WAIT FOR IT: red pill that pulses"""

    def __init__(self, t0, t1, text="WAIT FOR IT", cy=CARD_Y + 40):
        super().__init__(t0, t1, cy=cy)
        self.text = text

    def static(self):
        return True

    def draw(self, u):
        f = F(58, True)
        w = int(f.getlength(self.text) + 150)
        im = rounded(w, 112, 56, RED + (255,), border=(255, 255, 255), bw=7)
        d = ImageDraw.Draw(im)
        text_c(d, (w / 2 + 26, 58), self.text, f, (255, 255, 255))
        d.ellipse((34, 34, 78, 78), outline=(255, 255, 255), width=7)
        d.line((56, 44, 56, 58, 66, 64), fill=(255, 255, 255), width=6)
        return im

    def layer(self, t):
        r = super().layer(t)
        if r is None:
            return None
        lay, (x, y) = r
        p = 1 + 0.045 * math.sin((t - self.t0) * 2 * math.pi * 2.2)
        lay2 = transform(lay, p)
        return lay2, (x, y)


class EndQ(Card):
    def __init__(self, t0, t1, q):
        super().__init__(t0, t1, cy=CARD_Y + 20)
        self.q = q

    def static(self):
        return True

    def draw(self, u):
        fq, fh = F(50), F(30)
        words, lines, cur = self.q.split(), [], ""
        for wd in words:
            nxt = (cur + " " + wd).strip()
            if fq.getlength(nxt) > 760 and cur:
                lines.append(cur)
                cur = wd
            else:
                cur = nxt
        lines.append(cur)
        w = int(max(fq.getlength(l) for l in lines) + 80)
        w = max(w, 420)
        h = 96 + 62 * len(lines)
        im = rounded(w, h, 30, (255, 255, 255, 252))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((w / 2 - 150, 20, w / 2 + 150, 66), 14, fill=INK)
        text_c(d, (w / 2 - 14, 44), "COMMENT", fh, YEL)
        d.polygon([(w / 2 + 96, 34), (w / 2 + 124, 34), (w / 2 + 110, 56)], fill=YEL)
        for i, l in enumerate(lines):
            text_c(d, (w / 2, 106 + 62 * i), l, fq, INK)
        return im


# ---------------------------------------------------------------- outline cutout intro
def person_masks(src, ss, x, y, cw, ch, n, W, H):
    """segment the first n frames of the opening shot (same crop as the video); masks at W x H"""
    import mediapipe as mp
    from mediapipe.tasks.python import BaseOptions
    from mediapipe.tasks.python import vision
    sw, sh = 540, 960
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", src, "-frames:v", str(n),
                          "-vf", f"crop={cw}:{ch}:{x}:{y},scale={sw}:{sh}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, np.uint8).reshape(-1, sh, sw, 3)
    opts = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=SEG_MODEL),
                                        output_category_mask=True)
    out = []
    with vision.ImageSegmenter.create_from_options(opts) as seg:
        for fr in frames:
            r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr)))
            m = (r.category_mask.numpy_view() != 0).astype(np.uint8)
            m = cv2.resize(m * 255, (sw, sh), interpolation=cv2.INTER_LINEAR)
            # keep the big blobs only (drop specks)
            k, lab, st, _ = cv2.connectedComponentsWithStats((m > 127).astype(np.uint8))
            keep = np.zeros_like(m)
            for i in range(1, k):
                if st[i, cv2.CC_STAT_AREA] > 0.03 * sw * sh:
                    keep[lab == i] = 255
            keep = cv2.GaussianBlur(keep, (0, 0), 2)
            out.append(cv2.resize(keep, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255)
    while len(out) < n:
        out.append(out[-1])
    return out


class Cutout:
    """0-INTRO s: everything but the speaker darkened, speaker outlined in white; fades out"""

    def __init__(self, masks, fps, zoom_fn, W, H, length=INTRO):
        self.masks, self.fps, self.zoom, self.W, self.H, self.len = masks, fps, zoom_fn, W, H, length

    def layer(self, t):
        fi = int(round(t * self.fps))
        if fi >= len(self.masks) or t >= self.len:
            return None
        fo = min(0.3, self.len * 0.4)
        k = 1.0 if t < self.len - fo else max(0.0, (self.len - t) / fo)
        m = self.masks[fi]
        z = self.zoom(t)
        if abs(z - 1) > 1e-4:  # follow the video zoom (scale about the centre)
            M = np.float32([[z, 0, self.W / 2 * (1 - z)], [0, z, self.H / 2 * (1 - z)]])
            m = cv2.warpAffine(m, M, (self.W, self.H), flags=cv2.INTER_LINEAR)
        mb = (m > 0.5).astype(np.uint8)
        ring = cv2.dilate(mb, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))).astype(np.float32)
        ring = cv2.GaussianBlur(ring, (0, 0), 1.2)
        ring = np.clip(ring - m, 0, 1)
        glow = cv2.GaussianBlur(ring, (0, 0), 9) * 0.6
        dark = (1 - np.clip(ring + m, 0, 1)) * 0.7
        lay = np.zeros((self.H, self.W, 4), np.float32)
        # dark tint (premultiplied: rgb 0) + white outline + white glow
        a_line = np.clip(ring + glow, 0, 1)
        lay[..., 3] = np.clip(dark + a_line - dark * a_line, 0, 1)
        lay[..., :3] = a_line[..., None]
        return lay * k, (0, 0)


# ---------------------------------------------------------------- plan
def broll_frame(src, sec):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sec:.3f}", "-i", src, "-frames:v", "1",
                          "-vf", "scale=1280:720", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (1280, 720), raw).convert("RGBA")


class FX:
    def __init__(self, spec, dur, map_time, src):
        fx = spec["fx"]
        mt = lambda t: map_time(t, spec["segs"])
        self.cards, self.events, self.punches = [], [], [(0.0, 0.08)]
        self.under = None
        self.events.append(("impact_soft", 0.0))
        simple = fx.get("simple", True)  # user feedback: graphs yes, clutter no
        self.ask = [0.2, 3.0, fx["ask"]] if fx.get("ask") and not simple else None
        c = fx.get("card")
        if c:
            t0, t1 = 0.45, 3.9
            kind = c["type"]
            if kind == "counter":
                self.cards.append(Counter(t0, t1, c["title"], c["value"], c.get("prefix", "$")))
            elif kind == "graph":
                self.cards.append(Graph(t0, t1, c["title"], c["value"], tuple(c.get("xlab", ("DAY 1", "DAY 7")))))
            elif kind == "versus":
                self.cards.append(Versus(t0, t1, c["left"], c["right"]))
            elif kind == "slots":  # comes back at "wait", fills on "reveal"
                w, f = mt(fx["wait"]), mt(fx["reveal"])
                self.cards.append(Slots([(t0, t1), (w, f + 1.1)], c["lead"], c["answer"], c["tail"], f))
                self.events += [("whoosh", w)] + [("pop", f + 0.05 + i * 0.09) for i in range(len(c["answer"]))]
            self.events += [("pop", t0), ("whoosh", t1 - 0.15)]
            self.punches.append((t0, 0.035))
        rots = [-4, 3.5, -2.5]
        for i, (a, b, sec) in enumerate([] if simple else fx.get("broll", [])):
            ta, tb = mt(a), mt(b)
            self.cards.append(Broll(ta, tb, broll_frame(src, sec), rots[i % 3], 540))
            self.events += [("whoosh", ta - 0.05), ("whoosh_out", tb - 0.18)]
        if fx.get("wait") is not None:
            w, r = mt(fx["wait"]), mt(fx["reveal"])
            slots = c is not None and c["type"] == "slots"
            if not simple:
                self.cards.append(Pill(w, r, cy=CARD_Y - 190 if slots else CARD_Y + 40))
                self.events += [("riser", w, r)]
            self.events += [("impact", r)]
            self.punches.append((r, 0.06))
            if fx.get("stat"):
                ts = mt(fx["stat_t"]) if fx.get("stat_t") else r
                self.cards.append(Stat(ts, min(ts + 2.6, dur - 2.95), *fx["stat"]))
                self.events.append(("pop", ts + 0.02))
        if fx.get("end_q") and not simple:
            e0 = dur - 2.9
            self.cards.append(EndQ(e0, dur, fx["end_q"]))
            self.events.append(("whoosh", e0 - 0.05))

    def zoom(self, t):
        z = 1 + 0.005 * min(t, 5)
        for c, a in self.punches:
            if t >= c:
                z += a * max(0, 1 - (t - c) / 0.35) ** 2
        return z

    def punch_expr(self):
        return "+".join(f"gte(t,{c:.4f})*{a}*pow(max(0,1-(t-{c:.4f})/0.35),2)" for c, a in self.punches) or "0"

    def setup_cutout(self, src, ss, x, y, cw, ch, fps, W, H, lead=0.0, shot_len=INTRO):
        """masks for the opening shot only (held first frame for `lead` s); ends with the shot"""
        length = min(INTRO, shot_len)
        hold = int(round(lead * fps))
        n = int(length * fps) + 1
        m = person_masks(src, ss, x, y, cw, ch, max(1, n - hold), W, H)
        self.under = Cutout([m[0]] * hold + m, fps, self.zoom, W, H, length)

    def layers(self, t):
        under = self.under.layer(t) if self.under is not None else None
        top = [r for r in (c.layer(t) for c in self.cards) if r is not None]
        return under, top

    # ------------------------------------------------------------ sound
    def sfx_wav(self, dur, path):
        n = int(dur * SR) + SR
        out = np.zeros(n, np.float32)
        rng = np.random.default_rng(7)
        for ev in self.events:
            kind, t = ev[0], ev[1]
            if kind == "riser":
                s = riser(ev[2] - t, rng)
            else:
                s = {"whoosh": lambda: whoosh(rng), "whoosh_out": lambda: whoosh(rng, 0.3, 0.5),
                     "pop": pop, "impact": impact, "impact_soft": lambda: impact() * 0.45}[kind]()
            i = int(max(t, 0) * SR)
            j = min(n, i + len(s))
            out[i:j] += s[:j - i]
        out = out[:int(dur * SR)]
        pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
        with wave.open(path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(pcm.tobytes())
        return path


def db(x):
    return 10 ** (x / 20)


def lowpass_sweep(x, f0, f1):
    """one-pole lowpass with a cutoff that sweeps f0 -> f1 (log)"""
    n = len(x)
    fc = f0 * (f1 / f0) ** np.linspace(0, 1, n)
    a = 1 - np.exp(-2 * np.pi * fc / SR)
    y = np.empty(n, np.float32)
    acc = 0.0
    for i in range(n):
        acc += a[i] * (x[i] - acc)
        y[i] = acc
    return y


def norm(x, peak_db):
    m = np.max(np.abs(x)) or 1
    return (x / m * db(peak_db)).astype(np.float32)


def whoosh(rng, d=0.42, peak=0.62):
    n = int(d * SR)
    t = np.linspace(0, 1, n)
    x = rng.standard_normal(n).astype(np.float32)
    up = lowpass_sweep(x, 400, 5000)
    hp = up - lowpass_sweep(up, 150, 150)
    env = np.sin(np.pi * t ** 0.6) ** 2
    return norm(hp * env, -21) * (peak / 0.62)


def pop():
    d = 0.1
    t = np.arange(int(d * SR)) / SR
    f = 950 * np.exp(-t * 18) + 280
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 38)
    return norm(s, -19)


def riser(d, rng):
    d = max(d, 0.3)
    n = int(d * SR)
    t = np.linspace(0, 1, n)
    x = rng.standard_normal(n).astype(np.float32)
    nz = lowpass_sweep(x, 250, 7000)
    f = 180 * (5.0 ** t)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35
    env = t ** 2.2
    return norm((nz + tone) * env, -23)


def impact():
    d = 0.9
    t = np.arange(int(d * SR)) / SR
    f = 48 + 70 * np.exp(-t * 14)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.5)
    rng = np.random.default_rng(3)
    click = rng.standard_normal(len(t)) * np.exp(-t * 60)
    click = lowpass_sweep(click.astype(np.float32), 3000, 1200)
    return norm(body + 0.5 * click, -14)
