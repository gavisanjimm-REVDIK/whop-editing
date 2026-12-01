#!/usr/bin/env python3
"""Render a 9:16 YouTube Short / TikTok / Reel built for retention.

Structure every clip follows:
  0-1s    HOOK      big text at the top, on screen from frame 1 (no fade-in)
  middle  BEATS     timed pop-up lines that make people wait ("wait for it 👀")
  payoff  REPLAY    optional slow-mo replay of the shot (segment suffix @0.5)
  end     CTA       comment / follow line for the last seconds, no fade-out so it loops

Footage fills the frame. Vertical footage is cropped to fit; wide footage sits in the
middle over a blurred copy of itself (change with --fit).

Example:
  python3 make_short.py --input footage/trickshot.mp4 \
      --seg 0-6 --seg 4.5-6@0.5 \
      --hook "POV: you're trying to beat your friends 💀" \
      --beat "2-4.5|wait for it 👀" \
      --cta "Could you make this? 👇" \
      --out out/bg01.mp4
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"  # only renders at size 109
W, H = 1080, 1920


def to_seconds(t):
    s = 0.0
    for p in str(t).split(":"):
        s = s * 60 + float(p)
    return s


def probe(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height",
        "-of", "json", path])
    streams = json.loads(out)["streams"]
    v = next(s for s in streams if s["codec_type"] == "video")
    return v["width"], v["height"], any(s["codec_type"] == "audio" for s in streams)


# ---------- text with emoji ----------

def is_emoji(ch):
    o = ord(ch)
    return (0x1F000 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or 0x2B00 <= o <= 0x2BFF
            or o in (0x200D, 0xFE0F, 0x2194, 0x2195, 0x231A, 0x231B, 0x23F0, 0x23F3))


def runs(text):
    """Split into (is_emoji, chunk) runs."""
    out = []
    for ch in text:
        e = is_emoji(ch)
        if out and out[-1][0] == e:
            out[-1][1] += ch
        else:
            out.append([e, ch])
    return out


class TextStyle:
    def __init__(self, size, stroke):
        self.size = size
        self.stroke = stroke
        self.font = ImageFont.truetype(FONT, size)
        self.efont = ImageFont.truetype(EMOJI_FONT, 109)
        self.escale = size * 1.1 / 109

    def _t(self, chunk):
        # outlined text eats the gaps between words; widen them
        return chunk.replace(" ", " \u2009") if self.stroke else chunk

    def width(self, text):
        w = 0
        for e, chunk in runs(text):
            if e:
                w += self.efont.getlength(chunk) * self.escale
            else:
                w += self.font.getlength(self._t(chunk))
        return w + 2 * self.stroke

    def wrap(self, text, max_w):
        lines, cur = [], ""
        for word in text.split():
            trial = f"{cur} {word}".strip()
            if cur and self.width(trial) > max_w:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        if cur:
            lines.append(cur)
        # don't leave one short word alone on the last line
        if len(lines) > 1 and len(lines[-1].split()) == 1 and len(lines[-2].split()) > 2:
            moved = lines[-2].rsplit(" ", 1)
            if self.width(f"{moved[1]} {lines[-1]}") <= max_w:
                lines[-2], lines[-1] = moved[0], f"{moved[1]} {lines[-1]}"
        return lines

    def draw_line(self, canvas, line, cx, y, fill):
        d = ImageDraw.Draw(canvas)
        x = cx - self.width(line) / 2 + self.stroke
        asc = self.font.getmetrics()[0]
        for e, chunk in runs(line):
            if e:
                tmp = Image.new("RGBA", (int(self.efont.getlength(chunk)) + 20, 140), (0, 0, 0, 0))
                ImageDraw.Draw(tmp).text((0, 0), chunk, font=self.efont, embedded_color=True)
                tmp = tmp.resize((round(tmp.width * self.escale), round(tmp.height * self.escale)),
                                 Image.LANCZOS)
                canvas.alpha_composite(tmp, (round(x), round(y + asc * 0.12)))
                x += self.efont.getlength(chunk) * self.escale
            else:
                d.text((x, y), self._t(chunk), font=self.font, fill=fill,
                       stroke_width=self.stroke, stroke_fill="black")
                x += self.font.getlength(self._t(chunk))


def text_png(path, text, size, y_center, max_w=940, fill="white", stroke=None, box=None):
    """Full-frame transparent PNG with centred, wrapped text. box=(rgba) draws a pill behind it."""
    st = TextStyle(size, stroke if stroke is not None else max(4, size // 9))
    lines = st.wrap(text, max_w)
    line_h = round(size * 1.22)
    total = line_h * len(lines)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y = y_center - total / 2
    if box:
        bw = max(st.width(l) for l in lines) + 70
        ImageDraw.Draw(img).rounded_rectangle(
            ((W - bw) / 2, y - 24, (W + bw) / 2, y + total + 24), radius=28, fill=box)
    for line in lines:
        st.draw_line(img, line, W / 2, y, fill)
        y += line_h
    img.save(path)


# ---------- render ----------

def parse_seg(sg):
    speed = 1.0
    if "@" in sg:
        sg, sp = sg.split("@")
        speed = float(sp)
    s, e = (to_seconds(x) for x in sg.split("-"))
    return s, e, speed


def atempo_chain(speed):
    parts, s = [], speed
    while s < 0.5:
        parts.append("atempo=0.5")
        s /= 0.5
    while s > 2.0:
        parts.append("atempo=2.0")
        s /= 2.0
    parts.append(f"atempo={s:.4f}")
    return ",".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True)
    ap.add_argument("--seg", action="append", required=True,
                    help="START-END[@SPEED] in seconds or M:SS; repeat to join in order. "
                         "@0.5 = half-speed replay")
    ap.add_argument("--hook", required=True, help="hook text, on screen from frame 1")
    ap.add_argument("--hook-until", type=float, help="hide the hook after N seconds (default: whole clip)")
    ap.add_argument("--beat", action="append", default=[],
                    help="'START-END|TEXT' timed line mid-screen (times are in the OUTPUT clip)")
    ap.add_argument("--cta", help="end line, e.g. 'Could you make this? 👇'")
    ap.add_argument("--sub", default="Subscribe for more ⛳",
                    help="small line under the CTA ('' to hide)")
    ap.add_argument("--cta-secs", type=float, default=2.5)
    ap.add_argument("--handle", default="", help="small handle at the bottom, e.g. @bucketgolfclips")
    ap.add_argument("--fit", choices=["auto", "fill", "blur"], default="auto",
                    help="fill = crop to 9:16; blur = whole frame over blurred copy; auto picks by shape")
    ap.add_argument("--mute", action="store_true", help="drop the original audio")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    segs = [parse_seg(s) for s in a.seg]
    # seek near the first cut instead of decoding the whole (long) source
    seek = max(min(s for s, _, _ in segs) - 2, 0)
    span = max(e for _, e, _ in segs) - seek + 1
    segs = [(s - seek, e - seek, sp) for s, e, sp in segs]
    dur = sum((e - s) / sp for s, e, sp in segs)
    sw, sh, has_audio = probe(a.input)
    audio = has_audio and not a.mute
    fit = a.fit if a.fit != "auto" else ("fill" if sh / sw >= 1.2 else "blur")

    os.makedirs(os.path.dirname(os.path.abspath(a.out)) or ".", exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        # overlays: (png, start, end)
        ovs = []
        p = os.path.join(tmp, "hook.png")
        text_png(p, a.hook, 74, 330)
        ovs.append((p, 0, a.hook_until or dur))
        for i, b in enumerate(a.beat):
            t, txt = b.split("|", 1)
            s, e = (to_seconds(x) for x in t.split("-"))
            p = os.path.join(tmp, f"beat{i}.png")
            text_png(p, txt, 64, 1330, fill="black", stroke=0, box=(255, 255, 255, 240))
            ovs.append((p, s, e))
        if a.cta:
            p = os.path.join(tmp, "cta.png")
            text_png(p, a.cta, 66, 1480, fill="white", stroke=0, box=(230, 30, 40, 245))
            ovs.append((p, max(dur - a.cta_secs, 0), dur))
            if a.sub:
                p = os.path.join(tmp, "sub.png")
                text_png(p, a.sub, 44, 1590, stroke=4)
                ovs.append((p, max(dur - a.cta_secs, 0), dur))
        if a.handle:
            p = os.path.join(tmp, "handle.png")
            text_png(p, a.handle, 36, 1770, fill=(255, 255, 255, 220), stroke=3)
            ovs.append((p, 0, dur))

        f, labels = [], ""
        for i, (s, e, sp) in enumerate(segs):
            f.append(f"[0:v]trim={s}:{e},setpts=(PTS-STARTPTS)/{sp},fps=30[v{i}]")
            labels += f"[v{i}]"
            if audio:
                f.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,{atempo_chain(sp)}[a{i}]")
                labels += f"[a{i}]"
        f.append(f"{labels}concat=n={len(segs)}:v=1:a={int(audio)}[cv]" + ("[ca]" if audio else ""))

        if fit == "fill":
            f.append(f"[cv]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
                     f"crop={W}:{H},setsar=1[base]")
        else:
            f.append("[cv]split[c1][c2]")
            f.append(f"[c1]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                     f"gblur=sigma=40,eq=brightness=-0.18[bg]")
            f.append(f"[c2]scale={W}:-2:flags=lanczos,setsar=1[fg]")
            f.append("[bg][fg]overlay=0:(H-h)/2-40[base]")

        cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{seek:.3f}", "-t", f"{span:.3f}", "-i", a.input]
        last = "base"
        for j, (png, s, e) in enumerate(ovs, start=1):
            cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", png]
            fade = "" if s == 0 else f",fade=t=in:st={s:.2f}:d=0.12:alpha=1"
            f.append(f"[{j}:v]format=rgba{fade}[o{j}]")
            f.append(f"[{last}][o{j}]overlay=0:0:enable='between(t,{s:.2f},{e:.2f})'[b{j}]")
            last = f"b{j}"
        f.append(f"[{last}]format=yuv420p[v]")

        cmd += ["-filter_complex", ";".join(f), "-map", "[v]"]
        if audio:
            cmd += ["-map", "[ca]", "-c:a", "aac", "-b:a", "192k"]
        cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "17", "-r", "30",
                "-movflags", "+faststart", "-t", f"{dur:.3f}", a.out]
        subprocess.run(cmd, check=True)
    print(f"wrote {a.out} ({dur:.1f}s, {fit})")


if __name__ == "__main__":
    sys.exit(main())
