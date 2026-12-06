# Aspire pipeline: rules, hooks, patterns (append one line per new rule)

## Directive mapping (repo is Python, not Remotion)
- face_track.py -> `analyse_shots` in make_short.py (auto face crop per shot); manual fix: `crop` in the clip spec.
- ASP_TOUR config -> style `v5` = v4 edit + `fx.py` add-ons, rendered 2160x3840.
- Root.tsx -> `CLIPS` in tools/build_specs.py (one entry per clip). render_set.sh -> `aspire/render_set.sh` (all v5 clips, 4K).

## Campaign rules
- IShowSpeed episode footage only (B-roll = stills from the episode's own opening montage, `broll` = trailer second).
- Aspire logo top right on every frame; English only; no AI voice; original audio always on top of SFX.
- No false or exaggerated claims, no rage bait; captions only say what is said in the clip.
- Tags: TikTok `@aspirewithemmagrede @emmagrede #aspirewithemmagrede`, IG `@aspirewithemmagrede @emmagrede`, YT `@emmagrede`.
- Post caption ends with `#ad @aspirewithemmagrede @emmagrede #aspirewithemmagrede`.
- CTA rotates: none / "Full episode on YouTube, Apple Podcasts, Spotify or wherever you listen." / "Watch the full conversation on YouTube."
- Subtitles low (under faces), light crop (1.03), speakers finish sentences, 0.6 s tail + 0.8 s fade-out.
- Clip length: 17-22 s of speech; 0-3 hook, 3-12 build, 12-16 tension (keep the thinking pause), 16-22 payoff on a full sentence.
- Open on the stake/question word, never on laughter or filler (drop "So", "Like" with `fixes`).
- Moment priority: money figure > question + counterintuitive answer > famous name/brand > punchy one-liner.
- On-screen title: max 5 words, one `{y:}` keyword, a number or a comparison; hook question typed under it 0.2-3.0 s.
- Early VFX 0.45-3.9 s: money -> counter + bars, numbers -> line graph, claims/choices -> versus, fill-in -> empty slots; each with a zoom punch.
- WAIT FOR IT pill right after the thinking pause (aim 70-85 %), riser into an impact + zoom punch + stat card on the spoken payoff.
- End: COMMENT card with a question over the last 2.9 s. 1-3 B-roll cards in the build, 1 stat card per clip.
- SFX levels: speech loudnormed to -14 LUFS first, SFX laid under at fixed peaks (pop -19, whoosh -21, riser -23, impact -14 dBFS), limiter 0.84.
- 4K: picture 2160x3840 from the 4K source; text overlay drawn at 1080x1920, premultiplied, bicubic x2 (glow text, no visible loss).

## Hooks / patterns used (set 5)
- 19: money + brand -> "FIND SPEED, WIN $250,000" / ask "COULD YOU FIND SPEED?" / counter card / reveal "all my fans just trying to find me".
- 20: number + question -> "1 MILLION IN ONE WEEK" / "HOW FAST DID IT HAPPEN?" / graph card / reveal Emma's 300,000 comparison.
- 21: question + choice -> "SPEED CHOSE SOLO OVER BRANDS" / "WHY NOT PARTNER UP?" / versus card / reveal "$59.99 in every country", ends "not a cheap shoe".
- 22: question + one-liner -> "WHAT OLDER PEOPLE DON'T GET" / "WHAT DOES SPEED KNOW?" / slots "I GO _ _ _ %" fill on "100%" / stat "NEVER 99".
- Unused strong moments left: classical music (3473.6), YouTube CEO call at 40-50M (2062.1), 200M followers upkeep (1801.8).

## Feedback after set 5 (applied, re-rendered 19-22)
- Keep it simple: intro cutout + one early graph/number card + one stat card on the payoff. No B-roll cards, no WAIT FOR IT pill, no typed ask, no COMMENT end card (`fx.simple`, default on).
- SFX only on the cards (pop, whoosh, soft impact on the stat); no riser.
- Endings: segment ends padded up to 0.35 s (never into the next word) so the last word lands; sound fades 0.25 s; last frame holds 1.3 s and fades to black over 1.1 s.

## Hooks / patterns used (set 6, simple v5)
- 23: big number + Emma question -> "SPEED'S HARDEST PART AT 200 MILLION" / graph card / stat "200M+ CAN'T SLOW DOWN".
- 24: famous brand + question -> "WHEN YOUTUBE'S CEO CALLS YOU" / slots "NEED _ _ M" fills on "40" / stat "40-50M".
- 25: question + counterintuitive answer -> "SPEED'S SURPRISING GYM MUSIC" / versus HYPE vs ??? / stat "CLASSICAL".
- 26: number + rule -> "SPEED'S 15-20 PERSON TOUR TEAM" / versus PLANNED vs UNPLANNED / stat "UNEXPECTED".
- Skip transcript lines that came out garbled (e.g. "or the best street" at 682.8) rather than guessing the words.
