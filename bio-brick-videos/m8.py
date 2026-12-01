"""MODULE 8 — ARCHAEA (SLG 8.1–8.4)."""
import math
import random
from engine import (W, H, C, brick, plate_top, tile, text, rich_bullet, font, text_w, set_c,
                    rrect, alpha, shade, clamp, lerp, prog, ease_out_back, ease_out_bounce,
                    ease_out_cubic, ease_in_out, stud_top, arrow, curved_arrow, star, burst)
from scenes import (TitleScene, LessonScene, BulletsScene, CompareScene, QuizScene, AlertScene,
                    FixScene, RecapScene, CustomScene, heading)
from diagrams import Graph, tag, pop, drop, panel, membrane_ring
import organisms as org

FILENAME = 'Module8_Archaea_BrickBio.mp4'
L1, L2, L3, L4 = ('8.1 Structure & Function', '8.2 Classification', '8.3 Importance',
                  '8.4 Origin of Eukaryotes')


# ============================================================ Great Salt Lake
def d_saltlake(S, ctx, t):
    heading(ctx, 'MYSTERY: THE TWO-COLOR LAKE', t, size=62, sub='Great Salt Lake, Utah · visible from space')
    tl = S.tl
    x0, y0, w, h = 260, 260, 1400, 600
    p = pop(t, 0.4)
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x0 + w / 2, y0 + h / 2)
    ctx.scale(p, p)
    ctx.translate(-w / 2, -h / 2)
    tile(ctx, 0, 0, w, h, C['tan'], radius=24)
    rnd = random.Random(2)
    pitch = 50
    for i in range(1, w // pitch):
        for j in range(1, h // pitch):
            x, y = i * pitch, j * pitch
            inside = ((x - w / 2) / (w * 0.44)) ** 2 + ((y - h / 2) / (h * 0.42)) ** 2 < 1
            if not inside:
                continue
            north = y < h / 2 - (x - w / 2) * 0.12
            reveal = t >= tl.b(1)
            col = (C['pink'] if north else C['green']) if reveal else C['sky']
            if reveal:
                k = clamp((t - tl.b(1) - (x / w) * 0.6) / 0.3)
                col = tuple(lerp(C['sky'][q], col[q], k) for q in range(4))
            stud_top(ctx, x, y, pitch * 0.38, col)
    # causeway
    set_c(ctx, C['dgray'])
    ctx.set_line_width(14)
    ctx.move_to(80, h / 2 + (w / 2 - 80) * 0.12)
    ctx.line_to(w - 80, h / 2 - (w / 2 - 80) * 0.12)
    ctx.stroke()
    set_c(ctx, C['white'])
    ctx.set_line_width(3)
    ctx.set_dash([14, 10])
    ctx.move_to(80, h / 2 + (w / 2 - 80) * 0.12)
    ctx.line_to(w - 80, h / 2 - (w / 2 - 80) * 0.12)
    ctx.stroke()
    ctx.set_dash([])
    ctx.restore()
    tag(ctx, 'railroad causeway', 1460, 600, C['dgray'], size=24, p=prog(t, tl.b(0) + 1, 0.4))
    if t >= tl.b(1):
        tag(ctx, 'PINK = halophilic ARCHAEA (carotenoids)', 760, 330, C['magenta'], size=30,
            p=prog(t, tl.b(1) + 0.6, 0.4))
        org.archaeon(ctx, 400, 450, 0.8, t, color=C['pink'])
    if t >= tl.b(2):
        tag(ctx, 'GREEN = algae (chlorophyll)', 1150, 800, C['green'], size=30,
            p=prog(t, tl.b(2), 0.4))
        org.green_alga(ctx, 1500, 740, 0.7, t)


def s_saltlake(S):
    S.snd(S.tl.b(1) + 0.2, 'whoosh', 0.6)
    S.snd(S.tl.b(1) + 0.6, 'ding', 0.7)
    S.snd(S.tl.b(2), 'snap', 0.6)


# ============================================================ tree of life
def d_tree(S, ctx, t):
    heading(ctx, 'ARCHAEA GET THEIR OWN DOMAIN', t, size=60)
    tl = S.tl
    # left: old Monera
    p = pop(t, tl.b(0))
    if p > 0:
        ctx.save()
        ctx.translate(330, 420)
        ctx.scale(p, p)
        tile(ctx, -230, -140, 460, 290, C['white'], radius=18)
        text(ctx, 'OLD: "MONERA"', 0, -120, 34, C['dgray'], heavy=True, shadow=False)
        org.rod(ctx, -80, 10, 0.8, t, color=C['blue'])
        org.archaeon(ctx, 90, 10, 0.75, t)
        text(ctx, 'all prokaryotes lumped together', 0, 90, 24, C['black'], bold=True,
             shadow=False)
        ctx.restore()
        if t > tl.b(1):
            k = prog(t, tl.b(1), 0.3)
            set_c(ctx, alpha(C['red'], k))
            ctx.set_line_width(12)
            ctx.move_to(120, 300)
            ctx.line_to(540, 540)
            ctx.stroke()
    # right: Woese tree with Archaea sister to Eukarya
    pt = prog(t, tl.b(1), 1.0)
    if pt > 0:
        rx, ry = 820, 860
        set_c(ctx, C['white'])
        ctx.set_line_width(10)
        ctx.set_line_cap(1)
        segs = [((rx, ry), (rx + 200, ry - 120)), ((rx + 200, ry - 120), (rx + 40, ry - 460)),
                ((rx + 200, ry - 120), (rx + 520, ry - 300)), ((rx + 520, ry - 300), (rx + 380, ry - 470)),
                ((rx + 520, ry - 300), (rx + 840, ry - 470))]
        for k, (a_, b_) in enumerate(segs):
            pk = clamp(pt * 5 - k)
            if pk <= 0:
                continue
            ctx.move_to(*a_)
            ctx.line_to(lerp(a_[0], b_[0], pk), lerp(a_[1], b_[1], pk))
            ctx.stroke()
        tag(ctx, 'BACTERIA', rx + 40, ry - 500, C['blue'], size=34, p=prog(t, tl.b(1) + 0.5, 0.4))
        tag(ctx, 'ARCHAEA', rx + 380, ry - 510, C['orange'], size=34, p=prog(t, tl.b(1) + 0.8, 0.4))
        tag(ctx, 'EUKARYA', rx + 840, ry - 510, C['green'], size=34, p=prog(t, tl.b(1) + 1.0, 0.4))
        tag(ctx, 'common ancestor', rx, ry + 40, C['dgray'], size=24, p=prog(t, tl.b(1), 0.4))
    if t > tl.b(2):
        pc = pop(t, tl.b(2))
        ctx.save()
        ctx.translate(1430, 560)
        ctx.scale(pc, pc)
        burst(ctx, 0, 0, 120, C['yellow'], n=14, rot=t * 0.5)
        text(ctx, 'CLOSER', 0, -44, 30, C['black'], heavy=True, shadow=False)
        text(ctx, 'COUSINS!', 0, -8, 30, C['red'], heavy=True, shadow=False)
        ctx.restore()
    if len(S.beats) > 3 and t > tl.b(3):
        groups = [('Euryarchaeota', 'orange'), ('TACK', 'red'), ('Asgard', 'purple'), ('DPANN', 'teal')]
        for i, (g, c) in enumerate(groups):
            tag(ctx, g, 370 + i * 380, 930 - 20, C[c], size=30, p=prog(t, tl.b(3) + i * 0.3, 0.4))


def s_tree(S):
    S.snd(S.tl.b(1), 'stamp', 0.8)
    S.snd(S.tl.b(2), 'ding', 0.7)
    if len(S.beats) > 3:
        for i in range(4):
            S.snd(S.tl.b(3) + i * 0.3, 'snap', 0.6)


# ============================================================ membrane lipids
def lipid(ctx, x, y, s, head_col, tail_col, up=True, ether=False, branched=False, span=False, a=1.0):
    d = -1 if up else 1
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    stud_top(ctx, 0, 0, 14, head_col, a)
    L = 150 if span else 70
    for k in (-7, 7):
        set_c(ctx, alpha(tail_col, a))
        ctx.set_line_width(5)
        ctx.move_to(k, -d * 14)
        for i in range(10):
            yy = -d * (14 + (i + 1) * L / 10)
            ctx.line_to(k + (4 if i % 2 else -4), yy)
            if branched and i % 2 == 0:
                ctx.line_to(k + (4 if i % 2 else -4) + (10 if k > 0 else -10), yy - d * 3)
                ctx.move_to(k + (4 if i % 2 else -4), yy)
        ctx.stroke()
    if span:
        stud_top(ctx, 0, -d * (14 + L + 14), 14, head_col, a)
    # linkage marker
    set_c(ctx, alpha(C['red'] if ether else C['blue'], a))
    ctx.arc(0, -d * 18, 6, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def d_membrane(S, ctx, t):
    heading(ctx, 'THE ARCHAEAL MEMBRANE SECRET', t, size=60)
    tl = S.tl
    # left: bacteria / eukarya
    pl = prog(t, tl.b(1), 0.45)
    panel(ctx, 100, 240, 820, 680, 'BACTERIA & EUKARYA', C['blue'], p=pl)
    if pl >= 1:
        for i in range(9):
            lipid(ctx, 220 + i * 70, 490, 1.0, C['yellow'], C['dgray'], up=False)
            lipid(ctx, 220 + i * 70, 660, 1.0, C['yellow'], C['dgray'], up=True)
        text(ctx, 'BILAYER · straight fatty acid tails', 510, 740, 30, C['black'], heavy=True,
             shadow=False)
        tag(ctx, 'ESTER linkage', 510, 830, C['blue'], size=30)
    pr = prog(t, tl.b(2), 0.45)
    panel(ctx, 1000, 240, 820, 680, 'ARCHAEA', C['orange'], p=pr)
    if pr >= 1:
        mono = t >= tl.b(3)
        for i in range(9):
            x = 1120 + i * 70
            if mono and i >= 5:
                lipid(ctx, x, 490, 1.0, C['yellow'], C['brown'], up=False, ether=True,
                      branched=True, span=True)
            else:
                lipid(ctx, x, 490, 1.0, C['yellow'], C['brown'], up=False, ether=True, branched=True)
                lipid(ctx, x, 660, 1.0, C['yellow'], C['brown'], up=True, ether=True, branched=True)
        text(ctx, 'branched ISOPRENOID tails', 1410, 740, 30, C['black'], heavy=True, shadow=False)
        tag(ctx, 'ETHER linkage = heat-stable', 1410, 830, C['red'], size=30)
        if mono:
            tag(ctx, 'MONOLAYER (tetraether)', 1640, 575, C['purple'], size=24,
                p=prog(t, tl.b(3), 0.4))
            tag(ctx, 'bilayer (diether)', 1220, 575, C['teal'], size=24, p=prog(t, tl.b(3) + 0.3, 0.4))


def s_membrane(S):
    S.snd(S.tl.b(1), 'snap', 0.7)
    S.snd(S.tl.b(2), 'snap', 0.7)
    S.snd(S.tl.b(3), 'boom', 0.6)
    S.shake_events = [(S.tl.b(3), 8, 0.3)]


# ============================================================ growth curves
def d_growth(S, ctx, t):
    heading(ctx, 'WHO LIKES IT HOT (OR COLD)?', t, size=60, sub='growth rate vs temperature')
    tl = S.tl
    g = Graph(120, 250, 1680, 690, (-10, 130), (0, 10), pad=(120, 40, 50, 90))
    pg = prog(t, 0.4, 0.4)
    if pg <= 0:
        return
    g.frame(ctx, 'Temperature (°C)', 'Growth rate', a=pg,
            xticks=[(0, '0'), (20, '20'), (40, '40'), (60, '60'), (80, '80'), (100, '100'), (120, '120')])

    def bump(mn, op, mx, peak=8.5):
        def f(x):
            if x <= mn or x >= mx:
                return 0
            if x <= op:
                u = (x - mn) / (op - mn)
                return peak * u ** 1.6
            u = (mx - x) / (mx - op)
            return peak * u ** 0.6
        return f
    curves = [('PSYCHROPHILE', -8, 10, 19, 'sky', 0), ('MESOPHILE', 12, 37, 47, 'green', 1),
              ('THERMOPHILE', 40, 62, 75, 'orange', 2), ('HYPERTHERMOPHILE', 65, 100, 122, 'red', 3)]
    for (nm, mn, op, mx, col, b) in curves:
        b = min(b + 1, len(S.beats) - 1)
        p = prog(t, tl.b(b), 1.0)
        if p <= 0:
            continue
        g.curve(ctx, bump(mn, op, mx), mn, mx, C[col], p=p, w=9)
        if p >= 1:
            tag(ctx, nm, g.px(op), g.py(8.5) - 40, C[col], size=24)
    if t >= tl.b(1):
        pm = prog(t, tl.b(1) + 1.2, 0.4)
        if pm > 0:
            for (v, lab) in ((-8, 'min'), (10, 'optimum'), (19, 'max')):
                g.vline(ctx, v, C['navy'], None, a=pm * 0.7, dash=(8, 8))
                text(ctx, lab, g.px(v), g.py(0) - 40, 22, C['navy'], heavy=True, a=pm, shadow=False)
    if len(S.beats) > 4 and t >= tl.b(4):
        pr = pop(t, tl.b(4))
        ctx.save()
        ctx.translate(g.px(108), g.py(6))
        ctx.scale(pr, pr)
        tile(ctx, -190, -70, 380, 150, C['yellow'], radius=14, border_studs=False)
        text(ctx, 'RECORD: 122 °C', 0, -56, 32, C['red'], heavy=True, shadow=False)
        text(ctx, 'Methanopyrus kandleri', 0, -14, 26, C['black'], bold=True, shadow=False)
        text(ctx, 'Pyrolobus fumarii: 113 °C', 0, 24, 24, C['black'], bold=True, shadow=False)
        ctx.restore()


def s_growth(S):
    for b in range(1, min(5, len(S.beats))):
        S.snd(S.tl.b(b) + 0.1, 'whoosh', 0.4)
    if len(S.beats) > 4:
        S.snd(S.tl.b(4), 'boom', 0.7)
        S.shake_events = [(S.tl.b(4), 10, 0.35)]


# ============================================================ extreme meters
def d_meters(S, ctx, t):
    heading(ctx, 'EXTREME METERS', t, size=66)
    tl = S.tl
    # pH bar
    p = prog(t, tl.b(0), 0.5)
    if p > 0:
        x0, y0, w = 200, 330, 1520
        text(ctx, 'pH', 140, y0 - 6, 40, C['white'], heavy=True, outline=C['black'], outline_w=6)
        for i in range(15):
            k = i / 14
            col = (lerp(0.9, 0.2, k), lerp(0.2, 0.3, k * (1 - k) * 4) + 0.2, lerp(0.1, 0.8, k), 1)
            if i / 14 <= p:
                brick(ctx, x0 + i * w / 15, y0, w / 15 - 6, 70, col, stud_w=24, radius=6)
                text(ctx, str(i), x0 + i * w / 15 + w / 30 - 3, y0 + 14, 30, C['white'], heavy=True,
                     shadow=False)
        pm = pop(t, tl.b(0) + 0.8)
        if pm > 0:
            mx = x0 + 0.85 * w / 15
            arrow(ctx, mx, y0 + 190, mx, y0 + 85, C['yellow'], w=10, head=30, a=pm)
            tag(ctx, 'Picrophilus: pH ~0.7–1 !', mx + 230, y0 + 200, C['red'], size=30, p=pm)
            text(ctx, 'hyperacidophiles: optimum below pH 3', x0 + w - 300, y0 + 110, 28, C['white'],
                 heavy=True, outline=C['black'], outline_w=5)
    # salt bar
    p2 = prog(t, tl.b(1), 0.5)
    if p2 > 0:
        g = Graph(140, 560, 1640, 380, (0, 5), (0, 3), pad=(140, 40, 40, 80))
        g.frame(ctx, '', '', a=p2, title='Dissolved salt (molar)')
        bars = [(0.8, 0.6, 'seawater ~0.6 M', 'sky'), (2.2, 2.5, 'halophile minimum ~2.5 M', 'orange'),
                (3.6, 4.6, 'Halorhabdus: 4.6 M', 'red')]
        for i, (xv, v, lab, col) in enumerate(bars):
            pb = prog(t, tl.b(1) + 0.3 + i * 0.5, 0.6)
            yb = g.py(1.5)
            X0 = g.px(0)
            wv = (g.px(v) - g.px(0)) * pb
            brick(ctx, X0, g.y + 90 + i * 85, max(10, wv), 60, C[col], stud_w=22, radius=6)
            if pb >= 1:
                text(ctx, lab, X0 + 20, g.y + 104 + i * 85, 30, C['white'], heavy=True,
                     align='left', shadow=False, outline=C['black'], outline_w=5)
        org.salt(ctx, 1640, 760, 1.0, t, a=p2)


def s_meters(S):
    S.snd(S.tl.b(0) + 0.8, 'pop', 0.7)
    for i in range(3):
        S.snd(S.tl.b(1) + 0.9 + i * 0.5, 'snap', 0.6)


# ============================================================ methanogen equation
def d_methano(S, ctx, t):
    heading(ctx, 'METHANOGENS', t, size=70, sub='anaerobic gas factories')
    tl = S.tl
    parts = [('CO2', 'dgray', 'carbon source'), ('+', None, ''), ('4 H2', 'sky', 'energy source'),
             ('→', None, ''), ('CH4', 'orange', 'methane!'), ('+', None, ''), ('2 H2O', 'blue', '')]
    x = 200
    for i, (s_, col, sub) in enumerate(parts):
        p = pop(t, tl.b(1) + i * 0.25)
        font(ctx, 64, heavy=True)
        w = text_w(ctx, s_) + (60 if col else 30)
        if p > 0:
            ctx.save()
            ctx.translate(x + w / 2, 460)
            ctx.scale(p, p)
            if col:
                brick(ctx, -w / 2, -60, w, 120, C[col], stud_w=30)
            text(ctx, s_, 0, -42, 64, C['white'], heavy=True, outline=C['black'] if not col else None,
                 outline_w=8, shadow=bool(col))
            if sub:
                text(ctx, sub, 0, 80, 26, C['yellow'], heavy=True, outline=C['black'], outline_w=5)
            ctx.restore()
        x += w + 30
    org.bubbles(ctx, 1700, 460, 1.4, t)
    homes = [('swamps & wetlands', org.plant), ('cow & human guts', org.gut), ('O2-free zones', org.bubbles)]
    for i, (s_, fn) in enumerate(homes):
        p = pop(t, tl.b(2) + i * 0.4)
        if p <= 0:
            continue
        ctx.save()
        ctx.translate(400 + i * 560, 760)
        ctx.scale(p, p)
        tile(ctx, -240, -110, 480, 220, C['white'], radius=16)
        fn(ctx, -150, 0, 0.9, t)
        text(ctx, s_, 60, 0, 32, C['black'], heavy=True, valign='middle', max_w=290, shadow=False)
        ctx.restore()


def s_methano(S):
    for i in range(7):
        S.snd(S.tl.b(1) + i * 0.25 + 0.05, 'pop', 0.5)
    for i in range(3):
        S.snd(S.tl.b(2) + i * 0.4 + 0.05, 'snap', 0.6)


# ============================================================ nitrite graph
def d_nitrite(S, ctx, t):
    heading(ctx, 'ARCHAEA & THE OCEAN NITROGEN CYCLE', t, size=54, sub='North Sea study (Wuchter et al., 2006) – trend sketch')
    tl = S.tl
    g = Graph(160, 260, 1600, 650, (0, 6), (0, 10), pad=(130, 50, 60, 90))
    pg = prog(t, 0.4, 0.4)
    if pg <= 0:
        return
    g.frame(ctx, 'Season →', 'Relative level', a=pg,
            xticks=[(0.5, 'late summer'), (2, 'fall'), (3.5, 'winter'), (5, 'early spring')])
    cren = lambda x: 1 + 7.5 / (1 + math.exp(-(x - 2.5) * 1.8)) - (0.9 * max(0, x - 4.5) ** 2)
    nit = lambda x: 0.6 + 6.5 / (1 + math.exp(-(x - 2.8) * 1.7)) - (0.8 * max(0, x - 4.6) ** 2)
    g.curve(ctx, cren, 0, 6, C['orange'], p=prog(t, tl.b(0) + 0.5, 2.0), w=9, studs=12)
    g.curve(ctx, nit, 0, 6, C['purple'], p=prog(t, tl.b(1), 2.0), w=9, studs=12, dash=(20, 10))
    tag(ctx, 'Crenarchaeota abundance', g.px(1.2), g.py(9), C['orange'], size=28, p=prog(t, tl.b(0) + 1, 0.4))
    tag(ctx, 'nitrite (from ammonia)', g.px(1.2), g.py(7.6), C['purple'], size=28, p=prog(t, tl.b(1) + 1, 0.4))
    if t > tl.b(2):
        tag(ctx, 'RISE TOGETHER → archaea oxidize NH3 → NO2-', g.px(4.0), g.py(2.3), C['red'], size=30,
            p=prog(t, tl.b(2), 0.4))


def s_nitrite(S):
    S.snd(S.tl.b(2), 'ding', 0.7)


# ============================================================ endosymbiosis
def d_endo(S, ctx, t):
    heading(ctx, 'ENDOSYMBIOSIS', t, size=70, sub='Lynn Margulis · "a cell swallowed a cell… and kept it"')
    tl = S.tl
    cx, cy = 700, 590
    R = 240
    # host
    k_fold = prog(t, tl.b(0), 1.5)
    p = pop(t, 0.4)
    if p > 0:
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(p, p)
        ctx.new_path()
        for i in range(73):
            ang = i / 72 * 2 * math.pi
            rr = R + 10 * math.sin(ang * 5 + t * 1.2)
            ctx.line_to(rr * math.cos(ang), rr * 0.8 * math.sin(ang))
        ctx.close_path()
        set_c(ctx, alpha(C['tan'], 0.95))
        ctx.fill_preserve()
        set_c(ctx, shade(C['tan'], 0.5))
        ctx.set_line_width(6)
        ctx.stroke()
        # infolding membrane -> nucleus
        nr = 70 * k_fold
        if nr > 5:
            set_c(ctx, alpha(C['purple'], 0.85))
            ctx.arc(-40, -10, nr, 0, 2 * math.pi)
            ctx.fill()
            set_c(ctx, C['purple'])
            ctx.set_line_width(4)
            ctx.arc(-40, -10, nr + 10, 0, 2 * math.pi)
            ctx.stroke()
            if k_fold >= 1:
                text(ctx, 'nucleus', -40, -24, 26, C['white'], heavy=True, shadow=False)
        ctx.restore()
        tag(ctx, 'host cell (anaerobic, heterotrophic)', cx, cy - 280, C['brown'], size=26,
            p=prog(t, 0.6, 0.4))
    # alpha-proteobacterium engulfed
    t1 = tl.b(1)
    if t > t1:
        k = ease_in_out(prog(t, t1, 2.2))
        bx = lerp(1250, cx + 110, k)
        by = lerp(380, cy + 70, k)
        if k < 1:
            org.rod(ctx, bx, by, 0.9, t, color=C['orange'])
            tag(ctx, 'aerobic α-proteobacterium', 1350, 300, C['orange'], size=26, p=1 - k * 0.999)
        else:
            org.mitochondrion(ctx, bx, by, 0.85, t)
            membrane_ring(ctx, bx, by, 66, C['orange'], a=0.0)
            tag(ctx, 'MITOCHONDRION', bx, by + 70, C['orange'], size=26, p=prog(t, t1 + 2.2, 0.4))
    t2 = tl.b(2)
    if t > t2:
        k = ease_in_out(prog(t, t2, 2.2))
        bx = lerp(1300, cx + 60, k)
        by = lerp(820, cy - 120, k)
        if k < 1:
            org.rod(ctx, bx, by, 0.9, t, color=C['teal'], flag=False)
            tag(ctx, 'cyanobacterium', 1350, 900, C['teal'], size=26, p=1 - k * 0.999)
        else:
            org.chloroplast(ctx, bx, by, 0.9, t)
            tag(ctx, 'CHLOROPLAST (2 membranes)', bx + 60, by - 60, C['green'], size=26,
                p=prog(t, t2 + 2.2, 0.4))
    if len(S.beats) > 3 and t > tl.b(3):
        p3 = pop(t, tl.b(3))
        ctx.save()
        ctx.translate(1450, 600)
        ctx.scale(p3, p3)
        tile(ctx, -340, -260, 680, 520, C['white'], radius=18)
        text(ctx, 'SECONDARY ENDOSYMBIOSIS', 0, -240, 32, C['red'], heavy=True, shadow=False)
        org.eukcell(ctx, -150, -60, 1.3, t, color=C['sky'])
        arrow(ctx, -40, -60, 60, -60, C['black'], w=6, head=20)
        org.green_alga(ctx, 160, -60, 1.0, t)
        for k_ in range(4):
            set_c(ctx, [C['green'], C['green'], C['red'], C['red']][k_])
            ctx.set_line_width(5)
            ctx.arc(0, 110, 70 - k_ * 12, 0, 2 * math.pi)
            ctx.stroke()
        text(ctx, 'eukaryote eats a red/green ALGA', 0, 200, 26, C['black'], bold=True, shadow=False)
        text(ctx, '→ plastid with 3 or 4 membranes', 0, 232, 26, C['red'], heavy=True, shadow=False)
        ctx.restore()


def s_endo(S):
    S.snd(S.tl.b(1) + 2.2, 'ding', 0.6)
    S.snd(S.tl.b(2) + 2.2, 'ding', 0.6)
    if len(S.beats) > 3:
        S.snd(S.tl.b(3), 'boom', 0.6)


# ============================================================ SCENES
SCENES = [
    TitleScene([
        "Welcome back to Brick Bio! Module 8: Archaea, the life forms that laugh at boiling water and salt lakes.",
        "Ancient, extreme, and secretly our closest prokaryote cousins. Let's build!",
    ], kicker='BIOLOGY 3 · QUARTER FINALS REVIEW', title='ARCHAEA',
        sub='Module 8 · the extremophiles',
        chips=['8.1 Structure', '8.2 Classification', '8.3 Importance', '8.4 Eukaryote Origins']),

    LessonScene([
        "Lesson 8.1! What makes an archaeon an archaeon?",
        "Your mission: trace how archaea were grouped and named, and how their structure helps them survive anywhere.",
    ], lesson=L1, code='8.1', title='Structural & Functional Diversity of Archaea',
        goals=['Trace the grouping & naming of Archaea; link structure to survival']),

    CustomScene([
        "Mystery time! Look at the Great Salt Lake in Utah. A railroad causeway splits it in two.",
        "The north side is pink! That's the carotenoid pigment of halophilic, salt-loving archaea like Halobacterium salinarum.",
        "The south side is green, from the chlorophyll of algae. You can see the two colors from space!",
    ], d_saltlake, s_saltlake, lesson=L1),

    CustomScene([
        "Archaea used to be lumped with bacteria in a kingdom called Monera, and they were called archaebacteria.",
        "Then Carl Woese used 16S rRNA to make domains the highest rank: Bacteria, Archaea, and Eukarya.",
        "Plot twist: by molecular and biochemical features, archaea are more closely related to Eukarya than to bacteria!",
        "Archaea once had two main phyla, Euryarchaeota and Crenarchaeota. Now we also have the TACK superphylum, Asgard, and DPANN.",
    ], d_tree, s_tree, lesson=L1),

    CompareScene([
        "Archaea versus bacteria. Both are prokaryotes with circular chromosomes. But check the differences.",
        "Cell wall: archaea have no peptidoglycan. Bacteria do.",
        "Membrane lipids: archaea use branched chains joined by ether linkages, in a monolayer or a bilayer. Bacteria use straight chains with ester linkages in a bilayer.",
        "DNA copying: archaea have multiple origins of replication and multiple RNA polymerases. Bacteria have one of each.",
        "Starter tRNA: methionine for archaea, formyl-methionine for bacteria.",
        "Archaea resist many antibiotics, and they have no Calvin cycle. Bacteria are antibiotic-sensitive and can have one.",
    ], lesson=L1, heading='ARCHAEA vs BACTERIA', left='ARCHAEA', lc='orange', right='BACTERIA', rc='blue',
        label_w=360,
        rows=[('Cell wall', '**no** peptidoglycan', '**has** peptidoglycan'),
              ('Membrane', '**branched**, **ETHER**-linked · mono- or bilayer', 'straight, **ESTER**-linked · bilayer'),
              ('Replication', '**multiple** origins · multiple RNA polymerases', '**single** origin · one RNA polymerase'),
              ('Initiator tRNA', '**methionine**', '**formyl**-methionine'),
              ('Antibiotics / Calvin', '**resistant** · **no** Calvin cycle', 'sensitive · Calvin cycle **yes**')]),

    CustomScene([
        "The real secret is in the membrane, thanks to an ancient split called the lipid divide.",
        "Bacteria and eukaryotes build membranes from straight fatty acid tails, connected with ester linkages, in a bilayer.",
        "Archaea use branched isoprenoid tails connected by ether linkages. Ether bonds are chemically stable, so they hold up in high heat.",
        "Some archaea fuse the tails into 40-carbon chains that span the whole membrane: a monolayer! It's rigid and resists heat, common in hyperthermophiles. The 20-carbon version makes a diether bilayer.",
    ], d_membrane, s_membrane, lesson=L1),

    BulletsScene([
        "Archaeal cell walls come in four flavors.",
        "Pseudomurein: looks a lot like peptidoglycan, but built from NAT and NAG, probably from convergent evolution.",
        "Methanochondroitin: resembles chondroitin in vertebrates, and wraps cell clumps of Methanosarcina.",
        "The S-layer: the most common archaeal wall, a crystal-like lattice of protein and glycoprotein. It resists bursting, heat, and low pH.",
        "Protein sheath: wraps chains of cells, like in Methanospirillum hungatei, protecting against detergents and proteases.",
    ], lesson=L1, heading='4 KINDS OF ARCHAEAL WALLS', cols=1, size=33, top=260,
        items=[{'text': '**Pseudomurein** – peptidoglycan look-alike (NAT + NAG)', 'icon': 'shield'},
               {'text': '**Methanochondroitin** – like vertebrate chondroitin · Methanosarcina', 'icon': 'archaeon'},
               {'text': '**S-layer** – MOST COMMON · protein/glycoprotein lattice', 'icon': 'archaeon',
                'color': 'yellow'},
               {'text': '**Protein sheath** – wraps filaments · Methanospirillum hungatei', 'icon': 'rod'}],
        at=[1, 2, 3, 4]),

    QuizScene("What links the head and tail of archaeal membrane lipids?",
              ['Ester bonds', 'Ether bonds', 'Peptide bonds', 'Hydrogen bonds'], 1,
              "Ether bonds, with branched isoprenoid tails. Super stable in heat.", lesson=L1),

    LessonScene([
        "Lesson 8.2! Let's sort archaea by the extreme places they call home.",
        "Your mission: classify archaea as psychrophiles, thermophiles, acidophiles, halophiles, and methanogens.",
    ], lesson=L2, code='8.2', title='Classification of Archaea',
        goals=['Classify archaea by the extreme conditions they live in']),

    BulletsScene([
        "Check out Morning Glory Pool in Yellowstone, a hot spring at about 70 °C. Its blue and yellow colors come from heat-loving microbes!",
        "Organisms that thrive in extreme conditions are extremophiles. Extremophilic organisms need the extremes to grow.",
        "Extremotolerant organisms grow fine in normal conditions, but can tolerate extremes.",
        "Their secret: proteins that stay stable and active in their harsh habitat.",
    ], lesson=L2, heading='EXTREMOPHILES', sub='Morning Glory Pool, Yellowstone · ~70 °C',
        items=[{'text': '**Extremophilic** = NEEDS extreme conditions to grow', 'icon': 'flame'},
               {'text': '**Extremotolerant** = grows normally, **tolerates** extremes', 'icon': 'shield'},
               {'text': 'Secret: proteins **stable & active** under extreme conditions', 'icon': 'dna',
                'color': 'yellow'}],
        at=[1, 2, 3]),

    CustomScene([
        "Every microbe has a minimum, an optimum, and a maximum growth temperature. Here's a psychrophile, the cold lover.",
        "Extreme psychrophiles grow best below 15 °C, and can't grow above 20. Like Cenarchaeum symbiosum, living in sponges at about 10 °C.",
        "Mesophiles, like most human-loving bacteria, peak around body temperature.",
        "Hyperthermophiles grow best above 80 °C!",
        "Record holders: Pyrolobus fumarii grows up to 113 °C, and Methanopyrus kandleri, up to 122!",
    ], d_growth, s_growth, lesson=L2),

    CustomScene([
        "Hyperacidophiles grow best below pH 3. Picrophilus torridus prefers pH 0.7. That's stronger than stomach acid!",
        "Extreme halophiles need more than 2.5 molar salt. In fresh water they burst. Find them in the Great Salt Lake and the Dead Sea.",
    ], d_meters, s_meters, lesson=L2),

    CustomScene([
        "Last class: methanogens. They are anaerobic, so oxygen-free places only.",
        "They use hydrogen as their energy source and carbon dioxide as their carbon source, and they release methane, natural gas.",
        "You'll find them in wetlands and in the guts of cows and humans. Examples: Methanobrevibacter ruminantium and Methanococcus jannaschii.",
    ], d_methano, s_methano, lesson=L2),

    AlertScene([
        "Exam alert! Memorize these cut-offs.",
        "Psychrophiles: optimum below 15 °C. Hyperthermophiles: optimum above 80 °C.",
        "Acidophiles: optimum below pH 3. Halophiles: above 2.5 molar salt.",
        "And methanogens: no oxygen, and they make methane.",
    ], lesson=L2, big='THE MAGIC NUMBERS',
        points=['Psychrophile **< 15 °C** · Hyperthermophile **> 80 °C**',
                'Acidophile **< pH 3** · Halophile **> 2.5 M** salt',
                'Methanogen: **no O2**, makes **CH4**']),

    QuizScene("An archaeon grows best at 95 °C. It is a...",
              ['Psychrophile', 'Halophile', 'Hyperthermophile', 'Methanogen'], 2,
              "Hyperthermophile: optimum growth above 80 °C.", lesson=L2),

    LessonScene([
        "Lesson 8.3! Why should humans care about archaea?",
        "Your mission: assess their ecological, medical, food, and industrial importance.",
    ], lesson=L3, code='8.3', title='Importance of Archaea',
        goals=['Assess ecological, medical, food & industrial uses of archaea']),

    BulletsScene([
        "Kimchi question! Which archaea could live in salty, fermented foods? Halophiles! Halophilic archaea show up in salt-fermented fish and other fermented foods, helping with flavor.",
        "Ecologically, archaea help drive the cycles of carbon, nitrogen, sulfur, and hydrogen, and recycle large organic compounds.",
        "Methanogens produce methane in wetlands and in the guts of cows and humans.",
    ], lesson=L3, heading='ARCHAEA IN NATURE', cols=1,
        items=[{'text': '**Halophiles** in kimchi & **salt-fermented fish** → flavor', 'icon': 'fish'},
               {'text': 'Cycle **carbon, nitrogen, sulfur, hydrogen**', 'icon': 'globe'},
               {'text': '**Methanogens** → methane in wetlands & guts', 'icon': 'bubbles', 'color': 'yellow'}],
        at=[0, 1, 2]),

    CustomScene([
        "In the North Sea, Crenarchaeota numbers climbed from fall through winter.",
        "At the same time, nitrite levels rose too.",
        "That means these archaea are oxidizing ammonia into nitrite, a big job in the ocean's nitrogen cycle.",
    ], d_nitrite, s_nitrite, lesson=L3),

    FixScene([
        "Fact check! The guide calls methanogens 'methane oxidizers' and links them to ocean nitrification.",
        "More precisely: methanogens produce methane. The ocean ammonia oxidizers are a different group, the Thaumarchaeota, once counted as Crenarchaeota.",
        "So: methanogens make methane, and ammonia-oxidizing archaea make nitrite.",
    ], lesson=L3, says='Methanogens are "methane oxidizers" and key players in ocean nitrification.',
        actually='Methanogens PRODUCE methane. Ocean nitrification is done by ammonia-oxidizing archaea (Thaumarchaeota, once grouped with Crenarchaeota).',
        tip='Methanogens → make CH4 · Ammonia-oxidizing archaea → make NO2-'),

    BulletsScene([
        "Archaea are tough, so their enzymes are tough. These are called extremozymes.",
        "In medicine: archaeocins are a new class of antibiotics from Haloarchaea and Sulfolobus.",
        "In your gut, Methanomassiliicoccus luminyensis breaks down trimethylamine, or TMA, which may lower heart risk and help prevent trimethylaminuria.",
        "In biotech: heat-stable proofreading DNA polymerases from Pyrococcus furiosus and Thermococcus litoralis, used for copying DNA.",
        "And so far, no archaeon has been proven to cause human disease.",
    ], lesson=L3, heading='ARCHAEA IN MEDICINE & BIOTECH', cols=1, size=32, top=260,
        items=[{'text': '**Extremozymes** = super-stable enzymes', 'icon': 'bolt'},
               {'text': '**Archaeocins** – new antibiotics (Haloarchaea, Sulfolobus)', 'icon': 'pill'},
               {'text': 'Gut: **M. luminyensis** breaks down **TMA** → heart health', 'icon': 'gut'},
               {'text': '**Pyrococcus furiosus**, **Thermococcus litoralis** → heat-stable DNA polymerases',
                'icon': 'dna'},
               {'text': 'No archaeal **pathogen** proven yet', 'icon': 'shield', 'color': 'yellow'}],
        at=[0, 1, 2, 3, 4]),

    BulletsScene([
        "Industry loves archaea too.",
        "Methanogens treat sewage and wastewater and produce biogas.",
        "Pyrococcus furiosus amylases help bleach paper. Thermococcus gammatolerans can handle radioactive waste.",
        "Acidophiles like Metallosphaera extract metals from ore. Halophiles like Halococcus salifodinae make silver nanoparticles. Others clean up heavy metals and power microbial fuel cells.",
        "Food: halophile carotenoids are used as food additives, and heat-stable enzymes help process milk and fruit juice.",
    ], lesson=L3, heading='ARCHAEA AT WORK', cols=2, size=31,
        items=[{'text': '**Sewage** treatment + **biogas** (methanogens)', 'icon': 'factory'},
               {'text': '**Paper bleaching** (P. furiosus) · **radioactive waste**', 'icon': 'flame'},
               {'text': '**Metal extraction**, nanoparticles, bioremediation, fuel cells', 'icon': 'bolt'},
               {'text': 'Food **additives** (carotenoids) · juice & milk processing', 'icon': 'cup',
                'color': 'yellow'}],
        at=[1, 2, 3, 4], max_h=300),

    QuizScene("Which group of archaea is used to treat sewage and make biogas?",
              ['Halophiles', 'Methanogens', 'Psychrophiles', 'Acidophiles'], 1,
              "Methanogens! They break down waste without oxygen and release methane, which is biogas.",
              lesson=L3),

    LessonScene([
        "Lesson 8.4! The biggest upgrade in the history of cells: how eukaryotes evolved from prokaryotes.",
        "Your mission: identify and explain the evidence.",
    ], lesson=L4, code='8.4', title='Evidences of the Evolution of Eukaryotes',
        goals=['Identify & explain evidence that eukaryotes evolved from prokaryotes']),

    BulletsScene([
        "In 1938, Édouard Chatton introduced the terms prokaryote and eukaryote.",
        "The last common ancestor of all eukaryotes had a nucleus with a nuclear envelope and pores, plus mitochondria.",
        "It had a cytoskeleton of actin filaments and microtubules, and flagella or cilia.",
        "And chromosomes made of DNA that divide by mitosis.",
    ], lesson=L4, heading='THE FIRST EUKARYOTE HAD...', sub='terms "prokaryote/eukaryote": Chatton, 1938',
        items=[{'text': '**Nucleus** with nuclear envelope & pores + **mitochondria**', 'icon': 'eukcell'},
               {'text': '**Cytoskeleton** (actin, microtubules) + **flagella / cilia**', 'icon': 'euglena'},
               {'text': '**DNA chromosomes** + cell division by **mitosis**', 'icon': 'dna', 'color': 'yellow'}],
        at=[1, 2, 3]),

    CustomScene([
        "Here's the endosymbiotic theory from Lynn Margulis. First, an anaerobic host cell lost its wall, and its membrane folded inward, forming the nucleus and inner membranes.",
        "Then it swallowed an aerobic alpha-proteobacterium, but didn't digest it! The host gave protection and food, the guest gave energy using oxygen. It became the mitochondrion.",
        "Later, a host swallowed a cyanobacterium. Primary endosymbiosis! That became the chloroplast, with two membranes, in green algae, red algae, plants, and glaucophytes.",
        "In secondary endosymbiosis, a eukaryote swallowed a red or green alga, giving plastids with three or four membranes.",
    ], d_endo, s_endo, lesson=L4),

    AlertScene([
        "Exam alert! The evidence that mitochondria and chloroplasts were once free-living bacteria.",
        "One: they are bacteria-sized and divide by binary fission, using Fts proteins just like bacteria.",
        "Two: they have their own circular DNA.",
        "Three: their ribosomes have 30S and 50S subunits, the bacterial type.",
    ], lesson=L4, label='EVIDENCE ALERT!', big='Mitochondria & chloroplasts = former bacteria',
        points=['Bacteria-**sized** · **binary fission** with **Fts** proteins',
                'Their own **circular DNA**',
                'Bacterial-type ribosomes: **30S + 50S** subunits']),

    QuizScene("Plastids with THREE or FOUR membranes come from...",
              ['Primary endosymbiosis', 'Secondary endosymbiosis', 'Binary fission', 'Conjugation'], 1,
              "Secondary endosymbiosis: a eukaryote engulfed a red or green alga.", lesson=L4),

    RecapScene([
        "Module 8, locked in! Recap time.",
        "Woese made Archaea its own domain, closer to Eukarya than to bacteria.",
        "Ether-linked, branched lipids, sometimes a monolayer, plus walls like the S-layer.",
        "Psychrophiles below 15, hyperthermophiles above 80, acidophiles below pH 3, halophiles above 2.5 molar, and methanogens.",
        "Extremozymes, archaeocins, biogas, metal extraction, and fermented foods.",
        "Endosymbiosis: alpha-proteobacteria became mitochondria, cyanobacteria became chloroplasts.",
        "Next up, Module 9: Protists, the misfits of the eukaryotes!",
    ], lesson='Module 8 Recap', heading='MODULE 8: LOCKED IN!',
        items=['**Archaea** = own domain, closer to **Eukarya**',
               '**Ether** lipids, branched · **monolayer** in heat lovers · **S-layer**',
               '**<15 °C** · **>80 °C** · **<pH 3** · **>2.5 M** · **methanogens**',
               '**Extremozymes**, archaeocins, biogas, metals, food',
               '**Endosymbiosis**: α-proteo → mito · cyano → chloroplast',
               'Next: **PROTISTS**!']),
]
