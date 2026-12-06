#!/usr/bin/env bash
# Render the queued set (default: every v5 clip) in 4K, once, into out/aspire/
#   ./render_set.sh                 all clips whose spec has "style": "v5"
#   ./render_set.sh 19_find_me_250k 20_million_one_week
set -euo pipefail
cd "$(dirname "$0")"
python3 tools/build_specs.py > /dev/null
names=("$@")
if [ ${#names[@]} -eq 0 ]; then
  mapfile -t names < <(grep -l '"style": "v5"' clips/*.json | xargs -n1 basename | sed 's/\.json$//')
fi
for name in "${names[@]}"; do
  echo "== $name"
  python3 make_short.py "clips/$name.json" --out "../out/aspire/$name.mp4" 2>&1 | grep -v -E "^\s*shot|^frame="
done
