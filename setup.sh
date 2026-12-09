#!/bin/bash
# One-time setup for the content graphics kit. Safe to run again any time.
#   bash setup.sh
# Checks Python 3 and Google Chrome, installs the two Python packages the kit uses, and renders a test card.
set -uo pipefail
cd "$(dirname "$0")"
ok=1

echo "Checking Python 3..."
if ! command -v python3 >/dev/null 2>&1; then
  echo "  MISSING: Python 3. On a Mac, run: xcode-select --install   (then run this again)"; ok=0
else
  python3 --version
fi

echo "Checking Google Chrome..."
CH=$(python3 -c "import sys; sys.path.insert(0,'kit'); import cardkit; print(cardkit.CHROME or '')" 2>/dev/null)
if [ -z "$CH" ]; then
  echo "  MISSING: Google Chrome. Install it from https://www.google.com/chrome/ (then run this again)"; ok=0
else
  echo "  found: $CH"
fi

[ $ok = 1 ] || { echo; echo "Setup not finished: fix the MISSING items above."; exit 1; }

echo "Installing Python packages (Pillow, yt-dlp)..."
python3 -m pip install --user --quiet --upgrade -r requirements.txt 2>/dev/null \
  || python3 -m pip install --user --quiet --upgrade --break-system-packages -r requirements.txt \
  || { echo "  pip install failed"; exit 1; }

echo "Rendering a test card..."
T=$(mktemp -d)
python3 - "$T" <<'EOF' || { echo "  test render failed"; exit 1; }
import os, sys
sys.path.insert(0, "kit")
import vizkit as V
ch = V.channel("UCUyDOdBWhC1MCxEjC46d-zw")   # Alex Hormozi, cached
body = V.chan(ch["name"], ch["avatar"], size=120, font=60)
V.build(sys.argv[1], body, story="Setup check: a test card renders.", data={"test": True}, shows="setup test")
assert os.path.getsize(os.path.join(sys.argv[1], "graphic.png")) > 50000
assert os.path.exists(os.path.join(sys.argv[1], "graphic-phone.png"))
EOF
rm -rf "$T"

date > .setup-ok
echo
echo "All set. Ask Claude for a graphic, or type /graphic and paste your post."
