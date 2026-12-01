# Bucket Golf fan page – Shorts playbook

Docs: "Bucket Golf Campaign SOP – YouTube Creatives" ($1.65 CPM) and "Bucket Golf - Fan Page Account
Creation SOP".

## Campaign rules (from the brief)
- **Only** the four approved YouTube videos. Nothing from Bucket Golf's Instagram or other channels.
  1. https://www.youtube.com/watch?v=LG9XnbKh44g – The 2025 BucketGolf Major Championship (27 min)
  2. https://www.youtube.com/watch?v=xAOtR1aF1MY
  3. https://www.youtube.com/watch?v=5fpf7nmhAYk – Bucket Golf Tournament! (11 min)
  4. https://www.youtube.com/watch?v=IDMtCjma5Gs – Epic Game of Bucket Golf / Trick Shot Battle (11 min)
- 9:16. Never crop faces, the product, subtitles or key action. Text never on top of those.
  `make_short.py` keeps wide video whole and puts all text above/below it.
- Original audio first. Music optional and very low.
- Hooks/text must not invent claims, reactions or outcomes. Don't reorder cuts so someone seems
  to react to something they didn't.
- "Bucket Golf" spelled right every time. Tag **@bucketgolfgame** only.
- Organic views only. 50%+ US audience.
- Bio link must be: https://www.bucketgolfgame.com/?ref=pphrpego

## Account (fan page SOP)
- New account just for Bucket Golf, e.g. `@bucketgolfclips`, `@bucketgolfmoments`, `@dailybucketgolf`.
  Never pose as `@bucketgolfgame`. Public.
- Profile picture from the official folder in the SOP.
- Bio:
  ```
  ⛳ Bucket Golf clips & highlights
  Follow @bucketgolfgame
  This is a Bucket Golf Fan Page #fanpage
  👇 Play Bucket Golf
  ```
- Link: https://www.bucketgolfgame.com/?ref=pphrpego

## The formula (every clip)
| Time | Job | How |
|---|---|---|
| 0–2 s | **Hook** | Text on frame 1, no fade-in. Start on the loudest moment, not the setup. |
| Middle | **Hold** | Beat line that makes people wait ("wait for it 👀") or a real quote from the clip. |
| Payoff | **Reward** | The shot + the reaction. Optional slow-mo replay (`--seg A-B@0.5`). |
| Last 2.5 s | **Engage** | Comment question + "Subscribe + follow @bucketgolfgame ⛳". |
| End | **Loop** | No fade-out, so it rolls back into the hook. |

## Clip list (`render_bucket_golf.sh`)
Times are from the YouTube transcript. Check each one after download.

| # | Source | Time | Moment | Hook |
|---|---|---|---|---|
| 01 | C1 | 0:00–0:12 | "Coming down to the wire… hole in one is in" | POV: you have one shot to win 😳 |
| 02 | C1 | 0:36–0:46 + 0:55–1:04 | $1,000 purse + rules (inside the bucket = −1) | This is how Bucket Golf works ⛳ |
| 03 | C1 | 6:56–7:28 | Chip at the flag pole, "take a lap… like a GTA NPC… I choked" | When your teammate turns into a GTA NPC 💀 |
| 04 | C1 | 9:39–10:00 | Hole in one off the flag, "flag counts, check the rules" | Does this count as a hole in one? 🤔 |
| 05 | C1 | 12:16–12:22 + 12:43–13:06 | "Nerves of steel" … "it's short… you got robbed" | POV: you have one shot to win 😳 |
| 06 | C1 | 14:05–14:30 | Tee box intro "a force to be reckoned with" | POV: your friends take the game seriously 😤 |
| 07 | C1 | 24:44–25:00 | "When all of a sudden it matters, it's impossible" | The moment everyone gets competitive 💀 |
| 08 | C1 | 26:10–26:32 | "$1,000 on the line and they go for trick shots" | One of the best Bucket Golf moments 🏆 |
| 09 | C1 | 3:56–4:20 | "He just big brained all of us… dead straight" | When a backyard game becomes a competition 💀 |
| 10 | C4 | 0:06–0:25 | Unboxing, "a bucket for every hole" | When your friends discover Bucket Golf ⛳ |
| 11 | C4 | 2:19–2:47 | Down the stairs, off the ground, into the bucket | POV: you're trying to beat your friends 💀 |
| 12 | C4 | 6:45–7:12 | "Holy crap… the basketball hoop… that was great" | Wait until you see their reaction 😭 |

Skipped on purpose: C4 lines calling the kit "a ripoff" / price complaints (hurts the goal), and
C1's old comment giveaway (now out of date – would mislead).

**GTA tie-in:** clip 03 is the natural one – the player says "it's like a GTA NPC" himself, so the
hook is backed by the video. Spare hook for a repost: `Real life GTA NPC behavior 💀`.

## More hooks (from the brief – rotate these on reposts)
POV: you turn the backyard into a golf course · POV: you're introducing your friends to Bucket Golf ·
When everyone sees how Bucket Golf works · This backyard golf game looks so fun · The reaction says
everything · POV: your backyard golf game gets competitive · The best part of playing Bucket Golf ·
This is the clip that explains Bucket Golf · Watch how everyone reacts to this · Bucket Golf with
friends >>> · Would you play this with your friends?

## Captions (short, natural, unique – tag @bucketgolfgame)
- 01: Coming down to the wire on the last shot 😳 @bucketgolfgame #bucketgolf #shorts
- 02: Hit the bucket = stroke. In the bucket = one stroke off. Simple and so fun ⛳ @bucketgolfgame #bucketgolf
- 03: He really walked off like an NPC 💀 @bucketgolfgame #bucketgolf #golf
- 04: Flag or bucket… does it count? You decide 🤔 @bucketgolfgame #bucketgolf
- 05: Nerves of steel and it STILL came up short 😭 @bucketgolfgame #bucketgolf
- 06: The tee box announcer did not hold back 😤 @bucketgolfgame #bucketgolf
- 07: Bucket Golf is easy… until it matters 💀 @bucketgolfgame #bucketgolf
- 08: $1,000 on the line and they still went for it 🏆 @bucketgolfgame #bucketgolf
- 09: He big brained the whole group 🧠 @bucketgolfgame #bucketgolf
- 10: A bucket for every hole?? Backyard golf just got real ⛳ @bucketgolfgame #bucketgolf
- 11: Down the stairs into the bucket 😳 @bucketgolfgame #bucketgolf #trickshot
- 12: Nobody expected that shot 🏀⛳ @bucketgolfgame #bucketgolf #trickshot

Pin a first comment with the CTA question to start replies.

## Render
```bash
python3 make_short.py --input footage/yt1.mp4 --seg 0-12 \
  --hook "POV: you have one shot to win 😳" --beat "1-6|wait for it 👀" \
  --cta "Would you make this? 👇" --handle "@bucketgolfclips" --out out/bg01.mp4
```
- `--seg START-END[@SPEED]` repeat to cut (seconds or M:SS). `@0.5` = slow-mo replay.
- `--beat "START-END|TEXT"` times are in the finished clip.
- `--fit auto|fill|blur` (auto: wide video stays whole on a blurred copy of itself).
- `--sub` line under the CTA, `--mute` drops audio.
