#!/bin/bash

set -euo pipefail

ips=("8.8.8.8" "1.1.1.1" "192.168.56.250")

for ip in "${ips[@]}"; do
    if ping -c 1 -W 1 "$ip" &> /dev/null; then
        echo "$ip is UP"
    else
        echo "$ip is DOWN (no reply)"
    fi
done

#One edge case: an IP that does not reply is reported as DOWN and the loop continues, instead of set -e stopping the script.
