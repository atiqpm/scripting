"""
Lab 1: The Suspicious Server Log Investigation

Tasks:
1. Calculate the SHA-256 hash of auth.log (evidence integrity).
2. Find all failed password attempts.
3. Identify the IP address with the most failed attempts.
"""

import hashlib
import re
from collections import Counter

file_name = "auth.log"

try:
    # 1. Hashing: file ka digital fingerprint nikalna (binary chunks mein,
    #    taake bari files bhi memory full kiye baghair hash ho jayen)
    sha256_hash = hashlib.sha256()
    with open(file_name, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256_hash.update(chunk)

    print("[+] File kamyabi se khul gayi hai!\n")
    print(f"[*] File SHA-256 Hash: {sha256_hash.hexdigest()}\n")

    # 2. Parsing & Analysis: failed attempts aur attacker IPs dhoondna
    print("[*] Searching for Failed Login Attempts & Attacker IPs...")

    failed_attempts_count = 0
    ip_list = []

    with open(file_name, "r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            line = line.strip()
            if "Failed password" in line:
                print(f" -> Alert Found: {line}")
                failed_attempts_count += 1

                ip_match = re.search(r"from (\d{1,3}(?:\.\d{1,3}){3})", line)
                if ip_match:
                    ip_list.append(ip_match.group(1))

    print(f"\n[+] Total Failed Attempts Found: {failed_attempts_count}")

    if ip_list:
        ip_counts = Counter(ip_list)
        top_ip, count = ip_counts.most_common(1)[0]
        print(f" -> Top Attacker IP Address: {top_ip}")
        print(f" -> Total Attempts from this IP: {count}")
    else:
        print("[-] No IP addresses found in failed attempts.")

except FileNotFoundError:
    print(f"[-] Error: '{file_name}' file nahi mili!")
    print("    auth.log aur investigation.py ko same folder mein rakhen.")
