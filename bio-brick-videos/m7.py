"""MODULE 7 — BACTERIA (SLG 7.1–7.4)."""
import math
import random
from engine import (W, H, C, brick, plate_top, tile, text, rich_bullet, font, text_w, set_c,
                    rrect, alpha, shade, clamp, lerp, prog, ease_out_back, ease_out_bounce,
                    ease_out_cubic, ease_in_out, stud_top, arrow, curved_arrow, star, burst,
                    brick_confetti)
from scenes import (TitleScene, LessonScene, BulletsScene, CompareScene, QuizScene, AlertScene,
                    FixScene, RecapScene, CustomScene, heading)
from diagrams import Graph, tag, pop, drop, panel, membrane_ring
import organisms as org

FILENAME = 'Module7_Bacteria_BrickBio.mp4'
L1, L2, L3, L4 = ('7.1 Diversity & Success', '7.2 Classification', '7.3 Importance',
                  '7.4 Human Impact')


# ============================================================ custom: history + domains
def d_history(S, ctx, t):
    heading(ctx, 'WHO FOUND THEM?', t, size=70)
    tl = S.tl
    events = [(1676, 'Leeuwenhoek', '"animalcules" seen with his\nhand-made microscope', 'blue',
               0), (1838, 'Ehrenberg', 'coins the word\n"bacteria"', 'green', 1),
              (1977, 'Carl Woese', '16S rRNA splits prokaryotes\ninto TWO lineages', 'red', 2)]
    y = 380
    p0 = prog(t, 0.4, 1.2)
    set_c(ctx, C['white'])
    ctx.set_line_width(10)
    ctx.move_to(200, y)
    ctx.line_to(200 + 1520 * ease_out_cubic(p0), y)
    ctx.stroke()
    for i, (yr, who, what, col, b) in enumerate(events):
        x = 360 + i * 600
        p = pop(t, tl.b(b))
        if p <= 0:
            continue
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(p, p)
        brick(ctx, -110, -46, 220, 92, C[col], stud_w=30)
        text(ctx, str(yr), 0, -36, 56, C['white'], heavy=True, shadow=False)
        tile(ctx, -230, 90, 460, 200, C['white'], radius=16, border_studs=False)
        text(ctx, who, 0, 100, 38, C[col], heavy=True, shadow=False)
        text(ctx, what, 0, 154, 28, C['black'], bold=True, shadow=False)
        ctx.restore()
    # three domains tree
    p = pop(t, tl.b(3), 0.5)
    if p > 0:
        cx, cy = 960, 900
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(p, p)
        tag(ctx, 'UNIVERSAL ANCESTOR', 0, 40, C['dgray'], size=26)
        for j, (nm, col, dx) in enumerate((('BACTERIA', 'blue', -560), ('ARCHAEA', 'orange', 0),
                                           ('EUKARYA', 'green', 560))):
            pj = prog(t, tl.b(3) + 0.3 + j * 0.25, 0.4)
            set_c(ctx, C['white'])
            ctx.set_line_width(8)
            ctx.move_to(0, 15)
            ctx.line_to(dx * pj, -40 * pj)
            ctx.stroke()
            if pj > 0.6:
                tag(ctx, nm, dx, -60, C[col], size=34, p=prog(t, tl.b(3) + 0.5 + j * 0.25, 0.4))
        ctx.restore()


def s_history(S):
    S.snd(S.tl.b(3) + 0.3, 'boom', 0.6)
    for b in range(3):
        S.snd(S.tl.b(b) + 0.1, 'snap', 0.8)


# ============================================================ custom: quorum sensing
def d_quorum(S, ctx, t):
    heading(ctx, 'QUORUM SENSING', t, size=70, sub='bacteria "count" their neighbours with chemicals')
    tl = S.tl
    # left: colony box
    bx, by, bw, bh = 110, 280, 820, 640
    tile(ctx, bx, by, bw, bh, C['cream'], radius=20)
    rnd = random.Random(4)
    # density grows from beat0 to beat2
    dens = clamp((t - tl.b(0)) / max(0.1, tl.b(2) - tl.b(0)))
    n = int(4 + 30 * dens)
    on = t >= tl.b(3)
    cells = []
    for i in range(34):
        cells.append((bx + 80 + rnd.random() * (bw - 160), by + 80 + rnd.random() * (bh - 160),
                      rnd.random() * 6.28))
    # autoinducer dots
    nd = int(10 + 140 * dens)
    for i in range(nd):
        x = bx + 30 + rnd.random() * (bw - 60)
        y = by + 30 + rnd.random() * (bh - 60)
        x += math.sin(t * 2 + i) * 6
        set_c(ctx, alpha(C['magenta'], 0.75))
        ctx.arc(x, y, 6, 0, 2 * math.pi)
        ctx.fill()
    for i in range(n):
        x, y, ang = cells[i]
        org.rod(ctx, x, y, 0.6, t + i, angle=ang, color=C['green'],
                glow=(0.6 + 0.4 * math.sin(t * 6 + i)) if on else 0)
    tag(ctx, '= autoinducer', bx + 640, by + bh - 40, C['magenta'], size=24,
        p=prog(t, tl.b(1), 0.4))
    # right: graph
    g = Graph(990, 280, 830, 640, (0, 10), (0, 10))
    pg = prog(t, 0.6, 0.4)
    if pg > 0:
        g.frame(ctx, 'Cell population density  →', 'Autoinducer level  →', a=pg)
        g.curve(ctx, lambda x: 10 / (1 + math.exp(-(x - 5.2) * 0.95)) * 0.95, 0, 10,
                C['magenta'], p=dens if t < tl.b(3) else 1.0, w=8, studs=10)
        pt = prog(t, tl.b(2), 0.4)
        if pt > 0:
            g.hline(ctx, 5.0, C['red'], 'QUORUM (threshold)', a=pt)
        if on:
            pp = pop(t, tl.b(3))
            set_c(ctx, alpha(C['lime'], 0.25 * pp))
            ctx.rectangle(g.px(5.2), g.py(10), g.px(10) - g.px(5.2), g.py(0) - g.py(10))
            ctx.fill()
            tag(ctx, 'GENES SWITCH ON!', g.px(7.4), g.py(2.2), C['green'], size=30, p=pp)


def s_quorum(S):
    S.snd(S.tl.b(2) + 0.1, 'pop', 0.8)
    S.snd(S.tl.b(3) + 0.05, 'boom', 0.8)
    S.snd(S.tl.b(3) + 0.05, 'ding', 0.6)
    S.shake_events = [(S.tl.b(3) + 0.05, 10, 0.35)]


# ============================================================ custom: HGT 3 panels
def d_hgt(S, ctx, t):
    heading(ctx, 'HORIZONTAL GENE TRANSFER', t, size=64, sub='swapping genes with non-offspring')
    tl = S.tl
    pw, ph = 560, 620
    xs = [80, 680, 1280]
    titles = [('TRANSFORMATION', 'blue'), ('TRANSDUCTION', 'purple'), ('CONJUGATION', 'red')]
    for i in range(3):
        t0 = tl.b(i + 1)
        p = prog(t, t0, 0.45)
        panel(ctx, xs[i], 290, pw, ph, titles[i][0], C[titles[i][1]], p=p)
        if p < 1:
            continue
        lt = (t - t0) % 4.0
        cx, cy = xs[i] + pw / 2, 290 + ph / 2 + 20
        if i == 0:
            # dead cell bursts, fragments float to live cell
            k = clamp(lt / 2.5)
            org.rod(ctx, cx - 140, cy - 80, 1.0, t, color=C['dgray'], flag=False,
                    a=1.0 if k < 0.35 else 0.35)
            text(ctx, 'dead donor', cx - 140, cy - 160, 26, C['dgray'], heavy=True,
                 shadow=False)
            for j in range(6):
                fx = lerp(cx - 140 + (j - 3) * 18, cx + 60 + j * 8, ease_in_out(clamp((k - 0.35) / 0.6)))
                fy = lerp(cy - 80 + math.sin(j) * 30, cy + 40 + (j % 2) * 10, ease_in_out(clamp((k - 0.35) / 0.6)))
                if k > 0.3:
                    set_c(ctx, C['red'])
                    ctx.set_line_width(6)
                    ctx.move_to(fx - 14, fy)
                    ctx.line_to(fx + 14, fy + 6)
                    ctx.stroke()
            org.rod(ctx, cx + 120, cy + 100, 1.1, t, color=C['green'])
            text(ctx, 'living "competent" cell', cx + 60, cy + 160, 26, C['green'], heavy=True,
                 shadow=False)
            text(ctx, 'takes up naked DNA', cx, cy + 220, 28, C['black'], bold=True,
                 shadow=False)
        elif i == 1:
            k = clamp(lt / 2.5)
            org.rod(ctx, cx - 150, cy - 60, 0.9, t, color=C['orange'])
            org.rod(ctx, cx + 150, cy + 90, 0.9, t, color=C['green'])
            px = lerp(cx - 150, cx + 150, ease_in_out(k))
            py = lerp(cy - 150, cy + 10, ease_in_out(k)) - math.sin(k * math.pi) * 80
            org.phage(ctx, px, py, 1.0, t)
            set_c(ctx, C['red'])
            ctx.set_line_width(6)
            ctx.move_to(px - 10, py - 40)
            ctx.line_to(px + 10, py - 36)
            ctx.stroke()
            text(ctx, 'a virus (bacteriophage)', cx, cy + 160, 28, C['purple'], heavy=True,
                 shadow=False)
            text(ctx, 'carries the DNA · no contact', cx, cy + 210, 28, C['black'], bold=True,
                 shadow=False)
        else:
            k = clamp(lt / 2.5)
            org.rod(ctx, cx - 120, cy - 10, 1.0, t, color=C['orange'], pili=True)
            org.rod(ctx, cx + 130, cy - 10, 1.0, t, color=C['green'])
            set_c(ctx, C['dgray'])
            ctx.set_line_width(10)
            ctx.move_to(cx - 60, cy - 10)
            ctx.line_to(cx - 60 + 130 * clamp(k * 2), cy - 10)
            ctx.stroke()
            org.plasmid(ctx, cx - 120, cy - 10, 0.35, t, color=C['red'])
            if k > 0.5:
                org.plasmid(ctx, lerp(cx - 30, cx + 130, clamp((k - 0.5) * 2)), cy - 10, 0.35, t,
                            color=C['red'])
            text(ctx, 'sex pilus bridge', cx, cy + 90, 28, C['red'], heavy=True, shadow=False)
            text(ctx, 'plasmid copy moves · contact!', cx, cy + 140, 28, C['black'], bold=True,
                 shadow=False)
            if t - t0 > 1.0:
                tag(ctx, 'MOST COMMON', cx, cy + 215, C['yellow'], size=28, tc=C['black'],
                    p=prog(t, t0 + 1.0, 0.4))


def s_hgt(S):
    for i in range(3):
        S.snd(S.tl.b(i + 1) + 0.1, 'snap', 0.8)
    S.snd(S.tl.b(3) + 1.0, 'ding', 0.6)


# ============================================================ custom: shapes
def d_shapes(S, ctx, t):
    heading(ctx, 'SHAPE CHECK', t, size=70, sub='size: 0.2 – 2 µm · no nucleus · no membrane-bound organelles')
    tl = S.tl
    items = [('COCCUS', 'sphere', org.coccus, {'color': C['purple']}, 0),
             ('BACILLUS', 'rod', org.rod, {'color': C['green']}, 0),
             ('SPIRAL', 'spirillum / spirochete', org.spiral, {'color': C['azure']}, 0)]
    for i, (nm, sub, fn, kw, b) in enumerate(items):
        p = drop(t, tl.b(b) + 0.4 + i * 0.35)
        if p <= 0:
            continue
        x = 360 + i * 600
        y = lerp(-200, 420, p)
        tile(ctx, x - 250, y - 110, 500, 250, C['white'], radius=18)
        fn(ctx, x, y - 5, 1.3, t, **kw)
        text(ctx, nm, x, y + 62, 40, C['black'], heavy=True, shadow=False)
        text(ctx, sub, x, y + 104, 24, C['dgray'], bold=True, shadow=False)
    arr = [('DIPLO-', 'pairs', 'pair'), ('STREPTO-', 'chains', 'chain'), ('SARCINA', 'packets of 4', 'four'),
           ('STAPHYLO-', 'clusters', 'cluster')]
    for i, (nm, sub, a_) in enumerate(arr):
        p = pop(t, tl.b(1) + i * 0.5)
        if p <= 0:
            continue
        x = 300 + i * 440
        ctx.save()
        ctx.translate(x, 780)
        ctx.scale(p, p)
        tile(ctx, -200, -110, 400, 240, C['cream'], radius=16, border_studs=False)
        org.coccus(ctx, 0, -30, 1.0, t, arrangement=a_, color=C['purple'])
        text(ctx, nm + 'COCCUS' if nm.endswith('-') else nm, 0, 40, 32, C['black'], heavy=True,
             shadow=False, max_w=380)
        text(ctx, sub, 0, 82, 26, C['red'], bold=True, shadow=False)
        ctx.restore()


def s_shapes(S):
    for i in range(4):
        S.snd(S.tl.b(1) + i * 0.5 + 0.1, 'pop', 0.7)
    for i in range(3):
        S.snd(S.tl.b(0) + 0.7 + i * 0.35, 'snap', 0.7)


# ============================================================ custom: Gram stain walls
def d_gram(S, ctx, t):
    heading(ctx, 'GRAM STAIN: WHY PURPLE vs PINK?', t, size=60)
    tl = S.tl
    for side, (title, col, b) in enumerate((('GRAM-POSITIVE', 'purple', 1),
                                            ('GRAM-NEGATIVE', 'pink', 2))):
        p = prog(t, tl.b(b), 0.5)
        if p <= 0:
            continue
        x0 = 120 + side * 870
        panel(ctx, x0, 250, 810, 600, title, C[col], p=p, tc=C['white'])
        if p < 1:
            continue
        lt = t - tl.b(b)
        y = 380
        # layers drop in as bricks (top = outside)
        if side == 0:
            layers = [('thick PEPTIDOGLYCAN wall', C['purple'], 170, 'traps crystal violet')]
            layers += [('plasma membrane', C['tan'], 46, '')]
        else:
            layers = [('OUTER membrane (LPS) · extra shield', C['red'], 62, ''),
                      ('THIN peptidoglycan · dye washes out', C['pink'], 62, ''),
                      ('plasma membrane', C['tan'], 56, '')]
        yy = y
        for k, (nm, c, hh, note) in enumerate(layers):
            pk = drop(t, tl.b(b) + 0.2 + k * 0.35)
            if pk <= 0:
                yy += hh + 10
                continue
            ly = lerp(yy - 300, yy, pk)
            for bx in range(8):
                brick(ctx, x0 + 50 + bx * 88, ly, 84, hh, c, stud_w=22, radius=5)
            text(ctx, nm, x0 + 405, ly + hh / 2 - 18, 30, C['white'], heavy=True,
                 outline=C['black'], outline_w=6, shadow=False)
            if note:
                text(ctx, note, x0 + 405, ly + hh / 2 + 18, 24, C['yellow'], heavy=True,
                     outline=C['black'], outline_w=5, shadow=False)
            yy += hh + 10
        text(ctx, 'OUTSIDE ↑', x0 + 90, 330, 22, C['dgray'], heavy=True, shadow=False)
        res = 'stains PURPLE' if side == 0 else 'stains PINK'
        tag(ctx, res, x0 + 405, 790, C[col], size=36, p=prog(t, tl.b(b) + 1.2, 0.4))
    if len(S.beats) > 3:
        p = prog(t, tl.b(3), 0.4)
        if p > 0:
            tile(ctx, 220, 870, 1480, 86, C['yellow'], a=p, radius=14, border_studs=False)
            text(ctx, 'Exposed peptidoglycan = easy target for penicillin & lysozyme',
                 960, 913, 34, C['black'], bold=True, a=p, valign='middle', max_w=1420)


def s_gram(S):
    S.snd(S.tl.b(1) + 0.1, 'snap', 0.8)
    S.snd(S.tl.b(2) + 0.1, 'snap', 0.8)
    S.snd(S.tl.b(1) + 1.2, 'ding', 0.5)
    S.snd(S.tl.b(2) + 1.2, 'ding', 0.5)


# ============================================================ custom: nitrogen cycle
def d_nitrogen(S, ctx, t):
    heading(ctx, 'THE NITROGEN CYCLE', t, size=66, sub='bacteria run the whole loop')
    tl = S.tl
    cx, cy, R = 960, 610, 300
    nodes = [('N2 in air', -90, 'sky'), ('NH4+ ammonium', 0, 'yellow'), ('NO2- nitrite', 72, 'orange'),
             ('NO3- nitrate', 144, 'green'), ('plants & dead matter', 216, 'brown')]
    steps = [('FIXATION', 'Rhizobium · cyanobacteria', 0, 1), ('NITRIFICATION 1', 'Nitrosomonas', 1, 2),
             ('NITRIFICATION 2', 'Nitrobacter', 2, 3), ('plants absorb', '', 3, 4),
             ('DECOMPOSITION', 'decomposer bacteria', 4, 1)]
    pos = {}
    for i, (nm, ang, col) in enumerate(nodes):
        a = math.radians(ang)
        pos[i] = (cx + R * 1.25 * math.cos(a), cy + R * 0.95 * math.sin(a))
    for j, (nm, who, f, to) in enumerate(steps):
        b = min(j + 1, len(S.beats) - 1)
        p = prog(t, tl.b(b), 0.9)
        if p <= 0:
            continue
        (x1, y1), (x2, y2) = pos[f], pos[to]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        # bow outward
        dx, dy = mx - cx, my - cy
        d = math.hypot(dx, dy) or 1
        bx, by = mx + dx / d * 70, my + dy / d * 70
        pts = []
        for k in range(31):
            u = k / 30
            pts.append(((1 - u) ** 2 * x1 + 2 * (1 - u) * u * bx + u * u * x2,
                        (1 - u) ** 2 * y1 + 2 * (1 - u) * u * by + u * u * y2))
        pts = pts[4:-5]
        curved_arrow(ctx, pts, C['white'], w=8, head=28, p=p)
        if p > 0.5:
            lx, ly = mx + dx / d * 150, my + dy / d * 120
            tag(ctx, nm, lx, ly - 22, C['red'] if 'NITRI' in nm else C['navy'], size=24,
                p=prog(t, tl.b(b) + 0.4, 0.4))
            if who:
                text(ctx, who, lx, ly + 6, 24, C['yellow'], heavy=True, outline=C['black'],
                     outline_w=5, shadow=False)
    for i, (nm, ang, col) in enumerate(nodes):
        p = pop(t, 0.5 + i * 0.15)
        x, y = pos[i]
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(p, p)
        font(ctx, 30, heavy=True)
        w = text_w(ctx, nm) + 50
        brick(ctx, -w / 2, -36, w, 72, C[col], stud_w=26)
        text(ctx, nm, 0, -20, 30, C['black'] if col in ('yellow', 'sky', 'orange') else C['white'],
             heavy=True, shadow=False)
        ctx.restore()
    org.plant(ctx, cx, cy + 30, 1.4, t)


def s_nitrogen(S):
    for b in range(1, len(S.beats)):
        S.snd(S.tl.b(b) + 0.1, 'whoosh', 0.4)
        S.snd(S.tl.b(b) + 0.5, 'snap', 0.6)


# ============================================================ custom: gut microbiome
def d_gut(S, ctx, t):
    heading(ctx, 'YOUR GUT CREW', t, size=70, sub='bacteria can be helpers AND villains')
    tl = S.tl
    p = pop(t, tl.b(0))
    if p > 0:
        ctx.save()
        ctx.translate(430, 560)
        ctx.scale(p, p)
        tile(ctx, -300, -250, 600, 520, C['white'], radius=20)
        org.gut(ctx, 0, -40, 2.2, t)
        for i in range(10):
            ang = i * 0.7 + t * 0.6
            org.rod(ctx, math.cos(ang) * 120, -40 + math.sin(ang * 1.3) * 100, 0.35, t,
                    color=C['blue'] if i % 2 else C['orange'], flag=False)
        text(ctx, 'Firmicutes  ·  Bacteroidetes', 0, 170, 30, C['black'], heavy=True,
             shadow=False)
        ctx.restore()
    # balance bars
    g = Graph(800, 270, 1000, 420, (0, 3), (0, 10), pad=(120, 60, 40, 80))
    pg = prog(t, tl.b(1), 0.4)
    if pg > 0:
        g.frame(ctx, '', 'Relative amount', a=pg, title='Firmicutes : Bacteroidetes (illustration)')
        g.bar(ctx, 0.75, 4.5, 170, C['orange'], p=prog(t, tl.b(1) + 0.3, 0.8), label='lean')
        g.bar(ctx, 1.05, 5.0, 170, C['blue'], p=prog(t, tl.b(1) + 0.5, 0.8))
        g.bar(ctx, 1.95, 7.6, 170, C['orange'], p=prog(t, tl.b(2), 0.8), label='weight gain')
        g.bar(ctx, 2.25, 2.6, 170, C['blue'], p=prog(t, tl.b(2) + 0.2, 0.8))
        tag(ctx, 'Firmicutes', 1080, 650, C['orange'], size=24, p=pg)
        tag(ctx, 'Bacteroidetes', 1380, 650, C['blue'], size=24, p=pg)
    pk = prog(t, tl.b(3), 0.4)
    if pk > 0:
        tile(ctx, 800, 730, 1000, 210, C['dred'], a=pk, radius=18)
        text(ctx, 'BIG KILLERS: TB · typhoid · diphtheria · cholera · dysentery · pneumonia',
             1300, 760, 32, C['white'], heavy=True, a=pk, max_w=940)
        text(ctx, 'Pneumonia & TB: on the list of leading causes of death in the Philippines',
             1300, 860, 28, C['yellow'], bold=True, a=pk, max_w=940)
        org.skull(ctx, 760, 830, 0.8 * pk, t, a=pk)


def s_gut(S):
    S.snd(S.tl.b(1) + 0.3, 'snap', 0.6)
    S.snd(S.tl.b(2), 'snap', 0.6)
    S.snd(S.tl.b(3), 'boom', 0.6)


# ============================================================ custom: One Health
def d_onehealth(S, ctx, t):
    heading(ctx, 'ONE HEALTH', t, size=72, sub='humans · animals · environment are linked (CDC)')
    tl = S.tl
    cx, cy = 700, 620
    pts = [(cx, cy - 250, 'HUMANS', 'red', org.eukcell), (cx - 280, cy + 190, 'ANIMALS', 'orange', org.fish),
           (cx + 280, cy + 190, 'ENVIRONMENT', 'green', org.globe)]
    p = prog(t, tl.b(0) + 0.3, 1.0)
    for i in range(3):
        x1, y1 = pts[i][:2]
        x2, y2 = pts[(i + 1) % 3][:2]
        set_c(ctx, C['white'])
        ctx.set_line_width(10)
        ctx.move_to(x1, y1)
        ctx.line_to(lerp(x1, x2, p), lerp(y1, y2, p))
        ctx.stroke()
    for i, (x, y, nm, col, fn) in enumerate(pts):
        pp = pop(t, 0.4 + i * 0.25)
        if pp <= 0:
            continue
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(pp, pp)
        stud_top(ctx, 0, 0, 110, C[col])
        fn(ctx, 0, -10, 0.9, t)
        tag(ctx, nm, 0, 120, C[col], size=28)
        ctx.restore()
    items = ['Population growth', 'Migration (immigration / emigration)', 'Overcrowding',
             '→ closer contact → diseases spread & emerge']
    for i, s in enumerate(items):
        pp = pop(t, tl.b(1) + i * 0.6)
        if pp <= 0:
            continue
        y = 330 + i * 120
        ctx.save()
        ctx.translate(1450, y)
        ctx.scale(pp, pp)
        tile(ctx, -380, -45, 760, 92, C['yellow'] if i == 3 else C['white'], radius=14,
             border_studs=False)
        text(ctx, s, 0, 0, 32, C['black'], bold=True, valign='middle', max_w=720)
        ctx.restore()
    pz = prog(t, tl.b(2), 0.4)
    if pz > 0:
        tile(ctx, 1070, 820, 760, 120, C['dred'], a=pz, radius=16)
        text(ctx, 'ZOONOTIC (animal ↔ human): anthrax · brucellosis · Lyme disease', 1450, 880,
             30, C['white'], heavy=True, a=pz, valign='middle', max_w=720)


def s_onehealth(S):
    for i in range(4):
        S.snd(S.tl.b(1) + i * 0.6 + 0.1, 'pop', 0.6)
    S.snd(S.tl.b(2), 'stamp', 0.8)


# ============================================================ custom: resistance selection
def d_resist(S, ctx, t):
    heading(ctx, 'HOW RESISTANCE WINS', t, size=68, sub='natural selection in fast-forward')
    tl = S.tl
    bx, by, bw, bh = 100, 270, 900, 660
    tile(ctx, bx, by, bw, bh, C['cream'], radius=20)
    rnd = random.Random(9)
    cells = []
    for r in range(5):
        for c in range(8):
            cells.append((bx + 90 + c * 105, by + 100 + r * 115, rnd.random()))
    resistant = {3, 17, 29}
    t_drug = tl.b(1)
    t_regrow = tl.b(2)
    for i, (x, y, rr) in enumerate(cells):
        res = i in resistant
        alive = True
        if t > t_drug + 0.6 + rr * 0.8 and not res:
            alive = False
        if t > t_regrow + 0.2 + rr * 1.2:
            alive, res = True, True
        if not alive:
            k = clamp((t - (t_drug + 0.6 + rr * 0.8)) / 0.3)
            if k < 1:
                org.rod(ctx, x, y + k * 20, 0.62, t, color=C['green'], flag=False, a=1 - k)
            continue
        org.rod(ctx, x, y, 0.62, t + i, color=C['red'] if res else C['green'], flag=False)
    if t > t_drug:
        k = prog(t, t_drug, 0.5)
        for j in range(5):
            org.pill(ctx, bx + 120 + j * 170, lerp(by - 80, by + 40, ease_out_bounce(k)), 0.6, t,
                     a=clamp(1 - prog(t, t_drug + 1.4, 0.5)))
    tag(ctx, 'resistant mutant', bx + 220, by + bh - 40, C['red'], size=24, p=pop(t, tl.b(0) + 0.8))
    # bar chart: % resistant
    g = Graph(1040, 270, 790, 660, (0, 4), (0, 100), pad=(120, 60, 40, 90))
    pg = prog(t, 0.6, 0.4)
    if pg > 0:
        g.frame(ctx, 'Rounds of antibiotic use', '% resistant', a=pg,
                xticks=[(1, 'start'), (2, '1st'), (3, '2nd')], yticks=[(0, '0'), (50, '50'), (100, '100')])
        g.bar(ctx, 1, 8, 150, C['red'], p=prog(t, tl.b(0) + 0.6, 0.6), label='~8%')
        g.bar(ctx, 2, 55, 150, C['red'], p=prog(t, t_drug + 1.2, 0.8), label='~55%')
        g.bar(ctx, 3, 95, 150, C['red'], p=prog(t, t_regrow + 0.6, 0.8), label='~95%')
        text(ctx, 'illustration', g.px(3.6), g.py(100) - 20, 22, C['dgray'], bold=True,
             shadow=False, align='right')


def s_resist(S):
    S.snd(S.tl.b(1), 'whoosh', 0.6)
    S.snd(S.tl.b(1) + 0.4, 'boom', 0.6)
    S.snd(S.tl.b(2) + 0.3, 'snap', 0.6)
    S.shake_events = [(S.tl.b(1) + 0.4, 10, 0.4)]


# ============================================================ SCENES
SCENES = [
    TitleScene([
        "Welcome to Brick Bio! Today we build Module 7, Bacteria, one brick at a time.",
        "They're tiny, they're everywhere, and some of them are inside you right now. Let's go!",
    ], kicker='BIOLOGY 3 · QUARTER FINALS REVIEW', title='BACTERIA',
        sub='Module 7 · four lessons · one brick at a time',
        chips=['7.1 Diversity', '7.2 Classification', '7.3 Importance', '7.4 Human Impact']),

    LessonScene([
        "Lesson 7.1! How did something so small become so successful?",
        "Your mission: explain how structure and function let prokaryotes colonize almost every environment.",
    ], lesson=L1, code='7.1', title='Structural & Functional Diversity of Bacteria',
        goals=['Explain why prokaryotes are so successful in colonizing environments']),

    CustomScene([
        "In 1676, Anton van Leeuwenhoek peeked through his hand-made microscope and saw tiny moving 'animalcules'.",
        "In 1838, Christian Ehrenberg gave them the name we use today: bacteria.",
        "Then in 1977, Carl Woese compared their 16S ribosomal RNA and found that prokaryotes are really two separate lineages.",
        "That gave us the three-domain system: Bacteria, Archaea, and Eukarya, all branching from one universal ancestor.",
    ], d_history, s_history, lesson=L1),

    BulletsScene([
        "So why are prokaryotes such champions? Fossil bacteria show up in rocks about 3.8 billion years old!",
        "Reason one: small size and simple structure. Easy to build, quick to copy.",
        "Reason two: they sense and respond to their surroundings, and they reproduce fast.",
        "Reason three: they can live off many different nutrient sources.",
        "And reason four: rapid evolution. Antibiotic-resistant bacteria are living proof.",
    ], lesson=L1, heading='WHY PROKARYOTES WIN', sub='fossils in rocks ~3.8 billion years old',
        items=[{'text': '**Small** size + **simple** structure', 'icon': 'rod', 'color': 'white'},
               {'text': '**Sense & respond** to stimuli + reproduce **fast**', 'icon': 'bolt'},
               {'text': 'Use **many nutrient sources**, live off organic matter', 'icon': 'cup'},
               {'text': '**Rapid evolution** → e.g. antibiotic resistance', 'icon': 'pill',
                'color': 'yellow'}],
        at=[1, 2, 3, 4]),

    CustomScene([
        "Here's a superpower: quorum sensing. Each cell releases tiny signal molecules called autoinducers.",
        "As the population grows, the autoinducer level rises along with it.",
        "When the level crosses a critical threshold, called the quorum...",
        "boom! Genes switch on across the whole colony, all at the same time.",
    ], d_quorum, s_quorum, lesson=L1),

    BulletsScene([
        "What do those switched-on genes do? Group jobs that only work with enough cells.",
        "Like mounting defenses against hosts and competitors. Pathogens may release virulence factors only once there are enough of them.",
        "Changing into different body forms, and surviving harsh, growth-limiting environments.",
        "Quorum sensing works within one species and even between species, and it may be a milestone on the road to multicellular life.",
    ], lesson=L1, heading='QUORUM SENSING CONTROLS...',
        items=[{'text': '**Defense** vs hosts & competitors · **virulence factors**', 'icon': 'shield'},
               {'text': '**Differentiation** into other forms + **survival** in hostile places', 'icon': 'flame'},
               {'text': 'Talks **within AND between** species → step toward **multicellularity**',
                'icon': 'eukcell', 'color': 'yellow'}],
        at=[1, 2, 3]),

    BulletsScene([
        "Next superpower: genetic flexibility. Plasmids are small, extra rings of DNA outside the chromosome.",
        "Mutations normally happen at about 10^-6 to 10^-9 per nucleotide per generation.",
        "But under stress, that rate shoots up, and stressed cells also swap bigger chunks of DNA at once.",
    ], lesson=L1, heading='GENES ON THE MOVE',
        items=[{'text': '**Plasmids** = small extra-chromosomal DNA rings', 'icon': 'plasmid'},
               {'text': 'Mutation rate: **10⁻⁶ to 10⁻⁹** per nucleotide per generation', 'icon': 'dna'},
               {'text': 'Under **STRESS**: mutation rate rises + **bigger** DNA transfers',
                'icon': 'bolt', 'color': 'yellow'}],
        at=[0, 1, 2]),

    CustomScene([
        "Now the big one for your exam: horizontal gene transfer, passing genes to cells that are not your offspring. Three ways!",
        "Transformation: a living, competent cell picks up naked DNA released by a dead, broken-down bacterium. Usually the same or similar species.",
        "Transduction: a bacteriophage, a virus that infects bacteria, carries bacterial DNA from one cell to another. No contact needed.",
        "Conjugation: the most common. A donor builds a sex pilus bridge and passes a plasmid copy. It needs contact, and it can even cross species.",
    ], d_hgt, s_hgt, lesson=L1),

    CompareScene([
        "Lock in the differences with this table.",
        "What carries the DNA? Naked DNA, a phage, or a pilus bridge.",
        "Is cell contact needed? Only for conjugation.",
        "Must the donor be alive? In transformation, the donor is dead. In conjugation, it must be living.",
        "Who can swap? Transformation is between same or similar species. Conjugation can work between different species.",
    ], lesson=L1, heading='HGT SHOWDOWN', label_w=280,
        cols=[('TRANSFORM.', 'blue'), ('TRANSDUCTION', 'purple'), ('CONJUGATION', 'red')],
        rows=[('Vehicle', 'naked **DNA**', '**phage** (virus)', '**sex pilus** bridge'),
              ('Contact?', 'no', '**no**', '**YES**'),
              ('Donor', '**dead**, broken down', 'infected by phage', 'must be **living**'),
              ('Who', '**same / similar** species', 'phage host range', '**different** species OK')]),

    BulletsScene([
        "A few extra details your teacher loves to ask.",
        "Generalized transduction can move any host gene. Specialized transduction moves only genes beside where the phage was inserted, because the prophage cut out imperfectly.",
        "Conjugation genes: tra genes let a cell form a mating pair, and the oriT, the origin of transfer, marks where the DNA transfer starts.",
        "Mobilizable plasmids have oriT but no tra genes, so they hitch a ride. And transposons are 'jumping genes' that move from one DNA spot to another.",
    ], lesson=L1, heading='BONUS DETAILS', cols=1, size=34,
        items=[{'text': '**Generalized** transduction: ANY gene · **Specialized**: only genes next to the prophage site',
                'icon': 'phage'},
               {'text': '**tra genes** = form mating pair · **oriT** = where transfer starts', 'icon': 'plasmid'},
               {'text': '**Mobilizable** plasmids: oriT but no tra · **Transposons** = "jumping genes"',
                'icon': 'dna', 'color': 'yellow'}],
        at=[1, 2, 3]),

    QuizScene("Which gene transfer method needs a virus?",
              ['Transformation', 'Transduction', 'Conjugation', 'Binary fission'], 1,
              "Transduction uses a bacteriophage to carry the DNA. No contact between cells needed.",
              lesson=L1),

    LessonScene([
        "Lesson 7.2! Time to sort bacteria into teams by shape, stain, and lifestyle.",
        "Your mission: classify bacteria by their morphology and physiology.",
    ], lesson=L2, code='7.2', title='Classification by Morphology & Physiology',
        goals=['Categorize bacteria by shape, structure, and physiology']),

    CustomScene([
        "Bacteria are tiny, about 0.2 to 2 micrometers, with no nucleus. They come in three basic shapes: spheres called cocci, rods called bacilli, and spirals.",
        "Cocci also form arrangements: pairs are diplococci, chains are streptococci, packets of four are sarcina, and grape-like clusters are staphylococci.",
    ], d_shapes, s_shapes, lesson=L2),

    BulletsScene([
        "Using rRNA and genome sequences, scientists grouped bacteria into five major groups. Here they are.",
        "Proteobacteria.", "Chlamydias.", "Spirochetes.", "Cyanobacteria.", "And Gram-positive bacteria.",
    ], lesson=L2, heading='THE BIG FIVE', sub='grouped by genetic similarity (rRNA & genomes)',
        items=[{'text': '**Proteobacteria**', 'icon': 'rod'}, {'text': '**Chlamydias**', 'icon': 'coccus'},
               {'text': '**Spirochetes**', 'icon': 'spiral'}, {'text': '**Cyanobacteria**', 'icon': 'green_alga'},
               {'text': '**Gram-positive** bacteria', 'icon': 'shield'}],
        at=[1, 2, 3, 4, 5], cols=2, max_h=150),

    BulletsScene([
        "Proteobacteria are named after Proteus, a shape-shifting Greek god, because they are super diverse. Most are Gram-negative, and there are five classes.",
        "Alpha: low-nutrient survivors, like Rhizobium, which helps legumes fix nitrogen, and Agrobacterium, which causes plant tumors and is used to make GMO crops.",
        "Beta: need lots of nutrients. Nitrosomonas cycles nitrogen, and Neisseria causes gonorrhea.",
        "Gamma: the largest and most diverse class, home to E. coli and comma-shaped Vibrio cholerae.",
        "Delta: myxobacteria that form fruiting bodies, sulfate reducers, and bdellovibrios that eat other bacteria.",
        "Epsilon: the smallest class, with Campylobacter and Helicobacter pylori, which causes stomach ulcers.",
    ], lesson=L2, heading='PROTEOBACTERIA: 5 CLASSES', sub='named after Proteus · mostly Gram-negative',
        items=[{'text': '**α Alpha** – low nutrients: **Rhizobium**, **Agrobacterium**'},
               {'text': '**β Beta** – high nutrients: **Nitrosomonas**, **Neisseria**'},
               {'text': '**γ Gamma** – LARGEST: **E. coli**, **Vibrio cholerae**', 'color': 'yellow'},
               {'text': '**δ Delta** – myxobacteria, sulfate reducers, bdellovibrios'},
               {'text': '**ε Epsilon** – SMALLEST: **Campylobacter**, **H. pylori**'}],
        at=[1, 2, 3, 4, 5], cols=1, size=34, top=270),

    BulletsScene([
        "Chlamydias: one genus, round, non-motile, and obligate intracellular parasites. Like a virus, they use the host cell's machinery.",
        "Chlamydia trachomatis is sexually transmitted, Chlamydia psittaci causes psittacosis, and Chlamydia pneumoniae inflames the lungs.",
        "Spirochetes: corkscrew-shaped, Gram-negative, with flagella hidden inside, between the inner and outer membranes.",
        "Famous ones: Leptospira causes leptospirosis, Borrelia causes Lyme disease, and Treponema causes syphilis.",
    ], lesson=L2, heading='CHLAMYDIAS & SPIROCHETES', cols=1, size=34,
        items=[{'text': '**Chlamydias**: 1 genus · cocci · **obligate intracellular** parasites', 'icon': 'coccus'},
               {'text': '**C. trachomatis** (STD) · **C. psittaci** (psittacosis) · **C. pneumoniae**',
                'icon': 'skull'},
               {'text': '**Spirochetes**: corkscrew · **internal (periplasmic) flagella**', 'icon': 'spiral'},
               {'text': '**Leptospira** · **Borrelia** (Lyme) · **Treponema** (syphilis)', 'icon': 'skull',
                'color': 'yellow'}],
        at=[0, 1, 2, 3]),

    BulletsScene([
        "Cyanobacteria are nicknamed blue-green algae, but they are bacteria, with peptidoglycan cell walls, not cellulose.",
        "They photosynthesize in thylakoid membranes and fix carbon dioxide in compartments called carboxysomes. Some filament cells even fix nitrogen.",
        "Evolution check: cyanobacteria are the ancestors of the chloroplasts in plants and algae!",
        "They are key aquatic producers, used as biofertilizers, and studied as a biofuel source.",
    ], lesson=L2, heading='CYANOBACTERIA', sub='"blue-green algae" that are NOT algae',
        items=[{'text': 'Cell wall = **peptidoglycan** (not cellulose)', 'icon': 'shield'},
               {'text': 'Photosynthesis in **thylakoids** · CO2 fixed in **carboxysomes**', 'icon': 'green_alga'},
               {'text': 'Ancestors of **chloroplasts**!', 'icon': 'chloroplast', 'color': 'yellow'},
               {'text': '**Primary producers** · biofertilizer · biofuel', 'icon': 'fuel'}],
        at=[0, 1, 2, 3]),

    CustomScene([
        "Now the Gram stain, created by Danish scientist Hans Christian Gram. It sorts bacteria by cell wall.",
        "Gram-positive cells have a thick, exposed peptidoglycan wall. It traps the crystal violet dye, so they stay purple.",
        "Gram-negative cells have only a thin peptidoglycan layer, sandwiched under an outer membrane. The violet washes out, so they look pink.",
        "Because the peptidoglycan of Gram-positives is exposed, penicillin and lysozyme can reach it easily.",
    ], d_gram, s_gram, lesson=L2),

    BulletsScene([
        "Gram-positive villains: Staphylococcus causes food poisoning, Streptococcus causes pneumonia, Clostridium causes tetanus, Listeria causes meningitis, and a Bacillus species makes anthrax toxin.",
        "Gram-positive rods split into spore-formers, like Clostridium and Bacillus, and non-spore formers, like Listeria.",
    ], lesson=L2, heading='GRAM-POSITIVE LINEUP', cols=1,
        items=[{'text': '**Staphylococcus** food poisoning · **Streptococcus** pneumonia · **Clostridium** tetanus · **Listeria** meningitis · **Bacillus** anthrax',
                'icon': 'skull'},
               {'text': 'Rods: **spore-forming** (Clostridium, Bacillus) vs **non-spore** (Listeria)',
                'icon': 'rod', 'color': 'yellow'}],
        at=[0, 1], max_h=200),

    BulletsScene([
        "A few more groups to know.",
        "Bacteroidetes: anaerobic Gram-negative rods in your gut, with tough sphingolipid membranes. Mostly helpful, but Bacteroides fragilis can cause abdominal sepsis.",
        "Green sulfur bacteria: obligate anaerobes that photosynthesize using sulfur compounds without making oxygen, with light-trapping chlorosomes.",
        "Green non-sulfur bacteria also photosynthesize without oxygen, but use organic compounds or hydrogen instead. Chloroflexus glides around.",
        "Thermotogae: heat lovers living at 65 to 90 °C, wrapped in a sheath called a toga.",
    ], lesson=L2, heading='OTHER GROUPS', cols=2, size=32,
        items=[{'text': '**Bacteroidetes**: gut · anaerobic · **sphingolipid** membrane', 'icon': 'gut'},
               {'text': '**Green sulfur** (Chlorobi): no-O2 photosynthesis · **chlorosomes**', 'icon': 'green_alga'},
               {'text': '**Green non-sulfur**: organic/H2 e⁻ donors · **Chloroflexus** glides',
                'icon': 'euglena'},
               {'text': '**Thermotogae**: 65–90 °C · outer sheath **"toga"**', 'icon': 'flame',
                'color': 'yellow'}],
        at=[1, 2, 3, 4], max_h=300),

    FixScene([
        "Fact check! One line in the guide says cyanobacteria are the only bacteria capable of photosynthesis.",
        "More precisely, they are the only bacteria with oxygen-producing photosynthesis. Green sulfur and green non-sulfur bacteria photosynthesize too, just without making oxygen.",
        "If the exam asks which bacteria release oxygen, answer cyanobacteria.",
    ], lesson=L2, says='"Cyanobacteria are the only bacteria capable of photosynthesis."',
        actually='They are the only bacteria that do OXYGEN-producing photosynthesis. Green sulfur & non-sulfur bacteria photosynthesize WITHOUT making O2.',
        tip='Exam tip: oxygen-producing bacteria → CYANOBACTERIA'),

    QuizScene("A Gram-positive cell after Gram staining looks...",
              ['Pink, thin wall', 'Purple, thick peptidoglycan', 'Green, chlorosomes', 'Colorless'], 1,
              "Purple! The thick exposed peptidoglycan traps crystal violet.", lesson=L2),

    LessonScene([
        "Lesson 7.3! Bacteria: villains, heroes, and everything in between.",
        "Your mission: assess their ecological, economic, industrial, and health importance.",
    ], lesson=L3, code='7.3', title='Importance of Bacteria',
        goals=['Assess ecological, economic, industrial & health roles of bacteria']),

    BulletsScene([
        "Meet Robert Koch. In 1876 he discovered Bacillus anthracis, the cause of anthrax, and launched medical bacteriology.",
        "Koch's postulates link one specific microbe to one disease. He also found the cause of tuberculosis.",
        "He developed the plate technique for pure cultures, first used the oil immersion lens, and was first to publish bacteria photos.",
    ], lesson=L3, heading='ROBERT KOCH', sub='father of medical bacteriology',
        items=[{'text': '**1876**: discovers **Bacillus anthracis** (anthrax)', 'icon': 'rod'},
               {'text': "**Koch's postulates** · found the **TB** bacterium", 'icon': 'magnifier'},
               {'text': '**Plate technique** · **oil immersion lens** · first bacteria **photos**',
                'icon': 'microscope', 'color': 'yellow'}],
        at=[0, 1, 2]),

    CustomScene([
        "Ecologically, Earth runs on bacteria. Watch the nitrogen cycle.",
        "Fixation: Rhizobium in legume root nodules, and cyanobacteria, turn nitrogen gas into ammonium.",
        "Nitrification part one: Nitrosomonas turns ammonium into nitrite.",
        "Part two: Nitrobacter turns nitrite into nitrate.",
        "Plants absorb the nitrate. When they die, decomposer bacteria release ammonium again, and the loop restarts.",
    ], d_nitrogen, s_nitrogen, lesson=L3),

    BulletsScene([
        "Economically, bacteria are workers.",
        "Food: Lactobacillus ferments milk into yogurt and cheese. Probiotics make lactic acid. But Salmonella and Vibrio parahaemolyticus cause food poisoning.",
        "Medicine: most antibiotics come from bacteria, like streptomycin from Streptomyces griseus. Many vaccines use weakened or dead bacteria.",
        "Biotech: E. coli makes human insulin, CRISPR came from bacteria, Agrobacterium delivers genes into plants, and Taq polymerase for PCR comes from Thermus aquaticus.",
    ], lesson=L3, heading='BACTERIA AT WORK', cols=1, size=32,
        items=[{'text': '**Food**: Lactobacillus → yogurt, cheese, **probiotics** · ⚠ Salmonella', 'icon': 'cup'},
               {'text': '**Medicine**: **streptomycin** (Streptomyces griseus) · vaccines', 'icon': 'syringe'},
               {'text': '**Biotech**: insulin (**E. coli**) · CRISPR · **Agrobacterium** · **Taq** (Thermus aquaticus)',
                'icon': 'dna', 'color': 'yellow'}],
        at=[1, 2, 3], max_h=190),

    BulletsScene([
        "In agriculture, plant growth-promoting rhizobacteria live on roots and boost nutrient uptake, growth substances, and pathogen defense.",
        "But some bacteria attack plants. In the Philippines, Ralstonia solanacearum causes bugtok disease, a bacterial wilt of bananas.",
        "Others: Burkholderia glumae causes rice panicle blight, Pectobacterium causes soft rot in cabbage, and Agrobacterium tumefaciens causes crown gall.",
    ], lesson=L3, heading='FARM FRIENDS & FOES', cols=1, size=34,
        items=[{'text': '**PGPR** (root bacteria) boost growth: e.g. **Bradyrhizobium**, **Azospirillum**', 'icon': 'plant'},
               {'text': '**Bugtok** (banana wilt) ← **Ralstonia solanacearum**', 'icon': 'skull', 'color': 'yellow'},
               {'text': 'Rice **panicle blight** · cabbage **soft rot** · **crown gall** (A. tumefaciens)', 'icon': 'skull'}],
        at=[0, 1, 2]),

    CustomScene([
        "Health! Your gut is packed with helpful bacteria. Firmicutes break down carbohydrates. Bacteroidetes help with carbs, energy, and amino acid transport.",
        "Their ratio matters.",
        "A higher Firmicutes to Bacteroidetes ratio is linked with absorbing more calories, weight gain, and obesity.",
        "But bacteria are also killers: tuberculosis, typhoid, diphtheria, cholera, dysentery, and pneumonia. Pneumonia and TB are among the leading causes of death in the Philippines.",
    ], d_gut, s_gut, lesson=L3),

    QuizScene("Nitrosomonas converts...",
              ['N2 into ammonium', 'Ammonium into nitrite', 'Nitrite into nitrate', 'Nitrate into N2'], 1,
              "Ammonium to nitrite! Then Nitrobacter makes nitrite into nitrate.", lesson=L3),

    LessonScene([
        "Lesson 7.4! Plot twist: humans are changing the bacterial world.",
        "Your mission: describe how human activities affect bacterial diversity and create antibiotic-resistant bacteria.",
    ], lesson=L4, code='7.4', title='Impact of Humans on Bacterial Diversity',
        goals=['Explain how humans drive antibiotic resistance']),

    CustomScene([
        "The One Health approach says the health of humans, animals, and the environment is all connected.",
        "Population growth, migration, and overcrowding push us into closer contact with other organisms, so diseases spread and new ones emerge.",
        "Some bacterial diseases jump between animals and people. These are zoonotic diseases, like anthrax, brucellosis, and Lyme disease.",
    ], d_onehealth, s_onehealth, lesson=L4),

    CustomScene([
        "Watch natural selection happen. In a big population, a few cells carry a random resistance mutation.",
        "Add antibiotics. The normal cells die, but the resistant ones survive.",
        "The survivors multiply and pass on the resistance genes. Repeat, and soon nearly the whole population is resistant. Horizontal gene transfer even spreads those genes to distant relatives!",
    ], d_resist, s_resist, lesson=L4),

    BulletsScene([
        "How do bacteria fight back? Five main tricks.",
        "One: block entry. The outer membrane of Gram-negative bacteria keeps drugs out.",
        "Two: pump it out. Pseudomonas aeruginosa uses efflux pumps.",
        "Three: destroy it. Klebsiella pneumoniae makes enzymes that break antibiotics down.",
        "Four: bypass the target. Some Staphylococcus aureus dodge trimethoprim with a new pathway.",
        "Five: change the target. E. coli modifies its cell wall so colistin can't attach.",
    ], lesson=L4, heading='5 WAYS BACTERIA FIGHT BACK', cols=1, size=33, top=260,
        items=[{'text': '**Block entry** – Gram-negative outer membrane', 'icon': 'shield'},
               {'text': '**Pump out** – Pseudomonas aeruginosa (efflux pumps)', 'icon': 'factory'},
               {'text': '**Destroy** the drug – Klebsiella pneumoniae enzymes', 'icon': 'bolt'},
               {'text': '**Bypass** – Staphylococcus aureus vs trimethoprim', 'icon': 'question'},
               {'text': '**Change target** – E. coli vs colistin', 'icon': 'dna', 'color': 'yellow'}],
        at=[1, 2, 3, 4, 5]),

    AlertScene([
        "Exam alert! Remember Shem? She gave her son AJ leftover antibiotics for a cold.",
        "Wrong move! Colds are caused by viruses, and antibiotics do nothing against viruses.",
        "Misusing antibiotics helps select for resistant bacteria.",
        "And it can wipe out the helpful normal microbiota in AJ's gut.",
    ], lesson=L4, big='Antibiotics for a cold? NO!',
        points=['Colds are **viral** → antibiotics **don\'t work**',
                'Misuse → **selects** resistant bacteria',
                'Also harms the **normal gut microbiota**']),

    QuizScene("Klebsiella pneumoniae beats antibiotics mainly by...",
              ['Pumping them out', 'Making enzymes that break them down', 'Hiding inside a phage',
               'Photosynthesis'], 1,
              "It produces enzymes that break the antibiotic down. Pseudomonas is the pump guy.",
              lesson=L4),

    RecapScene([
        "Module 7, locked in! Quick recap.",
        "Woese's 16S rRNA work split prokaryotes into Bacteria and Archaea.",
        "Quorum sensing uses autoinducers to switch genes on at a threshold density.",
        "Horizontal gene transfer: transformation, transduction, and conjugation, the most common.",
        "Five major groups, and the Gram stain: purple positive, pink negative.",
        "Bacteria cycle nitrogen, make our food and medicine, but also cause disease.",
        "Antibiotic misuse selects for resistant bacteria. Next up, Module 8: Archaea, the extremophiles!",
    ], lesson='Module 7 Recap', heading='MODULE 7: LOCKED IN!',
        items=['**Woese** · 16S rRNA → Bacteria vs Archaea → 3 domains',
               '**Quorum sensing**: autoinducers → genes ON at threshold',
               '**HGT**: transformation · transduction · **conjugation** (most common)',
               '**Big 5** groups · Gram **+ purple** / **− pink**',
               '**N-cycle**, food, medicine, biotech … & disease',
               'Antibiotic **misuse** → **resistance** · next: **ARCHAEA**']),
]
