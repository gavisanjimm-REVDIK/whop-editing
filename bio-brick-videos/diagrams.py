"""Shared helpers for custom diagram scenes (graphs, panels, tags)."""
import math
import cairo
from engine import (W, H, C, brick, plate_top, tile, text, rich_bullet, font, text_w, set_c,
                    rrect, alpha, shade, clamp, lerp, prog, ease_out_back, ease_out_bounce,
                    ease_out_cubic, stud_top, arrow, curved_arrow)


class Graph:
    """Data->screen mapping inside a tile."""

    def __init__(self, x, y, w, h, xr, yr, pad=(110, 40, 40, 90)):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.xr, self.yr = xr, yr
        self.pl, self.pt, self.pr, self.pb = pad

    def px(self, v):
        return self.x + self.pl + (v - self.xr[0]) / (self.xr[1] - self.xr[0]) * (
            self.w - self.pl - self.pr)

    def py(self, v):
        return self.y + self.h - self.pb - (v - self.yr[0]) / (self.yr[1] - self.yr[0]) * (
            self.h - self.pt - self.pb)

    def frame(self, ctx, xlabel, ylabel, a=1.0, color=None, title=None, xticks=(), yticks=()):
        tile(ctx, self.x, self.y, self.w, self.h, color or C['white'], a=a, radius=18)
        x0, y0 = self.px(self.xr[0]), self.py(self.yr[0])
        x1, y1 = self.px(self.xr[1]), self.py(self.yr[1])
        set_c(ctx, alpha(C['black'], a))
        ctx.set_line_width(5)
        ctx.move_to(x0, y1 - 10)
        ctx.line_to(x0, y0)
        ctx.line_to(x1 + 10, y0)
        ctx.stroke()
        text(ctx, xlabel, (x0 + x1) / 2, y0 + 34, 28, C['black'], bold=True, a=a, shadow=False,
             max_w=self.w - 160)
        ctx.save()
        ctx.translate(self.x + 40, (y0 + y1) / 2)
        ctx.rotate(-math.pi / 2)
        text(ctx, ylabel, 0, -16, 28, C['black'], bold=True, a=a, shadow=False,
             max_w=self.h - 120)
        ctx.restore()
        for (v, lab) in xticks:
            text(ctx, lab, self.px(v), y0 + 4, 22, C['dgray'], bold=True, a=a, shadow=False)
        for (v, lab) in yticks:
            text(ctx, lab, x0 - 12, self.py(v) - 12, 22, C['dgray'], bold=True, a=a,
                 shadow=False, align='right')
        if title:
            text(ctx, title, self.x + self.w / 2, self.y + 8, 30, C['navy'], heavy=True, a=a,
                 shadow=False)

    def curve(self, ctx, fn, x_from, x_to, color, p=1.0, w=7, a=1.0, studs=0, dash=None):
        if p <= 0:
            return
        n = 120
        xe = lerp(x_from, x_to, clamp(p))
        set_c(ctx, alpha(color, a))
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        if dash:
            ctx.set_dash(dash)
        for i in range(n + 1):
            xv = lerp(x_from, xe, i / n)
            X, Y = self.px(xv), self.py(fn(xv))
            if i == 0:
                ctx.move_to(X, Y)
            else:
                ctx.line_to(X, Y)
        ctx.stroke()
        ctx.set_dash([])
        if studs:
            for i in range(studs + 1):
                xv = lerp(x_from, x_to, i / studs)
                if xv <= xe:
                    stud_top(ctx, self.px(xv), self.py(fn(xv)), 9, color, a)

    def hline(self, ctx, v, color, label=None, a=1.0, dash=(18, 12)):
        set_c(ctx, alpha(color, a))
        ctx.set_line_width(4)
        ctx.set_dash(list(dash))
        ctx.move_to(self.px(self.xr[0]), self.py(v))
        ctx.line_to(self.px(self.xr[1]), self.py(v))
        ctx.stroke()
        ctx.set_dash([])
        if label:
            text(ctx, label, self.px(self.xr[1]) - 10, self.py(v) - 40, 26, color, heavy=True,
                 align='right', a=a, shadow=False)

    def vline(self, ctx, v, color, label=None, a=1.0, dash=(18, 12)):
        set_c(ctx, alpha(color, a))
        ctx.set_line_width(4)
        ctx.set_dash(list(dash))
        ctx.move_to(self.px(v), self.py(self.yr[0]))
        ctx.line_to(self.px(v), self.py(self.yr[1]))
        ctx.stroke()
        ctx.set_dash([])
        if label:
            text(ctx, label, self.px(v), self.py(self.yr[1]) - 4, 24, color, heavy=True, a=a,
                 shadow=False)

    def bar(self, ctx, xv, v, bw, color, p=1.0, a=1.0, label=None, brick_h=34):
        """Bar built from stacked bricks; p animates the stack growing."""
        y0 = self.py(self.yr[0])
        top = self.py(self.yr[0] + (v - self.yr[0]) * clamp(p))
        n = int((y0 - top) // brick_h)
        X = self.px(xv) - bw / 2
        for k in range(n):
            brick(ctx, X, y0 - (k + 1) * brick_h, bw, brick_h - 3, color, stud_w=18, a=a,
                  radius=4, studs=(k == n - 1))
        rem = (y0 - top) - n * brick_h
        if rem > 4:
            brick(ctx, X, y0 - n * brick_h - rem, bw, rem - 2, color, studs=True, stud_w=18,
                  a=a, radius=4)
        if label and p >= 1:
            text(ctx, label, self.px(xv), top - 60, 26, C['black'], heavy=True, a=a,
                 shadow=False)


def tag(ctx, s, x, y, color, size=30, tc=None, a=1.0, pad=18, p=1.0):
    """Brick label centred at (x,y)."""
    if p <= 0:
        return
    font(ctx, size, heavy=True)
    w = text_w(ctx, s) + pad * 2
    h = size * 1.6
    ctx.save()
    ctx.translate(x, y)
    s_ = ease_out_back(p)
    ctx.scale(s_, s_)
    brick(ctx, -w / 2, -h / 2, w, h, color, stud_w=20, a=a, radius=8)
    text(ctx, s, 0, -size * 0.62, size, tc or C['white'], heavy=True, a=a, shadow=False)
    ctx.restore()


def pop(t, t0, d=0.4):
    return ease_out_back(prog(t, t0, d))


def drop(t, t0, d=0.45):
    return ease_out_bounce(prog(t, t0, d))


def panel(ctx, x, y, w, h, title, color, p=1.0, tc=None):
    if p <= 0:
        return
    ctx.save()
    ctx.translate(x + w / 2, y + h / 2)
    s = ease_out_back(p)
    ctx.scale(s, s)
    tile(ctx, -w / 2, -h / 2, w, h, C['white'], radius=18)
    brick(ctx, -w / 2 + 20, -h / 2 + 18, w - 40, 60, color, stud_w=24, radius=8)
    text(ctx, title, 0, -h / 2 + 26, 34, tc or C['white'], heavy=True, shadow=False,
         max_w=w - 70)
    ctx.restore()


def membrane_ring(ctx, cx, cy, r, color, n=1, gap=10, a=1.0, w=6):
    for k in range(n):
        set_c(ctx, alpha(color, a))
        ctx.set_line_width(w)
        ctx.arc(cx, cy, r - k * gap, 0, 2 * math.pi)
        ctx.stroke()
