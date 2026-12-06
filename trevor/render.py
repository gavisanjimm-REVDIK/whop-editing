#!/usr/bin/env python3
"""Usage: python3 trevor/render.py [v1 v2 ...] [--preview] [--4k]   -> out/trevor/<name>.mp4"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import render
from specs import SPECS

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", "trevor")

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    preview = "--preview" in sys.argv
    if "--4k" in sys.argv:
        os.environ["TL_UHD"] = "1"
    os.makedirs(OUT, exist_ok=True)
    for k in args or list(SPECS):
        spec = SPECS[k]()
        t = time.time()
        path = os.path.join(OUT, spec["name"] + ("_4k" if os.environ.get("TL_UHD") == "1" else "") + ".mp4")
        d = render(spec, path, preview=preview)
        print(f"{k}: {d:.2f}s -> {path}  ({time.time() - t:.0f}s)", flush=True)
