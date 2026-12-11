"""
Lab 2: The Invalid User Account Probe Investigation

Tasks:
1. Calculate the SHA-256 hash of auth.log (evidence integrity).
2. Find all "invalid user" login attempts (username guessing / probing).
3. Identify the IP address probing the most invalid usernames.
"""

import hashlib
import re
from collections import Counter

file_name = "auth.log"

try:
    # 1. Hashing: file ka digital fingerprint nikalna
    sha256_hash = hashlib.sha256()
    with open(file_name, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256_hash.update(chunk)

    print("[+] File kamyabi se khul gayi hai!\n")
    print(f"[*] File SHA-256 Hash: {sha256_hash.hexdigest()}\n")

    # 2. Parsing & Analysis: invalid user attempts aur probing IPs dhoondna
    print("[*] Searching for Invalid User Attempts & Probing IPs...")

    invalid_attempts_count = 0
    ip_list = []
    username_list = []

    with open(file_name, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            line = line.strip()
            if "Failed password" in line and "invalid user" in line:
                print(f" -> Alert Found: {line}")
                invalid_attempts_count += 1

                ip_match = re.search(r"from (\d{1,3}(?:\.\d{1,3}){3})", line)
                if ip_match:
                    ip_list.append(ip_match.group(1))

                user_match = re.search(r"invalid user (\S+)", line)
                if user_match:
                    username_list.append(user_match.group(1))

    print(f"\n[+] Total Invalid User Attempts Found: {invalid_attempts_count}")

    if ip_list:
        ip_counts = Counter(ip_list)
        top_ip, count = ip_counts.most_common(1)[0]
        print(f" -> Top Probing IP Address: {top_ip}")
        print(f" -> Total Invalid User Attempts from this IP: {count}")

    if username_list:
        guessed = Counter(username_list)
        print(f" -> Guessed Usernames: {dict(guessed)}")

    if not ip_list:
        print("[-] No invalid user attempts found.")

except FileNotFoundError:
    print(f"[-] Error: '{file_name}' file nahi mili!")
    print("    auth.log aur script ko same folder mein rakhen.")
