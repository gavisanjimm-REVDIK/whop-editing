#!/usr/bin/env python3
"""Build aspire/clips/*.json from the episode transcript (aspire/transcript_words.json).

Each clip: segments, hook, word colours, word fixes and *notes*.
Colours: y yellow, g green, r red, c cyan, p pink. A colour key "WORD@time" pins one word.
"""
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(HERE, "transcript_words.json")))
WORDS = [(round(a, 2), round(b, 2), w.strip()) for s in T for a, b, w in s["w"]]

CLIPS = {
    "01_mom_paycheck": dict(
        segs=[[870.0, 880.95], [883.7, 895.95], [903.2, 905.55], [907.0, 919.6], [942.0, 944.3]],
        hook=["SPEED'S MOM {r:DIDN'T GET} STREAMING", "SO HE SHOWED HER {g:HIS $20 CHECK}"],
        colors={"SECRET": "y", "15": "y", "INTERNET,": "r", "YOUTUBE": "r", "REGULAR": "c", "PARENT.": "c",
                "SHOCKED": "r", "SCARED.": "r", "SOCIAL": "p", "MEDIA.": "p", "$20": "g", "GOOGLE": "g",
                "ADSENSE": "g", "DETROIT": "y", "DAD": "y", "REASON": "g", "ME.": "g"},
        fixes={},
        notes=[[908.3, 913.3, "*SHOWING HIS MOM*", "g"], [916.3, 919.6, "*MOVED IN WITH HIS DAD*", "y"]],
    ),
    "02_three_boxes": dict(
        segs=[[2158.5, 2185.5]],
        hook=["SPEED'S {y:3 BOXES} BEFORE HE", "SAYS {g:YES} TO ANY BRAND DEAL"],
        colors={"THREE": "y", "BOXES.": "y", "FIT": "g", "WHO": "g", "AM?": "g", "FANS": "c", "LOVE": "c",
                "FORCE": "r", "FAKE.": "r", "LOVE@2162.54": None, "SUSTAINABLE?": "g", "LONG": "g", "LASTING?": "g", "GO.": "y",
                "SMART.": "p"},
        fixes={"kinda": "kind of", "what@2170.2": "would", "love@2162.54": "love"},
        notes=[[2164.4, 2168.0, "*BOX 1*", "y"], [2168.1, 2175.9, "*BOX 2*", "y"], [2176.0, 2179.4, "*BOX 3*", "y"]],
    ),
    "03_cost_of_fame": dict(
        segs=[[1076.8, 1095.3], [1096.75, 1118.3]],
        hook=["THE {r:REAL COST} OF", "SPEED'S {y:FAME}"],
        colors={"FAMOUS": "y", "COST": "r", "DELI": "y", "PACK": "g", "GUM.": "g", "MALL": "c",
                "RESTAURANT": "p", "ONE": "r", "PERSON.": "r", "DOMINOES": "y", "SPEED,": "y",
                "ANYWHERE": "r", "EARTH.": "c", "WORLDWIDE.": "g", "EVERYWHERE.": "y"},
        fixes={"famous@1077.54": "fame", "dominoes": "domino"},
        notes=[[1099.0, 1101.5, "*ALL IT TAKES*", "r"]],
        crop={"1103": 0.73},  # wide shot: keep Speed in frame
    ),
    "04_after_the_stream": dict(
        segs=[[1151.2, 1180.4]],
        hook=["WHAT HAPPENS AFTER", "SPEED'S {c:STREAM ENDS}"],
        colors={"LONELY.": "c", "MILLIONS": "y", "INDONESIA": "g", "HOTEL": "c", "ROOM": "c", "ME.": "r",
                "MIRROR": "p", "HUMAN.": "y", "LONELY": "c", "REGULAR": "g", "EMOTIONS": "g"},
        fixes={"I@1153.04": "Like,", "can,@1153.06": "and"},
        notes=[[1165.6, 1168.5, "*AFTER THE STREAM*", "c"]],
    ),
    "05_rules": dict(
        segs=[[1751.4, 1773.8], [1774.55, 1781.45], [1790.75, 1794.2], [1795.5, 1799.95]],
        hook=["SPEED'S {y:RULES} TO", "MAKE IT AS A {g:CREATOR}"],
        colors={"CONTENT": "y", "KING.": "y", "DISCIPLINE.": "g", "SHOW": "c", "UP.": "c", "HOURS": "y",
                "REPS": "y", "NICHE.": "g", "YOURSELF.": "g", "FASTEST": "r", "ALIVE.": "r", "BARK.": "y",
                "SIUU,": "c", "COMFORTABLE": "p", "FANS.": "p", "RELATIONSHIP": "c", "EASY.": "r",
                "EASY": "r", "HARD.": "r"},
        fixes={"Sui,": "Siuu,", "is@1791.81": "is,", "not,@1791.95": None, "and@1796.59": "And"},
        notes=[[1755.2, 1764.3, "*RULE 1*", "y"], [1764.3, 1774.5, "*RULE 2*", "y"],
               [1774.6, 1781.6, "*RULE 3*", "y"], [1790.8, 1799.9, "*RULE 4*", "y"]],
    ),
    "06_barking": dict(
        segs=[[808.35, 835.5]],
        hook=["SPEED HAS BEEN {y:BARKING}", "SINCE HE WAS A {r:KID}"],
        colors={"SAME": "y", "PERSON.": "y", "HONEST.": "g", "BARKING": "y", "KID.": "r", "11,": "r",
                "12": "r", "KIDDING": "p", "PARENTS": "c", "DOING?": "c", "EXPRESSIVE": "g", "DANCING,": "p",
                "LAUGHING,": "y"},
        fixes={"-": None, "like@823": "like/"},
        notes=[[818.7, 821.6, "*AGE 11*", "r"]],
    ),
}


def build(name, c):
    words = []
    for a, b, w in WORDS:
        if not any(s - 0.05 <= a and a < e - 0.05 for s, e in c["segs"]):
            continue
        key = f"{w}@{a:g}"
        w = c["fixes"].get(key, c["fixes"].get(w, w))
        if w is None:
            continue
        for part in w.split():
            col = c["colors"].get(f"{part.upper()}@{a:g}", c["colors"].get(part.upper().rstrip("/")))
            if c["colors"].get(f"{part.upper()}@{a:g}", "") is None:
                col = None
            brk = part.endswith("/")
            part = part.rstrip("/")
            words.append([a, b, part + (f"|{col}" if col else "") + ("/" if brk else "")])
    return {"source": "footage/speed_2160.mp4", "segs": c["segs"], "hook": c["hook"],
            "words": words, "notes": c["notes"], "crop": c.get("crop", {})}


if __name__ == "__main__":
    out = os.path.join(HERE, "clips")
    os.makedirs(out, exist_ok=True)
    for name, c in CLIPS.items():
        spec = build(name, c)
        with open(os.path.join(out, name + ".json"), "w") as f:
            json.dump(spec, f, indent=1)
        dur = sum(e - s for s, e in c["segs"])
        print(f"{name}: {dur:.1f}s, {len(spec['words'])} words")
        print("   ", " ".join(w[2] for w in spec["words"]))
