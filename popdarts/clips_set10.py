"""Set 10: clear gameplay first (wide throw -> clear landing angle -> crowd), one short text at a time,
and every champion story ends on proof of the win (trophy / bucket of Popdarts dumped on the winner).

Facts (commentary, score bug, chyron):
- WC final: 11-11 race to 21; Rowan Slaymaker T-nobber; "Mr. T, ball's in your court"; "We have a new champion";
  chyron "Slaymaker - West Coast Wild Card Champion"; trophy, bucket of Popdarts dumped, lifted up.
- Nats semi 2: Mr. T T-nobber vs son Colton (13); Colton wins 21-18; Colton wins the championship
  ($6,000 check + trophy, dad dumps a box of Popdarts on him).
- WC QF1: Cat Head Dad's first dart of the match = T-nobber (10 points for landing on top).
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

S10_CLIPS = {
    # -------------------------------------------------------------- 35: WC final, clear throw -> trophy + dump
    "final_to_trophy": dict(
        HYPE, name="11–11. First To 21 Wins. 🏆",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            e(2751.0, 2754.6, z=1.78, c=(900, 540),
              overlays=[auto(hook([("11–11. ", Y), ("FIRST TO 21", W)], [("WINS IT ALL ", W), ("🏆", W)], d=3.2))]),
            e(2754.6, 2756.2, z=(1.78, 2.0), c=((900, 540), (900, 580)), speed=0.6),
            e(2782.9, 2783.3, z=2.0, c=(1000, 560), speed=0.5, ain=2756.2),
            e(2783.3, 2784.4, z=2.0, c=(1000, 560), camflash=1.0, shake=(6, 3), ain=2756.6,
              overlays=[auto(mid(0.0, 1.6, ("ON TOP = ", W), ("10 POINTS ", Y), ("🎯", W), size=64), LOW)]),
            e(2760.8, 2763.0, z=1.78, c=(780, 540), ain=2757.7),
            e(2791.0, 2796.5, z=(1.78, 2.0), c=((960, 540), (960, 470)), sfx=[("whoosh", 0.0, 0.5)],
              overlays=[auto(mid(0.3, 2.8, ("MR. T'S ", W), ("LAST CHANCE… ", Y), ("😬", W), size=60), LOW)]),
            e(2799.6, 2801.4, z=1.78, c=(960, 560)),
            e(2822.6, 2828.0, z=1.78, c=(1010, 540), drop=440, flash=0.7,
              overlays=[auto(mid(0.4, 3.0, ("CHAMPION ", Y), ("🏆", W), size=78), LOW)]),
            e(2829.0, 2832.0, z=1.78, c=(1010, 540), drop=440),
        ],
    ),
    # -------------------------------------------------------------- 36: dad vs son -> son wins it all
    "son_takes_trophy": dict(
        HYPE, name="Dad vs His 13-Year-Old Son 😳",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            n(1536.4, 1540.4, z=1.78, c=(880, 560),
              overlays=[auto(hook([("DAD ", W), ("vs ", Y), ("13-YEAR-OLD SON", W)], d=3.4))]),
            n(1598.6, 1599.5, z=1.9, c=(920, 680), speed=0.6, ain=1539.8),
            frz("nats", 1599.5, 0.7, 2.05, (920, 680), sfx=[("tick", 0.0)]),
            n(1599.5, 1600.3, z=2.05, c=(920, 680), flash=0.9, ain=1540.4,
              overlays=[auto(mid(0.0, 1.6, ("DART ON TOP = ", W), ("10 PTS ", Y), ("🎯", W), size=60), LOW)]),
            n(1541.0, 1543.2, z=1.78, c=(880, 540)),
            n(1806.0, 1809.6, z=1.78, c=(700, 560), ain=1802.0, flash=0.6, sfx=[("whoosh", 0.0, 0.5)],
              overlays=[auto(mid(0.3, 3.0, ("SON WINS ", Y), ("21–18 ", W), ("😳", W), size=70), LOW)]),
            n(2713.0, 2721.0, z=1.78, c=(1000, 560), drop=440, flash=0.6,
              overlays=[auto(mid(4.0, 3.6, ("13-YEAR-OLD ", W), ("CHAMPION ", Y), ("🏆", W), size=64), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 37: first dart, broadcast -> table view
    "first_dart_two_views": dict(
        HYPE, name="His First Dart Of The Match… 🎯",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            e(306.2, 310.9, z=1.78, c=(960, 540),
              overlays=[auto(hook([("HIS FIRST DART ", Y)], [("OF THE MATCH… ", W), ("👀", W)], d=3.2))]),
            dict(src="r1", **{"in": 4.65, "out": 5.45}, speed=0.4, zoom=(1.5, 1.7), center=((505, 1320), (495, 1320)),
                 ymin=460),
            dict(src="r1", **{"in": 5.45, "out": 6.1}, zoom=(2.0, 1.6), center=((495, 1300), (495, 1320)), ease="out",
                 ymin=460, flash=0.6, sfx=[("boom", 0.0, 1.0, {"level": 0.5})],
                 overlays=[auto(mid(0.0, 1.6, ("STUCK ON TOP ", Y), ("🎯", W), size=70), LOW)]),
            e(311.6, 313.2, z=1.9, c=(960, 520)),
            e(316.8, 320.2, z=1.78, c=(760, 540),
              overlays=[auto(mid(0.4, 2.4, ("THAT'S A ", W), ("T-NOBBER ", Y), ("🔊", W), size=62), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 38: final from the table end -> lifted up
    "table_end_to_trophy": dict(
        HYPE, name="The Title Dart From The Table End 🏆",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            dict(src="r2", **{"in": 2.4, "out": 5.35}, zoom=(1.2, 1.36), center=((540, 1180), (500, 1180)), ymin=460,
                 overlays=[auto(hook([("THE CHAMPIONSHIP ", W)], [("DART… ", Y), ("😳", W)], d=2.6))]),
            dict(src="r2", **{"in": 5.35, "out": 5.9}, speed=0.4, zoom=1.45, center=(490, 1140), ymin=460),
            frz("r2", 5.9, 0.6, 1.5, (490, 1140), ymin=460, sfx=[("tick", 0.0)]),
            dict(src="r2", **{"in": 5.9, "out": 8.2}, zoom=(1.5, 1.1), center=((490, 1140), (540, 1040)), ymin=460,
                 sfx=[("pop", 0.1, 0.12, {"level": 0.6})],
                 overlays=[auto(mid(0.1, 1.6, ("RIGHT ON TOP ", Y), ("🎯", W), size=70), LOW)]),
            e(2826.0, 2828.4, z=1.78, c=(1010, 540), drop=440, flash=0.7,
              overlays=[auto(mid(0.2, 2.2, ("NEW CHAMPION ", Y), ("🏆", W), size=72), LOW)]),
            e(2829.0, 2833.2, z=1.78, c=(1010, 540), drop=440),
        ],
    ),
}
