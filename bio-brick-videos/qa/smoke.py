"""Fast smoke test: draw every scene at several times with fake beat durations.
Catches crashes and text overflow before a long render. usage: python qa/smoke.py 8 [outdir]"""
import importlib, os, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairo, engine
from engine import W, H, THEMES
mod = int(sys.argv[1]); outd = sys.argv[2] if len(sys.argv) > 2 else None
M = importlib.import_module(f'm{mod}')
bg = engine.make_background(THEMES[mod])
bad = 0
for i, s in enumerate(M.SCENES):
    s.sfx = []
    s.build_timeline([3.0] * len(s.beats))
    T = s.tl.total
    for k, f in enumerate((0.3, 0.6, 0.97)):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W // 2, H // 2)
        ctx = cairo.Context(surf); ctx.scale(0.5, 0.5)
        ctx.set_source_surface(bg); ctx.paint()
        try:
            s.draw(ctx, T * f - 0.8 * (f > 0.9))
        except Exception:
            bad += 1; print('CRASH scene', i, type(s).__name__); traceback.print_exc(limit=3); break
        if outd and k == 2:
            os.makedirs(outd, exist_ok=True); surf.write_to_png(f'{outd}/s{i:02d}.png')
print('scenes', len(M.SCENES), 'crashes', bad, 'overflow', sorted(set(engine.OVERFLOW_LOG)))
sys.exit(1 if bad or engine.OVERFLOW_LOG else 0)
