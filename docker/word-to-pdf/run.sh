#!/bin/sh
# Converts a DOCX file to a PDF file next to it with the running word-to-pdf service.
set -eu

usage() {
  echo "usage: $0 <input.docx> [--body-font sans|serif]" >&2
  exit 2
}

input= body_font=sans
while [ $# -gt 0 ]; do
  case "$1" in
    --body-font) [ $# -ge 2 ] || usage; body_font=$2; shift 2 ;;
    -*) usage ;;
    *) [ -z "$input" ] || usage; input=$1; shift ;;
  esac
done
case "$body_font" in sans|serif) ;; *) usage ;; esac
case "$input" in *.docx) ;; *) usage ;; esac
[ -r "$input" ] || { echo "cannot read: $input" >&2; exit 1; }

compose=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)/compose.yaml
if [ -z "$(docker compose -f "$compose" ps --quiet --status running word-to-pdf)" ]; then
  echo "word-to-pdf is not running. Start it with:" >&2
  echo "  docker compose -f $compose up --detach --wait word-to-pdf" >&2
  exit 1
fi

output=${input%.docx}.pdf
partial=$(mktemp)
trap 'rm -f "$partial"' EXIT
docker compose -f "$compose" exec -T word-to-pdf \
  python3 /opt/dev-rules/tools/word-to-pdf/convert.py --body-font "$body_font" \
  < "$input" > "$partial"
# Overwriting in place keeps the inode. Colima can lose sight of a file that is replaced by renaming.
cat "$partial" > "$output"
echo "$output"
