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
    "07_kicked_out": dict(
        style="v2",
        segs=[[327.1, 331.4], [332.1, 354.9]],
        hook=["SPEED GOT {r:KICKED OUT}", "OF SCHOOL AT {y:16}"],
        colors={"FAME": "y", "NORMAL": "c", "TEENAGE": "c", "LIFE.": "c", "SCHOOL": "y", "16": "y",
                "KICKED": "r", "OUT.": "r", "WEIRD,": "p", "FAMOUS": "y", "PERSON.": "y", "REGULAR": "g",
                "KID,": "g", "ISOLATED.": "c", "NOBODY": "r", "FRIENDS": "g", "HERE.": "g"},
        fixes={},
        notes=[[337.2, 341.9, "*BACK TO SCHOOL AT 16*", "y"], [349.3, 351.55, "*FELT ISOLATED*", "c"]],
    ),
    "08_one_month_off": dict(
        style="v2",
        segs=[[394.2, 411.2], [488.5, 494.45], [495.5, 496.4]],
        hook=["SPEED'S LONGEST BREAK", "FROM STREAMING? {r:1 MONTH}"],
        colors={"DISCIPLINED.": "g", "FORGET": "r", "EVERY": "y", "DAY,": "y", "SINGLE": "y",
                "TENNESSEE": "c", "GATLINBURG": "c", "FAMILY": "p", "TRIP.": "p", "SETUP": "g", "STREAM.": "g",
                "LONGEST": "y", "BREAK": "y", "ONE": "r", "MONTH": "r", "CAREER.": "r", "13": "y", "CRAZY.": "p"},
        fixes={"Galingburg": "Gatlinburg"},
        notes=[[400.5, 403.0, "*STREAMED DAILY*", "y"], [404.4, 411.2, "*EVEN ON A FAMILY TRIP*", "c"],
               [488.5, 491.6, "*IN HIS WHOLE CAREER*", "r"]],
    ),
    "09_fifa_not_money": dict(
        style="v2",
        segs=[[1672.1, 1685.6], [1689.6, 1690.95], [1694.7, 1699.75], [1709.6, 1719.8]],
        hook=["SPEED CAN STREAM {g:FIFA GAMES}", "BUT IT'S {r:NOT ABOUT MONEY}"],
        colors={"REACHED": "y", "CRAZY.": "r", "STREAM": "c", "GAMES?": "c", "WHAT?": "y", "CONTENT": "y",
                "CREATOR": "y", "DREAM.": "g", "MONEY,": "r", "STREAMS.": "c", "FAR.": "y", "SATISFYING": "g",
                "PEOPLE,": "g", "GOOD": "g", "CONTENT.": "g", "FIRST?": "p"},
        fixes={"t": None, "-t": None, "-t?": None, "like,@1696.77": "like.../"},
        notes=[[1679.9, 1681.4, "*FIFA x FOX x YOUTUBE*", "g"], [1709.6, 1714.0, "*NOT ABOUT THE MONEY*", "r"]],
    ),
    "10_not_scared": dict(
        style="v2",
        segs=[[3223.3, 3237.73], [3240.8, 3258.4]],
        hook=["WHY SPEED ISN'T {r:SCARED}", "OF HIS BRAND {y:FAILING}"],
        colors={"CONCERNED": "c", "WRONG,": "r", "CONSISTENT,": "y", "PERSISTENT.": "y", "SUCCESSFUL": "g",
                "YEARS.": "c", "PREPARED": "g", "MENTAL": "p", "FAILING": "r", "STREAMS,": "r", "KEEP": "g",
                "GOING,": "g", "GOOD": "g", "SCARED": "r", "NOTHING,": "r", "NOTHING": None},
        fixes={},
        notes=[[3235.5, 3237.6, "*READY TO WAIT YEARS*", "c"], [3254.4, 3258.4, "*ZERO FEAR*", "r"]],
    ),
    "11_class_clown": dict(
        style="v3",
        segs=[[454.7, 484.66]],  # ends after "I streamed every day."
        hook=["SPEED WAS THE {y:CLASS CLOWN}", "WHO MADE UP {g:JOKES AT HOME}"],
        colors={"YOURSELF?": "c", "CLASSROOM": "y", "LAUGH.": "y", "JOKES,": "g", "HOME": "g", "30": "r",
                "MINUTES.": "r", "ENTERTAIN": "c", "PEOPLE.": "c", "HAND-IN-HAND": "p", "STREAMING.": "p",
                "ME,": "y", "CHAT": "g", "ENTERTAINING": "c"},
        fixes={"-in": None, "-hand": None, "hand@474.2": "hand-in-hand"},
        notes=[[460.7, 463.9, "*THE CLASS CLOWN*", "w"], [475.8, 478.3, "*JUST BEING HIMSELF*", "y"]],
    ),
    "12_hundred_countries": dict(
        style="v3",
        segs=[[1396.75, 1420.0], [1421.85, 1438.45]],  # Emma's full question; ends "...curiosity inside of us."
        hook=["SPEED HAS BEEN TO {g:100+ COUNTRIES}", "IT TAUGHT HIM {y:ONE THING}"],
        colors={"CULTURES": "c", "PLACES?": "c", "100": "g", "COUNTRIES.": "g", "ALL.": "g", "RURAL": "c",
                "POPULATED": "c", "VILLAGES,": "p", "TRIBES,": "p", "CULTURES,": "y", "RELIGIONS,": "y",
                "FOOD,": "y", "EVERYTHING.": "g", "HUMBLE.": "y", "TRAVELING,": "c",
                "PLAY": "p", "CURIOSITY": "g"},
        fixes={"countries.@1407.73": "countries,"},
        notes=[[1408.1, 1409.95, "*OVER 100 COUNTRIES*", "g"], [1421.9, 1425.6, "*STAY HUMBLE*", "y"]],
    ),
    "13_discipline": dict(
        style="v3",
        segs=[[1978.07, 1990.55], [2086.55, 2092.0], [2094.6, 2105.98]],
        crop={"1984.0": 0.71},  # wide two-shot: reframe from Emma to Speed when he answers
        hook=["SPEED'S GOAL IS {r:100 MILLION}", "HERE'S HOW HE {g:GETS THERE}"],
        colors={"GOAL": "y", "GOAL.": "y", "FREESTYLING": "c", "100": "r", "MILLION": "r", "YOUTUBE.": "r",
                "YOUTUBE": "r", "DREAM": "g", "IMPORTANT?": "c", "STOP,": "r", "STOP.": "r",
                "MOTIVATION.": "p", "DISCIPLINE.": "g", "DISCIPLINE": "g", "BEATS": "g"},
        fixes={},
        notes=[[1985.9, 1988.4, "*100M SUBSCRIBERS*", "r"], [2103.2, 2106.0, "*DISCIPLINE > MOTIVATION*", "g"]],
    ),
    "14_like_ronaldo": dict(
        style="v3",
        segs=[[3374.1, 3407.9]],
        hook=["WHO SPEED WANTS", "TO BE: {r:LIKE RONALDO}"],
        colors={"ASPIRE": "c", "BECOME?": "c", "FIRST": "g", "STEP.": "g", "RONALDO,": "r", "DISCIPLINE,": "y",
                "HARDWORKING.": "y", "EXPLORE,": "c", "GRIND,": "r", "PLAY.": "p", "KIDS": "y", "INSPIRED.": "g",
                "INSPIRE": "g", "KIDS.": "y", "ASPIRATION,": "y", "EMMA": "c", "GREDE.": "c"},
        fixes={"the@3406.06": "Emma", "imagery.": "Grede."},
        notes=[[3390.5, 3394.2, "*A ROLE MODEL*", "y"]],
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
            "words": words, "notes": c["notes"], "crop": c.get("crop", {}), "style": c.get("style", "v1")}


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
