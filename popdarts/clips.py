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
  vignette     (start, end) edge darkening;  fx ["vhs"] grey tape rewind, ["dim"] tension freeze
  sfx          [(kind, offset, dur?, {level})]   kinds: heartbeat riser boom whoosh pop tick
  overlays     t is relative to the segment start, d is the duration:
               cap  = big word pop;  narr = story line in a white box (on-screen narration)
               pill = tag;  osd = VCR text;  ring = pulsing ring around a source-pixel point

Narration is on-screen text only: the SOP does not allow AI voice-over.
Only facts visible/audible in the reels are stated: the event (West Coast Wildcard),
"$25,000" (the reels' own hook text), T-nobber and +10 (the reels' own score labels).
"""

SOURCES = {
    "r1": "footage/reel1.mp4",  # orange vs purple, "PLAYING FOR $25,000"
    "r2": "footage/reel2.mp4",  # blue vs red, "WHAT WOULD YOU DO FOR $25,000?", fan rips shirt
    "hl": "footage/src/hl5.mp4",  # 2026 West Coast Wild Card 5-min highlight (Ryan longform), 1920x1080 60 fps
    "p6": "footage/pov/1j697l3l3RXBRaET5gZ99lXsUoWyiT2Ez.mp4",   # POV orange vs red (120 fps)
    "espn": "footage/espn/full.mp4",
    "nats": "footage/nats/espn.mov",   # 2025 National Championship, ESPN view (47 min)   # full ESPN show, West Coast Wild Card 2026 (48 min)
    "p4": "footage/pov/1LcyIiCUeo0gq2TXxRk1-GYwpPcZQNH5h.mp4",   # POV blue #10 vs yellow/black (120 fps)
}

TXT = 460              # first source row below the burned-in hook text of both reels
TARGET = (488, 1188)   # the orange target, source px (same camera in both reels)
RED_DART = (400, 1140)  # red's dart next to the target in reel 2
CAP_HI = (540, 240 + 1060)   # big caption spot used when a narration line sits under it
COUNT_POS = (860, 240 + 800)  # countdown digits, on the empty table right of the target

W, Y = "white", "yellow"


def cap(t, d, *runs, **kw):
    return dict(t=t, d=d, runs=list(runs), **kw)


def big(t, d, text, color=Y, size=82, **kw):
    """Big caption above the narration line."""
    return dict(t=t, d=d, runs=[(text, color)], pos=CAP_HI, size=size, **kw)


def narr(t, d, text, *hl):
    return dict(kind="narr", t=t, d=d, text=text, hl=hl)


def pill(t, d, text, bg="yellow", fg="black", size=48):
    return dict(kind="pill", t=t, d=d, text=text, bg=bg, fg=fg, size=size)


def ring(t, d, at=TARGET, color="yellow", r=90, label=None, side=1):
    return dict(kind="ring", t=t, d=d, at=at, color=color, r=r, label=label, side=side)


def osd(t, d, text):
    return dict(kind="osd", t=t, d=d, text=text, pop=False)


def countdown(t, step=0.7):
    caps = [dict(t=t + i * step, d=step, runs=[(n, Y)], size=230, pos=COUNT_POS, pop_level=0.0)
            for i, n in enumerate("321")]
    ticks = [("tick", t + i * step) for i in range(3)]
    return caps, ticks


def rewind(src, a, b, dur, **kw):
    """Grey VHS rewind from b back to a, lasting `dur` seconds."""
    return dict(src=src, **{"in": a, "out": b}, speed=(b - a) / dur, reverse=True, fx=["vhs"],
                sfx=[("whoosh", 0.0, dur, {"level": 0.6})], overlays=[osd(0.0, dur, "◀◀ REWIND")], **kw)


def mid_air_freeze(src, at, dur, z=(1.3, 1.42), c=((505, 1110), (495, 1140)), extra=(), sfx=()):
    return dict(src=src, freeze=dur, at=at, zoom=z, center=c, ymin=TXT, fx=["dim"], vignette=(0.45, 0.6),
                sfx=[("heartbeat", 0.0, dur, {"interval": 0.5}), ("riser", 0.0, dur + 0.3, {"level": 0.5})]
                + list(sfx),
                overlays=[ring(0.0, dur)] + list(extra))


def impact(src, at, text="T-NOBBER!! 🎯", c=(495, 1140)):
    return dict(src=src, freeze=0.45, at=at, zoom=(1.45, 1.4), center=c, ease="out",
                flash=1.0, shake=(22, 6), sfx=[("boom", 0.0)],
                overlays=[big(0.0, 1.6, text, size=110)])


def guess_freeze(src, at, line, z=(1.3, 1.42), c=((505, 1110), (495, 1140))):
    caps, ticks = countdown(0.0)
    return mid_air_freeze(src, at, 2.1, z=z, c=c, sfx=ticks,
                          extra=[pill(0.0, 2.1, "STICK OR MISS? 🤔", size=56), narr(0.0, 2.1, *line), *caps])


CLIPS = {
    # ------------------------------------------------------------------ clip 1
    "one_throw": dict(
        title=[("One Throw With ", "black"), ("$25,000", "red"), (" On The Line 😳", "black")],
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            # HOOK: stakes + question in the first second
            dict(src="r1", **{"in": 5.50, "out": 6.60}, zoom=(1.3, 1.15), center=((560, 1020), (560, 1000)),
                 ease="out", shake=(16, 4), flash=0.9, sfx=[("boom", 0.0)],
                 overlays=[pill(0.0, 1.1, "$25,000 THROW 💰", bg="red", fg="white"),
                           narr(0.05, 1.05, "Why is this whole crowd losing it? 😳", "losing", "it?")]),
            # long grey tape rewind to before the throw
            rewind("r1", 0.0, 6.60, 2.0, zoom=1.1, center=(540, 1080), ymin=TXT),
            # CONTEXT: where, what's at stake, how you score
            dict(src="r1", **{"in": 0.0, "out": 4.65}, zoom=(1.1, 1.3), center=((540, 1080), (510, 1100)),
                 ymin=TXT, vignette=(0.0, 0.3), sfx=[("heartbeat", 1.5, 3.15, {"interval": 0.7})],
                 overlays=[osd(0.0, 0.8, "▶ PLAY"),
                           narr(0.1, 1.45, "This is the Popdarts West Coast Wildcard 🏆", "West", "Coast", "Wildcard"),
                           narr(1.6, 1.45, "These two are playing for $25,000 💰", "$25,000"),
                           pill(1.6, 3.05, "$25,000 ON THE LINE 💰", bg="red", fg="white"),
                           narr(3.1, 1.55, "Land your dart ON TOP of the target = T-nobber 🎯", "ON", "TOP"),
                           ring(3.1, 1.55, label="TARGET")]),
            dict(src="r1", **{"in": 4.65, "out": 4.867}, speed=0.3, zoom=(1.3, 1.3), center=(505, 1110),
                 ymin=TXT, vignette=(0.3, 0.45), overlays=[narr(0.0, 0.72, "Here's his throw… 👀")]),
            # SUSPENSE: freeze mid-air
            mid_air_freeze("r1", 4.867, 1.5, extra=[big(0.05, 1.45, "IF THIS LANDS ON TOP… 😳", size=74)]),
            dict(src="r1", **{"in": 4.867, "out": 5.45}, speed=0.3, zoom=(1.42, 1.45),
                 center=((495, 1140), (495, 1140)), ymin=TXT, vignette=(0.45, 0.5),
                 sfx=[("riser", 0.0, 1.94), ("heartbeat", 0.0, 1.94, {"interval": 0.55})],
                 overlays=[big(0.45, 1.49, "IS IT STAYING?? 😳")]),
            impact("r1", 5.45),
            dict(src="r1", **{"in": 5.45, "out": 7.0}, zoom=(1.4, 1.1), center=((495, 1140), (560, 1020)),
                 ease="out", shake=(12, 2.5),
                 overlays=[narr(0.35, 1.2, "+10… and the whole place erupts 🤯", "+10…")]),
            dict(src="r1", **{"in": 7.6, "out": 9.6}, zoom=(1.0, 1.08), center=(540, 960), flash=0.35,
                 overlays=[narr(0.1, 1.9, "Now imagine this at your family Christmas party 🎄", "Christmas")]),
            dict(src="r1", **{"in": 12.6, "out": 14.0}, zoom=1.1, center=(540, 1080)),
            dict(src="r1", **{"in": 24.7, "out": 26.2}, zoom=(1.0, 1.1), center=(540, 1100),
                 overlays=[narr(0.1, 1.4, "Could YOU hit this throw? 👇", "YOU")]),
        ],
    ),
    # ------------------------------------------------------------------ clip 2
    "shirt_rip": dict(
        title=[("This Throw Made A Fan ", "black"), ("Rip His Shirt", "red"), (" 💀", "black")],
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            dict(src="r2", **{"in": 9.05, "out": 10.35}, zoom=(1.2, 1.05), center=((560, 980), (560, 1000)),
                 ease="out", shake=(14, 4), flash=0.9, sfx=[("boom", 0.0)],
                 overlays=[pill(0.0, 1.3, "$25,000 ON THE LINE 💰", bg="red", fg="white"),
                           narr(0.05, 1.25, "Why did this guy just rip his shirt off?! 💀", "rip", "his", "shirt")]),
            rewind("r2", 0.0, 10.35, 2.0, zoom=1.1, center=(540, 1080), ymin=TXT),
            dict(src="r2", **{"in": 0.0, "out": 2.45}, zoom=(1.1, 1.2), center=((540, 1080), (520, 1090)),
                 ymin=TXT, overlays=[osd(0.0, 0.8, "▶ PLAY"),
                                     narr(0.1, 1.15, "Popdarts West Coast Wildcard 🏆", "West", "Coast", "Wildcard"),
                                     narr(1.3, 1.15, "$25,000 on the line 💰", "$25,000"),
                                     pill(1.3, 1.15, "RED 🔴 vs BLUE 🔵", bg="black", fg="white")]),
            # red throws first, lands next to the target
            dict(src="r2", **{"in": 2.45, "out": 3.35}, speed=0.6, zoom=(1.2, 1.3), center=((520, 1090), (500, 1110)),
                 ymin=TXT, sfx=[("whoosh", 0.1, 0.5, {"level": 0.4})],
                 overlays=[narr(0.05, 1.45, "Red throws first… close, but NOT on top 😬", "NOT"),
                           ring(0.95, 0.55, at=RED_DART, color="red", r=60)]),
            # blue's turn: longer build-up
            dict(src="r2", **{"in": 3.35, "out": 5.35}, zoom=(1.3, 1.36), center=((500, 1110), (500, 1120)),
                 ymin=TXT, vignette=(0.1, 0.4), sfx=[("heartbeat", 0.0, 2.0, {"interval": 0.65})],
                 overlays=[narr(0.05, 0.95, "Now it's Blue's turn 🔵", "Blue's"),
                           narr(1.0, 1.0, "Can he land it ON TOP? 🎯", "ON", "TOP?"),
                           ring(1.0, 1.0, label="TARGET")]),
            dict(src="r2", **{"in": 5.35, "out": 5.53}, speed=0.3, zoom=1.36, center=(500, 1120),
                 ymin=TXT, vignette=(0.4, 0.45)),
            mid_air_freeze("r2", 5.53, 1.5, z=(1.36, 1.45), c=((500, 1120), (490, 1140)),
                           extra=[big(0.05, 1.45, "IF THIS STICKS… 😳")]),
            dict(src="r2", **{"in": 5.53, "out": 6.0}, speed=0.3, zoom=1.45, center=(490, 1140),
                 ymin=TXT, vignette=(0.45, 0.5),
                 sfx=[("riser", 0.0, 1.57), ("heartbeat", 0.0, 1.57, {"interval": 0.55})],
                 overlays=[big(0.35, 1.22, "IS IT STAYING?? 😳")]),
            impact("r2", 6.0, c=(490, 1140)),
            dict(src="r2", **{"in": 6.0, "out": 8.0}, zoom=(1.4, 1.08), center=((490, 1140), (540, 1000)),
                 ease="out", shake=(12, 2.5),
                 overlays=[narr(0.35, 1.6, "+10! The crowd goes nuts 🤯", "+10!")]),
            dict(src="r2", **{"in": 9.0, "out": 10.4}, zoom=1.05, center=(560, 1000), flash=0.35,
                 overlays=[narr(0.05, 1.35, "…and THIS guy rips his shirt off 💀", "THIS")]),
            dict(src="r2", **{"in": 12.5, "out": 13.8}, zoom=1.05, center=(540, 1000),
                 overlays=[narr(0.05, 1.25, "Imagine this at your Christmas party 🎄", "Christmas")]),
            dict(src="r2", **{"in": 20.4, "out": 22.0}, zoom=(1.05, 1.2), center=((540, 1100), (520, 1150)),
                 overlays=[narr(0.05, 1.55, "Could YOU hit this? 👇", "YOU")]),
        ],
    ),
    # ------------------------------------------------------------------ clip 3
    # Viewer game: freeze before every landing, 3-2-1, viewer guesses STICK or MISS, then the reveal.
    "guess_it": dict(
        title=[("Can You ", "black"), ("Guess", "red"), (" If It Sticks? 😳", "black")],
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            # HOOK: the question on a mid-air freeze
            mid_air_freeze("r2", 5.53, 2.0, z=(1.25, 1.42), c=((500, 1120), (490, 1140)),
                           extra=[pill(0.0, 2.0, "STICK OR MISS? 🤔", size=56),
                                  narr(0.1, 1.9, "Guess before it lands. Comment STICK or MISS 👇", "STICK", "MISS")]),
            # ROUND 1
            dict(src="r1", **{"in": 2.6, "out": 4.65}, zoom=(1.15, 1.3), center=((540, 1080), (505, 1110)),
                 ymin=TXT, flash=0.6, vignette=(0.0, 0.3),
                 sfx=[("whoosh", 0.0, 0.5, {"level": 0.5}), ("heartbeat", 0.3, 1.75, {"interval": 0.7})],
                 overlays=[pill(0.0, 2.55, "ROUND 1 🟠", bg="red", fg="white", size=52),
                           narr(0.05, 0.95, "$25,000 on the line 💰", "$25,000"),
                           narr(1.0, 1.05, "ON TOP of the target = T-nobber 🎯", "ON", "TOP"),
                           ring(1.0, 1.05)]),
            dict(src="r1", **{"in": 4.65, "out": 4.867}, speed=0.3, zoom=1.3, center=(505, 1110),
                 ymin=TXT, vignette=(0.3, 0.45)),
            guess_freeze("r1", 4.867, ("Lock in your guess 👇", "guess")),
            dict(src="r1", **{"in": 4.867, "out": 5.45}, speed=0.3, zoom=(1.42, 1.45), center=(495, 1140),
                 ymin=TXT, vignette=(0.45, 0.5), sfx=[("riser", 0.0, 1.94)]),
            impact("r1", 5.45, text="IT STICKS!! 🎯"),
            dict(src="r1", **{"in": 5.45, "out": 6.7}, zoom=(1.4, 1.15), center=((495, 1140), (560, 1020)),
                 ease="out", shake=(10, 2.5), overlays=[narr(0.3, 0.95, "T-nobber! +10 🤯", "+10")]),
            # ROUND 2
            dict(src="r2", **{"in": 3.35, "out": 5.35}, zoom=(1.2, 1.36), center=((520, 1090), (500, 1120)),
                 ymin=TXT, flash=0.6, vignette=(0.1, 0.4),
                 sfx=[("whoosh", 0.0, 0.5, {"level": 0.5}), ("heartbeat", 0.3, 1.7, {"interval": 0.6})],
                 overlays=[pill(0.0, 2.6, "ROUND 2 🔵", bg="red", fg="white", size=52),
                           narr(0.05, 1.95, "Now his opponent's dart is right next to the target 😬",
                                "right", "next"),
                           ring(0.6, 1.4, at=RED_DART, color="red", r=60)]),
            dict(src="r2", **{"in": 5.35, "out": 5.53}, speed=0.3, zoom=1.36, center=(500, 1120),
                 ymin=TXT, vignette=(0.4, 0.45)),
            guess_freeze("r2", 5.53, ("Final guess 👇", "Final"), z=(1.36, 1.45), c=((500, 1120), (490, 1140))),
            dict(src="r2", **{"in": 5.53, "out": 6.0}, speed=0.3, zoom=1.45, center=(490, 1140),
                 ymin=TXT, vignette=(0.45, 0.5), sfx=[("riser", 0.0, 1.57)]),
            impact("r2", 6.0, text="IT STICKS!! 🎯", c=(490, 1140)),
            dict(src="r2", **{"in": 6.0, "out": 7.4}, zoom=(1.4, 1.1), center=((490, 1140), (540, 1000)),
                 ease="out", shake=(10, 2.5), overlays=[narr(0.3, 1.1, "Another T-nobber! +10 🤯", "+10")]),
            dict(src="r2", **{"in": 9.0, "out": 10.2}, zoom=1.05, center=(560, 1000), flash=0.35,
                 overlays=[narr(0.05, 1.15, "…and a fan rips his shirt off 💀", "shirt")]),
            dict(src="r1", **{"in": 24.7, "out": 26.2}, zoom=(1.0, 1.1), center=(540, 1100),
                 overlays=[narr(0.1, 1.4, "How many did you get right? 👇", "right?")]),
        ],
    ),
}


# set 2: full-screen style
from clips_full import FULL_CLIPS  # noqa: E402

CLIPS.update(FULL_CLIPS)
from clips_hl import HL_CLIPS  # noqa: E402
CLIPS.update(HL_CLIPS)
from clips_set4 import S4_CLIPS  # noqa: E402
CLIPS.update(S4_CLIPS)
from clips_set5 import S5_CLIPS; CLIPS.update(S5_CLIPS)
from clips_set6 import S6_CLIPS; CLIPS.update(S6_CLIPS)
from clips_set7 import S7_CLIPS; CLIPS.update(S7_CLIPS)
from clips_set8 import S8_CLIPS; CLIPS.update(S8_CLIPS)
from clips_set9 import S9_CLIPS; CLIPS.update(S9_CLIPS)
from clips_set10 import S10_CLIPS; CLIPS.update(S10_CLIPS)
from clips_set11 import S11_CLIPS; CLIPS.update(S11_CLIPS)
from clips_set12 import S12_CLIPS; CLIPS.update(S12_CLIPS)  # noqa: E402
from clips_set13 import S13_CLIPS; CLIPS.update(S13_CLIPS)  # noqa: E402
