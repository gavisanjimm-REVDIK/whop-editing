"""Set 2: full-screen style, kept simple (inspired by the "THIS ONE SHOT ALMOST STOLE THE TROPHY" edit).

Look: full-bleed 9:16, dark top gradient, "GET POPDARTS FOR CHRISTMAS" revealed by a gold light line,
one 2-line hook over quick intro cuts, camera-flash cuts, slow motion into the landing,
camera flash on the landing, close-up zoom to finish. Barely any other text.
Audio: the reels' own audio only, plus a soft camera-shutter click on each flash (audio="original").

Same footage and fact rules as clips.py. Extra keys:
  camflash   strength of a camera-flash double strobe at the segment start
  blurband   (y0, y1) smears/darkens those source rows (hides the reels' burned-in hook text)
  overlays   hook (lines of runs), mid (short words on the table)
"""

BAND = (170, 440)            # burned-in hook text rows of both reels (first ~5 s)
MAIN_C = (540, 1076)         # framing: players' faces ~y420, target ~y1100 at zoom 1.1
TGT1, TGT2 = (480, 1200), (486, 1200)

W, Y, L = "white", "yellow", "lime"


def hook(d, *lines, size=74):
    return dict(kind="hook", t=0.0, d=d, lines=[list(l) for l in lines], size=size)


def mid(t, d, *runs, size=72):
    return dict(kind="mid", t=t, d=d, runs=list(runs), size=size)


def cut(src, a, b, z=1.1, c=(540, 1000), **kw):
    """Quick intro cut that opens on a camera flash."""
    return dict(src=src, **{"in": a, "out": b}, zoom=z, center=c, camflash=0.6, **kw)


def play(src, a, b, z=(1.1, 1.16), c=(MAIN_C, (520, 1100)), **kw):
    return dict(src=src, **{"in": a, "out": b}, zoom=z, center=c, blurband=BAND, **kw)


def slowmo(src, a, b, speed=0.35):
    return dict(src=src, **{"in": a, "out": b}, speed=speed, zoom=(1.16, 1.3),
                center=((520, 1100), (500, 1150)), blurband=BAND)


def landing(src, a, b, **kw):
    return dict(src=src, **{"in": a, "out": b}, zoom=(1.3, 1.1), center=((500, 1150), (540, 1000)),
                ease="out", camflash=1.0, shake=(6, 3), **kw)


def close_up(src, a, b, target):
    return dict(src=src, **{"in": a, "out": b}, zoom=(1.15, 1.9),
                center=((540, 1100), (target[0], target[1] - 30)))


SIMPLE = dict(layout="full", hook_until=2.4, snow=False, audio="original", sfx_level=0.25)

FULL_CLIPS = {
    # ------------------------------------------------------------------ clip 4
    "red_vs_blue": dict(
        SIMPLE, name="Red Got Close… Blue Had Other Plans 🎯",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            cut("r2", 0.3, 1.2, z=1.6, c=(620, 800), blurband=BAND,
                overlays=[hook(2.4, [("RED", "xred"), (" GOT CLOSE…", W)],
                               [("BLUE", "blue"), (" HAD OTHER PLANS 🎯", W)])]),
            cut("r2", 18.6, 19.4),
            cut("r2", 14.9, 15.6),
            play("r2", 1.6, 5.35, camflash=0.8,
                 overlays=[mid(0.2, 1.6, ("$25,000", L), (" ON THE LINE", W), size=62)]),
            slowmo("r2", 5.35, 6.0),
            landing("r2", 6.0, 8.3),
            dict(src="r2", **{"in": 9.0, "out": 10.4}, zoom=1.05, center=(560, 1000), camflash=0.5),
            close_up("r2", 20.4, 22.4, TGT2),
        ],
    ),
    # ------------------------------------------------------------------ clip 5
    "crowd_lost_it": dict(
        SIMPLE, name="He Hit This With $25,000 On The Line 😱",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            cut("r1", 0.3, 1.2, z=1.6, c=(600, 800), blurband=BAND,
                overlays=[hook(2.4, [("HE HIT THIS WITH", W)],
                               [("$25,000", L), (" ON THE LINE 😱", W)])]),
            cut("r1", 24.8, 25.6),
            cut("r1", 18.5, 19.2),
            play("r1", 2.0, 4.65, z=(1.1, 1.16), c=((540, 1060), (520, 1100)), camflash=0.8),
            slowmo("r1", 4.65, 5.45),
            landing("r1", 5.45, 7.1),
            dict(src="r1", **{"in": 24.7, "out": 26.0}, zoom=(1.0, 1.06), center=(540, 1000), camflash=0.5),
            close_up("r1", 12.6, 14.6, TGT1),
        ],
    ),
    # ------------------------------------------------------------------ clip 6
    "twice": dict(
        SIMPLE, name="It Happened TWICE 😳🎯",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            cut("r1", 25.0, 25.9,
                overlays=[hook(2.4, [("IT HAPPENED", W)], [("TWICE", "xred"), (" 😳", W)], size=88)]),
            cut("r2", 14.9, 15.6),
            cut("r2", 9.1, 9.9, z=1.05, c=(560, 1000)),
            play("r1", 3.2, 4.65, c=((540, 1060), (520, 1100)), camflash=0.8,
                 overlays=[mid(0.1, 1.2, ("#1", "orange"), size=96)]),
            slowmo("r1", 4.65, 5.45, speed=0.4),
            landing("r1", 5.45, 6.8),
            dict(src="r1", **{"in": 24.7, "out": 25.7}, zoom=(1.0, 1.06), center=(540, 1000)),
            play("r2", 3.6, 5.35, camflash=0.8, overlays=[mid(0.1, 1.2, ("#2", "blue"), size=96)]),
            slowmo("r2", 5.35, 6.0),
            landing("r2", 6.0, 7.6),
            dict(src="r2", **{"in": 9.0, "out": 10.3}, zoom=1.05, center=(560, 1000), camflash=0.5),
            close_up("r2", 20.4, 22.4, TGT2),
        ],
    ),
}
