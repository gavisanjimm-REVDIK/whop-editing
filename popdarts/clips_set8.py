"""Set 8: same verified T-nobber + loud-crowd moments as set 7, cut differently.

Each clip changes the angle order, the transition and the (simple) sfx so no two feel alike:
27 crowd-first cold open + tape rewind + freeze (whoosh, tick)
28 table-end angle (r1) + zoom punch + white flash (boom)
29 table-cam replay led, white-flash cuts between angles (whoosh)
30 frozen overhead open + reverse rewind + slow push-in (tick, whoosh)
Audio stays original (crowd + commentary); sfx are short and low.
"""
from clips_hl import W, Y, L, SIMPLE, hook, mid
from clips_set5 import auto, TOP, LOW

TXT = 460  # first row below the burned-in text of the reels


def n(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="nats", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def e(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="espn", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def frz(src, at, d, z, c, **kw):
    return dict(src=src, freeze=d, at=at, **{"in": at, "out": at + 0.1}, zoom=z, center=c, **kw)


HYPE = dict(SIMPLE, sfx_level=0.18)

S8_CLIPS = {
    # -------------------------------------------------------------- 27: Mr. T, crowd first then rewind
    "crowd_first_tnobber": dict(
        HYPE, name="Why Is The Whole Arena Screaming? 🔊",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            n(1540.4, 1542.6, z=1.9, c=(820, 620),
              overlays=[auto(hook([("WHY IS THE ARENA ", W)], [("SCREAMING? ", Y), ("🔊", W)], d=2.2))]),
            n(1536.6, 1542.6, z=1.78, c=(880, 520), reverse=True, speed=4.0, gain=-10,
              sfx=[("whoosh", 0.0, 0.7)],
              overlays=[auto(mid(0.0, 1.4, ("REWIND ", W), ("⏪", W), size=58), LOW)]),
            n(1536.6, 1540.0, z=1.78, c=(880, 520)),
            n(1598.6, 1599.45, z=2.0, c=(920, 700), speed=0.5, ain=1539.5),
            frz("nats", 1599.5, 0.9, 2.1, (920, 700), fx=["dim"], sfx=[("tick", 0.0)],
                overlays=[auto(mid(0.05, 0.85, ("ON TOP?! ", Y), ("😳", W), size=70), LOW)]),
            n(1599.5, 1600.0, z=2.1, c=(920, 700), flash=0.8, ain=1540.4,
              overlays=[auto(mid(0.0, 1.0, ("T-NOBBER! ", Y), ("🎯", W), size=72), LOW)]),
            n(1540.9, 1543.4, z=1.78, c=(880, 540),
              overlays=[auto(mid(0.6, 2.4, ("DAD vs SON ", W), ("SEMI-FINAL", Y), size=58), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 28: Cat Head Dad from the table end (r1)
    "table_side_first_dart": dict(
        HYPE, name="Table-Side View Of A T-Nobber 👀",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            dict(src="r1", **{"in": 2.6, "out": 4.65}, zoom=(1.4, 1.5), center=((540, 1320), (505, 1330)), ymin=TXT,
                 overlays=[auto(hook([("TABLE-SIDE VIEW", Y)], [("WATCH IT LAND ", W), ("👀", W)], d=2.0))]),
            dict(src="r1", **{"in": 4.65, "out": 5.45}, speed=0.35, zoom=(1.5, 1.6), center=((505, 1330), (495, 1320)),
                 ymin=TXT),
            dict(src="r1", **{"in": 5.45, "out": 6.1}, zoom=(1.85, 1.6), center=((495, 1300), (495, 1320)), ease="out",
                 flash=0.9, ymin=TXT, sfx=[("boom", 0.0, 1.0, {"level": 0.5})],
                 overlays=[auto(mid(0.05, 1.3, ("T-NOBBER! ", Y), ("🎯", W), size=74), LOW)]),
            dict(src="r1", **{"in": 7.6, "out": 9.6}, zoom=(1.0, 1.08), center=(540, 960), ymin=TXT,
                 overlays=[auto(mid(0.3, 1.7, ("LISTEN TO THAT CROWD ", W), ("🔊", W), size=56), LOW)]),
            e(311.6, 314.2, z=1.9, c=(960, 520)),
        ],
    ),
    # -------------------------------------------------------------- 29: final, table-cam led, white-flash cuts
    "final_tablecam_first": dict(
        HYPE, name="11–11 In The Final. One Dart… 🏆",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            e(2781.6, 2782.6, z=2.0, c=(1000, 560), speed=0.5, ain=2753.2,
              overlays=[auto(hook([("11–11", Y), (" IN THE FINAL", W)], [("ONE DART… ", W), ("😳", W)], d=2.4))]),
            e(2782.6, 2783.6, z=(2.0, 2.3), c=((1000, 560), (1000, 580)), speed=0.35, ain=2754.6),
            e(2755.5, 2756.3, z=1.9, c=(900, 560), flash=0.9,
              sfx=[("whoosh", 0.0, 0.5)],
              overlays=[auto(mid(0.75, 1.4, ("T-NOBBER! ", Y), ("🎯", W), size=72), LOW)]),
            e(2760.8, 2763.8, z=1.78, c=(780, 540), flash=0.6, ain=2756.3, sfx=[("whoosh", 0.0, 0.5)]),
            e(2800.2, 2803.0, z=1.78, c=(920, 540), flash=0.6, sfx=[("whoosh", 0.0, 0.5)],
              overlays=[auto(mid(0.3, 2.4, ("NEW CHAMPION ", Y), ("🏆", W), size=66), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 30: Mr. T's 2nd, frozen overhead open
    "frozen_overhead_again": dict(
        HYPE, name="Pause… Is That Dart On Top? 😳",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            frz("nats", 1600.5, 2.2, (2.0, 2.15), ((920, 700), (920, 700)), fx=["dim"],
                sfx=[("tick", 0.0)],
                overlays=[auto(hook([("IS THAT DART ", W)], [("ON TOP? ", Y), ("😳", W)], d=2.2))]),
            n(1600.5, 1600.5 + 3.0, z=2.0, c=(920, 700), reverse=True, speed=3.0, gain=-12,
              sfx=[("whoosh", 0.0, 0.6)]),
            n(1598.9, 1599.7, z=2.0, c=(920, 700), speed=0.5, ain=1567.8),
            n(1599.7, 1600.55, z=2.0, c=(920, 700), speed=0.5, ain=1568.6, flash=0.7,
              overlays=[auto(mid(0.2, 1.4, ("AGAIN!! ", Y), ("🎯", W), size=76), LOW)]),
            n(1568.6, 1574.0, z=1.78, c=(700, 520),
              overlays=[auto(mid(0.8, 2.2, ("HIS 2ND OF THE ROUND ", W), ("🤯", W), size=56), LOW)]),
        ],
    ),
}
