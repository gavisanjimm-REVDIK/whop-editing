"""MODULE 9 — PROTISTA (SLG 9.1–9.4)."""
import math
import random
from engine import (W, H, C, brick, plate_top, tile, text, rich_bullet, font, text_w, set_c,
                    rrect, alpha, shade, clamp, lerp, prog, ease_out_back, ease_out_bounce,
                    ease_out_cubic, ease_in_out, stud_top, arrow, curved_arrow, star, burst,
                    brick_confetti)
from scenes import (TitleScene, LessonScene, BulletsScene, CompareScene, QuizScene, AlertScene,
                    FixScene, RecapScene, CustomScene, heading)
from diagrams import Graph, tag, pop, drop, panel, membrane_ring
import organisms as org

FILENAME = 'Module9_Protista_BrickBio.mp4'
L1, L2, L3, L4 = ('9.1 Meet the Protists', '9.2 Excavata & SAR', '9.3 Archaeplastida & Unikonta',
                  '9.4 Importance')


# ============================================================ classification timeline
def d_timeline(S, ctx, t):
    heading(ctx, 'WHERE DO PROTISTS BELONG?', t, size=62, sub='the "misfits" of classification')
    tl = S.tl
    ev = [('1866', 'Ernst Haeckel', 'Kingdom PROTISTA\n"Father of Protistology"', 'blue', 0),
          ('1950s', 'H. Copeland', 'supports Haeckel\'s\nthird kingdom', 'teal', 1),
          ('1969', 'R. Whittaker', '5 kingdoms: Monera,\nProtista, Plantae,\nFungi, Animalia', 'purple', 2),
          ('1970s–90s', 'Lynn Margulis', 'only multicellular,\nmulti-tissued = plant,\nfungus or animal', 'red', 3),
          ('1990', 'Carl Woese', '3 DOMAINS:\nArchaea, Bacteria,\nEukarya', 'orange', 4)]
    y = 330
    set_c(ctx, C['white'])
    ctx.set_line_width(10)
    ctx.move_to(120, y)
    ctx.line_to(120 + 1680 * ease_out_cubic(prog(t, 0.3, 1.5)), y)
    ctx.stroke()
    for i, (yr, who, what, col, b) in enumerate(ev):
        p = pop(t, tl.b(min(b, len(S.beats) - 1)))
        if p <= 0:
            continue
        x = 250 + i * 355
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(p, p)
        brick(ctx, -130, -44, 260, 88, C[col], stud_w=28)
        text(ctx, yr, 0, -32, 46, C['white'], heavy=True, shadow=False)
        tile(ctx, -165, 90, 330, 330, C['white'], radius=16, border_studs=False)
        text(ctx, who, 0, 104, 32, C[col], heavy=True, shadow=False, max_w=310)
        text(ctx, what, 0, 160, 27, C['black'], bold=True, shadow=False, max_w=310)
        ctx.restore()
    if len(S.beats) > 5 and t > tl.b(5):
        p = prog(t, tl.b(5), 0.4)
        tile(ctx, 260, 820, 1400, 110, C['yellow'], a=p, radius=16, border_studs=False)
        text(ctx, 'Today: protists are spread across SEVERAL eukaryotic clades (not one kingdom)',
             960, 875, 34, C['black'], bold=True, a=p, valign='middle', max_w=1340)


def s_timeline(S):
    for b in range(min(6, len(S.beats))):
        S.snd(S.tl.b(b) + 0.1, 'snap', 0.7)


# ============================================================ motility
def d_motility(S, ctx, t):
    heading(ctx, 'HOW PROTISTS MOVE', t, size=68)
    tl = S.tl
    cards = [('PSEUDOPODIA', '"false feet" · amoeboid motion', org.amoeba, 'pink', 0),
             ('FLAGELLA', 'long whips · e.g. Chlamydomonas', org.green_alga, 'green', 2),
             ('CILIA', 'many short hairs · e.g. Paramecium', org.paramecium, 'sky', 3)]
    for i, (nm, sub, fn, col, b) in enumerate(cards):
        p = prog(t, tl.b(b), 0.45)
        panel(ctx, 90 + i * 590, 260, 560, 420, nm, C[col], p=p, tc=C['black'] if col == 'sky' else None)
        if p >= 1:
            cx = 90 + i * 590 + 280
            wob = math.sin(t * 1.5) * 60
            fn(ctx, cx + wob, 470, 1.6, t)
            text(ctx, sub, cx, 600, 27, C['black'], bold=True, shadow=False, max_w=520)
    p = prog(t, tl.b(1), 0.4)
    if p > 0:
        types = [('LOBOPODIA', 'Amoeba · blunt lobes'), ('FILOPODIA', 'Euglypha · thin threads'),
                 ('RETICULOPODIA', 'forams · net-like'), ('AXOPODIA', 'Actinophrys · stiff spikes')]
        for j, (a_, b_) in enumerate(types):
            pj = pop(t, tl.b(1) + j * 0.45)
            if pj <= 0:
                continue
            ctx.save()
            ctx.translate(290 + j * 450, 790)
            ctx.scale(pj, pj)
            brick(ctx, -205, -60, 410, 130, C['pink'], stud_w=28)
            text(ctx, a_, 0, -44, 34, C['white'], heavy=True, shadow=False)
            text(ctx, b_, 0, 4, 26, C['black'], bold=True, shadow=False)
            ctx.restore()


def s_motility(S):
    for j in range(4):
        S.snd(S.tl.b(1) + j * 0.45 + 0.05, 'pop', 0.6)
    for b in (0, 2, 3):
        S.snd(S.tl.b(b) + 0.1, 'snap', 0.7)


# ============================================================ supergroups tree
def d_supergroups(S, ctx, t):
    heading(ctx, 'THE 4 SUPERGROUPS', t, size=68, sub='modern classification by evolutionary relatedness')
    tl = S.tl
    groups = [('EXCAVATA', 'feeding groove', 'teal', [org.euglena, org.trypanosome]),
              ('SAR CLADE', 'Stramenopiles · Alveolates · Rhizarians', 'orange', [org.diatom, org.dino]),
              ('ARCHAEPLASTIDA', 'red & green algae (+ plants)', 'green', [org.green_alga, org.seaweed]),
              ('UNIKONTA', 'amoebozoans · opisthokonts', 'purple', [org.amoeba, org.choano])]
    rx, ry = 960, 930
    for i, (nm, sub, col, fns) in enumerate(groups):
        b = min(i + 1, len(S.beats) - 1)
        p = prog(t, tl.b(b), 0.6)
        if p <= 0:
            continue
        x = 250 + i * 473
        set_c(ctx, C['white'])
        ctx.set_line_width(9)
        ctx.move_to(rx, ry)
        ctx.line_to(lerp(rx, x, p), lerp(ry, 660, p))
        ctx.stroke()
        pp = pop(t, tl.b(b) + 0.3)
        if pp <= 0:
            continue
        ctx.save()
        ctx.translate(x, 470)
        ctx.scale(pp, pp)
        tile(ctx, -215, -190, 430, 390, C['white'], radius=18)
        brick(ctx, -195, -170, 390, 70, C[col], stud_w=26)
        text(ctx, nm, 0, -160, 34, C['white'], heavy=True, shadow=False, max_w=370)
        fns[0](ctx, -90, -10, 0.95, t)
        fns[1](ctx, 90, -10, 0.95, t)
        text(ctx, sub, 0, 100, 26, C['black'], bold=True, shadow=False, max_w=380)
        ctx.restore()
    tag(ctx, 'EUKARYA', rx, ry + 10, C['navy'], size=30, p=prog(t, 0.5, 0.4))


def s_supergroups(S):
    for i in range(4):
        S.snd(S.tl.b(min(i + 1, len(S.beats) - 1)) + 0.3, 'snap', 0.8)


# ============================================================ crime case
def d_case(S, ctx, t):
    heading(ctx, 'CASE FILE: THE COASTAL DINNER', t, size=60, sub='Cabucgayan, Biliran · two diners collapse')
    tl = S.tl
    clues = [('fresh OYSTERS (shellfish)', org.fish), ('house facing the SEA', org.globe),
             ('rotten-egg smelling water jar', org.bubbles), ('empty paracetamol packs', org.pill)]
    for i, (s_, fn) in enumerate(clues):
        p = pop(t, tl.b(0) + 0.4 + i * 0.5)
        if p <= 0:
            continue
        ctx.save()
        ctx.translate(320, 300 + i * 140)
        ctx.scale(p, p)
        ctx.rotate(-0.03 + 0.02 * i)
        tile(ctx, -230, -58, 460, 116, C['cream'], radius=10, border_studs=False)
        fn(ctx, -170, 0, 0.55, t)
        text(ctx, s_, 40, 0, 26, C['black'], bold=True, valign='middle', max_w=320, shadow=False)
        stud_top(ctx, 0, -58, 12, C['red'])
        ctx.restore()
    sus = [('Plasmodium', 'needs a MOSQUITO bite', org.plasmodium),
           ('Entamoeba', 'dysentery · contaminated water', org.amoeba),
           ('Giardia', 'diarrhea · contaminated water', org.euglena),
           ('Pyrodinium bahamense', 'RED TIDE dinoflagellate', org.dino)]
    reveal = tl.b(min(2, len(S.beats) - 1))
    for i, (nm, why, fn) in enumerate(sus):
        p = pop(t, tl.b(1) + i * 0.4)
        if p <= 0:
            continue
        x = 860 + (i % 2) * 520
        y = 380 + (i // 2) * 300
        guilty = (i == 3)
        a = 1.0 if (t < reveal or guilty) else 0.35
        ctx.save()
        ctx.translate(x, y)
        sc_ = p * (1.08 if (guilty and t >= reveal) else 1.0)
        ctx.scale(sc_, sc_)
        tile(ctx, -240, -130, 480, 260, C['lime'] if (guilty and t >= reveal) else C['white'], a=a,
             radius=16)
        fn(ctx, -150, -10, 0.9, t, a=a)
        text(ctx, nm, 60, -80, 30, C['black'], heavy=True, a=a, max_w=300, shadow=False)
        text(ctx, why, 60, 10, 24, C['dgray'], bold=True, a=a, max_w=300, shadow=False)
        if t >= reveal and not guilty:
            set_c(ctx, alpha(C['red'], 0.8))
            ctx.set_line_width(10)
            ctx.move_to(-200, -100)
            ctx.line_to(200, 100)
            ctx.stroke()
        ctx.restore()
    if t >= reveal:
        pr = pop(t, reveal + 0.3)
        ctx.save()
        ctx.translate(1470, 790)
        ctx.scale(pr * 0.72, pr * 0.72)
        ctx.rotate(-0.12)
        set_c(ctx, alpha(C['red'], 0.9))
        ctx.set_line_width(8)
        rrect(ctx, -170, -50, 340, 100, 12)
        ctx.stroke()
        text(ctx, 'PRIME SUSPECT', 0, -26, 40, C['red'], heavy=True, shadow=False)
        ctx.restore()
    if len(S.beats) > 3 and t >= tl.b(3):
        p = prog(t, tl.b(3), 0.4)
        tile(ctx, 620, 840, 1260, 110, C['yellow'], a=p, radius=14, border_studs=False)
        text(ctx, 'Paralytic shellfish poisoning: toxin builds up in shellfish → numbness, paralysis, unconsciousness',
             1250, 895, 28, C['black'], bold=True, a=p, valign='middle', max_w=1200)


def s_case(S):
    for i in range(4):
        S.snd(S.tl.b(0) + 0.4 + i * 0.5, 'snap', 0.6)
    for i in range(4):
        S.snd(S.tl.b(1) + i * 0.4, 'pop', 0.6)
    r = S.tl.b(min(2, len(S.beats) - 1))
    S.snd(r, 'stamp', 1.0)
    S.snd(r + 0.3, 'boom', 0.7)
    S.shake_events = [(r + 0.3, 14, 0.4)]


# ============================================================ coral
def d_coral(S, ctx, t):
    heading(ctx, 'CORALS NEED PROTISTS', t, size=66, sub='zooxanthellae = photosynthetic dinoflagellates')
    tl = S.tl
    bleach = clamp((t - tl.b(2)) / 2.0) if len(S.beats) > 2 else 0
    for i in range(5):
        x = 260 + i * 200
        col = tuple(lerp(c1, c2, bleach) for c1, c2 in zip(C[['pink', 'orange', 'purple', 'red', 'magenta'][i]], C['white']))
        org.coral(ctx, x, 700, 1.6, t, color=col)
        if bleach < 0.5:
            for k in range(4):
                org.dino(ctx, x - 40 + k * 26, 610 + math.sin(t * 2 + k + i) * 10, 0.18, t,
                         color=C['olive'], a=1 - bleach * 2)
    p = pop(t, tl.b(1))
    if p > 0:
        for j, (a_, b_) in enumerate((('ALGAE GIVE →', 'energy (sugar) from photosynthesis to build the CaCO3 skeleton'),
                                      ('← CORAL GIVES', 'shelter + CO2 & nutrients for photosynthesis'))):
            ctx.save()
            ctx.translate(1450, 380 + j * 200)
            ctx.scale(p, p)
            tile(ctx, -360, -80, 720, 165, C['white'], radius=16)
            text(ctx, a_, 0, -66, 32, C['green'] if j == 0 else C['red'], heavy=True, shadow=False)
            text(ctx, b_, 0, -18, 27, C['black'], bold=True, max_w=660, shadow=False)
            ctx.restore()
    if bleach > 0:
        tag(ctx, 'CORAL BLEACHING: algae lost → coral turns white & can die', 960, 900, C['dred'],
            size=32, p=prog(t, tl.b(2), 0.4))


def s_coral(S):
    S.snd(S.tl.b(1), 'snap', 0.7)
    if len(S.beats) > 2:
        S.snd(S.tl.b(2), 'boom', 0.6)


# ============================================================ malaria cycle
def d_malaria(S, ctx, t):
    heading(ctx, 'MALARIA: A TWO-HOST JOURNEY', t, size=62, sub='Plasmodium falciparum = the deadliest species')
    tl = S.tl
    nodes = [(420, 420, 'female ANOPHELES mosquito bites', org.mosquito),
             (1100, 420, 'parasite develops in the LIVER', org.eukcell),
             (1100, 780, 'invades RED BLOOD CELLS · bursts them → ANEMIA', org.plasmodium),
             (420, 780, 'mosquito picks up parasites in a blood meal', org.mosquito)]
    for i, (x, y, s_, fn) in enumerate(nodes):
        b = min(i, len(S.beats) - 1)
        p = pop(t, tl.b(b) + 0.1)
        if p <= 0:
            continue
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(p, p)
        tile(ctx, -270, -130, 540, 260, C['white'], radius=18)
        fn(ctx, -170, 0, 1.1, t)
        text(ctx, s_, 70, 0, 30, C['black'], heavy=True, valign='middle', max_w=320, shadow=False)
        ctx.restore()
        if i > 0:
            x0, y0 = nodes[i - 1][:2]
            pa = prog(t, tl.b(b), 0.6)
            if i == 1:
                arrow(ctx, x0 + 280, y0, x - 280, y, C['yellow'], w=10, head=32, p=pa)
            elif i == 2:
                arrow(ctx, x0, y0 + 140, x, y - 140, C['yellow'], w=10, head=32, p=pa)
            else:
                arrow(ctx, x0 - 280, y0, x + 280, y, C['yellow'], w=10, head=32, p=pa)
    if len(S.beats) > 3 and t > tl.b(3):
        pa = prog(t, tl.b(3) + 0.3, 0.6)
        arrow(ctx, 420, 640, 420, 570, C['yellow'], w=10, head=32, p=pa)
    # ABCD
    if len(S.beats) > 4 and t >= tl.b(4):
        abcd = [('A', 'Awareness of risk'), ('B', 'avoid mosquito Bites'), ('C', 'Chemoprophylaxis'),
                ('D', 'Diagnosis + treatment fast')]
        for j, (L, s_) in enumerate(abcd):
            pj = pop(t, tl.b(4) + j * 0.35)
            if pj <= 0:
                continue
            ctx.save()
            ctx.translate(1600, 330 + j * 155)
            ctx.scale(pj, pj)
            brick(ctx, -210, -60, 420, 120, [C['red'], C['blue'], C['green'], C['orange']][j], stud_w=26)
            text(ctx, L, -160, -46, 70, C['white'], heavy=True, shadow=False)
            text(ctx, s_, 40, 0, 28, C['white'], heavy=True, valign='middle', max_w=280, shadow=False)
            ctx.restore()
        text(ctx, "WHO's ABCD", 1600, 240, 36, C['yellow'], heavy=True, outline=C['black'], outline_w=6)


def s_malaria(S):
    for b in range(min(4, len(S.beats))):
        S.snd(S.tl.b(b) + 0.1, 'snap', 0.7)
    if len(S.beats) > 4:
        for j in range(4):
            S.snd(S.tl.b(4) + j * 0.35, 'pop', 0.6)


# ============================================================ antigenic variation
def d_tryp(S, ctx, t):
    heading(ctx, 'TRYPANOSOME DISGUISE TRICK', t, size=62, sub='antigenic variation in Trypanosoma brucei')
    tl = S.tl
    g = Graph(120, 260, 1240, 650, (0, 10), (0, 10), pad=(120, 40, 40, 90))
    pg = prog(t, 0.4, 0.4)
    if pg <= 0:
        return
    g.frame(ctx, 'Time →', 'Parasites in blood', a=pg)
    cols = [C['red'], C['blue'], C['green'], C['orange'], C['purple']]

    def wave(c):
        return lambda x: 8 * math.exp(-((x - (1.2 + c * 2.0)) / 0.65) ** 2)
    for c in range(5):
        b = 0 if c == 0 else (1 if c < 3 else 2)
        b = min(b, len(S.beats) - 1)
        p = prog(t, tl.b(b) + c * 0.6, 1.2)
        g.curve(ctx, wave(c), max(0, c * 2.0), c * 2.0 + 2.4, cols[c], p=p, w=8)
        if p > 0.5:
            org.trypanosome(ctx, g.px(1.2 + c * 2.0), g.py(8) - 50, 0.55, t, color=cols[c])
    if t > tl.b(min(1, len(S.beats) - 1)):
        pp = pop(t, tl.b(1))
        ctx.save()
        ctx.translate(1600, 470)
        ctx.scale(pp, pp)
        tile(ctx, -230, -200, 460, 400, C['white'], radius=18)
        text(ctx, 'EACH WAVE:', 0, -180, 32, C['red'], heavy=True, shadow=False)
        text(ctx, '1. immune system makes antibodies vs the coat', 0, -120, 26, C['black'], bold=True,
             max_w=420, shadow=False)
        text(ctx, '2. most parasites die', 0, -20, 26, C['black'], bold=True, max_w=420, shadow=False)
        text(ctx, '3. a few switch to a NEW glycoprotein coat → new wave!', 0, 40, 26, C['black'],
             bold=True, max_w=420, shadow=False)
        ctx.restore()
    if len(S.beats) > 2 and t > tl.b(2):
        tag(ctx, 'thousands of possible coats', 1600, 760, C['purple'], size=28, p=prog(t, tl.b(2) + 1, 0.4))


def s_tryp(S):
    S.snd(S.tl.b(min(1, len(S.beats) - 1)), 'pop', 0.7)


# ============================================================ SCENES
SCENES = [
    TitleScene([
        "Welcome to Brick Bio, Module 9: Protists! The weird, wonderful misfits of the eukaryote world.",
        "Algae, amoebas, parasites, slime molds... let's build them all, brick by brick!",
    ], kicker='BIOLOGY 3 · QUARTER FINALS REVIEW', title='PROTISTA',
        sub='Module 9 · the misfits of Eukarya',
        chips=['9.1 Background', '9.2 Excavata & SAR', '9.3 Archaeplastida & Unikonta', '9.4 Importance']),

    LessonScene([
        "Lesson 9.1! What exactly is a protist?",
        "Your missions: review how multicellular life evolved from unicellular life, describe representative protists, and see why they matter.",
    ], lesson=L1, code='9.1', title='Background Information on Protists',
        goals=['Evolution: unicellular → multicellular', 'General traits of protists',
               'Ecological & economic importance']),

    BulletsScene([
        "In 2008, the schooner Tara set sail on a three-year ocean expedition, visiting about 40 countries to study plankton.",
        "After 938 days of sampling, they were surprised: protists make up most of the plankton diversity!",
        "And together, these tiny protists help regulate the world's climate.",
    ], lesson=L1, heading='THE TARA OCEANS SURPRISE', sub='2008 · ~3 years · ~40 countries',
        items=[{'text': 'Schooner **Tara**: plankton survey across the world\'s oceans', 'icon': 'globe'},
               {'text': 'After **938 days**: **protists** dominate plankton diversity', 'icon': 'diatom'},
               {'text': 'Tiny protists help **regulate global climate**', 'icon': 'bolt', 'color': 'yellow'}],
        at=[0, 1, 2]),

    CustomScene([
        "Classifying protists has been messy. In 1866, Ernst Haeckel proposed a third kingdom, Protista. He's called the Father of Protistology.",
        "In the 1950s, Herbert Copeland supported Haeckel's idea.",
        "In 1969, Robert Whittaker used feeding and structure to make five kingdoms: Monera, Protista, Plantae, Fungi, and Animalia.",
        "Lynn Margulis argued that only multicellular, multi-tissued organisms count as plants, fungi, or animals. Everything else eukaryotic goes in Protista.",
        "Then Woese's three domains put all protists inside Eukarya.",
        "Today, protists are spread across several eukaryotic clades, so the name Kingdom Protista is slowly being dropped.",
    ], d_timeline, s_timeline, lesson=L1),

    BulletsScene([
        "So what do protists have in common? They are eukaryotes: they have a nucleus with a nuclear envelope, and organelles.",
        "They're any eukaryote that's not a plant, animal, or fungus. Most are microscopic, single-celled or colonial, and live in water or moist places.",
        "Some are huge and multicellular, like brown algae, and some are dangerous pathogens.",
        "For support, they may have just a membrane, a cell wall, or a hard shell of calcium or silica. Diatom shells are so precise they inspire nanotechnology!",
    ], lesson=L1, heading='PROTIST BASICS', cols=1, size=34,
        items=[{'text': '**Eukaryotes**: nucleus + nuclear envelope + organelles', 'icon': 'eukcell'},
               {'text': 'NOT plant, animal, or fungus · mostly **microscopic**, aquatic', 'icon': 'amoeba'},
               {'text': 'Some **macroscopic** (brown algae) · some **pathogens**', 'icon': 'seaweed'},
               {'text': 'Support: membrane · cell wall · **shell** (calcium / **silica**, diatoms)',
                'icon': 'diatom', 'color': 'yellow'}],
        at=[0, 1, 2, 3]),

    BulletsScene([
        "How do protists eat? Three ways.",
        "Phagotrophy, or phagocytosis: swallowing other organisms whole. This is the most novel method.",
        "Osmotrophy: absorbing dissolved nutrients straight from the environment.",
        "Autotrophy: making their own food by photosynthesis.",
        "And many combine methods! Those are mixotrophs, like Euglena.",
    ], lesson=L1, heading='HOW PROTISTS EAT', cols=1,
        items=[{'text': '**Phagotrophy** (phagocytosis) – ingest other cells', 'icon': 'amoeba'},
               {'text': '**Osmotrophy** – absorb dissolved nutrients', 'icon': 'slime_mold'},
               {'text': '**Autotrophy** – photosynthesis', 'icon': 'green_alga'},
               {'text': '**Mixotrophs** combine modes – e.g. **Euglena**', 'icon': 'euglena', 'color': 'yellow'}],
        at=[1, 2, 3, 4]),

    CustomScene([
        "How do they move? Amoebas and slime molds crawl with pseudopodia, false feet, in amoeboid motion.",
        "Four pseudopod types: lobopodia in Amoeba, filopodia in Euglypha, reticulopodia in forams, and axopodia in Actinophrys.",
        "Others whip themselves forward with long flagella, like Chlamydomonas.",
        "And ciliates, like Paramecium and Euplotes, row with many short hair-like cilia. Some protists just float passively.",
    ], d_motility, s_motility, lesson=L1),

    BulletsScene([
        "Reproduction! The common way is asexual binary fission: one cell splits into two identical cells.",
        "Also budding, multiple fission in parasites, and spores in some algae.",
        "Protists were the first eukaryotes to reproduce sexually. The changing-environment hypothesis says varied offspring survive changes better, so meiosis increases when food is scarce or it's crowded.",
        "When things get bad, many form dormant cysts. Giardia's cyst is even its infective stage.",
    ], lesson=L1, heading='REPRODUCTION & SURVIVAL', cols=1, size=33,
        items=[{'text': 'Asexual: **binary fission** · budding · **multiple fission** · spores', 'icon': 'coccus'},
               {'text': '**Sexual** reproduction started here · **changing-environment hypothesis**',
                'icon': 'dna'},
               {'text': '**Cysts** = dormant survival stage (Giardia: infective cyst)', 'icon': 'shield',
                'color': 'yellow'}],
        at=[0, 2, 3]),

    BulletsScene([
        "One more 9.1 connection. Margulis's 1967 paper on endosymbiosis said some organelles were once free-living prokaryotes.",
        "Here's a cool application. Plasmodium, the malaria parasite, has an apicoplast, a plastid that came from a chloroplast by secondary endosymbiosis.",
        "Glyphosate, a weed killer, poisons a chloroplast enzyme. So scientists are testing whether it could fight malaria by attacking the apicoplast!",
    ], lesson=L1, heading='ENDOSYMBIOSIS IN ACTION', cols=1,
        items=[{'text': '**Margulis (1967)**: some organelles were once **free-living prokaryotes**', 'icon': 'mitochondrion'},
               {'text': '**Plasmodium** has an **apicoplast** (from secondary endosymbiosis)', 'icon': 'plasmodium'},
               {'text': 'Herbicide **glyphosate** hits plastids → possible **antimalarial**', 'icon': 'pill',
                'color': 'yellow'}],
        at=[0, 1, 2]),

    QuizScene("A protist that can photosynthesize AND absorb food is a...",
              ['Phagotroph', 'Mixotroph', 'Osmotroph', 'Saprophyte'], 1,
              "Mixotroph! Euglena photosynthesizes in light and absorbs nutrients in the dark.",
              lesson=L1),

    LessonScene([
        "Lesson 9.2! Meet the supergroups, part one: Excavata and the SAR clade.",
        "Your mission: describe representative protists and their characteristics.",
    ], lesson=L2, code='9.2', title='Model Organisms, Part 1: Excavata & SAR',
        goals=['Describe representative protists of Excavata & SAR']),

    CustomScene([
        "Old textbooks split protists into animal-like protozoa, plant-like algae, and fungus-like molds. Now we use evolution, and there are four supergroups.",
        "Excavata.", "The SAR clade.", "Archaeplastida.", "And Unikonta.",
    ], d_supergroups, s_supergroups, lesson=L2),

    BulletsScene([
        "Excavata have an asymmetrical body with a feeding groove 'excavated' on one side. Three subgroups.",
        "Diplomonads, like Giardia lamblia, have two identical nuclei, several flagella, and reduced mitochondria called mitosomes. They live without oxygen and cause giardiasis, a diarrhea disease.",
        "Parabasalids have hydrogenosomes that release hydrogen gas. Trichomonas vaginalis causes trichomoniasis, an STI, and moves with flagella and an undulating membrane.",
        "Euglenozoans include Euglena, a mixotroph with an eyespot that photosynthesizes in light and absorbs food in the dark, and the kinetoplastids.",
        "Kinetoplastids have a kinetoplast, a DNA mass inside one big mitochondrion. Trypanosoma brucei, spread by the tsetse fly, causes African sleeping sickness.",
    ], lesson=L2, heading='EXCAVATA', sub='asymmetric body · "excavated" feeding groove', cols=1, size=31,
        top=270,
        items=[{'text': '**Diplomonads**: **Giardia** · 2 nuclei · **mitosomes** · giardiasis', 'icon': 'euglena'},
               {'text': '**Parabasalids**: **hydrogenosomes** (make H2) · **Trichomonas vaginalis**', 'icon': 'paramecium'},
               {'text': '**Euglenozoans**: **Euglena** – eyespot, 2 flagella, **mixotroph**', 'icon': 'euglena'},
               {'text': '**Kinetoplastids**: **kinetoplast** · **T. brucei** → sleeping sickness (tsetse fly)',
                'icon': 'trypanosome', 'color': 'yellow'}],
        at=[1, 2, 3, 4]),

    BulletsScene([
        "The SAR clade is named for its three members: Stramenopiles, Alveolates, and Rhizarians.",
        "Stramenopiles have one hairy flagellum covered in tiny tripartite hairs, plus a smooth one. Diatoms, golden algae, and brown algae like kelp belong here, plus water molds.",
        "Alveolates have alveoli, little membrane sacs under the plasma membrane. That includes dinoflagellates, apicomplexans, and ciliates.",
        "Rhizarians are amoebas with thin, thread-like pseudopodia, like radiolarians, forams, and cercozoans. In some soils, cercozoans are 30 to 60 percent of all protists!",
    ], lesson=L2, heading='THE SAR CLADE', cols=1, size=32,
        items=[{'text': '**S**tramenopiles: **hairy + smooth** flagella · diatoms, golden & **brown algae**', 'icon': 'diatom'},
               {'text': '**A**lveolates: **alveoli** sacs · dinoflagellates, apicomplexans, ciliates', 'icon': 'dino'},
               {'text': '**R**hizarians: **thread-like pseudopodia** · radiolarians, forams, cercozoans',
                'icon': 'slime_mold', 'color': 'yellow'}],
        at=[1, 2, 3]),

    CompareScene([
        "Zoom in on the three alveolates.",
        "Dinoflagellates: cellulose plates, and two flagella in grooves that make them spin. They cause red tides, or harmful algal blooms.",
        "Apicomplexans: parasites with an apical complex at the tip to break into host cells. Plasmodium causes malaria and is spread by mosquitoes.",
        "Ciliates: covered in many short cilia, like Paramecium.",
    ], lesson=L2, heading='ALVEOLATES UP CLOSE', label_w=340,
        cols=[('KEY FEATURE', 'orange'), ('EXAMPLE / FAME', 'red')],
        rows=[('Dinoflagellates', '**cellulose plates** · 2 flagella in grooves → **spin**', '**red tide** / HABs'),
              ('Apicomplexans', '**apical complex** to invade host cells', '**Plasmodium** → malaria (mosquito)'),
              ('Ciliates', 'many short **cilia**', '**Paramecium**, Euplotes')]),

    QuizScene("Which protist has two nuclei and mitosomes?",
              ['Euglena', 'Giardia lamblia', 'Paramecium', 'Plasmodium'], 1,
              "Giardia lamblia, a diplomonad in Excavata. It causes giardiasis.", lesson=L2),

    LessonScene([
        "Lesson 9.3! Part two of the supergroups: Archaeplastida and Unikonta.",
        "Same mission: know the representative protists and their traits.",
    ], lesson=L3, code='9.3', title='Model Organisms, Part 2: Archaeplastida & Unikonta',
        goals=['Describe Archaeplastida & Unikonta protists']),

    BulletsScene([
        "Archaeplastida means 'ancient plastids'. They all descend from one primary endosymbiosis, when a heterotrophic eukaryote swallowed a cyanobacterium-like cell over a billion years ago.",
        "Glaucophytes live in fresh water. Their plastids, called cyanelles, still keep cyanobacteria-like traits. The model species is Cyanophora paradoxa.",
        "Red algae, or rhodophytes: about 6,000 species, mostly marine, in warm tropical seas. Phycoerythrin makes them red, and deeper species look darker, even black. They give us agar, carrageenan, and nori for sushi from Pyropia.",
        "Green algae: about 12,000 species with chlorophyll a and b, like plants. Examples: Chlamydomonas, Volvox, sea lettuce Ulva, and Caulerpa taxifolia, the largest single-celled organism!",
    ], lesson=L3, heading='ARCHAEPLASTIDA', sub='"ancient plastids" · red & green algae + land plants', cols=1, size=31,
        items=[{'text': '**Glaucophytes**: freshwater · **cyanelles** · Cyanophora paradoxa', 'icon': 'green_alga'},
               {'text': '**Red algae**: **phycoerythrin** · ~6,000 spp · **agar, carrageenan, nori**', 'icon': 'sushi'},
               {'text': '**Green algae**: chlorophyll **a & b** · ~12,000 spp · **Caulerpa taxifolia** = biggest single cell',
                'icon': 'green_alga', 'color': 'yellow'}],
        at=[1, 2, 3]),

    BulletsScene([
        "Unikonta has two big clades: Amoebozoa and Opisthokonta.",
        "Amoebozoa move with lobe-shaped pseudopodia, eat by phagocytosis, and form cysts when food runs low. Plasmodial slime molds like Physarum are yellow or orange blobs that spread over decaying plants.",
        "Opisthokonta includes animals and fungi, plus two protist groups. Nucleariids are amoebas closest to fungi.",
        "Choanoflagellates are the closest living relatives of animals! A collar of microvilli around one flagellum filters food, just like the collar cells of sponges.",
    ], lesson=L3, heading='UNIKONTA', cols=1, size=32,
        items=[{'text': '**Amoebozoa**: lobe-shaped pseudopodia · cysts · slime mold **Physarum**', 'icon': 'slime_mold'},
               {'text': '**Nucleariids**: amoebas closest to **FUNGI**', 'icon': 'amoeba'},
               {'text': '**Choanoflagellates**: closest relatives of **ANIMALS** · collar + flagellum',
                'icon': 'choano', 'color': 'yellow'}],
        at=[1, 2, 3]),

    AlertScene([
        "Exam alert! Who are the closest relatives?",
        "Choanoflagellates are the closest living relatives of animals.",
        "Nucleariids are closest to fungi.",
        "And green algae are the closest relatives of land plants.",
    ], lesson=L3, label='RELATIVES ALERT!', big='Know the closest cousins!',
        points=['**Choanoflagellates** ↔ **animals**', '**Nucleariids** ↔ **fungi**',
                '**Green algae** ↔ **land plants**']),

    CustomScene([
        "Case file! A couple collapses after a seaside dinner of fresh oysters. Clues: shellfish, a house facing the sea, smelly stored water, and paracetamol packs.",
        "The suspects: Plasmodium, Entamoeba, Giardia, and Pyrodinium bahamense.",
        "Plasmodium needs a mosquito, and Entamoeba and Giardia mainly cause diarrhea. The best match is Pyrodinium bahamense, a red tide dinoflagellate!",
        "Its toxin builds up in shellfish and causes paralytic shellfish poisoning: numbness, paralysis, and even unconsciousness.",
    ], d_case, s_case, lesson=L3),

    QuizScene("Choanoflagellates are the closest living relatives of...",
              ['Plants', 'Fungi', 'Animals', 'Bacteria'], 2,
              "Animals! Their collar cells look just like the choanocytes of sponges.", lesson=L3),

    LessonScene([
        "Lesson 9.4, the finale! Why do protists matter?",
        "Your mission: assess their ecological, economic, industrial, and health importance.",
    ], lesson=L4, code='9.4', title='Importance of Protists',
        goals=['Assess ecological, economic, industrial & health roles of protists']),

    CustomScene([
        "Protists feed the oceans. As primary producers, photosynthetic protists support a huge share of aquatic food webs.",
        "Coral reefs depend on zooxanthellae, photosynthetic dinoflagellates living inside coral polyps. The algae give energy for building the calcium carbonate skeleton. The coral gives shelter and raw materials.",
        "If the algae are lost, the coral turns white. That's coral bleaching, and the coral can die.",
    ], d_coral, s_coral, lesson=L4),

    BulletsScene([
        "But some protists attack plants. Plasmopara viticola, a water mold, causes downy mildew in grapes, especially in wet weather. Fungicides can help if used early.",
        "Phytophthora infestans causes potato late blight: water-soaked spots, a yellow halo, and stems that rot into black slime. It drove the Irish potato famine of the 1840s.",
        "And slime molds are decomposers, recycling nutrients from dead leaves and twigs.",
    ], lesson=L4, heading='PLANT KILLERS & RECYCLERS', cols=1,
        items=[{'text': '**Plasmopara viticola** (oomycete) → **downy mildew** of grapes', 'icon': 'grapes'},
               {'text': '**Phytophthora infestans** → **potato late blight**', 'icon': 'potato'},
               {'text': '**Slime molds** = **decomposers** → recycle nutrients', 'icon': 'slime_mold',
                'color': 'yellow'}],
        at=[0, 1, 2]),

    FixScene([
        "Fact check! The 9.4 guide calls Spirulina and Aphanizomenon protists, and says potato blight comes from bacteria.",
        "More precisely: Spirulina and Aphanizomenon are cyanobacteria, which are prokaryotes. And Phytophthora infestans is an oomycete, a water mold in the SAR clade, not a bacterium.",
        "On the exam, keep them straight: cyanobacteria are bacteria, and late blight is caused by a protist.",
    ], lesson=L4, says='Spirulina & Aphanizomenon are "protists" · potato blight is caused by "bacteria".',
        actually='Spirulina & Aphanizomenon are CYANOBACTERIA (prokaryotes). Phytophthora is an OOMYCETE (water mold, SAR clade).',
        tip='Blue-green "algae" = bacteria · late blight = protist (oomycete)'),

    BulletsScene([
        "Protists in your everyday life!",
        "Food: seaweeds like sea grapes, Caulerpa lentillifera, and Eucheuma are edible and nutritious.",
        "Products: agar and carrageenan from red algae thicken ice cream, pudding, and milk drinks. Algin comes from brown algae.",
        "Medicine and research: kelp is rich in iodine and other minerals. Chlorella is a research organism, and the slime mold Dictyostelium is used to study cell signaling.",
        "Fuel: fast-growing algae can be turned into biofuel. And ancient algae helped form today's fossil fuels.",
    ], lesson=L4, heading='PROTISTS WE USE', cols=2, size=31,
        items=[{'text': '**Food**: sea grapes (**Caulerpa**), **Eucheuma**', 'icon': 'seaweed'},
               {'text': '**Agar & carrageenan** (red algae) · **algin** (brown algae)', 'icon': 'cup'},
               {'text': '**Kelp** minerals · **Chlorella**, **Dictyostelium** research', 'icon': 'microscope'},
               {'text': 'Algae **biofuel** · ancient algae → fossil fuels', 'icon': 'fuel', 'color': 'yellow'}],
        at=[1, 2, 3, 4], max_h=300),

    CustomScene([
        "Now the dark side: Plasmodium. The parasite is passed on by the bite of an infected female Anopheles mosquito.",
        "In the human, it first develops in the liver.",
        "Then it invades red blood cells, multiplies, and bursts them, causing severe anemia. Plasmodium falciparum is the deadliest species.",
        "A mosquito that bites an infected person picks up parasites, and the cycle repeats. Two hosts!",
        "The World Health Organization's ABCD of protection: Awareness of risk, avoiding Bites, Chemoprophylaxis, and fast Diagnosis and treatment.",
    ], d_malaria, s_malaria, lesson=L4),

    CustomScene([
        "Trypanosoma brucei causes African sleeping sickness, spread by the tsetse fly in sub-Saharan Africa. Watch its disguise trick.",
        "Your immune system makes antibodies against its surface glycoprotein coat, and most parasites die.",
        "But a few switch to a brand-new coat, and a new wave begins. With thousands of possible coats, the immune system can't keep up. That's antigenic variation.",
    ], d_tryp, s_tryp, lesson=L4),

    BulletsScene([
        "Its cousin, Trypanosoma cruzi, causes Chagas disease, or American trypanosomiasis.",
        "It's spread by blood-sucking triatomine bugs, and in the chronic phase it invades the heart and digestive tissues, which can lead to heart failure.",
        "Treatment combines antiparasitic drugs to kill the parasite, and symptomatic treatment to manage the signs.",
    ], lesson=L4, heading='CHAGAS DISEASE', sub='Trypanosoma cruzi · American trypanosomiasis',
        items=[{'text': 'Spread by **triatomine** bugs (blood-suckers)', 'icon': 'mosquito'},
               {'text': 'Chronic: **heart** & **digestive** tissues → heart failure', 'icon': 'skull'},
               {'text': 'Treat: **antiparasitic** + **symptomatic** treatment', 'icon': 'pill', 'color': 'yellow'}],
        at=[0, 1, 2]),

    QuizScene("Trypanosoma brucei escapes the immune system by...",
              ['Hiding in a cyst', 'Changing its surface glycoprotein coat', 'Photosynthesis',
               'Making a sex pilus'], 1,
              "It keeps switching its glycoprotein coat. That's antigenic variation.", lesson=L4),

    RecapScene([
        "Module 9, locked in! Final recap.",
        "Protists are eukaryotes that are not plants, animals, or fungi, classified by Haeckel, Whittaker, Margulis, and now the supergroups.",
        "They eat by phagotrophy, osmotrophy, or photosynthesis, or mix them, and move with pseudopodia, flagella, or cilia.",
        "Excavata: Giardia, Trichomonas, Euglena, and trypanosomes. SAR: diatoms, brown algae, dinoflagellates, Plasmodium, ciliates, and forams.",
        "Archaeplastida: red and green algae. Unikonta: amoebas, slime molds, and choanoflagellates, the closest relatives of animals.",
        "They feed oceans and corals, give us agar and carrageenan, but also cause malaria, sleeping sickness, and crop blights.",
        "That's Modules 7 to 9! Rewatch the quizzes, trust your bricks, and go ace that quarter final!",
    ], lesson='Module 9 Recap', heading='MODULE 9: LOCKED IN!',
        items=['Protists = eukaryotes that are **not** plants, animals, fungi',
               'Eat: **phago / osmo / auto** (mixotrophs) · Move: **pseudopodia, flagella, cilia**',
               '**Excavata**: Giardia, Trichomonas, Euglena, **trypanosomes**',
               '**SAR**: diatoms, kelp, **dinoflagellates**, **Plasmodium**, ciliates',
               '**Archaeplastida**: red & green algae · **Unikonta**: amoebas, **choanoflagellates**',
               'Ocean food webs & corals · agar · **malaria**, sleeping sickness, **blights**']),
]
