"""Edit decisions for the Trevor Lawrence shorts (batch 1: v1-v5, batch 2: v6-v9).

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


# =========================================================================== batch 2 (camera-flick cuts)
FLICK = dict(transition="flick")


# --------------------------------------------------------------------------- V6  teammate True Gold pull
def v6():
    TL = (1000, 380)
    TREV = F(990, 440, 760)
    segs = [
        S(2.20, 4.45, crop=(1040, 600, 760), crop_end=(1050, 640, 620)),
        S(10.40, 12.95, crop=(1030, 610, 680), crop_end=(1040, 650, 540), ease="linear"),
        S(13.85, 16.70, crop=TREV, crop_end=F(990, 440, 640)),
        S(16.80, 19.00, crop=(900, 450, 900)),
        S(19.00, 20.65, crop=F(1000, 380, 680)),
        S(20.70, 23.30, crop=(820, 440, 880), crop_end=(800, 440, 720)),
        S(23.35, 25.62, crop=F(*TL, 760), crop_end=F(*TL, 620)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "lowtext", "text": "*ripping Trevor's rookie year...*", "t0": o(2.20), "t1": o(4.45), "y": 830},
        {"type": "flash", "color": "green", "t0": o(12.38), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F631", "t0": o(12.38), "t1": o(12.95), "size": 190, "pos": (860, 220)},
        {"type": "flash", "color": "green", "t0": o(13.85) + 0.14, "dur": 0.16},
        dict(trev((990, 440), TREV), t0=o(13.85), t1=o(15.30)),
        {"type": "emojichar", "char": "\U0001F525", "t0": o(16.12), "t1": o(16.70), "size": 190, "pos": (860, 220)},
        {"type": "flash", "color": "green", "t0": o(21.66), "dur": 0.2},
        {"type": "bigtext", "text": "TEAMMATE PULL!", "t0": o(21.66), "t1": o(23.30), "y": 840},
        {"type": "emojichar", "char": "\U0001F480", "t0": o(24.74), "t1": o(25.62), "size": 190, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_suspense.mp3", o(10.40), -7),
        sfx("sfx_correct.mp3", o(12.36), -8),
        sfx("sfx_ding.mp3", o(13.99), -11, 1.0),
        sfx("sfx_pop.mp3", o(16.12), -12, 0.5),
        sfx("sfx_money.mp3", o(21.66), -9, 1.6),
        sfx("sfx_pop.mp3", o(24.74), -12, 0.5),
    ]
    return dict(name="v6_teammate_true_gold", src="10_ex_teammate", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor pulled his teammate's", "TRUE GOLD rookie"],
                word_fix={"prison.": "prizm", "Heinz": "Hines", "Allen.": "Allen"},
                music={"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -5}, **FLICK)


# --------------------------------------------------------------------------- V7  PSA 10 celly
def v7():
    GR, TL = (430, 430), (1000, 400)
    TREV = F(*TL, 800)
    segs = [
        S(3.90, 6.00, crop=F(*GR, 780), crop_end=F(*GR, 680)),
        S(6.00, 8.15, crop=TREV, crop_end=F(*TL, 700)),
        S(8.40, 9.48, crop=F(*TL, 640)),
        S(12.90, 15.30, crop=F(*TL, 760), crop_end=F(*TL, 620)),
        S(22.65, 25.35, crop=F(*GR, 760), crop_end=F(*GR, 660)),
        S(25.45, 28.85, crop=F(400, 400, 900), crop_end=F(420, 410, 800)),
        S(28.90, 31.55, crop=F(990, 420, 720), crop_end=F(990, 420, 600)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "flash", "color": "green", "t0": o(6.00) + 0.14, "dur": 0.16},
        dict(trev(TL, TREV), t0=o(6.00), t1=o(7.40)),
        {"type": "emojichar", "char": "\U0001F914", "t0": o(9.06), "t1": o(9.48), "size": 180, "pos": (860, 220)},
        {"type": "emojichar", "char": "\U0001F645", "t0": o(14.98), "t1": o(15.30), "size": 190, "pos": (860, 220)},
        {"type": "bigtext", "text": "PSA 10", "t0": o(22.70), "t1": o(25.35), "y": 840},
        {"type": "emojichar", "char": "\U0001F48E", "t0": o(22.70), "t1": o(25.35), "size": 170, "pos": (860, 220)},
        {"type": "lowtext", "text": "*the PSA 10 celly*", "t0": o(26.30), "t1": o(28.85), "y": 860},
        {"type": "flash", "color": "green", "t0": o(29.76), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F525", "t0": o(29.76), "t1": o(31.55), "size": 190, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_huh.mp3", o(15.00), -11),
        sfx("sfx_ding.mp3", o(22.70), -10, 1.2),
        sfx("sfx_camera_nice.mp3", o(27.58), -10),
        sfx("sfx_correct.mp3", o(29.74), -8),
    ]
    return dict(name="v7_psa10_celly", src="14_celly", segments=segs, overlays=ov, sfx=fx,
                title=["Bro gave Trevor Lawrence", "his new TD celly"],
                word_fix={"Selly": "celly", "-10,": "10", "Tuddy.": "tuddy", "-10": "10"},
                music={"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, **FLICK)


# --------------------------------------------------------------------------- V8  goated pen / Peyton
def v8():
    GR, TL = (420, 450), (980, 420)
    TREV0 = (990, 600, 760)
    segs = [
        S(1.20, 2.95, crop=TREV0, crop_end=(990, 610, 660)),
        S(3.00, 4.95, crop=(1250, 620, 900), crop_end=(1200, 600, 780)),
        S(10.35, 11.85, crop=F(*GR, 760)),
        S(12.20, 14.95, crop=F(*GR, 720), crop_end=F(*GR, 600)),
        S(15.15, 16.60, crop=F(420, 460, 640), crop_end=F(420, 460, 560)),
        S(17.00, 20.30, crop=(700, 560, 1080), crop_end=(620, 560, 860)),
        S(27.30, 29.45, crop=F(*TL, 860), crop_end=F(*TL, 620), ease="linear"),
        S(30.80, 32.10, crop=F(*TL, 600)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "flash", "color": "green", "t0": 0.30, "dur": 0.16},
        dict(trev(TL, TREV0), t0=0.30, t1=o(2.95)),
        {"type": "emojichar", "char": "\U0001F410", "t0": o(4.02), "t1": o(4.95), "size": 210, "pos": (860, 220)},
        {"type": "flash", "color": "red", "t0": o(16.18), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F41C", "t0": o(16.18), "t1": o(16.60), "size": 260, "pos": (540, 250)},
        {"type": "emojichar", "char": "\U0001F602", "t0": o(18.40), "t1": o(20.30), "size": 190, "pos": (860, 220)},
        {"type": "flash", "color": "green", "t0": o(31.58), "dur": 0.2},
        {"type": "bigtext", "text": "PEYTON MANNING", "t0": o(31.58), "t1": o(32.10), "y": 840},
        {"type": "emojichar", "char": "\U0001F410", "t0": o(31.58), "t1": o(32.10), "size": 200, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_ding.mp3", 0.30, -11, 1.0),
        sfx("sfx_correct.mp3", o(4.00), -9),
        sfx("sfx_fah.mp3", o(16.18), -8),
        sfx("sfx_suspense.mp3", o(27.30), -7),
        sfx("sfx_wow.mp3", o(31.58), -12, 1.0),
    ]
    return dict(name="v8_goated_pen_peyton", src="04_tiger_auto", segments=segs, overlays=ov, sfx=fx,
                title=["Peyton Manning told Trevor", "THIS about his autograph"],
                word_fix={"Goated": "GOATED", "Richardson's?": "Richardson's"},
                music={"file": "song_wtf.mp3", "start": 0.0, "gain_db": -5}, **FLICK)


# --------------------------------------------------------------------------- V9  pre-snap reads
def v9():
    GR, TL = (370, 430), (1000, 440)
    TREV = F(1010, 450, 760)
    segs = [
        S(0.00, 3.30, crop=F(*GR, 760), crop_end=F(*GR, 640)),
        S(3.60, 5.70, crop=TREV),
        S(9.70, 13.10, crop=F(*TL, 1000), crop_end=F(*TL, 540), ease="linear"),
        S(16.70, 18.35, crop=F(*TL, 640)),
        S(29.10, 32.62, crop=F(980, 440, 760), crop_end=F(980, 440, 640)),
        S(32.85, 34.95, crop=(700, 560, 1080), crop_end=(800, 560, 900)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        {"type": "flash", "color": "green", "t0": o(3.60) + 0.14, "dur": 0.16},
        dict(trev((1010, 450), TREV), t0=o(3.60), t1=o(5.00)),
        {"type": "action", "text": "*thinking*", "t0": o(10.80), "t1": o(13.10), "color": GREEN_TXT},
        {"type": "lowtext", "text": "*How often is your\npre-snap read right?*", "t0": o(10.80), "t1": o(13.10), "y": 760},
        {"type": "emojichar", "char": "\U0001F914", "t0": o(11.80), "t1": o(13.10), "size": 200, "pos": (860, 220)},
        {"type": "flash", "color": "green", "t0": o(16.76), "dur": 0.2},
        {"type": "bigtext", "text": "50-65%", "t0": o(16.76), "t1": o(18.35), "y": 840},
        {"type": "bigtext", "text": "15%", "t0": o(29.34), "t1": o(30.70), "y": 840, "color": (255, 236, 30)},
        {"type": "emojichar", "char": "\U0001F9E0", "t0": o(33.00), "t1": o(34.95), "size": 190, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_ding.mp3", o(3.74), -11, 1.0),
        sfx("sfx_suspense.mp3", o(10.80), -6),
        sfx("sfx_riser.mp3", o(13.10) - 2.0, -13),
        sfx("sfx_correct.mp3", o(16.74), -9),
        sfx("sfx_pop.mp3", o(29.34), -12, 0.5),
    ]
    return dict(name="v9_presnap_reads", src="03_presnap", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor Lawrence reveals how often", "his pre-snap read is RIGHT"],
                word_fix={"-stamps": "snaps", "65": "65%", "15": "15%", "25": "25%", "%": ""},
                music={"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, **FLICK)


SPECS.update({"v6": v6, "v7": v7, "v8": v8, "v9": v9})


# =========================================================================== batch 3 (chill cuts, strong hooks)
# Rules: a cut (with flick) only lands after a sentence is finished; a long answer stays one shot with a slow
# zoom. Mid-sentence dead-air trims are hard punch-ins (cut="hard", no flick). Every video opens on the
# reference split-screen (asker top / Trevor bottom, red arrows) with a hook question and a riser.

def hook(text, t1, y=905):
    return {"type": "lowtext", "text": text, "t0": 0.25, "t1": t1, "y": y}


def split2(top_head, bot_head):
    """Split-screen framing (faces in the upper quarter of each panel, so the hook text sits below them)."""
    return ((top_head[0], top_head[1] + 125, 1000), (bot_head[0], bot_head[1] + 125, 1000))


def split_arrows(t1, top_head, bot_head):
    """Red arrows whose tips land just right of each face in its panel."""
    arrows = []
    for (hx, hy), py in ((top_head, 0), (bot_head, BOX // 2)):
        x0 = min(max(hx - 500, 0), 920)
        fx = (hx - x0) * BOX / 1000
        tip = (fx + 120, py + 150)
        arrows.append(((tip[0] + 250, tip[1] - 60), tip))
    return {"type": "split_arrows", "t0": 0, "t1": t1, "arrows": arrows}


# --------------------------------------------------------------------------- V10 Peyton: rookie-year lifeline
def v10():
    GR, TL, RT = (420, 430), (990, 410), (1540, 450)
    TREV = F(*TL, 700)
    segs = [
        S(20.50, 25.35, split=split2(RT, TL)),
        S(25.55, 26.80, crop=TREV),
        S(37.55, 46.65, crop=F(*TL, 860), crop_end=F(*TL, 600), ease="linear"),
        S(47.15, 50.05, crop=F(*RT, 780), crop_end=F(*RT, 660)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(25.35), RT, TL),
        hook("*Who does Trevor call when\nit's NOT going well?*", o(25.35)),
        {"type": "flash", "color": "green", "t0": o(25.78), "dur": 0.2},
        dict(trev(TL, TREV), t0=o(25.62), t1=o(26.80)),
        {"type": "bigtext", "text": "PEYTON MANNING", "t0": o(25.78), "t1": o(26.80), "y": 760},
        {"type": "lowtext", "text": "*his rookie season...*", "t0": o(39.18), "t1": o(41.70), "y": 850},
        {"type": "emojichar", "char": "\U0001F62C", "t0": o(40.86), "t1": o(43.10), "size": 190, "pos": (860, 220)},
        {"type": "emojichar", "char": "\U0001F4AF", "t0": o(45.30), "t1": o(46.65), "size": 190, "pos": (860, 220)},
        {"type": "flash", "color": "red", "t0": o(48.68), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F480", "t0": o(48.68), "t1": o(50.05), "size": 200, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_ding.mp3", o(25.78), -10, 1.2),
        sfx("sfx_pop.mp3", o(40.86), -13, 0.5),
        sfx("sfx_shock.mp3", o(48.68), -9),
    ]
    return dict(name="v10_peyton_rookie_lifeline", src="19_peyton", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor Lawrence's rookie-year", "lifeline was PEYTON MANNING"],
                word_fix={"Indy.": "Indy"},
                music={"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, **FLICK)


# --------------------------------------------------------------------------- V11 Lair stream invite
def v11():
    GR, TL = (340, 440), (980, 400)
    segs = [
        S(2.50, 5.55, split=split2(GR, TL)),
        S(5.55, 9.70, crop=F(*GR, 760), crop_end=F(*GR, 640)),
        S(9.70, 15.00, crop=(660, 600, 1000), crop_end=(880, 560, 760)),
        S(15.35, 19.20, crop=F(*TL, 720), crop_end=F(*TL, 600)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    two = (660, 600, 1000)
    ov = [
        split_arrows(o(5.55), GR, TL),
        hook("*Would Trevor Lawrence come\nback to the LAIR?*", o(5.55)),
        dict(trev(TL, two), t0=o(9.86), t1=o(11.40)),
        {"type": "flash", "color": "green", "t0": o(14.46), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F91D", "t0": o(14.46), "t1": o(15.00), "size": 190, "pos": (860, 220)},
        {"type": "emojichar", "char": "\U0001F64F", "t0": o(18.24), "t1": o(19.20), "size": 190, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_ding.mp3", o(9.86), -11, 1.0),
        sfx("sfx_correct.mp3", o(14.44), -9),
    ]
    return dict(name="v11_lair_stream_invite", src="12_lair_stream", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor Lawrence said YES", "to coming to the Lair"],
                word_fix={"layer": "Lair", "100%.": "100%"},
                music={"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, **FLICK)


# --------------------------------------------------------------------------- V12 Traveling Trevors vs Rodgers Realm
def v12():
    GR, TL, RT = (330, 440), (990, 400), (1470, 470)
    two = (660, 600, 1000)
    segs = [
        S(0.00, 4.85, split=split2(GR, TL)),  # camera rig blocks RT here
        S(9.15, 12.75, crop=F(*RT, 760), crop_end=F(*RT, 660)),
        S(12.80, 17.10, crop=two, crop_end=(700, 580, 900)),
        S(17.55, 20.95, crop=(780, 480, 960), crop_end=(800, 470, 860)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(4.85), GR, TL),
        hook("*Traveling Trevors vs\nRodgers Realm?!*", o(4.85)),
        {"type": "flash", "color": "green", "t0": o(11.26), "dur": 0.2},
        {"type": "lowtext", "text": "*Traveling Trevors\nvs Rodgers Realm*", "t0": o(11.26), "t1": o(12.75), "y": 820},
        dict(trev(TL, two), t0=o(12.80), t1=o(14.20)),
        {"type": "emojichar", "char": "\U0001F94A", "t0": o(14.72), "t1": o(17.10), "size": 210, "pos": (860, 220)},
        {"type": "flash", "color": "green", "t0": o(19.72), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F525", "t0": o(19.72), "t1": o(20.95), "size": 200, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_ding.mp3", o(11.26), -10, 1.2),
        sfx("sfx_minecraft_hit.mp3", o(14.72), -9),
        sfx("sfx_correct.mp3", o(19.70), -9),
    ]
    return dict(name="v12_traveling_trevors_vs_rodgers_realm", src="13_rogers_realm", segments=segs, overlays=ov,
                sfx=fx, title=["Traveling Trevors want SMOKE", "with Rodgers Realm"],
                word_fix={"Rogers": "Rodgers", "realm": "Realm", "realm.": "Realm", "of": "vs",
                          "traveling": "Traveling", "Trevor.": "Trevors", "Trevor": "Trevors"},
                caption_skip=[(23.0, 24.2)],
                music={"file": "song_wtf.mp3", "start": 0.0, "gain_db": -5}, **FLICK)


# --------------------------------------------------------------------------- V13 T-Law packs / Backyard Packs
def v13():
    GR, TL = (400, 440), (990, 400)
    two = (690, 600, 1000)
    segs = [
        S(17.30, 22.25, split=split2(GR, TL)),
        S(22.55, 23.85, crop=two),
        S(0.00, 1.45, crop=F(*GR, 780)),
        S(2.55, 7.25, crop=F(*GR, 720), crop_end=F(*GR, 640), cut="hard"),
        S(8.30, 11.95, crop=two, crop_end=(760, 590, 880), cut="hard"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(22.25), GR, TL),
        hook("*Packs where EVERY card\nis Trevor Lawrence?!*", o(22.25)),
        {"type": "flash", "color": "green", "t0": o(20.74), "dur": 0.2},
        dict(trev(TL, two), t0=o(22.55), t1=o(23.85)),
        {"type": "emojichar", "char": "\U0001F633", "t0": o(22.72), "t1": o(23.85), "size": 190, "pos": (860, 220)},
        {"type": "flash", "color": "green", "t0": o(4.54), "dur": 0.2},
        {"type": "bigtext", "text": "BACKYARDPACKS.COM", "t0": o(4.54), "t1": o(7.25), "y": 840},
        {"type": "emojichar", "char": "\U0001F4E6", "t0": o(8.74), "t1": o(11.20), "size": 190, "pos": (860, 220)},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_ding.mp3", o(20.74), -10, 1.2),
        sfx("sfx_huh.mp3", o(22.70), -12),
        sfx("sfx_correct.mp3", o(4.52), -9),
    ]
    return dict(name="v13_tlaw_packs", src="15_backyard_packs", segments=segs, overlays=ov, sfx=fx,
                title=["Packs where EVERY card", "is Trevor Lawrence"],
                word_fix={"T": "T-LAW", "-law": "", "backyardpacks": "backyardpacks.com", ".com": ""},
                music={"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -5}, **FLICK)


SPECS.update({"v10": v10, "v11": v11, "v12": v12, "v13": v13})


# =========================================================================== batch 4 (v14-v17)
# Speed-edit text style (TEXT_STYLE_GUIDE.md): phrase captions that build word by word, a new preset per
# caption, glowing key words, typed *action* text (Poppins ExtraBold Italic), glowing emojis.
# Same rules as batch 3: split-screen hook, cuts / flicks only at sentence ends, every line finishes.
SPEED = dict(style="speed", transition="flick")
EMO_Y = (540, 625)  # emoji spot: under the chin, above the captions


def hook4(text, t1):
    """Split-screen hook for the speed style: sits on the shirts of the top panel, clear of faces and captions."""
    return {"type": "lowtext", "text": text, "t0": 0.25, "t1": t1, "cy": 410, "size": 50}


def act(text, t0, t1, pos="top", tok="white", **kw):
    d = {"type": "action", "text": text, "t0": t0, "t1": t1, "pos": pos, "tok": tok}
    d.update(kw)
    return d


# --------------------------------------------------------------------------- V14 Traveling Trevors: "whack" -> "funny"
def v14():
    LW, TL, RW = (420, 470), (1000, 420), (1560, 470)
    TREV = F(*TL, 760)
    segs = [
        S(59.40, 63.05, split=split2(RW, TL)),
        S(64.15, 66.62, crop=TREV, crop_end=F(*TL, 680)),
        S(77.85, 83.65, crop=F(*TL, 900), crop_end=F(*TL, 620), ease="linear"),
        S(90.80, 98.45, crop=F(1280, 450, 1000), crop_end=F(*TL, 720)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(63.05), RW, TL),
        hook4("*Trevor's HONEST opinion\non the Traveling Trevors*", o(63.05)),
        dict(trev(TL, TREV), t0=o(64.15), t1=o(65.60)),
        act("*THE FIRST VIDEO*", o(77.90), o(80.00)),
        {"type": "flash", "color": "red", "t0": o(83.08), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F480", "t0": o(83.08), "t1": o(83.65), "size": 170, "pos": EMO_Y},
        act("*THE SECOND VIDEO*", o(91.76), o(93.40)),
        {"type": "flash", "color": "green", "t0": o(97.94), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F602", "t0": o(97.94), "t1": o(98.45), "size": 170, "pos": EMO_Y},
        act("*W TRAVELING TREVORS*", o(97.94), o(98.45), pos="bottom", tok="green"),
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_typing.mp3", o(77.90), -14, 0.5),
        sfx("sfx_fah.mp3", o(83.06), -9),
        sfx("sfx_typing.mp3", o(91.76), -14, 0.5),
        sfx("sfx_correct.mp3", o(97.92), -9),
    ]
    return dict(name="v14_traveling_trevors_whack_to_funny", src="06_traveling_trevors", segments=segs, overlays=ov,
                sfx=fx, title=["Trevor Lawrence's HONEST take", "on the Traveling Trevors"],
                word_fix={"traveling": "Traveling", "Trevor's.": "Trevors."},
                keys={"TRAVELING": "yellow:italic:poppins", "TREVORS": "yellow:italic:poppins", "VIDEOS": "yellow:montblack",
                      "FOLLOW": "cyan", "FIRST": "cyan:lemon", "WHACK": "red_outline:lemon", "SECOND": "green:lemon",
                      "FUNNY": "green:italic:poppins", "PLAYING": "yellow"},
                music={"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -5}, **SPEED)


# --------------------------------------------------------------------------- V15 National Treasures rip -> Dan Marino
def v15():
    ST, TL, RW = (760, 220), (1000, 430), (1400, 460)
    HANDS = (1000, 610, 900)
    TWO = (1200, 620, 1000)
    segs = [
        S(50.55, 54.45, split=split2(ST, TL)),
        S(55.40, 59.95, crop=HANDS, crop_end=(1000, 600, 780)),
        S(61.95, 64.35, crop=TWO),
        S(64.70, 66.75, crop=(1200, 630, 900)),
        S(66.90, 71.45, crop=TWO, crop_end=(1200, 600, 820)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(54.45), ST, TL),
        hook4("*Ripping NATIONAL TREASURES\nwith Trevor Lawrence*", o(54.45)),
        dict(trev(TL, HANDS), t0=o(55.40), t1=o(56.90)),
        {"type": "emojichar", "char": "\U0001F633", "t0": o(59.54), "t1": o(59.95), "size": 160, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(62.06), "dur": 0.2},
        {"type": "bigtext", "text": "DAN MARINO", "tok": "#24eeff", "t0": o(62.06), "t1": o(62.90)},
        {"type": "emojichar", "char": "\U0001F410", "t0": o(65.26), "t1": o(66.75), "size": 170, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(67.56), "dur": 0.2},
        act("*CANNON ARM*", o(67.56), o(71.45), pos="top", tok="yellow"),
        {"type": "emojichar", "char": "\U0001F525", "t0": o(68.66), "t1": o(71.45), "size": 170, "pos": EMO_Y},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_shock.mp3", o(59.52), -11),
        sfx("sfx_ding.mp3", o(62.04), -10, 1.2),
        sfx("sfx_correct.mp3", o(67.54), -9),
    ]
    return dict(name="v15_national_treasures_dan_marino", src="16_national_treasures", segments=segs, overlays=ov,
                sfx=fx, title=["Ripping National Treasures", "with Trevor Lawrence"],
                keys={"ROOKIE": "green:italic:poppins", "ATWATER": "yellow", "TREVOR": "yellow:italic:poppins",
                      "ALEXANDER": "cyan", "GOD": "red_outline:lemon", "MARINO": "cyan:lemon", "TIME": "yellow",
                      "TOP": "green:lemon", "10": "green:lemon", "SLING": "yellow:italic:poppinsblack",
                      "RIP": "red_outline:lemon"},
                caption_add=[], music={"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, **SPEED)


# --------------------------------------------------------------------------- V16 Dream golf foursome -> Tiger
def v16():
    LW, TL, RW = (430, 470), (1000, 420), (1560, 470)
    TREV = F(*TL, 760)
    segs = [
        S(11.20, 13.95, split=split2(RW, TL)),
        S(17.05, 19.90, crop=F(*TL, 900), crop_end=F(*TL, 800)),
        S(23.60, 28.60, crop=TREV, crop_end=F(*TL, 660)),
        S(45.05, 53.70, crop=F(*TL, 880), crop_end=F(*TL, 600), ease="linear"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(13.95), RW, TL),
        hook4("*Trevor Lawrence's DREAM\ngolf foursome?*", o(13.95)),
        act("*TREVOR THINKING*", o(17.10), o(19.90)),
        dict(trev(TL, TREV), t0=o(23.60), t1=o(25.00)),
        {"type": "emojichar", "char": "\U0001F914", "t0": o(26.48), "t1": o(28.60), "size": 160, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(48.02), "dur": 0.2},
        {"type": "emojichar", "char": "⛳", "t0": o(48.02), "t1": o(51.30), "size": 160, "pos": EMO_Y},
        {"type": "emojichar", "char": "\U0001F410", "t0": o(51.32), "t1": o(53.70), "size": 170, "pos": EMO_Y},
        act("*GOAT OF GOLF*", o(51.32), o(53.70), pos="top", tok="green"),
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_typing.mp3", o(17.10), -14, 0.5),
        sfx("sfx_ding.mp3", o(48.00), -10, 1.2),
        sfx("sfx_correct.mp3", o(51.30), -9),
    ]
    return dict(name="v16_dream_golf_foursome_tiger", src="05_golf_scramble", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor Lawrence picks his", "DREAM golf foursome"],
                word_fix={"for": "foursome,", "some": "", "side,": "wise,"},
                keys={"DREAM": "yellow:italic:poppins", "FOURSOME": "yellow:italic:poppins", "HUMANS": "green",
                      "ANYBODY": "cyan", "QUESTION": "cyan", "WEEK": "yellow:montblack", "TIGER": "green:lemon",
                      "GOAT": "yellow:italic:poppinsblack", "SICK": "green:italic:poppins", "COOL": "cyan"},
                music={"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, **SPEED)


# --------------------------------------------------------------------------- V17 What Liam Coen taught him
def v17():
    LW, TL, RW = (420, 500), (1000, 410), (1420, 460)
    TREV = F(*TL, 760)
    segs = [
        S(4.60, 7.95, split=split2(LW, TL)),
        S(11.60, 15.55, split=split2(LW, TL), cut="hard"),  # drops the Kurt Warner aside, same framing
        S(18.25, 22.95, crop=TREV, crop_end=F(*TL, 680)),
        S(30.60, 37.45, crop=F(*TL, 880), crop_end=F(*TL, 620), ease="linear"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(15.55), LW, TL),
        hook4("*What Liam Coen taught\nTrevor Lawrence*", o(15.55)),
        dict(trev(TL, TREV), t0=o(18.25), t1=o(19.60)),
        {"type": "flash", "color": "green", "t0": o(18.74), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F9E0", "t0": o(32.60), "t1": o(37.45), "size": 160, "pos": EMO_Y},
        act("*QB KNOWLEDGE*", o(32.60), o(37.45), pos="top", tok="green"),
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_correct.mp3", o(18.72), -9),
        sfx("sfx_typing.mp3", o(32.60), -14, 0.5),
        sfx("sfx_ding.mp3", o(34.20), -11, 1.2),
    ]
    return dict(name="v17_liam_coen_taught_him", src="07_coen", segments=segs, overlays=ov, sfx=fx,
                title=["What Liam Coen taught", "Trevor Lawrence in ONE year"],
                word_fix={"Cohen": "Coen"},
                keys={"LIAM": "cyan:lemon", "COEN": "cyan:lemon", "TAUGHT": "yellow:italic:poppins",
                      "PAST": "yellow", "YEAR": "yellow", "FOOTBALL": "green:italic:poppins", "LIFE": "green",
                      "DEFINITELY": "green:italic:poppins", "STAFF": "yellow:montblack", "HALF": "yellow",
                      "DEFENSIVE": "yellow:italic:poppins", "RECOGNITION": "yellow:italic:poppins",
                      "PROTECTIONS": "cyan:lemon", "STRUCTURES": "green"},
                music={"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, **SPEED)


SPECS.update({"v14": v14, "v15": v15, "v16": v16, "v17": v17})


# =========================================================================== batch 5 (v18-v21)
# --------------------------------------------------------------------------- V18 How the NFL playbook works
def v18():
    LW, TL, RW = (430, 430), (1000, 400), (1540, 450)
    TREV = F(*TL, 760)
    segs = [
        S(0.00, 3.40, split=split2(LW, TL)),
        S(3.50, 4.25, crop=TREV),
        S(14.20, 18.30, crop=F(*TL, 800), crop_end=F(*TL, 660), cut="hard"),
        S(36.75, 41.45, crop=F(*TL, 880), crop_end=F(*TL, 640), ease="linear"),
        S(48.80, 54.95, crop=F(*TL, 760), crop_end=F(*TL, 620)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(3.40), LW, TL),
        hook4("*How much does an NFL\nplaybook change EVERY week?*", o(3.40)),
        dict(trev(TL, TREV), t0=o(3.50), t1=o(4.25)),
        {"type": "flash", "color": "green", "t0": o(17.02), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F92F", "t0": o(17.02), "t1": o(18.30), "size": 165, "pos": EMO_Y},
        act("*THE WHOLE INVENTORY*", o(38.82), o(41.45)),
        {"type": "emojichar", "char": "\U0001F4CB", "t0": o(39.06), "t1": o(41.45), "size": 160, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(52.60), "dur": 0.2},
        act("*8-10 NEW PLAYS A WEEK*", o(52.60), o(54.95), tok="green"),
        {"type": "emojichar", "char": "\U0001F3C8", "t0": o(52.60), "t1": o(54.95), "size": 160, "pos": EMO_Y},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_ding.mp3", o(17.00), -10, 1.2),
        sfx("sfx_typing.mp3", o(38.82), -14, 0.5),
        sfx("sfx_correct.mp3", o(52.58), -9),
    ]
    return dict(name="v18_nfl_playbook_explained", src="01_playbook", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor Lawrence explains how", "an NFL playbook REALLY works"],
                word_fix={"eight": "8"},
                keys={"PLAYBOOK": "yellow:italic:poppins", "WEEKTOWEEK": "cyan:lemon", "QUESTION": "green",
                      "ENTIRE": "cyan", "OFFENSE": "yellow", "HUNDREDS": "green:lemon", "COACHES": "cyan",
                      "INVENTORY": "yellow:italic:poppins", "SYSTEM": "green", "NEW": "green:italic:poppins",
                      "8": "green:lemon", "10": "green:lemon", "WEEK": "yellow:montblack"},
                music={"file": "song_wtf.mp3", "start": 0.0, "gain_db": -5}, **SPEED)


# --------------------------------------------------------------------------- V19 Throws better rolling left
def v19():
    LW, TL, RW = (420, 470), (1000, 420), (1560, 470)
    TREV = F(*TL, 820)
    segs = [
        S(4.30, 10.95, split=split2(LW, TL)),
        S(32.00, 39.25, crop=TREV, crop_end=F(*TL, 660)),
        S(46.60, 50.86, crop=F(*TL, 700), crop_end=F(*TL, 620)),
        S(50.86, 52.95, crop=F(1000, 450, 1080)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(10.95), LW, TL),
        hook4("*Is Trevor's throwing on\nthe move GOD-GIVEN?*", o(10.95)),
        dict(trev(TL, TREV), t0=o(32.00), t1=o(33.40)),
        {"type": "flash", "color": "red", "t0": o(32.92), "dur": 0.18},
        {"type": "emojichar", "char": "\U0001F624", "t0": o(32.92), "t1": o(34.40), "size": 160, "pos": EMO_Y},
        act("*ALWAYS ROLLING LEFT*", o(35.52), o(39.25), tok="green"),
        {"type": "emojichar", "char": "⬅️", "t0": o(35.80), "t1": o(39.25), "size": 150, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(48.62), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F3AF", "t0": o(48.62), "t1": o(50.86), "size": 160, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(51.00), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F410", "t0": o(51.00), "t1": o(52.95), "size": 165, "pos": EMO_Y},
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_fah.mp3", o(32.90), -12),
        sfx("sfx_typing.mp3", o(35.52), -14, 0.5),
        sfx("sfx_correct.mp3", o(48.60), -9),
        sfx("sfx_wow.mp3", o(51.00), -10),
    ]
    return dict(name="v19_throws_better_rolling_left", src="06_traveling_trevors", segments=segs, overlays=ov,
                sfx=fx, title=["Why Trevor Lawrence throws", "BETTER rolling LEFT"],
                keys={"GODGIVEN": "yellow:italic:poppins", "DRILLS": "cyan", "ROLLOUTS": "green:lemon",
                      "DISTANCES": "cyan", "HATED": "red_outline:lemon", "LEFT": "green:lemon", "RIGHT": "red",
                      "BETTER": "green:italic:poppins", "MOVING": "cyan", "BEST": "yellow:italic:poppinsblack",
                      "QUARTERBACK": "yellow", "LIFE": "green"},
                music={"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, **SPEED)


# --------------------------------------------------------------------------- V20 National Treasures patch lesson
def v20():
    LW, TL = (408, 432), (984, 408)
    TWO = F(700, 420, 1000)
    segs = [
        S(0.00, 3.95, split=split2(LW, TL)),
        S(4.00, 7.45, crop=TWO),
        S(20.90, 23.65, crop=(700, 600, 1000)),
        S(28.10, 32.10, crop=(760, 560, 1000), crop_end=(760, 540, 880)),
        S(36.80, 41.60, crop=(720, 560, 900), crop_end=(720, 600, 780)),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        split_arrows(o(3.95), LW, TL),
        hook4("*How much is a NICE\nNational Treasures patch?*", o(3.95)),
        {"type": "flash", "color": "green", "t0": o(4.00), "dur": 0.2},
        {"type": "bigtext", "text": "$15,000+", "tok": "green", "t0": o(4.00), "t1": o(5.30)},
        {"type": "money", "t0": o(4.00), "t1": o(5.60)},
        {"type": "emojichar", "char": "\U0001F406", "t0": o(5.32), "t1": o(7.45), "size": 160, "pos": EMO_Y},
        act("*SWEAT IT SLOW*", o(22.22), o(23.65), tok="yellow"),
        {"type": "emojichar", "char": "\U0001F630", "t0": o(22.22), "t1": o(23.65), "size": 160, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(31.04), "dur": 0.2},
        {"type": "emojichar", "char": "⚡", "t0": o(31.04), "t1": o(32.10), "size": 170, "pos": EMO_Y},
        act("*DON'T TOUCH THE CORNERS*", o(39.92), o(41.60), tok="red"),
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -13),
        sfx("sfx_money.mp3", o(4.00), -10),
        sfx("sfx_typing.mp3", o(22.22), -14, 0.5),
        sfx("sfx_correct.mp3", o(31.02), -9),
        sfx("sfx_typing.mp3", o(39.92), -14, 0.5),
    ]
    return dict(name="v20_national_treasures_patch_lesson", src="16_national_treasures", segments=segs,
                overlays=ov, sfx=fx, title=["How to rip National Treasures", "like a PRO with Trevor Lawrence"],
                word_fix={"10": "$10,000,", ",000,": "", "15": "$15,000+", ",000": "", "plus.": "",
                          "jaguars": "Jaguars"},
                keys={"$10000": "green:lemon", "PATCH": "yellow:italic:poppins", "$15000+": "green:lemon",
                      "JAGUARS": "cyan:lemon", "FACE": "cyan", "SWEAT": "yellow:italic:poppins",
                      "NATIONAL": "yellow:lemon", "TREASURES": "yellow:lemon", "TREVOR": "green:italic:poppins",
                      "ELECTRIC": "cyan:italic:poppinsblack", "CORNERS": "red_outline:lemon", "HOLD": "yellow"},
                music={"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, **SPEED)


# --------------------------------------------------------------------------- V21 All hail the king (entrance)
def v21():
    A, B = (790, 140), (1110, 150)
    segs = [
        S(0.00, 4.42, split=split2(A, B)),
        S(4.42, 7.60, crop=(950, 305, 760)),
        S(7.60, 13.76, crop=(1060, 540, 1080), crop_end=(1100, 470, 940), speed=0.7, ease="linear"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        hook4("*How the Traveling Trevors\ngreet Trevor Lawrence*", o(4.42)),
        {"type": "emojichar", "char": "\U0001F451", "t0": o(4.42), "t1": o(7.60), "size": 170, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(8.40), "dur": 0.22},
        act("*THE KING HAS ARRIVED*", o(8.40), o(11.50), tok="yellow"),
        {"type": "emojichar", "char": "\U0001F451", "t0": o(8.40), "t1": o(13.76), "size": 170, "pos": EMO_Y},
        act("*ALL HAIL THE KING*", o(11.60), o(13.76), pos="bottom", tok="green"),
    ]
    fx = [
        sfx("sfx_riser.mp3", 0.0, -14),
        sfx("sfx_ding.mp3", o(8.38), -10, 1.2),
        sfx("sfx_typing.mp3", o(8.40), -14, 0.5),
    ]
    return dict(name="v21_all_hail_the_king", src="17_enters_room", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor Lawrence walks in", "to ALL HAIL THE KING"],
                caption_skip=[(6.90, 13.60)],
                keys={"KING": "yellow:italic:poppinsblack", "HAIL": "green:lemon"},
                music={"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -7}, **SPEED)


SPECS.update({"v18": v18, "v19": v19, "v20": v20, "v21": v21})


# =========================================================================== batch 6 (v22-v24) — retention template
# Hook card (graph / empty slots) 0.15-1.9 s with whoosh, hook question from 1.9 s, *WAIT FOR IT* in the thinking
# pause before the payoff (riser), impact + reveal on the payoff word, end question to bait comments.
def card(file, t1=1.25, scale=0.56):
    return {"type": "image", "file": file, "fit": "contain", "scale": scale, "pos": (540, 540), "t0": 0.15, "t1": t1,
            "drift": 0.08}


def hook_q(text, t1, t0=1.1):
    return dict(hook4(text, max(t1, 3.4)), t0=t0)


def wait(t0, t1):
    return act("*WAIT FOR IT*", t0, t1, tok="yellow")


def endq(text, t0, t1):
    return act(text, t0, t1, pos="bottom", tok="cyan")


HOOK_FX = [sfx("sfx_swoosh.mp3", 0.12, -8), sfx("sfx_pop.mp3", 1.08, -12)]


# --------------------------------------------------------------------------- V22 Clemson 1/1 vs NFL 1/1
def v22():
    LW, TL, RW = (560, 500), (1000, 420), (1440, 490)
    TREV = F(*TL, 820)
    TWO = F(780, 460, 1000)
    segs = [
        S(72.45, 74.70, split=split2(LW, TL)),
        S(59.15, 69.70, crop=TREV, crop_end=F(*TL, 640), ease="linear"),
        S(75.36, 78.30, crop=TWO),
        S(78.30, 79.55, crop=F(*TL, 700), cut="hard"),
        S(79.55, 82.05, crop=TWO, crop_end=F(780, 460, 860), cut="hard"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        card("vfx_graph_value.png"),
        split_arrows(o(74.70), LW, TL),
        hook_q("*What's an NFL 1/1 worth\nvs a Clemson 1/1?*", o(74.70)),
        dict(trev(TL, TREV), t0=o(59.15), t1=o(60.60)),
        {"type": "emojichar", "char": "\U0001F455", "t0": o(62.32), "t1": o(64.00), "size": 150, "pos": EMO_Y},
        {"type": "flash", "color": "green", "t0": o(68.50), "dur": 0.2},
        {"type": "emojichar", "char": "\U0001F3C6", "t0": o(68.50), "t1": o(69.70), "size": 160, "pos": EMO_Y},
        {"type": "bigtext", "text": "$2,000", "tok": "green", "t0": o(76.22), "t1": o(77.60)},
        wait(o(78.30), o(79.55)),
        {"type": "flash", "color": "green", "t0": o(79.60), "dur": 0.22},
        {"type": "bigtext", "text": "500 TO A MILLION", "tok": "yellow", "size": 76, "t0": o(79.60), "t1": o(80.62)},
        {"type": "money", "t0": o(79.60), "t1": o(82.05)},
        {"type": "emojichar", "char": "\U0001F92F", "t0": o(80.66), "t1": o(82.05), "size": 150, "pos": (860, 230)},
        endq("*WHICH 1/1 WOULD YOU CHASE?*", o(81.00), o(82.05)),
    ]
    fx = HOOK_FX + [
        sfx("sfx_ding.mp3", o(68.48), -11, 1.2),
        sfx("sfx_money.mp3", o(76.20), -11),
        sfx("sfx_riser2.mp3", o(78.30), -12, 1.3),
        sfx("sfx_minecraft_hit.mp3", o(79.58), -8),
        sfx("sfx_money.mp3", o(79.70), -10),
    ]
    return dict(name="v22_clemson_1of1_vs_nfl_1of1", src="08_natty_ticket", segments=segs, overlays=ov, sfx=fx,
                title=["Clemson 1/1 vs {NFL 1/1}"],
                word_fix={"101": "1/1", "one": "1/1", "gym": "championship.", "2": "$2,000", ",000": ""},
                caption_skip=[(74.20, 74.45), (79.50, 80.60)],
                keys={"1/1": "yellow:lemon", "NFL": "cyan:lemon", "CLEMSON": "orange:lemon", "$2000": "green:lemon",
                      "BUCKS": "green", "500": "yellow:italic:poppinsblack", "MILLION": "yellow:italic:poppinsblack",
                      "CLOSET": "cyan", "WORN": "yellow", "COLLEGE": "orange", "TICKET": "yellow:italic:poppins",
                      "CHAMPIONSHIP": "green:italic:poppins", "HOBBY": "cyan"},
                music={"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, **SPEED)


# --------------------------------------------------------------------------- V23 Pre-snap cheat code (coverage tells)
def v23():
    LW, TL, RW = (420, 500), (1000, 410), (1420, 460)
    TREV = F(*TL, 800)
    segs = [
        S(15.90, 17.95, split=split2(LW, TL)),
        S(66.55, 69.70, crop=TREV),
        S(100.85, 105.60, crop=F(*TL, 880), crop_end=F(*TL, 720), ease="linear"),
        S(105.60, 114.15, crop=F(*TL, 700), crop_end=F(*TL, 600), cut="hard"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        card("vfx_slots_read.png"),
        split_arrows(o(17.95), LW, TL),
        hook_q("*How does Trevor know the\ncoverage BEFORE the snap?*", o(17.95)),
        dict(trev(TL, TREV), t0=o(66.55), t1=o(68.00)),
        {"type": "emojichar", "char": "\U0001F9E0", "t0": o(67.32), "t1": o(69.70), "size": 150, "pos": EMO_Y},
        {"type": "emojichar", "char": "\U0001F440", "t0": o(101.84), "t1": o(104.16), "size": 150, "pos": EMO_Y},
        wait(o(104.60), o(105.64)),
        {"type": "flash", "color": "green", "t0": o(107.58), "dur": 0.22},
        {"type": "bigtext", "text": "COVER 3", "tok": "green", "t0": o(107.58), "t1": o(109.00)},
        {"type": "emojichar", "char": "\U0001F3AF", "t0": o(108.34), "t1": o(111.90), "size": 150, "pos": EMO_Y},
        {"type": "emojichar", "char": "\U0001F525", "t0": o(112.96), "t1": o(114.15), "size": 150, "pos": EMO_Y},
        endq("*COULD YOU READ IT?*", o(112.70), o(114.15)),
    ]
    fx = HOOK_FX + [
        sfx("sfx_ding.mp3", o(67.30), -12, 1.2),
        sfx("sfx_riser2.mp3", o(104.60), -12, 1.1),
        sfx("sfx_minecraft_hit.mp3", o(107.56), -8),
        sfx("sfx_correct.mp3", o(107.70), -11),
    ]
    return dict(name="v23_presnap_cheat_code", src="07_coen", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor's {PRE-SNAP} cheat code"],
                word_fix={"Cohen": "Coen", "three,": "3,"},
                caption_skip=[(107.55, 108.10)],
                keys={"TRUE": "yellow:italic:poppins", "COVERAGES": "cyan:lemon", "COVERAGE": "cyan:lemon",
                      "TELLS": "yellow:italic:poppins", "TELL": "yellow:italic:poppins", "HUDDLE": "green",
                      "FORMATION": "yellow", "MOTION": "cyan", "DEFENSE": "red_outline:lemon", "3": "green:lemon",
                      "SEAM": "green:italic:poppinsblack", "CONFIDENCE": "yellow:italic:poppins", "RIP": "red_outline:lemon",
                      "LOOK": "green"},
                music={"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, **SPEED)


# --------------------------------------------------------------------------- V24 Dream foursome 4th pick (favorite artist)
def v24():
    LW, TL, RW = (430, 470), (1000, 420), (1560, 470)
    TREV = F(*TL, 800)
    segs = [
        S(32.15, 37.75, split=split2(LW, TL)),
        S(56.15, 59.50, crop=TREV),
        S(60.50, 62.95, crop=F(715, 450, 1000)),
        S(64.30, 67.95, crop=F(*TL, 760), crop_end=F(*TL, 640), ease="linear", cut="hard"),
        S(67.95, 70.60, crop=F(*TL, 640), crop_end=F(*TL, 580), cut="hard"),
    ]
    tl = Timeline(segs)
    o = tl.snap
    ov = [
        card("vfx_slots_foursome.png", scale=0.6),
        split_arrows(o(37.75), LW, TL),
        hook_q("*Trevor's dream foursome:\nJesus, Tiger and...?*", o(37.75)),
        {"type": "emojichar", "char": "\U0001F64F", "t0": o(33.48), "t1": o(35.20), "size": 150, "pos": (860, 230)},
        dict(trev(TL, TREV), t0=o(56.15), t1=o(57.60)),
        {"type": "emojichar", "char": "\U0001F914", "t0": o(58.28), "t1": o(59.50), "size": 150, "pos": EMO_Y},
        act("*FAVORITE ARTIST?*", o(60.54), o(62.95), tok="white"),
        wait(o(64.30), o(65.86)),
        {"type": "flash", "color": "green", "t0": o(69.02), "dur": 0.22},
        {"type": "bigtext", "text": "CHRIS STAPLETON", "tok": "yellow", "size": 76, "t0": o(69.02), "t1": o(70.60)},
        {"type": "emojichar", "char": "\U0001F3B8", "t0": o(69.02), "t1": o(70.60), "size": 150, "pos": (860, 230)},
        endq("*WHO'S YOUR PICK?*", o(69.70), o(70.60)),
    ]
    fx = HOOK_FX + [
        sfx("sfx_swoosh.mp3", o(60.50), -10),
        sfx("sfx_riser2.mp3", o(64.30), -12, 1.6),
        sfx("sfx_minecraft_hit.mp3", o(69.00), -8),
        sfx("sfx_correct.mp3", o(69.10), -11),
    ]
    return dict(name="v24_dream_foursome_4th_pick", src="05_golf_scramble", segments=segs, overlays=ov, sfx=fx,
                title=["Trevor's dream foursome {4TH PICK}"],
                caption_skip=[(68.00, 70.70)],
                keys={"JESUS": "yellow:italic:poppinsblack", "UNBELIEVABLE": "green:italic:poppins", "GOOD": "green",
                      "INTERESTING": "cyan", "PEOPLE": "cyan", "FAVORITE": "yellow:italic:poppins",
                      "ARTIST": "yellow:lemon", "CHRIS": "yellow:lemon", "STAPLETON": "yellow:lemon", "KNOW": "red"},
                music={"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, **SPEED)


SPECS.update({"v22": v22, "v23": v23, "v24": v24})


# =========================================================================== batch 7 (r1-r6) — remixes of v14-v19
# Same speech, new look: mirrored video (+ arrows), swapped emojis, new hook/title, new music, shifted caption
# presets/colours, a tighter crop and a different grade, so no remix is a 1:1 re-upload of its base.
EMO_SWAP = {"\U0001F480": "\U0001F62D", "\U0001F602": "\U0001F923", "\U0001F633": "\U0001F440",
            "\U0001F410": "\U0001F451", "\U0001F525": "\U0001F4AF", "\U0001F914": "\U0001F9D0", "⛳": "\U0001F3C6",
            "\U0001F9E0": "\U0001F4DA", "\U0001F92F": "\U0001F631", "\U0001F4CB": "\U0001F4D6",
            "\U0001F3C8": "\U0001F4AA", "\U0001F624": "\U0001F9BE", "⬅️": "\U0001F448", "\U0001F3AF": "\U0001F3F9"}
WARM = ",colorbalance=rm=0.04:bm=-0.04,eq=saturation=1.08"
COOL = ",colorbalance=rm=-0.03:bm=0.04,eq=contrast=1.04"


def remix(base, name, title, hook_text, music, mirror=True, shift=1, zoom=0.93, grade=WARM, seed=21):
    def f():
        s = SPECS[base]()
        segs = []
        for sg in s["segments"]:
            sg = dict(sg)
            for k in ("crop", "crop_end"):
                if k in sg:
                    x, y, S = sg[k]
                    sg[k] = (x, y, S * zoom)
            segs.append(sg)
        ov = []
        for o in s["overlays"]:
            o = dict(o)
            if o["type"] == "emojichar":
                o["char"] = EMO_SWAP.get(o["char"], o["char"])
            if o["type"] == "lowtext" and o.get("cy") == 410:
                o["text"] = hook_text
            ov.append(o)
        return dict(s, name=name, title=title, segments=segs, overlays=ov, music=music, mirror=mirror,
                    preset_shift=shift, grade_extra=grade, seed=seed)
    return f


SPECS.update({
    "r1": remix("v14", "r1_trevor_roasts_traveling_trevors", ["Trevor Lawrence ROASTS", "the Traveling Trevors"],
                "*Does Trevor ACTUALLY\nlike the Traveling Trevors?*",
                {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, shift=1, grade=WARM),
    "r2": remix("v15", "r2_dan_marino_national_treasures", ["Trevor Lawrence's reaction", "to DAN MARINO"],
                "*What did Trevor say\nabout DAN MARINO?*",
                {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, shift=2, grade=COOL),
    "r3": remix("v16", "r3_tiger_woods_dream_foursome", ["Trevor picks TIGER WOODS", "for his dream foursome"],
                "*Who makes Trevor's\ndream golf foursome?*",
                {"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -6}, shift=1, grade=WARM),
    "r4": remix("v17", "r4_one_year_with_liam_coen", ["1 year with Liam Coen", "CHANGED Trevor Lawrence"],
                "*What did ONE year with\nLiam Coen change?*",
                {"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, shift=2, grade=COOL),
    "r5": remix("v18", "r5_inside_nfl_qb_weekly_playbook", ["Inside an NFL QB's", "WEEKLY playbook"],
                "*How big is an NFL\nplaybook REALLY?*",
                {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, shift=1, grade=COOL),
    "r6": remix("v19", "r6_trevor_secret_rolling_left", ["Trevor's secret: he's BETTER", "rolling to his LEFT"],
                "*Why does Trevor throw\nbetter going LEFT?*",
                {"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, mirror=False, shift=2, zoom=0.9,
                grade=WARM),
})


# =========================================================================== batch 8 (s1-s6) — new intros + split styles
# Each video gets its own opening animation (`intro`) and split layout (`split_style`: h / v / pip), plus its own
# emojis, grade, caption preset order, music, hook and title. Arrows only on the classic top/bottom split.
EMO_SWAP3 = {"\U0001F480": "☠️", "\U0001F602": "\U0001F606", "\U0001F633": "\U0001F62E", "\U0001F410": "\U0001F94A",
             "\U0001F525": "⚡", "\U0001F914": "\U0001F928", "⛳": "\U0001F3CC", "\U0001F9E0": "\U0001F913",
             "\U0001F92F": "\U0001F633", "\U0001F3C8": "\U0001F3C6", "\U0001F3AF": "\U0001F4A5",
             "\U0001F451": "\U0001F934", "\U0001F406": "\U0001F984", "\U0001F630": "\U0001F62C",
             "\U0001F455": "\U0001F3BD", "\U0001F3C6": "\U0001F947", "\U0001F440": "\U0001F9D0",
             "\U0001F3B8": "\U0001F3A4", "\U0001F64F": "✨"}
GRADE8 = {"gold": ",colorbalance=rm=0.04:gm=0.02:bm=-0.05,eq=saturation=1.06",
          "ice": ",colorbalance=rm=-0.04:bm=0.05,eq=contrast=1.05:saturation=0.95",
          "pop": ",eq=contrast=1.10:saturation=1.18",
          "film": ",eq=contrast=0.97:saturation=0.92:gamma=1.02,colorbalance=rh=0.03:bh=-0.02"}
HOOK_CY = {"h": 410, "v": 410, "pip": 690}


def restyle(base, name, title, hook_text, music, intro, split_style, grade, mirror=False, shift=2, zoom=0.95,
            split_first=None, emo=None):
    def f():
        s = SPECS[base]()
        if split_first:  # open on a split of the two given heads instead of a single crop
            s["segments"] = [dict(s["segments"][0], split=split2(*split_first))] + s["segments"][1:]
            for k in ("crop", "crop_end"):
                s["segments"][0].pop(k, None)
            if split_style == "h":
                d0 = s["segments"][0]["out"] - s["segments"][0]["in"]
                s["overlays"] = s["overlays"] + [split_arrows(d0, *split_first)]
        segs = []
        for sg in s["segments"]:
            sg = dict(sg)
            for k in ("crop", "crop_end"):
                if k in sg:
                    x, y, S_ = sg[k]
                    sg[k] = (x, y, S_ * zoom)
            segs.append(sg)
        ov, has_hook = [], False
        for o in s["overlays"]:
            o = dict(o)
            if o["type"] == "split_arrows" and split_style != "h":
                continue
            if o["type"] == "emojichar":
                o["char"] = (emo or EMO_SWAP3).get(o["char"], o["char"])
            if o["type"] == "lowtext" and (o.get("cy") == 410 or (o.get("t0") == 0.25 and "y" in o)):
                o = dict(hook4(hook_text, o["t1"]), cy=HOOK_CY[split_style], t0=o["t0"])
                has_hook = True
            if s.get("style") != "speed" and o["type"] == "action":
                o.setdefault("pos", "top")
                o.setdefault("tok", "green")
            ov.append(o)
        if not has_hook:
            d0 = (segs[0]["out"] - segs[0]["in"]) / segs[0].get("speed", 1.0)
            ov.append(dict(hook4(hook_text, d0), cy=HOOK_CY[split_style]))
        return dict(s, **SPEED, name=name, title=title, segments=segs, overlays=ov, music=music, mirror=mirror,
                    preset_shift=shift, grade_extra=GRADE8[grade], intro=intro, split_style=split_style, seed=33)
    return f


SPECS.update({
    "s1": restyle("v20", "s1_right_way_to_rip_national_treasures", ["The RIGHT way to rip", "National Treasures"],
                  "*Are YOU ripping National\nTreasures wrong?*", {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5},
                  "slide", "h", "gold"),
    "s2": restyle("v21", "s2_royal_welcome", ["Trevor Lawrence gets a", "ROYAL welcome"],
                  "*What did the Traveling Trevors\ndo when Trevor walked in?*",
                  {"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -6}, "iris", "v", "pop", mirror=True),
    "s3": restyle("v22", "s3_2000_vs_a_million_1of1", ["$2,000 vs a MILLION", "for a 1/1?"],
                  "*Which 1/1 could be worth\nup to a MILLION?*", {"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -6},
                  "whitefade", "pip", "film", shift=1),
    "s4": restyle("v23", "s4_knows_the_coverage_instantly", ["Trevor knows the coverage", "INSTANTLY"],
                  "*Can Trevor read a defense\nbefore the snap?*", {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6},
                  "glitch", "h", "ice", mirror=True),
    "s5": restyle("v24", "s5_dream_foursome_surprise_pick", ["Trevor's dream foursome", "has a SURPRISE pick"],
                  "*Jesus, Tiger... who's\nTrevor's last pick?*", {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5},
                  "blinds", "v", "gold", mirror=True, shift=1),
    "s6": restyle("v10", "s6_called_peyton_rookie_year", ["Trevor called PEYTON MANNING", "in his rookie year"],
                  "*Who did Trevor call when\nhis rookie year went bad?*",
                  {"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, "spin", "pip", "ice"),
})


# =========================================================================== batch 9 (t1-t6) — viral picks
EMO_SWAP4 = {"\U0001F480": "\U0001F92F", "\U0001F602": "\U0001F62D", "\U0001F633": "\U0001FAE3",
             "\U0001F410": "\U0001F3C6", "\U0001F525": "\U0001F680", "\U0001F914": "\U0001F440",
             "⛳": "\U0001F3CC", "\U0001F92F": "\U0001F4B8", "\U0001F455": "\U0001F454",
             "\U0001F3C6": "\U0001F451", "\U0001F64F": "\U0001F607", "\U0001F3B8": "\U0001F3B6"}
GRADE8["sun"] = ",colorbalance=rm=0.05:gm=0.01:bm=-0.04,eq=contrast=1.06:saturation=1.12"
SPECS.update({
    "t1": restyle("v1", "t1_nba_goat_shocked_everyone", ["Trevor Lawrence's NBA GOAT", "SHOCKED everyone"],
                  "*Jordan? LeBron? Who's\nTrevor's NBA GOAT?*", {"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -6},
                  "pixel", "v", "pop", shift=1, emo=EMO_SWAP4),
    "t2": restyle("v22", "t2_1of1_worth_a_million", ["A 1/1 worth up to", "a MILLION?!"],
                  "*How much is a Clemson\n1/1 REALLY worth?*", {"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7},
                  "drop", "h", "gold", mirror=True, emo=EMO_SWAP4),
    "t3": restyle("v3", "t3_gifted_20k_tiger_card", ["We gifted Trevor a", "$20,000 TIGER card"],
                  "*How does Trevor react to a\n$20,000 Tiger Woods card?*",
                  {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, "whitefade", "pip", "film",
                  split_first=((410, 430), (960, 445)), emo=EMO_SWAP4),
    "t4": restyle("v4", "t4_20k_to_500_found_out_why", ["$20,000 to $500:", "Trevor found out WHY"],
                  "*Why did this $20,000 card\ndrop to $500?*", {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5},
                  "slide", "h", "ice", mirror=True, shift=1, split_first=((1430, 470), (930, 405)), emo=EMO_SWAP4),
    "t5": restyle("v16", "t5_first_pick_tiger_woods", ["Trevor's FIRST pick:", "TIGER WOODS"],
                  "*Who's the first name in\nTrevor's dream foursome?*",
                  {"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, "glitch", "v", "sun", emo=EMO_SWAP4),
    "t6": restyle("v2", "t6_got_his_own_natty_ticket", ["Trevor got his OWN", "natty ticket back"],
                  "*What would YOU do with\nyour own natty ticket?*", {"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -6},
                  "blinds", "pip", "pop", mirror=True, shift=1, split_first=((405, 435), (1080, 470)), emo=EMO_SWAP4),
})


# =========================================================================== batch 10 (u1-u6) — punch hook
# Stronger open: a big PUNCH line slams in at 0 s (impact hit) on the split line, then a bigger open-question hook
# takes over at 0.95 s (whoosh). Old hook cards are dropped so the punch owns the first second.
PUNCH_Y = {"h": 830, "v": 830, "pip": 830}


def punchy(base, name, title, punch, hook_text, music, intro, split_style, grade, punch_tok="yellow", **kw):
    inner = restyle(base, name, title, hook_text, music, intro, split_style, grade, **kw)

    def f():
        s = inner()
        ov = []
        for o in s["overlays"]:
            if o["type"] == "image" and str(o.get("file", "")).startswith("vfx_") and o["t0"] < 0.3:
                continue
            if o["type"] == "lowtext" and o.get("cy") == HOOK_CY[split_style] and o["t0"] < 2:
                o = dict(o, t0=0.95, t1=max(o["t1"], 2.9), size=58)
            ov.append(o)
        ov.append({"type": "bigtext", "text": punch, "tok": punch_tok, "size": 96, "t0": 0.0, "t1": 1.0,
                   "y": PUNCH_Y[split_style]})
        ov.append({"type": "flash", "color": "white", "t0": 0.0, "dur": 0.12})
        fx = [x for x in s.get("sfx", []) if x["t"] >= 1.2]
        fx += [sfx("sfx_minecraft_hit.mp3", 0.02, -8), sfx("sfx_swoosh.mp3", 0.9, -9)]
        return dict(s, overlays=ov, sfx=fx, caps_after=0.95)
    return f


SPECS.update({
    "u1": punchy("v1", "u1_not_jordan_not_lebron", ["Trevor's NBA GOAT", "is NOT Jordan or LeBron"],
                 "NOT JORDAN.\nNOT LEBRON.", "*So who is Trevor's\nNBA GOAT?!*",
                 {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, "drop", "pip", "pop", mirror=True),
    "u2": punchy("v4", "u2_card_lost_19500", ["This card LOST $19,500", "overnight?!"],
                 "$20,000 → $500", "*How did this card\nLOSE $19,500?!*",
                 {"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, "iris", "v", "film",
                 punch_tok="red_outline:lemon", split_first=((1430, 470), (930, 405))),
    "u3": punchy("v3", "u3_handed_trevor_20k_tiger", ["We handed Trevor a", "$20,000 TIGER WOODS"],
                 "$20,000\nTIGER CARD", "*...and handed it to\nTREVOR LAWRENCE*",
                 {"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -6}, "spin", "h", "sun", punch_tok="green:lemon",
                 split_first=((410, 430), (960, 445)), mirror=True),
    "u4": punchy("v22", "u4_2k_vs_1_million_1of1", ["$2K vs $1 MILLION", "for the SAME player?"],
                 "$2K vs\n$1 MILLION", "*Same player. Both 1/1s.\nWhy the HUGE gap?*",
                 {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, "blinds", "v", "ice", punch_tok="green:lemon"),
    "u5": punchy("v15", "u5_dan_marino_pull", ["DAN MARINO", "came out of THIS pack"],
                 "DAN MARINO?!", "*Watch Trevor's reaction\nto THIS pull*",
                 {"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, "pixel", "h", "gold", mirror=True),
    "u6": punchy("v20", "u6_one_rule_15k_patch", ["The ONE rule for a", "$15,000 PATCH"],
                 "$15,000+\nPATCH", "*The ONE rule when\nyou rip National Treasures*",
                 {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, "glitch", "pip", "pop",
                 punch_tok="green:lemon", mirror=True),
})


# =========================================================================== batch 11 (w1-w6) — one hook style each
# Every video gets its own hook look (blank box / news banner / rubber stamp / typed POV / yellow sticker /
# lower-third) and its own intro. One text at a time: captions wait while a hook card or bigtext is up, old hook
# texts/cards are stripped, and no other lowtext is kept.
def hookstyle(base, name, title, card, music, intro, split_style, grade, sfx_hit=None, **kw):
    inner = restyle(base, name, title, "x", music, intro, split_style, grade, **kw)

    def f():
        s = inner()
        d0 = (s["segments"][0]["out"] - s["segments"][0]["in"]) / s["segments"][0].get("speed", 1.0)
        t1 = min(max(2.6, d0), 3.2)
        ov = []
        for o in s["overlays"]:
            if o["type"] == "lowtext":
                continue
            if o["type"] == "image" and str(o.get("file", "")).startswith("vfx_"):
                continue
            if o["type"] in ("bigtext", "action", "trevor") and o["t0"] < t1:
                continue
            ov.append(o)
        if card.get("style") == "typed":
            ov.append(act(card["text"], 0.25, t1, tok="yellow"))
        else:
            ov.append(dict(card, type="hookcard", t0=0.25, t1=t1))
        fx = [x for x in s.get("sfx", []) if x["t"] >= t1 - 0.2]
        fx += sfx_hit or [sfx("sfx_pop.mp3", 0.25, -9)]
        extra = {"caps_after": t1} if card.get("style") == "typed" else {}
        return dict(s, overlays=ov, sfx=fx, one_text=True, **extra)
    return f


SPECS.update({
    "w1": hookstyle("v1", "w1_nba_goat_fill_the_blank", ["Fill in the blank:", "Trevor's NBA GOAT"],
                    {"style": "blank", "text": "Trevor's NBA GOAT is ______", "cy": 410, "size": 52},
                    {"file": "song_chess.mp3", "start": 2.0, "gain_db": -5}, "zoomout", "h", "gold"),
    "w2": hookstyle("v3", "w2_just_in_tiger_card", ["JUST IN: Trevor gets a", "TIGER WOODS card"],
                    {"style": "banner", "tag": "JUST IN", "text": "A $20K Tiger Woods card\njust hit the table", "cy": 900,
                     "size": 58},
                    {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, "wipe", "h", "ice",
                    split_first=((410, 430), (960, 445)), mirror=True,
                    sfx_hit=[sfx("sfx_swoosh.mp3", 0.2, -8)]),
    "w3": hookstyle("v22", "w3_stamped_one_million", ["Trevor's 1/1 could be", "worth $1,000,000?"],
                    {"style": "stamp", "text": "$1,000,000?", "cy": 640, "size": 84},
                    {"file": "song_kai_suspense.mp3", "start": 0.0, "gain_db": -5}, "shake", "pip", "film",
                    sfx_hit=[sfx("sfx_minecraft_hit.mp3", 0.25, -7)]),
    "w4": hookstyle("v2", "w4_pov_natty_ticket", ["Trevor sees his OWN", "natty ticket again"],
                    {"style": "typed", "text": "*Guess whose ticket this is...*"},
                    {"file": "song_saygoodbye.mp3", "start": 0.0, "gain_db": -7}, "letterbox", "v", "sun",
                    split_first=((405, 435), (1080, 470)), sfx_hit=[sfx("sfx_swoosh.mp3", 0.25, -10)]),
    "w5": hookstyle("v16", "w5_dream_foursome_pick_1", ["Any golfer EVER:", "Trevor's pick #1"],
                    {"style": "sticker", "text": "Any golfer EVER.\nWho goes first?", "cy": 690, "size": 52, "rot": 3},
                    {"file": "song_tspmo.mp3", "start": 0.0, "gain_db": -6}, "slideup", "pip", "pop", mirror=True),
    "w6": hookstyle("v15", "w6_national_treasures_who_pulled", ["National Treasures:", "who did Trevor PULL?"],
                    {"style": "lower", "kicker": "NATIONAL TREASURES RIP", "text": "Guess who just came out", "cy": 1000,
                     "size": 62},
                    {"file": "song_wtf.mp3", "start": 0.0, "gain_db": -6}, "flashblack", "v", "ice",
                    sfx_hit=[sfx("sfx_swoosh.mp3", 0.25, -9)]),
})
