#!/usr/bin/env bash
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
SOURCE="docs/EXAM_STUDY_BOOKLET.md"
OUTPUT="docs/EXAM_STUDY_BOOKLET.pdf"
PREAMBLE="docs/pdf/exam-booklet-preamble.tex"
test -s "$SOURCE"
test -s "$PREAMBLE"
fc-match -f '%{family}\n' Amiri | grep -qi 'Amiri'
pandoc "$SOURCE" \
  --from=markdown+tex_math_dollars+raw_tex \
  --standalone \
  --toc \
  --toc-depth=2 \
  --pdf-engine=xelatex \
  --include-in-header="$PREAMBLE" \
  --metadata title="جزوه جامع مرور آزمون محاسبات" \
  --metadata lang=fa-IR \
  --variable papersize=a4 \
  --output="$OUTPUT"
test -s "$OUTPUT"
printf 'PDF_CREATED=%s\n' "$OUTPUT"
sha256sum "$OUTPUT"
