# Trevor Lawrence shorts (Backyard Breaks)

Renderer for the Trevor Lawrence shorts. New batches are 4 videos each. It follows the "whop ai" editing guideline and matches the 10 reference edits.

## Videos

| id | raw clip | length | song |
|----|----------|--------|------|
| v1 NBA GOAT → Delly | 02_nba_goat | 16.0 s | kai-cenat-suspense 0:00 |
| v2 signed natty ticket | 08_natty_ticket | 15.9 s | wtf u tryna say 0:00 |
| v3 Tiger Woods slab | 09_tiger_slab | 16.4 s | Ts Pmo 0:00 |
| v4 20,000$ → 500$ redemption | 18_redemptions | 16.0 s | Say Goodbye 0:00 (extra −2 dB, vocals) |
| v5 Davis Mills roast | 11_davis_mills | 15.9 s | joyful-chess 0:02 |
| v6 teammate True Gold pull | 10_ex_teammate | 16.4 s | Ts Pmo 0:00 |
| v7 PSA 10 celly | 14_celly | 16.5 s | joyful-chess 0:02 |
| v8 goated pen / Peyton | 04_tiger_auto | 16.2 s | wtf u tryna say 0:00 |
| v9 pre-snap reads | 03_presnap | 16.1 s | kai-cenat-suspense 0:00 |
| v10 Peyton rookie-year lifeline | 19_peyton | 18.1 s | Say Goodbye 0:00 |
| v11 Lair stream invite | 12_lair_stream | 16.4 s | joyful-chess 0:02 |
| v12 Traveling Trevors vs Rodgers Realm | 13_rogers_realm | 16.2 s | wtf u tryna say 0:00 |
| v13 T-Law packs | 15_backyard_packs | 16.1 s | Ts Pmo 0:00 |

Batch 2 (v6–v9) sets `transition="flick"`. Every cut becomes a camera flick:
- the outgoing shot whips sideways with motion blur and a 7% zoom punch (0.10 s);
- the next shot whips in from the other side (0.14 s);
- a whoosh plays under the cut.


## Output format

- 1080x1920, 60 fps, H.264 CRF 19, AAC 192k.
- Every video is longer than 15.5 s.
- Masters are at −13 LUFS, true peak about −0.6 dBFS.

## Style rules implemented (engine.py)

**Layout and captions**
- Black canvas.
- 2-line white Montserrat title ending in 💀.
- Square 1080 video box at y=417.
- "Cuts" are punch-in crops of the static wide shot. Faces sit in the upper third so captions never cover them.
- Captions show one word at a time, rotating white / yellow / cyan / green with a thick black outline.
- A word is hidden as soon as it has been spoken, so captions never linger on screen.

**Overlays**
- Red `*TREVOR LAWRENCE*` label and curved arrow on Trevor's first appearance, together with a green flash.
- Split-screen opener with arrows (v1).
- Green flash with ding/correct on good moments.
- Red flash with fah/shock on bad picks.
- White flash on hard cuts.
- Image pop-ups fill the box and enter with a white silhouette frame.
- Keyed money-rain overlay with `+X$ USD` text and money sfx.
- `*thinking*` / `*impressed*` action text.
- Slow zoom with suspense sfx while someone is idle.
- Something changes roughly every 3 s.

**Finishing**
- Footage: denoise (hqdn3d), contrast/saturation/warmth grade, unsharp sharpening. Image pop-ups get extra sharpening.
- Dialogue: high-pass and denoise, a fixed gain measured on the spoken words only, then a gated leveller. Silences are not pumped up.
- Music bed sits about 13 dB under the speech.

## Run

Inputs live in `$TL_WORK`: `raw/`, `res/`, `tx/` (faster-whisper word timestamps), `fonts/` (Montserrat variable fonts).

```
python3 trevor/render.py            # all five -> out/trevor/
python3 trevor/render.py v3 --preview
```

Each edit is a spec in `specs.py`:
- source-time segments, each with a crop or a split;
- overlays and sfx, timed with `tl.snap(source_time)`;
- title, song and caption fixes.

## Batch 3 rules (client feedback: fewer transitions, let people finish, stronger hook)

- **Cuts and flicks only after a sentence ends.** Each video has 3–4 cuts.
- **A long answer stays one shot**, with a slow zoom.
- **Mid-sentence dead-air trims are hard punch-ins** (`cut="hard"`): no flick.
- **Every speaker finishes their thought.** Length follows the message: 16–18 s.
- **Hook:**
  - Opens on the reference split-screen: asker on top, Trevor below, red arrows aimed at their faces.
  - A hook question sits under the faces.
  - A riser plays under the first sentence.

## Batch 4 (v14-v17): speed-edit text style
Specs with `style="speed"` use `styletext.py` + `captions.py` (from TEXT_STYLE_GUIDE.md and the 4 preset sheets):
- phrase captions (max 6 words, 2 lines, ~18 chars/line, 76 px) that build word by word on the spoken frame;
  every caption takes the next preset in the a7 order (vipfx / poori / se) with its glow, bevel, stroke, shine and entrance curve
- base font Montserrat ExtraBold, every 4th caption in LEMON MILK Bold; key words (`keys` in the spec) get a colour and
  optional font switch (`:italic:poppins`, `:poppinsblack`, `:montblack`, `:lemon`)
- `*action*` text is typed on in Poppins ExtraBold Italic at the top / bottom of the box; emojis get a soft glow
- hook text sits on the top panel of the split screen so it never covers faces or captions
Fonts expected in `$TL_WORK/fonts`: Montserrat (variable), Poppins ExtraBold / ExtraBoldItalic / BlackItalic (Google Fonts),
LEMON MILK Bold / BoldItalic (marsnev, free for personal use; donation for commercial use).

## Batch 6 (v22-v24) rule
Retention template: `{word}` in a title = yellow keyword; 0-1.25 s VFX card (`vfx_cards.py`: graph for money, empty slots for fill-in-the-blank) + whoosh/pop, open-question hook, `*WAIT FOR IT*` + riser in the thinking pause, impact + bigtext on the payoff (payoff captions skipped), end question at the bottom; render with `render.py --4k` (lanczos upscale to 2160x3840); log every title in `TITLES.md`; same clips may be reused only with a new moment, structure and hook.

Batch 7 (r1-r6) rule: remix = `remix(base, ...)` in specs.py: mirrored video + arrows (`mirror`), swapped emojis (`EMO_SWAP`), new hook/title/music, caption presets shifted (`preset_shift`), tighter crop and new grade (`grade_extra`); never mirror a clip whose story is about left/right.

Batch 8 (s1-s6) rule: `restyle(...)` sets `intro` (slide / iris / whitefade / glitch / blinds / spin, default zoomblur) and `split_style` (h top/bottom, v side-by-side, pip round inset; arrows only on h, hook cy 410 / 410 / 690) on top of the remix changes; one intro + split combo per video.

Batch 9 (t1-t6) rule: viral bases only (NBA GOAT, 1/1 million, Tiger, $20k to $500, natty ticket); `split_first=(top_head, bot_head)` turns a single-crop opener into a split; new intros `drop` and `pixel`; new emoji set `EMO_SWAP4`.

Batch 10 (u1-u6) rule: `punchy(...)` opens on a big 2-line PUNCH bigtext (0-1 s, y 830, impact hit + white flash, captions held until 0.95 s via `caps_after`), then a bigger 58 px open-question hook from 0.95 s (whoosh); old hook cards dropped.

Batch 11 (w1-w6) rule: never reuse a hook look or intro inside a set: `hookstyle(...)` gives each video one `hookcard` style (box / blank / sticker / stamp / banner / lower) or a typed POV line, plus a new intro (zoomout / shake / wipe / letterbox / slideup / flashblack); `one_text` hides captions while a hook card or bigtext is up.
Hook wording rule: vary the sentence shape every video (blank, question, guess, number, news line); never open two hooks the same way (no repeated "We gave / handed Trevor...").

- Text styles (mass pack re-render): all captions, *action*/typed text, punch text, name label and hook4 text use the
  11 deagzzz styles in `trevor/DEAGZZZ_TEXT_STYLES.md` (renderer `trevor/deagzzz.py`, spec flag `dz=True`).
  Captions: 1–4 words, Lemon Milk caps, colour style changes every caption. Captions stay low (not at 42%) so faces stay clear.
