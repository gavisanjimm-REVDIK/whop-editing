# Brick Bio — Biology 3 Quarter Finals review videos (Modules 7–9)

Brick-style animated explainers built from the PSHS Biology 3 learning guides
(SLG 7.1–7.4 Bacteria, 8.1–8.4 Archaea, 9.1–9.4 Protista).

Everything is generated in code: no stock footage, no AI video.

| file | role |
|---|---|
| `engine.py` | cairo drawing kit: bricks, studs, tiles, text, easing, mascot "Studs" |
| `organisms.py` | brick-built microbes and icons |
| `scenes.py` | scene templates: title, lesson card, bullets, compare table, pop quiz, exam alert, fact check, recap |
| `diagrams.py` | graph + panel helpers for custom models |
| `m7.py`, `m8.py`, `m9.py` | the scripts: narration beats + custom diagrams per module |
| `audio.py` | offline TTS (piper), synthesized SFX, original chiptune bed, mixing |
| `build.py` | TTS → beat timeline → parallel frame render → mix → mp4 |
| `qa/check_video.py` | automated checks (streams, duration, black/freeze, loudness, voice gaps, text overflow, sync, fact rules, ASR round-trip) |
| `qa/facts.py` | fact rules derived from the learning guides (required facts + forbidden misconceptions) |

```bash
pip install pycairo numpy piper-tts faster-whisper
# voice: rhasspy/piper-voices en_US-ryan-high into ./voices/
./render_all.sh            # or: python3 build.py 8 --preview
```

Narration is synced per "beat": each beat is one TTS clip, and visuals key off beat start times.
Where a guide statement is imprecise, the video shows a **FACT CHECK** card with the guide's
wording and a more precise version.
