"""Brick-style 2D animation engine (cairo).

Everything is drawn in a 1920x1080 design space. Scenes are timed by
narration "beats": each beat is one chunk of voice-over, and visuals key
off beat start times so picture and voice stay in sync.
"""
import math
import random
import cairo

W, H = 1920, 1080
FPS = 30

# ---------------------------------------------------------------- colours
def hexc(h, a=1.0):
    h = h.lstrip('#')
    return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

C = {
    'red': hexc('#D0241B'), 'blue': hexc('#1565C8'), 'yellow': hexc('#F6C93B'),
    'green': hexc('#2E8B47'), 'lime': hexc('#A6D930'), 'orange': hexc('#FA8A1A'),
    'white': hexc('#F5F5F2'), 'black': hexc('#1C2630'), 'tan': hexc('#E2CC9C'),
    'dgray': hexc('#5E6366'), 'lgray': hexc('#A9AEB2'), 'azure': hexc('#38B2C8'),
    'pink': hexc('#E47AAE'), 'purple': hexc('#7A2D9A'), 'dred': hexc('#7C1515'),
    'teal': hexc('#108A84'), 'navy': hexc('#173A6B'), 'brown': hexc('#7A4B26'),
    'sand': hexc('#C9B27C'), 'cream': hexc('#FFF4D6'), 'magenta': hexc('#B0307A'),
    'sky': hexc('#8FD0F5'), 'violet': hexc('#6650C8'), 'olive': hexc('#7C8A2A'),
}


def shade(c, f):
    """f<1 darker, f>1 lighter."""
    r, g, b, a = c
    if f < 1:
        return (r * f, g * f, b * f, a)
    k = f - 1
    return (r + (1 - r) * k, g + (1 - g) * k, b + (1 - b) * k, a)


def alpha(c, a):
    return (c[0], c[1], c[2], c[3] * a)


def lerp(a, b, t):
    return a + (b - a) * t


def clamp(x, lo=0.0, hi=1.0):
    return lo if x < lo else hi if x > hi else x


# ---------------------------------------------------------------- easing
def ease_out_cubic(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out_back(t, s=1.70158):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1


def ease_out_bounce(t):
    t = clamp(t)
    n1, d1 = 7.5625, 2.75
    if t < 1 / d1:
        return n1 * t * t
    if t < 2 / d1:
        t -= 1.5 / d1
        return n1 * t * t + 0.75
    if t < 2.5 / d1:
        t -= 2.25 / d1
        return n1 * t * t + 0.9375
    t -= 2.625 / d1
    return n1 * t * t + 0.984375


def prog(t, t0, dur):
    if dur <= 0:
        return 1.0 if t >= t0 else 0.0
    return clamp((t - t0) / dur)


# ---------------------------------------------------------------- shapes
def rrect(ctx, x, y, w, h, r):
    r = max(0, min(r, w / 2, h / 2))
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def set_c(ctx, c):
    ctx.set_source_rgba(*c)


def stud_top(ctx, cx, cy, r, color, a=1.0):
    """Top-down stud: round bump with highlight."""
    set_c(ctx, alpha(shade(color, 0.55), 0.55 * a))
    ctx.arc(cx + r * 0.18, cy + r * 0.22, r * 1.02, 0, 2 * math.pi)
    ctx.fill()
    g = cairo.RadialGradient(cx - r * 0.35, cy - r * 0.4, r * 0.1, cx, cy, r)
    g.add_color_stop_rgba(0, *alpha(shade(color, 1.35), a))
    g.add_color_stop_rgba(0.6, *alpha(color, a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 0.78), a))
    ctx.set_source(g)
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.fill()
    set_c(ctx, alpha(shade(color, 0.6), 0.6 * a))
    ctx.set_line_width(max(1.0, r * 0.08))
    ctx.arc(cx, cy, r, 0, 2 * math.pi)
    ctx.stroke()


def _stud_cyl(ctx, cx, cy, rx, hgt, color, a):
    """3D stud (cylinder) standing on a top face; (cx, cy) = base centre."""
    ry = rx * 0.42
    g = cairo.LinearGradient(cx - rx, 0, cx + rx, 0)
    g.add_color_stop_rgba(0, *alpha(shade(color, 0.78), a))
    g.add_color_stop_rgba(0.38, *alpha(shade(color, 1.22), a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 0.62), a))
    ctx.set_source(g)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(1, ry / rx)
    ctx.arc(0, 0, rx, 0, math.pi)
    ctx.restore()
    ctx.line_to(cx - rx, cy - hgt)
    ctx.line_to(cx + rx, cy - hgt)
    ctx.close_path()
    ctx.fill()
    ctx.save()
    ctx.translate(cx, cy - hgt)
    ctx.scale(1, ry / rx)
    ctx.arc(0, 0, rx, 0, 2 * math.pi)
    ctx.restore()
    set_c(ctx, alpha(shade(color, 1.28), a))
    ctx.fill_preserve()
    set_c(ctx, alpha(shade(color, 0.55), 0.7 * a))
    ctx.set_line_width(1.2)
    ctx.stroke()
    set_c(ctx, alpha(shade(color, 1.7), 0.55 * a))
    ctx.save()
    ctx.translate(cx - rx * 0.3, cy - hgt - ry * 0.15)
    ctx.scale(1, 0.35)
    ctx.arc(0, 0, rx * 0.35, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()


def brick(ctx, x, y, w, h, color, studs=True, stud_w=None, a=1.0, radius=6,
          outline=True, top_studs_side=True, depth=None):
    """3D-look brick: front face + top face + right side + cylinder studs on top."""
    sw = stud_w or max(18.0, min(h * 0.8, 46.0))
    d = depth if depth is not None else max(5.0, min(h * 0.3, sw * 0.6, 22.0))
    dx, dy = d * 0.6, d * 0.95
    n = max(1, int(round(w / (sw * 1.6)))) if studs else 0
    r = min(radius, 8)
    # shadow
    set_c(ctx, (0, 0, 0, 0.24 * a))
    rrect(ctx, x + 6, y + 8, w + dx * 0.5, h, r)
    ctx.fill()
    # right side face
    ctx.move_to(x + w - 1, y + 1)
    ctx.line_to(x + w + dx, y - dy)
    ctx.line_to(x + w + dx, y + h - dy - r * 0.5)
    ctx.line_to(x + w - 1, y + h - 1)
    ctx.close_path()
    set_c(ctx, alpha(shade(color, 0.66), a))
    ctx.fill()
    # top face
    ctx.move_to(x + 1, y + 1)
    ctx.line_to(x + dx, y - dy)
    ctx.line_to(x + w + dx, y - dy)
    ctx.line_to(x + w - 1, y + 1)
    ctx.close_path()
    g = cairo.LinearGradient(0, y - dy, 0, y)
    g.add_color_stop_rgba(0, *alpha(shade(color, 1.3), a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 1.12), a))
    ctx.set_source(g)
    ctx.fill_preserve()
    if outline:
        set_c(ctx, alpha(shade(color, 0.55), 0.8 * a))
        ctx.set_line_width(1.4)
        ctx.stroke()
    else:
        ctx.new_path()
    # studs on the top face
    if studs and top_studs_side:
        pitch = w / n
        rx = min(sw * 0.42, pitch * 0.36)
        hgt = max(3.0, rx * 0.55)
        for i in range(n):
            _stud_cyl(ctx, x + pitch * (i + 0.5) + dx * 0.5, y - dy * 0.5 + rx * 0.12, rx, hgt,
                      color, a)
    # front face
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, *alpha(shade(color, 1.08), a))
    g.add_color_stop_rgba(0.15, *alpha(color, a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 0.82), a))
    ctx.set_source(g)
    rrect(ctx, x, y, w, h, r)
    ctx.fill()
    set_c(ctx, alpha(shade(color, 1.45), 0.4 * a))
    rrect(ctx, x + 4, y + 3, w - 8, max(2, h * 0.06), 2)
    ctx.fill()
    if outline:
        set_c(ctx, alpha(shade(color, 0.5), a))
        ctx.set_line_width(2)
        rrect(ctx, x, y, w, h, r)
        ctx.stroke()


def plate_top(ctx, x, y, w, h, color, studs=True, stud_r=None, a=1.0, radius=10,
              pitch=None, inset_studs=True, shadow=True):
    """Top-down plate (like a baseplate piece) with grid of studs."""
    if shadow:
        set_c(ctx, (0, 0, 0, 0.25 * a))
        rrect(ctx, x + 6, y + 9, w, h, radius)
        ctx.fill()
    g = cairo.LinearGradient(x, y, x + w * 0.3, y + h)
    g.add_color_stop_rgba(0, *alpha(shade(color, 1.12), a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 0.9), a))
    ctx.set_source(g)
    rrect(ctx, x, y, w, h, radius)
    ctx.fill()
    set_c(ctx, alpha(shade(color, 0.55), a))
    ctx.set_line_width(2.5)
    rrect(ctx, x, y, w, h, radius)
    ctx.stroke()
    if studs:
        p = pitch or 40
        r = stud_r or p * 0.3
        nx, ny = max(1, int(w // p)), max(1, int(h // p))
        ox = x + (w - nx * p) / 2 + p / 2
        oy = y + (h - ny * p) / 2 + p / 2
        for i in range(nx):
            for j in range(ny):
                stud_top(ctx, ox + i * p, oy + j * p, r, color, a)


def tile(ctx, x, y, w, h, color, a=1.0, radius=14, border_studs=True, pitch=34):
    """Smooth tile with a stud strip on top edge -> place for text."""
    set_c(ctx, (0, 0, 0, 0.28 * a))
    rrect(ctx, x + 7, y + 10, w, h, radius)
    ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, *alpha(shade(color, 1.1), a))
    g.add_color_stop_rgba(1, *alpha(shade(color, 0.9), a))
    ctx.set_source(g)
    rrect(ctx, x, y, w, h, radius)
    ctx.fill()
    set_c(ctx, alpha(shade(color, 1.4), 0.5 * a))
    rrect(ctx, x + 6, y + 5, w - 12, 5, 2)
    ctx.fill()
    set_c(ctx, alpha(shade(color, 0.55), a))
    ctx.set_line_width(2.5)
    rrect(ctx, x, y, w, h, radius)
    ctx.stroke()
    if border_studs and w > pitch * 2:
        n = int((w - 20) // pitch)
        ox = x + (w - n * pitch) / 2 + pitch / 2
        for i in range(n):
            stud_top(ctx, ox + i * pitch, y - 2, pitch * 0.26, color, a)


# ---------------------------------------------------------------- text
FONT_MAIN = 'Inter Display'
FONT_HEAVY = 'Inter Display Black'
FONT_BODY = 'Inter'


def font(ctx, size, heavy=False, bold=True, family=None):
    fam = family or (FONT_HEAVY if heavy else (FONT_MAIN if bold else FONT_BODY))
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if (bold and not heavy) else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s):
    return ctx.text_extents(s).x_advance


def wrap(ctx, s, max_w):
    lines = []
    for para in s.split('\n'):
        words = para.split(' ')
        cur = ''
        for w_ in words:
            trial = (cur + ' ' + w_).strip()
            if text_w(ctx, trial) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w_
        lines.append(cur)
    return lines


class TextOverflow(Exception):
    pass


OVERFLOW_LOG = []


def text(ctx, s, x, y, size, color=None, heavy=False, bold=True, align='center',
         max_w=None, line_h=1.18, outline=None, outline_w=0, shadow=True, a=1.0,
         valign='top', family=None, max_h=None, fit=True):
    """Draw (possibly wrapped) text. Returns total height. Auto-shrinks to fit."""
    color = color or C['black']
    font(ctx, size, heavy, bold, family)
    lines = wrap(ctx, s, max_w) if max_w else s.split('\n')
    total = len(lines) * size * line_h
    if fit and max_h and total > max_h and size > 14:
        return text(ctx, s, x, y, size * 0.92, color, heavy, bold, align, max_w, line_h,
                    outline, outline_w, shadow, a, valign, family, max_h, fit)
    if max_w:
        for ln in lines:
            if text_w(ctx, ln) > max_w * 1.02:
                if fit and size > 14:
                    return text(ctx, s, x, y, size * 0.92, color, heavy, bold, align, max_w,
                                line_h, outline, outline_w, shadow, a, valign, family, max_h, fit)
                OVERFLOW_LOG.append(s)
    if max_h and total > max_h * 1.02:
        OVERFLOW_LOG.append(s)
    if valign == 'middle':
        y = y - total / 2
    asc = ctx.font_extents()[0]
    for i, ln in enumerate(lines):
        tw = text_w(ctx, ln)
        lx = x - tw / 2 if align == 'center' else (x - tw if align == 'right' else x)
        ly = y + i * size * line_h + asc * 0.95
        if shadow:
            set_c(ctx, (0, 0, 0, 0.35 * a))
            ctx.move_to(lx + size * 0.05, ly + size * 0.07)
            ctx.show_text(ln)
        if outline:
            ctx.move_to(lx, ly)
            ctx.text_path(ln)
            set_c(ctx, alpha(outline, a))
            ctx.set_line_width(outline_w or size * 0.14)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
        set_c(ctx, alpha(color, a))
        ctx.move_to(lx, ly)
        ctx.show_text(ln)
    return total


def rich_bullet(ctx, s, x, y, size, color, max_w, a=1.0, hl=None):
    """Text where **word** segments are highlighted. Single paragraph, wraps."""
    hl = hl or C['red']
    font(ctx, size, False, True)
    tokens = []   # (word, bold, glued_to_previous)
    bold = False
    prev = ' '
    for part in s.split('**'):
        words = part.split(' ')
        for k, w_ in enumerate(words):
            if w_:
                glued = bool(k == 0 and tokens and not part.startswith(' ')
                             and not prev.endswith(' '))
                tokens.append((w_, bold, glued))
        if part:
            prev = part
        bold = not bold
    lines, cur, cw = [], [], 0
    sp = text_w(ctx, ' ')
    for tok, b, gl in tokens:
        font(ctx, size, b, True)
        tw = text_w(ctx, tok)
        if cur and not gl and cw + sp + tw > max_w:
            lines.append(cur)
            cur, cw = [], 0
        cur.append((tok, b, tw, gl))
        cw += (sp if (len(cur) > 1 and not gl) else 0) + tw
    if cur:
        lines.append(cur)
    asc = size * 0.95
    for i, ln in enumerate(lines):
        lx = x
        ly = y + i * size * 1.2 + asc
        for j, (tok, b, tw, gl) in enumerate(ln):
            if gl and j > 0:
                lx -= sp
            font(ctx, size, b, True)
            set_c(ctx, (0, 0, 0, 0.25 * a))
            ctx.move_to(lx + 2, ly + 3)
            ctx.show_text(tok)
            set_c(ctx, alpha(hl if b else color, a))
            ctx.move_to(lx, ly)
            ctx.show_text(tok)
            lx += tw + sp
    return len(lines) * size * 1.2


def measure_rich(ctx, s, size, max_w):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
    c2 = cairo.Context(surf)
    return rich_bullet(c2, s, 0, 0, size, C['black'], max_w, a=0.0)


# ---------------------------------------------------------------- arrows / misc
def arrow(ctx, x1, y1, x2, y2, color, w=8, head=26, a=1.0, p=1.0, dash=None):
    if p <= 0:
        return
    x2p, y2p = lerp(x1, x2, p), lerp(y1, y2, p)
    ang = math.atan2(y2p - y1, x2p - x1)
    set_c(ctx, alpha(color, a))
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash:
        ctx.set_dash(dash)
    ctx.move_to(x1, y1)
    ctx.line_to(x2p - math.cos(ang) * head * 0.6, y2p - math.sin(ang) * head * 0.6)
    ctx.stroke()
    ctx.set_dash([])
    ctx.move_to(x2p, y2p)
    ctx.line_to(x2p - math.cos(ang - 0.45) * head, y2p - math.sin(ang - 0.45) * head)
    ctx.line_to(x2p - math.cos(ang + 0.45) * head, y2p - math.sin(ang + 0.45) * head)
    ctx.close_path()
    ctx.fill()


def curved_arrow(ctx, pts, color, w=7, head=24, a=1.0, p=1.0):
    """Polyline arrow through pts with progress p (0..1)."""
    if p <= 0 or len(pts) < 2:
        return
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = sum(segs) * p
    set_c(ctx, alpha(color, a))
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    acc = 0
    last = pts[0]
    prev = pts[0]
    for i, s in enumerate(segs):
        if acc + s >= L:
            f = (L - acc) / s if s else 0
            last = (lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f))
            prev = pts[i]
            ctx.line_to(*last)
            break
        acc += s
        ctx.line_to(*pts[i + 1])
        prev, last = pts[i], pts[i + 1]
    ctx.stroke()
    ang = math.atan2(last[1] - prev[1], last[0] - prev[0])
    ctx.move_to(last[0] + math.cos(ang) * head * 0.3, last[1] + math.sin(ang) * head * 0.3)
    ctx.line_to(last[0] - math.cos(ang - 0.5) * head, last[1] - math.sin(ang - 0.5) * head)
    ctx.line_to(last[0] - math.cos(ang + 0.5) * head, last[1] - math.sin(ang + 0.5) * head)
    ctx.close_path()
    ctx.fill()


def arc_pts(cx, cy, r, a0, a1, n=40):
    return [(cx + r * math.cos(lerp(a0, a1, i / n)), cy + r * math.sin(lerp(a0, a1, i / n)))
            for i in range(n + 1)]


def star(ctx, cx, cy, r, color, n=5, a=1.0, rot=0):
    ctx.new_path()
    for i in range(n * 2):
        rr = r if i % 2 == 0 else r * 0.45
        ang = rot - math.pi / 2 + i * math.pi / n
        ctx.line_to(cx + rr * math.cos(ang), cy + rr * math.sin(ang))
    ctx.close_path()
    set_c(ctx, alpha(color, a))
    ctx.fill_preserve()
    set_c(ctx, alpha(shade(color, 0.55), a))
    ctx.set_line_width(3)
    ctx.stroke()


def burst(ctx, cx, cy, r, color, n=14, a=1.0, rot=0):
    ctx.new_path()
    for i in range(n * 2):
        rr = r if i % 2 == 0 else r * 0.72
        ang = rot + i * math.pi / n
        ctx.line_to(cx + rr * math.cos(ang), cy + rr * math.sin(ang))
    ctx.close_path()
    set_c(ctx, alpha(color, a))
    ctx.fill_preserve()
    set_c(ctx, alpha(shade(color, 0.5), a))
    ctx.set_line_width(4)
    ctx.stroke()


# ---------------------------------------------------------------- background
_BG_CACHE = {}


def make_background(theme):
    key = theme['name']
    if key in _BG_CACHE:
        return _BG_CACHE[key]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    base = theme['plate']
    set_c(ctx, base)
    ctx.paint()
    p = 48
    rnd = random.Random(7)
    for i in range(W // p + 1):
        for j in range(H // p + 1):
            col = base
            if rnd.random() < 0.035:
                col = shade(base, 1.12)
            stud_top(ctx, i * p + p / 2, j * p + p / 2, p * 0.3, col, 0.55)
    # vignette
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 1.05)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    ctx.set_source(g)
    ctx.paint()
    # soft wash so foreground pops
    set_c(ctx, alpha(theme['wash'], 0.35))
    ctx.paint()
    _BG_CACHE[key] = surf
    return surf


THEMES = {
    7: {'name': 'm7', 'plate': hexc('#1D5FA8'), 'wash': hexc('#0E2E55'), 'accent': C['yellow'],
        'chip': C['yellow'], 'title': 'MODULE 7', 'topic': 'BACTERIA'},
    8: {'name': 'm8', 'plate': hexc('#B5461E'), 'wash': hexc('#4A1608'), 'accent': C['yellow'],
        'chip': C['orange'], 'title': 'MODULE 8', 'topic': 'ARCHAEA'},
    9: {'name': 'm9', 'plate': hexc('#1E8A6B'), 'wash': hexc('#08382B'), 'accent': C['yellow'],
        'chip': C['lime'], 'title': 'MODULE 9', 'topic': 'PROTISTA'},
}


# ---------------------------------------------------------------- mascot
def mascot(ctx, x, y, s, t, talk=0.0, color=None, mood='happy', wave=0.0, look=0.0):
    """'Studs' the brick-bot guide. (x,y) = feet centre. talk 0..1 mouth open."""
    color = color or C['orange']
    bob = math.sin(t * 3.2) * 4 * s
    ctx.save()
    ctx.translate(x, y + bob)
    ctx.scale(s, s)
    # legs
    brick(ctx, -46, -60, 38, 60, C['navy'], studs=False, radius=6)
    brick(ctx, 8, -60, 38, 60, C['navy'], studs=False, radius=6)
    # body 2x2 brick
    brick(ctx, -62, -170, 124, 112, color, studs=True, stud_w=34, radius=10)
    # chest tile
    plate_top(ctx, -34, -146, 68, 50, C['white'], studs=False, radius=8, shadow=False)
    font(ctx, 26, heavy=True)
    set_c(ctx, color)
    tw = text_w(ctx, 'B')
    ctx.move_to(-tw / 2, -111)
    ctx.show_text('B')
    # arms
    arm_a = -0.5 - wave * (0.9 + 0.35 * math.sin(t * 12))
    for side in (-1, 1):
        ctx.save()
        ctx.translate(side * 66, -160)
        ctx.rotate(side * (0.25 if side < 0 else 0.25) + (arm_a if side > 0 else 0) * (1 if wave else 0))
        brick(ctx, -14, 0, 28, 74, shade(color, 0.9), studs=False, radius=8)
        stud_top(ctx, 0, 80, 15, C['yellow'])
        ctx.restore()
    # head 1x1 brick
    hx = look * 8
    brick(ctx, -52 + hx, -262, 104, 86, C['yellow'], studs=True, stud_w=36, radius=14)
    # antenna stud
    stud_top(ctx, hx, -292, 10, C['red'])
    set_c(ctx, C['black'])
    ctx.set_line_width(4)
    ctx.move_to(hx, -282)
    ctx.line_to(hx, -268)
    ctx.stroke()
    # eyes (blink)
    blink = (math.sin(t * 1.3) > 0.985)
    for ex in (-20, 20):
        if blink:
            ctx.set_line_width(5)
            ctx.move_to(ex - 9 + hx, -228)
            ctx.line_to(ex + 9 + hx, -228)
            ctx.stroke()
        else:
            set_c(ctx, C['black'])
            ctx.arc(ex + hx + look * 3, -228, 9, 0, 2 * math.pi)
            ctx.fill()
            set_c(ctx, C['white'])
            ctx.arc(ex + hx + look * 3 + 3, -231, 3, 0, 2 * math.pi)
            ctx.fill()
    # mouth
    set_c(ctx, C['black'])
    mo = clamp(talk) * 16
    if mood == 'wow':
        ctx.arc(hx, -200, 8 + mo * 0.4, 0, 2 * math.pi)
        ctx.fill()
    else:
        ctx.save()
        ctx.translate(hx, -203)
        ctx.scale(1, 0.25 + mo / 16)
        ctx.arc(0, 0, 18, 0, math.pi)
        ctx.restore()
        ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- confetti
def brick_confetti(ctx, t, t0, cx, cy, n=40, seed=3, dur=1.6, colors=None):
    if t < t0 or t > t0 + dur:
        return
    rnd = random.Random(seed)
    k = (t - t0)
    colors = colors or [C['red'], C['yellow'], C['blue'], C['green'], C['orange'], C['lime']]
    for i in range(n):
        ang = rnd.uniform(-math.pi, 0)
        sp = rnd.uniform(500, 1100)
        vx, vy = math.cos(ang) * sp, math.sin(ang) * sp
        x = cx + vx * k
        y = cy + vy * k + 1400 * k * k
        rot = rnd.uniform(-6, 6) * k
        a = clamp(1 - k / dur) * 1.0
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rot)
        brick(ctx, -14, -8, 28, 16, rnd.choice(colors), studs=True, stud_w=10, a=a, radius=3,
              outline=False)
        ctx.restore()
