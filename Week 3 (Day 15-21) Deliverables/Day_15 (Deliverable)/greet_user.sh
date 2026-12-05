#!/bin/bash

set -euo pipefail

name="${USER:-}"
if [[ -z "$name" ]]; then
    name="$(whoami)"
fi

echo "Hello $name, Welcome!"

#One edge case: if $USER is missing (like in  containers or services), it will use whoami instead of printing an empty name.
