"""Set 11: 36 variations for the Drive batch (Day 1-12, 3 per day).

Same verified moments as set 10 (T-nobber + loud crowd, clear gameplay, champion ending):
  WC final (espn): 11-11 race to 21, Rowan Slaymaker T-nobber, Mr. T's last chance, new champion
                   (hl notes: scoreboard Slaymaker 21, Mr. T 11), trophy, bucket of Popdarts dumped, lifted.
  WC final table end (r2): same T-nobber from behind the table.
  Nats (nats): Mr. T T-nobber vs 13-year-old son Colton, Colton wins 21-18, then wins it all
               ($6,000 check, trophy, a box of Popdarts dumped on him; commentary: 13 years old, 'crowned king of the sport').
Most open cold on the Popdarts shower (user's pick), then rewind to the gameplay. A few open on gameplay.
Variation axes: hook text, back-transition (flash / rewind / dim freeze), landing style
(camflash / flash+boom / freeze+tick / zoom punch), optional Mr. T last-chance beat, ending text, corner CTA.
"""
from clips_hl import W, Y, L, SIMPLE, hook, mid
from clips_set5 import auto, TOP, LOW

HYPE = dict(SIMPLE, sfx_level=0.18)
DROP = 440
CTAS = ["🎄 POPDARTS FOR CHRISTMAS 🎯", "🎄 GIVE THE GIFT OF POPDARTS", "🎄 SHOP POPDARTS THIS CHRISTMAS",
        "🎄 PUT POPDARTS UNDER THE TREE"]


def e(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="espn", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def n(a, b, z=1.78, c=(960, 540), **kw):
    return dict(src="nats", **{"in": a, "out": b}, zoom=z, center=c, **kw)


def r2(a, b, z=1.36, c=(500, 1180), **kw):
    return dict(src="r2", **{"in": a, "out": b}, zoom=z, center=c, ymin=460, drop=DROP, **kw)


def frz(src, at, d, z, c, **kw):
    return dict(src=src, freeze=d, at=at, **{"in": at, "out": at + 0.1}, zoom=z, center=c, **kw)


def txt(t, d, words, size=66):
    """words: 'PLAIN *GOLD* PLAIN' -> runs, *x* in yellow."""
    runs = []
    for i, part in enumerate(words.split("*")):
        if part:
            runs.append((part, Y if i % 2 else W))
    return auto(mid(t, d, *runs, size=size), LOW)


def hk(l1, l2, d=2.6):
    def runs(s):
        return [(p, Y if i % 2 else W) for i, p in enumerate(s.split("*")) if p]
    return auto(hook(runs(l1), runs(l2), d=d))


# ------------------------------------------------------------------ building blocks
def cold_open(story, h, back):
    """Popdarts-shower cold open with the hook, then a way back to the start of the game."""
    if story == "nats":
        open_ = n(2716.6, 2719.6, c=(1000, 560), drop=DROP, overlays=[h])
        src_back = dict(src="nats", **{"in": 2716.6, "out": 2719.6}, zoom=1.78, center=(1000, 560), drop=DROP)
    else:
        open_ = e(2824.6, 2827.6, c=(1010, 540), drop=DROP, overlays=[h])
        src_back = dict(src="espn", **{"in": 2824.6, "out": 2827.6}, zoom=1.78, center=(1010, 540), drop=DROP)
    segs = [open_]
    if back == "rewind":
        segs.append(dict(src_back, reverse=True, speed=4.0, gain=-10, fx=["desat"], sfx=[("whoosh", 0.0, 0.6)],
                         overlays=[txt(0.0, 0.75, "*REWIND* ⏪", 58)]))
    elif back == "dim":
        at = 2719.5 if story == "nats" else 2827.5
        segs.append(frz(src_back["src"], at, 0.9, 1.78, src_back["center"], drop=DROP, fx=["dim"],
                        sfx=[("tick", 0.0)], overlays=[txt(0.0, 0.9, "HOW IT *HAPPENED* 👇", 58)]))
    return segs, back == "flash"


def wc_game(land, land_txt, flash_in, last_chance, size=66):
    segs = [e(2752.6, 2754.6, c=(900, 540), flash=0.8 if flash_in else 0,
              sfx=[("whoosh", 0.0, 0.5)] if flash_in else []),
            e(2754.6, 2756.2, z=(1.78, 2.0), c=((900, 540), (900, 580)), speed=0.6)]
    T = dict(z=2.0, c=(1000, 560))
    if land == "freeze":
        segs += [e(2782.9, 2783.2, speed=0.5, ain=2756.2, **T),
                 frz("espn", 2783.2, 0.6, 2.1, (1000, 560), fx=["dim"], sfx=[("tick", 0.0)]),
                 e(2783.2, 2784.4, flash=0.9, ain=2756.5, overlays=[txt(0.0, 1.6, land_txt, size)], **T)]
    elif land == "punch":
        segs += [e(2782.9, 2783.3, speed=0.5, ain=2756.2, **T),
                 e(2783.3, 2784.4, z=(2.6, 2.0), c=(1000, 570), ease="out", ain=2756.6,
                   sfx=[("pop", 0.0, 0.12, {"level": 0.7})], overlays=[txt(0.0, 1.6, land_txt, size)])]
    elif land == "flash":
        segs += [e(2782.9, 2783.3, speed=0.5, ain=2756.2, **T),
                 e(2783.3, 2784.4, flash=1.0, ain=2756.6, sfx=[("boom", 0.0, 1.0, {"level": 0.5})],
                   overlays=[txt(0.0, 1.6, land_txt, size)], **T)]
    else:  # camflash
        segs += [e(2782.9, 2783.3, speed=0.5, ain=2756.2, **T),
                 e(2783.3, 2784.4, camflash=1.0, shake=(6, 3), ain=2756.6,
                   overlays=[txt(0.0, 1.6, land_txt, size)], **T)]
    segs.append(e(2760.8, 2763.0, c=(780, 540), ain=2757.7))
    if last_chance:
        segs.append(e(2791.0, 2796.5, z=(1.78, 2.0), c=((960, 540), (960, 470)),
                      overlays=[txt(0.3, 2.8, last_chance, 60)]))
        segs.append(e(2799.6, 2801.4, c=(960, 560)))
    return segs


def r2_game(land, land_txt, flash_in):
    segs = [r2(2.4, 5.35, z=(1.2, 1.36), c=((540, 1180), (500, 1180)), flash=0.8 if flash_in else 0,
               sfx=[("whoosh", 0.0, 0.5)] if flash_in else []),
            r2(5.35, 5.9, z=1.45, c=(490, 1140), speed=0.4)]
    if land == "freeze":
        segs += [frz("r2", 5.9, 0.6, 1.5, (490, 1140), ymin=460, drop=DROP, fx=["dim"], sfx=[("tick", 0.0)]),
                 r2(5.9, 8.2, z=(1.5, 1.1), c=((490, 1140), (540, 1040)), flash=0.8)]
    elif land == "punch":
        segs += [r2(5.9, 8.2, z=(1.9, 1.1), c=((490, 1140), (540, 1040)), ease="out",
                    sfx=[("pop", 0.1, 0.12, {"level": 0.7})])]
    else:
        segs += [r2(5.9, 8.2, z=(1.5, 1.1), c=((490, 1140), (540, 1040)), camflash=1.0, shake=(6, 3))]
    return segs


def nats_game(land, land_txt, flash_in, son_txt):
    segs = [n(1537.4, 1540.4, c=(880, 560), flash=0.8 if flash_in else 0,
              sfx=[("whoosh", 0.0, 0.5)] if flash_in else []),
            n(1598.6, 1599.5, z=1.9, c=(920, 680), speed=0.6, ain=1539.8)]
    if land == "freeze":
        segs += [frz("nats", 1599.5, 0.6, 2.05, (920, 680), fx=["dim"], sfx=[("tick", 0.0)]),
                 n(1599.5, 1600.3, z=2.05, c=(920, 680), flash=0.9, ain=1540.4,
                   overlays=[txt(0.0, 1.6, land_txt, 62)])]
    elif land == "punch":
        segs += [n(1599.5, 1600.3, z=(2.6, 2.05), c=(920, 680), ease="out", ain=1540.4,
                   sfx=[("pop", 0.0, 0.12, {"level": 0.7})], overlays=[txt(0.0, 1.6, land_txt, 62)])]
    elif land == "flash":
        segs += [n(1599.5, 1600.3, z=2.05, c=(920, 680), flash=1.0, ain=1540.4,
                   sfx=[("boom", 0.0, 1.0, {"level": 0.5})], overlays=[txt(0.0, 1.6, land_txt, 62)])]
    else:
        segs += [n(1599.5, 1600.3, z=2.05, c=(920, 680), camflash=1.0, shake=(6, 3), ain=1540.4,
                   overlays=[txt(0.0, 1.6, land_txt, 62)])]
    segs += [n(1541.0, 1543.0, c=(880, 540)),
             n(1806.0, 1809.6, c=(700, 560), ain=1802.0, flash=0.6, sfx=[("whoosh", 0.0, 0.5)],
               overlays=[txt(0.3, 3.0, son_txt, 66)])]
    return segs


def wc_end(kind, champ_txt):
    if kind == "lifted":
        return [e(2822.6, 2824.4, c=(1010, 540), drop=DROP, flash=0.7),
                e(2829.0, 2832.6, c=(1010, 540), drop=DROP, overlays=[txt(0.3, 3.0, champ_txt, 72)])]
    return [e(2822.6, 2824.6, c=(1010, 540), drop=DROP, flash=0.7, overlays=[txt(0.2, 1.8, champ_txt, 72)]),
            e(2829.0, 2832.0, c=(1010, 540), drop=DROP)]


def nats_end(champ_txt):
    return [n(2713.0, 2716.6, c=(1000, 560), drop=DROP, flash=0.6, overlays=[txt(0.4, 3.0, champ_txt, 64)])]


def nats_end_full(champ_txt):
    return [n(2713.0, 2721.0, c=(1000, 560), drop=DROP, flash=0.6, overlays=[txt(4.0, 3.6, champ_txt, 64)])]


# ------------------------------------------------------------------ the 36 variants
# (key, story, hook l1, hook l2, back, land, land text, last-chance/son text, ending, ending text)
WC_COLD = [
    ("why_shower", "WHY IS HE GETTING", "*SHOWERED* IN POPDARTS? 👀", "flash", "camflash", "*ON TOP* = 10 POINTS 🎯", None, "lifted", "*CHAMPION* 🏆"),
    ("what_winning", "THIS IS WHAT", "*WINNING* LOOKS LIKE 🏆", "rewind", "freeze", "*T-NOBBER!* 🎯", "MR. T'S *LAST CHANCE…* 😬", "trophy", "*NEW CHAMPION* 🏆"),
    ("earn_shower", "HOW DO YOU EARN", "A *POPDARTS SHOWER?* 🎉", "dim", "flash", "*RIGHT ON TOP* 🎯", None, "lifted", "*WON IT ALL* 🏆"),
    ("one_dart_this", "ONE DART", "LED TO *THIS…* 😳", "flash", "punch", "*STUCK IT* 🎯", "MR. T NEEDS *AN ANSWER* 😬", "trophy", "*CHAMPION* 🏆"),
    ("from_11_11", "FROM *11–11*", "TO *THIS* 🏆", "rewind", "camflash", "*10 POINTS* 🎯", None, "lifted", "*WINS 21–11* 🏆"),
    ("prize", "THE PRIZE FOR", "*WINNING IT ALL* 🎉", "dim", "freeze", "*ON TOP* = 10 POINTS 🎯", "*YOUR TURN,* MR. T 😬", "trophy", "*NEW CHAMPION* 🏆"),
    ("beat_mr_t", "HE BEAT *MR. T*", "FOR THIS 🏆", "flash", "flash", "*T-NOBBER!* 🎯", "MR. T'S *LAST CHANCE…* 😬", "lifted", "*CHAMPION* 🏆"),
    ("bucket", "THEY DUMPED A *BUCKET*", "OF POPDARTS ON HIM 😳", "rewind", "punch", "*RIGHT ON TOP* 🎯", None, "trophy", "*WON IT ALL* 🏆"),
    ("best_celebration", "BEST WAY TO", "*CELEBRATE A TITLE?* 🏆", "dim", "camflash", "*STUCK IT* 🎯", "MR. T NEEDS *AN ANSWER* 😬", "lifted", "*NEW CHAMPION* 🏆"),
    ("tied_then_this", "*11–11.* ONE DART.", "THEN *THIS* 🎉", "flash", "freeze", "*10 POINTS* 🎯", None, "trophy", "*WINS 21–11* 🏆"),
    ("watch_how", "WATCH HOW", "HE *WON IT* 👀", "rewind", "flash", "*ON TOP* = 10 POINTS 🎯", "*YOUR TURN,* MR. T 😬", "lifted", "*CHAMPION* 🏆"),
    ("wc_champ", "*WEST COAST*", "CHAMPION 🏆", "dim", "punch", "*T-NOBBER!* 🎯", None, "trophy", "*NEW CHAMPION* 🏆"),
    ("checklist", "TROPHY ✅", "*POPDARTS SHOWER* ✅", "flash", "camflash", "*RIGHT ON TOP* 🎯", "MR. T'S *LAST CHANCE…* 😬", "lifted", "*WON IT ALL* 🏆"),
    ("imagine", "IMAGINE", "*WINNING THIS* 🏆", "rewind", "freeze", "*STUCK IT* 🎯", None, "trophy", "*CHAMPION* 🏆"),
    ("rewind_why", "REWIND TO", "SEE *WHY* 👀", "rewind", "flash", "*10 POINTS* 🎯", "MR. T NEEDS *AN ANSWER* 😬", "lifted", "*WINS 21–11* 🏆"),
]
R2_COLD = [
    ("te_what_a_way", "WHAT A WAY", "*TO WIN* 🏆", "flash", "camflash", "*RIGHT ON TOP* 🎯", "*CHAMPION* 🏆"),
    ("te_guess", "GUESS WHAT", "HE *JUST DID* 👀", "rewind", "freeze", "*T-NOBBER!* 🎯", "*NEW CHAMPION* 🏆"),
    ("te_table_view", "THE TITLE DART", "FROM *THE TABLE* 👀", "dim", "punch", "*ON TOP* = 10 POINTS 🎯", "*WON IT ALL* 🏆"),
    ("te_shower", "*POPDARTS SHOWER*", "INCOMING 🎉", "flash", "freeze", "*STUCK IT* 🎯", "*CHAMPION* 🏆"),
    ("te_before", "THE DART BEFORE", "*THE TROPHY* 🏆", "rewind", "camflash", "*10 POINTS* 🎯", "*WINS 21–11* 🏆"),
    ("te_crowd", "WAIT FOR", "*THE CROWD* 🔊", "dim", "punch", "*RIGHT ON TOP* 🎯", "*NEW CHAMPION* 🏆"),
]
NATS_COLD = [
    ("teen_shower", "13-YEAR-OLD GETS A", "*POPDARTS SHOWER* 🎉", "flash", "camflash", "*T-NOBBER!* 🎯", "*SON WINS* 21–18 😳", "*13-YEAR-OLD* CHAMPION 🏆"),
    ("thirteen_champ", "*13 YEARS OLD.*", "CHAMPION. 🏆", "rewind", "freeze", "DAD'S DART: *ON TOP* 🎯", "BUT *SON WINS* 21–18 😳", "*$6,000* WINNER 🏆"),
    ("beat_dad", "HE BEAT *HIS DAD*", "TO GET HERE 🏆", "dim", "flash", "DAD HITS *10 POINTS* 🎯", "*SON WINS* 21–18 🤯", "*CHAMPION* 🏆"),
    ("six_k", "*$6,000*", "AT 13 YEARS OLD 😳", "flash", "punch", "*T-NOBBER!* 🎯", "*KID WINS* 21–18 🤯", "*SON WINS IT ALL* 🏆"),
    ("why_showered", "WHY IS HE GETTING", "*SHOWERED IN POPDARTS?* 👀", "rewind", "camflash", "DAD'S DART: *ON TOP* 🎯", "BUT *SON WINS* 21–18 😳", "*13-YEAR-OLD* CHAMPION 🏆"),
    ("kid_won", "THE KID", "*WON IT ALL* 🏆", "dim", "freeze", "DAD HITS *10 POINTS* 🎯", "*SON WINS* 21–18 😳", "*$6,000* WINNER 🏆"),
    ("son_beat_dad", "*SON* BEAT *DAD.*", "THEN THIS 🎉", "flash", "flash", "*T-NOBBER!* 🎯", "*KID WINS* 21–18 🤯", "*CHAMPION* 🏆"),
    ("dad_tnobber", "DAD HIT A *T-NOBBER…*", "SON STILL WON 😳", "rewind", "punch", "DAD'S DART: *ON TOP* 🎯", "*SON WINS* 21–18 🤯", "*SON WINS IT ALL* 🏆"),
    ("king_at_13", "*KING OF THE SPORT*", "AT 13 😳", "dim", "camflash", "DAD HITS *10 POINTS* 🎯", "BUT *SON WINS* 21–18 😳", "*13-YEAR-OLD* CHAMPION 🏆"),
]
WC_LIN = [
    ("lin_first_21", "*11–11.* FIRST TO 21", "WINS IT ALL 🏆", "camflash", "*ON TOP* = 10 POINTS 🎯", "MR. T'S *LAST CHANCE…* 😬", "lifted", "*CHAMPION* 🏆"),
    ("lin_watch_dart", "*11–11* IN THE FINAL.", "WATCH THIS DART 👀", "freeze", "*T-NOBBER!* 🎯", "MR. T NEEDS *AN ANSWER* 😬", "trophy", "*NEW CHAMPION* 🏆"),
    ("lin_one_dart", "ONE DART", "AT *11–11* 😳", "punch", "*RIGHT ON TOP* 🎯", "*YOUR TURN,* MR. T 😬", "lifted", "*WINS 21–11* 🏆"),
]
NATS_LIN = [
    ("lin_dad_vs_13", "DAD vs", "*13-YEAR-OLD SON* 😳", "flash", "*T-NOBBER!* 🎯", "*SON WINS* 21–18 😳", "*13-YEAR-OLD* CHAMPION 🏆"),
    ("lin_semi", "DAD vs SON", "IN THE *SEMI-FINAL* 😳", "freeze", "DAD'S DART: *ON TOP* 🎯", "BUT *SON WINS* 21–18 🤯", "*$6,000* WINNER 🏆"),
    ("lin_no_mercy", "FATHER vs SON.", "*NO MERCY* 😈", "camflash", "DAD HITS *10 POINTS* 🎯", "*KID WINS* 21–18 🤯", "*SON WINS IT ALL* 🏆"),
]

S11 = []  # ordered list of (key, clip)
_i = 0


def _add(key, story, name, segs):
    global _i
    S11.append(("v" + key, dict(HYPE, name=name, story=story, corner_cta=CTAS[_i % len(CTAS)], segments=segs)))
    _i += 1


for k, h1, h2, back, land, lt, lc, end, ct in WC_COLD:
    segs, fl = cold_open("wc", hk(h1, h2), back)
    _add(k, "wc", f"{h1} {h2}".replace("*", ""), segs + wc_game(land, lt, fl, lc) + wc_end(end, ct))
for k, h1, h2, back, land, lt, ct in R2_COLD:
    segs, fl = cold_open("wc", hk(h1, h2), back)
    _add(k, "r2", f"{h1} {h2}".replace("*", ""), segs + r2_game(land, lt, fl) + wc_end("lifted", ct))
for k, h1, h2, back, land, lt, st, ct in NATS_COLD:
    segs, fl = cold_open("nats", hk(h1, h2), back)
    _add(k, "nats", f"{h1} {h2}".replace("*", ""), segs + nats_game(land, lt, fl, st) + nats_end(ct))
for k, h1, h2, land, lt, lc, end, ct in WC_LIN:
    segs = [e(2751.0, 2752.6, c=(900, 540), overlays=[hk(h1, h2, d=3.2)])] + wc_game(land, lt, False, lc)
    _add(k, "wc_lin", f"{h1} {h2}".replace("*", ""), segs + wc_end(end, ct))
for k, h1, h2, land, lt, st, ct in NATS_LIN:
    segs = [n(1536.4, 1537.4, c=(880, 560), overlays=[hk(h1, h2, d=3.2)])] + nats_game(land, lt, False, st)
    _add(k, "nats_lin", f"{h1} {h2}".replace("*", ""), segs + nats_end_full(ct))

# spread the stories over the days: each day = WC broadcast + Nats + (table-end on even days, else WC)
pools = {}
for key, clip in S11:
    pools.setdefault(clip["story"].split("_")[0], []).append((key, clip))
_order = []
for d in range(12):
    _order += [pools["wc"].pop(0), pools["nats"].pop(0), pools["r2"].pop(0) if d % 2 == 0 else pools["wc"].pop(0)]
assert not any(pools.values())
S11_ORDER = [k for k, _ in _order]
S11_CLIPS = dict(_order)
