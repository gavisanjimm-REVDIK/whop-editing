"""deagzzz text styles (DEAGZZZ_TEXT_STYLES.md, 11 styles) rendered with PIL + numpy.

Spec numbers are px at a 1440 wide frame; our box is 1080 wide so everything is scaled by S = 0.75.
Layer order (back -> front): back shadows -> glows -> under_fill shadow -> stroke2/stroke -> fill
(gradient + evolving turbulence + bevel/rim) -> finish soften.  Static layers are built once per text;
each frame only redoes the turbulence fill, the reveal (word fade / typewriter), flicker and the transform.
"""
import json, math, os, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.environ.get("TL_WORK", "/tmp/claude-0/s/472689347689/scratchpad")
FD = os.path.join(SCR, "fonts")
FONTS = (os.path.join(FD, "LEMONMILK-Bold.otf"), os.path.join(FD, "LEMONMILK-BoldItalic.otf"))
S = 0.75


def _load():
    txt = open(os.path.join(HERE, "DEAGZZZ_TEXT_STYLES.md"), encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"### deagzzz_(\w+).*?```json\s*(\{.*?\})\s*```", txt, re.S):
        out[m.group(1)] = json.loads(m.group(2))
    return out


STYLES = _load()
assert len(STYLES) == 11, sorted(STYLES)
CAPTION_STYLES = ["yellow_shine", "pink_italic", "cyan_italic", "white_yellow_accent"]
PUNCT = set("?!*")
_fc = {}


def font(size, italic):
    k = (size, italic)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTS[1 if italic else 0], size)
    return _fc[k]


def rgb(h):
    return np.array([int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)], np.float32)


def blur(m, sigma):
    if sigma < 0.3:
        return m
    im = Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(sigma)), np.float32) / 255.0


def morph(m, px, grow=True):
    n = int(round(px))
    if n < 1:
        return m
    im = Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8))
    f = ImageFilter.MaxFilter if grow else ImageFilter.MinFilter
    return np.asarray(im.filter(f(2 * n + 1)), np.float32) / 255.0


def shift(m, dx, dy):
    dx, dy = int(round(dx)), int(round(dy))
    out = np.zeros_like(m)
    h, w = m.shape[:2]
    ys, yd = (slice(0, h - dy), slice(dy, h)) if dy >= 0 else (slice(-dy, h), slice(0, h + dy))
    xs, xd = (slice(0, w - dx), slice(dx, w)) if dx >= 0 else (slice(-dx, w), slice(0, w + dx))
    out[yd, xd] = m[ys, xs]
    return out


def over(dr, da, c, a):
    """premultiplied src-over in place.  c: (3,) or (h,w,3); a: (h,w)."""
    a = np.clip(a, 0, 1)
    dr *= (1 - a)[..., None]
    dr += np.asarray(c, np.float32) * a[..., None]
    da *= (1 - a)
    da += a


def add(dr, da, c, a):
    a = np.clip(a, 0, 1)
    dr += np.asarray(c, np.float32) * a[..., None]
    np.minimum(dr, 255 * np.maximum(da, a)[..., None], out=dr)
    np.maximum(da, a, out=da)


def merge(base, ov):
    """deep-merge slot overrides into a style."""
    out = dict(base)
    for k, v in ov.items():
        out[k] = v
    return out


class DText:
    """One piece of deagzzz text.

    lines: list of lines, each a list of words.  accent: set of (line, word) for the accent slot.
    word_t: per word reveal time (local s) for word_fade; None -> word_stagger_s.  life: on-screen seconds.
    """

    def __init__(self, lines, style, life=2.0, size_mul=1.0, accent=None, word_t=None, seed=0, max_w=980,
                 entry=None):
        self.st = st = STYLES[style]
        self.name = style
        self.life = max(0.2, life)
        self.seed = seed
        self.word_t = word_t
        self.an = dict(st["animation"])
        if entry:
            self.an["entry"] = entry
        f = st["font"]
        lines = [[w.upper() for w in l] for l in lines if l]
        accent = accent or set()
        size = f["size"] * S * size_mul
        trk, gap_em = f["tracking_em"], f.get("word_gap_em", 0)
        it = f["italic"]

        def line_w(ws, sz):
            fo = font(int(round(sz)), it)
            tot = 0.0
            for w in ws:
                tot += sum(fo.getlength(c) for c in w) + trk * sz * max(len(w) - 1, 0)
            return (tot + (fo.getlength(" ") + gap_em * sz + trk * sz) * (len(ws) - 1)) * f.get("stretch_x", 1)

        widest = max(line_w(l, size) for l in lines)
        if widest > max_w:
            size *= max_w / widest
        self.size = sz = int(round(size))
        fo = font(sz, it)
        asc, desc = fo.getmetrics()
        lh = sz * f["line_height"]
        P = int(70 + sz * 0.6)
        sx = f.get("stretch_x", 1)
        W = int(max(line_w(l, sz) for l in lines) / sx) + 2 * P + int(sz * 0.4)
        H = int(lh * (len(lines) - 1) + asc + desc) + 2 * P
        self.P = P

        # --- slot assignment per char
        mode = st.get("color_mode", "uniform")
        nwords = sum(len(l) for l in lines)

        def slot_of(li, wi, ci, word, gidx, gchar, nchars):
            ch = word[ci]
            if mode == "uniform":
                return "base"
            if mode == "accent_last_word":
                return "accent" if (li, wi) in accent else "base"
            if mode == "split_two":
                return "slot_a" if gchar < st.get("split_ratio", 0.5) * nchars else "slot_b"
            if mode == "two_line_dual":
                if ch in PUNCT:
                    return "punct"
                return "line0" if (li == 0 and len(lines) > 1) or (len(lines) == 1 and gidx < nwords / 2) else "line1"
            if mode == "flag_tricolor_two_line":
                if li == 0 and len(lines) > 1:
                    return "line0"
                if (li, wi) in accent or (not accent and wi == len(lines[li]) - 1):
                    return "tri%d" % min(2, int(3 * ci / max(1, len(word))))
                return "plain"
            return "base"

        nchars = sum(len(w) for l in lines for w in l)
        masks = {}
        self.chars = []   # (line, x0, x1, word index)
        self.words = []   # (line, x0, x1)
        lay = Image.new("L", (W, H), 0)
        gidx = gchar = 0
        self.line_y = []
        for li, l in enumerate(lines):
            x = P + (W - 2 * P - line_w(l, sz) / sx) / 2
            ytop = P + li * lh
            self.line_y.append((ytop, ytop + asc + desc))
            for wi, w in enumerate(l):
                wx0 = x
                for ci, c in enumerate(w):
                    s = slot_of(li, wi, ci, w, gidx, gchar, nchars)
                    if s not in masks:
                        masks[s] = Image.new("L", (W, H), 0)
                    ImageDraw.Draw(masks[s]).text((x, ytop), c, font=fo, fill=255)
                    adv = fo.getlength(c)
                    self.chars.append((li, x, x + adv, gidx))
                    x += adv + trk * sz
                    gchar += 1
                self.words.append((li, wx0, x))
                x += fo.getlength(" ") + gap_em * sz
                gidx += 1
        sk = f.get("skew_deg", 0) + (0 if not it else 0)
        out = {}
        for s, im in masks.items():
            if sx != 1:
                im = im.resize((int(W * sx), H), Image.LANCZOS).crop((int((W * sx - W) / 2), 0, int((W * sx - W) / 2) + W, H))
            if abs(sk) > 0.01:
                k = math.tan(math.radians(sk))
                im = im.transform(im.size, Image.AFFINE, (1, k, -k * H / 2, 0, 1, 0), Image.BICUBIC)
            m = np.asarray(im, np.float32) / 255.0
            m = blur(m, f.get("edge_blur_px", 0) * S * 0.5)
            m = np.clip(m, 0, 1) ** f.get("alpha_gamma", 1.0)
            out[s] = m
        self.masks = out
        self.W, self.H = W, H
        self.mask = np.clip(sum(out.values()), 0, 1)
        self._build_static()
        self._build_labels()
        self._noise = {}

    # ------------------------------------------------------------------ slot params
    def slot(self, s):
        st = self.st
        base = {"fill": st["palette"]["fill"], "glow_color": st["palette"].get("glow_color", "#ffffff"),
                "glow_scale": st["palette"].get("glow_scale", 1.0), "stroke": st.get("stroke"),
                "stroke2": st.get("stroke2"), "bevel": st.get("bevel"),
                "turbulence": (st.get("texture") or {}).get("turbulence")}
        return merge(base, st.get("slots", {}).get(s, {}))

    def _grad(self, fill):
        H, W = self.H, self.W
        if fill["type"] == "solid":
            return np.broadcast_to(rgb(fill["color"]), (H, W, 3)).astype(np.float32)
        stops = [(p, rgb(c)) for p, c in fill["stops"]]
        g = np.zeros(H, np.float32)
        for y0, y1 in self.line_y:  # gradient over each line's text box (cap band)
            a0, a1 = int(y0 + self.size * 0.14), int(y1 - self.size * 0.2)
            rows = np.arange(H)
            sel = (rows >= y0 - self.size * 0.3) & (rows <= y1 + self.size * 0.3)
            g[sel] = np.clip((rows[sel] - a0) / max(1, a1 - a0), 0, 1)
        col = np.zeros((H, 3), np.float32)
        for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
            k = np.clip((g - p0) / max(p1 - p0, 1e-5), 0, 1)[:, None]
            sel = ((g >= p0) & (g <= p1))[:, None]
            col = np.where(sel, c0 + (c1 - c0) * k, col)
        return np.broadcast_to(col[:, None, :], (H, W, 3)).astype(np.float32)

    def _build_static(self):
        st, H, W, m = self.st, self.H, self.W, self.mask
        shadows = st.get("shadow", [])
        back_r, back_a = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
        for sh in shadows:
            if sh.get("layer", "back") != "back":
                continue
            mm = morph(m, sh.get("spread", 0) * S)
            mm = blur(shift(mm, sh["dx"] * S, sh["dy"] * S), sh["blur"] * S * 0.5)
            over(back_r, back_a, rgb(sh["color"]), mm * sh["opacity"])
        # glows (per slot so "inherit" picks the slot glow colour)
        glow_r, glow_a = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
        for gi, g in enumerate(st.get("glow", [])):
            for s, sm in self.masks.items():
                p = self.slot(s)
                c = p["glow_color"] if g["color"] == "inherit" else g["color"]
                a = blur(sm, g["radius"] * S * 0.6) * g["opacity"] * p.get("glow_scale", 1.0) * 1.15
                (add if g.get("blend") == "add" else over)(glow_r, glow_a, rgb(c), a)
            for sh in shadows:
                if sh.get("layer") == "mid" and gi == 0:
                    mm = blur(shift(m, sh["dx"] * S, sh["dy"] * S), sh["blur"] * S * 0.5)
                    over(glow_r, glow_a, rgb(sh["color"]), mm * sh["opacity"])
        under_r, under_a = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
        for sh in shadows:
            if sh.get("layer") == "under_fill":
                mm = blur(shift(m, sh["dx"] * S, sh["dy"] * S), sh["blur"] * S * 0.5)
                over(under_r, under_a, rgb(sh["color"]), mm * sh["opacity"] * (1 - m))
        # strokes
        str_r, str_a = np.zeros((H, W, 3), np.float32), np.zeros((H, W), np.float32)
        for key in ("stroke2", "stroke"):
            for s, sm in self.masks.items():
                k = self.slot(s).get(key)
                if not k or not k.get("enabled", True):
                    continue
                wpx = k["width"] * S
                grow = {"outside": wpx, "center": wpx * 0.65, "inner": 0}.get(k.get("position", "outside"), wpx)
                sm2 = blur(sm, 0.6) if grow < 1 else sm
                mm = morph(sm2, max(grow, 0.6)) if grow >= 0.5 else np.clip(blur(sm, max(grow, 0.4) + 0.3) * 1.8, 0, 1)
                mm = blur(mm, k.get("softness", 0) * S * 0.5)
                over(str_r, str_a, rgb(k["color"]), mm)
        self.L_back = (back_r, back_a)
        self.L_glow = (glow_r, glow_a)
        self.L_under = (under_r, under_a)
        self.L_stroke = (str_r, str_a)
        # fill: base gradient + bevel terms (fill' = fill * (1 - K) + C)
        self.fill_base = np.zeros((H, W, 3), np.float32)
        K = np.zeros((H, W), np.float32)
        C = np.zeros((H, W, 3), np.float32)
        self.turb = []
        for s, sm in self.masks.items():
            p = self.slot(s)
            sel = sm > 0.002
            self.fill_base[sel] = self._grad(p["fill"])[sel]
            tb = p.get("turbulence")
            if tb and tb.get("enabled"):
                self.turb.append((sm, tb))
            bv = p.get("bevel")
            if not bv or not bv.get("enabled"):
                continue
            hgt = blur(sm, max(1.0, bv["radius"] * S * 0.7))
            gy, gx = np.gradient(hgt)
            mag = np.sqrt(gx * gx + gy * gy)
            mx = np.percentile(mag[sm > 0.5], 98) if (sm > 0.5).any() else 1
            a = math.radians(bv["angle_deg"])
            lx, ly = math.cos(a), -math.sin(a)           # towards the light (image coords, y down)
            shade = -(gx * lx + gy * ly) / max(mx, 1e-5)  # outward normal . light
            hi = np.clip(shade, 0, 1) ** (1 / bv.get("specular_power", 1.6) + 0.4) * bv["highlight_strength"] * sm
            lo = np.clip(-shade, 0, 1) * bv["shadow_strength"] * sm
            rim = np.clip(sm - morph(sm, bv.get("inner_rim_width", 2.2) * S, grow=False), 0, 1)
            rim = blur(rim, 0.6) * bv.get("inner_rim_strength", 0) * 1.4
            for kk, cc in ((hi, bv["highlight_color"]), (lo, bv["shadow_color"]), (rim, bv.get("inner_rim_color", "#ffffff"))):
                kk = np.clip(kk, 0, 0.95)
                C *= (1 - kk)[..., None]
                C += rgb(cc) * kk[..., None]
                K = 1 - (1 - K) * (1 - kk)
        self.K, self.C = K, C
        fin = st.get("finish", {})
        self.soften = fin.get("edge_soften_px", 0) * S * 0.6
        self.bleed = fin.get("chroma_bleed", 0) * S * 0.5
        flick = (st.get("texture") or {}).get("flicker")
        self.flicker = flick if flick and flick.get("enabled") else None
        # pre-merge the static stack when nothing flickers
        r, a = back_r.copy(), back_a.copy()
        if not self.flicker:
            over(r, a, glow_r / np.maximum(glow_a, 1e-4)[..., None], glow_a)
        self.S_below = (r, a)
        r2, a2 = under_r.copy(), under_a.copy()
        over(r2, a2, str_r / np.maximum(str_a, 1e-4)[..., None], str_a)
        self.S_mid = (r2, a2)
        self.static_fill = None if self.turb else self._fill(0.0)

    def _build_labels(self):
        H, W = self.H, self.W
        rows = np.arange(H)
        cent = np.array([(a + b) / 2 for a, b in self.line_y])
        line_of = np.abs(rows[:, None] - cent[None, :]).argmin(1)
        cols = np.arange(W)
        wl = np.zeros((len(self.line_y), W), np.int32)
        cl = np.zeros((len(self.line_y), W), np.int32)
        for li in range(len(self.line_y)):
            ws = [(i, (x0 + x1) / 2) for i, (l, x0, x1) in enumerate(self.words) if l == li]
            cs = [(i, (x0 + x1) / 2) for i, (l, x0, x1, _) in enumerate(self.chars) if l == li]
            wl[li] = [ws[k][0] for k in np.abs(cols[:, None] - np.array([c for _, c in ws])[None]).argmin(1)]
            cl[li] = [cs[k][0] for k in np.abs(cols[:, None] - np.array([c for _, c in cs])[None]).argmin(1)]
        self.wlab = wl[line_of]
        self.clab = cl[line_of]

    # ------------------------------------------------------------------ per-frame
    def _noise_field(self, tb, k):
        key = (id(tb), k)
        if key not in self._noise:
            rs = np.random.RandomState(tb.get("seed", 0) * 1000 + k + self.seed * 7)
            H, W = self.H, self.W
            sc = max(8.0, tb["scale_px"] * S)
            n = np.zeros((H, W), np.float32)
            amp, tot = 1.0, 0.0
            for o in range(int(tb.get("octaves", 2))):
                gw, gh = max(2, int(W / sc * 2 ** o) + 3), max(2, int(H / sc * 2 ** o) + 3)
                g = rs.rand(gh, gw).astype(np.float32)
                im = Image.fromarray((g * 255).astype(np.uint8)).resize((W + 2 * int(sc), H + 2 * int(sc)), Image.BICUBIC)
                n += np.asarray(im, np.float32)[:H, :W] / 255.0 * amp
                tot += amp
                amp *= 0.5
            self._noise[key] = n / tot
            if len(self._noise) > 24:
                self._noise.pop(next(iter(self._noise)))
        return self._noise[key]

    def _turb(self, tb, t):
        ph = t * tb.get("evolution_hz", 1.0) + tb.get("phase_offset", 0) / (2 * math.pi)
        k = int(math.floor(ph))
        f = ph - k
        f = f * f * (3 - 2 * f)
        n = self._noise_field(tb, k) * (1 - f) + self._noise_field(tb, k + 1) * f
        dvx, dvy = tb.get("drift_vx", 0) * S * t, tb.get("drift_vy", 0) * S * t
        if dvx or dvy:
            n = np.roll(np.roll(n, int(dvy) % self.H, 0), int(dvx) % self.W, 1)
        n = np.clip(0.5 + (n - 0.5) * 2.6 + tb.get("bias", 0), 0, 1)
        return n

    def _fill(self, t):
        fill = self.fill_base.copy()
        for sm, tb in self.turb:
            n = self._turb(tb, t)
            tex = rgb(tb["color_lo"]) + (rgb(tb["color_hi"]) - rgb(tb["color_lo"])) * n[..., None]
            k = (tb["strength"] * (sm > 0.002))[..., None]
            fill = fill * (1 - k) + tex * k
        fill = fill * (1 - self.K)[..., None] + self.C
        return fill

    def reveal(self, t):
        an = self.an
        e = an.get("entry", "fade")
        if e == "word_fade":
            n = len(self.words)
            ts = self.word_t if getattr(self, "word_t", None) is not None else [i * an.get("word_stagger_s", 0.12) for i in range(n)]
            aw = np.clip((t - np.asarray(ts)) / max(an.get("word_fade_s", 0.1), 1e-3), 0, 1).astype(np.float32)
            return aw[self.wlab], 1.0
        if e == "typewriter":
            n = len(self.chars)
            ts = np.arange(n) * an.get("char_stagger_s", 0.06)
            ac = np.clip((t - ts) / max(an.get("char_fade_s", 0.06), 1e-3), 0, 1).astype(np.float32)
            return ac[self.clab], 1.0
        return None, float(np.clip(t / max(an.get("fade_in_s", 0.08), 1e-3), 0, 1))

    def frame(self, t):
        """(RGBA image, scale, dx, dy, rot) at local time t."""
        an = self.an
        H, W = self.H, self.W
        r, a = self.S_below[0].copy(), self.S_below[1].copy()
        if self.flicker:
            fl = 1 - self.flicker["depth"] * 0.5 * (1 + math.sin(2 * math.pi * self.flicker["freq_hz"] * t + self.seed))
            gr, ga = self.L_glow
            over(r, a, gr / np.maximum(ga, 1e-4)[..., None], ga * fl)
        mr, ma = self.S_mid
        over(r, a, mr / np.maximum(ma, 1e-4)[..., None], ma)
        fill = self.static_fill if self.static_fill is not None else self._fill(round(t * 30) / 30)
        over(r, a, fill, self.mask)
        rv, op = self.reveal(t)
        if rv is not None:
            r *= rv[..., None]
            a *= rv
        e = an.get("entry", "fade")
        life = self.life
        ex = an.get("exit_fade_s", 0.12)
        op *= float(np.clip((life - t) / max(ex, 1e-3), 0, 1)) if life - t < ex else 1.0
        sc = an.get("scale_start", 1) + (an.get("scale_end", 1) - an.get("scale_start", 1)) * min(1, t / life)
        if e == "pop_scale":
            if t < 0.07:
                sc *= 0.55 + 0.6 * t / 0.07
            else:
                q = t - 0.07
                sc *= 1 + 0.15 * math.exp(-q / 0.07) * math.cos(q * 2 * math.pi / 0.24)
        blur_y = 0.0
        if e == "ending_slam":
            d = an.get("entry_blur_dur_s", 0.22)
            if t < d:
                p = t / d
                sc *= 1 + 0.35 * (1 - p) ** 2
                blur_y = an.get("entry_blur_y", 20) * S * (1 - p)
        out = np.zeros((H, W, 4), np.float32)
        out[..., :3] = r
        out[..., 3] = a * 255
        if blur_y > 1:
            n = 9
            acc = np.zeros_like(out)
            for i in range(n):
                acc += shift(out, 0, (i / (n - 1) - 0.5) * 2 * blur_y)
            out = acc / n
        nz = out[..., 3:] > 0.5
        out[..., :3] = np.where(nz, out[..., :3] / np.maximum(out[..., 3:] / 255, 1e-4), 0)
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")
        if self.soften > 0.25:
            im = im.filter(ImageFilter.GaussianBlur(self.soften))
        if self.bleed > 0.4:  # chroma bleed: soften colour a touch more than the shape
            rr, gg, bb, aa = im.split()
            k = ImageFilter.GaussianBlur(self.bleed)
            im = Image.merge("RGBA", (rr.filter(k), gg, bb.filter(k), aa))
        if op < 0.999:
            aa = np.asarray(im.getchannel("A"), np.float32) * max(op, 0)
            im.putalpha(Image.fromarray(aa.astype(np.uint8)))
        fa = an.get("float_amp_px", 0) * S
        fx = fa * math.sin(2 * math.pi * 0.55 * t + self.seed)
        fy = fa * math.cos(2 * math.pi * 0.43 * t + self.seed * 1.7)
        rot = an.get("float_rot_deg", 0) * math.sin(2 * math.pi * 0.37 * t + self.seed * 0.5)
        if abs(sc - 1) > 0.002:
            im = im.resize((max(1, round(W * sc)), max(1, round(H * sc))), Image.BICUBIC)
        if abs(rot) > 0.03:
            im = im.rotate(rot, Image.BICUBIC)
        return im, fx, fy

    def center(self):
        """centre of the text block inside the (unscaled) image."""
        return self.W / 2, (self.line_y[0][0] + self.line_y[-1][1]) / 2 + self.size * 0.05


def paste_centered(dst, d, t, cx, cy):
    """draw DText d at local time t with its text centre at (cx, cy) on the RGBA image dst."""
    im, fx, fy = d.frame(t)
    x = int(round(cx - im.width / 2 + fx))
    y = int(round(cy - im.height / 2 + fy + (d.H / 2 - d.center()[1]) * im.height / d.H))
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + im.width, dst.width), min(y + im.height, dst.height)
    if x1 > x0 and y1 > y0:
        dst.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))
