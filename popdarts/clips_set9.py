"""Set 9: same verified T-nobber + loud-crowd moments, with punchier on-screen text and stronger hooks.

Hooks open on a frozen/slow-mo dart (visual tension from frame 0) with a bold 2-line claim.
All claims come from commentary / score bug:
- nats semi 2: Mr. T hit T-nobbers vs his 13-year-old son Colton; Colton came back to win 21-18.
- nats: Mr. T's second T-nobber came in the same round ("one more dart for that triple knobber").
- WC final: 11-11 race to 21, Rowan Slaymaker T-nobber, "Mr. T, ball's in your court", new champion.
- WC QF1: Cat Head Dad's first dart of the match = T-nobber, crowd erupts.
"""
from clips_hl import W, Y, L, SIMPLE, hook, mid
from clips_set5 import auto, TOP, LOW


def n(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="nats", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def e(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="espn", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def frz(src, at, d, z, c, **kw):
    return dict(src=src, freeze=d, at=at, **{"in": at, "out": at + 0.1}, zoom=z, center=c, **kw)


HYPE = dict(SIMPLE, sfx_level=0.18)
BIG = 84

S9_CLIPS = {
    # -------------------------------------------------------------- 31: dad T-nobbers his son... son wins 21-18
    "son_still_won": dict(
        HYPE, name="He T-Nobbered His Own Son… 😈",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            frz("nats", 1599.0, 1.3, (2.0, 2.15), ((920, 700), (920, 700)), fx=["dim"], sfx=[("tick", 0.0)],
                overlays=[auto(hook([("DAD ", W), ("vs ", Y), ("SON.", W)], [("NO MERCY. ", Y), ("😈", W)],
                                    d=2.6, size=BIG))]),
            n(1599.0, 1599.6, z=2.15, c=(920, 700), speed=0.5, camflash=1.0, shake=(6, 3), ain=1540.1),
            n(1540.4, 1543.2, z=1.78, c=(880, 540),
              overlays=[auto(mid(0.0, 1.6, ("T-NOBBER! ", Y), ("+10 ", L), ("🎯", W), size=74), LOW)]),
            n(1806.0, 1809.6, z=1.78, c=(700, 560), flash=0.7, ain=1802.0, sfx=[("whoosh", 0.0, 0.5)],
              overlays=[auto(mid(0.0, 1.4, ("BUT… ", W), ("👀", W), size=76), LOW),
                        auto(mid(1.4, 2.2, ("SON WINS ", Y), ("21–18 ", W), ("🤯", W), size=76), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 32: two T-nobbers, one round
    "two_one_round": dict(
        HYPE, name="Two T-Nobbers. One Round. 🤯",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            n(1598.6, 1599.6, z=2.0, c=(920, 700), speed=0.5, ain=1539.6,
              overlays=[auto(hook([("TWO ", Y), ("T-NOBBERS.", W)], [("ONE ROUND. ", Y), ("🤯", W)], d=2.0, size=BIG))]),
            n(1599.6, 1600.1, z=2.0, c=(920, 700), camflash=1.0, ain=1540.4,
              overlays=[auto(mid(0.0, 0.9, ("ONE… ", Y), ("🎯", W), size=88), LOW)]),
            n(1599.7, 1600.55, z=2.2, c=(920, 700), speed=0.5, ain=1568.0, flash=0.8, sfx=[("whoosh", 0.0, 0.5)]),
            n(1600.55, 1601.1, z=2.2, c=(920, 700), camflash=1.0, shake=(6, 3), ain=1568.8,
              overlays=[auto(mid(0.0, 1.2, ("TWO!! ", Y), ("🎯🎯", W), size=88), LOW)]),
            n(1569.3, 1574.0, z=1.78, c=(700, 520),
              overlays=[auto(mid(0.4, 2.6, ("ARENA = ", W), ("GONE ", Y), ("🔊", W), size=66), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 33: WC final, T-nobber then Mr. T must answer
    "title_shot": dict(
        HYPE, name="11–11. Title On The Line. 🏆",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            frz("espn", 2782.6, 1.3, (2.0, 2.15), ((1000, 560), (1000, 570)), fx=["dim"], sfx=[("tick", 0.0)],
                overlays=[auto(hook([("11–11. ", Y), ("TITLE ON", W)], [("THE LINE… ", W), ("🏆", W)],
                                    d=2.6, size=BIG))]),
            e(2782.6, 2783.6, z=2.15, c=(1000, 570), speed=0.4, ain=2755.2),
            e(2755.5, 2756.3, z=1.9, c=(900, 560), camflash=1.0, shake=(6, 3),
              overlays=[auto(mid(0.6, 1.4, ("T-NOBBER! ", Y), ("🎯", W), size=74), LOW)]),
            e(2760.8, 2763.0, z=1.78, c=(780, 540), ain=2756.3),
            e(2791.0, 2797.0, z=(1.78, 2.0), c=((960, 540), (960, 470)), sfx=[("whoosh", 0.0, 0.5)],
              overlays=[auto(mid(0.2, 3.0, ("MR. T NEEDS ", W), ("AN ANSWER… ", Y), ("😬", W), size=62), LOW)]),
            e(2799.6, 2803.0, z=1.78, c=(920, 560), flash=0.7,
              overlays=[auto(mid(0.6, 2.6, ("NEW CHAMPION ", Y), ("🏆", W), size=74), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 34: first dart, two angles
    "no_warmup": dict(
        HYPE, name="First Dart. No Warm-Up. 😳",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            e(308.6, 310.9, z=(1.9, 2.4), c=((960, 540), (1000, 500)), ease="in",
              overlays=[auto(hook([("FIRST DART. ", Y)], [("NO WARM-UP. ", W), ("😳", W)], d=2.0, size=BIG))]),
            e(310.9, 311.6, z=2.4, c=(1000, 500), speed=0.5, camflash=1.0, shake=(6, 3),
              overlays=[auto(mid(0.2, 1.2, ("T-NOBBER! ", Y), ("🎯", W), size=76), LOW)]),
            dict(src="r1", **{"in": 4.867, "out": 5.45}, speed=0.35, zoom=1.6, center=(495, 1320), ymin=460,
                 flash=0.8, sfx=[("whoosh", 0.0, 0.5)],
                 overlays=[auto(mid(0.0, 1.6, ("SAME DART. ", W), ("TABLE VIEW ", Y), ("👀", W), size=58), LOW)]),
            dict(src="r1", **{"in": 5.45, "out": 6.1}, zoom=(1.85, 1.6), center=((495, 1300), (495, 1320)),
                 ymin=460, camflash=0.8),
            e(316.8, 320.2, z=1.78, c=(760, 540), flash=0.6,
              overlays=[auto(mid(0.3, 2.4, ("CROWD: ", W), ("DESTROYED ", Y), ("🔊", W), size=64), LOW)]),
        ],
    ),
}
