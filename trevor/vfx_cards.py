"""Pattern-interrupt cards for the first 0-4 s (money graph / fill-in-the-blank slots). Writes PNGs into RES."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import RES, font


def _card(w, h):
    im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, w + 30, h + 40], 34, fill=170)
    im.putalpha(sh.filter(ImageFilter.GaussianBlur(14)))
    im = Image.composite(Image.new("RGBA", im.size, (0, 0, 0, 255)), im, sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, w + 30, h + 30], 34, fill=(18, 20, 26, 245), outline=(255, 255, 255, 255), width=6)
    return im, d


def graph(path, label="VALUE"):
    """Stock-chart style money graph: green line shooting up with an arrow head."""
    w, h = 760, 440
    im, d = _card(w, h)
    for i in range(1, 5):  # grid
        y = 30 + 70 + i * 66
        d.line([(70, y), (w - 10, y)], fill=(255, 255, 255, 40), width=2)
    pts = [(80, 430), (170, 400), (240, 415), (330, 350), (400, 372), (480, 285), (560, 300), (640, 190), (720, 120)]
    d.line(pts, fill=(22, 240, 20, 255), width=14, joint="curve")
    tip, prev = pts[-1], pts[-2]
    ang = np.arctan2(tip[1] - prev[1], tip[0] - prev[0])
    L, Wd = 52, 34
    bx, by = tip[0] - L * np.cos(ang), tip[1] - L * np.sin(ang)
    px, py = -np.sin(ang), np.cos(ang)
    d.polygon([(tip[0] + 18 * np.cos(ang), tip[1] + 18 * np.sin(ang)), (bx + Wd * px, by + Wd * py), (bx - Wd * px, by - Wd * py)],
              fill=(22, 240, 20, 255))
    f = font(54, 900)
    d.text((70, 52), "$", font=f, fill=(22, 240, 20, 255))
    d.text((110, 52), label, font=f, fill=(255, 255, 255, 255))
    im.save(path)


def slots(path, label, n=3):
    """Fill-in-the-blank card: LABEL on top, n empty slots underneath."""
    w, h = 820, 330
    im, d = _card(w, h)
    f = font(56, 900)
    tw = f.getlength(label)
    d.text((30 + (w - tw) / 2, 62), label, font=f, fill=(255, 222, 0, 255))
    gap = 36
    sw = min(190, (w - 80 - (n - 1) * gap) / n)
    x0 = 30 + (w - (n * sw + (n - 1) * gap)) / 2
    for i in range(n):
        x = x0 + i * (sw + gap)
        d.rounded_rectangle([x, 175, x + sw, 300], 18, outline=(255, 255, 255, 255), width=7)
        q = font(80, 900)
        d.text((x + sw / 2 - q.getlength("?") / 2, 190), "?", font=q, fill=(255, 255, 255, 120))
    im.save(path)


if __name__ == "__main__":
    graph(os.path.join(RES, "vfx_graph_value.png"), "WHAT'S IT WORTH?")
    slots(os.path.join(RES, "vfx_slots_read.png"), "THE COVERAGE READ")
    slots(os.path.join(RES, "vfx_slots_artist.png"), "FAVORITE ARTIST")
    slots(os.path.join(RES, "vfx_slots_foursome.png"), "DREAM FOURSOME", n=4)
    print("ok")
