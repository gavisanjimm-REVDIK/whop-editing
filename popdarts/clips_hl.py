"""Set 3: six simple shorts from the 2026 West Coast Wild Card 5-min highlight (landscape 1920x1080 60 fps).

Same simple style as set 2 (full-bleed 9:16, one hook, camera-flash cuts, slow motion into the landing,
the video's own audio only) with the text kept inside the platform safe zone.
The landscape frame is cropped to 9:16: zoom 1.78 = full height; centers are source px.

Facts used, all seen or heard in the highlight:
  - final Mr. T vs Slaymaker shows 11-11 on the scoreboard ("back to all 11s"), then Slaymaker's dart lands
    on top of the target and the scoreboard reads Slaymaker 21, Mr. T 11; lower third "West Coast Wild Card Champion"
  - two fans get a throw at a T-nobber "for $10,000" (host, on mic)
  - "Wiggle Nobber ... really rare play" (host), the blue dart stacked on a dart next to the target
  - Cat Head Kid: "your dad's on the other side of the bracket ... I absolutely want to play him";
    "the father-son championship's out the window" (commentary)
  - Cat Head Dad: "great to come out of that T-nobber first dart, unbelievable" (interview)
Scores, names and quotes are not added beyond these. No results are claimed for the fan throws.
"""

W, Y, L = "white", "yellow", "lime"
UPPER = (500, 620)    # mid text spot over the crowd, above players and the target
LOWER = (500, 1250)   # mid text spot for close shots of people (chest height, away from faces)


def hook(*lines, d=2.4, size=76):
    return dict(kind="hook", t=0.0, d=d, lines=[list(l) for l in lines], size=size)


def mid(t, d, *runs, size=66, pos=UPPER):
    return dict(kind="mid", t=t, d=d, runs=list(runs), size=size, pos=pos)


def s(a, b, z=1.9, c=(960, 560), **kw):
    return dict(src="hl", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def flash(a, b, z=1.9, c=(960, 560), k=0.6, **kw):
    return s(a, b, z, c, camflash=k, **kw)


def slowmo(a, b, z, c, speed=0.5, **kw):
    return s(a, b, z, c, speed=speed, **kw)


def landing(a, b, z, c, speed=0.5, **kw):
    return s(a, b, z, c, speed=speed, camflash=1.0, shake=(6, 3), ease="out", **kw)


SIMPLE = dict(layout="full", hook_until=2.4, snow=False, audio="original", sfx_level=0.25)
TGT = (1000, 720)  # the target on the main wide camera

HL_CLIPS = {
    # -------------------------------------------------------------- 07: tied final, one throw
    "final_tied": dict(
        SIMPLE, name="Tied 11–11 In The Final… Then THIS 🎯",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            s(235.1, 238.0, z=(1.9, 2.05), c=((960, 560), (980, 580)),
              overlays=[hook([("TIED ", W), ("11–11", Y)], [("IN THE FINAL… 😳", W)])]),
            flash(249.2, 251.9, z=(1.9, 2.25), c=((980, 560), (1000, 640)),
                  overlays=[mid(0.1, 1.5, ("ONE THROW", W), (" 🎯", W))]),
            slowmo(252.35, 253.6, z=(2.0, 2.4), c=((1010, 540), (1000, 500))),
            landing(253.6, 254.9, z=(2.4, 2.1), c=((1000, 500), (1000, 520))),
            flash(240.0, 241.9, z=1.78, c=(330, 540), k=0.5),
            flash(243.75, 246.2, z=(1.8, 1.95), c=((880, 540), (900, 520)), k=0.5),
            s(255.3, 255.95, z=1.9, c=(1000, 540)),
            flash(258.3, 260.6, z=(1.8, 1.95), c=((960, 540), (940, 520)), k=0.5,
                  overlays=[mid(0.3, 2.0, ("21–11", Y), (" 🏆", W), size=80, pos=LOWER)]),
        ],
    ),
    # -------------------------------------------------------------- 08: two fans, $10,000 throw
    "ten_k": dict(
        SIMPLE, name="One Throw For $10,000 😳",
        corner_cta="🎄 GET POPDARTS FOR CHRISTMAS",
        segments=[
            s(149.2, 153.4, z=(1.9, 2.1), c=((1200, 540), (1180, 520)),
              overlays=[hook([("ONE THROW", W)], [("FOR ", W), ("$10,000", L), (" 😳", W)])]),
            flash(154.4, 157.9, z=(1.9, 2.1), c=((1000, 560), (1000, 600))),
            slowmo(157.9, 159.5, z=(2.1, 2.6), c=((1000, 620), (1000, 690))),
            landing(159.5, 160.7, z=(2.6, 2.3), c=((1000, 690), (1000, 640))),
            s(162.4, 164.0, z=1.9, c=(1120, 540)),
            flash(213.1, 214.9, z=(1.9, 2.1), c=((980, 560), (1000, 600)),
                  overlays=[mid(0.1, 1.4, ("ROUND 2", Y), (" 👀", W))]),
            slowmo(214.9, 215.8, z=(2.1, 2.6), c=((1000, 620), (1000, 690))),
            landing(215.8, 216.3, z=(2.6, 2.3), c=((1000, 690), (1000, 640))),
            flash(216.4, 218.8, z=1.9, c=(860, 560), k=0.5,
                  overlays=[mid(0.6, 1.8, ("WOULD YOU HIT IT? ", W), ("👇", W), size=60, pos=LOWER)]),
        ],
    ),
    # -------------------------------------------------------------- 09: wiggle nobber
    "wiggle": dict(
        SIMPLE, name="Have You Ever Seen A “Wiggle Nobber”? 🤯",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            s(117.7, 119.4, z=(1.9, 2.0), c=((960, 560), (980, 580)),
              overlays=[hook([("EVER SEEN A", W)], [("“WIGGLE NOBBER”", Y), ("? 🤯", W)], d=2.6)]),
            slowmo(119.4, 120.05, z=(2.0, 2.6), c=((980, 600), (1060, 660)), speed=0.4),
            landing(120.05, 121.4, z=(2.6, 2.8), c=(1060, 660)),
            s(121.4, 123.0, z=(2.8, 3.0), c=((1060, 660), (1060, 670))),
            slowmo(119.9, 121.0, z=(3.0, 3.2), c=(1060, 670), speed=0.35, camflash=0.6,
                   overlays=[mid(0.2, 2.2, ("AGAIN ", W), ("🔁", W), pos=UPPER)]),
            s(121.0, 123.0, z=(1.9, 1.8), c=((980, 580), (960, 560))),
        ],
    ),
    # -------------------------------------------------------------- 10: father and son
    "dad_and_son": dict(
        SIMPLE, name="He Wanted To Face His Dad In The Final 👀",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            s(108.0, 110.4, z=1.78, c=(1020, 540),
              overlays=[hook([("HIS DAD WAS IN", W)], [("THE SAME BRACKET ", W), ("👀", W)])]),
            s(110.4, 115.2, z=(1.8, 2.1), c=((1020, 540), (1180, 500))),
            flash(165.6, 168.6, z=(1.9, 2.0), c=((960, 560), (980, 580)),
                  overlays=[mid(0.1, 1.5, ("THE DAD", Y))]),
            flash(177.0, 179.8, z=(1.8, 1.9), c=((960, 540), (960, 540)), k=0.5),
            flash(187.7, 189.6, z=1.78, c=(330, 540), k=0.5,
                  overlays=[mid(0.3, 1.6, ("NOT THIS TIME ", W), ("💔", W), pos=(500, 960))]),
        ],
    ),
    # -------------------------------------------------------------- 11: first dart T-nobber
    "first_dart": dict(
        SIMPLE, name="His Very First Dart… 😳🎯",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            s(43.9, 44.6, z=(1.9, 2.1), c=((960, 560), (1000, 620)),
              overlays=[hook([("HIS VERY", W)], [("FIRST DART… ", W), ("😳", W)], size=84)]),
            slowmo(44.6, 45.6, z=(2.1, 2.8), c=((1000, 620), (1000, 680)), speed=0.35),
            landing(45.6, 46.5, z=(2.8, 2.0), c=((1000, 680), (960, 580)), speed=1.0,
                    overlays=[mid(0.15, 1.3, ("T-NOBBER", Y), (" 🎯", W), size=84)]),
            flash(49.0, 52.0, z=(1.8, 1.9), c=((900, 540), (920, 540)), k=0.5),
            s(53.0, 55.0, z=1.85, c=(1000, 540)),
            flash(67.0, 71.7, z=(1.8, 2.0), c=((880, 540), (900, 520)), k=0.5),
        ],
    ),
    # -------------------------------------------------------------- 12: champion celebration
    "champion": dict(
        SIMPLE, name="How A Champion Celebrates 🏆",
        corner_cta="🎄 GET POPDARTS FOR CHRISTMAS",
        segments=[
            s(258.3, 260.6, z=(1.85, 1.95), c=((960, 520), (950, 520)),
              overlays=[hook([("HOW A CHAMPION", W)], [("CELEBRATES ", W), ("🏆", W)])]),
            flash(274.2, 276.8, z=(1.85, 2.0), c=((1110, 540), (1100, 520))),
            flash(278.6, 282.4, z=(1.8, 1.95), c=((1090, 520), (1090, 500)), k=0.5,
                  overlays=[mid(0.4, 2.4, ("WILD CARD", Y), (" CHAMPION 🏆", W), size=60, pos=LOWER)]),
            flash(289.4, 291.3, z=(1.9, 2.1), c=((720, 640), (740, 660)), k=0.8),
            flash(292.0, 296.6, z=(1.8, 1.9), c=((900, 540), (880, 520)), k=0.5),
        ],
    ),
}
