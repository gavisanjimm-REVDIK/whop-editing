"""Speed-edit text presets (poori / vipfx / se) from TEXT_STYLE_GUIDE.md, rendered with PIL + numpy.

Layer stack per word (back -> front):
  drop shadow + big soft layer shadow (black) -> glow in the word colour (edge glow / deep glow / se 6x deep glow)
  -> optional white stroke -> fill (bevel gradient / preset gradient / rainbow / fire / ridges)
  -> optional moving 135 deg white stripe shine (applied per frame on the assembled caption).
CSS blur radius r is turned into a gaussian sigma of r / 2.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SCR = os.environ.get("TL_WORK", "/tmp/claude-0/s/472689347689/scratchpad")
FD = os.path.join(SCR, "fonts")
FONT_FILES = {
    "mont": (os.path.join(FD, "Montserrat_wght_.ttf"), os.path.join(FD, "Montserrat-Italic_wght_.ttf")),
    "lemon": (os.path.join(FD, "LEMONMILK-Bold.otf"), os.path.join(FD, "LEMONMILK-BoldItalic.otf")),
    "poppins": (os.path.join(FD, "Poppins-ExtraBold.ttf"), os.path.join(FD, "Poppins-ExtraBoldItalic.ttf")),
    "poppinsblack": (os.path.join(FD, "Poppins-BlackItalic.ttf"), os.path.join(FD, "Poppins-BlackItalic.ttf")),
}
# per-word font switch tokens (WORD_FONTS): family key, weight, forced italic, tracking (em)
WORD_FONTS = {
    "poppins": ("poppins", 800, True, 0.02),
    "poppinsblack": ("poppinsblack", 900, True, 0.01),
    "mont": ("mont", 800, None, 0.04),
    "montblack": ("mont", 900, None, 0.03),
    "lemon": ("lemon", 700, None, 0.06),
}
COLORS = {"white": "#ffffff", "yellow": "#fdf418", "green": "#16f014", "red": "#ff1f14", "cyan": "#24eeff",
          "pink": "#ff48ec", "orange": "#ff7816"}


def P(font="lemon", italic=False, skew=0, tr=(0.05, 0.05), color="#ffffff", grad=None, stroke=0, bevel=None,
      glow=("edge", 0.19, 0.81), ds=(5, 2, 4, 0.72), ls=(36, 0, 2), stripes=False, fill="bevel", enter="zoom74"):
    return dict(font=font, italic=italic, skew=skew, tr=tr, color=color, grad=grad, stroke=stroke, bevel=bevel,
                glow=glow, ds=ds, ls=ls, stripes=stripes, fill=fill, enter=enter)


# Appendix A values (bevel = (colour, strength, angle); glow = edge(eg1, eg2) | deep(strength, oalpha, dg2) | se(boost))
PRESETS = {
    "poori_text": P(italic=True, tr=(0.03, 0.09), color="#fdf418", bevel=("#ffffff", 0.56, 135),
                    glow=("edge", 0.33, 0.81), ds=(5, 2, 4, 0.78), ls=(33, 0, 2), stripes=True),
    "poori_text_shine": P(italic=True, tr=(0.03, 0.09), color="#fdf418", bevel=("#ffffff", 0.58, 135),
                          glow=("edge", 0.33, 0.81), ds=(5, 2, 4, 0.78), ls=(33, 0, 2), stripes=True),
    "poori_text_gold_aura": P(italic=True, tr=(0.04, 0.04), color="#fae965", grad=("#fae965", "#dc7d00"),
                              bevel=("#ffffff", 0.48, 145), glow=("deep", 0.675, 1.84, (0.24, 1.11)),
                              ds=(3, 5, 6, 0.96), ls=(70, 0, 2), stripes=True, enter="pop"),
    "poori_text_green_stroke": P(italic=True, tr=(0.04, 0.04), color="#00ff00", stroke=3.4,
                                 glow=("deep", 0.76, 1.60, (0.415, 1.11)), ds=(2, 5, 5, 0.95), ls=(38, 0, 2),
                                 stripes=True, enter="pop"),
    "poori_text_orange": P(italic=True, tr=(0.09, 0.09), color="#ff5200", grad=("#e8c199", "#ff5200"),
                           bevel=("#ffffff", 0.45, 155), glow=("deep", 0.26, 1.32, None), ds=(2, 2, 4, 0.95),
                           ls=(33, 0, 2), enter="zoom16"),
    "poori_text_pink": P(tr=(0.0, 0.09), color="#ff3ce0", grad=("#ecb0d4", "#ff3ce0"), bevel=("#ffffff", 0.44, 145),
                         glow=("deep", 0.26, 1.32, None), ds=(2, 2, 4, 0.95), ls=(33, 0, 2), stripes=True,
                         enter="pink"),
    "poori_text_blue_pop": P(italic=True, tr=(0.04, 0.04), color="#0084ff", glow=("deep", 0.26, 1.32, None),
                             ds=(2, 2, 4, 0.95), ls=(33, 0, 2), stripes=True, enter="bluepop"),
    "poori_text_red_stroke": P(tr=(-0.01, 0.10), color="#ff0000", stroke=3.4, glow=("deep", 0.26, 1.32, None),
                               ds=(2, 2, 4, 0.95), ls=(33, 0, 2), stripes=True, enter="zoom51"),
    "vipfx_text": P(tr=(0.06, 0.06), color="#fdf418", bevel=("#ffffff", 0.54, 135), ds=(5, 2, 4, 0.72),
                    ls=(61, 9.6, 12), stripes=True, enter="scaleupdown"),
    "vipfx_text_scale": P(italic=True, tr=(0.06, 0.06), color="#fdf418", bevel=("#ffff00", 0.58, 135),
                          ds=(5, 2, 4, 0.72), ls=(61, 9.6, 12), stripes=True, enter="scaleupdown"),
    "vipfx_text_popup": P(tr=(0.05, 0.05), color="#0092c7", bevel=("#ffffff", 0.52, 135), ds=(5, 2, 4, 0.68),
                          ls=(36, 0, 2), stripes=True, enter="popup"),
    "vipfx_text_fade": P(italic=True, tr=(0.01, 0.06), color="#cd2d00", bevel=("#ff9400", 0.52, 125),
                         ds=(5, 2, 4, 0.68), ls=(40, 9.6, 12), stripes=True, enter="none"),
    "vipfx_text_colorchange": P(italic=True, skew=-10, tr=(0.05, 0.05), color="#ff8f00",
                                bevel=("#ffe400", 0.50, 125), ds=(5, 2, 4, 0.68), ls=(43, 9.6, 12),
                                fill="rainbow9", enter="colorscale"),
    "vipfx_text_money": P(italic=True, tr=(0.05, 0.05), color="#ff00ff", bevel=("#ffffff", 0.56, 130),
                          glow=("edge", 0.41, 0.81), ds=(7, 2, 5, 0.84), ls=(38, 9.6, 12), stripes=True,
                          enter="money"),
    "vipfx_text_realization": P(skew=-10, tr=(0.05, 0.05), color="#3d4cf5", grad=("#ffffff", "#3d4cf5"),
                                bevel=("#ffffff", 0.44, 125), ds=(5, 2, 4, 0.68), ls=(36, 9.6, 12), enter="none"),
    "vipfx_text_texture": P(italic=True, skew=-10, tr=(0.05, 0.05), color="#ea1900", ds=(5, 2, 4, 0.72),
                            ls=(39, 9.6, 12), fill="fire", enter="texture"),
    "vipfx_text_stroke": P(skew=-10, tr=(0.04, 0.04), color="#ff0000", stroke=2.9, glow=("edge", 0.42, 0.81),
                           ds=(5, 2, 4, 0.70), ls=(36, 9.6, 12), stripes=True, enter="none"),
    "se_text1": P(tr=(0.03, 0.03), color="#ffffff", bevel=("#ffffff", 0.44, 180), glow=("se", 1.0),
                  ds=(3, 4, 7, 0.72), ls=(28, 0, 2), enter="se"),
    "se_text2": P(italic=True, tr=(0.03, 0.03), color="#be000a", bevel=("#ffffff", 0.42, 180), glow=("se", 1.15),
                  ds=(3, 4, 8, 0.76), ls=(32, 0, 2), enter="se"),
    "se_text3": P(italic=True, tr=(0.03, 0.03), color="#ffd300", bevel=("#df9041", 0.50, 180), glow=("se", 1.10),
                  ds=(3, 4, 7, 0.74), ls=(30, 0, 2), fill="ridges", enter="se"),
    "se_text4": P(italic=True, tr=(0.03, 0.03), color="#be000a", stroke=3.5, bevel=("#ffffff", 0.46, 180),
                  glow=("se", 1.32), ds=(3, 4, 8, 0.80), ls=(34, 0, 2), enter="se"),
    "se_text5": P(italic=True, tr=(0.03, 0.03), color="#fdf418", bevel=("#ffffff", 0.48, 180), glow=("se", 1.08),
                  ds=(3, 4, 7, 0.74), ls=(30, 0, 2), enter="se"),
}
# guide: every caption uses a different preset, a7 order
A7_ORDER = ["vipfx_text", "vipfx_text_popup", "se_text4", "vipfx_text_scale", "poori_text_shine", "vipfx_text_money",
            "se_text1", "vipfx_text_colorchange", "se_text3", "vipfx_text_fade", "poori_text", "se_text3",
            "vipfx_text_popup", "se_text1", "vipfx_text_fade", "poori_text_green_stroke", "vipfx_text",
            "vipfx_text_realization", "vipfx_text_scale", "vipfx_text_texture", "poori_text_blue_pop",
            "vipfx_text_stroke", "se_text2"]


# ----------------------------------------------------------------------------- easing (Appendix D)
def clamp01(x):
    return 0.0 if x <= 0 else 1.0 if x >= 1 else x


def cubic_bezier(x1, y1, x2, y2):
    cx = 3 * x1; bx = 3 * (x2 - x1) - cx; ax = 1 - cx - bx
    cy = 3 * y1; by = 3 * (y2 - y1) - cy; ay = 1 - cy - by

    def f(t):
        t = clamp01(t)
        if t in (0.0, 1.0):
            return t
        u = t
        for _ in range(8):
            x = ((ax * u + bx) * u + cx) * u - t
            if abs(x) < 1e-6:
                break
            dx = (3 * ax * u + 2 * bx) * u + cx
            if abs(dx) < 1e-6:
                break
            u = clamp01(u - x / dx)
        return ((ay * u + by) * u + cy) * u
    return f


Z74 = cubic_bezier(0, 0, 0.74, 1)
Z51 = cubic_bezier(0, 0, 0.51, 1)
Z16 = cubic_bezier(0, 0, 0.15583333, 1)
STRIPES = cubic_bezier(0, 0, 0.49479166, 1)
SC_UP = cubic_bezier(0, 0, 0.24218747, 1)
SC_DN = cubic_bezier(0.7760417, 0, 1, 1)
COL_SC = cubic_bezier(0, 0, 0.44641986, 1)


def elastic(t, period=0.31705728, damping=0.12849265):
    t = clamp01(t)
    if t in (0.0, 1.0):
        return t
    decay = math.exp(-t / max(0.05, damping * 1.45))
    s = period / 4
    return 1 - decay * math.cos((t - s) * 2 * math.pi / max(0.08, period))


def lerp(a, b, k):
    return a + (b - a) * k


def pop_scale(t, peak):
    if t < 0.09:
        return lerp(0.6, peak, clamp01(t / 0.09))
    return lerp(peak, 1.0, elastic(clamp01((t - 0.09) / 0.3), 0.3, 0.1))


def preset_enter(pid, t, dur, max_peak=1.4):
    """Appendix B: (scale, opacity) of the whole caption at local time t."""
    e = PRESETS[pid]["enter"]
    if e == "popup":
        return lerp(0.76, 1.0, elastic(clamp01(t / min(0.325, max(0.18, dur * 0.3))), 0.3580729, 0.135)), clamp01(t / 0.11)
    if e == "scaleupdown":
        if t < dur * 0.7546:
            sc = lerp(0.65, 1.0, SC_UP(clamp01(t / max(0.2, dur * 0.3708))))
        else:
            sc = lerp(1.0, 0.68, SC_DN(clamp01((t - dur * 0.7546) / max(0.14, dur * 0.2454))))
        return sc, clamp01(t / max(0.08, dur * 0.11))
    if e == "money":
        return lerp(min(1.52, max_peak), 1.0, elastic(clamp01(t / min(0.458, max(0.22, dur * 0.28))), 0.35416666, 0.14)), min(1, t / 0.04 + 0.6)
    if e == "colorscale":
        return lerp(0.87, 1.0, COL_SC(clamp01(t / max(0.22, dur * 0.5828)))), 1.0
    if e == "texture":
        return lerp(0.87, 1.0, Z74(clamp01(t / max(0.22, dur * 0.7475)))), 1.0
    if e in ("none", "se"):
        return 1.0, 1.0
    if e == "bluepop":
        return lerp(0.41, 1.0, elastic(clamp01(t / min(0.492, max(0.24, dur * 0.35))))), min(1, t / 0.05 + 0.5)
    if e == "zoom16":
        return lerp(0.643, 1.0, Z16(clamp01(t / max(0.22, dur * 0.4923)))), 1.0
    if e == "zoom51":
        return lerp(0.643, 1.0, Z51(clamp01(t / max(0.22, dur * 0.4591)))), clamp01(t / max(0.1, dur * 0.12))
    if e == "pink":
        return lerp(0.529, 1.0, Z74(clamp01(t / max(0.22, dur * 0.4174)))), clamp01(t / max(0.09, dur * 0.1))
    if e == "pop":
        return pop_scale(t, min(1.22, max_peak)), min(1, t / 0.06 + 0.45)
    return lerp(0.643, 1.0, Z74(clamp01(t / max(0.24, dur * 0.4591)))), clamp01(t / max(0.1, dur * 0.12))


VIPFX_RAINBOW = [(0.0, (255, 143, 0)), (0.0958, (255, 74, 0)), (0.1494, (255, 227, 0)), (0.2841, (145, 255, 0)),
                 (0.4205, (0, 255, 0)), (0.5828, (0, 255, 110)), (0.6899, (0, 255, 255)), (0.7987, (0, 176, 255)),
                 (0.9334, (0, 59, 255)), (1.0, (255, 143, 0))]


def rainbow9(t, cyc=1.349):
    p = (t / cyc) % 1
    for (t0, c0), (t1, c1) in zip(VIPFX_RAINBOW, VIPFX_RAINBOW[1:]):
        if t0 <= p <= t1:
            k = (p - t0) / max(1e-5, t1 - t0)
            return tuple(round(lerp(a, b, k)) for a, b in zip(c0, c1))
    return (255, 143, 0)


# ----------------------------------------------------------------------------- glyph rendering
_fc = {}


def get_font(fam, size, weight, italic):
    k = (fam, size, weight, italic)
    if k not in _fc:
        f = ImageFont.truetype(FONT_FILES[fam][1 if italic else 0], size)
        if fam == "mont":
            f.set_variation_by_axes([weight])
        _fc[k] = f
    return _fc[k]


def hexrgb(h):
    h = COLORS.get(h, h)
    return np.array([int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)], np.float32)


def parse_token(tok):
    """'green:italic:poppins' / 'red_outline:lemon' / 'white' -> dict."""
    parts = (tok or "white").split(":")
    name = parts[0]
    outline = name.endswith("_outline") or "outline" in parts
    name = name.replace("_outline", "")
    col = COLORS.get(name, name if name.startswith("#") else "#ffffff")
    fontk = next((p for p in parts if p in WORD_FONTS), None)
    return dict(col=col, outline=outline, italic="italic" in parts, font=fontk, explicit=bool(tok))


def glyph_mask(text, fam, size, weight, italic, tracking, skew):
    f = get_font(fam, size, weight, italic)
    asc, desc = f.getmetrics()
    tw = sum(f.getlength(c) for c in text) + tracking * size * max(len(text) - 1, 0)
    pad = int(size * 0.35)
    w, h = int(tw + 2 * pad + abs(math.tan(math.radians(skew))) * (asc + desc)), asc + desc + 2 * pad
    im = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(im)
    x = pad
    for c in text:
        d.text((x, pad), c, font=f, fill=255)
        x += f.getlength(c) + tracking * size
    if skew:
        k = math.tan(math.radians(-skew))  # skew -10 deg leans the tops to the right
        im = im.transform(im.size, Image.AFFINE, (1, k, -k * (pad + asc), 0, 1, 0), Image.BICUBIC)
    # baseline is at pad + asc ; advance width
    return im, pad, pad + asc, tw


def _blur(m, r):
    """m float32 (0..1) -> blurred with CSS radius r."""
    if r <= 0.5:
        return m
    im = Image.fromarray((m * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r / 2.0)), np.float32) / 255.0


def _over(dst_rgb, dst_a, rgb, a):
    """Premultiplied 'over': dst = src over dst.  rgb (3,) or (h,w,3); a (h,w)."""
    a3 = a[..., None]
    dst_rgb *= (1 - a3)
    dst_rgb += (rgb * a3)
    dst_a *= (1 - a)
    dst_a += a


def glow_layers(glow, white, outline_clean=False):
    """List of (css radius, alpha) for the word glow."""
    kind = glow[0]
    if kind == "se":
        boost = glow[1]
        sc = 0.52 if white else 1.0
        return [(max(2, round(r * (0.85 + 0.15 * boost))), min(0.95, a * sc * boost))
                for r, a in [(3, 0.36), (10, 0.40), (16, 0.44), (28, 0.48), (44, 0.24), (60, 0.32)]] + [(18, 0.62)]
    if kind == "deep":
        s, oa, dg2 = glow[1], glow[2], glow[3]
        if white:
            s, oa, dg2 = s * 0.55, 0.55, None
        out = []
        base = max(2.5, 11.5 * s)
        for k in range(5):
            out.append((round(base * 1.88 ** k), min(0.98, max(0.04, 0.58 * oa * 0.62 ** k))))
        if dg2:
            for k in range(3):
                out.append((round(max(4, 16 * dg2[0] * (1.95 * dg2[1]) ** k)), min(0.95, 0.52 * 0.58 ** k)))
        out.append((round(24 * glow[1] + 10), 0.62))
        return out
    s1, s2 = glow[1], glow[2]
    mult = 0.42 if white else 0.18 if outline_clean else 1.0
    s1, s2 = s1 * mult, s2 * mult
    sp = 1.5
    return [(max(2, round(14 * s1 * sp)), min(0.98, 0.55 + s1)),
            (max(6, round(28 * s2 * sp)), min(0.92, 0.35 + 0.55 * s2)),
            (max(12, round(52 * s2 * sp)), min(0.68, 0.25 + 0.35 * s2)),
            (16, 0.62)]


def _fill(m, pid, col, white, t, bbox):
    """Fill colour image (h,w,3) for the glyph area."""
    sp = PRESETS[pid]
    h, w = m.shape
    x0, y0, x1, y1 = bbox
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    def lin(angle):
        # CSS linear-gradient angle: 180 = top->bottom, 90 = left->right, 135 = top-left -> bottom-right
        a = math.radians(angle)
        dx, dy = math.sin(a), -math.cos(a)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        half = abs((x1 - x0) / 2 * dx) + abs((y1 - y0) / 2 * dy)
        return np.clip(((xx - cx) * dx + (yy - cy) * dy) / max(half * 2, 1) + 0.5, 0, 1)

    def ramp(g, stops):
        out = np.zeros((h, w, 3), np.float32)
        for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
            k = np.clip((g - p0) / max(p1 - p0, 1e-5), 0, 1)[..., None]
            sel = ((g >= p0) & (g <= p1))[..., None]
            out = np.where(sel, np.asarray(c0) + (np.asarray(c1) - np.asarray(c0)) * k, out)
        return out

    def mix(a, b, k):
        return a + (b - a) * k

    if sp["fill"] == "fire":
        evo = 1.17 + (t * 1.53) % 3.32
        p1 = (18 + 14 * math.sin(evo * 2.1)) / 100
        p2 = (52 + 16 * math.cos(evo * 1.7 + 1.1)) / 100
        p3 = min(95, 82 + 10 * math.sin(evo * 2.7 + 2.3)) / 100
        g = lin(148 + 14 * math.sin(evo))
        g = (g * 0.56 + (evo * 0.38) % 1) % 1
        R, Wt, R2, Wm = hexrgb("#ea1900"), hexrgb("#ffffff"), hexrgb("#ff2a00"), hexrgb("#fff5eb")
        return ramp(g, [(0, R), (max(0.05, p1 - 0.12), hexrgb("#ff4e1a")), (p1, Wt), (p2 - 0.14, R2), (p2, Wm),
                        (p3, R), (1.0, Wt)])
    if sp["fill"] == "rainbow9":
        c = np.array(rainbow9(t), np.float32)
        bev = hexrgb(sp["bevel"][0])
        return ramp(lin(sp["bevel"][2]), [(0, mix(c, bev, sp["bevel"][1])), (0.26, c), (0.72, c), (1, mix(c, 0, 0.14))])
    if sp["fill"] == "ridges":
        c2 = hexrgb("#ffd300") if white else col
        c1 = hexrgb("#ffffff")
        mid = mix(c2, c1, 0.45)
        g = (lin(125) * 0.53 + (t * 0.28) % 1) % 1
        return ramp(g, [(0, c2), (0.24, c1), (0.42, mid), (0.6, c2), (0.82, c1), (1, c2)])
    if sp["grad"] and not white and np.allclose(col, hexrgb(sp["color"])):
        top, bot = hexrgb(sp["grad"][0]), hexrgb(sp["grad"][1])
        rim = mix(top, hexrgb(sp["bevel"][0]) if sp["bevel"] else 255, sp["bevel"][1] if sp["bevel"] else 0.45)
        return ramp(lin(180), [(0, rim), (0.16, top), (1, bot)])
    if sp["stroke"] and not sp["bevel"]:
        return ramp(lin(180), [(0, mix(col, np.array([255, 225, 225.]), 0.14)), (0.45, col), (1, mix(col, 0, 0.12))])
    bev = hexrgb(sp["bevel"][0]) if sp["bevel"] and not white else np.array([255., 255, 255])
    strength = sp["bevel"][1] if sp["bevel"] else 0.48
    ang = sp["bevel"][2] if sp["bevel"] else 135
    if white:
        return ramp(lin(ang), [(0, np.array([255., 255, 255])), (0.48, np.array([255., 255, 255])),
                               (1, np.array([232., 236, 242]))])
    return ramp(lin(ang), [(0, mix(col, bev, strength)), (0.14, mix(col, 255, 0.16)), (0.48, col), (1, mix(col, 0, 0.14))])


def word_image(text, tok, pid, size=76, base_font="mont", t=0.0, tracking=None):
    """Render one word.  Returns dict(back RGBA, core RGBA, fillmask, baseline, x_off, adv, stripes)."""
    sp = PRESETS[pid]
    pt = parse_token(tok)
    fam, weight, f_it, trk = ("lemon", 700, None, None) if base_font == "lemon" else ("mont", 800, None, None)
    if base_font == "poppins":
        fam, weight = "poppins", 800
    if pt["font"]:
        fam, weight, f_it, trk = WORD_FONTS[pt["font"]]
    italic = bool(f_it) or pt["italic"] or sp["italic"]
    if trk is None:
        trk = tracking if tracking is not None else sp["tr"][0]
    m_im, pad, base, adv = glyph_mask(text, fam, size, weight, italic, trk, sp["skew"])
    # big padding for glows / shadows
    G = 70
    W0, H0 = m_im.width + 2 * G, m_im.height + 2 * G
    m = np.zeros((H0, W0), np.float32)
    m[G:G + m_im.height, G:G + m_im.width] = np.asarray(m_im, np.float32) / 255.0
    col = hexrgb(pt["col"])
    white = pt["col"].lower() == "#ffffff" and sp["fill"] not in ("rainbow9", "fire")
    if sp["fill"] == "rainbow9":
        col = np.array(rainbow9(t), np.float32)
    elif sp["fill"] == "fire":
        col = hexrgb("#ea1900")
    stroke_px = (0 if white else sp["stroke"]) or (3.6 if pt["outline"] else 0)
    ys, xs = np.nonzero(m > 0.5)
    bbox = (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else (0, 0, W0, H0)

    # --- back: shadows then glow
    brgb = np.zeros((H0, W0, 3), np.float32)
    ba = np.zeros((H0, W0), np.float32)
    lsz, lox, loy = sp["ls"]
    sh = np.roll(np.roll(m, int(round(loy)), 0), int(round(lox)), 1)
    _over(brgb, ba, np.zeros(3, np.float32), _blur(sh, lsz) * 0.85)
    dx, dy, dbl, dal = sp["ds"]
    sh = np.roll(np.roll(m, dy, 0), dx, 1)
    _over(brgb, ba, np.zeros(3, np.float32), _blur(sh, dbl) * min(1, dal))
    gcol = np.array([255., 255, 255]) if white else col
    outline_clean = pt["outline"] and not sp["stroke"]
    gm = m
    if stroke_px:
        gm = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(
            ImageFilter.MaxFilter(int(2 * round(stroke_px) + 1))), np.float32) / 255.0
    for r, a in glow_layers(sp["glow"], white, outline_clean):
        _over(brgb, ba, gcol, np.clip(_blur(gm, r) * a * (1.25 if r > 40 else 1.0), 0, 1))
    if white:  # filter: drop-shadow(0 0 10px rgba(255,255,255,0.34))
        _over(brgb, ba, np.array([255., 255, 255]), _blur(gm, 10) * 0.34)

    # --- core: stroke + fill
    crgb = np.zeros((H0, W0, 3), np.float32)
    ca = np.zeros((H0, W0), np.float32)
    if stroke_px:
        _over(crgb, ca, np.array([255., 255, 255]), gm * 0.97)
    fill = _fill(m, pid, col, white, t, bbox)
    _over(crgb, ca, fill, m)

    def rgba(rgb, a):
        out = np.zeros((H0, W0, 4), np.float32)
        nz = a > 1e-4
        out[..., :3] = np.where(nz[..., None], rgb / np.maximum(a, 1e-4)[..., None], 0)
        out[..., 3] = a * 255
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")

    return dict(back=rgba(brgb, ba), core=rgba(crgb, ca), fillmask=m * (0 if white else 1),
                baseline=G + base, x_off=G + pad, adv=adv, stripes=sp["stripes"] and not white,
                animated=sp["fill"] in ("rainbow9", "fire", "ridges"))


def stripes_alpha(shape, t, dur, seed=0, x_origin=0):
    """135 deg moving white shine band (pooriStripesMask), alpha map 0..1 for an image of `shape`."""
    h, w = shape
    period = 420.0
    d0 = max(0.6, dur)
    p = (t % d0) / d0
    phase = lerp(1.19, 0.84, STRIPES(p))
    x = (phase * period + seed * 97) % period
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u = ((xx + x_origin - x) + yy) % period / period * 100.0  # 135 deg band across the tile
    dist = np.abs(u - 50)
    core, fea = 5.5, 13.5
    a = np.where(dist <= core, 1.0, np.clip(1 - (dist - core) / fea, 0, 1) ** 1.6)
    return a.astype(np.float32)
