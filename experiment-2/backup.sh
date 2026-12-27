#!/usr/bin/env bash
set -u
mkdir -p backup || exit 1
copied=0
for file in *.txt; do
    [[ -f "$file" ]] || continue
    if [[ -e "backup/$file" ]]; then
        printf 'Skipped: %s (exists)\n' "$file"
        continue
    fi
    if ! cp -- "$file" "backup/$file"; then
        printf 'Copy failed: %s\n' "$file" >&2
        exit 1
    fi
    printf 'Copied: %s\n' "$file"
    ((copied += 1))
done
printf 'Files copied: %d\n' "$copied"
