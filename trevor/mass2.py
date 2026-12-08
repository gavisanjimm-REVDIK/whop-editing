#!/usr/bin/env python3
"""Mass pack, set 2: 60 more remixes with new hooks and titles, in 10 day folders of 6.
Usage: python3 trevor/mass2.py [n01 n02 ...] [--force] [--captions]
-> out/mass2/day_XX/<name>.mp4, and CAPTIONS_Day_X.txt per day with --captions.
Same engine as mass.py; PREFIX/OFF shift the intro, split, music, grade, mirror and emoji picks
so set 2 does not repeat set 1's looks."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mass
from engine import render

mass.PREFIX, mass.OFF = "n", 1
mass.OUT = OUT = os.path.join(os.path.dirname(mass.OUT), "mass2")

# (base, style, title, hook, extra). Only values already shown in the clips: no made-up card prices.
V = [
    ("v1", "typed", "Trevor's NBA GOAT answer had us SHOOK", "*We did NOT expect this answer...*", {}),
    ("v1", "sticker", "Who's Trevor Lawrence's NBA GOAT?", "Who's Trevor's\nNBA GOAT?", {}),
    ("v1", "punch", "Trevor picked the UNDERRATED GOAT", "NBA\nGOAT?", {}),
    ("v1", "box", "The Jags QB's NBA GOAT pick", "The Jags QB\npicks his NBA GOAT", {}),
    ("v1", "banner", "DEBATE: Trevor's NBA GOAT pick", "Trevor's NBA GOAT\npick", {"tag": "DEBATE"}),
    ("v1", "hook4", "Agree or disagree with Trevor's GOAT?", "*Agree or disagree with\nTrevor's NBA GOAT?*", {}),
    ("v1", "lower", "Trevor's GOAT pick started a fight", "Comment your GOAT", {"kicker": "NBA GOAT"}),
    ("v1", "stamp", "Trevor said WHO?", "WHO?!", {}),
    ("v22", "box", "Trevor's Clemson 1/1 vs his NFL 1/1", "Clemson 1/1\nvs NFL 1/1", {}),
    ("v22", "typed", "Guess which 1/1 is worth MORE", "*Guess which 1/1 is worth more...*", {}),
    ("v22", "stamp", "Same QB. Two 1/1s. HUGE gap", "1 OF 1", {}),
    ("v22", "hook4", "Clemson or NFL: which 1/1 wins?", "*Clemson 1/1 or NFL 1/1?\nPick one*", {}),
    ("v22", "banner", "1/1 SHOWDOWN: Clemson vs NFL", "Clemson 1/1\nvs NFL 1/1", {"tag": "SHOWDOWN"}),
    ("v22", "sticker", "Rate this 1/1 from 1 to 10", "Rate this 1/1\nfrom 1 to 10", {}),
    ("v22", "blank", "His Clemson 1/1 beats his NFL 1/1 by ______", "Clemson 1/1 wins by ______", {}),
    ("v3", "sticker", "Tiger Woods patch auto REVEAL", "Tiger Woods\npatch auto", {}),
    ("v3", "punch", "$20K TIGER on the table", "$20K\nTIGER", {}),
    ("v3", "box", "Trevor holds Tiger Woods game-worn", "Trevor holds\nTiger game-worn", {}),
    ("v3", "stamp", "Trevor couldn't believe this Tiger card", "TIGER!", {}),
    ("v3", "banner", "GOLF GRAIL: Tiger Woods patch auto", "Tiger Woods\npatch auto", {"tag": "GOLF GRAIL"}),
    ("v3", "lower", "A $20K Tiger card for a QB", "Tiger Woods. $20K", {"kicker": "GAME-WORN AUTO"}),
    ("v3", "typed", "Look what Trevor is holding", "*Look what Trevor is holding...*", {}),
    ("v4", "box", "$20,000 to $500. Ouch", "$20,000\nto $500", {}),
    ("v4", "stamp", "This card went to $500", "$500", {}),
    ("v4", "lower", "Card values CRASHED on this one", "$20K to $500", {"kicker": "PRICE DROP"}),
    ("v4", "hook4", "Would you buy a $20K card for $500?", "*Would you buy a $20K card\nfor $500 now?*", {}),
    ("v4", "punch", "From $20K to $500", "-$19,500", {}),
    ("v4", "banner", "OUCH: the card that lost $19,500", "Lost $19,500", {"tag": "OUCH"}),
    ("v4", "typed", "Trevor saw what this card is worth NOW", "*Trevor sees what it's worth now...*", {}),
    ("v16", "punch", "Trevor's golf foursome: any human ever", "ANY\nHUMAN", {}),
    ("v16", "hook4", "Who's in YOUR dream foursome?", "*Who's in your\ndream foursome?*", {}),
    ("v16", "banner", "FOURSOME: Trevor picks his dream group", "Trevor's dream\nfoursome", {"tag": "FOURSOME"}),
    ("v16", "stamp", "Trevor needed to THINK on this one", "HMM...", {}),
    ("v16", "sticker", "Golf with ANY three humans", "Golf with any\nthree humans", {}),
    ("v16", "blank", "Trevor's dream foursome: ______", "Dream foursome: ______", {}),
    ("v16", "typed", "Trevor picks his dream golf group", "*Trevor picks his dream group...*", {}),
    ("v15", "punch", "National Treasures RIP with Trevor", "NATIONAL\nTREASURES", {}),
    ("v15", "lower", "Dan Marino out of National Treasures", "A Marino pull", {"kicker": "NATIONAL TREASURES"}),
    ("v15", "banner", "RIP: National Treasures with the Jags QB", "National Treasures\nwith the Jags QB",
     {"tag": "LIVE RIP"}),
    ("v15", "sticker", "Trevor watches a Marino pull", "Trevor watches\na Marino pull", {}),
    ("v15", "stamp", "National Treasures HIT", "HIT!", {}),
    ("v15", "box", "Trevor's take on DAN MARINO", "Trevor's take\non Dan Marino", {}),
    ("v20", "sticker", "How to open National Treasures RIGHT", "How to open\nNT right", {}),
    ("v20", "lower", "The $15,000+ patch could be in here", "$15,000+ inside?", {"kicker": "RIP LESSON"}),
    ("v20", "hook4", "Do YOU sweat your packs slow?", "*Do you sweat\nyour packs slow?*", {}),
    ("v20", "stamp", "Careful with the CORNERS", "CAREFUL", {}),
    ("v20", "banner", "PRO TIP: opening National Treasures", "How the pros\nopen NT", {"tag": "PRO TIP"}),
    ("v20", "typed", "Never rip National Treasures FAST", "*Never rip it fast...*", {}),
    ("v2", "punch", "A SIGNED natty ticket", "SIGNED\nTICKET", {}),
    ("v2", "lower", "Trevor signs his own natty ticket", "Signed by Trevor", {"kicker": "NATTY TICKET"}),
    ("v2", "typed", "Trevor saw his OWN championship ticket", "*Trevor sees his own ticket...*", {}),
    ("v2", "stamp", "Trevor's championship ticket", "CHAMPS", {}),
    ("v2", "box", "Would you frame this ticket?", "Would you\nframe this ticket?", {}),
    ("v2", "banner", "MEMORY LANE: the natty ticket", "The natty ticket", {"tag": "MEMORY LANE"}),
    ("v21", "box", "The Traveling Trevors meet TREVOR", "The Traveling Trevors\nmeet Trevor", {}),
    ("v21", "sticker", "Which Trevor is the REAL one?", "Which Trevor\nis real?", {}),
    ("v21", "hook4", "When the Jags QB walks in", "*When the Jags QB\nwalks in...*", {}),
    ("v21", "punch", "The KING has arrived", "THE KING\nIS HERE", {}),
    ("v21", "typed", "The Traveling Trevors saw the REAL one", "*Then the real Trevor walked in...*", {}),
    ("v21", "banner", "ROYALTY: Trevor Lawrence walks in", "The King\nwalks in", {"tag": "ROYALTY"}),
]
assert len(V) == 60 and len({v[2].lower() for v in V}) == 60
assert not ({v[2].lower() for v in V} & {v[2].lower() for v in mass.V}), "titles repeat set 1"
_by = {}
for _j, _v in enumerate(V):
    _by.setdefault(_v[0], []).append(_j)
ORDER = []
while len(ORDER) < 60:
    for _b in list(_by):
        if _by[_b]:
            ORDER.append(_by[_b].pop(0))
mass.V = [V[j] for j in ORDER]


def write_captions():
    days = {}
    for i in range(60):
        spec, meta = mass.build(i)
        days.setdefault(meta["day"], []).append((spec["name"], meta))
    for d, items in days.items():
        lines = [f"DAY {d} - TITLES & CAPTIONS ({len(items)} videos)", ""]
        for name, m in items:
            hook = m["hook"].replace("*", "").replace("\n", " ").replace("______", "___")
            lines += ["=" * 50, name + ".mp4", f"TITLE: {m['title']}💀", "CAPTION:", hook,
                      "Watch the next break live on Whatnot 👇", "@backyardbreaks #BackyardBreaks #BBPulls #Whatnot", ""]
        p = os.path.join(OUT, f"day_{d:02d}", f"CAPTIONS_Day_{d}.txt")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write("\n".join(lines))


if __name__ == "__main__":
    if "--captions" in sys.argv:
        write_captions()
        sys.exit()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    idx = [int(a[1:]) - 1 for a in args] if args else range(60)
    for i in idx:
        spec, meta = mass.build(i)
        d = os.path.join(OUT, f"day_{meta['day']:02d}")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, spec["name"] + ".mp4")
        if os.path.exists(path) and "--force" not in sys.argv:
            continue
        t = time.time()
        dur = render(spec, path)
        print(f"n{i + 1:02d}: {dur:.2f}s -> {path} ({time.time() - t:.0f}s)", flush=True)
