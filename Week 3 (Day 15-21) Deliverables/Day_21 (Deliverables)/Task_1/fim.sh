#!/bin/bash
set -euo pipefail

#what to do, ss or check
MODE="${1:-}"

#which folder to watch
FOLDER="${2:-}"

#C1: mode or folder missing
if [ -z "$MODE" ] || [ -z "$FOLDER" ]; then
    echo "Usage, ./fim.sh ss|check <folder>"
    exit 1
fi

#C2: folder does not exist
if [ ! -d "$FOLDER" ]; then
    echo "$FOLDER, no such folder"
    exit 1
fi

#turn the folder into a full path so ss and check always match
FOLDER=$(realpath "$FOLDER")

#saved hashes go outside the watched folder
HASH_DIR="$HOME/fim"
HASH_FILE="$HASH_DIR/$(basename "$FOLDER")_hashes.txt"
 
#cmd for scanning the folder and saving every file's hash
if [ "$MODE" = "ss" ]; then
    mkdir -p "$HASH_DIR"
    find "$FOLDER" -type f -exec sha256sum {} + > "$HASH_FILE"
    COUNT=$(wc -l < "$HASH_FILE")
    echo "Saved hashes of $COUNT files to $HASH_FILE"
    exit 0
fi

#cmd to compare the folder against the saved hashes
if [ "$MODE" = "check" ]; then

    #C3: check run before ss
    if [ ! -f "$HASH_FILE" ]; then
        echo "Error, no saved hashes found, run ss first"
        exit 1
    fi

    CHANGES=0

    #changed and deleted files, go through every saved line
    while read -r OLD_HASH FILE; do
        if [ ! -f "$FILE" ]; then
            echo "DELETED   $FILE"
            CHANGES=$((CHANGES + 1))
        else
            NEW_HASH=$(sha256sum "$FILE" | cut -d " " -f1)
            if [ "$NEW_HASH" != "$OLD_HASH" ]; then
                echo "MODIFIED  $FILE"
                CHANGES=$((CHANGES + 1))
            fi
        fi
    done < "$HASH_FILE"

    #new files, any file now that is not in the saved list
    SAVED=$(cut -c67- "$HASH_FILE")
    while read -r FILE; do
        if ! grep -qxF -- "$FILE" <<< "$SAVED"; then
            echo "NEW       $FILE"
            CHANGES=$((CHANGES + 1))
        fi
    done < <(find "$FOLDER" -type f)

    #final result
    if [ "$CHANGES" -eq 0 ]; then
        echo "No changes found"
    else
        echo "$CHANGES change(s) found"
    fi
    exit 0
fi

echo "Usage, ./fim.sh ss|check <folder>"
exit 1
