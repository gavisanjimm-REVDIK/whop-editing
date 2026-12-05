# Aspire with Emma Grede x IShowSpeed – clips

9:16 shorts from the IShowSpeed episode only (content folder: f.io/0wk6hURW).

## Look
- Same subtitle form as the reference edits: ALL CAPS, Montserrat ExtraBold, word-by-word reveal,
  soft dark shadow, each new word rises in, key words in colour with a glow, small `*ITALIC NOTE*` above the subtitle.
- 2-line ALL CAPS hook title at the top with coloured key words.
- Official ASPIRE logo (white, from the brief's Dropbox) top right on every frame.
- **Less saturated than the reference edits** (avg. saturation about 0.29–0.33 vs 0.53–0.60 in the references).
- Not a 1:1 copy: different moments, own hooks, face-tracked 4K crop, no colour flashes or green-screen cuts.
- Original audio only, loudness-normalised to -14 LUFS. No AI voice, no music.

## Clips
| file | moment | length |
|---|---|---|
| 01_mom_paycheck | mom found out about YouTube, the $20 AdSense paycheck, moved in with his dad | 40 s |
| 02_three_boxes | his 3 boxes before any brand deal | 27 s |
| 03_cost_of_fame | can't even buy a pack of gum, "all it takes is one person" | 40 s |
| 04_after_the_stream | lonely in the hotel room after the stream | 29 s |
| 05_rules | his rules to make it as a creator | 37 s |
| 06_barking | barking since he was a kid, Darren and Speed are the same person | 27 s |
| 07_kicked_out *(v2)* | kicked out of school at 16, felt isolated | 27 s |
| 08_one_month_off *(v2)* | streams every day, longest break in his career is one month | 24 s |
| 09_fifa_not_money *(v2)* | streaming FIFA games, thinking about content not money | 30 s |
| 10_not_scared *(v2)* | not scared of his brand failing, just keep going | 32 s |

**v2 style** (clips 07–10, from the second reference): narrow bold italic font (Barlow Semi Condensed),
big colour glow, dark bottom gradient, vignette, light grain. Transition changed from the reference's
colour flashes / light leaks to our own **zoom punch + quick shake** on every cut, plus a slow push-in.
Still less saturated than the reference. Set with `"style": "v2"` in a clip spec.

Captions per platform: `CAPTIONS.md`.

## Rebuild
1. Put the episode (4K rendition) at `footage/speed_2160.mp4`.
2. `aspire/render_all.sh` – builds `clips/*.json` from `transcript_words.json` (faster-whisper word timings)
   via `tools/build_specs.py`, then renders to `out/aspire/`.

Edit a clip in `tools/build_specs.py`: `segs` (episode seconds), `hook` (`{y:WORD}` = coloured),
`colors` (per word, `WORD@time` to pin one), `fixes` (transcript corrections), `notes` (`*NOTE*` lines).
Colours: y yellow, g green, r red, c cyan, p pink.

Needs ffmpeg, Pillow, numpy, `opencv-python-headless<5` (for the face crop).
