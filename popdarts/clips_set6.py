"""Set 6: clips from the full ESPN show only (footage/espn/full.mp4, 1920x1080 59.94 fps, 48 min).

Gameplay + suspense: throw -> slow-mo landing -> "who's closest?" -> measure -> answer.
Words are the commentators' own (faster-whisper word timestamps); scores read off the score bug.
Text rows are auto-picked off faces (auto=[y, ...]).
"""
from clips_hl import W, Y, L, SIMPLE, hook, mid
from clips_set5 import auto, TOP, LOW


def e(a, b, z=1.9, c=(960, 540), **kw):
    return dict(src="espn", **{"in": a, "out": b}, zoom=z, center=c, **kw)


S6_CLIPS = {
    # -------------------------------------------------------------- 19: QF1 Cat Head Dad vs Slaymaker, 6:47-7:12
    "ref_not_sure": dict(
        SIMPLE, name="Even The Referee Wasn't Sure 😳",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            e(406.4, 409.0, z=1.9, c=(910, 430),
              overlays=[auto(hook([("EVEN THE ", W), ("REFEREE", Y)], [("WASN'T SURE… ", W), ("😳", W)], d=2.6))]),
            e(409.0, 409.9, z=2.0, c=(960, 490), speed=0.5),
            e(409.9, 410.6, z=2.0, c=(990, 490), speed=0.5, camflash=0.8, shake=(5, 3)),
            e(411.2, 414.7, z=1.9, c=(910, 500),
              overlays=[auto(mid(0.3, 2.6, ("WHO'S CLOSEST? ", W), ("🤔", W), size=62), LOW)]),
            e(418.2, 423.9, z=2.2, c=(975, 500),
              overlays=[auto(mid(2.6, 2.9, ("WAIT FOR IT ", W), ("👀", W), size=62), LOW)]),
            e(426.0, 432.0, z=1.78, c=(1400, 450),
              overlays=[auto(mid(4.9, 1.1, ("ORANGE IT IS ", Y), ("✅", W), size=66), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 20: QF2 Mr. T vs Campbell, 14:06-14:23
    "steal_unbelievable": dict(
        SIMPLE, name="“That Steal Is Unbelievable” 😳",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            e(846.6, 848.2, z=1.9, c=(1000, 430),
              overlays=[auto(hook([("“THAT STEAL IS", W)], [("UNBELIEVABLE” ", Y), ("😳", W)], d=2.6))]),
            e(848.2, 849.0, z=2.0, c=(1010, 490), speed=0.5),
            e(849.0, 849.6, z=2.0, c=(1000, 490), speed=0.5, camflash=0.8, shake=(5, 3)),
            e(849.6, 855.0, z=1.9, c=(1000, 500),
              overlays=[auto(mid(2.5, 2.6, ("MR. T ", Y), ("STEALS IT ", W), ("🔥", W), size=62), LOW)]),
            e(855.6, 860.9, z=1.9, c=(1000, 500),
              overlays=[auto(mid(0.4, 2.6, ("“LESS THAN AN INCH” ", W), ("📏", W), size=56), LOW)]),
            e(861.0, 862.6, z=1.78, c=(1250, 400),
              overlays=[auto(mid(0.0, 1.6, ("COULD YOU HIT THAT? ", W), ("👇", W), size=58), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 21: QF3 Mr. G vs Cat Head Kid, 18:15-18:37
    "back_from_dead": dict(
        SIMPLE, name="Down 7–13… Then This 😳",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            e(1095.0, 1097.4, z=1.78, c=(960, 430),
              overlays=[auto(hook([("DOWN ", W), ("7–13", Y), (" 😳", W)], [("WATCH THIS DART ", W), ("👀", W)], d=2.4))]),
            e(1097.4, 1098.2, z=2.0, c=(960, 490), speed=0.5),
            e(1098.2, 1098.8, z=2.0, c=(990, 490), speed=0.5, camflash=0.8, shake=(5, 3)),
            e(1098.8, 1101.0, z=1.78, c=(960, 480),
              overlays=[auto(mid(0.4, 1.8, ("STEAL BACK? ", W), ("🤔", W), size=62), LOW)]),
            e(1103.8, 1110.0, z=1.78, c=(860, 540),
              overlays=[auto(mid(1.2, 3.0, ("WAIT FOR IT ", W), ("👀", W), size=62), LOW)]),
            e(1112.6, 1115.4, z=2.2, c=(860, 520)),
            e(1115.9, 1116.95, z=1.78, c=(520, 540),
              overlays=[auto(mid(0.0, 1.2, ("“BACK FROM THE DEAD” ", Y), ("😱", W), size=56), LOW)]),
        ],
    ),
}
