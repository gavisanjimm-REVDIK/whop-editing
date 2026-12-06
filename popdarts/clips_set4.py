"""Set 4: speech-led shorts from the West Coast Wild Card highlight (same look as set 3).

Commentary/interview audio carries the story (17-22 s target); "ain" moves a segment's audio
to another source time so a sentence can run over a different shot. Words are the speakers' own
(faster-whisper word timestamps). Scores are read off the on-screen scoreboard.
"""
from clips_hl import W, Y, L, UPPER, LOWER, SIMPLE, hook, mid, s, flash, slowmo, landing

S4_CLIPS = {
    # -------------------------------------------------------------- 13: "one of the villains of this sport"
    "villain": dict(
        SIMPLE, name="The “Villain” Of Popdarts? 😈",
        corner_cta="🎄 GIVE THE GIFT OF POPDARTS",
        segments=[
            s(92.45, 94.5, z=(1.9, 2.05), c=((1200, 540), (1230, 500)), ain=82.16,
              overlays=[hook([("THE ", W), ("“VILLAIN”", Y)], [("OF POPDARTS? ", W), ("😈", W)])]),
            flash(85.3, 91.2, z=1.78, c=(330, 540), ain=85.9),
            flash(92.45, 96.4, z=(1.9, 2.15), c=((1240, 540), (1280, 480)), k=0.5, ain=92.0),
            s(88.4, 89.9, z=1.78, c=(330, 700), ain=95.95),
            flash(240.0, 241.9, z=1.78, c=(330, 540), k=0.5,
                  overlays=[mid(0.2, 1.7, ("VILLAIN OR HERO? ", W), ("👇", W), size=58, pos=(500, 960))]),
        ],
    ),
    # -------------------------------------------------------------- 14: down 6-11 in the final
    "down_6_11": dict(
        SIMPLE, name="Down 6–11 In The Final 😳",
        corner_cta="🎄 POPDARTS FOR CHRISTMAS 🎯",
        segments=[
            s(223.3, 226.0, z=1.78, c=(1230, 540),
              overlays=[hook([("DOWN ", W), ("6–11", Y), (" IN THE FINAL…", W)], [("CAN HE COME BACK? ", W), ("😳", W)], size=70)]),
            s(226.0, 229.6, z=(1.78, 2.1), c=((1230, 540), (1180, 470))),
            s(229.6, 233.2, z=(2.1, 2.4), c=((1180, 470), (1160, 440)),
              overlays=[mid(1.6, 1.9, ("WAIT FOR IT ", W), ("👀", W), size=60, pos=(500, 1250))]),
            flash(234.8, 238.0, z=(1.95, 1.85), c=((980, 560), (960, 540)), k=1.0, ain=234.5,
                  overlays=[mid(0.1, 3.0, ("11–11", Y), (" 😳", W), size=96)]),
            s(238.0, 239.8, z=1.85, c=(960, 540),
              overlays=[mid(0.0, 1.8, ("WHO WINS IT? ", W), ("👇", W), size=62)]),
        ],
    ),
    # -------------------------------------------------------------- 15: $25,000 waiting in Orlando
    "money_25k": dict(
        SIMPLE, name="$25,000 Waiting In Orlando 💰",
        corner_cta="🎄 SHOP POPDARTS THIS CHRISTMAS",
        segments=[
            s(16.1, 19.9, z=(1.78, 1.9), c=((640, 540), (760, 520)),
              overlays=[hook([("WHAT'S ON", W)], [("THE LINE? ", W), ("💰", W)], size=84)]),
            flash(19.9, 23.8, z=(1.9, 2.0), c=((1200, 520), (1260, 500)), k=0.5,
                  overlays=[mid(0.15, 2.4, ("$25,000", L), size=130, pos=(500, 1250))]),
            flash(27.0, 29.3, z=1.85, c=(1000, 540), k=0.5, ain=23.8),
            s(249.2, 250.3, z=(1.9, 2.1), c=((980, 560), (1000, 620))),
            slowmo(250.3, 251.9, z=(2.1, 2.4), c=((1000, 620), (1000, 660)), speed=0.5,
                   overlays=[mid(0.6, 2.4, ("WAIT FOR IT ", W), ("👀", W), size=60, pos=(500, 1250))]),
            landing(252.35, 253.6, z=(2.0, 2.4), c=((1010, 540), (1000, 500)), speed=0.5),
            s(253.6, 254.4, z=2.4, c=(1000, 500)),
            flash(264.7, 269.6, z=(1.85, 2.0), c=((900, 540), (880, 500)), k=0.6,
                  overlays=[mid(3.0, 1.9, ("COULD YOU HIT THAT? ", W), ("👇", W), size=58, pos=LOWER)]),
        ],
    ),
}
