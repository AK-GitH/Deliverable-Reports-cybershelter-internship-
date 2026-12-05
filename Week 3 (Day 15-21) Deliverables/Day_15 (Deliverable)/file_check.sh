#!/bin/bash

set -euo pipefail

if [[ $# -eq 0 ]]; then
    echo "Usage: $0 <filename>" >&2
    exit 1
fi

file="$1"

if [[ -d "$file" ]]; then
    echo "Error: '$file' is a directory, not a file." >&2
    exit 1
fi

if [[ ! -f "$file" ]]; then
    echo "Error: '$file' not found." >&2
    exit 1
fi

size="$(stat -c %s "$file")"
echo "'$file' exists and is $size bytes."

#One edge case: if a directory is given instead of file, it reports that its a directory instead of wrongly stating "not found".
