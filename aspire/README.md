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
| 11_class_clown *(v4)* | the kid who made the class laugh every 30 minutes | 31 s |
| 12_hundred_countries *(v4)* | over 100 countries taught him to stay humble | 41 s |
| 13_discipline *(v4)* | goal of 100M subscribers, discipline beats motivation | 30 s |
| 14_like_ronaldo *(v4)* | wants to be like Ronaldo, someone kids look up to | 34 s |
| 15_six_figures *(v4)* | six figures at 15, put it all back into his career | 40 s |
| 16_moms_house *(v4)* | first big purchase: a house for his mom | 36 s |
| 17_three_barriers *(v4)* | the 3 barriers between him and his fans | 34 s |
| 18_mirrors *(v4)* | his streams are mirrors to the world | 40 s |
| 19_find_me_250k *(v5, 4K)* | the Dr. Squatch stream: find him, win $250,000 | 19 s |
| 20_million_one_week *(v5, 4K)* | first million subscribers in one week, at 16 | 21 s |
| 21_shoe_5999 *(v5, 4K)* | went solo on his shoe: $59.99 in every country | 23 s |
| 22_hundred_not_99 *(v5, 4K)* | what older people don't get: he goes 100%, never 99 | 22 s |
| 23_200m_cant_slow *(v5, 4K)* | the hardest part at 200M followers: you can't slow down | 22 s |
| 24_youtube_ceo_call *(v5, 4K)* | when YouTube's CEO calls: 40-50M subs, he thinks | 22 s |
| 25_classical_music *(v5, 4K)* | the surprise: classical music, even at the gym | 19 s |
| 26_room_for_unexpected *(v5, 4K)* | 15-20 person tour team, always room for the unexpected | 20 s |

**v2 style** (clips 07–10, from the second reference): narrow bold italic font (Barlow Semi Condensed),
big colour glow, dark bottom gradient, vignette, light grain. Transition changed from the reference's
colour flashes / light leaks to our own **zoom punch + quick shake** on every cut, plus a slow push-in.
Still less saturated than the reference. Set with `"style": "v2"` in a clip spec.

**v3 style** (from the third reference; clips 11–14 used it before v4): font and text animation copied from it
(`v3text.py`): Montserrat ExtraBold ALL CAPS, white words upright with a short dark extrude,
coloured words italic with a light-to-colour gradient and glow; every word fades in at its final
place with a horizontal smear (2 frames), the whole chunk fades out while it blurs (3 frames).
Rest of the edit is our own: subtitles in the lower third (clear of the faces), hook title at the top,
light crop (not tight on the faces), every clip ends on a finished sentence and fades out,
**whip-in transition** (new shot drops in from above with motion blur), slow push-in,
soft slightly cool grade, still less saturated than the references. Set with `"style": "v3"`.

**v4 style** (clips 11–18): the v3 edit, with all text made to the Speed-edit text guide
(`TEXT_STYLE_GUIDE.md` + the POORI / SE / VIPFX / FONTS preset sheets), in `v4text.py`:
the guide's preset values unchanged (colour, tracking, bevel, edge glow / deep glow / 6x SE glow,
drop + layer shadow, white stroke, 135° moving stripe shine, colour cycle, fire texture, metal
shimmer, wave warp, skew), every caption a different preset in the a7 order, Montserrat ExtraBold
76 px base, key words switch to Poppins ExtraBold/Black Italic, Montserrat Black or Lemon Milk Bold
(by colour run; red words are red + white outline in Lemon Milk), 3 whole captions per clip in
Lemon Milk, max 6 words / ~18 characters a line, words fade in one by one on the spoken frame,
the preset's own entrance curve on the caption, small float, fade + blur out. `*NOTES*` are
action text: Poppins ExtraBold Italic, typed letter by letter under the hook.
Kept from earlier feedback instead of the guide's 3:4 / centred / 60 fps: 9:16, captions low
(under the faces), 30 fps. Set with `"style": "v4"`.

**v5 style** (clips 19–22): the v4 edit plus `fx.py` add-ons, rendered 2160x3840: outline cutout
intro (MediaPipe selfie segmentation, `tools/get_models.sh`), one early VFX card (counter / graph /
versus / slots), one stat card on the payoff, zoom punches, light SFX, and a freeze-frame fade-out
ending (B-roll / WAIT FOR IT / end-question cards exist but are off: `"simple": false` turns them on). Rules and hook patterns:
`PIPELINE.md`; titles log: `TITLES.md`. Render the set with `render_set.sh`.

Captions per platform: `CAPTIONS.md`.

## Rebuild
1. Put the episode (4K rendition) at `footage/speed_2160.mp4`.
2. `aspire/render_all.sh` – builds `clips/*.json` from `transcript_words.json` (faster-whisper word timings)
   via `tools/build_specs.py`, then renders to `out/aspire/`.

Edit a clip in `tools/build_specs.py`: `segs` (episode seconds), `hook` (`{y:WORD}` = coloured),
`colors` (per word, `WORD@time` to pin one), `fixes` (transcript corrections), `notes` (`*NOTE*` lines).
Colours: y yellow, g green, r red, c cyan, p pink.

Needs ffmpeg, Pillow, numpy, `opencv-python-headless<5` (face crop, v4 text).
v4 also needs LEMON MILK (not in git: donationware, free for personal use, the author asks a
pay-what-you-want donation for commercial use): `tools/get_fonts.sh` puts it in `assets/fonts/lemonmilk/`.
