#!/usr/bin/env python3
"""Share pack for friends (not part of the main BYB batches).
Usage: python3 trevor/friends.py [f1 f2 ...] [--preview]  -> out/friends/<name>.mp4
Each f-video remixes a viral base in the speed style with its own mirror / grade / crop / emojis / hook / title,
so it never matches the main-account upload or another friend's upload."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import render, Timeline
from specs import SPECS, SPEED, EMO_SWAP, hook4

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "friends")
GRADES = {
    "warm": ",colorbalance=rm=0.05:bm=-0.05,eq=saturation=1.10",
    "cool": ",colorbalance=rm=-0.04:bm=0.05,eq=contrast=1.05",
    "punch": ",eq=contrast=1.10:saturation=1.15",
    "soft": ",eq=contrast=0.96:brightness=0.02:saturation=1.05",
    "teal": ",colorbalance=rs=-0.03:bs=0.03:rh=0.04:bh=-0.03",
}
EMO_SWAP2 = dict(EMO_SWAP, **{"\U0001F451": "\U0001F64C", "\U0001F4B0": "\U0001F911", "\U0001F3C6": "\U0001F947"})


def friend(base, name, title, hook_text, music, mirror, grade, zoom=0.94, shift=1, seed=41):
    def f():
        s = SPECS[base]()
        segs = []
        for sg in s["segments"]:
            sg = dict(sg)
            for k in ("crop", "crop_end"):
                if k in sg:
                    x, y, S = sg[k]
                    sg[k] = (x, y, S * zoom)
            segs.append(sg)
        old = s.get("style") != "speed"
        ov, has_hook = [], False
        for o in s["overlays"]:
            o = dict(o)
            if o["type"] == "emojichar":
                o["char"] = EMO_SWAP2.get(o["char"], o["char"])
            if o["type"] == "lowtext" and (o.get("cy") == 410 or (o.get("t0") == 0.25 and "y" in o)):
                o = hook4(hook_text, o["t1"])
                has_hook = True
            if old and o["type"] == "action":
                o.setdefault("pos", "top")
                o.setdefault("tok", "green")
            ov.append(o)
        if not has_hook:
            d0 = (segs[0]["out"] - segs[0]["in"]) / segs[0].get("speed", 1.0)
            if "split" in segs[0]:
                ov.append(hook4(hook_text, d0))
            else:  # no split: hook sits at the top of the box, above the heads
                ov.append(dict(hook4(hook_text, max(d0, 2.6)), cy=125))
        return dict(s, **SPEED, name=name, title=title, segments=segs, overlays=ov, music=music, mirror=mirror,
                    preset_shift=shift, grade_extra=GRADES[grade], seed=seed)
    return f


M = lambda f, g=-5, st=0.0: {"file": f, "start": st, "gain_db": g}
FRIENDS = {
    "f1": friend("v1", "f1_nba_goat_pick", ["Trevor Lawrence's NBA GOAT", "is NOT who you think"],
                 "*Who is Trevor Lawrence's\nNBA GOAT?*", M("song_wtf.mp3", -6), True, "warm"),
    "f2": friend("v2", "f2_natty_ticket_gift", ["We gave Trevor Lawrence", "his OWN natty ticket"],
                 "*What happens when you gift\nTrevor his OWN ticket?*", M("song_tspmo.mp3", -6), True, "cool", shift=2),
    "f3": friend("v3", "f3_tiger_card_gift", ["A $20,000 TIGER WOODS card", "for Trevor Lawrence"],
                 "*Would YOU give away a\n$20,000 Tiger card?*", M("song_chess.mp3", -5, 2.0), True, "punch"),
    "f4": friend("v4", "f4_20k_card_now_500", ["$20,000 card turned", "into $500?!"],
                 "*How does a $20,000 card\ndrop to $500?*", M("song_kai_suspense.mp3", -5), False, "teal", zoom=0.9,
                 shift=2),
    "f5": friend("v8", "f5_peyton_goated_auto", ["Peyton Manning said Trevor's", "auto is GOATED"],
                 "*What did Peyton Manning\nsay about Trevor's auto?*", M("song_saygoodbye.mp3", -7), True, "soft"),
    "f6": friend("v15", "f6_national_treasures_marino", ["National Treasures rip", "with Trevor Lawrence"],
                 "*Who did Trevor pull from\nNATIONAL TREASURES?*", M("song_chess.mp3", -5, 2.0), False, "punch",
                 zoom=0.9, shift=2),
    "f7": friend("v20", "f7_national_treasures_patch_price", ["What a NICE National", "Treasures patch costs"],
                 "*What is a NICE patch\nACTUALLY worth?*", M("song_kai_suspense.mp3", -5), True, "cool"),
    "f8": friend("v22", "f8_one_of_one_gap", ["The 1/1 price gap", "is INSANE"],
                 "*NFL 1/1 or Clemson 1/1:\nwhich is worth more?*", M("song_wtf.mp3", -6), True, "teal", shift=2),
    "f9": friend("v16", "f9_tiger_golf_goat", ["Trevor Lawrence wants", "TIGER in his foursome"],
                 "*Who's the first pick in\nTrevor's dream foursome?*", M("song_saygoodbye.mp3", -7), False, "soft",
                 zoom=0.9, shift=2),
    "f10": friend("v21", "f10_king_entrance", ["The KING has entered", "the room"],
                  "*How do you greet\nTrevor Lawrence?*", M("song_wtf.mp3", -6), True, "punch"),
}

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    preview = "--preview" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    for k in args or list(FRIENDS):
        spec = FRIENDS[k]()
        t = time.time()
        path = os.path.join(OUT, spec["name"] + ".mp4")
        d = render(spec, path, preview=preview)
        print(f"{k}: {d:.2f}s -> {path}  ({time.time() - t:.0f}s)", flush=True)
