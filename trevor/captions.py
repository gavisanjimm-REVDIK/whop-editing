"""Speed-edit captions (TEXT_STYLE_GUIDE.md): phrase captions of up to 6 words / 2 lines, words appear one by one
on the spoken frame, every caption cycles to the next preset, key words get a colour (+ optional font switch)."""
import math, random, re
import numpy as np
from PIL import Image

from styletext import (A7_ORDER, PRESETS, WORD_FONTS, get_font, parse_token, preset_enter, stripes_alpha,
                       word_image, clamp01)

SIZE = 76
MAX_CHARS = 18
MAX_WORDS = 6
STOP = set("A AN THE AND OR BUT TO OF IN ON AT FOR IS IT I YOU HE SHE WE THEY ME MY YOUR HIS HER OUR THAT THIS WAS "
           "BE ARE AM SO DO DID LIKE JUST UH UM YEAH OH WITH IF ITS IT'S I'M THATS THAT'S GONNA GOT HAVE HAS".split())


def _clean(w):
    return w.strip(" ,\"").upper()


def _bare(w):
    return re.sub(r"[^A-Z0-9$'+]", "", w.upper())


def split_lines(words):
    """1 line if it fits, else the most balanced 2-line split."""
    txt = " ".join(words)
    if len(txt) <= MAX_CHARS or len(words) == 1:
        return [words]
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        score = max(len(a), len(b)) + (0 if len(b) >= len(a) - 4 else 1)
        if best is None or score < best[0]:
            best = (score, k)
    k = best[1]
    return [words[:k], words[k:]]


class Caption:
    def __init__(self, t0, t1, items, pid, base_font, seed):
        self.t0, self.t1 = t0, t1
        self.items = items          # [(text, token, appear_t)]
        self.pid = pid
        self.base_font = base_font
        self.seed = seed
        self.layout = None
        self.cache = {}

    def _build(self):
        texts = [it[0] for it in self.items]
        lines = split_lines(texts)
        size = SIZE
        gap = 0.30
        sp = PRESETS[self.pid]
        trk = sp["tr"][1]

        def width(ws, sz):
            tot = 0
            for w, tok in ws:
                pt = parse_token(tok)
                fam, wt = ("lemon", 700) if self.base_font == "lemon" else ("mont", 800)
                tr = trk
                if pt["font"]:
                    fam, wt, _, tr = WORD_FONTS[pt["font"]]
                f = get_font(fam, sz, wt, False)
                tot += sum(f.getlength(c) for c in w) + tr * sz * (len(w) - 1)
            return tot + gap * sz * (len(ws) - 1)

        idx, lw = 0, []
        for ln in lines:
            lw.append([(w, self.items[idx + j][1]) for j, w in enumerate(ln)])
            idx += len(ln)
        widest = max(width(l, size) for l in lw)
        if widest > 960:
            size = int(size * 960 / widest)
        self.size = size
        self.lh = int(size * 1.08)
        self.lines = lw
        self.layout = []  # per word: (line, x, item index)
        idx = 0
        for li, l in enumerate(lw):
            x = (1080 - width(l, size)) / 2
            for w, tok in l:
                self.layout.append((li, x, idx))
                pt = parse_token(tok)
                fam, wt = ("lemon", 700) if self.base_font == "lemon" else ("mont", 800)
                tr = trk
                if pt["font"]:
                    fam, wt, _, tr = WORD_FONTS[pt["font"]]
                f = get_font(fam, size, wt, False)
                x += sum(f.getlength(c) for c in w) + tr * size * (len(w) - 1) + gap * size
                idx += 1

    def word(self, i, t):
        text, tok, _ = self.items[i]
        sp = PRESETS[self.pid]
        tq = round(t * 15) / 15 if sp["fill"] in ("rainbow9", "fire", "ridges") else 0
        k = (i, tq)
        if k not in self.cache:
            self.cache[k] = word_image(text, tok, self.pid, self.size, self.base_font, t=tq, tracking=sp["tr"][1])
        return self.cache[k]

    def frame(self, t):
        """RGBA image (1080 x h) of the caption at output time t, plus the y of its centre line."""
        if self.layout is None:
            self._build()
        lt = t - self.t0
        dur = self.t1 - self.t0
        nl = len(self.lines)
        G = 140
        hgt = nl * self.lh + 2 * G
        can = Image.new("RGBA", (1080, hgt), (0, 0, 0, 0))
        base_y0 = G + int(self.size * 0.80)
        vis = []
        for li, x, i in self.layout:
            ta = self.items[i][2]
            if t < ta:
                continue
            wp = min(1.0, (t - ta + 1 / 60) / 0.10)
            wi = self.word(i, lt)
            ox = int(round(x - wi["x_off"]))
            oy = int(base_y0 + li * self.lh - wi["baseline"])
            vis.append((wi, ox, oy, wp))
        for wi, ox, oy, wp in vis:
            _comp(can, wi["back"], ox, oy, wp)
        for wi, ox, oy, wp in vis:
            core = wi["core"]
            if wi["stripes"]:
                a = stripes_alpha(wi["fillmask"].shape, lt, max(dur, 0.6), self.seed, ox) * wi["fillmask"] * 0.80
                arr = np.asarray(core).astype(np.float32)
                arr[..., :3] += (255 - arr[..., :3]) * a[..., None]
                core = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
            _comp(can, core, ox, oy, wp)
        # whole-caption entrance (preset curve), slow push, exit fade, organic float
        is_se = self.pid.startswith("se_text")
        if self.t0 >= 1.0 and not is_se:
            sc, op = preset_enter(self.pid, lt, dur)
        else:
            sc, op = 1.0, 1.0
        sc *= 1.0 if is_se else 1 + min(0.03, 0.02 * lt)
        rem = self.t1 - t
        exit_o = min(1.0, rem / (0.15 if is_se else 0.12)) if dur > 0.36 else 1.0
        op = clamp01(op * exit_o)
        fy = (0.9 if is_se else 1.8) * math.sin(lt * 2.3 + self.seed)
        fx = (0.9 if is_se else 1.8) * math.cos(lt * 1.7 + self.seed * 0.7)
        if abs(sc - 1) > 0.002:
            w2, h2 = max(1, round(can.width * sc)), max(1, round(can.height * sc))
            can = can.resize((w2, h2), Image.BICUBIC)
        if op < 0.999:
            a = np.asarray(can.getchannel("A"), np.float32) * op
            can.putalpha(Image.fromarray(a.astype(np.uint8)))
        cy_in = (base_y0 + (nl - 1) * self.lh / 2 - self.size * 0.36) * sc
        return can, fx, fy, cy_in


def _comp(dst, src, x, y, op=1.0):
    if op < 0.999:
        src = src.copy()
        a = np.asarray(src.getchannel("A"), np.float32) * op
        src.putalpha(Image.fromarray(a.astype(np.uint8)))
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + src.width, dst.width), min(y + src.height, dst.height)
    if x1 <= x0 or y1 <= y0:
        return
    dst.alpha_composite(src.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


NAMES = {"TREVOR", "LAWRENCE", "TIGER", "WOODS", "JORDAN", "LEBRON", "MARINO", "CLEMSON", "JAGS", "KOBE"}


class DZCaption:
    """deagzzz caption (DEAGZZZ_TEXT_STYLES.md): one line, Lemon Milk caps, words fade in on the spoken frame."""

    def __init__(self, t0, t1, items, style, seed, two_line=False):
        self.t0, self.t1, self.items, self.style, self.seed = t0, t1, items, style, seed
        self.two_line = two_line
        self.d = None

    def _build(self):
        import deagzzz as D
        texts = [it[0] for it in self.items]
        if self.two_line and len(texts) > 1:
            lines = split_lines(texts) if len(" ".join(texts)) > 10 else [texts[:len(texts) // 2], texts[len(texts) // 2:]]
            if len(lines) == 1:
                k = max(1, len(texts) // 2)
                lines = [texts[:k], texts[k:]]
        else:
            lines = [texts]
        acc, n = set(), 0
        for li, l in enumerate(lines):
            for wi, _ in enumerate(l):
                if self.items[n][1] != "white":
                    acc.add((li, wi))
                n += 1
        wt = [it[2] - self.t0 for it in self.items]
        self.d = D.DText(lines, self.style, life=self.t1 - self.t0, accent=acc, word_t=wt, seed=self.seed)

    def frame(self, t):
        if self.d is None:
            self._build()
        lt = t - self.t0
        im, fx, fy = self.d.frame(lt)
        cy = self.d.center()[1] * im.height / self.d.H
        return im, fx, fy, cy


def build_dz(spec, tl, words):
    """deagzzz grouping: 1-4 words, one line; colour style changes every caption."""
    fixes = spec.get("word_fix", {})
    skip = spec.get("caption_skip", [])
    keys = {k.upper(): v for k, v in spec.get("keys", {}).items()}
    breaks = spec.get("cap_breaks", [])
    rng = random.Random(spec.get("seed", 7) * 31 + 5)
    order = list(__import__("deagzzz").CAPTION_STYLES)
    rng.shuffle(order)
    toks = []
    for a, b, w in words:
        if any(s0 <= a <= s1 for s0, s1 in skip):
            continue
        ta = tl.o(a)
        if ta is None:
            continue
        tb = tl.o(b)
        seg = tl.at(ta)
        if tb is None or tb < ta:
            tb = min(ta + 0.3, seg["t1"])
        raw = fixes.get(w, w)
        txt = _clean(raw).strip(".")
        if not _bare(txt):
            continue
        if txt.startswith("-") and toks and toks[-1]["seg"] == id(seg):
            toks[-1]["txt"] += txt
            toks[-1]["tb"] = tb
            continue
        toks.append(dict(a=a, ta=ta, tb=tb, seg=id(seg), seg_t1=seg["t1"], txt=txt, end=raw.rstrip()[-1:] in ".?!"))
    groups, cur = [], []
    for tk in toks:
        if cur:
            prev = cur[-1]
            chars = len(" ".join(x["txt"] for x in cur + [tk]))
            if (len(cur) >= 4 or chars > 17 or tk["seg"] != prev["seg"] or tk["ta"] - prev["tb"] > 0.45
                    or prev["end"] or any(prev["a"] < bt <= tk["a"] for bt in breaks)):
                groups.append(cur)
                cur = []
        cur.append(tk)
    if cur:
        groups.append(cur)
    caps, last = [], None
    for gi, g in enumerate(groups):
        bare = [_bare(x["txt"]) for x in g]
        two = False
        if len(g) <= 2 and any(b in NAMES for b in bare) and last != "split_green_red" and rng.random() < 0.5:
            style = "split_green_red"
        elif len(g) >= 3 and gi % 5 == 3:
            style, two = "red_stroke_lime", True
        else:
            style = order[(gi + spec.get("preset_shift", 0)) % len(order)]
            if style == last:
                style = order[(gi + 1 + spec.get("preset_shift", 0)) % len(order)]
        last = style
        items = [[x["txt"], "white", x["ta"]] for x in g]
        kj = [j for j, b in enumerate(bare) if b in keys]
        if not kj:
            cand = [j for j, b in enumerate(bare) if b not in STOP and len(b) >= 3]
            kj = [max(cand, key=lambda j: (len(bare[j]), j))] if cand else [len(g) - 1]
        items[kj[0]][1] = "accent"
        t0 = g[0]["ta"]
        t1 = min(g[-1]["tb"] + 0.25, g[-1]["seg_t1"])
        if gi + 1 < len(groups):
            t1 = min(t1, groups[gi + 1][0]["ta"])
        t1 = max(t1, t0 + 0.3)
        caps.append(DZCaption(t0, t1, [tuple(it) for it in items], style, gi + spec.get("seed", 0), two))
    return caps


def build_captions(spec, tl, words):
    if spec.get("dz"):
        return build_dz(spec, tl, words)
    """Group transcript words (source times) into phrase captions on the output timeline."""
    fixes = spec.get("word_fix", {})
    skip = spec.get("caption_skip", [])
    keys = {k.upper(): v for k, v in spec.get("keys", {}).items()}
    breaks = spec.get("cap_breaks", [])          # source times that force a new caption
    lemon_every = spec.get("lemon_every", 4)
    rng = random.Random(spec.get("seed", 7) * 13 + 1)
    toks = []
    for i, (a, b, w) in enumerate(words):
        if any(s0 <= a <= s1 for s0, s1 in skip):
            continue
        ta = tl.o(a)
        if ta is None:
            continue
        tb = tl.o(b)
        seg = tl.at(ta)
        if tb is None or tb < ta:
            tb = min(ta + 0.3, seg["t1"])
        raw = fixes.get(w, w)
        txt = _clean(raw)
        if not _bare(txt):
            continue
        if txt.startswith("-") and toks and toks[-1]["seg"] == id(seg):  # "week" "-to" "-week" -> WEEK-TO-WEEK
            toks[-1]["txt"] += txt
            toks[-1]["tb"] = tb
            toks[-1]["end"] = raw.rstrip()[-1:] in ".?!"
            continue
        toks.append(dict(a=a, ta=ta, tb=tb, seg=id(seg), seg_t1=seg["t1"], txt=txt, end=raw.rstrip()[-1:] in ".?!"))
    groups, cur = [], []
    for k, tk in enumerate(toks):
        if cur:
            prev = cur[-1]
            chars = len(" ".join(x["txt"] for x in cur + [tk]))
            if (len(cur) >= MAX_WORDS or chars > 2 * MAX_CHARS - 2 or tk["seg"] != prev["seg"]
                    or tk["ta"] - prev["tb"] > 0.45 or prev["end"]
                    or any(prev["a"] < bt <= tk["a"] for bt in breaks)):
                groups.append(cur)
                cur = []
        cur.append(tk)
    if cur:
        groups.append(cur)
    caps = []
    for gi, g in enumerate(groups):
        pid = spec.get("cap_presets", {}).get(gi) or A7_ORDER[(gi + spec.get("preset_shift", 0)) % len(A7_ORDER)]
        base_font = "lemon" if lemon_every and (gi + spec.get("preset_shift", 0)) % lemon_every == lemon_every - 1 else "mont"
        items, keyed = [], False
        for tk in g:
            tok = keys.get(_bare(tk["txt"]))
            if tok:
                keyed = True
            items.append([tk["txt"], tok or "white", tk["ta"]])
        if not keyed and spec.get("auto_keys", True):
            cand = [j for j, it in enumerate(items) if _bare(it[0]) not in STOP and len(_bare(it[0])) >= 3]
            if cand:
                j = max(cand, key=lambda j: (len(_bare(items[j][0])), j))
                col = PRESETS[pid]["color"]
                if col.lower() == "#ffffff":
                    col = "yellow"
                items[j][1] = col + (":italic:poppins" if rng.random() < 0.35 and base_font == "mont" else "")
        t0 = g[0]["ta"]
        t1 = min(g[-1]["tb"] + 0.25, g[-1]["seg_t1"])
        if gi + 1 < len(groups):
            t1 = min(t1, groups[gi + 1][0]["ta"])
        t1 = max(t1, t0 + 0.3)
        caps.append(Caption(t0, t1, [tuple(it) for it in items], pid, base_font, gi))
    return caps
