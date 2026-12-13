#!/usr/bin/env bash
# Move new receipts from the drop zones (business/, medical/) into processing/<type>/.
#
# Run from the tax-year folder, or pass its path:  scripts/drain.sh /path/to/taxes-2026
#
# Rules, each learned the hard way:
#   - Never overwrite. Scanners reuse names like Scan.pdf; a second one becomes Scan-2.pdf.
#   - Skip hidden files (.DS_Store and friends), so they never wake anything up.
#   - Leave a file whose size is still changing. A large PDF can still be copying in.
# Prints how many files it moved. Exits 0 even when there is nothing to move.
set -euo pipefail

ROOT="${1:-$PWD}"
cd "$ROOT"

size_of() {
    # macOS and BSD use -f %z; Linux uses -c %s.
    stat -f %z "$1" 2>/dev/null || stat -c %s "$1" 2>/dev/null || echo -1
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

moved=0
shopt -s nullglob
for type in business medical; do
    [ -d "$type" ] || continue
    mkdir -p "processing/$type"
    for f in "$type"/*; do
        b="$(basename "$f")"
        [ "${b#.}" != "$b" ] && continue
        [ -f "$f" ] || continue
        s1="$(size_of "$f")"; sleep 1; s2="$(size_of "$f")"
        [ "$s1" = "$s2" ] || continue
        move_unique "$f" "processing/$type"
        moved=$((moved + 1))
    done
done
echo "moved $moved"
