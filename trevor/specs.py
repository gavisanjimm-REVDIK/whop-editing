"""Edit decisions for the five Trevor Lawrence shorts.

All times inside `segments` are SOURCE seconds of the raw clip; overlays / sfx use OUTPUT seconds,
computed with tl.o(source_time) so the spec stays readable against the transcript.
Crops are (centre_x, centre_y, size) of a square window on the 1920x1080 source.
"""
from engine import Timeline, BOX

GREEN_TXT = (80, 240, 85)


def bx(src_xy, crop):
    """Source pixel -> box pixel for a given square crop (used to aim arrows / labels)."""
    cx, cy, S = crop
    x0 = min(max(cx - S / 2, 0), 1920 - S)
    y0 = min(max(cy - S / 2, 0), 1080 - S)
    k = BOX / S
    return ((src_xy[0] - x0) * k, (src_xy[1] - y0) * k)


def sfx(file, t, gain=-8, length=None):
    d = {"file": file, "t": t, "gain_db": gain}
    if length:
        d["len"] = length
    return d


def F(x, head_y, S, k=0.21):
    """Square crop that puts a face (x, head_y) in the upper third so captions never sit on it."""
    return (x, head_y + k * S, S)


def trev(head, crop, **kw):
    """TREVOR LAWRENCE label + curved arrow aimed at his chin from the lower left."""
    tx, ty = bx((head[0] - 45, head[1] + 70), crop)
    d = {"type": "trevor", "tip": (tx, ty), "label_y": 935}
    d.update(kw)
    return d


def S(a, b, **kw):
    d = {"in": a, "out": b}
    d.update(kw)
    return d


# --------------------------------------------------------------------------- V1  NBA GOAT -> Delly
def v1():
    ASK, TL, HOST = (445, 420), (1000, 430), (430, 440)
    TREV = F(*TL, 760)
    segs = [
        S(0.00, 1.85, split=((440, 470, 1000), (1010, 480, 1000))),
        S(2.20, 3.65, crop=F(*ASK, 800), crop_end=F(*ASK, 700)),
        S(4.30, 5.40, crop=TREV),
        S(5.55, 7.45, crop=F(*ASK, 840), crop_end=F(*ASK, 660)),
        S(7.45, 11.45, crop=F(*TL, 1000), crop_end=F(*TL, 520), ease="linear"),
        S(13.10, 14.85, crop=F(*TL, 700)),
        S(14.85, 17.00, crop=(720, 540, 1080), crop_end=F(*HOST, 800)),
        S(17.00, 18.81, crop=F(*ASK, 740)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "split_arrows", "t0": 0, "t1": o(1.85),
         "arrows": [((900, 120), (640, 200)), ((960, 680), (690, 770))]},
        {"type": "image", "file": "goat_goats3.png", "t0": o(2.78), "t1": o(3.65), "focus": (0.5, 0.2)},
        {"type": "flash", "color": "green", "t0": o(4.30), "dur": 0.18},
        dict(trev(TL, TREV), t0=o(4.30), t1=o(5.40)),
        {"type": "flash", "color": "white", "t0": o(5.55), "dur": 0.1},
        {"type": "action", "text": "*thinking*", "t0": o(7.55), "t1": o(11.45), "color": GREEN_TXT},
        {"type": "lowtext", "text": "*Greatest NBA player\nof all time...*", "t0": o(7.55), "t1": o(11.45), "y": 760},
        {"type": "emoji", "file": "img_think.png", "t0": o(9.6), "t1": o(11.45), "size": 230, "pos": (850, 230)},
        {"type": "flash", "color": "green", "t0": o(13.84), "dur": 0.2},
        {"type": "image", "file": "delly_img12.png", "t0": o(13.84), "t1": o(14.85), "focus": (0.5, 0.1)},
        {"type": "flash", "color": "red", "t0": o(14.96), "dur": 0.18},
        {"type": "image", "file": "delly_img19.png", "t0": o(16.05), "t1": o(17.0), "focus": (0.5, 0.0)},
        {"type": "flash", "color": "white", "t0": o(17.0), "dur": 0.1},
    ]
    fx = [
        sfx("sfx_swoosh.mp3", o(2.74), -6),
        sfx("sfx_ding.mp3", o(4.30), -9, 1.2),
        sfx("sfx_suspense.mp3", o(7.50), -6),
        sfx("sfx_pop.mp3", o(9.6), -12, 0.5),
        sfx("sfx_riser.mp3", o(11.45) - 2.0, -12),
        sfx("sfx_correct.mp3", o(13.80), -9),
        sfx("sfx_shock.mp3", o(14.96), -8),
        sfx("sfx_swoosh.mp3", o(16.0), -7),
    ]
    return dict(name="v1_nba_goat_delly", src="02_nba_goat", segments=segs, overlays=ov, sfx=fx,
                title=["Bro skipped Jordan AND LeBron", "for THIS guy"],
                word_fix={"Del": "Della", "Vadova.": "vedova"},
                music={"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5})


# --------------------------------------------------------------------------- V2  signed natty ticket
def v2():
    GR, TL = (430, 470), (985, 430)
    TREV = F(*TL, 700)
    segs = [
        S(9.80, 11.85, crop=F(*GR, 800), crop_end=F(*GR, 700)),
        S(13.95, 15.70, crop=(690, 580, 1000)),
        S(15.70, 16.52, crop=TREV),
        S(21.55, 23.05, crop=(620, 610, 620), crop_end=(620, 620, 500)),
        S(23.40, 25.60, crop=F(*TL, 820), crop_end=F(*TL, 700)),
        S(25.60, 26.62, crop=F(*TL, 560)),
        S(26.65, 29.35, crop=(720, 640, 780), crop_end=(720, 660, 660)),
        S(29.40, 31.90, crop=F(*TL, 760)),
        S(31.90, 33.30, crop=(700, 580, 1000), crop_end=(700, 560, 880)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "flash", "color": "white", "t0": o(13.95), "dur": 0.1},
        {"type": "flash", "color": "green", "t0": o(15.70), "dur": 0.18},
        dict(trev(TL, TREV), t0=o(15.70), t1=o(16.52)),
        {"type": "flash", "color": "green", "t0": o(22.06), "dur": 0.2},
        {"type": "flash", "color": "white", "t0": o(25.60), "dur": 0.1},
        {"type": "money", "t0": o(27.30), "t1": o(29.35)},
        {"type": "bigtext", "text": "+2,000$ USD", "t0": o(27.30), "t1": o(29.35), "y": 800, "color": (70, 235, 70)},
        {"type": "flash", "color": "white", "t0": o(31.90), "dur": 0.1},
        {"type": "emoji", "file": "img_heart.png", "t0": o(32.72), "t1": o(33.30), "size": 170, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_swoosh.mp3", o(13.92), -8),
        sfx("sfx_ding.mp3", o(15.70), -10, 1.2),
        sfx("sfx_correct.mp3", o(22.02), -9),
        sfx("sfx_swoosh.mp3", o(25.58), -8),
        sfx("sfx_money.mp3", o(27.30), -8),
        sfx("sfx_aww.mp3", o(32.70), -12, 1.0),
    ]
    return dict(name="v2_natty_ticket", src="08_natty_ticket", segments=segs, overlays=ov, sfx=fx,
                title=["Bro got gifted HIS OWN", "national championship ticket"],
                word_fix={"cuz": "cause"},
                music={"file": "song_wtf.mp3", "start": 0.0, "gain_db": -5})


# --------------------------------------------------------------------------- V3  Tiger Woods slab
def v3():
    GR, TL = (440, 460), (995, 440)
    TREV = F(*TL, 760)
    segs = [
        S(2.60, 4.40, crop=F(*GR, 820), crop_end=F(*GR, 720)),
        S(4.45, 6.95, crop=(700, 640, 580), crop_end=(700, 645, 470)),
        S(8.05, 11.40, crop=TREV, crop_end=F(*TL, 600)),
        S(19.85, 22.95, crop=(660, 600, 820), crop_end=(690, 640, 600)),
        S(22.95, 23.50, crop=F(*TL, 640)),
        S(24.05, 25.95, crop=F(480, 400, 760)),
        S(25.95, 26.60, crop=F(980, 420, 700)),
        S(26.75, 29.25, crop=(720, 560, 1000), crop_end=(880, 560, 760)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "flash", "color": "white", "t0": o(4.45), "dur": 0.12},
        {"type": "money", "t0": o(5.40), "t1": o(6.95)},
        {"type": "bigtext", "text": "+20,000$ USD", "t0": o(5.45), "t1": o(6.95), "y": 830},
        {"type": "flash", "color": "green", "t0": o(8.05), "dur": 0.18},
        dict(trev(TL, TREV), t0=o(8.05), t1=o(9.60)),
        {"type": "action", "text": "*impressed*", "t0": o(9.62), "t1": o(10.35), "color": GREEN_TXT},
        {"type": "flash", "color": "white", "t0": o(19.85), "dur": 0.1},
        {"type": "flash", "color": "green", "t0": o(22.95), "dur": 0.15},
        {"type": "flash", "color": "white", "t0": o(26.75), "dur": 0.1},
        {"type": "emoji", "file": "img_heart.png", "t0": o(28.85), "t1": o(29.25), "size": 170, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_swoosh.mp3", o(4.42), -8),
        sfx("sfx_money.mp3", o(5.40), -8),
        sfx("sfx_ding.mp3", o(8.05), -10, 1.2),
        sfx("sfx_swoosh.mp3", o(19.82), -8),
        sfx("sfx_wow.mp3", o(22.95), -14, 0.9),
        sfx("sfx_correct.mp3", o(26.75), -11),
    ]
    return dict(name="v3_tiger_woods_slab", src="09_tiger_slab", segments=segs, overlays=ov, sfx=fx,
                title=["Gifting a 20,000$ Tiger Woods", "card to an NFL QB"],
                word_fix={"nine": "9.5", "PC": "PC"}, caption_skip=[(10.05, 10.1)],
                music={"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -5})


# --------------------------------------------------------------------------- V4  20,000$ -> 500$ redemption
def v4():
    TL, GR = (955, 400), (310, 460)
    TREV = F(*TL, 900)
    segs = [
        S(0.00, 1.90, crop=F(940, 400, 820)),
        S(2.05, 5.00, crop=TREV, crop_end=F(*TL, 560), ease="linear"),
        S(5.00, 6.00, crop=F(*TL, 640)),
        S(6.90, 9.62, crop=(640, 600, 1080), crop_end=(640, 580, 900)),
        S(9.62, 12.00, crop=F(*GR, 720)),
        S(12.00, 13.25, crop=F(*TL, 700)),
        S(13.25, 14.80, crop=F(*TL, 620)),
        S(14.80, 17.05, crop=(760, 540, 1080), crop_end=(800, 500, 900)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "money", "t0": o(1.18), "t1": o(1.90)},
        {"type": "bigtext", "text": "+20,000$ USD", "t0": o(1.18), "t1": o(1.90), "y": 820},
        {"type": "flash", "color": "green", "t0": o(2.05), "dur": 0.18},
        dict(trev(TL, TREV), t0=o(2.05), t1=o(3.40)),
        {"type": "lowtext", "text": "*How much do you think\nthis card is worth now?*", "t0": o(3.45), "t1": o(5.00), "y": 760},
        {"type": "flash", "color": "red", "t0": o(5.06), "dur": 0.2},
        {"type": "bigtext", "text": "-19,500$", "t0": o(5.06), "t1": o(6.00), "y": 820, "color": (240, 40, 45)},
        {"type": "flash", "color": "white", "t0": o(6.90), "dur": 0.1},
        {"type": "flash", "color": "white", "t0": o(12.00), "dur": 0.1},
        {"type": "emoji", "file": "img_skull.png", "t0": o(15.20), "t1": o(16.55), "size": 220, "pos": (850, 220)},
    ]
    fx = [
        sfx("sfx_money.mp3", o(1.18), -9, 1.4),
        sfx("sfx_ding.mp3", o(2.05), -11, 1.0),
        sfx("sfx_suspense.mp3", o(2.75), -6),
        sfx("sfx_fah.mp3", o(5.06), -7),
        sfx("sfx_huh.mp3", o(12.85), -10),
        sfx("sfx_akward.mp3", o(15.00), -8),
    ]
    return dict(name="v4_redemption_20k_to_500", src="18_redemptions", segments=segs, overlays=ov, sfx=fx,
                title=["Why this 20,000$ card is now", "worth 500$"],
                word_fix={"$20": "20,000$", ",000.": "", "$500,": "500$"},
                music={"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7})


# --------------------------------------------------------------------------- V5  Davis Mills roast
def v5():
    GR, TL = (680, 340), (1000, 440)
    TREV = F(*TL, 760)
    segs = [
        S(0.95, 3.00, crop=F(*GR, 900), crop_end=F(*GR, 780)),
        S(3.00, 5.75, crop=(820, 580, 760), crop_end=(830, 570, 640)),
        S(5.75, 7.10, crop=(840, 560, 520)),
        S(7.10, 7.90, crop=F(680, 330, 720)),
        S(7.90, 8.80, crop=TREV),
        S(8.80, 10.80, crop=F(*GR, 760), crop_end=F(*GR, 640)),
        S(10.80, 11.95, crop=F(*TL, 700)),
        S(11.95, 14.25, crop=F(990, 500, 820), crop_end=(1180, 560, 1080)),
        S(14.25, 16.85, crop=F(700, 360, 900), crop_end=F(760, 380, 1000)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "lowtext", "text": "*opening the pack...*", "t0": o(3.00), "t1": o(5.75), "y": 820},
        {"type": "flash", "color": "white", "t0": o(5.86), "dur": 0.12},
        {"type": "flash", "color": "red", "t0": o(7.20), "dur": 0.2},
        {"type": "flash", "color": "green", "t0": o(7.90), "dur": 0.16},
        dict(trev(TL, TREV), t0=o(7.90), t1=o(8.80)),
        {"type": "flash", "color": "white", "t0": o(10.80), "dur": 0.1},
        {"type": "emoji", "file": "img_laugh.png", "t0": o(12.10), "t1": o(14.25), "size": 200, "pos": (860, 220)},
        {"type": "emoji", "file": "img_skull.png", "t0": o(12.70), "t1": o(14.25), "size": 200, "pos": (220, 230)},
    ]
    fx = [
        sfx("sfx_swoosh.mp3", o(2.97), -8),
        sfx("sfx_camera_flash.mp3", o(5.86), -10),
        sfx("sfx_fah.mp3", o(7.20), -7),
        sfx("sfx_ding.mp3", o(7.90), -12, 0.9),
        sfx("sfx_pop.mp3", o(12.10), -12, 0.5),
        sfx("sfx_pop.mp3", o(12.70), -12, 0.5),
    ]
    return dict(name="v5_davis_mills_roast", src="11_davis_mills", segments=segs, overlays=ov, sfx=fx,
                title=["He did NOT have to do", "Davis Mills like that"],
                word_fix={"Ew!": "EW"}, caption_skip=[(4.4, 4.5)],
                music={"file": "song_chess.mp3", "start": 2.0, "gain_db": -5})


SPECS = {"v1": v1, "v2": v2, "v3": v3, "v4": v4, "v5": v5}
