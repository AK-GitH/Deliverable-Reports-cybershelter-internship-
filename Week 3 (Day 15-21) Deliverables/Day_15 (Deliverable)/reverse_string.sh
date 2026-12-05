#!/bin/bash

set -euo pipefail

reverse_string() {
    local input="$1"
    local reversed=""
    local i
    for (( i=${#input}-1; i>=0; i-- )); do
        reversed+="${input:i:1}"
    done
    echo "$reversed"
}

text="$*"

if [[ -z "$text" ]]; then
    echo "Error: no text given." >&2
    echo "Usage: $0 <text>" >&2
    exit 1
fi

echo "Original: $text"
echo "Reversed: $(reverse_string "$text")"

#One edge case: text given as several words without quotes is joined and fully reversed, instead of only the first word being reversed.
