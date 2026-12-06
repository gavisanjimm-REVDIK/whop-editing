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
        style="v4",
        segs=[[454.7, 484.66]],  # ends after "I streamed every day."
        hook=["SPEED WAS THE {y:CLASS CLOWN}", "WHO MADE UP {g:JOKES AT HOME}"],
        colors={"YOURSELF?": "c", "CLASSROOM": "y", "LAUGH.": "y", "JOKES,": "g", "HOME": "g", "30": "r",
                "MINUTES.": "r", "ENTERTAIN": "c", "PEOPLE.": "c", "HAND-IN-HAND": "p", "STREAMING.": "p",
                "ME,": "y", "CHAT": "g", "ENTERTAINING": "c"},
        fixes={"-in": None, "-hand": None, "hand@474.2": "hand-in-hand"},
        notes=[[460.7, 463.9, "*THE CLASS CLOWN*", "w"], [475.8, 478.3, "*JUST BEING HIMSELF*", "y"]],
    ),
    "12_hundred_countries": dict(
        style="v4",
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
        style="v4",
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
        style="v4",
        segs=[[3374.1, 3407.9]],
        hook=["WHO SPEED WANTS", "TO BE: {r:LIKE RONALDO}"],
        colors={"ASPIRE": "c", "BECOME?": "c", "FIRST": "g", "STEP.": "g", "RONALDO,": "r", "DISCIPLINE,": "y",
                "HARDWORKING.": "y", "EXPLORE,": "c", "GRIND,": "r", "PLAY.": "p", "KIDS": "y", "INSPIRED.": "g",
                "INSPIRE": "g", "KIDS.": "y", "ASPIRATION,": "y", "EMMA": "c", "GREDE.": "c"},
        fixes={"the@3406.06": "Emma", "imagery.": "Grede."},
        notes=[[3390.5, 3394.2, "*A ROLE MODEL*", "y"]],
    ),
    "15_six_figures": dict(
        style="v4",
        segs=[[2300.68, 2307.4], [2308.88, 2317.75], [2320.46, 2331.85], [2338.58, 2341.1], [2348.38, 2358.4]],
        hook=["SPEED MADE {g:SIX FIGURES} AT 15", "HERE'S {y:WHAT HE DID} WITH IT"],
        colors={"15.": "y", "15,": "y", "SIX": "g", "FIGURES.": "g", "PC": "c",
                "STREAM": "c", "BETTER.": "c", "CREATING": "p", "CONTENT.": "p", "INVESTING": "g",
                "CAREER.": "g", "TWO": "r", "CARS": "r", "TOURS.": "c", "BIG": "y", "MOMENTS,": "y",
                "INVEST": "g"},
        fixes={"probably,": None, "with@2348.38": "With"},
        notes=[[2302.1, 2306.9, "*AGE 15*", "y"], [2338.58, 2341.1, "*ONLY 2 CARS*", "r"]],
    ),
    "16_moms_house": dict(
        style="v4",
        segs=[[2374.9, 2379.45], [2385.2, 2398.6], [2404.84, 2412.35], [2417.16, 2426.9]],
        crop={"2374.9": 0.27},  # wide shot while Emma asks: frame Emma (Speed leans out of frame)
        hook=["SPEED'S {g:FIRST BIG PURCHASE}", "WAS {y:FOR HIS MOM}"],
        colors={"HOUSE?": "y", "FAMILY": "c", "MEMBERS?": "c", "FIRST": "g", "BIG": "g", "PURCHASE": "g",
                "PURCHASE.": "g", "MOM": "y", "HOUSE.": "y", "DAD": "c", "CAR.": "c", "CAR,": "c", "HOUSE": "c",
                "NERD": "p", "GAME.": "g", "ANIME.": "p", "JEWELRY": "r", "KEY": "y", "FACTOR": "y",
                "MONEY@2424.66": "r", "NOT": "r"},
        fixes={},
        notes=[[2385.8, 2388.6, "*FIRST BIG PURCHASE*", "g"], [2417.3, 2422.1, "*NOT ABOUT THE MONEY*", "y"]],
    ),
    "17_three_barriers": dict(
        style="v4",
        segs=[[1493.19, 1497.3], [1498.35, 1518.3], [1519.39, 1528.2]],
        hook=["SPEED'S {c:3 BARRIERS}", "BETWEEN HIM AND {y:HIS FANS}"],
        colors={"QUALITY": "g", "TIME": "g", "THREE@1498.69": "c", "BARRIERS": "c", "OUTSIDE,": "y", "SECOND": "p",
                "BARRIER.": "p", "TIKTOK": "p", "CLIPS,": "p", "INNER": "g", "BARRIER,": "g", "STREAMS@1516.85": "g",
                "LOSE": "r", "CONNECTION": "r"},
        fixes={"outside,@1501.67": None},
        notes=[[1500.43, 1504.2, "*BARRIER 1*", "y"], [1504.39, 1510.7, "*BARRIER 2*", "p"],
               [1511.27, 1518.3, "*BARRIER 3*", "g"]],
    ),
    "18_mirrors": dict(
        style="v4",
        segs=[[1316.96, 1322.85], [1324.04, 1325.75], [1327.5, 1349.35], [1351.6, 1361.95]],
        hook=["SPEED SAYS HIS STREAMS ARE", "{c:MIRRORS} TO {g:THE WORLD}"],
        colors={"CONNECTED": "g", "TRADITIONAL": "r", "TELEVISION": "r", "NEW": "g", "SOCIETY.": "g",
                "GENERATION.": "y", "MIRRORS": "c", "WORLD.": "c", "70-YEAR-OLD": "y", "GHANA,": "y",
                "10-YEAR-OLD": "g", "PERU,": "g", "RELATE": "p", "CAPTURING": "p", "NATURAL,": "g", "RAW.": "r"},
        fixes={"70@1343.83": "70-year-old", "10@1346.39": "10-year-old", "-year": None, "-old": None,
               "streams@1348.93": "streams."},
        notes=[[1343.0, 1347.5, "*FROM GHANA TO PERU*", "y"], [1358.5, 1361.9, "*NATURAL AND RAW*", "r"]],
    ),
    # ---- set 5 (v5: v4 edit + PIPELINE.md add-ons, 4K). fx times are episode seconds; broll = trailer second
    "19_find_me_250k": dict(
        style="v5",
        segs=[[296.25, 303.74], [304.04, 305.65], [307.82, 317.04]],
        hook=["FIND SPEED, WIN", "{y:$250,000}"],
        colors={"DR.": "c", "SQUATCH": "c", "FAN": "y", "FINDS": "y", "$250,000": "g", "CLUES.": "p",
                "GOING?": "c", "FANS,": "y", "FANS": "y", "FIND@314.32": "r", "ME.@314.6": "r",
                "INTERACT": "g", "MUCH.": "g"},
        fixes={"Like@296.2": None, "$250@301.06": "$250,000", "$250@309.86": "$250,000", ",000": None},
        notes=[],
        fx={"ask": "COULD YOU FIND SPEED?",
            "card": {"type": "counter", "title": "PRIZE", "value": 250000, "prefix": "$"},
            "broll": [[300.4, 303.3, 34.5], [309.3, 311.1, 55.0]],
            "wait": 311.2, "reveal": 313.08, "stat": ["$250,000", "FANS ON THE HUNT"],
            "end_q": "WOULD YOU JOIN THE HUNT?"},
    ),
    "20_million_one_week": dict(
        style="v5",
        segs=[[1998.17, 2015.58], [2020.23, 2023.13]],
        hook=["{y:1 MILLION} IN", "ONE WEEK"],
        colors={"MILESTONE,": "c", "MILLION?": "y", "16.": "c", "WHOA,": "p", "MILLION": "y",
                "SUBSCRIBERS?": "y", "WEEK.": "g", "WEEK,": "g", "FAST.": "r", "300,000": "p",
                "SLOGGING": "p", "AWAY.": "p", "SHUT": "r", "UP.": "r"},
        fixes={"300@2013.31": "300,000", ",000": None},
        notes=[],
        fx={"ask": "HOW FAST DID IT HAPPEN?",
            "card": {"type": "graph", "title": "SUBSCRIBERS", "value": 1000000},
            "broll": [[2003.71, 2006.6, 11.5], [2008.57, 2010.3, 9.6]],
            "wait": 2011.5, "reveal": 2013.31, "stat": ["1M IN 1 WEEK", "VS 300,000"],
            "end_q": "WHAT'S YOUR BIGGEST MILESTONE?"},
    ),
    "21_shoe_5999": dict(
        style="v5",
        segs=[[2700.08, 2703.84], [2707.46, 2710.68], [2716.12, 2722.78], [2728.5, 2736.85]],
        hook=["SPEED CHOSE {y:SOLO}", "OVER BRANDS"],
        colors={"OWN": "y", "PARTNERSHIP.": "c", "EXPENSIVE.": "r", "HARDER.": "r", "RISK": "y",
                "TAKER": "y", "PASSION": "p", "BRAND.": "c", "SMILE.": "g", "ACCESSIBLE.": "g", "$59.99": "g",
                "COUNTRY.": "y", "CHEAP": "r", "SHOE.": "r"},
        fixes={"$59@2732.8": "$59.99", ".99": None},
        notes=[],
        fx={"ask": "WHY NOT PARTNER UP?",
            "card": {"type": "versus", "left": ["SOLO", "HIS OWN BRAND"], "right": ["PARTNER", "THE EASY WAY"]},
            "broll": [[2716.12, 2718.9, 58.0], [2719.7, 2722.6, 59.4]],
            "wait": 2729.6, "reveal": 2732.68, "stat": ["$59.99", "IN EVERY COUNTRY"],
            "end_q": "WOULD YOU COP IT AT $59.99?"},
    ),
    "22_hundred_not_99": dict(
        style="v5",
        segs=[[172.96, 180.22], [180.42, 182.02], [196.22, 208.56]],
        hook=["WHAT {y:OLDER PEOPLE}", "DON'T GET"],
        colors={"TWICE": "y", "AGE": "y", "UNDERSTAND?": "c", "FOLLOW": "g", "MYSELF.": "g", "ACHIEVE": "c",
                "100%.": "y", "99": "r", "REGRESSION.": "r", "FAILING,": "p", "LOSING": "r", "OVERALL.": "r"},
        fixes={"So@172.94": None, "what@172.96": "What"},
        notes=[],
        fx={"ask": "WHAT DOES SPEED KNOW?",
            "card": {"type": "slots", "lead": "I GO", "answer": "100", "tail": "%"},
            "broll": [[180.42, 197.8, 13.5]],
            "wait": 199.3, "reveal": 200.48, "stat_t": 202.02, "stat": ["NEVER 99", "100% OR NOTHING"],
            "end_q": "100% OR 99%? BE HONEST"},
    ),
    # ---- set 6 (v5 simple: intro cutout, one early card, one stat card, freeze-frame fade-out)
    "23_200m_cant_slow": dict(
        style="v5",
        segs=[[1800.27, 1812.2], [1813.25, 1821.5]],
        hook=["SPEED'S HARDEST PART", "AT {y:200 MILLION}"],
        colors={"HARDEST": "c", "PART?": "c", "MAINTAINING,": "y", "MAINTENANCE.": "y", "200": "g",
                "MILLION": "g", "FOLLOWERS": "g", "GROW,": "p", "CAN'T": "r", "SLOW@1814.27": "r",
                "PERSONAL": "c", "BUSINESS": "r", "SLOWS": "r", "DOWN.@1821.21": "r"},
        fixes={},
        notes=[],
        fx={"card": {"type": "graph", "title": "FOLLOWERS", "value": 200000000, "xlab": ["START", "NOW"]},
            "wait": 1819.95, "reveal": 1820.63, "stat": ["200M+", "CAN'T SLOW DOWN"]},
    ),
    "24_youtube_ceo_call": dict(
        style="v5",
        segs=[[2062.1, 2082.2]],
        hook=["WHEN {y:YOUTUBE'S CEO}", "CALLS YOU"],
        colors={"GOLD": "y", "MEDAL,": "y", "IMPORTANT": "c", "10": "p", "MILLION": "p",
                "SUBSCRIBERS.": "p", "CALL?": "c", "CEO": "r", "HANG": "c", "OUT?": "c", "40": "g",
                "MILLION.": "g", "40,": "g", "50": "g", "CALL@2078.74": "y", "THEN?": "y", "SUBS.": "g"},
        fixes={},
        notes=[],
        fx={"card": {"type": "slots", "lead": "NEED", "answer": "40", "tail": "M"},
            "wait": 2073.8, "reveal": 2075.44, "stat_t": 2077.44, "stat": ["40-50M", "SUBS, HE THINKS"]},
    ),
    "25_classical_music": dict(
        style="v5",
        segs=[[3473.64, 3491.38]],
        hook=["SPEED'S {y:SURPRISING}", "GYM MUSIC"],
        colors={"SURPRISED": "y", "LEARN": "y", "CLASSICAL": "c", "MUSIC.": "c", "DO?": "p",
                "COMPOSERS?": "p", "WORKING": "g", "OUT,": "g", "MUSIC": "c", "BACK,": "y", "THEN.": "y"},
        fixes={},
        notes=[],
        fx={"card": {"type": "versus", "left": ["HYPE", "WHAT YOU'D GUESS"], "right": ["???", "WHAT HE PLAYS"]},
            "wait": 3487.3, "reveal": 3487.82, "stat": ["CLASSICAL", "EVEN WHEN HE WORKS OUT"]},
    ),
    "26_room_for_unexpected": dict(
        style="v5",
        segs=[[661.3, 666.6], [677.6, 681.0], [685.76, 690.3], [690.68, 695.5]],
        hook=["SPEED'S {y:15-20 PERSON}", "TOUR TEAM"],
        colors={"15-20": "y", "MAN": "y", "TEAM": "y", "PRODUCTION.": "c", "THREE": "p", "FOUR": "p",
                "CAMERAMEN.": "p", "ROOM": "g", "UNEXPECTED.": "g", "UNEXPECTED": "g", "MOMENTS": "g",
                "MOST.": "y", "WHATEVER": "p", "HAPPENS,": "p", "HAPPENS.": "p", "HERE.": "c", "CAREER": "r", "RAMPED": "r", "UP.@695.4": "r"},
        fixes={"15@662.14": "15-20", "-20": None, "cameramans.": "cameramen."},
        notes=[],
        fx={"card": {"type": "versus", "left": ["PLANNED", "SECURITY, CARS, HOTELS"],
                     "right": ["UNPLANNED", "THE UNEXPECTED"]},
            "wait": 691.5, "reveal": 693.52, "stat": ["UNEXPECTED", "HOW HIS CAREER RAMPED UP"]},
    ),
}


def pad_ends(segs, room=0.35):
    """let each segment end breathe: up to `room` s more, stopping 0.08 s before the next word"""
    out = []
    for s, e in segs:
        la, lb = max((a, b) for a, b, w in WORDS if s - 0.05 <= a < e - 0.05)  # last word in the segment
        nxt = min([a for a, b, w in WORDS if a > la + 0.01] + [e + 5])
        out.append([s, round(max(lb - 0.02, min(e + room, nxt - 0.08)), 2)])
    return out


def build(name, c):
    if c.get("style") == "v5":
        c = dict(c, segs=pad_ends(c["segs"]))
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
            "words": words, "notes": c["notes"], "crop": c.get("crop", {}), "style": c.get("style", "v1"),
            **({"fx": c["fx"]} if "fx" in c else {})}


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
