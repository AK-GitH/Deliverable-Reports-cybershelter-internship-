#!/bin/bash

TARGET=$1

#C1: no target given, show how to use it and stop
if [ -z "$TARGET" ]; then
    echo "Usage, ./recon.sh <target>"
    exit 1
fi

NOW=$(date +%Y-%m-%d_%H-%M)

BASE_DIR="$HOME/w3/day16"
OUTDIR="$BASE_DIR/recon_output/${TARGET}_${NOW}"
LOGFILE="$BASE_DIR/recon.log"

STATUS="SUCCESS"

#the 3 asked tools
run_whois() {
    whois "$TARGET" > "$OUTDIR/whois.txt" 2>&1
}

run_dig() {
    dig "$TARGET" > "$OUTDIR/dig.txt" 2>&1
}

run_nmap() {
    nmap -F "$TARGET" > "$OUTDIR/nmap.txt" 2>&1
}

#runs everything in order
main() {
    mkdir -p "$OUTDIR"
    echo "Checking $TARGET"

    #C2: if any tool fails, mark the run as failed
    run_whois || STATUS="FAILURE"
    run_dig || STATUS="FAILURE"
    run_nmap || STATUS="FAILURE"

    echo "$NOW $TARGET $STATUS" >> "$LOGFILE"
    echo "Done, $STATUS, results in $OUTDIR"
}

main
