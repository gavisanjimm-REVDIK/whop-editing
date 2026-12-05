"""Set 2: full-screen style (inspired by the "THIS ONE SHOT ALMOST STOLE THE TROPHY" edit).

Look: full-bleed 9:16, dark top gradient, "GET POPDARTS FOR CHRISTMAS" revealed by a gold light line
with a green glow (then plain), light snow in the top band, 2-line coloured hook over quick intro cuts,
white flash into the gameplay, small labels pinned to players/darts, red "!" call-outs,
speed ramp into the landing, close-up zoom to finish.

Same footage and fact rules as clips.py. Keys are the same; extra overlay kinds:
  hook (lines of runs), mid (context words on the table), tag (label pinned to a source point,
  dx/dy canvas offset), alert (red circle + "!" pinned to a source point).
  blurband (y0, y1) smears/darkens those source rows (hides the reels' burned-in hook text).
"""

BAND = (170, 440)           # burned-in hook text rows of both reels (first ~5 s)
MAIN_C = (540, 1076)        # framing: players' faces ~y420, target ~y1100 at zoom 1.1
TGT1, TGT2 = (480, 1200), (486, 1200)  # target in reel 1 / reel 2
R2_BLUE, R2_RED = (495, 585), (745, 590)  # heads in reel 2
R1_ORANGE, R1_PURPLE = (480, 585), (729, 560)
R2_RED_DART = (396, 1134)
R1_PURPLE_DART = (510, 1140)
SHIRT_GUY = (651, 990)      # reel 2, fan's ripped shirt (9-10.4 s)

W, Y, L = "white", "yellow", "lime"


def hook(d, *lines, size=72):
    return dict(kind="hook", t=0.0, d=d, lines=[list(l) for l in lines], size=size)


def mid(t, d, *runs, size=64, pos=None):
    o = dict(kind="mid", t=t, d=d, runs=list(runs), size=size)
    if pos:
        o["pos"] = pos
    return o


def tag(t, d, at, text, color=W, dx=0, dy=-80, size=44):
    return dict(kind="tag", t=t, d=d, at=at, runs=[(text, color)], dx=dx, dy=dy, size=size)


def alert(t, d, at, r=60):
    return dict(kind="alert", t=t, d=d, at=at, r=r)


def cut(src, a, b, z=1.15, c=(540, 1000), **kw):
    """Quick intro cut with a whoosh."""
    return dict(src=src, **{"in": a, "out": b}, zoom=z, center=c, flash=0.25,
                sfx=[("whoosh", 0.0, 0.35, {"level": 0.35})], **kw)


def ramp(src, a, b, speed, z, c, overlays=()):
    return dict(src=src, **{"in": a, "out": b}, speed=speed, zoom=z, center=c, blurband=BAND,
                vignette=(0.15, 0.35), sfx=[("riser", 0.0, (b - a) / speed, {"level": 0.6})],
                overlays=list(overlays))


def burst(src, a, b, c, overlays=()):
    return dict(src=src, **{"in": a, "out": b}, zoom=(1.3, 1.1), center=(c, (540, 1000)), ease="out",
                flash=0.75, shake=(10, 3), sfx=[("boom", 0.0, 1.4, {"level": 0.8})], overlays=list(overlays))


def close_up(src, a, b, target, overlays=()):
    return dict(src=src, **{"in": a, "out": b}, zoom=(1.15, 1.9), center=((540, 1100), (target[0], target[1] - 30)),
                overlays=list(overlays))


FULL_CLIPS = {
    # ------------------------------------------------------------------ clip 4
    "red_vs_blue": dict(
        layout="full", hook_until=2.7, sfx_level=0.22,
        name="Red Got Close… Blue Had Other Plans 🎯",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            cut("r2", 0.3, 1.2, z=1.6, c=(620, 800), blurband=BAND,
                overlays=[hook(2.7, [("RED", "xred"), (" GOT ", W), ("CLOSE…", Y), (" 😬", W)],
                               [("BLUE", "blue"), (" HAD ", W), ("OTHER PLANS", L), (" 🎯", W)])]),
            cut("r2", 18.6, 19.5, z=1.1, c=(540, 1000)),
            cut("r2", 14.9, 15.8, z=1.1, c=(540, 1000)),
            # main: real time, labels tell the story
            dict(src="r2", **{"in": 1.6, "out": 3.35}, zoom=1.1, center=MAIN_C, blurband=BAND, flash=0.9,
                 sfx=[("boom", 0.0, 0.8, {"level": 0.4})],
                 overlays=[mid(0.1, 1.5, ("$25,000", L), (" ON THE LINE 💰", W), size=60),
                           tag(0.15, 1.5, R2_RED, "RED 🔴", "xred"), tag(0.15, 1.5, R2_BLUE, "BLUE 🔵", "blue"),
                           tag(1.4, 2.3, R2_RED_DART, "close…", W, dx=-160, dy=-30)]),
            dict(src="r2", **{"in": 3.35, "out": 5.35}, zoom=(1.1, 1.18), center=(MAIN_C, (520, 1100)),
                 blurband=BAND, sfx=[("heartbeat", 0.3, 1.7, {"interval": 0.65, "level": 0.6})],
                 overlays=[tag(0.35, 1.6, R2_RED_DART, "not on top 😬", L, dx=-120, dy=95),
                           mid(0.5, 1.4, ("BLUE'S TURN 👀", W)),
                           alert(0.8, 1.1, R2_BLUE)]),
            ramp("r2", 5.35, 6.0, 0.35, (1.18, 1.3), ((520, 1100), (500, 1150)),
                 overlays=[tag(0.7, 1.15, TGT2, "on top?!", Y, dx=210, dy=-30)]),
            burst("r2", 6.0, 8.3, (500, 1150), overlays=[mid(0.05, 1.4, ("ON TOP. 🎯", L), size=86)]),
            dict(src="r2", **{"in": 9.0, "out": 10.4}, zoom=1.05, center=(560, 1000),
                 overlays=[alert(0.15, 1.2, SHIRT_GUY, r=110)]),
            close_up("r2", 20.4, 22.4, TGT2, overlays=[mid(0.7, 1.3, ("THAT'S A ", W), ("T-NOBBER 🎯", L),
                                                          pos=(540, 1450))]),
        ],
    ),
    # ------------------------------------------------------------------ clip 5
    "crowd_lost_it": dict(
        layout="full", hook_until=2.7, sfx_level=0.22,
        name="He Hit This With $25,000 On The Line 😱",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            cut("r1", 0.3, 1.2, z=1.6, c=(600, 800), blurband=BAND,
                overlays=[hook(2.7, [("HE HIT ", W), ("THIS", Y), (" WITH", W)],
                               [("$25,000", L), (" ON THE LINE", "xred"), (" 😱", W)])]),
            cut("r1", 24.8, 25.7, z=1.1, c=(540, 1000)),
            cut("r1", 18.5, 19.4, z=1.1, c=(540, 1000)),
            dict(src="r1", **{"in": 1.4, "out": 3.4}, zoom=1.1, center=(540, 1060), blurband=BAND, flash=0.9,
                 sfx=[("boom", 0.0, 0.8, {"level": 0.4})],
                 overlays=[mid(0.1, 1.7, ("$25,000", L), (" ON THE LINE 💰", W), size=60),
                           tag(0.15, 1.7, R1_ORANGE, "ORANGE 🟠", "orange"),
                           tag(0.15, 1.7, R1_PURPLE, "PURPLE 🟣", "purple")]),
            dict(src="r1", **{"in": 3.4, "out": 4.65}, zoom=(1.1, 1.16), center=((540, 1060), (520, 1100)),
                 blurband=BAND, sfx=[("heartbeat", 0.0, 1.25, {"interval": 0.6, "level": 0.6})],
                 overlays=[tag(0.0, 1.25, R1_PURPLE_DART, "purple's dart", W, dx=200, dy=-20),
                           mid(0.1, 1.1, ("ORANGE'S TURN 👀", W)),
                           alert(0.45, 0.8, R1_ORANGE)]),
            ramp("r1", 4.65, 5.45, 0.35, (1.16, 1.3), ((520, 1100), (500, 1150)),
                 overlays=[tag(0.75, 0.75, TGT1, "wobble…", Y, dx=200, dy=-30),
                           tag(1.5, 0.79, TGT1, "it stays?!", Y, dx=200, dy=-30)]),
            burst("r1", 5.45, 7.1, (500, 1150), overlays=[mid(0.05, 1.4, ("ON TOP. 🎯", L), size=86)]),
            dict(src="r1", **{"in": 24.7, "out": 26.3}, zoom=(1.0, 1.08), center=(540, 1000),
                 overlays=[mid(0.1, 1.4, ("THE WHOLE ROOM 😭", W), size=70)]),
            close_up("r1", 12.6, 14.6, TGT1, overlays=[mid(0.7, 1.3, ("THAT'S A ", W), ("T-NOBBER 🎯", L),
                                                          pos=(540, 1450))]),
        ],
    ),
    # ------------------------------------------------------------------ clip 6
    "twice": dict(
        layout="full", hook_until=2.7, sfx_level=0.22,
        name="It Happened TWICE 😳🎯",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            cut("r1", 25.0, 25.9, z=1.1, c=(540, 1000),
                overlays=[hook(2.7, [("IT HAPPENED", W)], [("TWICE", "xred"), (" 😳🎯", W)], size=86)]),
            cut("r2", 14.9, 15.8, z=1.1, c=(540, 1000)),
            cut("r2", 9.1, 10.0, z=1.05, c=(560, 1000)),
            # throw 1
            dict(src="r1", **{"in": 3.2, "out": 4.65}, zoom=(1.1, 1.16), center=((540, 1060), (520, 1100)),
                 blurband=BAND, flash=0.9, sfx=[("boom", 0.0, 0.8, {"level": 0.4})],
                 overlays=[mid(0.05, 1.35, ("THROW #1 ", "orange"), ("🟠", W), size=72),
                           tag(0.3, 1.1, TGT1, "target 🎯", W, dx=210, dy=-30)]),
            ramp("r1", 4.65, 5.45, 0.4, (1.16, 1.3), ((520, 1100), (500, 1150)),
                 overlays=[tag(1.0, 1.0, TGT1, "on top?!", Y, dx=200, dy=-30)]),
            burst("r1", 5.45, 6.8, (500, 1150), overlays=[mid(0.05, 1.25, ("T-NOBBER 🎯", L), size=86)]),
            dict(src="r1", **{"in": 24.7, "out": 26.0}, zoom=(1.0, 1.06), center=(540, 1000),
                 overlays=[mid(0.05, 0.7, ("THE ROOM ERUPTS 😭", W)),
                           mid(0.75, 0.55, ("THEN… 👀", Y), size=96)]),
            # throw 2
            dict(src="r2", **{"in": 3.6, "out": 5.35}, zoom=(1.1, 1.18), center=(MAIN_C, (520, 1100)),
                 blurband=BAND, flash=0.8, sfx=[("whoosh", 0.0, 0.4, {"level": 0.4}),
                                                 ("heartbeat", 0.4, 1.35, {"interval": 0.55, "level": 0.6})],
                 overlays=[mid(0.05, 1.6, ("THROW #2 ", "blue"), ("🔵", W), size=72),
                           tag(0.3, 1.4, R2_RED_DART, "red's dart", W, dx=-170, dy=-30)]),
            ramp("r2", 5.35, 6.0, 0.35, (1.18, 1.3), ((520, 1100), (500, 1150)),
                 overlays=[tag(0.7, 1.15, TGT2, "no way…", Y, dx=210, dy=-30)]),
            burst("r2", 6.0, 7.6, (500, 1150), overlays=[mid(0.05, 1.4, ("AGAIN?! ", L), ("🤯", W), size=96)]),
            dict(src="r2", **{"in": 9.0, "out": 10.3}, zoom=1.05, center=(560, 1000),
                 overlays=[alert(0.1, 1.15, SHIRT_GUY, r=110)]),
            close_up("r2", 20.4, 22.4, TGT2, overlays=[mid(0.7, 1.3, ("T-NOBBER ", W), ("#2 🎯", L),
                                                          pos=(540, 1450))]),
        ],
    ),
}
