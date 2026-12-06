"""Set 5: gameplay-first shorts. Throw -> slow-mo landing -> "who's closer?" at the table.

POV phone clips are 120 fps portrait (1376x1824), so slow-mo down to 0.25x uses real frames.
Hook/mid text uses auto=[y, ...]: the renderer samples the frames, finds faces and takes the
first y where the words sit off every face (see make_short.place_auto).
"""
from clips_hl import W, Y, L, SIMPLE, hook, mid

O = "orange"
TOP, LOW = [530, 460, 700, 1250], [1300, 1150, 530]   # preferred text rows, first face-free wins


def auto(ov, rows=TOP):
    ov["auto"] = rows
    return ov


def p(src, a, b, z=1.06, c=(688, 912), **kw):
    return dict(src=src, **{"in": a, "out": b}, zoom=z, center=c, **kw)


def hs(a, b, z=1.9, c=(960, 560), **kw):
    return dict(src="hl", **{"in": a, "out": b}, zoom=z, center=c, **kw)


S5_CLIPS = {
    # -------------------------------------------------------------- 16: orange vs red, POV at the table
    "who_closer": dict(
        SIMPLE, name="Which Dart Is Closer? 👀",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            p("p6", 12.9, 13.95, z=1.1, c=(640, 900), speed=0.5,
              overlays=[auto(hook([("WATCH THE ", W), ("ORANGE", O), (" DART ", W), ("👀", W)], d=2.4))]),
            p("p6", 13.95, 14.6, z=1.3, c=(830, 1150), speed=0.25, camflash=1.0, shake=(6, 3)),
            p("p6", 21.0, 23.4, z=(1.06, 1.25), c=((760, 912), (760, 1100)),
              overlays=[auto(mid(0.3, 2.0, ("SO… WHO'S CLOSER? ", W), ("🤔", W), size=62), LOW)]),
            p("p6", 23.4, 25.3, z=1.5, c=(740, 1184)),
            p("p6", 25.3, 26.6, z=1.5, c=(740, 1184), speed=0.5,
              overlays=[auto(mid(0.6, 2.0, ("ORANGE", O), (" OR ", W), ("RED", "red"), ("? 👇", W), size=66), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 17: black dart lands by the target
    "black_or_blue": dict(
        SIMPLE, name="Black Or Blue? 🎯",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            p("p4", 9.4, 10.0, z=1.06, c=(620, 912), speed=0.5,
              overlays=[auto(hook([("ONE THROW…", W)], [("WATCH IT LAND ", W), ("👀", W)], d=2.4))]),
            p("p4", 10.0, 10.55, z=(1.2, 1.4), c=((760, 1050), (860, 1180)), speed=0.35),
            p("p4", 10.55, 11.0, z=1.4, c=(860, 1180), speed=0.25, camflash=1.0, shake=(6, 3)),
            p("p4", 15.6, 17.0, z=1.15, c=(700, 1000), speed=0.5,
              overlays=[auto(mid(0.3, 2.4, ("HOW CLOSE IS THAT? ", W), ("😳", W), size=62), LOW)]),
            p("p4", 17.5, 20.8, z=1.06, c=(700, 912),
              overlays=[auto(mid(1.2, 2.1, ("BLACK", W), (" OR ", Y), ("BLUE", "blue"), ("? 👇", W), size=66), LOW)]),
        ],
    ),
    # -------------------------------------------------------------- 18: semi-final, down 14-20
    "down_14_20": dict(
        SIMPLE, name="Down 14–20 In The Semi-Final 😳",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            hs(165.6, 168.6, z=1.9, c=(980, 480),
               overlays=[auto(hook([("SEMI-FINAL. ", W), ("DOWN ", W), ("14–20", Y), (" 😳", W)], d=2.6, size=70))]),
            hs(168.6, 169.1, z=2.2, c=(800, 470), speed=0.5,
               overlays=[auto(mid(0.0, 1.0, ("“FOR HIS TOURNAMENT LIFE”", W), size=50), LOW)]),
            hs(169.1, 169.75, z=2.0, c=((800, 480), (700, 500)), speed=0.3,
               overlays=[auto(mid(0.1, 2.0, ("WAIT FOR IT ", W), ("👀", W), size=62), LOW)]),
            hs(169.75, 170.15, z=2.0, c=(700, 500), speed=0.25, camflash=1.0, shake=(6, 3)),
            dict(src="hl", freeze=1.6, at=170.1, zoom=2.0, center=(700, 500),
                 overlays=[auto(mid(0.0, 1.6, ("WOULD YOU HANDLE THAT? ", W), ("👇", W), size=58), LOW)]),
        ],
    ),
}
