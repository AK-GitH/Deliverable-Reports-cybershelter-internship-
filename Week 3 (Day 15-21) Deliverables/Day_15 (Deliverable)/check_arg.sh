#!/bin/bash

set -euo pipefail

target="${1:-}"

if [[ -z "$target" ]]; then
    echo "Error: no target given." >&2
    echo "Usage: $0 <target>" >&2
    exit 1
fi

echo "Target received: $target"

#if no argument (or an empty one) is given, it prints an error with usage and exits with code 1, instead of set -u crashing.
