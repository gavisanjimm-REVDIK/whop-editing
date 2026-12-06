"""v4 subtitles: the Speed-edit text presets from TEXT_STYLE_GUIDE.md (the a7 edit), copied as given.

What comes from the guide (numbers unchanged):
  - preset table (POORI / VIPFX / SE): colours, tracking, bevel, glow mode, drop shadow, layer shadow,
    stroke, stripes / rainbow / texture / ridges / wave warp
  - layer stack per word: drop shadow + layer shadow + glow -> fill -> white stroke -> 135 deg stripes shine
  - glow builders (edge glow x2, deep glow, 6x SE deep glow), fill gradients, stripe mask
  - every caption a different preset, in the a7 order
  - Montserrat ExtraBold base, 76 px; key words switch to Poppins ExtraBold/Black Italic, Montserrat Black or
    Lemon Milk Bold; 3 whole captions per clip in Lemon Milk; never Baloo
  - per-word timing: each word fades in (~0.10 s, small blur), the preset's own entrance curve runs on the
    whole caption, small float (1.8 px / 0.22 deg), fade + blur out at the end
  - *ACTION TEXT*: Poppins ExtraBold Italic, typed letter by letter, at the top
What stays ours (earlier feedback / campaign brief): 9:16 frame, captions low (under the faces), 30 fps.

CSS -> numpy: a text-shadow / drop-shadow blur radius R is a Gaussian with sigma R/2. All layers are
premultiplied float RGBA.
"""
import math
import os
import subprocess

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import make_short as ms

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "assets", "fonts")
FONT_FILES = {  # (family, weight, italic) -> file
    ("Montserrat", 800, False): "Montserrat-ExtraBold.ttf",
    ("Montserrat", 800, True): "Montserrat-ExtraBoldItalic.ttf",
    ("Montserrat", 900, False): "Montserrat-Black.ttf",
    ("Montserrat", 900, True): "Montserrat-BlackItalic.ttf",
    ("Poppins", 800, True): "Poppins-ExtraBoldItalic.ttf",
    ("Poppins", 900, True): "Poppins-BlackItalic.ttf",
    ("LemonMilkBold", 700, False): "lemonmilk/LEMONMILK-Bold.otf",
    ("LemonMilkBold", 700, True): "lemonmilk/LEMONMILK-BoldItalic.otf",
}
WORD_FONTS = {  # guide: per-word font switch tokens
    "poppins": dict(family="Poppins", weight=800, italic=True, tracking=0.02),
    "poppinsblack": dict(family="Poppins", weight=900, italic=True, tracking=0.01),
    "mont": dict(family="Montserrat", weight=800, tracking=0.04),
    "montblack": dict(family="Montserrat", weight=900, tracking=0.03),
    "lemon": dict(family="LemonMilkBold", weight=700, tracking=0.06),
}

# XS_DEFAULT (only the fields the preset path reads)
SIZE, GAP, STROKE_W = 76, 0.30, 3.6
COLORS = {"white": "#ffffff", "red": "#ff1f14", "green": "#16f014", "yellow": "#f6e00e", "cyan": "#24eeff",
          "pink": "#ff48ec", "orange": "#ff7816", "outline": "#e62c34", "hollow": "#141418"}
LETTER = {"w": "white", "y": "yellow", "g": "green", "r": "red_outline", "c": "cyan", "p": "pink", "o": "orange"}

P = dict  # preset spec (exact values from the guide, appendix A)
PRESETS = {
    "poori_text": P(family="LemonMilkBold", weight=700, italic=True, tracking0=0.03, tracking1=0.09,
                    defaultColor="#fdf418", bevelColor="#ffffff", bevelStrength=0.56, bevelAngle=135,
                    glowMode="edgeglow2", eg1=0.33, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.78,
                    layerShadowSize=33, stripes=True),
    "poori_text_shine": P(family="LemonMilkBold", weight=700, italic=True, tracking0=0.03, tracking1=0.09,
                          defaultColor="#fdf418", bevelColor="#ffffff", bevelStrength=0.58, bevelAngle=135,
                          glowMode="edgeglow2", eg1=0.33, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.78,
                          layerShadowSize=33, stripes=True),
    "poori_text_green_stroke": P(family="LemonMilkBold", weight=700, italic=True, tracking0=0.04, tracking1=0.04,
                                 defaultColor="#00ff00", strokePx=3.4, strokeColor="#ffffff",
                                 glowMode="deepglow2", dgStrength=0.76, dgOAlpha=1.60, dg2=(0.415, 1.11),
                                 dsX=2, dsY=5, dsBlur=5, dsAlpha=0.95, layerShadowSize=38, stripes=True),
    "poori_text_blue_pop": P(family="LemonMilkBold", weight=700, italic=True, tracking0=0.04, tracking1=0.04,
                             defaultColor="#0084ff", glowMode="deepglow2", dgStrength=0.26, dgOAlpha=1.32,
                             dsX=2, dsY=2, dsBlur=4, dsAlpha=0.95, layerShadowSize=33, stripes=True),
    "vipfx_text": P(family="LemonMilkBold", weight=700, italic=False, skewDeg=0, tracking0=0.06, tracking1=0.06,
                    defaultColor="#fdf418", bevelColor="#ffffff", bevelStrength=0.54, bevelAngle=135,
                    glowMode="edgeglow2", eg1=0.19, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.72,
                    layerShadowSize=61, layerShadowOff=(9.6, 12), stripes=True),
    "vipfx_text_scale": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=0, tracking0=0.06, tracking1=0.06,
                          defaultColor="#fdf418", bevelColor="#ffff00", bevelStrength=0.58, bevelAngle=135,
                          glowMode="edgeglow2", eg1=0.19, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.72,
                          layerShadowSize=61, layerShadowOff=(9.6, 12), stripes=True),
    "vipfx_text_popup": P(family="LemonMilkBold", weight=700, italic=False, tracking0=0.05, tracking1=0.05,
                          defaultColor="#0092c7", bevelColor="#ffffff", bevelStrength=0.52, bevelAngle=135,
                          glowMode="edgeglow2", eg1=0.19, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.68,
                          layerShadowSize=36, stripes=True),
    "vipfx_text_fade": P(family="LemonMilkBold", weight=700, italic=True, tracking0=0.01, tracking1=0.06,
                         defaultColor="#cd2d00", bevelColor="#ff9400", bevelStrength=0.52, bevelAngle=125,
                         glowMode="edgeglow2", eg1=0.19, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.68,
                         layerShadowSize=40, layerShadowOff=(9.6, 12), stripes=True),
    "vipfx_text_colorchange": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=-10, tracking0=0.05,
                                tracking1=0.05, defaultColor="#ff8f00", bevelColor="#ffe400", bevelStrength=0.50,
                                bevelAngle=125, glowMode="edgeglow2", eg1=0.19, eg2=0.81, dsX=5, dsY=2, dsBlur=4,
                                dsAlpha=0.68, layerShadowSize=43, layerShadowOff=(9.6, 12), rainbow9=True),
    "vipfx_text_money": P(family="LemonMilkBold", weight=700, italic=True, tracking0=0.05, tracking1=0.05,
                          defaultColor="#ff00ff", bevelColor="#ffffff", bevelStrength=0.56, bevelAngle=130,
                          glowMode="edgeglow2", eg1=0.41, eg2=0.81, dsX=7, dsY=2, dsBlur=5, dsAlpha=0.84,
                          layerShadowSize=38, layerShadowOff=(9.6, 12), stripes=True),
    "vipfx_text_realization": P(family="LemonMilkBold", weight=700, italic=False, skewDeg=-10, tracking0=0.05,
                                tracking1=0.05, defaultColor="#3d4cf5", grad=("#ffffff", "#3d4cf5", 180),
                                bevelColor="#ffffff", bevelStrength=0.44, bevelAngle=125, glowMode="edgeglow2",
                                eg1=0.19, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.68, layerShadowSize=36,
                                layerShadowOff=(9.6, 12), waveWarp=True),
    "vipfx_text_texture": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=-10, tracking0=0.05,
                            tracking1=0.05, defaultColor="#ea1900", glowMode="edgeglow2", eg1=0.19, eg2=0.81,
                            dsX=5, dsY=2, dsBlur=4, dsAlpha=0.72, layerShadowSize=39, layerShadowOff=(9.6, 12),
                            fireTurb=True),
    "vipfx_text_stroke": P(family="LemonMilkBold", weight=700, italic=False, skewDeg=-10, tracking0=0.04,
                           tracking1=0.04, defaultColor="#ff0000", strokePx=2.9, strokeColor="#ffffff",
                           glowMode="edgeglow2", eg1=0.42, eg2=0.81, dsX=5, dsY=2, dsBlur=4, dsAlpha=0.70,
                           layerShadowSize=36, layerShadowOff=(9.6, 12), stripes=True),
    "se_text1": P(family="LemonMilkBold", weight=700, italic=False, skewDeg=0, tracking0=0.03, tracking1=0.03,
                  defaultColor="#ffffff", bevelColor="#ffffff", bevelStrength=0.44, bevelAngle=180,
                  glowMode="se_deepglow", seGlowBoost=1.0, dsX=3, dsY=4, dsBlur=7, dsAlpha=0.72, layerShadowSize=28),
    "se_text2": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=0, tracking0=0.03, tracking1=0.03,
                  defaultColor="#be000a", bevelColor="#ffffff", bevelStrength=0.42, bevelAngle=180,
                  glowMode="se_deepglow", seGlowBoost=1.15, dsX=3, dsY=4, dsBlur=8, dsAlpha=0.76,
                  layerShadowSize=32, waveWarp=True),
    "se_text3": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=0, tracking0=0.03, tracking1=0.03,
                  defaultColor="#ffd300", bevelColor="#df9041", bevelStrength=0.50, bevelAngle=180,
                  glowMode="se_deepglow", seGlowBoost=1.10, dsX=3, dsY=4, dsBlur=7, dsAlpha=0.74,
                  layerShadowSize=30, ridges=("#ffffff", "#ffd300")),
    "se_text4": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=0, tracking0=0.03, tracking1=0.03,
                  defaultColor="#be000a", strokePx=3.5, strokeColor="#ffffff", bevelColor="#ffffff",
                  bevelStrength=0.46, bevelAngle=180, glowMode="se_deepglow", seGlowBoost=1.32,
                  dsX=3, dsY=4, dsBlur=8, dsAlpha=0.80, layerShadowSize=34),
    "se_text5": P(family="LemonMilkBold", weight=700, italic=True, skewDeg=0, tracking0=0.03, tracking1=0.03,
                  defaultColor="#fdf418", bevelColor="#ffffff", bevelStrength=0.48, bevelAngle=180,
                  glowMode="se_deepglow", seGlowBoost=1.08, dsX=3, dsY=4, dsBlur=7, dsAlpha=0.74,
                  layerShadowSize=30, wipeReveal=True),
}
for _k, _v in PRESETS.items():
    _v["id"] = _k
A7_ORDER = ["vipfx_text", "vipfx_text_popup", "se_text4", "vipfx_text_scale", "poori_text_shine", "vipfx_text_money",
            "se_text1", "vipfx_text_colorchange", "se_text3", "vipfx_text_fade", "poori_text", "se_text3",
            "vipfx_text_popup", "se_text1", "vipfx_text_fade", "poori_text_green_stroke", "vipfx_text",
            "vipfx_text_realization", "vipfx_text_scale", "vipfx_text_texture", "poori_text_blue_pop",
            "vipfx_text_stroke", "se_text2"]


# ---------------------------------------------------------------- math (appendix D)
def clamp01(x):
    return 0.0 if x <= 0 else 1.0 if x >= 1 else x


def lerp(a, b, k):
    return a + (b - a) * k


def cubic_bezier(x1, y1, x2, y2):
    cx = 3 * x1
    bx = 3 * (x2 - x1) - cx
    ax = 1 - cx - bx
    cy = 3 * y1
    by = 3 * (y2 - y1) - cy
    ay = 1 - cy - by

    def sx(u):
        return ((ax * u + bx) * u + cx) * u

    def sdx(u):
        return (3 * ax * u + 2 * bx) * u + cx

    def sy(u):
        return ((ay * u + by) * u + cy) * u

    def f(t):
        t = clamp01(t)
        if t <= 0 or t >= 1:
            return t
        u = t
        for _ in range(8):
            err = sx(u) - t
            if abs(err) < 1e-6:
                return sy(u)
            d = sdx(u)
            if abs(d) < 1e-6:
                break
            u = clamp01(u - err / d)
        lo, hi, u = 0.0, 1.0, t
        for _ in range(16):
            x = sx(u)
            if abs(x - t) < 1e-6:
                break
            if x < t:
                lo = u
            else:
                hi = u
            u = 0.5 * (lo + hi)
        return sy(u)
    return f


EASE_TEXT_ZOOM_74 = cubic_bezier(0.0, 0.0, 0.74, 1.0)
EASE_TEXT_ZOOM_51 = cubic_bezier(0.0, 0.0, 0.51, 1.0)
EASE_TEXT_ZOOM_16 = cubic_bezier(0.0, 0.0, 0.15583333, 1.0)
EASE_STRIPES = cubic_bezier(0.0, 0.0, 0.49479166, 1.0)
EASE_VIPFX_SCALE_UP = cubic_bezier(0.0, 0.0, 0.24218747, 1.0)
EASE_VIPFX_SCALE_DOWN = cubic_bezier(0.7760417, 0.0, 1.0, 1.0)
EASE_VIPFX_COLOR_SCALE = cubic_bezier(0.0, 0.0, 0.44641986, 1.0)


def elastic_ease(t, period=0.31705728, damping=0.12849265):
    t = clamp01(t)
    if t <= 0 or t >= 1:
        return t
    decay = math.exp(-t / max(0.05, damping * 1.45))
    s = period / 4
    return 1 - decay * math.cos(((t - s) * 2 * math.pi) / max(0.08, period))


def pop_scale(t, peak):
    """snappy pop-settle (the guide names popScale without its body): up to the peak in 0.08 s, settle by 0.3 s"""
    if t < 0.08:
        return lerp(0.8, peak, EASE_TEXT_ZOOM_16(t / 0.08))
    return lerp(peak, 1.0, elastic_ease((t - 0.08) / 0.22, 0.45, 0.2))


VIPFX_RAINBOW = [(0.0, (255, 143, 0)), (0.0958, (255, 74, 0)), (0.1494, (255, 227, 0)), (0.2841, (145, 255, 0)),
                 (0.4205, (0, 255, 0)), (0.5828, (0, 255, 110)), (0.6899, (0, 255, 255)), (0.7987, (0, 176, 255)),
                 (0.9334, (0, 59, 255)), (1.0, (255, 143, 0))]


def sample_vipfx_rainbow(t, cycle=1.349):
    p = ((t / max(0.2, cycle)) % 1 + 1) % 1
    for (t0, c0), (t1, c1) in zip(VIPFX_RAINBOW, VIPFX_RAINBOW[1:]):
        if t0 <= p <= t1:
            k = (p - t0) / max(1e-5, t1 - t0)
            return tuple(round(lerp(a, b, k)) for a, b in zip(c0, c1))
    return (255, 143, 0)


def preset_enter(pid, t, dur, max_pop=1.4):
    """appendix B: caption-level entrance scale / opacity per preset"""
    sc, op = 1.0, 1.0
    if pid == "vipfx_text_popup":
        p = clamp01(t / min(0.325, max(0.18, dur * 0.30)))
        sc = lerp(0.76, 1.0, elastic_ease(p, 0.3580729, 0.135))
        op = clamp01(t / 0.11)
    elif pid in ("vipfx_text_scale", "vipfx_text"):
        p_up = clamp01(t / max(0.20, dur * 0.3708))
        p_dn = clamp01((t - dur * 0.7546) / max(0.14, dur * 0.2454))
        sc = (lerp(0.65, 1.0, EASE_VIPFX_SCALE_UP(p_up)) if t < dur * 0.7546
              else lerp(1.0, 0.68, EASE_VIPFX_SCALE_DOWN(p_dn)))
        op = clamp01(t / max(0.08, dur * 0.11))
    elif pid == "vipfx_text_money":
        p = clamp01(t / min(0.458, max(0.22, dur * 0.28)))
        sc = lerp(min(1.52, max_pop), 1.0, elastic_ease(p, 0.35416666, 0.14))
        op = min(1.0, t / 0.04 + 0.6)
    elif pid == "vipfx_text_colorchange":
        sc = lerp(0.87, 1.0, EASE_VIPFX_COLOR_SCALE(clamp01(t / max(0.22, dur * 0.5828))))
    elif pid == "vipfx_text_texture":
        sc = lerp(0.87, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / max(0.22, dur * 0.7475))))
    elif pid in ("vipfx_text_fade", "vipfx_text_realization", "vipfx_text_stroke"):
        pass
    elif pid == "poori_text_blue_pop":
        p = clamp01(t / min(0.492, max(0.24, dur * 0.35)))
        sc = lerp(0.41, 1.0, elastic_ease(p, 0.31705728, 0.12849265))
        op = min(1.0, t / 0.05 + 0.5)
    elif pid == "poori_text_orange":
        sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_16(clamp01(t / max(0.22, dur * 0.4923))))
    elif pid == "poori_text_red_stroke":
        sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_51(clamp01(t / max(0.22, dur * 0.4591))))
        op = clamp01(t / max(0.10, dur * 0.12))
    elif pid == "poori_text_pink":
        sc = lerp(0.529, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / max(0.22, dur * 0.4174))))
        op = clamp01(t / max(0.09, dur * 0.10))
    elif pid in ("poori_text_gold_aura", "poori_text_green_stroke"):
        sc = pop_scale(t, min(1.22, max_pop))
        op = min(1.0, t / 0.06 + 0.45)
    else:
        sc = lerp(0.643, 1.0, EASE_TEXT_ZOOM_74(clamp01(t / max(0.24, dur * 0.4591))))
        op = clamp01(t / max(0.10, dur * 0.12))
    return sc, op


def float_xyr(t, seed, amp, rot):
    """small organic float (the guide gives the amplitudes; the wave shape is ours)"""
    s = seed * 0.37
    x = amp * (0.7 * math.sin(2 * math.pi * 0.53 * t + s) + 0.3 * math.sin(2 * math.pi * 1.31 * t + 2 * s))
    y = amp * (0.7 * math.cos(2 * math.pi * 0.61 * t + 1.3 * s) + 0.3 * math.sin(2 * math.pi * 1.17 * t + s))
    r = rot * math.sin(2 * math.pi * 0.43 * t + 0.7 * s)
    return x, y, r


# ---------------------------------------------------------------- glow builders (appendix D)
def deep_glow(strength, oalpha, dg2=None, sc=1.0):
    out = []
    base = max(2.5, 11.5 * strength * sc)
    for k in range(5):
        out.append((round(base * 1.88 ** k), min(0.98, max(0.04, 0.58 * oalpha * 0.62 ** k))))
    if dg2:
        s2, rrr = dg2
        for k in range(3):
            out.append((round(max(4, 16 * s2 * sc * (1.95 * rrr) ** k)), min(0.95, 0.52 * 0.58 ** k)))
    return out


def edge_glow(s1=0.19, s2=0.81, spread=1.5):
    return [(max(2, round(14 * s1 * spread)), min(0.98, 0.55 + s1)),
            (max(6, round(28 * s2 * spread)), min(0.92, 0.35 + 0.55 * s2)),
            (max(12, round(52 * s2 * spread)), min(0.68, 0.25 + 0.35 * s2))]


def se_deep_glow(boost=1.0, white=False):
    sc = 0.52 if white else 1.0
    layers = [(3, 0.36), (10, 0.40), (16, 0.44), (28, 0.48), (44, 0.24), (60, 0.32)]
    return [(max(2, round(r * (0.85 + 0.15 * boost))), min(0.95, a * sc * boost)) for r, a in layers]


# ---------------------------------------------------------------- helpers
def hexrgb(h):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))


def mix(c, w, k):
    return tuple(round(v + (w[i] - v) * k) for i, v in enumerate(c))


def blur(a, R):
    """CSS blur radius R (sigma R/2); big blurs run on a downscaled copy"""
    sigma = R / 2.0
    if sigma < 0.3:
        return a
    if sigma <= 6:
        return cv2.GaussianBlur(a, (0, 0), sigma)
    f = max(2, int(sigma / 3))
    h, w = a.shape[:2]
    small = cv2.resize(a, (max(1, w // f), max(1, h // f)), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), sigma / f)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_LINEAR)


def shift(a, dx, dy):
    if abs(dx) < 1e-3 and abs(dy) < 1e-3:
        return a
    m = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(a, m, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0)


def dilate(a, r):
    """grow a glyph mask by r px (a centred CSS text-stroke of width 2r)"""
    inside = (a > 0.5).astype(np.uint8)
    dist = cv2.distanceTransform(1 - inside, cv2.DIST_L2, 5)
    grown = np.clip(r + 0.5 - dist, 0, 1).astype(np.float32)
    return np.maximum(grown, a)


def union(alphas):
    out = np.zeros_like(alphas[0])
    for a in alphas:
        out = a + out * (1 - a)
    return out


def css_gradient(w, h, angle, stops, bw=None, bh=None, ox=0.0, oy=0.0):
    """CSS linear-gradient(angle, stops) painted on a bw x bh background box placed at (ox, oy);
    returns an h x w x 3 float image. stops: [(pos 0..1, (r,g,b))]"""
    bw = bw or w
    bh = bh or h
    a = math.radians(angle)
    dx, dy = math.sin(a), -math.cos(a)
    L = abs(bw * dx) + abs(bh * dy)
    xs = np.arange(w, dtype=np.float32) - ox - bw / 2
    ys = np.arange(h, dtype=np.float32) - oy - bh / 2
    s = (xs[None, :] * dx + ys[:, None] * dy) / max(L, 1e-3) + 0.5
    pos = np.array([p for p, _ in stops], np.float32)
    out = np.empty((h, w, 3), np.float32)
    for ch in range(3):
        out[..., ch] = np.interp(s, pos, np.array([c[ch] for _, c in stops], np.float32))
    return out / 255.0


_fonts = {}


def font(family, weight, italic, size):
    key = (family, weight, italic, size)
    if key not in _fonts:
        f = FONT_FILES.get((family, weight, italic)) or FONT_FILES[(family, weight, not italic)]
        _fonts[key] = ImageFont.truetype(os.path.join(FD, f), size)
    return _fonts[key]


def advance(text, f, size, track):
    return sum(f.getlength(ch) for ch in text) + track * size * len(text)


def parse_token(raw):
    parts = raw.split(":")
    base = parts[0] or "white"
    outline = "outline" in parts
    hollow = "hollow" in parts
    if base.endswith("_outline"):
        outline = True
        base = base[:-len("_outline")] or "outline"
    col = COLORS.get(base, base if base.startswith("#") else "#ffffff")
    wf = next((WORD_FONTS[p] for p in parts if p in WORD_FONTS), None)
    return dict(base=base, col=col, outline=outline, hollow=hollow, italic="italic" in parts, font=wf)


def is_white(h):
    return h.lower() == "#ffffff"


def color_hex(tok, sp):
    """pooriColorHex: yellow is the pack yellow; explicit white stays white"""
    if tok["base"] == "yellow":
        return "#fdf418"
    keep_white = tok["base"] == "white" or sp["id"] in ("poori_text", "vipfx_text", "se_text1", "se_text5")
    return sp["defaultColor"] if is_white(tok["col"]) and not keep_white else tok["col"]


# ---------------------------------------------------------------- one word
class Word:
    """Static maps of one word in one preset at one size/tracking. Canvas origin: span box top-left at (pad, pad)."""

    def __init__(self, text, token, sp, base_family, base_weight, size, track, line_italic=False):
        self.text, self.sp = text, sp
        tok = self.tok = parse_token(token)
        wf = tok["font"]
        italic = line_italic or tok["italic"] or sp["italic"] or bool(wf and wf.get("italic"))
        fam, wt = (wf["family"], wf["weight"]) if wf else (base_family, base_weight)
        tr = wf.get("tracking", 0.04) if wf else track
        f = font(fam, wt, italic, size)
        self.size = size
        self.adv = advance(text, f, size, tr)
        asc, desc = f.getmetrics()
        self.box_h = 1.12 * size
        self.ascent = (self.box_h - (asc + desc)) / 2 + asc  # baseline inside the span box (half-leading)
        sw = sp.get("strokePx") or STROKE_W
        self.outline = tok["outline"] or bool(sp.get("strokePx"))
        self.sw = sw
        pad = self.pad = self._pad()
        w = int(math.ceil(self.adv)) + 2 * pad + 8
        h = int(math.ceil(self.box_h)) + 2 * pad
        img = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(img)
        x = pad
        for ch in text:
            d.text((x, pad + self.ascent), ch, font=f, fill=255, anchor="ls")
            x += f.getlength(ch) + tr * size
        self.At = np.asarray(img, np.float32) / 255.0
        self.w, self.h = w, h
        self.white = None
        self._build()

    def _pad(self):
        sp = self.sp
        if sp["glowMode"] == "deepglow2":
            r = max(R for R, _ in deep_glow(sp.get("dgStrength", 0.26), 1, sp.get("dg2")))
        elif sp["glowMode"] == "se_deepglow":
            r = 66
        else:
            r = 64
        r = max(r, sp["layerShadowSize"] + 14)
        return int(r * 1.5 + 30)

    def _build(self):
        sp, tok = self.sp, self.tok
        hexc = color_hex(tok, sp)
        self.rainbow = bool(sp.get("rainbow9"))
        eff = "#ea1900" if sp.get("fireTurb") else hexc
        white = is_white(eff) and not self.rainbow
        self.white = white
        At = self.At
        Asil = dilate(At, self.sw) if self.outline else At
        self.Astroke = Asil if self.outline else None
        # shadows: drop shadow, layer shadow (black)
        off = sp.get("layerShadowOff") or (0, 2)
        ds = shift(blur(Asil, sp["dsBlur"]), sp["dsX"], sp["dsY"]) * min(1, sp["dsAlpha"])
        ls = shift(blur(Asil, sp["layerShadowSize"]), off[0], off[1]) * 0.85
        self.Ab = union([ls, ds])  # ds is the top one; both black, so the order does not matter
        # glows (word colour, white for white words)
        mode = sp["glowMode"]
        if mode == "se_deepglow":
            gl = se_deep_glow(sp.get("seGlowBoost", 1.0), white)
        elif mode == "deepglow2":
            sc = 0.55 if white else 1.0
            gl = deep_glow(sp.get("dgStrength", 0.26) * sc, 0.55 if white else sp.get("dgOAlpha", 1.32),
                           None if white else sp.get("dg2"))
        else:
            clean = tok["outline"] and not tok["hollow"] and not sp.get("strokePx")
            mult = 0.42 if white else 0.18 if clean else 1.0
            gl = edge_glow(sp.get("eg1", 0.19) * mult, sp.get("eg2", 0.81) * mult, 1.5)
        self.Ag = union([blur(Asil, R) * a for R, a in gl])
        # the back layer's drop-shadow filter
        if white:
            self.filt = (10, 0.34, "white", 0)
        elif tok["outline"] and not sp.get("strokePx") and mode != "se_deepglow":
            self.filt = (8, 0.6, "black", 4)
        else:
            R = 18 if mode == "se_deepglow" else round(24 * sp.get("dgStrength", 0.3) + 10) if mode == "deepglow2" else 16
            self.filt = (R, 0.62, "glow", 0)
        self.eff = eff
        # white stroke under the fill (solid outline words)
        if self.outline and not tok["hollow"]:
            U = dilate(At, self.sw)  # stroke width 2*sw centred
            Ud = blur(U, 3) * 0.72
            self.U = (U, Ud)
        else:
            self.U = None
        self.anim_fill = bool(sp.get("fireTurb") or sp.get("rainbow9") or sp.get("ridges"))
        self._back_cache = None
        self._fill_cache = None

    # ---- layers (premultiplied RGBA float, canvas size)
    def back(self, t):
        if self._back_cache is not None and not self.rainbow:
            return self._back_cache
        if self.rainbow:
            ct = sample_vipfx_rainbow(t)
        else:
            ct = hexrgb(self.eff)
        cg = (255, 255, 255) if self.white else ct
        ct = np.array(ct, np.float32) / 255
        cg = np.array(cg, np.float32) / 255
        At, Ab, Ag = self.At, self.Ab, self.Ag
        if self.Astroke is not None:
            cs = np.array(hexrgb(self.sp.get("strokeColor") or "#ffffff"), np.float32) / 255
            if not (self.sp.get("strokeColor") or self.tok["outline"]):
                cs = cg  # (glow-coloured stroke: not reached by the presets used here)
            sa = self.Astroke * (1 - At) * (1.0 if self.sp.get("strokeColor") else 0.95)
            txt = ct * At[..., None] + cs * sa[..., None]
            atx = At + sa
        else:
            txt = ct * At[..., None]
            atx = At
        sh = cg * (Ag * (1 - Ab))[..., None]
        ash = Ab + Ag * (1 - Ab)
        rgb = txt + sh * (1 - atx)[..., None]
        a = atx + ash * (1 - atx)
        R, fa, kind, fdy = self.filt
        F = shift(blur(a, R), 0, fdy) * fa
        fc = {"white": np.ones(3, np.float32), "black": np.zeros(3, np.float32), "glow": cg}[kind]
        rgb = rgb + fc * (F * (1 - a))[..., None]
        a = a + F * (1 - a)
        out = np.dstack([rgb, a]).astype(np.float32)
        if not self.rainbow:
            self._back_cache = out
        return out

    def under(self):
        if self.U is None:
            return None
        U, Ud = self.U
        a = U + Ud * (1 - U)
        return np.dstack([np.repeat(a[..., None], 3, 2), a]).astype(np.float32)

    def fill(self, t):
        if self._fill_cache is not None and not self.anim_fill:
            return self._fill_cache
        sp, tok = self.sp, self.tok
        pad = self.pad
        bw, bh = self.adv, self.box_h
        h, w = self.h, self.w

        def grad(angle, stops, sbw=None, sbh=None, ox=0.0, oy=0.0):
            return css_gradient(w, h, angle, stops, sbw or bw, sbh or bh, pad + ox, pad + oy)

        if sp.get("fireTurb"):
            evo = 1.17 + (t * 1.53) % 3.32
            p1 = 18 + 14 * math.sin(evo * 2.1)
            p2 = 52 + 16 * math.cos(evo * 1.7 + 1.1)
            p3 = 82 + 10 * math.sin(evo * 2.7 + 2.3)
            stops = [(0, (234, 25, 0)), (max(5, p1 - 12) / 100, (255, 78, 26)), (p1 / 100, (255, 255, 255)),
                     ((p2 - 14) / 100, (255, 42, 0)), (p2 / 100, (255, 245, 235)), (min(95, p3) / 100, (234, 25, 0)),
                     (1, (255, 255, 255))]
            gw, gh = bw * 1.8, bh * 1.8
            px, py = ((evo * 38) % 100) / 100, ((evo * 24) % 100) / 100
            img = grad(148 + 14 * math.sin(evo), stops, gw, gh, (bw - gw) * px, (bh - gh) * py)
        elif sp.get("rainbow9"):
            c = sample_vipfx_rainbow(t)
            rim = mix(c, hexrgb(sp.get("bevelColor") or "#ffffff"), sp.get("bevelStrength", 0.5))
            deep = mix(c, (0, 0, 0), 0.14)
            img = grad(sp.get("bevelAngle", 125), [(0, rim), (0.26, c), (0.72, c), (1, deep)])
        elif sp.get("ridges"):
            whex = color_hex(tok, sp)
            c2 = hexrgb(sp["ridges"][1] if is_white(whex) else whex)
            c1 = hexrgb(sp["ridges"][0])
            mid = mix(c2, c1, 0.45)
            shift_p = ((t * 28) % 100) / 100
            gw, gh = bw * 1.9, bh * 1.9
            img = grad(125, [(0, c2), (0.24, c1), (0.42, mid), (0.60, c2), (0.82, c1), (1, c2)], gw, gh,
                       (bw - gw) * shift_p, (bh - gh) * 0.5)
        else:
            use_grad = bool(sp.get("grad")) and sp["id"] not in ("poori_text", "vipfx_text") and (
                is_white(tok["col"]) or tok["col"].lower() == sp["defaultColor"].lower())
            col = hexrgb(color_hex(tok, sp))
            white = is_white(color_hex(tok, sp))
            if use_grad:
                top, bot, ang = sp["grad"]
                top, bot = hexrgb(top), hexrgb(bot)
                rim = mix(top, hexrgb(sp.get("bevelColor") or "#ffffff"), sp.get("bevelStrength", 0.45))
                img = grad(ang, [(0, rim), (0.16, top), (1, bot)])
            elif self.outline and (not sp.get("bevelColor") or (tok["outline"] and not sp.get("strokePx"))):
                img = grad(180, [(0, mix(col, (255, 225, 225), 0.14)), (0.45, col), (1, mix(col, (0, 0, 0), 0.12))])
            else:
                bev = hexrgb(sp["bevelColor"]) if sp.get("bevelColor") and not white else (255, 255, 255)
                rim = (255, 255, 255) if white else mix(col, bev, sp.get("bevelStrength", 0.48))
                lite = (255, 255, 255) if white else mix(col, (255, 255, 255), 0.16)
                deep = (232, 236, 242) if white else mix(col, (0, 0, 0), 0.14)
                img = grad(sp.get("bevelAngle", 135), [(0, rim), (0.14, lite), (0.48, col), (1, deep)])
        out = np.dstack([img * self.At[..., None], self.At]).astype(np.float32)
        if not self.anim_fill:
            self._fill_cache = out
        return out

    def shine_ok(self):
        multi = self.sp["id"] in ("poori_text", "vipfx_text")
        return bool(self.sp.get("stripes")) and not self.tok["hollow"] and not (multi and is_white(color_hex(self.tok, self.sp)))


def stripes_mask(w, h, t, dur, seed):
    """pooriStripesMask: 135 deg white band, period 420 px, phase 1.19 -> 0.84 over the caption"""
    period = 420
    d = max(0.6, dur)
    p = ((t % d) + d) % d / d
    phase = lerp(1.19, 0.84, EASE_STRIPES(p))
    x0 = (phase * period + seed * 97) % period
    core, feather = 5.5, 13.5
    stops = [(0, 0), ((50 - core - feather) / 100, 0), ((50 - core - feather * 0.45) / 100, 0.32),
             ((50 - core) / 100, 0.96), (0.5, 1.0), ((50 + core) / 100, 0.96),
             ((50 + core + feather * 0.45) / 100, 0.32), ((50 + core + feather) / 100, 0), (1, 0)]
    L = (period + h) * math.sqrt(0.5)
    xs = (np.arange(w, dtype=np.float32) - x0) % period - period / 2
    ys = np.arange(h, dtype=np.float32) - h / 2
    s = (xs[None, :] + ys[:, None]) * math.sqrt(0.5) / L + 0.5
    return np.interp(s, [a for a, _ in stops], [b for _, b in stops]).astype(np.float32)


def over(dst, src, x, y):
    """premultiplied src over dst at integer (x, y), clipped"""
    H_, W_ = dst.shape[:2]
    h, w = src.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W_, x + w), min(H_, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    d = dst[y0:y1, x0:x1]
    d *= (1 - s[..., -1:])
    d += s


def fade(layer, o, b):
    if layer is None:
        return None
    if b > 0.15:
        layer = blur(layer, 2 * b)  # CSS blur(b px) -> sigma b
    return layer * o if o < 1 else layer


# ---------------------------------------------------------------- caption / line composition
def wave_warp(img, t, seed):
    """wavewarp2 + fractal warp stand-in: smooth noise displacement, +-3.75 px, re-seeded 14x per second"""
    h, w = img.shape[:2]
    rs = np.random.RandomState((round(t * 14) % 97) + seed)
    fy = 0.018 + 0.004 * math.sin(t * 3.1)
    xs = np.arange(w, dtype=np.float32)[None, :]
    ys = np.arange(h, dtype=np.float32)[:, None]
    dx = np.zeros((h, w), np.float32)
    dy = np.zeros((h, w), np.float32)
    for k, amp in ((1, 0.65), (2, 0.35)):
        ph = rs.uniform(0, 2 * math.pi, 4)
        dx += amp * np.sin(2 * math.pi * (0.008 * k * xs) + ph[0]) * np.cos(2 * math.pi * fy * k * ys + ph[1])
        dy += amp * np.sin(2 * math.pi * fy * k * ys + ph[2]) * np.cos(2 * math.pi * 0.008 * k * xs + ph[3])
    s = 7.5 / 2
    mx = (xs + dx * s).astype(np.float32)
    my = (ys + dy * s).astype(np.float32)
    return cv2.remap(img, np.broadcast_to(mx, (h, w)).copy(), np.broadcast_to(my, (h, w)).copy(),
                     cv2.INTER_LINEAR, borderValue=0)


class Caption:
    def __init__(self, idx, start, end, words, preset, lemon, fps):
        self.idx, self.start, self.end, self.words = idx, start, end, words  # words [(t0, text, token)]
        self.sp = PRESETS[preset]
        self.lemon = lemon
        self.fps = fps
        self.f0 = int(round(start * fps))
        self.f1 = int(round(end * fps))
        self.lines = split_lines(words)
        self.cache = {}

    def family(self):
        return ("LemonMilkBold", 700) if self.lemon else ("Montserrat", 800)

    def word(self, text, token, size, track):
        key = (text, token, round(size * 2) / 2, round(track / 0.0025) * 0.0025)
        if key not in self.cache:
            fam, wt = self.family()
            self.cache[key] = Word(text, token, self.sp, fam, wt, key[2], key[3])
        return self.cache[key]

    def line_width(self, line, track):
        """measureLineWidth at the base size (base font, preset tracking)"""
        fam, wt = self.family()
        f = font(fam, wt, False, SIZE)
        sw = self.sp.get("strokePx") or STROKE_W
        return (sum(advance(t, f, SIZE, track) for _, t, _ in line) + max(0, len(line) - 1) * GAP * SIZE
                + sw * 2 + self.sp["dsX"] + 12)

    def render(self, f):
        """premultiplied RGBA of the caption at output frame f, and its top-left on the frame"""
        fps = self.fps
        sp = self.sp
        t = (f - self.f0) / fps
        rem = (self.f1 - f) / fps
        dur = (self.f1 - self.f0) / fps
        se = sp["id"].startswith("se_text")
        track = lerp(sp["tracking0"], sp["tracking1"], clamp01(t / max(0.2, dur)))
        fit = min(min(1.0, (1080 - 128) / 1.07 / max(1, self.line_width(ln, track))) for ln in self.lines)
        size = SIZE * fit
        pe = preset_enter(sp["id"], t, dur, 1.4) if (not se and self.f0 >= fps) else (1.0, 1.0)
        sc_in = 1.0 if (self.f0 < fps or se) else pe[0]
        sc_drift = 1.0 if se else 1 + min(0.03, 0.02 * t)
        exit_dur = 0.15 if se else 0.12
        exit_o = min(1.0, rem / exit_dur) if dur > 0.36 else 1.0
        exit_blur = (1 - exit_o) * 3.5 if (not se and exit_o < 0.99) else 0.0
        fl = float_xyr(t, self.f0, 0.9 if se else 1.8, 0.10 if se else 0.22) if f >= fps else (0, 0, 0)
        fade_frames = max(2, round((0.14 if se else 0.10) * fps))

        row_h = 1.12 * size
        pad = None
        rows = []
        for li, line in enumerate(self.lines):
            ws = []
            for t0, text, tok in line:
                wf0 = int(round(t0 * fps))
                wp = 0.0 if f < wf0 else min(1.0, (f - wf0 + 1) / fade_frames)
                ws.append((self.word(text, tok, size, track), wp))
            pad = max(pad or 0, max(w.pad for w, _ in ws))
            rows.append(ws)
        H_ = int(math.ceil(row_h * len(rows))) + 2 * pad
        canvas = np.zeros((H_, ms.W + 2 * pad, 4), np.float32)
        for li, ws in enumerate(rows):
            lw = sum(w.adv for w, _ in ws) + GAP * size * (len(ws) - 1)
            layer = np.zeros((int(math.ceil(row_h)) + 2 * pad, ms.W + 2 * pad, 4), np.float32)
            xs, x = [], pad + (ms.W - lw) / 2
            for w, _ in ws:
                xs.append(x)
                x += w.adv + GAP * size
            stage = {}
            for (w, wp), x in zip(ws, xs):
                if wp <= 0:
                    continue
                b = 2.2 * (1 - wp) if wp < 1 else 0.0
                stage.setdefault(0, []).append((fade(w.back(t), wp, b), x, w))
                u = w.under()
                if u is not None:
                    stage.setdefault(1, []).append((fade(u, wp, b), x, w))
                stage.setdefault(2, []).append((fade(w.fill(t), wp, b), x, w))
            # flex rows align on the baseline: shift each span so baselines meet
            base = max(w.ascent for w, _ in ws)
            for k in (0, 1, 2):
                for img, x, w in stage.get(k, []):
                    over(layer, img, int(round(x - w.pad)), int(round(base - w.ascent)) + pad - w.pad)
            # moving 135 deg stripes shine: white glyphs (word opacity / blur) through the stripe mask
            shine = [(w, wp, x) for (w, wp), x in zip(ws, xs) if wp > 0 and w.shine_ok()]
            has_col = any(not is_white(color_hex(w.tok, sp)) for w, _ in ws) or sp["id"] not in ("poori_text", "vipfx_text")
            if shine and has_col:
                g = np.zeros(layer.shape[:2] + (1,), np.float32)
                for w, wp, x in shine:
                    a = w.At
                    b = 2.2 * (1 - wp) if wp < 1 else 0.0
                    if b > 0.15:
                        a = blur(a, 2 * b)
                    over(g, (a * wp)[..., None], int(round(x - w.pad)), int(round(base - w.ascent)) + pad - w.pad)
                sl = g[..., 0]
                m = np.zeros_like(sl)
                lh = int(math.ceil(row_h))
                m[pad:pad + lh, pad:pad + ms.W] = stripes_mask(ms.W, lh, t, dur, self.f0 + li)
                sa = sl * m
                layer[..., :3] *= (1 - sa)[..., None]
                layer[..., :3] += sa[..., None]
                layer[..., 3] = sa + layer[..., 3] * (1 - sa)
            if sp.get("waveWarp"):
                layer = wave_warp(layer, t, self.f0 + li)
            if sp.get("skewDeg"):
                k = math.tan(math.radians(sp["skewDeg"]))
                cy = pad + row_h / 2
                m = np.float32([[1, k, -k * cy], [0, 1, 0]])
                layer = cv2.warpAffine(layer, m, (layer.shape[1], layer.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0)
            over(canvas, layer, 0, int(round(li * row_h)))
        # caption transform: translate(float) rotate scale, origin 50% 45% of the caption box
        sc = sc_in * sc_drift
        ox, oy = pad + ms.W / 2, pad + 0.45 * row_h * len(rows)
        m = cv2.getRotationMatrix2D((ox, oy), -fl[2], sc)
        m[0, 2] += fl[0]
        m[1, 2] += fl[1]
        canvas = cv2.warpAffine(canvas, m, (canvas.shape[1], canvas.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0)
        o = exit_o * pe[1]
        if exit_blur > 0.15:
            canvas = blur(canvas, 2 * exit_blur)
        if o < 1:
            canvas *= o
        return canvas, (-pad, ms.CAP_Y - pad)


def split_lines(words):
    """1-2 lines, ~18 characters per line"""
    n = len(words)
    chars = [len(w[1]) for w in words]

    def ln(a, b):
        return sum(chars[a:b]) + (b - a - 1)

    if ln(0, n) <= 18 or n == 1:
        return [words]
    k = min(range(1, n), key=lambda k: (max(ln(0, k), ln(k, n)), abs(ln(0, k) - ln(k, n))))
    return [words[:k], words[k:]]


# ---------------------------------------------------------------- static title (hook) and action text
def draw_static(img_rgba, words, cx, top, size_max, maxw, preset="vipfx_text"):
    """hook lines: static, house caption preset, Montserrat ExtraBold base"""
    sp = PRESETS[preset]
    track = sp["tracking0"]
    size = size_max
    for line in words:
        f = font("Montserrat", 800, False, size_max)
        lw = sum(advance(t, f, size_max, track) for t, _ in line) + GAP * size_max * (len(line) - 1)
        size = min(size, size_max * maxw / lw)
    size = round(size * 2) / 2
    arr = np.zeros((ms.H, ms.W, 4), np.float32)
    row_h = 1.12 * size
    for li, line in enumerate(words):
        ws = [Word(t, tok, sp, "Montserrat", 800, size, track) for t, tok in line]
        lw = sum(w.adv for w in ws) + GAP * size * (len(ws) - 1)
        base = max(w.ascent for w in ws)
        x = cx - lw / 2
        pos = []
        for w in ws:
            pos.append(x)
            x += w.adv + GAP * size
        y0 = top + li * row_h
        for k in range(3):
            for w, x in zip(ws, pos):
                lay = w.back(99) if k == 0 else w.under() if k == 1 else w.fill(99)
                if lay is not None:
                    over(arr, lay, int(round(x - w.pad)), int(round(y0 + base - w.ascent - w.pad)))
    return arr, top + row_h * len(words)


class Action:
    """*ACTION TEXT*: Poppins ExtraBold Italic, typed on letter by letter, SE glow look, fades out"""
    SIZE = 64
    CPS = 30.0  # letters per second

    def __init__(self, start, end, text, col, y):
        self.start, self.end, self.text, self.y = start, end, text.upper(), y
        base = {"w": "yellow", "r": "red"}.get(col, LETTER.get(col, "yellow"))
        tok = self.tok = base + ":italic:poppins"
        self.sp = PRESETS["se_text5"]
        self.full = Word(self.text, tok, self.sp, "Poppins", 800, self.SIZE, self.sp["tracking0"])
        self.cache = {}

    def render(self, t):
        n = min(len(self.text), int((t - self.start) * self.CPS) + 1)
        if n not in self.cache:
            self.cache[n] = Word(self.text[:n], self.tok, self.sp, "Poppins", 800, self.SIZE, self.sp["tracking0"])
        w = self.cache[n]
        o = clamp01((self.end - t) / 0.15)
        lay = w.back(t).copy()
        for extra in (w.under(), w.fill(t)):
            if extra is not None:
                over(lay, extra, 0, 0)
        if o < 1:
            lay = lay * o
        x = ms.W / 2 - self.full.adv / 2 - w.pad
        return lay, (int(round(x)), int(round(self.y - w.pad)))


# ---------------------------------------------------------------- whole overlay
FONT_CYCLE = ["italic:poppins", "montblack", "italic:poppins", "lemon", "italic:poppinsblack"]


def key_tokens(chunks):
    """spec colour letters -> guide tokens; each run of same-colour key words shares one font switch"""
    out, gi, prev = [], 0, None
    for s, e, ws in chunks:
        nws = []
        for t0, text, col in ws:
            if col == "w":
                tok = "white"
                prev = None
            elif ":" in col or col not in LETTER:
                tok = col
                prev = None
            else:
                if prev != col:
                    gi += 1
                    prev = col
                base = LETTER[col]
                if base == "red_outline":
                    tok = "red_outline:lemon"
                elif text.strip(".,!?'\"").startswith("SPEED"):
                    tok = base + ":italic:poppinsblack"
                else:
                    tok = base + ":" + FONT_CYCLE[(gi - 1) % len(FONT_CYCLE)]
            nws.append((t0, text, tok))
        out.append((s, e, nws))
    return out


def hook_tokens(line):
    ws = ms.parse_markup(line)
    out = []
    for t, c in ws:
        if c == "w":
            out.append((t, "white"))
            continue
        base = LETTER[c]
        out.append((t, "red" if base == "red_outline" else base))
    return out


def render_overlay(spec, dur, tmp, chunks_notes):
    chunks, notes = chunks_notes
    fps = ms.FPS
    chunks = key_tokens(chunks)
    n = len(chunks)
    lemon_idx = {round(n * 0.18), round(n * 0.52), round(n * 0.84)} if n >= 6 else set()
    caps = [Caption(i, s, e, ws, A7_ORDER[i % len(A7_ORDER)], i in lemon_idx, fps)
            for i, (s, e, ws) in enumerate(chunks)]
    # static layer: logo + hook
    base_img = Image.new("RGBA", (ms.W, ms.H), (0, 0, 0, 0))
    ms.logo_layer(base_img)
    base = np.asarray(base_img, np.float32) / 255
    base[..., :3] *= base[..., 3:4]
    hook, hook_bottom = draw_static(base, [hook_tokens(l) for l in spec["hook"]], ms.W / 2, ms.HOOK_Y,
                                    ms.HOOK_SIZE, 1000)
    over(hook, base, 0, 0)  # logo on top
    base = hook
    acts = [Action(s, e, txt, col, hook_bottom + 22) for s, e, txt, col in notes]
    fxo = spec.get("_fx")  # v5 add-ons (fx.py)
    if fxo is not None and fxo.ask:
        acts.append(Action(fxo.ask[0], fxo.ask[1], fxo.ask[2], "w", hook_bottom + 22))

    path = os.path.join(tmp, "overlay.mov")
    nframes = int(round(dur * fps))
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s",
                            f"{ms.W}x{ms.H}", "-r", str(fps), "-i", "-", "-c:v", "qtrle", path],
                           stdin=subprocess.PIPE)
    base_u8 = _to_u8(base)
    for fi in range(nframes):
        t = fi / fps
        parts = []
        for c in caps:
            if c.f0 <= fi < c.f1:
                parts.append(c.render(fi))
                break
        for a in acts:
            if a.start <= t < a.end:
                parts.append(a.render(t))
        under, top = fxo.layers(t) if fxo is not None else (None, [])
        parts = top + parts  # cards under the subtitles
        if not parts and under is None:
            enc.stdin.write(base_u8.tobytes())
            continue
        if under is not None:  # cutout darkening sits under the title and logo
            frame = np.zeros_like(base)
            over(frame, under[0], *under[1])
            over(frame, base, 0, 0)
        else:
            frame = base.copy()
        for lay, (x, y) in parts:
            over(frame, lay, x, y)
        enc.stdin.write(_to_u8(frame).tobytes())
        if fi % 150 == 0:
            print(f"  overlay frame {fi}/{nframes}", flush=True)
    enc.stdin.close()
    enc.wait()
    for c in caps:
        c.cache.clear()
    print(f"  overlay: {n} captions, presets " + ", ".join(c.sp['id'] + ('*' if c.lemon else '') for c in caps))
    return path


def _to_u8(p):
    a = np.clip(p[..., 3:4], 0, 1)
    rgb = np.where(a > 1e-4, p[..., :3] / np.maximum(a, 1e-4), 0)
    return (np.clip(np.dstack([rgb, a]), 0, 1) * 255 + 0.5).astype(np.uint8)
