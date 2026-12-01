# Bucket Golf fan page – Shorts playbook

Campaign doc: "Bucket Golf - Fan Page Account Creation SOP". It only covers the account. It has **no**
footage link and no video rules (music, AI voice, required caption text). Ask the campaign for those
before posting.

## Account checklist (from the doc)
- New account just for Bucket Golf. Username like `@bucketgolfclips`, `@bucketgolfmoments`,
  `@bucketgolftrickshots`, `@dailybucketgolf`. Never pose as `@bucketgolfgame`.
- Profile picture: only from the official folder in the doc.
- Bio must have `Follow @bucketgolfgame`, `#fanpage`, and a call to action to the website:
  ```
  ⛳ Bucket Golf clips & highlights
  Follow @bucketgolfgame
  This is a Bucket Golf Fan Page #fanpage
  👇 Play Bucket Golf
  ```
- Profile link: https://www.bucketgolfgame.com
- Account must be public. Then submit for approval.

## Game facts (for accurate text)
Backyard golf: chip balls at buckets. Every hole is par 3. One club per player per game, no switching.
Hitting any part of the bucket finishes the hole; ball landing **inside** the bucket takes a stroke off.
Ball in bushes/water/plants = drop + 1 stroke. Glow sets light up for night games.

## The formula (every clip)
| Time | Job | How |
|---|---|---|
| 0–1 s | **Hook** | Text on frame 1, no fade-in. Start mid-swing or mid-trash-talk, never on setup. |
| 1 s → payoff | **Hold** | Beat line that makes people wait: "wait for it 👀", "he called it 😭". Cut dead air. |
| Payoff | **Reward** | The shot. Then replay it in slow-mo (`--seg 4.5-6@0.5`). Replays = rewatches. |
| Last 2.5 s | **Engage** | CTA asks for a comment ("Rate this 1-10 👇") + "Subscribe for more ⛳". |
| End | **Loop** | No fade-out. Cut right after the reaction so it rolls back into the hook. |

Keep clips **8–20 s**. Shorter = more full watches. One shot or one story per clip.

## Hooks (by clip type)
**Trick shot / clutch shot**
- POV: you're trying to beat your friends 💀
- POV: you need this putt to win the family title 😳
- He said "watch this" and then… 💀
- 1 in 100 shot (we made him try 99 more times) 😭
- This should not have gone in 😭
- Off the fence, off the cooler, IN 💀

**Competition / rivalry**
- When a backyard game becomes a competition 💀
- When the loser has to clean the grill 💀
- Dad vs son, final hole, par 3 😤
- Nobody talks to me until I win this 😤
- The group chat after this shot 💀

**Fail / rule chaos (comment bait)**
- Does this count? 🤔 (hit the flag, not the bucket = **no**)
- He hit the bucket… then argued for 10 minutes 😭
- Straight into the bushes 💀 (+1 stroke)
- One club the whole game. He picked the wrong one 😭

**Night / Glow set**
- Backyard golf hits different at night 🌙
- POV: the party moved outside ⛳✨

## Beat lines (mid-clip, keep them waiting)
wait for it 👀 · watch his face 😭 · he called it… · bro is NOT serious 💀 · last shot to win 😳 ·
the bucket was right there 😭 · no way this goes in…

## CTAs (end card – ask a question people can answer in 1 word)
- Rate this shot 1-10 👇
- Could you make this? 👇
- Does this count or not? 👇
- Tag the friend who'd lose 👇
- Who wins the rematch? 👇
- Part 2? 👇 (then actually post part 2)

Under every CTA: "Subscribe for more ⛳" (default `--sub`).

## Titles / captions (YouTube Shorts)
Title = the hook (or a tighter version). Description:
```
<hook line> ⛳
Follow @bucketgolfgame
#fanpage #bucketgolf #backyardgames #shorts
```
Pin your own first comment with the CTA question to start replies.

## Render
```bash
python3 make_short.py --input footage/clip.mp4 --seg 0-6 --seg 4.5-6@0.5 \
  --hook "POV: you're trying to beat your friends 💀" \
  --beat "2-4.5|wait for it 👀" \
  --cta "Could you make this? 👇" --handle "@bucketgolfclips" --out out/bg01.mp4
```
- `--seg START-END[@SPEED]` repeat to cut. `@0.5` = slow-mo replay.
- `--beat "START-END|TEXT"` times are in the finished clip.
- `--fit auto|fill|blur` (auto: vertical footage fills, wide footage sits on a blurred copy).
- `--mute` drops audio, `--sub ""` hides the subscribe line.
- `./render_bucket_golf.sh` renders the whole batch once footage is in `footage/`.
