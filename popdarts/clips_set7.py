"""Set 7: T-nobbers with a loud crowd ONLY (user rule: both must hold, else skip).

Sources: 2025 National Championship ESPN view (nats), 2026 West Coast full ESPN show (espn),
West Coast table-end reel (r2). Every clip shows a dart landing on top of the target marker and
the arena reaction, with the original audio (crowd + commentary). Facts from commentary/score bug.
"""
from clips_hl import W, Y, L, SIMPLE, hook, mid
from clips_set5 import auto, TOP, LOW


def n(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="nats", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def e(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="espn", **{"in": a, "out": b}, zoom=z, center=c, **kw)


HYPE = dict(SIMPLE, sfx_level=0.2)

S7_CLIPS = {
    # -------------------------------------------------------------- 22: nats semi-final 2, Mr. T vs son Colton
    "dad_vs_son_tnobber": dict(
        HYPE, name="Dad vs Son… Then A T-Nobber 🤯",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            n(1536.4, 1540.0, z=1.78, c=(880, 520),
              overlays=[auto(hook([("DAD ", W), ("vs ", Y), ("SON", W)], [("IN THE SEMI-FINAL ", W), ("😳", W)], d=3.0))]),
            n(1598.6, 1599.05, z=2.0, c=(920, 700), speed=0.5, ain=1539.5),
            n(1599.05, 1599.6, z=2.0, c=(920, 700), speed=0.5, camflash=1.0, shake=(6, 3), ain=1540.3,
              overlays=[auto(mid(0.1, 1.0, ("T-NOBBER! ", Y), ("🎯", W), size=72), LOW)]),
            n(1540.4, 1544.0, z=1.78, c=(880, 520),
              overlays=[auto(mid(0.0, 2.2, ("+10 POINTS ", L), ("🔥", W), size=66), LOW)]),
            n(1544.0, 1550.0, z=1.78, c=(800, 540)),
            n(1550.0, 1554.0, z=1.78, c=(960, 540)),
        ],
    ),
    # -------------------------------------------------------------- 23: nats, Mr. T's second T-nobber same round
    "mrt_again": dict(
        HYPE, name="One T-Nobber Wasn't Enough 😳",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            n(1564.6, 1568.0, z=1.78, c=(700, 520),
              overlays=[auto(hook([("ONE ", W), ("T-NOBBER", Y)], [("WASN'T ENOUGH… ", W), ("😳", W)], d=3.0))]),
            n(1568.0, 1568.6, z=1.78, c=(700, 520), speed=0.5),
            n(1599.7, 1600.55, z=2.0, c=(920, 700), speed=0.5, camflash=1.0, shake=(6, 3), ain=1568.6,
              overlays=[auto(mid(0.3, 1.4, ("AGAIN!! ", Y), ("🎯", W), size=76), LOW)]),
            n(1568.6, 1574.8, z=1.78, c=(700, 520),
              overlays=[auto(mid(0.6, 3.0, ("TWO IN ONE ROUND ", W), ("🤯", W), size=60), LOW)]),
            n(1600.6, 1606.0, z=(2.0, 1.78), c=((920, 700), (700, 540))),
        ],
    ),
    # -------------------------------------------------------------- 24: West Coast QF1, Cat Head Dad first dart
    "first_dart_tnobber": dict(
        HYPE, name="First Dart Of The Match… 🎯",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            e(306.2, 310.2, z=1.78, c=(960, 520),
              overlays=[auto(hook([("FIRST DART ", W), ("OF THE MATCH…", Y)], [("WATCH IT LAND ", W), ("👀", W)], d=3.0))]),
            e(310.2, 310.9, z=2.4, c=(1000, 500), speed=0.5),
            e(310.9, 311.6, z=2.4, c=(1000, 500), speed=0.5, camflash=1.0, shake=(6, 3),
              overlays=[auto(mid(0.2, 1.2, ("T-NOBBER! ", Y), ("🎯", W), size=72), LOW)]),
            e(311.6, 313.2, z=1.9, c=(960, 520)),
            e(315.0, 320.2, z=1.78, c=(760, 540),
              overlays=[auto(mid(0.4, 3.0, ("THE CROWD LOST IT ", W), ("🔊", W), size=58), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 25: West Coast final, 11-11, Rowan's T-nobber
    "final_tnobber": dict(
        HYPE, name="11–11 In The Final… Then A T-Nobber 🏆",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            e(2750.8, 2755.2, z=1.78, c=(900, 520),
              overlays=[auto(hook([("11–11", Y), (" IN THE FINAL", W)], [("RACE TO 21… ", W), ("😳", W)], d=3.2))]),
            e(2781.9, 2782.8, z=2.0, c=(1000, 560), speed=0.5, ain=2755.2),
            e(2782.8, 2783.6, z=2.0, c=(1000, 560), speed=0.5, camflash=1.0, shake=(6, 3), ain=2756.1,
              overlays=[auto(mid(0.2, 1.4, ("T-NOBBER! ", Y), ("🎯", W), size=72), LOW)]),
            e(2760.0, 2768.0, z=1.78, c=(780, 540), ain=2757.0),
            e(2800.2, 2803.0, z=1.78, c=(920, 540),
              overlays=[auto(mid(0.3, 2.4, ("NEW CHAMPION ", Y), ("🏆", W), size=66), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 26: same final from the table end + crowd
    "table_end_tnobber": dict(
        HYPE, name="Watch The Crowd When It Lands 🔊",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            dict(src="r2", **{"in": 1.2, "out": 5.35}, zoom=(1.2, 1.36), center=((540, 1180), (500, 1180)),
                 overlays=[auto(hook([("WATCH THE ", W), ("CROWD", Y)], [("WHEN IT LANDS ", W), ("🔊", W)], d=3.0))]),
            dict(src="r2", **{"in": 5.35, "out": 6.0}, speed=0.35, zoom=1.45, center=(490, 1140)),
            dict(src="r2", **{"in": 6.0, "out": 8.4}, zoom=(1.45, 1.1), center=((490, 1140), (540, 1040)),
                 camflash=1.0, shake=(6, 3),
                 overlays=[auto(mid(0.1, 1.4, ("T-NOBBER! ", Y), ("🎯", W), size=72), LOW)]),
            dict(src="r2", **{"in": 9.0, "out": 11.0}, zoom=1.05, center=(560, 1000)),
            dict(src="r2", **{"in": 11.0, "out": 14.0}, zoom=1.05, center=(540, 1000),
                 overlays=[auto(mid(0.8, 2.2, ("WOULD YOU DO THAT? ", W), ("👇", W), size=56), LOW)]),
        ],
    ),
}
