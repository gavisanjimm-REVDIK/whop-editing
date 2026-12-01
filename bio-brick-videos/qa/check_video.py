"""Automated QA for a rendered module video.

Checks: container/streams, duration vs timeline, black frames, long freezes,
voice gaps, loudness, text overflow, timeline sanity, fact rules on the
narration, and (optional) ASR round-trip to catch mispronounced narration.

usage: python qa/check_video.py out/m7 [--asr] [--contact]
Exit code 1 if any FAIL.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qa.facts import RULES  # noqa: E402

RESULTS = []


def rec(level, name, msg):
    RESULTS.append((level, name, msg))
    print(f'[{level}] {name}: {msg}', flush=True)


def ff(args):
    return subprocess.run(args, capture_output=True, text=True)


def probe(path):
    r = ff(['ffprobe', '-v', 'error', '-show_entries',
            'stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels:format=duration',
            '-of', 'json', path])
    return json.loads(r.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('outdir')
    ap.add_argument('--asr', action='store_true')
    ap.add_argument('--contact', action='store_true')
    a = ap.parse_args()
    meta = json.load(open(os.path.join(a.outdir, 'timeline.json')))
    vids = [p for p in glob.glob(os.path.join(a.outdir, '*.mp4'))
            if not os.path.basename(p).startswith(('scene_', 'video_silent'))]
    if not vids:
        rec('FAIL', 'file', 'no final mp4 found')
        return finish(a.outdir)
    video = vids[0]
    mod = meta['module']

    # 1) streams
    info = probe(video)
    v = [s for s in info['streams'] if s['codec_type'] == 'video']
    au = [s for s in info['streams'] if s['codec_type'] == 'audio']
    preview = 'preview' in a.outdir
    exp_w = 960 if preview else 1920
    if v and v[0]['width'] == exp_w and v[0]['r_frame_rate'] == '30/1' and v[0]['codec_name'] == 'h264':
        rec('PASS', 'video stream', f"{v[0]['width']}x{v[0]['height']} h264 30fps")
    else:
        rec('FAIL', 'video stream', str(v))
    if au and au[0]['codec_name'] == 'aac':
        rec('PASS', 'audio stream', f"aac {au[0]['sample_rate']} Hz")
    else:
        rec('FAIL', 'audio stream', str(au))
    dur = float(info['format']['duration'])
    if abs(dur - meta['total']) < 0.35:
        rec('PASS', 'duration', f'{dur:.2f}s vs timeline {meta["total"]:.2f}s')
    else:
        rec('FAIL', 'duration', f'{dur:.2f}s vs timeline {meta["total"]:.2f}s')

    # 2) black frames (ignore fade-in first 1s and fade-out last 2s)
    r = ff(['ffmpeg', '-hide_banner', '-i', video, '-vf', 'blackdetect=d=0.4:pix_th=0.10', '-an',
            '-f', 'null', '-'])
    blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r.stderr)
    bad = [(float(s), float(e)) for s, e in blacks if float(s) > 1.0 and float(e) < dur - 2.0]
    rec('PASS' if not bad else 'FAIL', 'black frames', f'{len(bad)} unexpected black segments {bad[:5]}')

    # 3) freezes (scene content should keep moving: mascot/organisms/captions)
    r = ff(['ffmpeg', '-hide_banner', '-i', video, '-vf', 'freezedetect=n=0.0008:d=9', '-an',
            '-f', 'null', '-'])
    fr = re.findall(r'freeze_start: ([\d.]+)', r.stderr)
    rec('PASS' if not fr else 'WARN', 'long freezes (>9s)', f'{len(fr)} at {fr[:6]}')

    # 4) loudness
    r = ff(['ffmpeg', '-hide_banner', '-i', video, '-af', 'ebur128', '-vn', '-f', 'null', '-'])
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)
    lufs = float(m[-1]) if m else None
    ok = lufs is not None and -19 <= lufs <= -13
    rec('PASS' if ok else 'FAIL', 'loudness', f'{lufs} LUFS (target -16)')

    # 5) voice gaps (narration should never drop out > 6.5 s, quizzes have 4.2 s countdown)
    vw = os.path.join(a.outdir, 'voice.wav')
    r = ff(['ffmpeg', '-hide_banner', '-i', vw, '-af', 'silencedetect=n=-40dB:d=6.5', '-f', 'null', '-'])
    gaps = re.findall(r'silence_start: ([\d.]+)', r.stderr)
    gaps = [g for g in gaps if 1.0 < float(g) < dur - 3]
    rec('PASS' if not gaps else 'WARN', 'voice gaps > 6.5s', f'{len(gaps)} {gaps[:6]}')

    # 6) overflow
    ov = json.load(open(os.path.join(a.outdir, 'overflow.json')))
    rec('PASS' if not ov else 'FAIL', 'text overflow', f'{len(ov)} strings {ov[:4]}')

    # 7) timeline sanity
    probs = []
    allbeats = []
    for i, s in enumerate(meta['scenes']):
        last_end = s['start']
        for b in s['beats']:
            if b['start'] < last_end - 1e-3:
                probs.append(f'scene {i} beat overlap')
            last_end = b['start'] + b['dur']
            if b['dur'] < 0.4:
                probs.append(f'scene {i} tiny beat "{b["text"][:30]}"')
            allbeats.append(b)
        if last_end > s['start'] + s['frames'] / 30 + 0.01:
            probs.append(f'scene {i} audio runs past scene end')
    rec('PASS' if not probs else 'FAIL', 'timeline sync', '; '.join(probs[:5]) or
        f'{len(allbeats)} beats in {len(meta["scenes"])} scenes, no overlaps')
    # lessons in order + coverage
    lessons = [s['lesson'] for s in meta['scenes'] if s['lesson']]
    codes = sorted({l.split()[0] for l in lessons if re.match(r'\d\.\d', l)})
    exp = [f'{mod}.{k}' for k in range(1, 5)]
    if not preview or len(meta['scenes']) > 20:
        rec('PASS' if codes == exp else 'FAIL', 'lesson coverage', f'{codes} expected {exp}')
    quizzes = sum(1 for s in meta['scenes'] if s['kind'] == 'QuizScene')
    rec('PASS' if quizzes >= 4 or preview else 'FAIL', 'quiz count', f'{quizzes} pop quizzes')

    # 8) fact rules on narration
    narr = ' '.join(b['say'] for b in allbeats)
    screen = ' '.join(b['text'] for b in allbeats)
    nfail = 0
    for rule in RULES.get(mod, []):
        kind, pat, why = rule
        hit = re.search(pat, narr, re.I | re.S) is not None
        if kind == 'require' and not hit and len(meta['scenes']) > 20:
            nfail += 1
            rec('FAIL', 'fact: missing', f'{why}  /{pat}/')
        if kind == 'forbid' and hit:
            nfail += 1
            rec('FAIL', 'fact: forbidden claim', f'{why}  /{pat}/')
    if nfail == 0:
        rec('PASS', 'fact rules', f'{len(RULES.get(mod, []))} rules checked')

    # 9) ASR round trip
    if a.asr:
        asr_check(a.outdir, allbeats)
    if a.contact:
        contact(video, meta, a.outdir)
    return finish(a.outdir)


def norm(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9 ]+', ' ', s)
    return s.split()


def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    if not r:
        return 0
    d = list(range(len(h) + 1))
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev = cur
    return d[len(h)] / len(r)


def asr_check(outdir, beats):
    from faster_whisper import WhisperModel
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import audio
    model = WhisperModel('base.en', device='cpu', compute_type='int8')
    a, sr = audio.read_wav(os.path.join(outdir, 'voice.wav'))
    a16 = audio.resample(a, sr, 16000)
    segs, _ = model.transcribe(a16, beam_size=1, vad_filter=False, word_timestamps=True)
    words = []
    for sg in segs:
        for w in sg.words:
            words.append((w.start, w.word))
    bad = []
    tot = 0
    for b in beats:
        hyp = ' '.join(w for (st, w) in words if b['start'] - 0.15 <= st < b['start'] + b['dur'] + 0.1)
        e = wer(audio.prep(b['say']), hyp)
        tot += e
        if e > 0.45:
            bad.append((round(e, 2), b['say'][:60], hyp[:60]))
    mean = tot / max(1, len(beats))
    rec('PASS' if mean < 0.2 and len(bad) <= max(2, len(beats) // 20) else 'WARN', 'ASR round-trip',
        f'mean WER {mean:.2f}; {len(bad)} beats > 0.45')
    with open(os.path.join(outdir, 'asr_report.json'), 'w') as f:
        json.dump({'mean_wer': mean, 'bad': bad}, f, indent=1)
    for x in bad[:12]:
        print('   ', x)


def contact(video, meta, outdir):
    d = os.path.join(outdir, 'contact')
    os.makedirs(d, exist_ok=True)
    for i, s in enumerate(meta['scenes']):
        T = s['frames'] / 30
        for tag_, frac in (('a', 0.55), ('b', 0.93)):
            t = s['start'] + max(0.9, min(T - 0.9, T * frac))
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{t:.2f}', '-i', video,
                            '-frames:v', '1', '-vf', 'scale=960:-1',
                            os.path.join(d, f's{i:02d}{tag_}.png')])
    rec('INFO', 'contact sheet', d)


def finish(outdir):
    fails = [r for r in RESULTS if r[0] == 'FAIL']
    with open(os.path.join(outdir, 'qa_report.json'), 'w') as f:
        json.dump(RESULTS, f, indent=1)
    print(f'\n== {len(fails)} FAIL, {sum(1 for r in RESULTS if r[0]=="WARN")} WARN, '
          f'{sum(1 for r in RESULTS if r[0]=="PASS")} PASS ==')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
