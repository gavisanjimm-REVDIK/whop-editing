"""Title / caption / description for the 36 Drive batch videos (set 11). Facts only from set 11 notes.

python3 popdarts/batch_captions.py [11|12] [json path] -> writes popdarts/BATCH_CAPTIONS[_12].md + JSON
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import importlib  # noqa: E402

SET = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].isdigit() else "11"
c = importlib.import_module(f"clips_set{SET}")
ORDER = getattr(c, f"S{SET}_ORDER")
CLIPS = getattr(c, f"S{SET}_CLIPS")

TAGS = "@popdartsgame #PopDartsChristmas #ClipHouse"
CTA = ["Put Popdarts on the Christmas list this year.", "Give the gift of Popdarts this Christmas.",
       "Shop Popdarts this Christmas.", "Put Popdarts under the tree this Christmas."]
CAP_CTA = ["Popdarts for Christmas 🎄", "Give the gift of Popdarts 🎄", "Shop Popdarts this Christmas 🎄",
           "Put Popdarts under the tree 🎄"]

STORY = {
    "wc": dict(
        hooks=["The celebration came first, so here is how he earned it.",
               "Before the trophy and the Popdarts shower, there was one dart.",
               "This is how a championship ends in Popdarts.",
               "Start with the party, then watch the dart that set it up.",
               "11–11 in the final, first to 21 wins it all."],
        body="Rowan Slaymaker stuck a T-nobber right on top of the target marker for 10 points, and the crowd went wild. "
             "Mr. T had one last chance to answer, but Rowan closed it out 21–11 and got a bucket of Popdarts dumped on him.",
        qs=["Would you keep your cool at 11–11? 👇", "How would you celebrate a title? 👇",
            "Bucket of Popdarts or trophy, which is better? 👇", "Who do you want to see in the next final? 👇",
            "Could you land that dart under pressure? 👇"],
        tags="#popdarts #tnobber #championship #final #trophy #celebration #crowd #partygames #familygames #christmasgift #giftideas #famous #shorts"),
    "r2": dict(
        hooks=["Here is the title dart from right behind the table.",
               "Watch the championship dart from the table end.",
               "You have never seen a final from this angle.",
               "From behind the table, you can see exactly where it lands."],
        body="The dart flies, sticks right on top of the target marker for 10 points, and the whole room explodes. "
             "Minutes later the new champion gets a Popdarts shower and a ride on everyone's shoulders.",
        qs=["What would you do if you won? 👇", "Would you try this shot at home? 👇",
            "Which angle is better, TV or table? 👇"],
        tags="#popdarts #tnobber #championship #tableview #celebration #trophy #partygames #familygames #christmasgift #giftideas #famous #shorts"),
    "nats": dict(
        hooks=["A box of Popdarts dumped on a 13-year-old champion is the happy ending, so rewind.",
               "13 years old and crowned king of the sport.",
               "Dad vs son in the semi-final, and dad did not go easy.",
               "This father-son story ends with a trophy and a $6,000 check."],
        body="Mr. T stuck a dart right on top for 10 points against his 13-year-old son Colton, and the arena went wild. "
             "Colton came back to win 21–18, then won the whole championship and got a box of Popdarts dumped on him.",
        qs=["Who wins in your house, parents or kids? 👇", "Could you beat your dad? 👇",
            "Would you go easy on your own kid? 👇", "Would you rather win the trophy or the $6,000? 👇"],
        tags="#popdarts #tnobber #dadvsson #champion #trophy #nationals #familygames #partygames #christmasgift #giftideas #famous #shorts"),
    "qf": dict(
        hooks=["The very first dart of the match landed right on top.",
               "No warm-up needed for this opener.",
               "One throw, 10 points, and a whole arena on its feet.",
               "Here it is from the TV angle and from the table end."],
        body="In the West Coast Wild Card quarter-final, Cat Head Dad's first dart of the match stuck right on top of "
             "the target marker for a T-nobber, worth 10 points, and the Las Vegas crowd went wild. "
             "After the match he said it was great to come out of that T-nobber first dart, \"unbelievable.\"",
        qs=["Could you hit this on your first throw? 👇", "What would your opening throw look like? 👇",
            "TV view or table view, which is better? 👇", "Have you ever hit a T-nobber? 👇"],
        tags="#popdarts #tnobber #firstdart #lasvegas #crowd #gamenight #partygames #familygames #christmasgift #giftideas #famous #shorts"),
    "m1": dict(
        hooks=["Dad vs son in the semi-final, and dad did not hold back.",
               "The commentators said nobody had done it all night, then this happened.",
               "Watch the reactions from both dad and son.",
               "One dart, 10 points, against his own 13-year-old son."],
        body="At the Popdarts National Championship, Mr. T faced his 13-year-old son Colton in the semi-final and stuck "
             "a dart right on top of the target marker for a T-nobber, worth 10 points. The arena erupted and even "
             "Colton was amazed, but he still came back to win the match 21–18.",
        qs=["Would you go easy on your own kid? 👇", "Who wins in your house, parents or kids? 👇",
            "Could you beat your dad? 👇", "What would you say to your dad after this? 👇"],
        tags="#popdarts #tnobber #dadvsson #fatherandson #nationals #crowd #familygames #partygames #christmasgift #giftideas #famous #shorts"),
    "m2": dict(
        hooks=["One T-nobber was not enough for Mr. T.",
               "Two T-nobbers in one round against his own son.",
               "The arena could not believe it happened again.",
               "He had one more dart left for a triple."],
        body="In the National Championship semi-final against his 13-year-old son Colton, Mr. T stuck a second "
             "T-nobber in the same round, another dart right on top of the target marker for 10 points. "
             "The commentators said he had one more dart for a triple T-nobber.",
        qs=["Could you hit two in a row? 👇", "Would you try for the triple? 👇",
            "Is this the best round you've seen? 👇", "Who would you bet on, dad or son? 👇"],
        tags="#popdarts #tnobber #dadvsson #nationals #crowd #insane #familygames #partygames #christmasgift #giftideas #famous #shorts"),
}

if SET == "12":
    STORY["wc"] = dict(STORY["wc"], hooks=[
        "The celebration came first, so here is how he earned it.",
        "Before the trophy and the Popdarts shower, there was one dart.",
        "Mr. T had one last chance, and here is how it got there.",
        "11–11 in the final, first to 21 wins it all.",
        "From the crowd's shoulders back to the dart that won it.",
        "A new champion was crowned, so rewind to the dart.",
        "This is how a championship ends in Popdarts."])
    STORY["r2"] = dict(STORY["r2"], hooks=["One fan ripped his shirt off, and this dart is why."])
    STORY["nats"] = dict(STORY["nats"], hooks=[
        "13 years old and crowned king of the sport.",
        "The 2025 Popdarts champion is only 13.",
        "A box of Popdarts dumped on a 13-year-old champion is the happy ending, so rewind.",
        "This father-son story ends with a trophy and a $6,000 check.",
        "Dad vs son in the semi-final, and dad did not go easy."])
    STORY["qf"] = dict(STORY["qf"], hooks=[
        "The very first dart of the match landed right on top.",
        "No warm-up needed for this opener.",
        "Here it is from right next to the table.",
        "He called it unbelievable, and here is the dart.",
        "The whole Vegas arena screamed for one throw.",
        "Will it stick? Watch the very first dart of the match.",
        "This is how you score 10 points with one throw.",
        "The perfect opener, from the table and from the TV angle."])
    STORY["m1"] = dict(STORY["m1"], hooks=[
        "Dad vs son in the semi-final, and dad did not hold back.",
        "The commentators said nobody had done it all night, then this happened.",
        "Dad could not stop smiling, and here is why.",
        "Watch the son's face after his dad's dart.",
        "He did this to his own son, and the son still won.",
        "Nobody had hit one all night, so watch the dad.",
        "Dad hit 10 points, but the son still won.",
        "One dart, 10 points, against his own 13-year-old son."])
    STORY["m2"] = dict(STORY["m2"], hooks=[
        "One T-nobber was not enough for Mr. T.",
        "Two T-nobbers in one round against his own son.",
        "He had one more dart left for a triple.",
        "Listen to the arena when it happens again.",
        "Is that dart on top? Yes, again.",
        "Dad was on fire in this round.",
        "Two T-nobbers against his own 13-year-old son."])


def captions():
    out = []
    count = {}
    for i, key in enumerate(ORDER):
        clip = CLIPS[key]
        story = clip["story"].split("_")[0]
        st = STORY[story]
        j = count.get(story, 0)
        count[story] = j + 1
        name = clip["name"]
        title = name.title().replace("Vs ", "vs ").replace("'S", "'s").replace("Mr. T'S", "Mr. T's")
        low = name.capitalize()
        for a, b in (("popdarts", "Popdarts"), ("mr. t", "Mr. T"), ("t-nobber", "T-nobber"), ("west coast", "West Coast"), ("West coast", "West Coast")):
            low = low.replace(a, b)
        low = re.sub(r"\. ([a-z])", lambda m: ". " + m.group(1).upper(), low)
        cap = f"{low} {CAP_CTA[i % 4]} #famous #shorts {TAGS}"
        desc = " ".join([st["hooks"][j % len(st["hooks"])], st["body"], CTA[i % 4], st["qs"][j % len(st["qs"])]])
        desc += f"\n{st['tags']} {TAGS}"
        out.append(dict(n=i + 1, day=i // 3 + 1, file=f"{i + 1:02d}_{key[1:]}.mp4", title=title, caption=cap, description=desc))
    return out


if __name__ == "__main__":
    caps = captions()
    md = [f"# Batch captions (set {SET}, 36 videos, 3 per day)\n"]
    for x in caps:
        if (x["n"] - 1) % 3 == 0:
            md.append(f"\n## Day {x['day']}\n")
        md.append(f"### {x['file']}\n**Title:** {x['title']}\n\n**Caption:**\n{x['caption']}\n\n**Description:**\n{x['description']}\n")
    Path(__file__).with_name("BATCH_CAPTIONS.md" if SET == "11" else f"BATCH_CAPTIONS_{SET}.md").write_text("\n".join(md))
    Path(sys.argv[2] if len(sys.argv) > 2 else "/dev/null").write_text(json.dumps(caps, ensure_ascii=False, indent=1))
    print(len(caps))
