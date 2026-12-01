"""Brick-built organisms and icons. Signature: fn(ctx, x, y, s, t, a=1.0, **kw).
(x, y) is the centre; s is scale (1.0 ~ 120 px wide)."""
import math
import cairo
from engine import (C, set_c, alpha, shade, stud_top, rrect, brick, plate_top, text, font,
                    text_w, clamp)


def _body(ctx, path_fn, color, a, lw=4):
    """Fill a path with brick-ish gradient + outline."""
    path_fn()
    ext = ctx.fill_extents()
    g = cairo.LinearGradient(0, ext[1], 0, ext[3])
    g.add_color_stop_rgba(0, *alpha(shade(color, 1.2), a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 0.82), a))
    ctx.set_source(g)
    ctx.fill_preserve()
    set_c(ctx, alpha(shade(color, 0.45), a))
    ctx.set_line_width(lw)
    ctx.stroke()


def _studs_line(ctx, x0, y0, x1, y1, n, r, color, a):
    for i in range(n):
        f = (i + 0.5) / n
        stud_top(ctx, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, r, color, a)


def rod(ctx, x, y, s, t, a=1.0, color=None, flag=True, angle=0.0, pili=False, glow=0.0):
    color = color or C['green']
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 10, 0, 0, 110)
        g.add_color_stop_rgba(0, 1, 0.95, 0.4, 0.8 * glow * a)
        g.add_color_stop_rgba(1, 1, 0.95, 0.4, 0)
        ctx.set_source(g)
        ctx.arc(0, 0, 110, 0, 2 * math.pi)
        ctx.fill()
    if flag:
        set_c(ctx, alpha(shade(color, 0.5), a))
        ctx.set_line_width(4)
        ctx.move_to(-60, 0)
        for i in range(30):
            xx = -60 - i * 2.4
            ctx.line_to(xx, math.sin(i * 0.55 + t * 10) * 9)
        ctx.stroke()
    if pili:
        set_c(ctx, alpha(shade(color, 0.5), a))
        ctx.set_line_width(2.5)
        for i in range(7):
            ang = i * math.pi / 3.5 + 0.3
            ctx.move_to(math.cos(ang) * 50, math.sin(ang) * 22)
            ctx.line_to(math.cos(ang) * 72, math.sin(ang) * 40)
            ctx.stroke()
    _body(ctx, lambda: rrect(ctx, -60, -27, 120, 54, 27), color, a)
    _studs_line(ctx, -40, -2, 40, -2, 4, 8.5, color, a)
    ctx.restore()


def coccus(ctx, x, y, s, t, a=1.0, color=None, n=1, arrangement='single'):
    color = color or C['purple']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    pos = [(0, 0)]
    if arrangement == 'pair':
        pos = [(-24, 0), (24, 0)]
    elif arrangement == 'chain':
        pos = [(-72, 0), (-24, 0), (24, 0), (72, 0)]
        ctx.scale(0.8, 0.8)
    elif arrangement == 'four':
        pos = [(-22, -22), (22, -22), (-22, 22), (22, 22)]
    elif arrangement == 'cluster':
        pos = [(-40, -10), (-5, -28), (30, -12), (-22, 22), (14, 18), (48, 22), (-56, 26)]
        ctx.scale(0.85, 0.85)
    r = 24 if arrangement != 'single' else 42
    for (px, py) in pos:
        _body(ctx, lambda: ctx.arc(px, py, r, 0, 2 * math.pi), color, a, lw=3)
        stud_top(ctx, px, py, r * 0.42, color, a)
    ctx.restore()


def spiral(ctx, x, y, s, t, a=1.0, color=None, n=12):
    color = color or C['azure']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for i in range(n):
        xx = -70 + i * (140 / (n - 1))
        yy = math.sin(i * 1.0 + t * 6) * 22
        stud_top(ctx, xx, yy, 12, color, a)
    ctx.restore()


def comma(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['teal']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.5), a))
    ctx.set_line_width(4)
    ctx.move_to(40, -20)
    for i in range(20):
        ctx.line_to(40 + i * 3, -20 + math.sin(i * 0.6 + t * 10) * 7)
    ctx.stroke()

    def p():
        ctx.new_path()
        ctx.arc(0, 30, 58, math.pi * 1.15, math.pi * 1.85)
        ctx.arc_negative(0, 30, 26, math.pi * 1.85, math.pi * 1.15)
        ctx.close_path()
    _body(ctx, p, color, a)
    stud_top(ctx, -20, -10, 8, color, a)
    stud_top(ctx, 18, -12, 8, color, a)
    ctx.restore()


def archaeon(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['orange']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        for i in range(41):
            ang = i / 40 * 2 * math.pi
            rr = 50 + 6 * math.sin(ang * 6 + t * 2)
            ctx.line_to(rr * math.cos(ang), rr * math.sin(ang) * 0.8)
        ctx.close_path()
    _body(ctx, p, color, a)
    # S-layer dots
    for i in range(16):
        ang = i / 16 * 2 * math.pi
        set_c(ctx, alpha(shade(color, 0.6), a))
        ctx.arc(46 * math.cos(ang), 46 * 0.8 * math.sin(ang), 3, 0, 2 * math.pi)
        ctx.fill()
    stud_top(ctx, -14, -6, 10, color, a)
    stud_top(ctx, 14, 8, 10, color, a)
    ctx.restore()


def phage(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['lgray']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def head():
        ctx.new_path()
        for i in range(6):
            ang = math.pi / 6 + i * math.pi / 3
            ctx.line_to(30 * math.cos(ang), -40 + 30 * math.sin(ang))
        ctx.close_path()
    _body(ctx, head, color, a)
    stud_top(ctx, 0, -40, 9, color, a)
    brick(ctx, -8, -12, 16, 40, shade(color, 0.85), studs=False, radius=3, a=a)
    set_c(ctx, alpha(C['black'], a))
    ctx.set_line_width(4)
    for sx in (-1, 1):
        for k in (0.5, 1):
            ctx.move_to(0, 28)
            ctx.line_to(sx * 30 * k + sx * 6, 50)
            ctx.stroke()
    ctx.restore()


def plasmid(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['red']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for i in range(14):
        ang = i / 14 * 2 * math.pi + t * 0.8
        stud_top(ctx, 40 * math.cos(ang), 40 * math.sin(ang), 10,
                 color if i % 2 else shade(color, 1.3), a)
    ctx.restore()


def dna(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['blue']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for i in range(10):
        xx = -54 + i * 12
        ph = i * 0.7 + t * 3
        y1, y2 = math.sin(ph) * 30, -math.sin(ph) * 30
        set_c(ctx, alpha(C['lgray'], a))
        ctx.set_line_width(3)
        ctx.move_to(xx, y1)
        ctx.line_to(xx, y2)
        ctx.stroke()
        stud_top(ctx, xx, y1, 7, color, a)
        stud_top(ctx, xx, y2, 7, C['red'], a)
    ctx.restore()


def amoeba(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['pink']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        for i in range(61):
            ang = i / 60 * 2 * math.pi
            rr = 46 + 14 * math.sin(ang * 3 + t * 1.5) + 8 * math.sin(ang * 5 - t)
            ctx.line_to(rr * math.cos(ang), rr * math.sin(ang) * 0.85)
        ctx.close_path()
    _body(ctx, p, color, a)
    plate_top(ctx, -14, -14, 28, 28, C['purple'], studs=False, radius=14, a=a, shadow=False)
    stud_top(ctx, 22, 14, 7, color, a)
    stud_top(ctx, -26, 16, 7, color, a)
    ctx.restore()


def paramecium(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['sky']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.45), a))
    ctx.set_line_width(2.5)
    for i in range(36):
        ang = i / 36 * 2 * math.pi
        bx, by = 66 * math.cos(ang), 30 * math.sin(ang)
        w = math.sin(t * 14 + i * 0.6) * 0.35
        ctx.move_to(bx, by)
        ctx.line_to(bx * 1.18 + w * 10, by * 1.38 + w * 6)
        ctx.stroke()
    _body(ctx, lambda: (ctx.new_path(), ctx.save(), ctx.scale(1, 0.45),
                        ctx.arc(0, 0, 66, 0, 2 * math.pi), ctx.restore()), color, a)
    stud_top(ctx, -20, 0, 9, color, a)
    stud_top(ctx, 20, 0, 9, color, a)
    ctx.restore()


def euglena(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['lime']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.4), a))
    ctx.set_line_width(3.5)
    ctx.move_to(56, -4)
    for i in range(28):
        ctx.line_to(56 + i * 3, -4 + math.sin(i * 0.5 + t * 11) * 10)
    ctx.stroke()

    def p():
        ctx.new_path()
        ctx.move_to(-62, 0)
        ctx.curve_to(-40, -34, 40, -36, 60, -4)
        ctx.curve_to(40, 30, -40, 30, -62, 0)
        ctx.close_path()
    _body(ctx, p, color, a)
    for xx in (-30, -6, 18):
        stud_top(ctx, xx, 0, 8, C['green'], a)
    set_c(ctx, alpha(C['red'], a))
    ctx.arc(44, -8, 6, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def diatom(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['tan']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(t * 0.2)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 0, 55, 0, 2 * math.pi)), color, a)
    set_c(ctx, alpha(shade(color, 0.6), a))
    ctx.set_line_width(2)
    for i in range(16):
        ang = i / 16 * 2 * math.pi
        ctx.move_to(14 * math.cos(ang), 14 * math.sin(ang))
        ctx.line_to(52 * math.cos(ang), 52 * math.sin(ang))
        ctx.stroke()
    for rr in (30, 44):
        for i in range(12):
            ang = i / 12 * 2 * math.pi + rr
            ctx.arc(rr * math.cos(ang), rr * math.sin(ang), 2.5, 0, 2 * math.pi)
            ctx.fill()
    stud_top(ctx, 0, 0, 12, color, a)
    ctx.restore()


def dino(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['red']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(math.sin(t * 3) * 0.3)

    def p():
        ctx.new_path()
        ctx.move_to(0, -62)
        ctx.line_to(30, -20)
        ctx.line_to(44, 10)
        ctx.line_to(20, 48)
        ctx.line_to(8, 70)
        ctx.line_to(-6, 46)
        ctx.line_to(-40, 20)
        ctx.line_to(-34, -18)
        ctx.close_path()
    _body(ctx, p, color, a)
    set_c(ctx, alpha(shade(color, 0.45), a))
    ctx.set_line_width(5)
    ctx.move_to(-38, 2)
    ctx.curve_to(-10, 14, 20, 12, 44, 0)
    ctx.stroke()
    stud_top(ctx, -4, -22, 8, color, a)
    stud_top(ctx, 8, 28, 7, color, a)
    ctx.restore()


def plasmodium(ctx, x, y, s, t, a=1.0, color=None):
    """Red blood cell with ring-stage parasite."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 0, 54, 0, 2 * math.pi)), C['red'], a)
    set_c(ctx, alpha(shade(C['red'], 0.75), a))
    ctx.arc(0, 0, 30, 0, 2 * math.pi)
    ctx.fill()
    set_c(ctx, alpha(C['purple'], a))
    ctx.set_line_width(7)
    ctx.arc(12, -8, 16, 0, 2 * math.pi)
    ctx.stroke()
    stud_top(ctx, 24, -18, 7, C['purple'], a)
    ctx.restore()


def trypanosome(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['violet']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    pts = [(-70 + i * 7, math.sin(i * 0.45 + t * 9) * 16) for i in range(21)]
    ctx.new_path()
    for i, (px, py) in enumerate(pts):
        w = 14 * math.sin(math.pi * i / 20)
        ctx.line_to(px, py - w)
    for i, (px, py) in reversed(list(enumerate(pts))):
        w = 14 * math.sin(math.pi * i / 20)
        ctx.line_to(px, py + w)
    ctx.close_path()
    set_c(ctx, alpha(color, a))
    ctx.fill_preserve()
    set_c(ctx, alpha(shade(color, 0.45), a))
    ctx.set_line_width(3)
    ctx.stroke()
    set_c(ctx, alpha(C['white'], a))
    ctx.set_line_width(2)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.line_to(pts[-1][0] + 20, pts[-1][1])
    ctx.stroke()
    stud_top(ctx, pts[8][0], pts[8][1], 7, color, a)
    ctx.restore()


def seaweed(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['brown']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k, off in enumerate((-30, 0, 30)):
        for i in range(6):
            yy = 50 - i * 20
            xx = off + math.sin(t * 2 + i * 0.6 + k) * (i * 2.5)
            brick(ctx, xx - 12, yy - 10, 24, 20, color if (i + k) % 2 else shade(color, 1.2),
                  studs=False, radius=6, a=a)
    ctx.restore()


def green_alga(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['green']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.4), a))
    ctx.set_line_width(3)
    for sx in (-1, 1):
        ctx.move_to(sx * 8, -40)
        ctx.curve_to(sx * 20, -70 + math.sin(t * 9) * 8, sx * 40, -60, sx * 50,
                     -85 + math.sin(t * 9 + 1) * 10)
        ctx.stroke()
    _body(ctx, lambda: (ctx.new_path(), ctx.save(), ctx.scale(0.8, 1),
                        ctx.arc(0, 0, 45, 0, 2 * math.pi), ctx.restore()), color, a)
    stud_top(ctx, 0, 6, 12, color, a)
    set_c(ctx, alpha(C['red'], a))
    ctx.arc(-16, -18, 5, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def slime_mold(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['yellow']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.85), a))
    ctx.set_line_width(10)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(7):
        ang = i / 7 * 2 * math.pi + 0.3
        ln = 50 + 12 * math.sin(t * 1.5 + i)
        ctx.move_to(0, 0)
        ctx.curve_to(ln * 0.4 * math.cos(ang + 0.4), ln * 0.4 * math.sin(ang + 0.4),
                     ln * 0.7 * math.cos(ang - 0.3), ln * 0.7 * math.sin(ang - 0.3),
                     ln * math.cos(ang), ln * math.sin(ang))
        ctx.stroke()
        stud_top(ctx, ln * math.cos(ang), ln * math.sin(ang), 8, color, a)
    stud_top(ctx, 0, 0, 16, color, a)
    ctx.restore()


def choano(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['azure']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.45), a))
    ctx.set_line_width(3)
    ctx.move_to(0, -20)
    for i in range(25):
        ctx.line_to(math.sin(i * 0.6 + t * 12) * 8, -20 - i * 3.6)
    ctx.stroke()
    ctx.set_line_width(2.5)
    for i in range(9):
        xx = -26 + i * 6.5
        ctx.move_to(xx * 0.6, -18)
        ctx.line_to(xx, -70)
        ctx.stroke()
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 8, 30, 0, 2 * math.pi)), color, a)
    stud_top(ctx, 0, 8, 10, color, a)
    ctx.restore()


def mitochondrion(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['orange']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), rrect(ctx, -64, -32, 128, 64, 32)), color, a)
    set_c(ctx, alpha(shade(color, 0.55), a))
    ctx.set_line_width(4)
    ctx.move_to(-50, 0)
    for i in range(8):
        xx = -44 + i * 12
        ctx.line_to(xx, -18 if i % 2 == 0 else 18)
    ctx.stroke()
    ctx.restore()


def chloroplast(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['green']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), ctx.save(), ctx.scale(1, 0.55),
                        ctx.arc(0, 0, 64, 0, 2 * math.pi), ctx.restore()), color, a)
    for gx in (-32, 0, 32):
        for k in range(3):
            plate_top(ctx, gx - 11, -14 + k * 9, 22, 8, C['lime'], studs=False, radius=3,
                      a=a, shadow=False)
    ctx.restore()


def pill(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-0.5)
    set_c(ctx, (0, 0, 0, 0.25 * a))
    rrect(ctx, -56, -20, 116, 46, 23)
    ctx.fill()
    _body(ctx, lambda: (ctx.new_path(), rrect(ctx, -60, -24, 60, 48, 24)), C['red'], a)
    _body(ctx, lambda: (ctx.new_path(), rrect(ctx, 0, -24, 60, 48, 24)), C['white'], a)
    ctx.restore()


def shield(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['blue']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        ctx.move_to(0, -56)
        ctx.line_to(46, -40)
        ctx.curve_to(46, 10, 30, 40, 0, 58)
        ctx.curve_to(-30, 40, -46, 10, -46, -40)
        ctx.close_path()
    _body(ctx, p, color, a)
    stud_top(ctx, 0, -6, 14, color, a)
    ctx.restore()


def flame(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    f = math.sin(t * 12) * 4

    def outer():
        ctx.new_path()
        ctx.move_to(0, -60 - f)
        ctx.curve_to(40, -20, 44, 30, 0, 50)
        ctx.curve_to(-44, 30, -40, -20, 0, -60 - f)
        ctx.close_path()
    _body(ctx, outer, C['orange'], a)

    def inner():
        ctx.new_path()
        ctx.move_to(0, -20 + f)
        ctx.curve_to(20, 0, 22, 30, 0, 40)
        ctx.curve_to(-22, 30, -20, 0, 0, -20 + f)
        ctx.close_path()
    _body(ctx, inner, C['yellow'], a, lw=2)
    ctx.restore()


def snowflake(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['sky']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(t * 0.4)
    for i in range(6):
        ang = i * math.pi / 3
        for k in range(1, 4):
            stud_top(ctx, k * 17 * math.cos(ang), k * 17 * math.sin(ang), 9, color, a)
    stud_top(ctx, 0, 0, 11, C['white'], a)
    ctx.restore()


def salt(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for (dx, dy, k) in ((-24, 14, 1.0), (22, 10, 0.8), (0, -22, 0.9)):
        brick(ctx, dx - 24 * k, dy - 24 * k, 48 * k, 48 * k, C['white'], studs=True, stud_w=14,
              a=a, radius=4)
    ctx.restore()


def acid(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['lime']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        ctx.move_to(0, -58)
        ctx.curve_to(30, -14, 44, 10, 40, 24)
        ctx.arc(0, 22, 40, 0, math.pi)
        ctx.curve_to(-44, 10, -30, -14, 0, -58)
        ctx.close_path()
    _body(ctx, p, color, a)
    text(ctx, 'pH', 0, 0, 32, C['black'], heavy=True, a=a, shadow=False)
    ctx.restore()


def bubbles(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['sky']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for i, (bx, r) in enumerate(((-26, 16), (10, 22), (32, 12), (-6, 10))):
        by = 40 - ((t * 40 + i * 30) % 100)
        stud_top(ctx, bx, by, r, color, a * 0.9)
    text(ctx, 'CH4', 0, 44, 26, C['white'], heavy=True, a=a)
    ctx.restore()


def microscope(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['dgray']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -50, 40, 100, 22, color, studs=True, stud_w=16, a=a, radius=4)
    brick(ctx, 10, -50, 22, 90, color, studs=False, a=a, radius=4)
    ctx.save()
    ctx.rotate(-0.45)
    brick(ctx, -40, -62, 26, 70, C['lgray'], studs=False, a=a, radius=5)
    ctx.restore()
    brick(ctx, -34, 14, 56, 10, C['black'], studs=False, a=a, radius=2)
    ctx.restore()


def cup(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        ctx.move_to(-40, -40)
        ctx.line_to(40, -40)
        ctx.line_to(30, 50)
        ctx.line_to(-30, 50)
        ctx.close_path()
    _body(ctx, p, C['white'], a)
    brick(ctx, -46, -52, 92, 16, C['pink'], studs=False, a=a, radius=4)
    text(ctx, 'YOGURT', 0, -4, 16, C['red'], heavy=True, a=a, shadow=False)
    ctx.restore()


def syringe(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-0.7)
    brick(ctx, -50, -16, 80, 32, C['sky'], studs=False, a=a, radius=6)
    brick(ctx, 30, -4, 34, 8, C['lgray'], studs=False, a=a, radius=2)
    brick(ctx, -70, -10, 22, 20, C['dgray'], studs=False, a=a, radius=3)
    brick(ctx, -86, -22, 14, 44, C['dgray'], studs=False, a=a, radius=3)
    ctx.restore()


def factory(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['lgray']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -60, -10, 120, 60, color, stud_w=18, a=a)
    brick(ctx, 24, -60, 22, 50, C['red'], studs=False, a=a, radius=3)
    for i in range(3):
        stud_top(ctx, 36 + i * 8, -72 - ((t * 30 + i * 18) % 50), 10 + i * 2, C['white'], a * 0.8)
    for i in range(3):
        brick(ctx, -48 + i * 30, 8, 20, 18, C['yellow'], studs=False, a=a, radius=2)
    ctx.restore()


def plant(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['green']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -30, 20, 60, 40, C['brown'], stud_w=16, a=a, radius=5)
    set_c(ctx, alpha(shade(color, 0.6), a))
    ctx.set_line_width(6)
    ctx.move_to(0, 20)
    ctx.line_to(0, -40)
    ctx.stroke()
    for (lx, ly, r) in ((-22, -20, -0.6), (22, -34, 0.6), (0, -52, 0)):
        ctx.save()
        ctx.translate(lx, ly)
        ctx.rotate(r + math.sin(t * 2) * 0.1)
        _body(ctx, lambda: (ctx.new_path(), ctx.save(), ctx.scale(1, 0.55),
                            ctx.arc(0, 0, 22, 0, 2 * math.pi), ctx.restore()), color, a, lw=3)
        ctx.restore()
    ctx.restore()


def gut(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['pink']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(shade(color, 0.6), a))
    ctx.set_line_width(26)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-46, -40)
    ctx.curve_to(40, -50, 50, -10, -10, -6)
    ctx.curve_to(-60, 0, -50, 40, 10, 36)
    ctx.curve_to(50, 32, 50, 10, 46, 50)
    ctx.stroke()
    set_c(ctx, alpha(color, a))
    ctx.set_line_width(18)
    ctx.move_to(-46, -40)
    ctx.curve_to(40, -50, 50, -10, -10, -6)
    ctx.curve_to(-60, 0, -50, 40, 10, 36)
    ctx.curve_to(50, 32, 50, 10, 46, 50)
    ctx.stroke()
    ctx.restore()


def globe(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 0, 52, 0, 2 * math.pi)), C['blue'], a)
    ctx.save()
    ctx.arc(0, 0, 50, 0, 2 * math.pi)
    ctx.clip()
    for (gx, gy, w, h) in ((-40, -30, 40, 24), (10, -10, 46, 30), (-30, 20, 30, 22)):
        off = (t * 12) % 120
        brick(ctx, gx + off - 60, gy, w, h, C['green'], studs=False, a=a, radius=6)
    ctx.restore()
    ctx.restore()


def coral(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['pink']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    set_c(ctx, alpha(color, a))
    ctx.set_line_width(14)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x1, y1, x2, y2) in ((0, 55, 0, 0), (0, 10, -34, -30), (0, 0, 30, -40), (-34, -30, -40, -55),
                             (30, -40, 44, -58), (0, 0, 4, -55)):
        ctx.move_to(x1, y1)
        ctx.line_to(x2, y2)
        ctx.stroke()
    for (px, py) in ((-40, -55), (44, -58), (4, -55)):
        stud_top(ctx, px, py, 9, C['yellow'], a)
    ctx.restore()


def mosquito(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    wing = math.sin(t * 40) * 0.4
    for sx in (-1, 1):
        ctx.save()
        ctx.rotate(sx * (0.5 + wing))
        set_c(ctx, alpha(C['sky'], 0.6 * a))
        ctx.save()
        ctx.scale(1, 0.35)
        ctx.arc(sx * 0, -70, 36, 0, 2 * math.pi)
        ctx.restore()
        ctx.fill()
        ctx.restore()
    set_c(ctx, alpha(C['black'], a))
    ctx.set_line_width(3)
    for i in range(3):
        for sx in (-1, 1):
            ctx.move_to(0, -6 + i * 10)
            ctx.line_to(sx * 50, 20 + i * 16)
            ctx.stroke()
    _body(ctx, lambda: (ctx.new_path(), rrect(ctx, -10, -30, 20, 70, 10)), C['dgray'], a, lw=3)
    stud_top(ctx, 0, -38, 12, C['dgray'], a)
    ctx.move_to(0, -48)
    ctx.line_to(0, -84)
    ctx.stroke()
    ctx.restore()


def skull(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -46, -50, 92, 70, C['white'], stud_w=22, a=a, radius=18)
    brick(ctx, -28, 16, 56, 30, C['white'], studs=False, a=a, radius=6)
    set_c(ctx, alpha(C['black'], a))
    ctx.arc(-18, -14, 12, 0, 2 * math.pi)
    ctx.arc(18, -14, 12, 0, 2 * math.pi)
    ctx.fill()
    for i in range(3):
        ctx.rectangle(-16 + i * 13, 24, 5, 18)
        ctx.fill()
    ctx.restore()


def question(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['yellow']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -50, -50, 100, 100, color, stud_w=28, a=a, radius=12)
    text(ctx, '?', 0, -46, 84, C['black'], heavy=True, a=a, shadow=False)
    ctx.restore()


def bolt(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['yellow']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        for (px, py) in ((10, -60), (-34, 6), (-4, 6), (-14, 60), (34, -10), (4, -10)):
            ctx.line_to(px, py)
        ctx.close_path()
    _body(ctx, p, color, a)
    ctx.restore()


def eukcell(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['tan']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), ctx.save(), ctx.scale(1, 0.8),
                        ctx.arc(0, 0, 62, 0, 2 * math.pi), ctx.restore()), color, a)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(-10, -4, 20, 0, 2 * math.pi)), C['purple'], a,
          lw=3)
    mitochondrion(ctx, 28, 22, 0.25, t, a)
    stud_top(ctx, 30, -22, 6, color, a)
    ctx.restore()


def thermometer(ctx, x, y, s, t, a=1.0, color=None, level=0.7):
    color = color or C['red']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -14, -60, 28, 100, C['white'], studs=False, a=a, radius=14)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 44, 22, 0, 2 * math.pi)), color, a)
    h = 90 * level
    brick(ctx, -7, 40 - h, 14, h, color, studs=False, a=a, radius=7, outline=False)
    ctx.restore()


def magnifier(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.save()
    ctx.translate(26, 26)
    ctx.rotate(-0.78)
    brick(ctx, -12, 0, 24, 54, C['brown'], studs=False, a=a, radius=6)
    ctx.restore()
    set_c(ctx, alpha(C['sky'], 0.45 * a))
    ctx.arc(-10, -10, 38, 0, 2 * math.pi)
    ctx.fill()
    set_c(ctx, alpha(C['dgray'], a))
    ctx.set_line_width(10)
    ctx.arc(-10, -10, 38, 0, 2 * math.pi)
    ctx.stroke()
    ctx.restore()


def fish(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['orange']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)

    def p():
        ctx.new_path()
        ctx.move_to(-50, 0)
        ctx.curve_to(-20, -40, 30, -34, 50, 0)
        ctx.curve_to(30, 34, -20, 40, -50, 0)
        ctx.close_path()
    _body(ctx, p, color, a)

    def tl():
        ctx.new_path()
        ctx.move_to(-46, 0)
        ctx.line_to(-80, -26 + math.sin(t * 8) * 6)
        ctx.line_to(-80, 26 + math.sin(t * 8) * 6)
        ctx.close_path()
    _body(ctx, tl, color, a)
    set_c(ctx, alpha(C['black'], a))
    ctx.arc(28, -6, 5, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def potato(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), ctx.save(), ctx.scale(1, 0.7),
                        ctx.arc(0, 0, 56, 0, 2 * math.pi), ctx.restore()), C['tan'], a)
    for (px, py) in ((-24, -10), (10, 12), (26, -14), (-6, -24)):
        set_c(ctx, alpha(C['black'], 0.8 * a))
        ctx.arc(px, py, 7, 0, 2 * math.pi)
        ctx.fill()
    ctx.restore()


def grapes(ctx, x, y, s, t, a=1.0, color=None):
    color = color or C['purple']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    k = 0
    for row, n in enumerate((4, 3, 2, 1)):
        for i in range(n):
            stud_top(ctx, -n * 14 + 14 + i * 28, -30 + row * 24, 15, color, a)
            k += 1
    plant(ctx, 0, -56, 0.0001, t, a)
    set_c(ctx, alpha(C['green'], a))
    ctx.set_line_width(5)
    ctx.move_to(0, -44)
    ctx.line_to(6, -62)
    ctx.stroke()
    ctx.restore()


def sushi(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 0, 46, 0, 2 * math.pi)), C['black'], a)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 0, 36, 0, 2 * math.pi)), C['white'], a, lw=2)
    _body(ctx, lambda: (ctx.new_path(), ctx.arc(0, 0, 14, 0, 2 * math.pi)), C['orange'], a, lw=2)
    ctx.restore()


def fuel(ctx, x, y, s, t, a=1.0, color=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    brick(ctx, -36, -40, 72, 90, C['green'], stud_w=20, a=a, radius=10)
    brick(ctx, 8, -58, 22, 20, C['dgray'], studs=False, a=a, radius=4)
    text(ctx, 'BIO', 0, -20, 26, C['white'], heavy=True, a=a, shadow=False)
    ctx.restore()
