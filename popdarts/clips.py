"""Edit decision lists for the Popdarts Christmas CTA shorts.

Footage: 2026 West Coast Wildcard, "6. Jhay Edit Deliverables" (Reel 1.mp4, Reel 2.mp4),
from the approved Drive folder in the ClipHouse SOP. Times are seconds in the source.

Segment keys
  src          footage key (see SOURCES)
  in/out       source range;   speed <1 = slow motion, >1 = fast;  reverse = play backwards
  freeze/at    hold the frame at `at` for `freeze` seconds
  zoom         (start, end) zoom on the 1080x1440 box;  center ((x,y) start, (x,y) end) in source px
  ymin         never show source rows above this (crops out the source's burned-in top text)
  shake        (amplitude px, decay/s);  flash  white flash strength at segment start
  vignette     (start, end) edge darkening;  fx ["desat"] for the rewind look
  sfx          [(kind, offset, dur?, {level})]   kinds: heartbeat riser boom whoosh pop
  overlays     [{t, d, runs | text, kind cap|pill|icon}]  t is relative to the segment start
"""

SOURCES = {
    "r1": "footage/reel1.mp4",  # orange vs purple, "PLAYING FOR $25,000"
    "r2": "footage/reel2.mp4",  # blue vs red, "WHAT WOULD YOU DO FOR $25,000?", fan rips shirt
}

TXT = 460  # first source row below the burned-in hook text of both reels


def cap(t, d, *runs, **kw):
    return dict(t=t, d=d, runs=list(runs), **kw)


def watch_this(t, d):
    return dict(kind="pill", t=t, d=d, text="WATCH THIS", bg="yellow", fg="black", pop=True)


def tag(t, d, text):
    return dict(kind="pill", t=t, d=d, text=text, bg="red", fg="white", size=48)


def rewind(d):
    return dict(kind="icon", t=0.0, d=d, runs=[("⏪", "white")], size=170, pop=False)

W, Y = "white", "yellow"

CLIPS = {
    # ------------------------------------------------------------------ clip 1
    "one_throw": dict(
        title=[("One Throw With ", "black"), ("$25,000", "red"), (" On The Line 😳", "black")],
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            # cold open: the payoff first (hook in the first second)
            dict(src="r1", **{"in": 5.50, "out": 6.45}, zoom=(1.3, 1.15), center=((560, 1020), (560, 1000)),
                 ease="out", shake=(16, 4), flash=0.9, sfx=[("boom", 0.0)],
                 overlays=[cap(0.05, 0.9, ("NO WAY ", W), ("🤯", W))]),
            # tape rewind back to the build-up
            dict(src="r1", **{"in": 2.2, "out": 6.45}, speed=6, reverse=True, zoom=1.15,
                 center=(540, 1080), ymin=TXT, fx=["desat"], sfx=[("whoosh", 0.0, 0.7)],
                 overlays=[rewind(0.71)]),
            # build-up: slow push-in, heartbeat, word pops
            dict(src="r1", **{"in": 2.2, "out": 4.60}, zoom=(1.15, 1.32), center=((540, 1080), (520, 1090)),
                 ymin=TXT, vignette=(0.0, 0.35), sfx=[("heartbeat", 0.0, 2.4, {"interval": 0.72})],
                 overlays=[watch_this(0.0, 4.6),
                           cap(0.15, 0.45, ("ONE", W)), cap(0.65, 0.45, ("THROW", W)),
                           cap(1.15, 0.4, ("FOR", W)), cap(1.6, 0.8, ("$25,000", "lime"))]),
            # the throw in slow motion: deep audio, riser, tighter zoom
            dict(src="r1", **{"in": 4.60, "out": 5.45}, speed=0.35, zoom=(1.3, 1.45),
                 center=((520, 1090), (500, 1140)), ymin=TXT, vignette=(0.35, 0.5),
                 sfx=[("riser", 0.0, 2.43), ("heartbeat", 0.0, 2.43, {"interval": 0.95})],
                 overlays=[cap(1.05, 1.38, ("WILL IT STAY?? ", Y), ("😳", W))]),
            # impact: freeze + flash + shake + boom
            dict(src="r1", freeze=0.45, at=5.45, zoom=(1.45, 1.4), center=(500, 1140), ease="out",
                 flash=1.0, shake=(22, 6), sfx=[("boom", 0.0)],
                 overlays=[cap(0.0, 1.7, ("T-NOBBER!! ", Y), ("🎯", W), size=110)]),
            # crowd eruption, real time
            dict(src="r1", **{"in": 5.45, "out": 7.0}, zoom=(1.4, 1.1), center=((500, 1140), (560, 1020)),
                 ease="out", shake=(12, 2.5)),
            dict(src="r1", **{"in": 7.6, "out": 9.6}, zoom=(1.0, 1.08), center=(540, 960), flash=0.35,
                 overlays=[cap(0.2, 1.7, ("THE CROWD ", W), ("😭", W))]),
            dict(src="r1", **{"in": 12.6, "out": 14.4}, zoom=1.1, center=(540, 1080)),
            # ends on the crowd so the loop back to the cold open is seamless
            dict(src="r1", **{"in": 24.7, "out": 26.2}, zoom=(1.0, 1.1), center=(540, 1100)),
        ],
    ),
    # ------------------------------------------------------------------ clip 2
    "shirt_rip": dict(
        title=[("This Throw Made A Fan ", "black"), ("Rip His Shirt", "red"), (" 💀", "black")],
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            dict(src="r2", **{"in": 9.05, "out": 10.25}, zoom=(1.2, 1.05), center=((560, 980), (560, 1000)),
                 ease="out", shake=(14, 4), flash=0.9, sfx=[("boom", 0.0)],
                 overlays=[cap(0.05, 1.15, ("WHY DID HE DO THIS?? ", W), ("💀", W), size=84)]),
            dict(src="r2", **{"in": 4.2, "out": 10.25}, speed=8, reverse=True, zoom=1.15,
                 center=(540, 1080), ymin=TXT, fx=["desat"], sfx=[("whoosh", 0.0, 0.75)],
                 overlays=[rewind(0.76)]),
            dict(src="r2", **{"in": 2.4, "out": 5.25}, zoom=(1.15, 1.32), center=((540, 1080), (520, 1100)),
                 ymin=TXT, vignette=(0.0, 0.35), sfx=[("heartbeat", 0.0, 2.85, {"interval": 0.72})],
                 overlays=[watch_this(0.0, 5.0),
                           cap(0.2, 0.5, ("ALL", W)), cap(0.75, 0.5, ("EYES", W)),
                           cap(1.3, 0.5, ("ON", W)), cap(1.85, 1.0, ("BLUE ", "lime"), ("👀", W))]),
            dict(src="r2", **{"in": 5.25, "out": 6.0}, speed=0.35, zoom=(1.3, 1.45),
                 center=((520, 1100), (490, 1140)), ymin=TXT, vignette=(0.35, 0.5),
                 sfx=[("riser", 0.0, 2.14), ("heartbeat", 0.0, 2.14, {"interval": 0.95})],
                 overlays=[cap(1.0, 1.14, ("IS IT STAYING?? ", Y), ("😳", W))]),
            dict(src="r2", freeze=0.45, at=6.0, zoom=(1.45, 1.4), center=(490, 1140), ease="out",
                 flash=1.0, shake=(22, 6), sfx=[("boom", 0.0)],
                 overlays=[cap(0.0, 1.7, ("T-NOBBER!! ", Y), ("🎯", W), size=110)]),
            dict(src="r2", **{"in": 6.0, "out": 8.0}, zoom=(1.4, 1.08), center=((490, 1140), (540, 1000)),
                 ease="out", shake=(12, 2.5)),
            dict(src="r2", **{"in": 9.0, "out": 10.4}, zoom=1.05, center=(560, 1000), flash=0.35),
            dict(src="r2", **{"in": 12.5, "out": 13.8}, zoom=1.05, center=(540, 1000)),
            dict(src="r2", **{"in": 20.4, "out": 22.4}, zoom=(1.05, 1.2), center=((540, 1100), (520, 1150))),
        ],
    ),
    # ------------------------------------------------------------------ clip 3
    "which_crazier": dict(
        title=[("Which Throw Was ", "black"), ("Crazier?", "red"), (" 🤯", "black")],
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            dict(src="r1", **{"in": 5.40, "out": 5.95}, zoom=1.45, center=(500, 1100), flash=0.9,
                 shake=(16, 5), sfx=[("boom", 0.0)],
                 overlays=[tag(0.0, 0.55, "1"), cap(0.05, 1.1, ("WHICH ONE?? ", W), ("🤯", W))]),
            dict(src="r2", **{"in": 5.95, "out": 6.5}, zoom=1.45, center=(490, 1110), flash=0.9,
                 shake=(16, 5), sfx=[("boom", 0.0)], overlays=[tag(0.0, 0.55, "2")]),
            dict(src="r1", **{"in": 3.4, "out": 4.6}, zoom=(1.2, 1.32), center=((530, 1080), (520, 1090)),
                 ymin=TXT, flash=0.5, vignette=(0.1, 0.35), sfx=[("whoosh", 0.0, 0.5),
                                                                 ("heartbeat", 0.1, 1.1, {"interval": 0.6})],
                 overlays=[tag(0.0, 4.0, "THROW 1")]),
            dict(src="r1", **{"in": 4.6, "out": 5.45}, speed=0.4, zoom=(1.3, 1.45),
                 center=((520, 1090), (500, 1140)), ymin=TXT, vignette=(0.35, 0.5),
                 sfx=[("riser", 0.0, 2.13)]),
            dict(src="r1", freeze=0.35, at=5.45, zoom=(1.45, 1.4), center=(500, 1140), ease="out",
                 flash=1.0, shake=(20, 6), sfx=[("boom", 0.0)],
                 overlays=[cap(0.0, 1.3, ("T-NOBBER!! ", Y), ("🎯", W), size=110)]),
            dict(src="r1", **{"in": 5.45, "out": 6.6}, zoom=(1.4, 1.15), center=((500, 1140), (560, 1020)),
                 ease="out", shake=(10, 2.5)),
            dict(src="r2", **{"in": 4.3, "out": 5.25}, zoom=(1.2, 1.32), center=((530, 1080), (520, 1100)),
                 ymin=TXT, flash=0.5, vignette=(0.1, 0.35), sfx=[("whoosh", 0.0, 0.5),
                                                                 ("heartbeat", 0.1, 0.85, {"interval": 0.6})],
                 overlays=[tag(0.0, 3.2, "THROW 2")]),
            dict(src="r2", **{"in": 5.25, "out": 6.0}, speed=0.4, zoom=(1.3, 1.45),
                 center=((520, 1100), (490, 1140)), ymin=TXT, vignette=(0.35, 0.5),
                 sfx=[("riser", 0.0, 1.88)]),
            dict(src="r2", freeze=0.35, at=6.0, zoom=(1.45, 1.4), center=(490, 1140), ease="out",
                 flash=1.0, shake=(20, 6), sfx=[("boom", 0.0)],
                 overlays=[cap(0.0, 1.3, ("T-NOBBER!! ", Y), ("🎯", W), size=110)]),
            dict(src="r2", **{"in": 6.0, "out": 7.4}, zoom=(1.4, 1.1), center=((490, 1140), (540, 1000)),
                 ease="out", shake=(10, 2.5)),
            dict(src="r2", **{"in": 9.1, "out": 10.0}, zoom=1.05, center=(560, 1000), flash=0.35),
            dict(src="r1", **{"in": 24.7, "out": 26.2}, zoom=(1.0, 1.1), center=(540, 1100),
                 overlays=[cap(0.1, 1.4, ("COMMENT 1 OR 2 ", W), ("👇", W), size=90)]),
        ],
    ),
}
