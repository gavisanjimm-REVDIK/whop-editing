"""Set 12: 36 videos for Drive batch 2 (Day 1-12, 3 per day). 13 champion scenes + 23 other T-nobbers.

Verified moments (T-nobber + loud crowd, original audio):
  QF  WC quarter-final 1, Cat Head Dad's first dart of the match = T-nobber (espn 306-320, table end r1),
      post-match interview: "it was great to come out of that T-knobber first dart, unbelievable" (espn 654.8-658.1).
  M1  Nats semi 2, Mr. T vs his 13-year-old son Colton. Commentary before: "It's worth 10. Nobody has done it
      tonight" (nats 1331). Mr. T's T-nobber (live 1536-1543, overhead 1598.6-1600.3), reactions
      ("the reactions first from Mr. T and even son Colton was pretty amazed", 1604-1610). Colton won 21-18.
  M2  Same round, Mr. T's 2nd T-nobber (live 1564-1575, overhead 1599.7-1600.55),
      "He's got one more dart for that triple knobber" (1583.5-1586.9).
Champion scenes:
  WC  final 11-11, Rowan Slaymaker T-nobber, Mr. T last chance, new champion 21-11, trophy + bucket of Popdarts.
  NC  Nats final: Colton (13) vs Kyle, Kyle's last dart bounces off, "That is gonna do it ... Colton Davis start
      the celebration" (2607-2616), hug (2621-2625), chyron "Colton 2025 Popdarts Champion" (2625-2628),
      trophy + check (2713-2716), box of Popdarts dumped (2716-2720).
"""
from clips_set11 import (e, n, r2, frz, txt, hk, HYPE, DROP, CTAS, cold_open, wc_game, r2_game, wc_end,
                         nats_end)


def r1(a, b, z=1.6, c=(495, 1320), **kw):
    return dict(src="r1", **{"in": a, "out": b}, zoom=z, center=c, ymin=460, **kw)


def land(base, kind, t=None, size=68):
    """Landing beat in one of four styles; text (optional) rides on the last segment."""
    b = dict(base)
    ov = [txt(0.0, 1.5, t, size)] if t else []
    if kind == "freeze":
        z = b["zoom"] if not isinstance(b["zoom"], tuple) else b["zoom"][0]
        c = b["center"] if not isinstance(b["center"][0], tuple) else b["center"][0]
        f = frz(b["src"], b["in"], 0.6, z, c, fx=["dim"], sfx=[("tick", 0.0)],
                **{k: b[k] for k in ("ymin", "drop") if k in b})
        return [f, dict(b, flash=0.9, overlays=ov)]
    if kind == "punch":
        z = b["zoom"]
        return [dict(b, zoom=(z * 1.3, z), ease="out", sfx=[("pop", 0.0, 0.12, {"level": 0.7})], overlays=ov)]
    if kind == "flash":
        return [dict(b, flash=1.0, sfx=[("boom", 0.0, 1.0, {"level": 0.5})], overlays=ov)]
    return [dict(b, camflash=1.0, shake=(6, 3), overlays=ov)]


def rew(seg, t="*REWIND* ⏪"):
    seg = {k: v for k, v in seg.items() if k not in ("ain", "overlays", "sfx")}
    return dict(seg, reverse=True, speed=4.0, gain=-10, fx=["desat"], sfx=[("whoosh", 0.0, 0.6)],
                overlays=[txt(0.0, 0.75, t, 58)], flash=0)


def withhook(seg, h):
    return dict(seg, overlays=list(seg.get("overlays", [])) + [h])


def ov(seg, t, a=0.3, d=2.4, size=62):
    return dict(seg, overlays=list(seg.get("overlays", [])) + [txt(a, d, t, size)])


# ------------------------------------------------------------------ QF: first dart of the match
QF_WIDE = e(306.2, 310.9, c=(960, 540))
QF_IN = e(308.6, 310.9, z=(1.9, 2.4), c=((960, 540), (1000, 500)), ease="in")
QF_LAND = e(310.9, 311.6, z=2.4, c=(1000, 500), speed=0.5)
QF_AFTER = e(311.6, 313.2, z=1.9, c=(960, 520))
QF_CROWD = e(316.8, 320.2, c=(760, 540))
QF_QUOTE = e(654.7, 658.2, c=(700, 540), drop=300)
R1_IN = r1(2.6, 4.65, z=(1.4, 1.5), c=((540, 1320), (505, 1330)))
R1_SLOW = r1(4.65, 5.45, z=(1.5, 1.7), c=((505, 1320), (495, 1320)), speed=0.4)
R1_LAND = r1(5.45, 6.1, z=1.6, c=(495, 1310))
R1_CROWD = r1(7.6, 9.6, z=(1.0, 1.08), c=(540, 960))

# ------------------------------------------------------------------ M1: Mr. T vs son, T-nobber
M1_NOBODY = n(1326.4, 1333.6, c=(430, 540), drop=DROP)
M1_SETUP = n(1536.4, 1540.4, c=(880, 560))
M1_SLOW = n(1598.6, 1599.5, z=1.9, c=(920, 680), speed=0.6, ain=1539.8)
M1_LAND = n(1599.5, 1600.3, z=2.05, c=(920, 680), ain=1540.4)
M1_AFTER = n(1540.6, 1543.4, c=(880, 540))
M1_DAD = n(1604.8, 1606.5, c=(800, 540), drop=DROP)
M1_SON = n(1609.4, 1610.9, c=(960, 540), drop=600, ain=1606.5)
SON_WINS = n(1806.0, 1809.6, c=(700, 560), ain=1802.0, flash=0.6, sfx=[("whoosh", 0.0, 0.5)])

# ------------------------------------------------------------------ M2: Mr. T's 2nd T-nobber, same round
M2_SETUP = n(1564.6, 1568.0, c=(700, 520))
M2_SLOW = n(1568.0, 1568.6, c=(700, 520), speed=0.5)
M2_LAND = n(1599.7, 1600.55, z=2.0, c=(920, 700), speed=0.5, ain=1558.6)
M2_CROWD = n(1563.2, 1565.6, c=(520, 540), drop=DROP)
M2_TRIPLE = n(1583.3, 1587.0, c=(440, 540), drop=DROP)

# ------------------------------------------------------------------ Nats final (champion)
NF_BOARD = n(2607.6, 2609.2, c=(1370, 540))
NF_WIN = n(2609.2, 2613.0, c=(440, 540), drop=DROP)
NF_HUG = n(2621.6, 2624.6, c=(800, 540), drop=DROP)
NF_CHYRON = n(2625.0, 2628.0, c=(950, 540), drop=260)
NF_SHOWER = n(2716.6, 2719.8, c=(1000, 560), drop=DROP)


def nats_semi(kind, lt="*T-NOBBER!* 🎯"):
    return [M1_SETUP, M1_SLOW] + land(M1_LAND, kind, lt, 64) + [M1_AFTER]


def nats_final(t1="THE LAST DART… 😳", t2="*13-YEAR-OLD* WINS IT ALL 🏆"):
    return [ov(dict(NF_BOARD, flash=0.6, sfx=[("whoosh", 0.0, 0.5)]), t1, 0.1, 1.5, 58),
            ov(NF_WIN, t2, 0.2, 2.8, 60)]


V = []  # (key, story, name, segments)


def add(key, story, name, segs):
    V.append((key, story, name, segs))


# ================================================================== 13 CHAMPION SCENES
# WC final (8)
segs, fl = cold_open("wc", hk("WHY IS HE GETTING", "*SHOWERED* IN POPDARTS? 👀"), "rewind")
add("c_shower", "wc", "Why Is He Getting Showered In Popdarts? 👀",
    segs + wc_game("camflash", "*ON TOP* = 10 POINTS 🎯", False, None) + wc_end("lifted", "*CHAMPION* 🏆"))

add("c_arena", "wc", "Why Is The Whole Arena Losing It? 🔊",
    [withhook(e(2760.8, 2763.4, c=(780, 540)), hk("WHY IS THE ARENA", "*LOSING IT?* 🔊"))]
    + wc_game("flash", "*THAT'S WHY* 🎯", True, None) + wc_end("trophy", "*NEW CHAMPION* 🏆"))

add("c_last_chance", "wc", "Mr. T's Last Chance… 😬",
    [withhook(e(2791.0, 2794.4, z=(1.78, 1.95), c=((960, 540), (960, 480))), hk("MR. T'S", "*LAST CHANCE…* 😬")),
     frz("espn", 2794.3, 0.9, 1.95, (960, 480), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[txt(0.0, 0.9, "HOW WE *GOT HERE* 👇", 58)])]
    + wc_game("punch", "*RIGHT ON TOP* 🎯", False, None)
    + [e(2794.4, 2796.5, c=(960, 480), flash=0.6), e(2799.6, 2801.4, c=(960, 560))]
    + wc_end("lifted", "*WINS 21–11* 🏆"))

add("c_title_line", "wc", "11–11. Title On The Line. 🏆",
    [frz("espn", 2782.6, 1.6, (2.0, 2.15), ((1000, 560), (1000, 570)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("*11–11.* TITLE", "ON THE LINE… 🏆", d=1.6)])]
    + wc_game("freeze", "*T-NOBBER!* 🎯", True, "MR. T NEEDS *AN ANSWER* 😬") + wc_end("trophy", "*CHAMPION* 🏆"))

add("c_lifted", "wc", "How He Ended Up On Their Shoulders 🏆",
    [withhook(e(2829.0, 2831.8, c=(1010, 540), drop=DROP), hk("HOW HE ENDED UP", "*ON THEIR SHOULDERS* 🏆")),
     rew(e(2829.0, 2831.8, c=(1010, 540), drop=DROP))]
    + wc_game("camflash", "*10 POINTS* 🎯", False, None) + wc_end("trophy", "*WON IT ALL* 🏆"))

add("c_shirt_rip", "r2", "This Dart Made A Fan Rip His Shirt 💀",
    [withhook(r2(9.0, 10.8, z=1.1, c=(560, 1100)), hk("THIS DART MADE A FAN", "*RIP HIS SHIRT* 💀"))]
    + r2_game("freeze", None, True) + wc_end("lifted", "*NEW CHAMPION* 🏆"))

add("c_new_champ", "wc", "New Champion Crowned 🏆",
    [withhook(e(2800.2, 2803.0, c=(920, 540)), hk("*NEW CHAMPION*", "CROWNED 🏆")),
     rew(e(2800.2, 2803.0, c=(920, 540)))]
    + wc_game("flash", "*STUCK IT* 🎯", False, "*YOUR TURN,* MR. T 😬") + wc_end("lifted", "*WINS 21–11* 🏆"))

add("c_lin_11", "wc", "11–11. First To 21 Wins It All 🏆",
    [withhook(e(2751.0, 2752.6, c=(900, 540)), hk("*11–11.* FIRST TO 21", "WINS IT ALL 🏆", d=3.0))]
    + wc_game("camflash", "*T-NOBBER!* 🎯", False, "MR. T'S *LAST CHANCE…* 😬")
    + wc_end("trophy", "*NEW CHAMPION* 🏆"))

# Nats final (5)
add("c_kid_arms", "nats", "13 Years Old. National Champion. 🏆",
    [withhook(NF_WIN, hk("*13 YEARS OLD.*", "NATIONAL CHAMPION 🏆")), rew(NF_WIN, "HOW HE *GOT HERE* ⏪")]
    + nats_semi("camflash", "DAD'S *T-NOBBER* 🎯")
    + [ov(SON_WINS, "BUT *SON WINS* 21–18 😳", 0.3, 3.0, 62)] + nats_final(t2="*CHAMPION* 🏆")[:1]
    + [ov(NF_HUG, "*NATIONAL CHAMPION* 🏆", 0.2, 2.6, 62)] + nats_end("*$6,000* + TROPHY 🏆"))

add("c_chyron", "nats", "2025 Popdarts Champion… At 13 😳",
    [withhook(NF_CHYRON, hk("2025 POPDARTS CHAMPION…", "*AT 13* 😳")), rew(NF_CHYRON)]
    + [ov(M1_SETUP, "SEMI-FINAL: *DAD vs SON* 😳", 0.3, 3.0, 60), M1_SLOW] + land(M1_LAND, "flash", "*T-NOBBER!* 🎯", 64)
    + [ov(SON_WINS, "*SON WINS* 21–18 🤯", 0.3, 3.0, 62)] + nats_final() + [NF_SHOWER])

segs, fl = cold_open("nats", hk("13-YEAR-OLD GETS A", "*POPDARTS SHOWER* 🎉"), "dim")
add("c_box", "nats", "13-Year-Old Gets A Popdarts Shower 🎉",
    segs + nats_semi("freeze", "DAD HITS *10 POINTS* 🎯")
    + [ov(SON_WINS, "*SON WINS* 21–18 😳", 0.3, 3.0, 62)] + nats_final(t2="*CHAMPION AT 13* 🏆")
    + nats_end("*KING OF THE SPORT* 🏆"))

add("c_six_k", "nats", "$6,000 At 13 Years Old 😳",
    [withhook(n(2713.0, 2716.0, c=(1000, 560), drop=DROP), hk("*$6,000* AND A TROPHY", "AT 13 YEARS OLD 😳")),
     rew(n(2713.0, 2716.0, c=(1000, 560), drop=DROP))]
    + nats_semi("punch", "DAD'S DART: *ON TOP* 🎯")
    + [ov(SON_WINS, "*KID WINS* 21–18 🤯", 0.3, 3.0, 62)] + nats_final() + [NF_SHOWER])

add("c_lin_dad_son", "nats", "Dad vs Son… Then Son Wins It All 🏆",
    [withhook(M1_SETUP, hk("DAD vs", "*13-YEAR-OLD SON* 😳", d=3.0)), M1_SLOW]
    + land(M1_LAND, "camflash", "*T-NOBBER!* 🎯", 64) + [M1_AFTER]
    + [ov(SON_WINS, "BUT *SON WINS* 21–18 😳", 0.3, 3.0, 62)]
    + nats_final("THE FINAL'S *LAST DART…* 😳", "*SON WINS IT ALL* 🏆") + nats_end("*$6,000* WINNER 🏆"))

CHAMP = [k for k, *_ in V]

# ================================================================== 8 x QF first dart
add("q_first_dart", "qf", "First Dart Of The Match… 👀",
    [withhook(QF_WIDE, hk("FIRST DART", "*OF THE MATCH…* 👀", d=3.0))] + land(QF_LAND, "camflash", "*T-NOBBER!* 🎯", 72)
    + [QF_AFTER, ov(QF_CROWD, "THE CROWD *LOST IT* 🔊", 0.3, 2.6), ov(QF_QUOTE, "HIS WORDS: *“UNBELIEVABLE”*", 0.6, 2.6, 56)])

add("q_no_warmup", "qf", "First Dart. No Warm-Up. 😳",
    [withhook(QF_IN, hk("*FIRST DART.*", "NO WARM-UP. 😳"))] + land(QF_LAND, "punch", "*STUCK ON TOP* 🎯", 70)
    + [ov(dict(R1_SLOW, flash=0.8, sfx=[("whoosh", 0.0, 0.5)]), "SAME DART. *TABLE VIEW* 👀", 0.0, 1.8, 58),
       dict(R1_LAND, camflash=0.8), ov(QF_CROWD, "*10 POINTS* 🔥", 0.3, 2.4)])

add("q_table_side", "qf", "Table-Side View Of A T-Nobber 👀",
    [withhook(R1_IN, hk("*TABLE-SIDE* VIEW", "WATCH IT LAND 👀", d=2.0)), R1_SLOW]
    + land(R1_LAND, "flash", None)
    + [ov(R1_CROWD, "LISTEN TO *THAT CROWD* 🔊", 0.3, 1.7, 56), QF_AFTER, ov(QF_QUOTE, "*FIRST DART* OF THE MATCH 😳", 0.5, 2.6, 56)])

add("q_unbelievable", "qf", "He Called It Unbelievable 😳",
    [withhook(QF_QUOTE, hk("HE CALLED IT", "*“UNBELIEVABLE”* 😳", d=3.2)), rew(QF_QUOTE, "THE DART ⏪")]
    + [QF_WIDE] + land(QF_LAND, "freeze", "*RIGHT ON TOP* 🎯", 70) + [QF_AFTER, ov(QF_CROWD, "*FIRST DART* OF THE MATCH 🤯", 0.3, 2.6, 58)])

add("q_vegas", "qf", "Why Is Vegas Screaming? 🔊",
    [withhook(QF_CROWD, hk("WHY IS VEGAS", "*SCREAMING?* 🔊")), rew(QF_CROWD)]
    + [QF_WIDE] + land(QF_LAND, "flash", "*THAT'S WHY* 🎯", 72) + [QF_AFTER, ov(dict(R1_SLOW, flash=0.6), "TABLE VIEW 👀", 0.0, 1.6, 56), R1_LAND])

add("q_will_stick", "qf", "Will It Stick? 🤔",
    [frz("espn", 310.85, 1.8, (2.2, 2.4), ((1000, 520), (1000, 500)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("WILL IT", "*STICK?* 🤔", d=1.8)])]
    + land(QF_LAND, "camflash", "*IT STUCK* ✅", 72) + [QF_AFTER, R1_SLOW, dict(R1_LAND, flash=0.8),
                                                      ov(QF_CROWD, "*FIRST DART* = 10 POINTS 🎯", 0.3, 2.6, 58)])

add("q_ten_one_throw", "qf", "How To Score 10 In One Throw 🎯",
    [withhook(QF_WIDE, hk("HOW TO SCORE", "*10 IN ONE THROW* 🎯", d=3.0))]
    + land(QF_LAND, "freeze", "LAND IT *ON TOP* 🎯", 66) + [R1_SLOW, dict(R1_LAND, camflash=0.8),
                                                        ov(R1_CROWD, "= *T-NOBBER* 🔊", 0.2, 1.7, 60), QF_AFTER])

add("q_opener", "qf", "The Perfect Opener 🎯",
    [withhook(R1_IN, hk("THE PERFECT", "*OPENER* 🎯", d=2.0))] + [R1_SLOW] + land(R1_LAND, "punch", None)
    + [ov(dict(QF_LAND, flash=0.8, sfx=[("whoosh", 0.0, 0.5)]), "*FIRST DART.* ON TOP. 🎯", 0.0, 1.6, 60), QF_AFTER,
       QF_CROWD, ov(QF_QUOTE, "*“UNBELIEVABLE”* 😳", 0.6, 2.6, 60)])

# ================================================================== 8 x M1 Mr. T vs son
add("m_dad_son", "m1", "Dad vs Son In The Semi-Final 😳",
    [withhook(M1_SETUP, hk("DAD vs SON", "IN THE *SEMI-FINAL* 😳", d=3.0)), M1_SLOW]
    + land(M1_LAND, "camflash", "*T-NOBBER!* 🎯", 70) + [M1_AFTER, M1_DAD, ov(M1_SON, "EVEN HIS SON *WAS AMAZED* 😳", 0.0, 1.8, 56)])

add("m_nobody", "m1", "Nobody Had Done It All Night… 😳",
    [withhook(M1_NOBODY, hk("“NOBODY HAS DONE", "*IT TONIGHT*” 😳", d=3.4)), M1_SETUP, M1_SLOW]
    + land(M1_LAND, "flash", "*UNTIL NOW* 🎯", 72) + [M1_AFTER, M1_DAD])

add("m_why_happy", "m1", "Why Is Dad So Happy? 😂",
    [withhook(M1_DAD, hk("WHY IS DAD", "*SO HAPPY?* 😂")), rew(M1_DAD)] + nats_semi("freeze", "HE BEAT HIS SON TO *THE TOP* 🎯")
    + [ov(M1_SON, "SON: *😳*", 0.0, 1.6, 64)])

add("m_son_face", "m1", "Watch The Son's Face 😳",
    [withhook(M1_SON, hk("WATCH", "*THE SON'S FACE* 😳", d=1.8)), rew(M1_SON, "WHAT DAD DID ⏪")]
    + [M1_SETUP, M1_SLOW] + land(M1_LAND, "punch", "*T-NOBBER!* 🎯", 70) + [M1_AFTER, M1_DAD])

add("m_own_son", "m1", "He Did This To His Own Son 😈",
    [frz("nats", 1599.0, 1.6, (2.0, 2.15), ((920, 700), (920, 700)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("HE DID THIS TO", "*HIS OWN SON* 😈", d=1.6)])]
    + nats_semi("camflash", "*10 POINTS* 🎯") + [ov(SON_WINS, "BUT *SON STILL WON* 21–18 🤯", 0.3, 3.0, 60)])

add("m_watch_dad", "m1", "Watch The Dad 👀",
    [withhook(M1_NOBODY, hk("WATCH", "*THE DAD* 👀", d=2.4)), M1_SETUP, M1_SLOW]
    + land(M1_LAND, "freeze", "*RIGHT ON TOP* 🎯", 66) + [M1_AFTER, ov(M1_DAD, "*NO MERCY* 😈", 0.2, 1.8, 66)])

add("m_semi_score", "m1", "Dad Hit 10… Son Still Won 😳",
    [withhook(M1_SETUP, hk("DAD HITS *10…*", "SON STILL WINS? 😳", d=3.0)), M1_SLOW]
    + land(M1_LAND, "flash", "*T-NOBBER!* 🎯", 70) + [M1_AFTER, ov(SON_WINS, "*SON WINS* 21–18 🤯", 0.3, 3.0, 64)])

add("m_one_dart", "m1", "One Dart. 10 Points. 🎯",
    [withhook(dict(M1_SETUP, **{"in": 1537.6}), hk("*ONE DART.*", "10 POINTS. 🎯", d=2.2)), M1_SLOW]
    + land(M1_LAND, "punch", "*ON TOP* 🎯", 72) + [M1_AFTER, M1_DAD, ov(M1_SON, "VS HIS *13-YEAR-OLD SON* 😳", 0.0, 1.8, 56)])

# ================================================================== 7 x M2 second T-nobber
# No clear live wide shot of #2 exists, so every M2 video shows #1's wide throw + landing, then #2's overhead.
def one(kind="camflash", t="*#1* 🎯", h=None):
    s0 = withhook(M1_SETUP, h) if h else M1_SETUP
    return [s0, M1_SLOW] + land(M1_LAND, kind, t, 76)


add("t_not_enough", "m2", "One T-Nobber Wasn't Enough 😳",
    one("camflash", "*ONE…* 🎯", hk("ONE *T-NOBBER*", "WASN'T ENOUGH… 😳", d=3.0))
    + land(M2_LAND, "flash", "*AGAIN!!* 🎯", 76) + [ov(M2_CROWD, "*2 IN ONE ROUND* 🤯", 0.6, 3.0, 60)])

add("t_two_one", "m2", "Two T-Nobbers. One Round. 🤯",
    one("camflash", "ONE… 🎯", hk("*TWO* T-NOBBERS.", "*ONE* ROUND. 🤯", d=3.0))
    + land(M2_LAND, "flash", "*TWO!!* 🎯🎯", 80) + [M2_CROWD])

add("t_triple", "m2", "Going For A Triple?! 😳",
    [withhook(M2_TRIPLE, hk("GOING FOR", "*A TRIPLE?!* 😳", d=3.4)), rew(M2_TRIPLE, "HOW HE GOT HERE ⏪")]
    + one("punch", "*T-NOBBER #1* 🎯") + land(M2_LAND, "freeze", "*T-NOBBER #2* 🎯", 70)
    + [ov(M2_CROWD, "AGAINST *HIS SON* 😈", 0.6, 2.6, 60)])

add("t_listen", "m2", "Listen To This Arena 🔊",
    [withhook(M2_CROWD, hk("LISTEN TO", "*THIS ARENA* 🔊")), rew(M2_CROWD)]
    + one("camflash", "*THAT'S WHY…* 🎯") + land(M2_LAND, "punch", "*AND AGAIN* 🎯", 72) + [M2_TRIPLE])

add("t_on_top", "m2", "Is That Dart On Top? 😳",
    [frz("nats", 1600.5, 1.8, (2.0, 2.15), ((920, 700), (920, 700)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("IS THAT DART", "*ON TOP?* 😳", d=1.8)]),
     rew(n(1597.5, 1600.5, z=2.0, c=(920, 700)))]
    + one("flash", "*#1 ON TOP* 🎯") + land(M2_LAND, "camflash", "*#2: YES. AGAIN.* 🎯", 68) + [M2_CROWD])

add("t_on_fire", "m2", "Dad Is On Fire 🔥",
    one("freeze", "*T-NOBBER #1* 🎯", hk("DAD IS", "*ON FIRE* 🔥", d=3.0))
    + land(M2_LAND, "flash", "*T-NOBBER #2* 🎯", 70) + [M2_CROWD, ov(M2_TRIPLE, "*TRIPLE* ON THE LINE 😳", 0.4, 2.8, 60)])

add("t_vs_son", "m2", "Two T-Nobbers Against His Own Son 😈",
    [withhook(M2_TRIPLE, hk("2 T-NOBBERS VS", "*HIS OWN SON* 😈", d=3.4))]
    + one("punch", "*#1* 🎯") + land(M2_LAND, "camflash", "*#2* 🎯", 80) + [M2_CROWD])

# ------------------------------------------------------------------ day order: champion first each day
assert len(V) == 36 and len(CHAMP) == 13
_wc = [v for v in V if v[0] in CHAMP and v[1] != "nats"]
_nc = [v for v in V if v[1] == "nats"]
_c = []
while _wc or _nc:
    for src in (_wc, _nc):
        if src:
            _c.append(src.pop(0))
_o = [v for v in V if v[0] not in CHAMP]
# interleave the three non-champion stories
_by = {}
for v in _o:
    _by.setdefault(v[1], []).append(v)
_mix = []
while any(_by.values()):
    for s in ("qf", "m1", "m2"):
        if _by.get(s):
            _mix.append(_by[s].pop(0))
_order = []
for d in range(12):
    _order.append(_c.pop(0))
    _order.append(_mix.pop(0))
    _order.append(_c.pop(0) if d == 11 else _mix.pop(0))
assert not _c and not _mix

S12_ORDER, S12_CLIPS = [], {}
for i, (key, story, name, segs) in enumerate(_order):
    k = "w" + key
    S12_ORDER.append(k)
    S12_CLIPS[k] = dict(HYPE, name=name, story=story, corner_cta=CTAS[i % len(CTAS)], segments=segs)
