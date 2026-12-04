# Popdarts x ClipHouse – Christmas CTA shorts

9:16 shorts in the reference style: white canvas, black title with a red key phrase and emoji,
3:4 gameplay box, word-pop captions, yellow "WATCH THIS" tag, and
**GET POPDARTS FOR CHRISTMAS 🎁** (POPDARTS red, CHRISTMAS green) under the gameplay on every frame.
A small extra Christmas CTA sits in the bottom-left corner of the gameplay box.

## Hook + suspense structure (every clip)
1. **Cold open (0–1 s):** the payoff first (crowd eruption / shirt rip) with flash, shake and a boom.
2. **Tape rewind** back to the start of the throw (desaturated, ⏪, whoosh).
3. **Build-up:** slow push-in, vignette, heartbeat, words pop one at a time.
4. **The throw in slow motion:** motion-interpolated, pitched-down muffled audio, riser, tighter zoom.
5. **Impact:** freeze frame + white flash + camera shake + boom, "T-NOBBER!! 🎯".
6. **Release:** real-time crowd eruption and celebrations, ending on a shot that loops back into the cold open.

`which_crazier` is a 1-vs-2 comparison that ends on "COMMENT 1 OR 2 👇" to drive comments.

## Rules followed (from the SOP)
- Footage: 2026 West Coast Wildcard → "6. Jhay Edit Deliverables" (Reel 1, Reel 2) only.
  The 2025 National Championship files could not be downloaded (Google Drive "quota exceeded").
- No AI voice. No music added. Only short synthesized SFX (heartbeat, riser, boom, whoosh, pop),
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
