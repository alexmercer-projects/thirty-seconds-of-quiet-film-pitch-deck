#!/bin/sh
# Print the deck to a 16:9 PDF, one slide per page, with headless Chrome.
set -e
DIR=$(cd "$(dirname "$0")/.." && pwd)
google-chrome --headless=new --no-sandbox --disable-gpu --virtual-time-budget=4000 \
  --no-pdf-header-footer --print-to-pdf="$DIR/Thirty-Seconds-of-Quiet-pitch-deck-DEMO.pdf" "file://$DIR/index.html" 2>/dev/null
pdfinfo "$DIR/Thirty-Seconds-of-Quiet-pitch-deck-DEMO.pdf" | grep -E "Pages|Page size"
