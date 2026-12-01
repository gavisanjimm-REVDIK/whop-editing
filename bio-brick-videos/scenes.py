"""Scene templates. A scene owns narration beats and draws itself at time t."""
import math
import random
from engine import (W, H, C, brick, plate_top, tile, text, rich_bullet, measure_rich, font,
                    text_w, set_c, rrect, alpha, shade, clamp, lerp, prog, ease_out_back,
                    ease_out_bounce, ease_out_cubic, ease_in_out, stud_top, arrow, star, burst,
                    brick_confetti, mascot)
import organisms as org

PAD_IN = 0.75     # time before first beat (wipe-in)
PAD_OUT = 0.9     # time after last beat (wipe-out)
GAP = 0.26        # silence between beats


class Timeline:
    def __init__(self, starts, durs, total):
        self.starts, self.durs, self.total = starts, durs, total

    def b(self, i):
        i = max(0, min(i, len(self.starts) - 1))
        return self.starts[i]

    def e(self, i):
        i = max(0, min(i, len(self.starts) - 1))
        return self.starts[i] + self.durs[i]


class Scene:
    mascot_pos = None          # (x, y, scale) or None
    shake_events = ()

    def __init__(self, beats, lesson=None, **kw):
        self.beats = []
        for b in beats:
            if isinstance(b, tuple):
                self.beats.append({'text': b[0], **b[1]})
            else:
                self.beats.append({'text': b})
        self.lesson = lesson
        self.kw = kw
        self.sfx = []
        self.tl = None
        self.mascot_pos = kw.get('mascot', self.mascot_pos)

    # narration helpers -----------------------------------------------------
    def spoken(self, i):
        return self.beats[i].get('say', self.beats[i]['text'])

    def build_timeline(self, durs):
        t = PAD_IN
        starts = []
        for i, b in enumerate(self.beats):
            t += b.get('pause', 0.0)
            starts.append(t)
            t += durs[i] + b.get('gap', GAP)
        total = t + PAD_OUT + self.kw.get('tail', 0.0)
        self.tl = Timeline(starts, durs, total)
        self.setup()

    def setup(self):
        pass

    def snd(self, t, name, vol=1.0):
        self.sfx.append((t, name, vol))

    def caption(self, t):
        cur = None
        for i, b in enumerate(self.beats):
            if t >= self.tl.starts[i] - 0.05:
                cur = b.get('cap', b['text'])
        return cur

    def shake(self, t):
        amt = 0.0
        for (t0, mag, dur) in self.shake_events:
            if t0 <= t <= t0 + dur:
                amt = max(amt, mag * (1 - (t - t0) / dur))
        return amt

    def draw(self, ctx, t):
        pass

    def cur_beat(self, t):
        cb = 0
        for i, st in enumerate(self.tl.starts):
            if t >= st - 0.05:
                cb = i
        return cb

    def mascot_state(self, t):
        return 'happy', 0.0


def glow(ctx, x, y, w, h, t, col=None, r=18):
    col = col or C['yellow']
    k = 0.55 + 0.45 * math.sin(t * 6)
    for i, lw in enumerate((22, 12, 5)):
        set_c(ctx, alpha(col, (0.12, 0.25, 0.9)[i] * k))
        ctx.set_line_width(lw)
        rrect(ctx, x - 6, y - 6, w + 12, h + 12, r + 4)
        ctx.stroke()
    # pointer brick
    bx = x - 52 + math.sin(t * 6) * 6
    by = y + h / 2
    set_c(ctx, col)
    ctx.move_to(bx + 34, by)
    ctx.line_to(bx, by - 20)
    ctx.line_to(bx, by + 20)
    ctx.close_path()
    ctx.fill()


def puff(ctx, t, t_land, x, y, w):
    k = (t - t_land) / 0.5
    if k < 0 or k > 1:
        return
    for i in range(6):
        side = -1 if i < 3 else 1
        px = (x if side < 0 else x + w) + side * (10 + 50 * k * (1 + (i % 3) * 0.4))
        py = y - 8 - 30 * k * ((i % 3) * 0.5)
        set_c(ctx, (1, 1, 1, 0.5 * (1 - k)))
        ctx.arc(px, py, 8 + 14 * k, 0, 2 * math.pi)
        ctx.fill()


# ======================================================================
def heading(ctx, s, t, t0=0.25, y=150, size=72, color=None, sub=None, sub_color=None):
    p = ease_out_back(prog(t, t0, 0.5))
    if p <= 0:
        return
    ctx.save()
    ctx.translate(W / 2, y)
    ctx.scale(0.6 + 0.4 * p, 0.6 + 0.4 * p)
    text(ctx, s, 0, -size * 0.6, size, color or C['white'], heavy=True, outline=C['black'],
         outline_w=size * 0.16, a=clamp(p), max_w=1700)
    ctx.restore()
    if sub:
        text(ctx, sub, W / 2, y + size * 0.62, size * 0.42, sub_color or C['yellow'], bold=True,
             a=clamp(prog(t, t0 + 0.3, 0.4)), outline=C['black'], outline_w=6, max_w=1600)


class TitleScene(Scene):
    """Module opener: brick wall build + big title."""
    mascot_pos = (1800, 1010, 0.9)

    def setup(self):
        rnd = random.Random(11)
        self.wall = []
        cols, rows = 9, 4
        bw, bh = 150, 62
        x0 = W / 2 - cols * bw / 2
        y0 = 300
        for r in range(rows):
            off = (bw / 2) if r % 2 else 0
            for c in range(cols + (0 if r % 2 == 0 else -1)):
                d = 0.25 + (rows - r) * 0.12 + rnd.uniform(0, 0.25)
                self.wall.append((x0 + c * bw + off, y0 + r * bh, bw, bh, d,
                                  rnd.choice(['red', 'yellow', 'blue', 'green', 'orange'])))
        for (_, _, _, _, d, _) in self.wall[::3]:
            self.snd(d + 0.4, 'snap', 0.5)
        self.snd(1.6, 'boom', 0.9)
        self.snd(1.6, 'whoosh', 0.6)
        self.shake_events = [(1.6, 14, 0.5)]

    def draw(self, ctx, t):
        k = self.kw
        for (x, y, w, h, d, col) in self.wall:
            p = ease_out_bounce(prog(t, d, 0.55))
            if p <= 0:
                continue
            yy = lerp(-200, y, p)
            brick(ctx, x + 3, yy, w - 6, h - 4, C[col], stud_w=34)
        p = ease_out_back(prog(t, 1.45, 0.6))
        if p > 0:
            ctx.save()
            ctx.translate(W / 2, 430)
            ctx.scale(p, p)
            tile(ctx, -760, -170, 1520, 330, C['white'], radius=24)
            text(ctx, k['kicker'], 0, -140, 48, C['red'], heavy=True)
            text(ctx, k['title'], 0, -80, 150, C['black'], heavy=True, max_w=1440,
                 outline=C['yellow'], outline_w=10)
            ctx.restore()
        p2 = prog(t, 2.1, 0.5)
        if p2 > 0:
            text(ctx, k.get('sub', ''), W / 2, 650, 46, C['white'], bold=True, a=p2,
                 outline=C['black'], outline_w=8, max_w=1500)
        # lesson chips
        for i, ls in enumerate(k.get('chips', [])):
            pc = ease_out_back(prog(t, 2.6 + i * 0.25, 0.45))
            if pc <= 0:
                continue
            cw = 330
            x = 860 - (len(k['chips']) * (cw + 30) - 30) / 2 + i * (cw + 30)
            ctx.save()
            ctx.translate(x + cw / 2, 800)
            ctx.scale(pc, pc)
            brick(ctx, -cw / 2, -55, cw, 110, C[['red', 'blue', 'green', 'purple'][i % 4]],
                  stud_w=36)
            text(ctx, ls, 0, -40, 34, C['white'], bold=True, max_w=cw - 30, max_h=90,
                 valign='top')
            ctx.restore()
        brick_confetti(ctx, t, 1.6, W / 2, 420, n=50)


class LessonScene(Scene):
    """'LEVEL' card for each lesson."""
    mascot_pos = (300, 1000, 1.0)

    def setup(self):
        self.snd(0.3, 'whoosh', 0.7)
        self.snd(0.75, 'boom', 0.7)
        self.shake_events = [(0.75, 10, 0.35)]
        for i, _ in enumerate(self.kw.get('goals', [])):
            self.snd(self.tl.b(min(i + 1, len(self.beats) - 1)) + 0.15, 'pop', 0.6)

    def draw(self, ctx, t):
        k = self.kw
        p = ease_out_back(prog(t, 0.3, 0.5))
        ctx.save()
        ctx.translate(W / 2 + 120, 300)
        ctx.scale(p, p)
        burst(ctx, -520, 0, 150, C['yellow'], n=16, rot=t * 0.6)
        text(ctx, 'LESSON', -520, -62, 44, C['black'], heavy=True, shadow=False)
        text(ctx, k['code'], -520, -16, 82, C['red'], heavy=True, shadow=False)
        tile(ctx, -360, -120, 1040, 240, C['white'], radius=22)
        text(ctx, k['title'], 160, 0, 70, C['black'], heavy=True, max_w=960, max_h=210,
             valign='middle')
        ctx.restore()
        goals = k.get('goals', [])
        if goals:
            text(ctx, 'YOUR MISSION', W / 2 + 120, 470, 40, C['yellow'], heavy=True,
                 a=prog(t, 0.9, 0.4), outline=C['black'], outline_w=6)
        for i, g in enumerate(goals):
            t0 = self.tl.b(min(i + 1, len(self.beats) - 1))
            pp = ease_out_back(prog(t, t0, 0.45))
            if pp <= 0:
                continue
            y = 560 + i * 125
            ctx.save()
            ctx.translate(W / 2 + 120, y)
            ctx.scale(1, pp)
            tile(ctx, -560, -48, 1120, 100, C['cream'], radius=16, border_studs=False)
            stud_top(ctx, -500, 2, 26, [C['red'], C['blue'], C['green']][i % 3])
            text(ctx, str(i + 1), -500, -18, 34, C['white'], heavy=True, shadow=False)
            text(ctx, g, -450, 2, 34, C['black'], bold=True, align='left', max_w=980,
                 max_h=88, valign='middle')
            ctx.restore()


class BulletsScene(Scene):
    """Heading + bullet bricks that drop in on beats. items: list of dict(text, icon, color)."""

    def setup(self):
        k = self.kw
        n = len(k['items'])
        at = k.get('at') or [min(i + (1 if len(self.beats) > n else 0), len(self.beats) - 1)
                             for i in range(n)]
        self.at = at
        for i in range(n):
            self.snd(self.tl.b(at[i]) + 0.32, 'snap', 0.8)
        self.snd(0.25, 'whoosh', 0.5)

    def draw(self, ctx, t):
        k = self.kw
        heading(ctx, k['heading'], t, sub=k.get('sub'))
        items = k['items']
        n = len(items)
        cols = k.get('cols', 1 if n <= 4 else 2)
        size = k.get('size', 40 if cols == 1 else 34)
        top = k.get('top', 280)
        area_h = 930 - top
        rows = math.ceil(n / cols)
        gap = 22
        bh = min(k.get('max_h', 185), (area_h - gap * (rows - 1)) / rows)
        bw = (1640 - (cols - 1) * 40) / cols
        x0 = (W - (cols * bw + (cols - 1) * 40)) / 2
        used = rows * bh + (rows - 1) * gap
        top += max(0, (area_h - used) * 0.35)
        for i, it in enumerate(items):
            r, c = (i % rows, i // rows) if k.get('colmajor', True) else (i // cols, i % cols)
            x = x0 + c * (bw + 40)
            y = top + r * (bh + gap)
            t0 = self.tl.b(self.at[i])
            p = prog(t, t0, 0.45)
            if p <= 0:
                continue
            yy = lerp(y - 260, y, ease_out_bounce(p))
            a = clamp(p * 3)
            col = C[it.get('color', 'white')]
            if self.at[i] == self.cur_beat(t) and p >= 1 and n > 1:
                glow(ctx, x, yy, bw, bh, t)
            puff(ctx, t, t0 + 0.17, x, yy + bh, bw)
            tile(ctx, x, yy, bw, bh, col, a=a, radius=16, border_studs=True)
            icon = it.get('icon')
            ix = x + 20
            tx = x + 30
            if icon:
                fn = getattr(org, icon)
                fn(ctx, x + 80, yy + bh / 2, min(1.0, bh / 150), t, a=a)
                tx = x + 160
            tc = C[it.get('tcolor', 'black')]
            hl = C[it.get('hl', 'red')]
            th = measure_rich(ctx, it['text'], size, bw - (tx - x) - 30)
            sz = size
            while th > bh - 16 and sz > 18:
                sz *= 0.92
                th = measure_rich(ctx, it['text'], sz, bw - (tx - x) - 30)
            rich_bullet(ctx, it['text'], tx, yy + (bh - th) / 2 - 2, sz, tc, bw - (tx - x) - 30,
                        a=a, hl=hl)


class CompareScene(Scene):
    """Two-column comparison table built of bricks."""

    def setup(self):
        k = self.kw
        n = len(k['rows'])
        at = k.get('at') or [min(i + 1, len(self.beats) - 1) for i in range(n)]
        self.at = at
        for i in range(n):
            self.snd(self.tl.b(at[i]) + 0.25, 'snap', 0.7)
        self.snd(0.25, 'whoosh', 0.5)

    def draw(self, ctx, t):
        k = self.kw
        heading(ctx, k['heading'], t, y=140, size=64, sub=k.get('sub'))
        rows = k['rows']
        cols = k.get('cols') or [(k['left'], k.get('lc', 'blue')), (k['right'], k.get('rc', 'red'))]
        nc = len(cols)
        lw = k.get('label_w', 420 if nc == 2 else 300)
        cw = (1700 - lw - 20 * nc) / nc
        x0 = (W - 1700) / 2
        top = 270
        rh = min(118, (950 - top - 90) / max(1, len(rows)) - 10)
        pa = ease_out_back(prog(t, 0.5, 0.45))
        if pa > 0:
            for j, (title, col) in enumerate(cols):
                x = x0 + lw + 20 + j * (cw + 20)
                ctx.save()
                ctx.translate(x + cw / 2, top + 35)
                ctx.scale(pa, pa)
                brick(ctx, -cw / 2, -35, cw, 72, C[col], stud_w=34)
                text(ctx, title, 0, -24, 40, C['white'], heavy=True, max_w=cw - 20)
                ctx.restore()
        for i, row in enumerate(rows):
            lab, vals = row[0], row[1:]
            t0 = self.tl.b(self.at[i])
            p = prog(t, t0, 0.4)
            if p <= 0:
                continue
            y = top + 95 + i * (rh + 10)
            sl = ease_out_cubic(p)
            a = clamp(p * 2.5)
            if self.at[i] == self.cur_beat(t) and p >= 1:
                glow(ctx, x0 + 10, y, 1680, rh, t, r=12)
            tile(ctx, x0 + lerp(-300, 0, sl), y, lw, rh, C['yellow'], a=a, radius=12,
                 border_studs=False)
            text(ctx, lab, x0 + lerp(-300, 0, sl) + lw / 2, y + rh / 2, 32, C['black'],
                 heavy=True, a=a, max_w=lw - 24, valign='middle', max_h=rh - 10, shadow=False)
            for j, s in enumerate(vals):
                x = x0 + lw + 20 + j * (cw + 20)
                tile(ctx, x, y + lerp(80, 0, sl), cw, rh, C['white'], a=a, radius=12,
                     border_studs=False)
                th = measure_rich(ctx, s, 31, cw - 40)
                sz = 31
                while th > rh - 10 and sz > 16:
                    sz *= 0.92
                    th = measure_rich(ctx, s, sz, cw - 40)
                rich_bullet(ctx, s, x + 20, y + lerp(80, 0, sl) + (rh - th) / 2 - 2, sz,
                            C['black'], cw - 40, a=a, hl=shade(C[cols[j][1]], 0.85))


class QuizScene(Scene):
    """Pop quiz: question, 4 options, countdown, reveal."""
    mascot_pos = (1700, 1000, 0.95)

    def __init__(self, question, options, answer, explain, lesson=None, say_q=None, **kw):
        letters = 'ABCD'
        opts_say = ' '.join(f'{letters[i]}: {o}.' for i, o in enumerate(options))
        beats = [
            {'text': question, 'say': (say_q or question) + ' ' + opts_say},
            {'text': explain, 'pause': 4.2, 'say': f'The answer is {letters[answer]}! ' + explain},
        ]
        beats = [(b['text'], {k: v for k, v in b.items() if k != 'text'}) for b in beats]
        super().__init__(beats, lesson=lesson, question=question, options=options,
                         answer=answer, explain=explain, **kw)

    def setup(self):
        self.snd(0.2, 'whoosh', 0.6)
        self.snd(0.35, 'quiz', 0.8)
        cd0 = self.tl.e(0) + 0.15
        self.cd0 = cd0
        for i in range(4):
            self.snd(cd0 + i * 1.0, 'tick', 0.8)
        self.reveal = self.tl.b(1) - 0.05
        self.snd(self.reveal, 'ding', 1.0)
        self.snd(self.reveal, 'cheer', 0.5)
        self.shake_events = [(self.reveal, 8, 0.3)]

    def caption(self, t):
        if t < self.tl.b(1) - 0.05:
            return self.kw['question']
        return self.kw['explain']

    def mascot_state(self, t):
        if self.cd0 <= t < self.reveal:
            return 'wow', 0.0
        if t >= self.reveal:
            k = t - self.reveal
            return 'happy', (abs(math.sin(k * 9)) * 40 * max(0, 1 - k / 1.2))
        return 'happy', 0.0

    def draw(self, ctx, t):
        k = self.kw
        p = ease_out_back(prog(t, 0.2, 0.5))
        ctx.save()
        ctx.translate(W / 2, 150)
        ctx.scale(p, p)
        burst(ctx, -690, 0, 105, C['red'], n=14, rot=t * 0.8)
        text(ctx, 'POP', -690, -50, 40, C['white'], heavy=True, shadow=False)
        text(ctx, 'QUIZ!', -690, -6, 40, C['yellow'], heavy=True, shadow=False)
        tile(ctx, -560, -95, 1300, 190, C['white'], radius=20)
        text(ctx, k['question'], 90, 0, 46, C['black'], heavy=True, max_w=1220, max_h=170,
             valign='middle')
        ctx.restore()
        letters = 'ABCD'
        cols = [C['red'], C['blue'], C['green'], C['orange']]
        for i, o in enumerate(k['options']):
            t0 = 0.6 + i * 0.25
            pp = ease_out_back(prog(t, t0, 0.4))
            if pp <= 0:
                continue
            r, c = i // 2, i % 2
            x = 160 + c * 820
            y = 330 + r * 210
            revealed = t >= self.reveal
            right = (i == k['answer'])
            a = 1.0 if (not revealed or right) else 0.35
            sc = pp * (1 + (0.06 * math.sin((t - self.reveal) * 10) if revealed and right and
                            t - self.reveal < 0.6 else 0))
            ctx.save()
            ctx.translate(x + 380, y + 80)
            ctx.scale(sc, sc)
            col = C['lime'] if (revealed and right) else C['white']
            tile(ctx, -380, -80, 760, 165, col, a=a, radius=18)
            brick(ctx, -360, -50, 100, 100, cols[i], stud_w=30, a=a)
            text(ctx, letters[i], -310, -38, 64, C['white'], heavy=True, a=a)
            text(ctx, o, 60, 0, 38, C['black'], bold=True, max_w=560, max_h=150,
                 valign='middle', a=a)
            if revealed and right:
                star(ctx, 340, -70, 40, C['yellow'], rot=t)
            ctx.restore()
        # countdown
        if self.cd0 <= t < self.reveal:
            n = 3 - int((t - self.cd0) // 1.0)
            n = max(1, n)
            f = ((t - self.cd0) % 1.0)
            s = 1.4 - 0.4 * ease_out_cubic(f)
            ctx.save()
            ctx.translate(W / 2, 830)
            ctx.scale(s, s)
            brick(ctx, -90, -80, 180, 150, C['yellow'], stud_w=40)
            text(ctx, str(n), 0, -70, 120, C['black'], heavy=True, shadow=False)
            ctx.restore()
            text(ctx, 'THINK FAST!', W / 2, 935, 40, C['white'], heavy=True,
                 outline=C['black'], outline_w=6)
        if t >= self.reveal:
            pe = ease_out_back(prog(t, self.reveal + 0.2, 0.45))
            ctx.save()
            ctx.translate(W / 2, 840)
            ctx.scale(pe, pe)
            tile(ctx, -800, -85, 1600, 170, C['yellow'], radius=18)
            text(ctx, k['explain'], 0, 0, 34, C['black'], bold=True, max_w=1540, max_h=155,
                 valign='middle')
            ctx.restore()
        brick_confetti(ctx, t, self.reveal, W / 2, 600, n=46, seed=5)


class AlertScene(Scene):
    """High-energy EXAM ALERT card."""
    mascot_pos = (1660, 1000, 1.05)

    def mascot_state(self, t):
        return 'wow', (abs(math.sin(t * 7)) * 18 if t < 1.6 else 0.0)

    def setup(self):
        self.snd(0.15, 'siren', 0.7)
        self.snd(0.55, 'boom', 1.0)
        self.shake_events = [(0.55, 18, 0.5)]
        for i in range(1, len(self.beats)):
            self.snd(self.tl.b(i) + 0.1, 'pop', 0.7)

    def draw(self, ctx, t):
        k = self.kw
        flash = 0.5 + 0.5 * math.sin(t * 9)
        # warning stripes
        set_c(ctx, alpha(C['red'], 0.18 + 0.12 * flash))
        ctx.rectangle(0, 0, W, H)
        ctx.fill()
        p = ease_out_back(prog(t, 0.45, 0.45))
        ctx.save()
        ctx.translate(W / 2, 190)
        ctx.scale(p, p)
        for i in range(-8, 9):
            set_c(ctx, C['yellow'] if i % 2 else C['black'])
            ctx.move_to(i * 70 - 35, -70)
            ctx.line_to(i * 70 + 35, -70)
            ctx.line_to(i * 70 - 5, 70)
            ctx.line_to(i * 70 - 75, 70)
            ctx.close_path()
            ctx.fill()
        tile(ctx, -440, -62, 880, 124, C['red'], radius=16, border_studs=False)
        text(ctx, k.get('label', 'EXAM ALERT!'), 0, -48, 84, C['white'], heavy=True,
             outline=C['black'], outline_w=10)
        ctx.restore()
        pt = ease_out_back(prog(t, 0.8, 0.5))
        if pt > 0:
            ctx.save()
            ctx.translate(W / 2 - 80, 470)
            ctx.scale(pt, pt)
            tile(ctx, -720, -170, 1440, 340, C['white'], radius=22)
            text(ctx, k['big'], 0, 0, 64, C['black'], heavy=True, max_w=1360, max_h=310,
                 valign='middle')
            ctx.restore()
        for i, s in enumerate(k.get('points', [])):
            t0 = self.tl.b(min(i + 1, len(self.beats) - 1))
            pp = ease_out_back(prog(t, t0, 0.4))
            if pp <= 0:
                continue
            ctx.save()
            ctx.translate(W / 2 - 80, 735 + i * 105)
            ctx.scale(pp, pp)
            tile(ctx, -680, -45, 1360, 92, C['yellow'], radius=14, border_studs=False)
            rich_bullet(ctx, s, -650, -24, 36, C['black'], 1300)
            ctx.restore()


class FixScene(Scene):
    """'Guide says' vs 'More precisely' correction card."""
    mascot_pos = (1700, 1000, 0.95)

    def setup(self):
        self.snd(0.3, 'whoosh', 0.6)
        self.snd(self.tl.b(min(1, len(self.beats) - 1)) + 0.1, 'stamp', 0.9)
        self.shake_events = [(self.tl.b(min(1, len(self.beats) - 1)) + 0.1, 8, 0.3)]

    def draw(self, ctx, t):
        k = self.kw
        heading(ctx, k.get('heading', 'FACT CHECK!'), t, size=70, color=C['yellow'])
        p = ease_out_back(prog(t, 0.5, 0.45))
        if p > 0:
            ctx.save()
            ctx.translate(560, 520)
            ctx.scale(p, p)
            tile(ctx, -380, -230, 760, 460, C['cream'], radius=20)
            text(ctx, 'THE GUIDE SAYS', 0, -205, 36, C['dgray'], heavy=True, shadow=False)
            text(ctx, k['says'], 0, 20, 42, C['black'], bold=True, max_w=680, max_h=360,
                 valign='middle')
            ctx.restore()
        t1 = self.tl.b(min(1, len(self.beats) - 1))
        p2 = ease_out_back(prog(t, t1, 0.45))
        if p2 > 0:
            ctx.save()
            ctx.translate(1340, 520)
            ctx.scale(p2, p2)
            tile(ctx, -380, -230, 760, 460, C['lime'], radius=20)
            text(ctx, 'MORE PRECISELY', 0, -205, 36, C['navy'], heavy=True, shadow=False)
            text(ctx, k['actually'], 0, 20, 42, C['black'], bold=True, max_w=680, max_h=360,
                 valign='middle')
            ctx.restore()
            arrow(ctx, 950, 520, 1000 + 20 * p2, 520, C['yellow'], w=14, head=40)
        if k.get('tip') and len(self.beats) > 2:
            p3 = prog(t, self.tl.b(2), 0.4)
            if p3 > 0:
                tile(ctx, 260, 820, 1400, 100, C['yellow'], a=p3, radius=14, border_studs=False)
                text(ctx, k['tip'], 960, 870, 36, C['black'], bold=True, a=p3, max_w=1340,
                     valign='middle', max_h=90)


class RecapScene(Scene):
    """KNOT recap checklist."""
    mascot_pos = (1690, 1000, 1.0)

    def setup(self):
        n = len(self.kw['items'])
        self.at = [min(i + 1, len(self.beats) - 1) for i in range(n)]
        for i in range(n):
            self.snd(self.tl.b(self.at[i]) + 0.2, 'check', 0.8)
        self.snd(0.25, 'whoosh', 0.5)

    def draw(self, ctx, t):
        k = self.kw
        heading(ctx, k.get('heading', 'LOCK IT IN!'), t, sub=k.get('sub'))
        items = k['items']
        n = len(items)
        top = 270
        bh = min(110, (920 - top) / n - 12)
        for i, s in enumerate(items):
            t0 = self.tl.b(self.at[i])
            p = prog(t, t0, 0.4)
            if p <= 0:
                continue
            y = top + i * (bh + 12)
            x = 170
            a = clamp(p * 3)
            if self.at[i] == self.cur_beat(t) and p >= 1:
                glow(ctx, x, y, 1380, bh, t, col=C['lime'], r=14)
            tile(ctx, x + lerp(-120, 0, ease_out_cubic(p)), y, 1380, bh, C['white'], a=a,
                 radius=14, border_studs=False)
            pc = ease_out_back(prog(t, t0 + 0.15, 0.35))
            if pc > 0:
                ctx.save()
                ctx.translate(x + 55, y + bh / 2)
                ctx.scale(pc, pc)
                brick(ctx, -36, -32, 72, 64, C['green'], stud_w=24)
                set_c(ctx, C['white'])
                ctx.set_line_width(9)
                ctx.move_to(-16, 0)
                ctx.line_to(-3, 13)
                ctx.line_to(20, -14)
                ctx.stroke()
                ctx.restore()
            th = measure_rich(ctx, s, 34, 1220)
            sz = 34
            while th > bh - 10 and sz > 16:
                sz *= 0.92
                th = measure_rich(ctx, s, sz, 1220)
            rich_bullet(ctx, s, x + 120, y + (bh - th) / 2 - 2, sz, C['black'], 1230, a=a)


class CustomScene(Scene):
    """Scene with a bespoke draw function: fn(scene, ctx, t). setup_fn optional."""

    def __init__(self, beats, draw_fn, setup_fn=None, **kw):
        super().__init__(beats, **kw)
        self.draw_fn = draw_fn
        self.setup_fn = setup_fn

    def setup(self):
        self.snd(0.25, 'whoosh', 0.45)
        if self.setup_fn:
            self.setup_fn(self)

    def draw(self, ctx, t):
        self.draw_fn(self, ctx, t)
