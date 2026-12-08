#!/usr/bin/env python3
"""Mass pack: 60 viral remixes in 10 day folders of 6 (separate from the numbered batches).
Usage: python3 trevor/mass.py [m01 m02 ...] [--jobs N]  -> out/mass/day_XX/<name>.mp4 + CAPTIONS.txt per day
Every video takes its own hook style + words, intro, split layout, colour grade, mirror/zoom, emojis, caption
preset order and music, so no two uploads look alike."""
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import render, Timeline
from specs import (SPECS, restyle, act, sfx, hook4, EMO_SWAP, EMO_SWAP3, EMO_SWAP4, GRADE8)

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "mass")
SPLIT_FIRST = {"v3": ((410, 430), (960, 445)), "v4": ((1430, 470), (930, 405)), "v2": ((405, 435), (1080, 470))}
INTROS = ["zoomblur", "slide", "iris", "whitefade", "glitch", "blinds", "spin", "drop", "pixel", "zoomout", "shake",
          "wipe", "letterbox", "slideup", "flashblack"]
SPLITS = ["h", "v", "pip"]
PREFIX, OFF = "m", 0  # set 2 changes these (mass2.py)
MUSIC = [("song_wtf.mp3", 0.0, -6), ("song_tspmo.mp3", 0.0, -6), ("song_chess.mp3", 2.0, -5),
         ("song_kai_suspense.mp3", 0.0, -5), ("song_saygoodbye.mp3", 0.0, -7)]
EMOS = [None, EMO_SWAP, EMO_SWAP3, EMO_SWAP4]
CARD_CY = {"h": 410, "v": 410, "pip": 690}
STAMP_CY = {"h": 540, "v": 560, "pip": 640}

# (base, style, title, hook, extra)   style: box blank sticker stamp banner lower typed punch hook4
V = [
    ("v1", "box", "Trevor's NBA GOAT pick is WILD", "Trevor Lawrence's NBA GOAT?\nNot who you think", {}),
    ("v1", "stamp", "Trevor was asked for his NBA GOAT", "NBA GOAT?", {}),
    ("v1", "typed", "He skipped MJ AND LeBron", "*He skipped MJ and LeBron...*", {}),
    ("v1", "banner", "Trevor's NBA GOAT HOT TAKE", "Trevor's NBA GOAT\nisn't MJ or LeBron", {"tag": "HOT TAKE"}),
    ("v1", "sticker", "Guess Trevor Lawrence's NBA GOAT", "Guess Trevor's\nNBA GOAT", {}),
    ("v1", "lower", "Trevor ENDED the NBA GOAT debate", "Trevor's answer is wild", {"kicker": "NBA GOAT DEBATE"}),
    ("v1", "punch", "Not MJ. Not LeBron. Trevor picked HIM", "MJ? NO.\nLEBRON? NO.", {}),
    ("v1", "hook4", "Ask an NFL QB his NBA GOAT", "*Ask an NFL QB his NBA GOAT\nand you get THIS*", {}),
    ("v22", "blank", "What's a Trevor Clemson 1/1 worth?", "A Clemson 1/1 is worth ______", {}),
    ("v22", "stamp", "Trevor's Clemson 1/1 could hit SIX figures", "$500K+?", {}),
    ("v22", "banner", "PRICE CHECK: NFL 1/1 vs Clemson 1/1", "NFL 1/1\nvs Clemson 1/1", {"tag": "PRICE CHECK"}),
    ("v22", "typed", "One 1/1 is worth WAY more", "*One of these is worth WAY more...*", {}),
    ("v22", "sticker", "Which Trevor 1/1 would YOU keep?", "Which 1/1\nwould you keep?", {}),
    ("v22", "punch", "$2,000 vs $1M for the same QB", "$2,000\nVS $1M?", {}),
    ("v22", "lower", "The 1/1 gap NOBODY expected", "The gap is insane", {"kicker": "1 OF 1 VALUES"}),
    ("v3", "stamp", "Tiger Woods GAME-WORN auto for Trevor", "$20,000", {}),
    ("v3", "box", "Tiger Woods GAME-WORN patch auto", "Tiger Woods.\nGame-worn. Signed.", {}),
    ("v3", "typed", "Trevor's face when he saw THIS Tiger card", "*Wait for Trevor's face...*", {}),
    ("v3", "lower", "$20K of Tiger Woods on the table", "Worth $20,000", {"kicker": "TIGER WOODS PATCH AUTO"}),
    ("v3", "punch", "Trevor holds a $20K TIGER card", "TIGER\nWOODS", {}),
    ("v3", "hook4", "What would YOU do with this Tiger card?", "*What would you do with a\n$20K Tiger Woods card?*", {}),
    ("v3", "banner", "A Tiger Woods auto for the JAGS QB", "A Tiger Woods auto\nfor the Jags QB", {"tag": "SURPRISE"}),
    ("v4", "stamp", "This card dropped $19,500", "-$19,500", {}),
    ("v4", "blank", "From $20K to ______", "Worth $20K. Now it's ______", {}),
    ("v4", "banner", "MARKET CRASH: $20K card now $500", "$20,000 card\nnow $500", {"tag": "MARKET CRASH"}),
    ("v4", "typed", "Guess what this card is worth NOW", "*Guess what it's worth now...*", {}),
    ("v4", "sticker", "Would YOU still buy this card?", "Would you\nstill buy it?", {}),
    ("v4", "punch", "Trevor reacts to a $20K card going to $500", "$20K\nTO $500", {}),
    ("v4", "hook4", "It used to be $20,000...", "*It used to be $20,000.\nNow it's...*", {}),
    ("v16", "sticker", "Trevor's dream foursome: any human EVER", "Dream foursome.\nAny human. Go.", {}),
    ("v16", "stamp", "Trevor names the GOAT of golf", "GOAT?", {}),
    ("v16", "lower", "Trevor needed a WEEK for this answer", "Trevor needs a week", {"kicker": "DREAM FOURSOME"}),
    ("v16", "box", "Pick ANY golfer in history", "Pick ANY golfer\nin history", {}),
    ("v16", "typed", "Trevor's first pick was OBVIOUS", "*His first pick was obvious...*", {}),
    ("v16", "banner", "GOLF: Trevor's dream foursome revealed", "Trevor's dream\ngolf foursome", {"tag": "GOLF"}),
    ("v16", "punch", "Who's in Trevor Lawrence's DREAM foursome?", "DREAM\nFOURSOME", {}),
    ("v15", "banner", "PULL ALERT: National Treasures with Trevor", "National Treasures\nwith Trevor",
     {"tag": "PULL ALERT"}),
    ("v15", "box", "Trevor opens NATIONAL TREASURES", "Trevor opens\nNational Treasures", {}),
    ("v15", "stamp", "A DAN MARINO pull with Trevor watching", "MARINO?!", {}),
    ("v15", "typed", "Watch who comes out of THIS pack", "*Watch who comes out of this pack*", {}),
    ("v15", "hook4", "Trevor says Dan Marino could SLING it", "*Trevor's take on\nDan Marino*", {}),
    ("v15", "sticker", "Guess the National Treasures PULL", "Guess the\npull", {}),
    ("v20", "lower", "How the PROS open National Treasures", "How the pros open NT", {"kicker": "RIP LESSON"}),
    ("v20", "stamp", "A $15,000+ patch could be inside", "$15,000+", {}),
    ("v20", "blank", "Rule #1 of ripping National Treasures", "Rule #1 of ripping NT: ______", {}),
    ("v20", "punch", "DON'T touch the corners", "DON'T TOUCH\nTHE CORNERS", {}),
    ("v20", "typed", "Sweat it SLOW with Trevor", "*Sweat it slow...*", {}),
    ("v20", "box", "Is YOUR patch worth $15K?", "Is your patch\nworth $15K?", {}),
    ("v2", "stamp", "A SIGNED national championship ticket", "SIGNED", {}),
    ("v2", "box", "Trevor's OWN championship ticket", "Trevor's own\nchampionship ticket", {}),
    ("v2", "banner", "THROWBACK: the natty ticket is back", "The natty ticket\nis back", {"tag": "THROWBACK"}),
    ("v2", "hook4", "Keep it or FRAME it?", "*Would you keep it\nor frame it?*", {}),
    ("v2", "sticker", "From the stands to TREVOR'S hands", "From the stands\nto Trevor's hands", {}),
    ("v2", "punch", "Trevor's natty ticket came BACK", "NATTY\nTICKET", {}),
    ("v21", "punch", "The Traveling Trevors' KING arrives", "ALL HAIL\nTHE KING", {}),
    ("v21", "banner", "ARRIVAL: the Jags QB walks in", "The King\nhas arrived", {"tag": "ARRIVAL"}),
    ("v21", "typed", "When the REAL Trevor walks in", "*When the real Trevor walks in...*", {}),
    ("v21", "box", "Spot the REAL Trevor Lawrence", "Spot the\nREAL Trevor", {}),
    ("v21", "lower", "The Traveling Trevors meet the KING", "Meet the King", {"kicker": "TRAVELING TREVORS"}),
    ("v21", "stamp", "Trevor Lawrence's KING entrance", "THE KING", {}),
]
assert len(V) == 60 and len({v[2].lower() for v in V}) == 60
# round-robin over the clips so every day mixes different moments
_by = {}
for _j, _v in enumerate(V):
    _by.setdefault(_v[0], []).append(_j)
ORDER = []
while len(ORDER) < 60:
    for _b in list(_by):
        if _by[_b]:
            ORDER.append(_by[_b].pop(0))
V = [V[j] for j in ORDER]


def grade(i, rng):
    if i % 4 == 0:
        return ""  # some stay on the house grade
    h = rng.choice([-14, -9, -5, 5, 9, 14])
    sat = rng.choice([0.85, 0.92, 1.08, 1.15, 1.25])
    con = rng.choice([0.96, 1.0, 1.05, 1.1])
    warm = rng.choice([-0.05, -0.03, 0.03, 0.05])
    return f",hue=h={h}:s={sat},eq=contrast={con},colorbalance=rm={warm}:bm={-warm}"


def slug(t):
    import re
    return re.sub(r"[^a-z0-9]+", "_", t.lower()).strip("_")[:40]


def build(i):
    base, style, title, hook, extra = V[i]
    rng = random.Random(1000 + i + OFF * 7919)
    split = SPLITS[(i + i // 3 + OFF) % 3]
    if style == "typed" and split == "h":
        split = "v"
    intro = INTROS[(i * 7 + OFF * 4) % len(INTROS)]
    mf, ms, mg = MUSIC[(i * 3 + i // 5 + OFF) % len(MUSIC)]
    words = title.split()
    k = max(1, len(words) // 2)
    GRADE8[f"{PREFIX}{i}"] = grade(i + OFF, rng)
    inner = restyle(base, f"{PREFIX}{i + 1:02d}_{slug(title)}", [" ".join(words[:k]), " ".join(words[k:])], "x",
                    {"file": mf, "start": ms, "gain_db": mg}, intro, split, f"{PREFIX}{i}", mirror=rng.random() < 0.5,
                    shift=i % 3, zoom=rng.choice([0.9, 0.93, 0.96, 1.0]), split_first=SPLIT_FIRST.get(base),
                    emo=EMOS[(i + OFF) % 4])
    s = inner()
    d0 = (s["segments"][0]["out"] - s["segments"][0]["in"]) / s["segments"][0].get("speed", 1.0)
    t1 = min(max(2.6, d0), 3.2)
    ov = []
    for o in s["overlays"]:
        if o["type"] == "lowtext":
            continue
        if o["type"] == "image" and str(o.get("file", "")).startswith("vfx_"):
            continue
        if o["type"] in ("bigtext", "action", "trevor") and o["t0"] < t1:
            continue
        ov.append(o)
    hit = [sfx("sfx_pop.mp3", 0.25, -9)]
    if style == "typed":
        ov.append(act(hook, 0.25, t1, tok=rng.choice(["yellow", "cyan", "white"])))
        hit = [sfx("sfx_swoosh.mp3", 0.25, -10)]
    elif style == "punch":
        ov.append({"type": "bigtext", "text": hook, "tok": rng.choice(["yellow", "green:lemon", "red_outline:lemon"]),
                   "size": 92, "t0": 0.0, "t1": 1.4, "y": 830})
        ov.append({"type": "flash", "color": "white", "t0": 0.0, "dur": 0.12})
        hit = [sfx("sfx_minecraft_hit.mp3", 0.02, -8)]
        t1 = 1.4
    elif style == "hook4":
        ov.append(dict(hook4(hook, t1), cy=CARD_CY[split], size=56))
        hit = [sfx("sfx_swoosh.mp3", 0.2, -9)]
    else:
        cy = {"stamp": STAMP_CY[split], "banner": 1000, "lower": 1000}.get(style, CARD_CY[split])
        size = {"stamp": 84, "banner": 56, "lower": 60}.get(style, 52)
        ov.append(dict(extra, type="hookcard", style=style, text=hook, cy=cy, size=size, t0=0.25, t1=t1,
                       rot=rng.choice([-4, -2, 2, 4]) if style != "stamp" else rng.choice([-8, 7, 9])))
        if style == "stamp":
            hit = [sfx("sfx_minecraft_hit.mp3", 0.25, -7)]
        elif style in ("banner", "lower"):
            hit = [sfx("sfx_swoosh.mp3", 0.2, -8)]
    fx = [x for x in s.get("sfx", []) if x["t"] >= t1 - 0.2] + hit
    extra2 = {"caps_after": t1} if style == "typed" else {}
    return dict(s, overlays=ov, sfx=fx, one_text=True, seed=50 + i + OFF * 100, dz=True, **extra2), {
        "day": i // 6 + 1, "title": title, "hook": hook, "style": style, "intro": intro, "split": split}


def caption(meta):
    h = meta["hook"].replace("*", "").replace("\n", " ").replace("______", "___")
    return (f"{meta['title']}💀\n\n{h}\nWatch the next break live on Whatnot 👇\n"
            f"@backyardbreaks #BackyardBreaks #BBPulls #Whatnot")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    idx = [int(a[1:]) - 1 for a in args] if args else range(60)
    for i in idx:
        spec, meta = build(i)
        d = os.path.join(OUT, f"day_{meta['day']:02d}")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, spec["name"] + ".mp4")
        if os.path.exists(path) and "--force" not in sys.argv:
            continue
        t = time.time()
        dur = render(spec, path)
        print(f"m{i + 1:02d}: {dur:.2f}s -> {path} ({time.time() - t:.0f}s)", flush=True)
