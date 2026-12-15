import sys

#C1: no log file name given when running the script
if len(sys.argv) < 2:
    print("No log file given")
    print("Usage, python login_checker.py login_log.txt")
    sys.exit(1)

file_name = sys.argv[1]

#C2: following log file does not exist
try:
    with open(file_name, "r") as f:
        lines = f.readlines()
except FileNotFoundError:
    print("File not found, please recheck")
    sys.exit(1)

#C3: log file is empty
if "".join(lines).strip() == "":
    print("Error, log file is empty")
    sys.exit(1)

failed_counts = {}
line_number = 0

#Counting the failed logins for each ip 
for line in lines:
    line_number += 1
    parts = line.split()

    #C4: skip broken lines that do not have 5 parts
    if len(parts) != 5:
        print("Warning, skipping broken line", line_number)
        continue

    result = parts[2]
    ip = parts[4]

    #C4: skip lines where the result is not SUCCESS or FAILED
    if result != "SUCCESS" and result != "FAILED":
        print("Warning, skipping broken line", line_number)
        continue

    #add one to the ip's count if the login failed
    if result == "FAILED":
        if ip in failed_counts:
            failed_counts[ip] += 1
        else:
            failed_counts[ip] = 1

#no failed logins found in the whole file
if len(failed_counts) == 0:
    print("No failed logins found")
    sys.exit(0)

#print each ip and flag the ones with 3 or more failed logins
print()
print("Failed logins per IP")
for ip in failed_counts:
    count = failed_counts[ip]
    if count >= 3:
        print(ip, "-", count, "failed, FLAGGED possible brute-force attack")
    else:
        print(ip, "-", count, "failed")