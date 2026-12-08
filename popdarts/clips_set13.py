"""Set 13: 36 more videos (batch 3, local only). Same verified moments as set 12, new hooks + new cuts.

13 champion scenes (5 WC broadcast, 2 WC table end, 6 Nats final) + 8 QF first dart + 8 Mr. T vs son + 7 second
T-nobber. Facts only from the set 12 notes (clips_set12 docstring).
"""
from clips_set11 import e, n, r2, frz, txt, hk, HYPE, DROP, CTAS, cold_open, wc_game, r2_game, wc_end, nats_end
from clips_set12 import (land, rew, withhook, ov, nats_semi, nats_final, one,
                         QF_WIDE, QF_IN, QF_LAND, QF_AFTER, QF_CROWD, QF_QUOTE, R1_IN, R1_SLOW, R1_LAND, R1_CROWD,
                         M1_NOBODY, M1_SETUP, M1_SLOW, M1_LAND, M1_AFTER, M1_DAD, M1_SON, SON_WINS,
                         M2_LAND, M2_CROWD, M2_TRIPLE, NF_BOARD, NF_WIN, NF_HUG, NF_CHYRON, NF_SHOWER)

V = []


def add(key, story, name, segs):
    V.append((key, story, name, segs))


def wc_hooked(h, kind, lt, lc, end, ct):
    """Linear WC final: 11-11 board shot with the hook, the T-nobber, champion ending."""
    return [withhook(e(2751.0, 2752.6, c=(900, 540)), h)] + wc_game(kind, lt, False, lc) + wc_end(end, ct)


# ================================================================== 13 CHAMPION SCENES
add("c_wait_end", "wc", "Wait For The Ending 🏆",
    wc_hooked(hk("WAIT FOR", "*THE ENDING* 🏆", d=3.0), "punch", "*T-NOBBER!* 🎯", "MR. T'S *LAST CHANCE…* 😬",
              "lifted", "*CHAMPION* 🏆"))

add("c_one_throw", "wc", "One Throw From The Title 😳",
    [frz("espn", 2782.9, 1.6, (2.0, 2.15), ((1000, 560), (1000, 570)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("ONE THROW FROM", "*THE TITLE…* 😳", d=1.6)]),
     rew(e(2779.9, 2782.9, z=2.0, c=(1000, 560)))]
    + wc_game("flash", "*IT'S ON TOP* 🎯", False, None) + wc_end("trophy", "*WINS 21–11* 🏆"))

add("c_west_coast", "wc", "The West Coast Title Dart 🏆",
    wc_hooked(hk("THE *WEST COAST*", "TITLE DART 🏆", d=3.0), "freeze", "*10 POINTS* 🎯", None,
              "trophy", "*NEW CHAMPION* 🏆"))

add("c_game_over", "wc", "21–11. Game Over. 🏆",
    [withhook(e(2800.2, 2803.0, c=(920, 540)), hk("*21–11.*", "GAME OVER. 🏆")),
     frz("espn", 2802.9, 0.9, 1.78, (920, 540), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[txt(0.0, 0.9, "THE DART THAT *DID IT* 👇", 56)])]
    + wc_game("camflash", "*RIGHT ON TOP* 🎯", False, None) + wc_end("lifted", "*CHAMPION* 🏆"))

segs, fl = cold_open("wc", hk("WHAT'S IN", "*THE BUCKET?* 🪣"), "flash")
add("c_bucket", "wc", "What's In The Bucket? 🪣",
    segs + wc_game("punch", "*STUCK IT* 🎯", fl, "*YOUR TURN,* MR. T 😬") + wc_end("trophy", "*POPDARTS SHOWER* 🎉"))

add("c_behind", "r2", "The Winning Dart From Behind The Table 👀",
    [withhook(r2(2.4, 5.35, z=(1.2, 1.36), c=((540, 1180), (500, 1180))), hk("THE WINNING DART…", "*FROM BEHIND* 👀", d=2.9)),
     r2(5.35, 5.9, z=1.45, c=(490, 1140), speed=0.4),
     r2(5.9, 8.2, z=(1.9, 1.1), c=((490, 1140), (540, 1040)), ease="out", sfx=[("pop", 0.1, 0.12, {"level": 0.7})])]
    + wc_end("trophy", "*NEW CHAMPION* 🏆"))

segs, fl = cold_open("wc", hk("SITTING *THIS CLOSE*", "TO A TITLE DART 😳"), "dim")
add("c_this_close", "r2", "Sitting This Close To A Title Dart 😳",
    segs + r2_game("camflash", None, fl) + wc_end("lifted", "*WON IT ALL* 🏆"))

add("c_hug", "nats", "The Hug After Winning It All 🥹",
    [withhook(NF_HUG, hk("THE HUG AFTER", "*WINNING IT ALL* 🥹")), rew(NF_HUG, "HOW HE *GOT HERE* ⏪")]
    + nats_semi("flash", "DAD'S *T-NOBBER* 🎯") + [ov(SON_WINS, "*SON WINS* 21–18 😳", 0.3, 3.0, 62)]
    + nats_final(t2="*CHAMPION AT 13* 🏆") + [NF_SHOWER])

add("c_final_dart", "nats", "The Last Dart Of The Final… 😳",
    [withhook(dict(NF_BOARD, sfx=[("whoosh", 0.0, 0.5)]), hk("THE LAST DART", "OF *THE FINAL…* 😳", d=1.6)),
     ov(NF_WIN, "*13-YEAR-OLD* WINS IT ALL 🏆", 0.2, 2.8, 60), rew(NF_WIN, "BUT FIRST… *DAD* ⏪")]
    + nats_semi("punch", "DAD'S DART: *ON TOP* 🎯") + [ov(SON_WINS, "*SON STILL WINS* 21–18 🤯", 0.3, 3.0, 60)]
    + [ov(NF_CHYRON, "*2025 CHAMPION* 🏆", 0.2, 2.6, 62), NF_SHOWER])

add("c_beat_dad_first", "nats", "First He Beat Dad. Then He Won It All. 🏆",
    [withhook(M1_SETUP, hk("FIRST HE", "*BEAT DAD…* 😳", d=3.0)), M1_SLOW]
    + land(M1_LAND, "freeze", "DAD: *T-NOBBER* 🎯", 64) + [M1_AFTER]
    + [ov(SON_WINS, "SON: *WINS* 21–18 😳", 0.3, 3.0, 62)]
    + nats_final("THEN *THE FINAL…* 😳", "*HE WON IT ALL* 🏆") + nats_end("*$6,000* + TROPHY 🏆"))

segs, fl = cold_open("nats", hk("THEY DUMPED A", "*BOX OF POPDARTS* ON HIM 📦"), "rewind")
add("c_box_dump", "nats", "They Dumped A Box Of Popdarts On Him 📦",
    segs + nats_semi("camflash", "DAD HITS *10 POINTS* 🎯")
    + [ov(SON_WINS, "*SON WINS* 21–18 🤯", 0.3, 3.0, 62)] + nats_final(t2="*NATIONAL CHAMPION* 🏆")
    + nats_end("*CHAMPION AT 13* 🏆"))

add("c_colton", "nats", "Meet Colton. He's 13. 🏆",
    [withhook(NF_CHYRON, hk("MEET *COLTON.*", "HE'S 13. 🏆", d=2.8)), rew(NF_CHYRON)]
    + [ov(M1_SETUP, "SEMI-FINAL: *VS HIS DAD* 😳", 0.3, 3.0, 60), M1_SLOW] + land(M1_LAND, "punch", "DAD: *10 POINTS* 🎯", 64)
    + [ov(SON_WINS, "COLTON *WINS* 21–18 🤯", 0.3, 3.0, 62)] + nats_final(t2="*CHAMPION* 🏆") + nats_end("*$6,000* WINNER 🏆"))

add("c_semi_to_champ", "nats", "Semi-Final To Champion 🏆",
    [withhook(M1_NOBODY, hk("SEMI-FINAL", "TO *CHAMPION* 🏆", d=3.4)), M1_SETUP, M1_SLOW]
    + land(M1_LAND, "flash", "DAD'S *T-NOBBER* 🎯", 64) + [M1_DAD]
    + [ov(SON_WINS, "BUT *SON WINS* 21–18 😳", 0.3, 3.0, 62)]
    + nats_final() + [ov(NF_HUG, "*NATIONAL CHAMPION* 🏆", 0.2, 2.6, 62), NF_SHOWER])

CHAMP = [k for k, *_ in V]

# ================================================================== 8 x QF first dart
add("q_eyes_target", "qf", "Keep Your Eyes On The Target 👀",
    [withhook(QF_WIDE, hk("KEEP YOUR EYES", "*ON THE TARGET* 👀", d=3.0))] + land(QF_LAND, "punch", "*T-NOBBER!* 🎯", 72)
    + [QF_AFTER, ov(R1_CROWD, "*FIRST DART* OF THE MATCH 😳", 0.2, 1.8, 56)])

add("q_how_start", "qf", "How To Start A Match 🎯",
    [withhook(R1_IN, hk("HOW TO START", "*A MATCH* 🎯", d=2.0)), R1_SLOW] + land(R1_LAND, "camflash", None)
    + [ov(dict(QF_LAND, flash=0.8, sfx=[("whoosh", 0.0, 0.5)]), "*10 POINTS.* FIRST DART. 🎯", 0.0, 1.6, 58),
       QF_AFTER, QF_CROWD])

add("q_pause", "qf", "Pause. Where Does It Land? ⏸️",
    [frz("espn", 310.6, 1.8, (2.2, 2.4), ((1000, 520), (1000, 500)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("PAUSE.", "*WHERE DOES IT LAND?* ⏸️", d=1.8)]),
     rew(QF_IN, "FROM THE START ⏪"), QF_WIDE]
    + land(QF_LAND, "flash", "*RIGHT ON TOP* 🎯", 70) + [QF_AFTER, ov(QF_CROWD, "*10 POINTS* 🔥", 0.3, 2.4)])

add("q_sound_on", "qf", "Turn Your Sound On 🔊",
    [withhook(QF_IN, hk("TURN YOUR", "*SOUND ON* 🔊"))] + land(QF_LAND, "camflash", "*T-NOBBER!* 🎯", 72)
    + [QF_AFTER, R1_CROWD, ov(QF_QUOTE, "*“UNBELIEVABLE”* 😳", 0.6, 2.6, 60)])

add("q_two_angles", "qf", "Two Angles. One Perfect Dart. 🎯",
    [withhook(QF_WIDE, hk("*TWO ANGLES.*", "ONE PERFECT DART. 🎯", d=3.0))] + land(QF_LAND, "freeze", "*ANGLE 1* 📺", 66)
    + [ov(dict(R1_SLOW, flash=0.8, sfx=[("whoosh", 0.0, 0.5)]), "*ANGLE 2* 👀", 0.0, 1.6, 66),
       dict(R1_LAND, camflash=0.8), R1_CROWD])

add("q_slowmo", "qf", "The First Dart In Slow Motion 🐢",
    [withhook(QF_WIDE, hk("FIRST DART…", "*IN SLOW MOTION* 🐢", d=3.0)),
     dict(QF_IN, speed=0.5, **{"in": 309.6})] + land(QF_LAND, "flash", "*T-NOBBER!* 🎯", 72)
    + [QF_AFTER, ov(QF_CROWD, "LAS VEGAS *ERUPTS* 🔊", 0.3, 2.6, 58)])

add("q_wild_card", "qf", "Wild Card Quarter-Final. First Dart. 😳",
    [withhook(R1_IN, hk("WILD CARD *QUARTER-FINAL.*", "FIRST DART. 😳", d=2.0)), R1_SLOW]
    + land(R1_LAND, "freeze", None) + [R1_CROWD, ov(QF_QUOTE, "*“UNBELIEVABLE”* 😳", 0.6, 2.6, 60)])

add("q_cat_head", "qf", "Cat Head Dad Starts Strong 🐱",
    [withhook(QF_QUOTE, hk("*CAT HEAD DAD*", "STARTS STRONG 🐱", d=3.2)), rew(QF_QUOTE, "HIS FIRST DART ⏪"), QF_WIDE]
    + land(QF_LAND, "punch", "*STRAIGHT ON TOP* 🎯", 66) + [QF_AFTER, ov(QF_CROWD, "*10 POINTS* 🔥", 0.3, 2.4)])

# ================================================================== 8 x M1 Mr. T vs son
add("m_first_tonight", "m1", "First T-Nobber Of The Night 🎯",
    [withhook(M1_NOBODY, hk("*FIRST* T-NOBBER", "OF THE NIGHT 🎯", d=3.4)), M1_SETUP, M1_SLOW]
    + land(M1_LAND, "camflash", "*THERE IT IS* 🎯", 70) + [M1_AFTER, M1_DAD])

add("m_family_night", "m1", "Family Game Night… At Nationals 😳",
    [withhook(M1_SETUP, hk("FAMILY GAME NIGHT…", "*AT NATIONALS* 😳", d=3.0)), M1_SLOW]
    + land(M1_LAND, "freeze", "*DAD: 10 POINTS* 🎯", 66) + [M1_AFTER, ov(M1_SON, "*SON: 😳*", 0.0, 1.6, 64)])

add("m_final_spot", "m1", "A Spot In The Final On The Line 😳",
    [withhook(M1_SETUP, hk("A SPOT IN *THE FINAL*", "ON THE LINE 😳", d=3.0)), M1_SLOW]
    + land(M1_LAND, "punch", "DAD: *T-NOBBER* 🎯", 66) + [M1_AFTER, ov(SON_WINS, "SON *TAKES THE SPOT* 21–18 🤯", 0.3, 3.0, 58)])

add("m_opponent", "m1", "His Opponent? His 13-Year-Old Son 😳",
    [withhook(M1_DAD, hk("HIS OPPONENT?", "*HIS 13-YEAR-OLD SON* 😳", d=1.7)), rew(M1_DAD, "THE DART ⏪")]
    + nats_semi("flash", "*T-NOBBER!* 🎯") + [ov(M1_SON, "SON *WAS AMAZED* 😳", 0.0, 1.6, 58)])

add("m_worth_10", "m1", "Worth 10. Nobody Had Done It. 😳",
    [withhook(M1_NOBODY, hk("*WORTH 10.*", "NOBODY HAD DONE IT. 😳", d=3.4))] + nats_semi("freeze", "*HE DID IT* 🎯")
    + [M1_DAD])

add("m_slowmo", "m1", "Dad's Dart In Slow Mo 🐢",
    [withhook(M1_SETUP, hk("DAD'S DART…", "*IN SLOW MO* 🐢", d=3.0)),
     dict(M1_SLOW, speed=0.35, **{"in": 1598.9})] + land(M1_LAND, "camflash", "*ON TOP* 🎯", 72)
    + [M1_AFTER, ov(M1_SON, "HIS *SON'S* REACTION 😳", 0.0, 1.8, 56)])

add("m_comeback", "m1", "Dad Hit 10… Son Came Back 😤",
    [withhook(M1_SETUP, hk("DAD HIT *10…*", "SON CAME BACK 😤", d=3.0)), M1_SLOW]
    + land(M1_LAND, "punch", "*T-NOBBER!* 🎯", 70) + [M1_DAD, ov(SON_WINS, "*SON WINS* 21–18 😤", 0.3, 3.0, 64)])

add("m_is_it_on", "m1", "Pause. Is It On Top? ⏸️",
    [frz("nats", 1599.6, 1.8, (2.05, 2.2), ((920, 680), (920, 690)), fx=["dim"], sfx=[("tick", 0.0)],
         overlays=[hk("PAUSE.", "*IS IT ON TOP?* ⏸️", d=1.8)]),
     rew(n(1597.0, 1599.6, z=2.0, c=(920, 680)), "FROM THE THROW ⏪")]
    + nats_semi("flash", "*YES. 10 POINTS.* 🎯") + [ov(M1_DAD, "VS *HIS OWN SON* 😈", 0.2, 1.6, 60)])

# ================================================================== 7 x M2 second T-nobber
# Same rule as set 12: #1's wide throw + landing, then #2's overhead (no clear wide shot of #2).
add("t_twice", "m2", "He Did It Twice 😳",
    one("flash", "*ONCE…* 🎯", hk("HE DID IT", "*TWICE* 😳", d=3.0))
    + land(M2_LAND, "camflash", "*TWICE!!* 🎯🎯", 76) + [M2_CROWD])

add("t_double", "m2", "Double T-Nobber Round 🎯🎯",
    one("punch", "*ONE* 🎯", hk("*DOUBLE* T-NOBBER", "ROUND 🎯🎯", d=3.0))
    + land(M2_LAND, "freeze", "*TWO* 🎯🎯", 80) + [ov(M2_TRIPLE, "*TRIPLE* ON THE LINE? 😳", 0.4, 2.8, 60)])

add("t_twenty", "m2", "20 Points From Two Darts 🤯",
    one("camflash", "*+10* 🎯", hk("*20 POINTS*", "FROM TWO DARTS 🤯", d=3.0))
    + land(M2_LAND, "flash", "*+10* 🎯", 84) + [ov(M2_CROWD, "= *20* 🤯", 0.6, 2.4, 72)])

add("t_count", "m2", "Count The T-Nobbers 👀",
    one("freeze", "*1…* 🎯", hk("COUNT THE", "*T-NOBBERS* 👀", d=3.0))
    + land(M2_LAND, "punch", "*2!!* 🎯", 90) + [M2_CROWD, M2_TRIPLE])

add("t_one_more", "m2", "One More Dart… For A Triple 😳",
    [withhook(M2_TRIPLE, hk("*ONE MORE DART…*", "FOR A TRIPLE 😳", d=3.4)), rew(M2_TRIPLE, "THE FIRST TWO ⏪")]
    + one("flash", "*#1* 🎯") + land(M2_LAND, "camflash", "*#2* 🎯", 80) + [M2_CROWD])

add("t_again_crowd", "m2", "The Crowd When He Did It Again 🔊",
    [withhook(M2_CROWD, hk("THE CROWD WHEN HE", "*DID IT AGAIN* 🔊")), rew(M2_CROWD)]
    + one("punch", "*FIRST ONE…* 🎯") + land(M2_LAND, "flash", "*AGAIN!!* 🎯", 76) + [M2_TRIPLE])

add("t_lucky", "m2", "Lucky? Do It Again Then 😏",
    one("camflash", "*LUCKY?* 🤔", hk("LUCKY?", "*DO IT AGAIN* THEN 😏", d=3.0))
    + land(M2_LAND, "freeze", "*HE DID* 😏🎯", 72) + [M2_CROWD, ov(M2_TRIPLE, "VS *HIS OWN SON* 😈", 0.4, 2.8, 60)])

# ------------------------------------------------------------------ day order: champion first each day
assert len(V) == 36 and len(CHAMP) == 13, (len(V), len(CHAMP))
_wc = [v for v in V if v[0] in CHAMP and v[1] != "nats"]
_nc = [v for v in V if v[1] == "nats"]
_c = []
while _wc or _nc:
    for src in (_nc, _wc):
        if src:
            _c.append(src.pop(0))
_by = {}
for v in V:
    if v[0] not in CHAMP:
        _by.setdefault(v[1], []).append(v)
_mix = []
while any(_by.values()):
    for s in ("m1", "qf", "m2"):
        if _by.get(s):
            _mix.append(_by[s].pop(0))
_order = []
for d in range(12):
    _order.append(_c.pop(0))
    _order.append(_mix.pop(0))
    _order.append(_c.pop(0) if d == 11 else _mix.pop(0))
assert not _c and not _mix

S13_ORDER, S13_CLIPS = [], {}
for i, (key, story, name, segs) in enumerate(_order):
    k = "x" + key
    S13_ORDER.append(k)
    S13_CLIPS[k] = dict(HYPE, name=name, story=story, corner_cta=CTAS[(i + 1) % len(CTAS)], segments=segs)
