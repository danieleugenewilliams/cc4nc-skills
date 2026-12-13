#!/usr/bin/env bash
# Move new receipts from the drop zones into processing/<name>/.
#
# Drop zones are inbox/ plus any folder that has the same name as a ledger in ledger/
# (ledger/business.csv makes business/ a drop zone; ledger/rental-maple.csv makes
# rental-maple/ one). Ledgers without a folder are skipped.
#
# Pass the tax-year folder's path:  bash <skill folder>/scripts/drain.sh /path/to/taxes-2026
# (or run it from inside the tax-year folder with no argument).
#
# Rules, each learned the hard way:
#   - Never overwrite. Scanners reuse names like Scan.pdf; a second one becomes Scan-2.pdf.
#   - Skip hidden files (.DS_Store and friends), so they never wake anything up.
#   - Leave a file whose size is still changing. A large PDF can still be copying in.
# Prints how many files it moved and how many it left because they were still copying.
# Exits 0 even when there is nothing to move.
set -euo pipefail

ROOT="${1:-$PWD}"
cd "$ROOT"

size_of() {
    # Linux uses -c %s; macOS and BSD use -f %z. Try -c first: on Linux, -f means
    # "filesystem status" and prints changing free-space numbers before it fails.
    local s
    if s="$(stat -c %s "$1" 2>/dev/null)"; then echo "$s"
    elif s="$(stat -f %z "$1" 2>/dev/null)"; then echo "$s"
    else echo -1; fi
}

move_unique() {
    local src="$1" dir="$2" base stem ext dest n
    base="$(basename "$src")"
    dest="$dir/$base"
    if [ ! -e "$dest" ]; then mv "$src" "$dest"; return; fi
    stem="${base%.*}"; ext="${base##*.}"
    [ "$stem" = "$base" ] && ext=""
    n=2
    while :; do
        if [ -n "$ext" ]; then dest="$dir/${stem}-${n}.${ext}"; else dest="$dir/${base}-${n}"; fi
        [ -e "$dest" ] || break
        n=$((n + 1))
    done
    mv "$src" "$dest"
}

shopt -s nullglob
zones=(inbox)
for csv in ledger/*.csv; do
    name="$(basename "$csv" .csv)"
    case "$name" in *-use) continue ;; esac   # a short-term rental's day log, not a ledger
    zones+=("$name")
done

moved=0
waiting=0
for zone in "${zones[@]}"; do
    [ -d "$zone" ] || continue
    mkdir -p "processing/$zone"
    for f in "$zone"/*; do
        b="$(basename "$f")"
        [ "${b#.}" != "$b" ] && continue
        [ -f "$f" ] || continue
        s1="$(size_of "$f")"; sleep 1; s2="$(size_of "$f")"
        if [ "$s1" != "$s2" ]; then waiting=$((waiting + 1)); continue; fi
        move_unique "$f" "processing/$zone"
        moved=$((moved + 1))
    done
done
echo "moved $moved, still copying $waiting"
