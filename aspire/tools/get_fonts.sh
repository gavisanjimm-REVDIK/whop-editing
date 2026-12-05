#!/bin/sh
# LEMON MILK by Marsnev (donationware: free for personal use, commercial use asks a donation; see READ_ME.txt)
set -e
d="$(dirname "$0")/../assets/fonts/lemonmilk"
mkdir -p "$d"
tmp="$(mktemp -d)"
curl -sSL -o "$tmp/lemon_milk.zip" "https://dl.dafont.com/dl/?f=lemon_milk"
python3 -I -c "import zipfile,sys; z=zipfile.ZipFile(sys.argv[1]); [z.extract(n, sys.argv[2]) for n in ('LEMONMILK-Bold.otf','LEMONMILK-BoldItalic.otf','READ_ME.txt')]" "$tmp/lemon_milk.zip" "$d"
rm -rf "$tmp"
ls "$d"
