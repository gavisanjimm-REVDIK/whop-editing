"""Voice (offline Kokoro TTS, piper fallback), synthesized SFX, original music bed, and mixing."""
import hashlib
import math
import os
import re
import wave
import numpy as np

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('BRICK_CACHE', os.path.join(HERE, 'cache'))
VOICE_MODEL = os.environ.get('BRICK_VOICE', os.path.join(HERE, 'voices', 'en_US-ryan-high.onnx'))
ENGINE = os.environ.get('BRICK_TTS', 'kokoro')
KOKORO_VOICE = os.environ.get('BRICK_KOKORO_VOICE', 'af_heart')
KOKORO_SPEED = float(os.environ.get('BRICK_KOKORO_SPEED', '1.08'))
os.makedirs(os.path.join(CACHE, 'tts'), exist_ok=True)

_voice = None

# Pronunciation helpers: spell things the TTS would mangle.
PRON = [
    (r'\bE\. coli\b', 'E. coli'),
    (r'\b16S\b', 'sixteen S'),
    (r'\brRNA\b', 'R R N A'),
    (r'\bDNA\b', 'D N A'),
    (r'\bRNA\b', 'R N A'),
    (r'\bPCR\b', 'P C R'),
    (r'\bCRISPR\b', 'crisper'),
    (r'\bATP\b', 'A T P'),
    (r'\bTMA\b', 'T M A'),
    (r'\bHIV\b', 'H I V'),
    (r'\bCO2\b', 'C O two'),
    (r'\bH2\b', 'H two'),
    (r'\bN2\b', 'N two'),
    (r'\bNH3\b', 'ammonia'),
    (r'\bNH4\+', 'ammonium'),
    (r'\bCH4\b', 'methane'),
    (r'\bpH\b', 'P H'),
    (r'\bvs\.?\b', 'versus'),
    (r'(\d+)\s?°C', r'\1 degrees Celsius'),
    (r'(\d+(\.\d+)?)\s?M\b', r'\1 molar'),
    (r'\bµm\b', 'micrometers'),
    (r'\boriT\b', 'origin of transfer, or ori T,'),
    (r'\btra genes\b', 'T R A genes'),
    (r'\bRecA\b', 'Rec A'),
    (r'\bFtsZ\b', 'Fts Z'),
    (r'\bSAR\b', 'S A R'),
    (r'\bWHO\b', 'W H O'),
    (r'\bCDC\b', 'C D C'),
    (r'\bTACK\b', 'tack'),
    (r'\bDPANN\b', 'D-pan'),
    (r'\bHAB(s)?\b', r'harmful algal bloom\1'),
    (r'\bGram-negative\b', 'Gram negative'),
    (r'\bGram-positive\b', 'Gram positive'),
    (r'\bGram \(\+\)', 'Gram positive'),
    (r'\bGram \(-\)', 'Gram negative'),
    (r'\bα\b', 'alpha'), (r'\bβ\b', 'beta'), (r'\bγ\b', 'gamma'), (r'\bδ\b', 'delta'),
    (r'\bε\b', 'epsilon'),
    (r'\bTaq\b', 'tack'),
    (r'\bPfu\b', 'P F U'),
    (r'\bSLG\b', 'learning guide'),
    (r'10\^-6', 'ten to the minus six'),
    (r'10\^-9', 'ten to the minus nine'),
    (r'\bisaw\b', 'ee-sao'),
    (r'\bpusô\b', 'poo-so'),
    (r'\bbugtok\b', 'boog-tok'),
    (r'\bsp\.', 'species'),
    (r'\bspp\.', 'species'),
    (r'—', ', '),
    (r'\*\*', ''),
]


def prep(text):
    s = text
    for pat, rep in PRON:
        s = re.sub(pat, rep, s)
    return s


_kokoro = None


def tts(text, length_scale=0.94):
    """Return path to cached 44.1k mono wav for text."""
    if ENGINE == 'kokoro':
        return tts_kokoro(text)
    return tts_piper(text, length_scale)


def tts_kokoro(text):
    global _kokoro
    s = prep(text)
    h = hashlib.sha1((s + KOKORO_VOICE + str(KOKORO_SPEED) + 'k1').encode()).hexdigest()[:16]
    out = os.path.join(CACHE, 'tts', 'k_' + h + '.wav')
    if os.path.exists(out):
        return out
    if _kokoro is None:
        from kokoro_onnx import Kokoro
        _kokoro = Kokoro(os.path.join(HERE, 'voices', 'kokoro-v1.0.onnx'),
                         os.path.join(HERE, 'voices', 'voices-v1.0.bin'))
    a, sr = _kokoro.create(s, voice=KOKORO_VOICE, speed=KOKORO_SPEED, lang='en-us')
    a = resample(np.asarray(a, dtype=np.float32), sr, SR)
    a = trim_silence(a)
    pk = np.abs(a).max() or 1
    write_wav(out, a / pk * 0.9)
    return out


def tts_piper(text, length_scale=0.94):
    global _voice
    s = prep(text)
    h = hashlib.sha1((s + str(length_scale) + VOICE_MODEL).encode()).hexdigest()[:16]
    out = os.path.join(CACHE, 'tts', h + '.wav')
    if os.path.exists(out):
        return out
    if _voice is None:
        from piper import PiperVoice
        _voice = PiperVoice.load(VOICE_MODEL)
    from piper import SynthesisConfig
    tmp = out + '.tmp.wav'
    with wave.open(tmp, 'wb') as wf:
        _voice.synthesize_wav(s, wf, syn_config=SynthesisConfig(length_scale=length_scale,
                                                                noise_scale=0.6,
                                                                noise_w_scale=0.75))
    data, sr = read_wav(tmp)
    os.remove(tmp)
    data = resample(data, sr, SR)
    data = trim_silence(data)
    write_wav(out, data)
    return out


def read_wav(path):
    with wave.open(path, 'rb') as wf:
        sr = wf.getframerate()
        n = wf.getnframes()
        ch = wf.getnchannels()
        raw = wf.readframes(n)
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a, sr


def write_wav(path, data, sr=SR, stereo=False):
    d = np.clip(data, -1, 1)
    pcm = (d * 32767).astype(np.int16)
    with wave.open(path, 'wb') as wf:
        wf.setnchannels(2 if stereo else 1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def resample(a, sr_in, sr_out):
    if sr_in == sr_out:
        return a
    n = int(len(a) * sr_out / sr_in)
    x_old = np.linspace(0, 1, len(a), endpoint=False)
    x_new = np.linspace(0, 1, n, endpoint=False)
    return np.interp(x_new, x_old, a).astype(np.float32)


def trim_silence(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(0.03 * SR))
    e = min(len(a), idx[-1] + int(0.08 * SR))
    return a[s:e]


def duration(path):
    a, sr = read_wav(path)
    return len(a) / sr


# ------------------------------------------------------------------ SFX
def _env(n, attack=0.002, decay=0.1):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / max(decay, 1e-4))
    return e.astype(np.float32)


def _noise(n, seed=0):
    return np.random.default_rng(seed).uniform(-1, 1, n).astype(np.float32)


def _lp(x, k=0.2):
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc)
        y[i] = acc
    return y


def make_sfx():
    S = {}
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    click = _noise(n, 1) * _env(n, 0.0005, 0.006)
    tone = np.sin(2 * np.pi * 2300 * t) * _env(n, 0.0005, 0.02) * 0.5
    tone2 = np.sin(2 * np.pi * 900 * t) * _env(n, 0.001, 0.03) * 0.5
    S['snap'] = (click * 0.8 + tone + tone2) * 0.7

    n = int(0.15 * SR)
    t = np.arange(n) / SR
    f = 500 + 900 * np.exp(-t * 30)
    S['pop'] = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.001, 0.05) * 0.7

    n = int(0.6 * SR)
    t = np.arange(n) / SR
    nz = _noise(n, 2)
    sweep = np.sin(np.pi * t / t[-1]) ** 2
    # crude band sweep: mix of lowpassed noise at changing amounts
    lp = _lp(nz, 0.08)
    S['whoosh'] = (lp * 3.0 * sweep) * 0.5

    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = 120 * np.exp(-t * 3) + 40
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.3)
    S['boom'] = (boom + _lp(_noise(n, 3), 0.05) * 2 * _env(n, 0.001, 0.12)) * 0.8

    n = int(1.4 * SR)
    t = np.arange(n) / SR
    bell = sum(np.sin(2 * np.pi * f0 * t) * amp for f0, amp in
               ((1318.5, 0.5), (2637, 0.25), (1975.5, 0.2), (3951, 0.08)))
    S['ding'] = bell * _env(n, 0.002, 0.45) * 0.6

    n = int(0.08 * SR)
    t = np.arange(n) / SR
    S['tick'] = (np.sin(2 * np.pi * 1800 * t) * 0.6 + _noise(n, 4) * 0.3) * _env(n, 0.0005, 0.012)

    n = int(1.2 * SR)
    t = np.arange(n) / SR
    f = np.where((t * 4).astype(int) % 2 == 0, 880, 660)
    S['siren'] = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.18 * np.minimum(1, (1.2 - t) * 4)

    n = int(0.35 * SR)
    S['stamp'] = (_lp(_noise(n, 5), 0.15) * 2.5 * _env(n, 0.001, 0.05) +
                  np.sin(2 * np.pi * 90 * np.arange(n) / SR) * _env(n, 0.001, 0.12)) * 0.8

    def notes(seq, dur=0.11, wave_='tri', vol=0.4):
        out = []
        for fr in seq:
            m = int(dur * SR)
            tt = np.arange(m) / SR
            if wave_ == 'tri':
                w = 2 * np.abs(2 * ((tt * fr) % 1) - 1) - 1
            else:
                w = np.sign(np.sin(2 * np.pi * fr * tt)) * 0.5
            out.append(w * _env(m, 0.002, dur * 0.8) * vol)
        return np.concatenate(out)

    S['check'] = notes([784, 1175], 0.09)
    S['quiz'] = notes([523, 659, 784, 1047, 784, 1047], 0.08, 'sq', 0.25)
    S['cheer'] = notes([523, 659, 784, 1047, 1319], 0.1, 'tri', 0.35)
    S['level'] = notes([392, 523, 659, 784, 1047], 0.09, 'sq', 0.22)
    return {k: v.astype(np.float32) for k, v in S.items()}


# ------------------------------------------------------------------ music
def make_music(seconds, seed=0, bpm=112, mood='bright'):
    """Original chiptune-ish loop: bass + plucks + hats. Returns mono array."""
    beat = 60 / bpm
    n = int(seconds * SR)
    out = np.zeros(n, dtype=np.float32)
    prog = {
        'bright': [(0, [0, 4, 7]), (7, [7, 11, 14]), (9, [9, 12, 16]), (5, [5, 9, 12])],
        'mystery': [(9, [9, 12, 16]), (5, [5, 9, 12]), (0, [0, 4, 7]), (7, [7, 11, 14])],
        'ocean': [(2, [2, 5, 9]), (7, [7, 11, 14]), (0, [0, 4, 7]), (9, [9, 12, 16])],
    }[mood]
    root = 48  # C3

    def mf(m):
        return 440 * 2 ** ((m - 69) / 12)

    bar = beat * 4
    t = 0.0
    i = 0
    rnd = np.random.default_rng(seed)
    arp_pat = [0, 1, 2, 1, 0, 2, 1, 2]
    while t < seconds:
        b, chord = prog[i % len(prog)]
        # bass: 8ths
        for k in range(8):
            st = int((t + k * beat / 2) * SR)
            m = int(beat / 2 * SR * 0.9)
            if st + m >= n:
                break
            tt = np.arange(m) / SR
            fr = mf(root - 12 + b + (12 if k % 4 == 3 else 0))
            w = 2 * np.abs(2 * ((tt * fr) % 1) - 1) - 1
            out[st:st + m] += w * _env(m, 0.003, 0.18) * 0.22
        # arp plucks: 16ths
        for k in range(16):
            st = int((t + k * beat / 4) * SR)
            m = int(beat / 4 * SR)
            if st + m >= n:
                break
            tt = np.arange(m) / SR
            note = root + 12 + chord[arp_pat[k % 8]] + (12 if k >= 8 else 0)
            fr = mf(note)
            w = np.sign(np.sin(2 * np.pi * fr * tt)) * 0.5 + np.sin(2 * np.pi * fr * 2 * tt) * 0.2
            out[st:st + m] += w * _env(m, 0.002, 0.05) * 0.06
        # hats + kick
        for k in range(8):
            st = int((t + k * beat / 2) * SR)
            m = int(0.04 * SR)
            if st + m >= n:
                break
            out[st:st + m] += _noise(m, int(rnd.integers(1e6))) * _env(m, 0.0005, 0.008) * 0.06
        for k in range(4):
            st = int((t + k * beat) * SR)
            m = int(0.18 * SR)
            if st + m >= n:
                break
            tt = np.arange(m) / SR
            f = 110 * np.exp(-tt * 25) + 45
            out[st:st + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(m, 0.001, 0.08) * 0.25
        t += bar
        i += 1
    return out


# ------------------------------------------------------------------ mix
def place(buf, clip, t, vol=1.0):
    st = int(t * SR)
    if st >= len(buf) or st < 0:
        return
    e = min(len(buf), st + len(clip))
    buf[st:e] += clip[:e - st] * vol


def envelope(a, fps, win=None):
    """Per-frame RMS 0..1 for mascot mouth."""
    hop = SR / fps
    nfr = int(len(a) / hop) + 1
    env = np.zeros(nfr, dtype=np.float32)
    for i in range(nfr):
        s = int(i * hop)
        seg = a[s:s + int(hop)]
        if len(seg):
            env[i] = math.sqrt(float(np.mean(seg * seg)))
    m = env.max() or 1
    return np.clip(env / (m * 0.6), 0, 1)
