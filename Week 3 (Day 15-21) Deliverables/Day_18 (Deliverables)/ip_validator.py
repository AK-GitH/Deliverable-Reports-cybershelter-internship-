import argparse
import ipaddress
import os
import sys

#reads the command-line options
def get_args():
    parser = argparse.ArgumentParser(description="Validate IP addresses from a file, one per line")
    parser.add_argument("--file", required=True, help="path to the text file of IP addresses")
    return parser.parse_args()

#ip_address() raises ValueError for anything that is not an actual IPv4 or IPv6 address
def is_valid_ip(text):
    try:
        ipaddress.ip_address(text)
        return True
    except ValueError:
        return False

def main():
    args = get_args()

    #C1: file does not exist, so show a clear error
    if not os.path.exists(args.file):
        print(f"Error, file '{args.file}' not found")
        sys.exit(1)

    #C2: a folder was given instead of a file, which open() cannot read
    if os.path.isdir(args.file):
        print(f"Error, '{args.file}' is a folder, not a file")
        sys.exit(1)

    valid = []
    invalid = []

    #with open() closes the file automatically when the block ends
    with open(args.file, "r") as f:
        for line in f:

            #C3: remove spaces and the newline, and skip blank lines so they are not counted as invalid
            ip = line.strip()
            if ip == "":
                continue

            if is_valid_ip(ip):
                valid.append(ip)
            else:
                invalid.append(ip)

    #C4: file exists but has no IPs in it
    if len(valid) == 0 and len(invalid) == 0:
        print(f"Error, '{args.file}' is empty")
        sys.exit(1)

    #print the report
    print(f"Valid IPs ({len(valid)}):")
    for ip in valid:
        print(f"  {ip}")

    print(f"Invalid entries ({len(invalid)}):")
    for ip in invalid:
        print(f"  {ip}")

    print(f"Total checked: {len(valid) + len(invalid)}")


if __name__ == "__main__":
    main()