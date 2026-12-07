"""Title / caption / description for the 36 Drive batch videos (set 11). Facts only from set 11 notes.

python3 popdarts/batch_captions.py  -> writes popdarts/BATCH_CAPTIONS.md and one text block per day
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import clips_set11 as c  # noqa: E402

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
}


def captions():
    out = []
    count = {}
    for i, key in enumerate(c.S11_ORDER):
        clip = c.S11_CLIPS[key]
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
    md = ["# Batch captions (set 11, 36 videos, 3 per day)\n"]
    for x in caps:
        if (x["n"] - 1) % 3 == 0:
            md.append(f"\n## Day {x['day']}\n")
        md.append(f"### {x['file']}\n**Title:** {x['title']}\n\n**Caption:**\n{x['caption']}\n\n**Description:**\n{x['description']}\n")
    Path(__file__).with_name("BATCH_CAPTIONS.md").write_text("\n".join(md))
    Path(sys.argv[1] if len(sys.argv) > 1 else "/dev/null").write_text(json.dumps(caps, ensure_ascii=False, indent=1))
    print(len(caps))
