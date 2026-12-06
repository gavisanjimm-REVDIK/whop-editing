# Popdarts x ClipHouse – pipeline memory (maps the generic 9-step pipeline to this repo)
1 Setup: fonts via apt (Montserrat, Bebas Neue, Noto Color Emoji), faster-whisper, ffmpeg; footage downloads from user-owned Drive copies (league-owned files hit "Quota exceeded").
2 Hook: one whisper word-timestamp pass per range; check TITLES.md; money figure first ($25,000, $10,000), facts only from scoreboard/lower thirds/commentary.
3 Cuts: 15-22 s; "ain" lets a sentence run over another shot; avoid the APL logo/trumpet wipes in hl5.
4 Face-track: crop centers set by hand from a gridded frame sheet (src px, zoom 1.78 = full height of 1920x1080; POV 1376x1824 needs zoom >= 1.06). Text never on faces: give hook/mid `auto=[y, ...]` (clips_set5.auto) – renderer runs MediaPipe BlazeFace (popdarts/models, needs apt libegl1 libgles2 + pip mediapipe) on sampled frames and takes the first face-free row; it also warns if a face sits under the CTAs. Keep heads below y~450 with the crop so the top CTAs stay clear.
5 Template: clips_hl.SIMPLE (full layout, gold-line CTA, camera flash, slow-mo, original audio + shutter only – user said no other SFX); text in safe zone (make_short.py SAFE_*); "WAIT FOR IT 👀" before the reveal; end question as mid text.
6 Register: new set file + one import line in clips.py.
7 Render: popdarts/render_set.sh NN:clip ... (1080x1920 master + 4K lanczos copy in out/popdarts/4k/).
8 Metadata: CAPTIONS.md (title, caption, description); every caption ends "@popdartsgame #PopDartsChristmas #ClipHouse" plus #famous #shorts; rotate CTAs (Give the gift / Get / Shop / Popdarts for Christmas); add #ad or paid-partnership label at posting.
9 Log titles in TITLES.md, commit + push to claude/charming-einstein-q397q5.
