#!/usr/bin/env bash
# Build clip specs from the transcript, then render every Aspire x IShowSpeed short into out/aspire/
set -euo pipefail
cd "$(dirname "$0")"
python3 tools/build_specs.py > /dev/null
for spec in clips/*.json; do
  name=$(basename "$spec" .json)
  echo "== $name"
  python3 make_short.py "$spec" --out "../out/aspire/$name.mp4" 2>&1 | grep -v -E "^\s*shot|^frame="
done
