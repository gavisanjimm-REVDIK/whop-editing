# Popdarts x ClipHouse – Christmas CTA shorts

9:16 shorts in the reference style: white canvas, black title with a red key phrase and emoji,
3:4 gameplay box, word-pop captions, yellow "WATCH THIS" tag, and
**GET POPDARTS FOR CHRISTMAS 🎁** (POPDARTS red, CHRISTMAS green) under the gameplay on every frame.
A small extra Christmas CTA sits in the bottom-left corner of the gameplay box.

## Story + suspense structure
Story is told with on-screen narration lines (white boxes, like voice-over subtitles).
No AI voice-over: the SOP does not allow it. A human voice-over can be recorded over these later.

- `one_throw`: hook (crowd erupts, "$25,000 THROW", "Why is this whole crowd losing it?") ->
  2 s grey VHS rewind (◀◀ REWIND) -> context (West Coast Wildcard, playing for $25,000,
  "land it ON TOP = T-nobber" with a ring on the target) -> freeze with the dart in the air
  ("IF THIS LANDS ON TOP…") -> slow-mo wobble ("IS IT STAYING??") -> flash/boom "T-NOBBER!!" -> crowd.
- `shirt_rip`: hook (fan rips shirt) -> grey rewind -> RED vs BLUE, red throws first ("close, but NOT
  on top", ring on red's dart) -> blue's turn, longer heartbeat build-up -> mid-air freeze -> slow-mo -> impact
  -> crowd -> "…and THIS guy rips his shirt off".
- `guess_it`: viewer game. Opens frozen with the dart in the air: "STICK OR MISS? Comment before it lands".
  Two rounds; each freezes mid-air with a 3-2-1 countdown (clock ticks, heartbeat) before the reveal.
  Ends with "How many did you get right? 👇" to drive comments.

## Set 2 – full-screen style (`clips_full.py`)
Inspired by a full-screen Popdarts edit, not copied: full-bleed 9:16, dark top gradient,
"GET POPDARTS FOR CHRISTMAS" revealed by a gold light line with a green glow, light snow,
2-line coloured hook over three quick intro cuts, white flash into the gameplay, small labels pinned
to players and darts ("close…", "not on top", "on top?!"), red "!" call-outs, a speed ramp into the
landing and a close-up zoom to finish.
- `red_vs_blue`: Red got close… Blue had other plans.
- `crowd_lost_it`: He hit this with $25,000 on the line (orange vs purple).
- `twice`: It happened TWICE – both T-nobbers back to back, "THEN… 👀" bridge, "AGAIN?! 🤯".

## Rules followed (from the SOP)
- Footage: 2026 West Coast Wildcard → "6. Jhay Edit Deliverables" (Reel 1, Reel 2) only.
  The 2025 National Championship files could not be downloaded (Google Drive "quota exceeded").
- No AI voice. No music added. Only short synthesized SFX (heartbeat, riser, boom, whoosh, pop, tick),
  generated in `make_short.py`, mixed under the original gameplay audio.
- No scores, results, prices, discounts or retailer claims added. "$25,000" comes from the reels' own text.
- Text sits above/below the action; throws, players, the target and the reels' own score labels stay visible.

## Usage
```bash
pip install opencv-python-headless scipy pillow numpy
# footage/reel1.mp4 = "Reel 1.mp4", footage/reel2.mp4 = "Reel 2.mp4" from the Drive folder
./popdarts/render_all.sh                    # all clips -> out/popdarts/
python3 popdarts/make_short.py --list       # clip names
python3 popdarts/make_short.py --clip one_throw --preview   # fast encode
```
Edits live in `clips.py` (segments, zoom, slow-mo, captions, SFX). Fonts: Montserrat (in `assets/fonts`)
and Noto Color Emoji (`apt-get install fonts-noto-color-emoji`).
