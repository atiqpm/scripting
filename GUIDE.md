# Complete Guide — Scripting Labs Explained in Very Easy Words

**Hamdard University — Islamabad Campus**

**Subject: Scripting for CyberSecurity**

This guide explains **everything** in this repository in very easy words:

- What the tools are and why we need three of them.
- What every line of the `auth.log` file means.
- What **every line of code** in both Python scripts does, and why.
- How the scripts think, step by step (dry run).
- What every line of the output means.
- Common mistakes and how to fix them.
- Exercises to practice further.
- Viva / interview questions with easy answers.
- A glossary of difficult words in simple language.

Read it slowly. You do not need to understand everything in one sitting.
First run the scripts, see the output, then come back and read the
explanation of the part you are curious about.

---

## Table of Contents

- [Part 0: The Three Tools — Why Did We Download All 3?](#part-0-the-three-tools--why-did-we-download-all-3)
- [Part 1: Understanding the Evidence — auth.log Line by Line](#part-1-understanding-the-evidence--authlog-line-by-line)
- [Part 2: Lab 1 Code Explained Line by Line](#part-2-lab-1-code-explained-line-by-line)
- [Part 3: Lab 1 Dry Run — Watching the Script Think](#part-3-lab-1-dry-run--watching-the-script-think)
- [Part 4: Lab 1 Output Explained](#part-4-lab-1-output-explained)
- [Part 5: Lab 2 Code Explained Line by Line](#part-5-lab-2-code-explained-line-by-line)
- [Part 6: Lab 2 Dry Run and Output Explained](#part-6-lab-2-dry-run-and-output-explained)
- [Part 7: Common Mistakes and Fixes](#part-7-common-mistakes-and-fixes)
- [Part 8: From Lab to Real Life](#part-8-from-lab-to-real-life)
- [Part 9: Practice Exercises with Hints](#part-9-practice-exercises-with-hints)
- [Part 10: Viva Questions with Easy Answers](#part-10-viva-questions-with-easy-answers)
- [Glossary — Difficult Words in Easy Language](#glossary--difficult-words-in-easy-language)

---

## Part 0: The Three Tools — Why Did We Download All 3?

Many beginners ask: "I installed VS Code. Why do I also need Python and a
Python extension? Are they not the same thing?"

They are **not** the same thing. Each tool has a different job.

### The Car Analogy

Think of a car:

| Tool | Car Part | Job |
|---|---|---|
| VS Code | Car body and dashboard | The place where you sit and steer |
| Python Engine | The engine under the hood | The thing that actually makes it run |
| Python Extension | Dashboard lights and indicators | Helps and warns the driver |

### 1. VS Code — The Editor

VS Code is where we **write and organize code**. It shows our files and
folders, colors the code so it is easy to read, and gives us a terminal at
the bottom. But VS Code alone cannot run Python code, just like a car body
without an engine cannot move.

### 2. Python Engine (Interpreter) — The Brain

The Python interpreter is the program that **reads our Python code and
executes it** (runs it). When we type `python investigation.py`, we are
telling the Python engine: "Please run the instructions written in this
file."

### 3. Python Extension — The Assistant

The Python extension lives inside VS Code. It provides syntax highlighting
(coloring), auto-complete suggestions, and error checking while we type.
It helps us write correct code faster, but it is not the engine itself.

### Folder Setup — Very Important

Both labs need this structure:

```text
cyberlab/                  (or the cloned "scripting" folder)
├── auth.log
├── investigation.py
└── invalid_user_investigation.py
```

Rules:

1. `auth.log` and the `.py` scripts must be in the **same folder**.
2. Open **that folder** in VS Code (File → Open Folder).
3. Run the script from the terminal inside VS Code:

```bash
python investigation.py
```

Why? Because in the code we write only the file name, `auth.log`, not its
full path. Python looks for it in the **current folder** (the folder where
the terminal is standing). If the file is not there, Python says
`FileNotFoundError`, which simply means: "I looked here, but I cannot find
that file."

---

## Part 1: Understanding the Evidence — auth.log Line by Line

Before writing code, a forensic analyst first understands the evidence.
Our evidence is `auth.log`, a text file with 15 lines. Each line is one
event that happened on the server.

Here is the complete file:

```text
Dec 11 08:10:01 server-core sshd[1041]: Accepted password for alice from 192.168.1.15 port 51220 ssh2
Dec 11 08:10:02 server-core sshd[1041]: pam_unix(sshd:session): session opened for user alice by (uid=0)
Dec 11 08:12:01 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
Dec 11 08:12:05 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
Dec 11 08:12:09 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
Dec 11 08:12:14 server-core sshd[1058]: Failed password for invalid user test from 203.0.113.77 port 40130 ssh2
Dec 11 08:12:20 server-core sshd[1060]: Failed password for root from 203.0.113.77 port 40144 ssh2
Dec 11 08:12:26 server-core sshd[1060]: Failed password for root from 203.0.113.77 port 40144 ssh2
Dec 11 08:13:02 server-core sshd[1071]: Failed password for invalid user oracle from 198.51.100.23 port 51002 ssh2
Dec 11 08:13:07 server-core sshd[1071]: Failed password for invalid user oracle from 198.51.100.23 port 51002 ssh2
Dec 11 08:13:15 server-core sshd[1074]: Failed password for postgres from 198.51.100.23 port 51018 ssh2
Dec 11 08:14:01 server-core sshd[1080]: Failed password for alice from 192.168.1.15 port 51310 ssh2
Dec 11 08:14:20 server-core sshd[1082]: Accepted password for alice from 192.168.1.15 port 51322 ssh2
Dec 11 08:15:00 server-core sudo:    alice : TTY=pts/0 ; PWD=/home/alice ; USER=root ; COMMAND=/usr/bin/systemctl status ssh
Dec 11 08:20:10 server-core sshd[1041]: pam_unix(sshd:session): session closed for user alice
```

### Anatomy of One Log Line

Take line 3:

```text
Dec 11 08:12:01 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
```

| Piece | Easy Meaning |
|---|---|
| `Dec 11` | The date: 11 December |
| `08:12:01` | The time: 8:12 AM and 1 second |
| `server-core` | The server's name (hostname) |
| `sshd` | The SSH service. SSH is used to log in to a server remotely |
| `[1055]` | Process ID. Every running program gets a number. This SSH attempt was handled by process 1055 |
| `Failed password` | The password was wrong, so login failed |
| `invalid user admin` | The username `admin` does not exist on this server |
| `from 203.0.113.77` | The attempt came from this IP address |
| `port 40122` | The temporary network port on the attacker's computer |
| `ssh2` | SSH protocol version 2 |

### The Story Inside the Log

Now let us read the log like a story:

**08:10 — Normal work begins.**
User `alice` logs in successfully from `192.168.1.15` (a private, internal
network address). Her session opens. This is normal, legitimate activity.

**08:12 — Attacker 1 starts probing.**
IP `203.0.113.77` tries to log in as `admin` three times. But `admin` does
not exist on this server, so the log says `invalid user admin`. Then it
tries `test`, which also does not exist. This is **username guessing**,
also called probing or enumeration.

**08:12 — Attacker 1 tries a real account.**
The same IP now tries `root`, the most powerful account on a Linux server,
two times with wrong passwords. This is dangerous: if `root` password
login is allowed and the password is weak, the attacker could take full
control.

**08:13 — Attacker 2 appears.**
IP `198.51.100.23` guesses `oracle` two times (does not exist), then tries
`postgres` once (a database account name). This looks like a second
attacker or a scanning tool.

**08:14 — A human mistake.**
`alice` fails once from her normal IP, then succeeds 19 seconds later.
This is most likely a typing mistake. Not every failed login is an attack.
Context matters.

**08:15 — Administrator work.**
`alice` uses `sudo` to run a command as root: checking the SSH service
status. `sudo` means "do this with administrator power." Analysts always
check sudo lines, because they show powerful actions.

**08:20 — Session ends.**
Alice's session closes. She logged out normally.

### Counting by Hand (Before Code)

A good analyst first understands what the answer should look like:

- Failed password lines: lines 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 = **10**
- Failed attempts from `203.0.113.77`: lines 3–8 = **6**
- Failed attempts from `198.51.100.23`: lines 9–11 = **3**
- Failed attempts from `192.168.1.15`: line 12 = **1**
- Invalid user attempts: lines 3, 4, 5, 6, 9, 10 = **6**
- Guessed usernames: `admin` ×3, `test` ×1, `oracle` ×2

So Lab 1's answer must be **203.0.113.77 with 6 attempts**, and Lab 2's
answer must be **203.0.113.77 with 4 invalid user attempts**. If the
script prints these answers, the script is working correctly. This habit —
knowing the expected answer before trusting the tool — is a core forensic
skill.

---

## Part 2: Lab 1 Code Explained Line by Line

Here is the complete Lab 1 script, `investigation.py`. After the code, we
explain every part in easy words.

```python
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
```

### Section A: The Docstring (Description at the Top)

```python
"""
Lab 1: The Suspicious Server Log Investigation
...
"""
```

- Text between triple quotes `""" ... """` at the top of a file is called a
  **docstring**. It is documentation, not executable code.
- It tells any reader: what is this script, and what are its tasks?
- Good habit: every script should start by explaining its purpose. Future
  you will thank present you.

### Section B: Imports — Bringing Our Tools

```python
import hashlib
import re
from collections import Counter
```

Think of imports as taking tools out of a toolbox before starting work.

- `import hashlib` — brings the **hashing tool**. We use it to calculate
  the SHA-256 fingerprint of the evidence file.
- `import re` — brings the **regular expression tool**. We use it to find
  IP addresses inside log lines. `re` is short for "regular expressions."
- `from collections import Counter` — brings only the **Counter tool**
  from the `collections` toolbox. Counter counts repeated values, like
  counting how many times each IP address appears.

All three are **built-in** Python modules. Built-in means they come with
Python itself. We do not need to install anything with `pip`.

### Section C: The File Name Variable

```python
file_name = "auth.log"
```

- A **variable** is a labeled box that stores a value. Here, the box named
  `file_name` stores the text `"auth.log"`.
- Why not write `"auth.log"` everywhere in the code? Because if the file
  name ever changes, we change it in **one place** only. This is clean,
  professional coding.
- Text values in Python are called **strings**, and they are written inside
  quotes.

### Section D: The `try` Block — "Try This, and If It Fails, Do Not Crash"

```python
try:
    ...
except FileNotFoundError:
    ...
```

- Everything indented under `try:` is the main work.
- If the file `auth.log` does not exist, Python raises an error named
  `FileNotFoundError`.
- Instead of crashing with a scary message, Python jumps to the `except`
  block at the bottom and prints a friendly message.
- Indentation (spaces at the start of lines) is very important in Python.
  It shows which lines belong to which block, like paragraphs in an essay.

### Section E: Hashing — The Digital Fingerprint

```python
sha256_hash = hashlib.sha256()
with open(file_name, "rb") as file:
    for chunk in iter(lambda: file.read(8192), b""):
        sha256_hash.update(chunk)
```

Line by line:

1. `sha256_hash = hashlib.sha256()`
   - Creates an empty SHA-256 "fingerprint machine" and stores it in the
     variable `sha256_hash`.
   - At this moment, no file data has been given to it yet.

2. `with open(file_name, "rb") as file:`
   - `open(...)` opens the file.
   - `"rb"` means **read binary**. Binary means raw bytes, exactly as stored
     on disk. For hashing, we must read the exact original bytes, because
     hashing is about proving the file is unchanged, byte for byte.
   - `as file` gives the opened file a nickname, `file`, so we can use it.
   - `with` guarantees the file is **closed automatically** when the block
     ends, even if an error happens in the middle. Forgetting to close
     files can lock them or waste resources. `with` is the safe habit.

3. `for chunk in iter(lambda: file.read(8192), b""):`
   - This reads the file in small pieces called **chunks**.
   - `file.read(8192)` reads up to 8192 bytes (8 KB) at a time.
   - `iter(..., b"")` means: keep reading chunks until a chunk is empty
     (`b""`), which means the file is finished.
   - `lambda` is a tiny unnamed function. Here it simply means "the action
     of reading the next chunk."
   - Why chunks? A real log file can be many gigabytes. Reading it all into
     memory at once could crash the computer. Reading in small pieces works
     for both tiny practice files and huge real evidence files. This is
     professional forensic scripting.

4. `sha256_hash.update(chunk)`
   - Feeds each chunk into the fingerprint machine.
   - After all chunks, the machine has seen the complete file.

### Section F: Printing the Hash

```python
print("[+] File kamyabi se khul gayi hai!\n")
print(f"[*] File SHA-256 Hash: {sha256_hash.hexdigest()}\n")
```

- `print(...)` shows text on the screen.
- `[+]` and `[*]` are status symbols commonly used in security tools:
  `[+]` means success, `[*]` means information, `[-]` means error.
- `\n` means "new line" — it adds an empty line for clean, readable output.
- The second line starts with `f"..."`. This is an **f-string**. Inside an
  f-string, anything in curly braces `{ }` is replaced by its value.
- `sha256_hash.hexdigest()` converts the fingerprint into readable text:
  64 characters made of digits `0-9` and letters `a-f`. That text is the
  SHA-256 hash we record in our investigation notes.

### Section G: Preparing the Counters

```python
print("[*] Searching for Failed Login Attempts & Attacker IPs...")

failed_attempts_count = 0
ip_list = []
```

- `failed_attempts_count = 0` — a number box starting at zero. Every time
  we find a failed attempt, we add 1 to it.
- `ip_list = []` — an empty **list**. A list is like a shopping list where
  we can keep adding items. Here, we will add the attacker IP address from
  every failed attempt. If the same IP attacks 6 times, it will appear in
  the list 6 times. Later, Counter will count those repetitions.

### Section H: Reading the Log Line by Line

```python
with open(file_name, "r", encoding="utf-8", errors="ignore") as file:
    for line in file:
        line = line.strip()
```

- This time we open with `"r"`, which means **read text**. Now we want to
  read human-readable lines, not raw bytes.
- `encoding="utf-8"` tells Python how to convert bytes into text
  characters. UTF-8 is the most common text encoding in the world.
- `errors="ignore"` means: if some strange byte cannot be decoded, skip it
  instead of crashing. Real logs sometimes contain damaged bytes; a robust
  script keeps going.
- `for line in file:` is a **loop**. It repeats the indented work once for
  every line in the file. Our file has 15 lines, so the loop body runs 15
  times. The variable `line` holds the current line each time.
- `line.strip()` removes extra spaces and the invisible newline character
  from the start and end of the line, so our printed alerts look clean.

Note: we open the file twice — once in binary mode for hashing, once in
text mode for analysis. That is normal and correct. Hashing needs exact
bytes; analysis needs readable text.

### Section I: Finding Failed Attempts

```python
if "Failed password" in line:
    print(f" -> Alert Found: {line}")
    failed_attempts_count += 1
```

- `if` means "check a condition." The condition is:
  `"Failed password" in line` — does this line contain the exact words
  `Failed password`?
- The `in` keyword checks whether one piece of text exists inside another.
- If yes, two things happen:
  1. We print the full line as an **alert**, so the analyst can see the
     evidence.
  2. `failed_attempts_count += 1` adds 1 to our counter. `+= 1` is short
     for "take the old value and add 1."
- If no (for example, an `Accepted password` line), nothing happens and
  the loop moves to the next line.

This simple text check is powerful because Linux SSH logs use consistent
wording. `Failed password` always means a failed password login.

### Section J: Extracting the IP Address with RegEx

```python
ip_match = re.search(r"from (\d{1,3}(?:\.\d{1,3}){3})", line)
if ip_match:
    ip_list.append(ip_match.group(1))
```

This is the most technical part, so let us go slowly.

- `re.search(pattern, line)` searches the line for a pattern.
- The pattern is `r"from (\d{1,3}(?:\.\d{1,3}){3})"`. The `r` before the
  quotes means **raw string**, which keeps backslashes as they are. RegEx
  patterns should almost always be raw strings.
- The pattern in easy pieces:
  - `from ` — first, find the word `from` followed by a space. In our log,
    the IP address always comes after the word `from`.
  - `(` ... `)` — a **capturing group**. It marks the part we want to keep:
    the IP address itself.
  - `\d` — means "one digit" (0–9).
  - `{1,3}` — means "between 1 and 3 times." So `\d{1,3}` means 1 to 3
    digits, like `7`, `77`, or `203`.
  - `(?:\.\d{1,3})` — a dot followed by 1 to 3 digits, like `.113`. The
    `?:` means "group this for repetition, but do not capture it
    separately." The backslash before the dot `\.` is important: in RegEx,
    a plain `.` means "any character," while `\.` means "a real dot."
  - `{3}` after that group — repeat the dot-and-digits part exactly 3
    times.
  - Together: digits, then (dot + digits) three times =
    `203.0.113.77`. That is exactly the shape of an IPv4 address:
    four numbers separated by three dots.

- `ip_match` stores the search result. If the pattern was found, it holds
  match information. If not found, it holds `None`, which means "nothing."
- `if ip_match:` checks: did we actually find an IP address? Only then do
  we continue. This prevents errors on strange lines.
- `ip_match.group(1)` gives us the captured part — group number 1 — which
  is the IP address text, for example `203.0.113.77`.
- `ip_list.append(...)` adds that IP address to the end of our list.

Honest limitation: this pattern checks the **shape** of an IP address, not
its full validity. For example, `999.999.999.999` has the right shape but
is not a real IP address, because each part must be between 0 and 255. For
a beginner lab this is acceptable, and the word `from` before the pattern
makes false matches very unlikely in SSH logs.

### Section K: The Final Summary

```python
print(f"\n[+] Total Failed Attempts Found: {failed_attempts_count}")

if ip_list:
    ip_counts = Counter(ip_list)
    top_ip, count = ip_counts.most_common(1)[0]
    print(f" -> Top Attacker IP Address: {top_ip}")
    print(f" -> Total Attempts from this IP: {count}")
else:
    print("[-] No IP addresses found in failed attempts.")
```

- First, print the total number of failed attempts.
- `if ip_list:` — in Python, a non-empty list is treated as "true" and an
  empty list as "false." So this means: "If we found at least one IP
  address, continue."
- `Counter(ip_list)` counts repetitions. If the list is
  `['203.0.113.77', '203.0.113.77', '198.51.100.23', ...]`, Counter
  produces something like
  `{'203.0.113.77': 6, '198.51.100.23': 3, '192.168.1.15': 1}`.
  This is called a **dictionary**: pairs of keys and values, here
  IP address → number of attempts.
- `ip_counts.most_common(1)` returns a list with the 1 most common item,
  like `[('203.0.113.77', 6)]`. The item inside is a **tuple**, a pair of
  values: (IP address, count).
- `[0]` takes the first item from that list: `('203.0.113.77', 6)`.
- `top_ip, count = ...` is **unpacking**: it splits the pair into two
  variables in one line. `top_ip` becomes `'203.0.113.77'` and `count`
  becomes `6`.
- Then we print both values clearly.
- `else:` handles the opposite case: the list was empty, meaning no failed
  attempts with IP addresses were found. We print a clear message instead
  of crashing.

### Section L: The Error Handler

```python
except FileNotFoundError:
    print(f"[-] Error: '{file_name}' file nahi mili!")
    print("    auth.log aur investigation.py ko same folder mein rakhen.")
```

- This block runs **only** if `auth.log` cannot be found.
- It prints a friendly Roman Urdu message: "File nahi mili" means "the file
  was not found," and the second line reminds the student to keep both
  files in the same folder.
- Professional tools explain errors in a way that helps the user fix the
  problem. A raw Python traceback does not help a beginner; this message
  does.


---

## Part 3: Lab 1 Dry Run — Watching the Script Think

A **dry run** means following the code by hand, line by line, pretending we
are the computer. It is the best way to truly understand a script.

First, the script hashes the file and prints:

```text
[+] File kamyabi se khul gayi hai!

[*] File SHA-256 Hash: bad9e86cd85ab18db99e15f894a18f32b911a4772ce5984c43cad70688db29ae

[*] Searching for Failed Login Attempts & Attacker IPs...
```

Then the loop reads each of the 15 lines. Here is what happens inside:

| Line | Contains "Failed password"? | Counter After | IP Added to List |
|---|---|---|---|
| 1. Accepted alice | No | 0 | — |
| 2. Session opened | No | 0 | — |
| 3. Failed invalid admin | Yes | 1 | 203.0.113.77 |
| 4. Failed invalid admin | Yes | 2 | 203.0.113.77 |
| 5. Failed invalid admin | Yes | 3 | 203.0.113.77 |
| 6. Failed invalid test | Yes | 4 | 203.0.113.77 |
| 7. Failed root | Yes | 5 | 203.0.113.77 |
| 8. Failed root | Yes | 6 | 203.0.113.77 |
| 9. Failed invalid oracle | Yes | 7 | 198.51.100.23 |
| 10. Failed invalid oracle | Yes | 8 | 198.51.100.23 |
| 11. Failed postgres | Yes | 9 | 198.51.100.23 |
| 12. Failed alice | Yes | 10 | 192.168.1.15 |
| 13. Accepted alice | No | 10 | — |
| 14. Sudo command | No | 10 | — |
| 15. Session closed | No | 10 | — |

After the loop:

- `failed_attempts_count` is **10**.
- `ip_list` contains 10 addresses:
  `203.0.113.77` six times, `198.51.100.23` three times, and
  `192.168.1.15` once.
- `Counter(ip_list)` produces:
  `{'203.0.113.77': 6, '198.51.100.23': 3, '192.168.1.15': 1}`
- `most_common(1)[0]` gives `('203.0.113.77', 6)`.
- So `top_ip = '203.0.113.77'` and `count = 6`.

The script's answer matches our hand calculation from Part 1. 

---

## Part 4: Lab 1 Output Explained

Full output:

```text
[+] File kamyabi se khul gayi hai!

[*] File SHA-256 Hash: bad9e86cd85ab18db99e15f894a18f32b911a4772ce5984c43cad70688db29ae

[*] Searching for Failed Login Attempts & Attacker IPs...
 -> Alert Found: Dec 11 08:12:01 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:05 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:09 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:14 server-core sshd[1055]: Failed password for invalid user test from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:20 server-core sshd[1060]: Failed password for root from 203.0.113.77 port 40144 ssh2
 -> Alert Found: Dec 11 08:12:26 server-core sshd[1060]: Failed password for root from 203.0.113.77 port 40144 ssh2
 -> Alert Found: Dec 11 08:13:02 server-core sshd[1071]: Failed password for invalid user oracle from 198.51.100.23 port 51002 ssh2
 -> Alert Found: Dec 11 08:13:07 server-core sshd[1071]: Failed password for invalid user oracle from 198.51.100.23 port 51002 ssh2
 -> Alert Found: Dec 11 08:13:15 server-core sshd[1074]: Failed password for postgres from 198.51.100.23 port 51018 ssh2
 -> Alert Found: Dec 11 08:14:01 server-core sshd[1080]: Failed password for alice from 192.168.1.15 port 51310 ssh2

[+] Total Failed Attempts Found: 10
 -> Top Attacker IP Address: 203.0.113.77
 -> Total Attempts from this IP: 6
```

Every alert line is copied exactly from `auth.log`. Always compare tool
output with the original evidence. Never trust a summary blindly; verify
it. That is a forensic habit.

Output structure, in four parts:

1. **File status check** — `[+] File kamyabi se khul gayi hai!`
   The file exists and opened successfully.
2. **Evidence integrity** — the SHA-256 hash. Record this in your notes
   before doing anything else.
3. **Log parsing and alerts** — every failed attempt line, printed in full,
   so the analyst sees the original evidence, not only numbers.
4. **Final incident summary** — total failed attempts, top attacker IP,
   and attempts from that IP. This is the answer to the investigation
   question.

---

## Part 5: Lab 2 Code Explained Line by Line

Lab 2 uses the same foundation as Lab 1: same imports, same hashing, same
file handling, same error handling. Only the investigation question
changes. Here is the complete script, `invalid_user_investigation.py`:

```python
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
```

### What Is the Same as Lab 1?

- The docstring structure.
- The three imports: `hashlib`, `re`, `Counter`.
- The `file_name` variable.
- The `try-except` safety structure.
- The complete hashing section. Evidence integrity always comes first, in
  every lab, every time. That repetition is intentional training.
- The IP extraction RegEx.
- The Counter ranking logic.

### What Is Different? Only Four Things

**Difference 1: A second list for usernames**

```python
invalid_attempts_count = 0
ip_list = []
username_list = []
```

Lab 2 answers two questions: which IP probed most, and which usernames
were guessed. So we keep two lists: one for IP addresses, one for guessed
usernames.

**Difference 2: A stricter condition with `and`**

```python
if "Failed password" in line and "invalid user" in line:
```

- `and` means **both** conditions must be true.
- The line must be a failed password attempt **and** it must mention
  `invalid user`.
- A failed attempt for a real user like `root` or `alice` is ignored in
  Lab 2, because Lab 2 is only about username guessing.

**Difference 3: Extracting the guessed username**

```python
user_match = re.search(r"invalid user (\S+)", line)
if user_match:
    username_list.append(user_match.group(1))
```

- The pattern looks for the words `invalid user ` followed by a capturing
  group `(\S+)`.
- `\S` means "any character that is **not** a space." Capital `S` is the
  opposite of small `s`, which means space.
- `+` means "one or more times." So `\S+` means one or more non-space
  characters — exactly one word, the username.
- For the line `... invalid user admin from ...`, the captured group is
  `admin`. We add it to `username_list`.

**Difference 4: Reporting guessed usernames**

```python
if username_list:
    guessed = Counter(username_list)
    print(f" -> Guessed Usernames: {dict(guessed)}")
```

- `Counter(username_list)` counts each guessed username, for example
  `{'admin': 3, 'test': 1, 'oracle': 2}`.
- `dict(guessed)` converts the Counter into a plain dictionary for clean
  printing.
- Knowing which usernames attackers guess helps defenders: never create
  accounts with predictable names like `admin` or `test`, and watch for
  these names in logs.

Also note the final check:

```python
if not ip_list:
    print("[-] No invalid user attempts found.")
```

`not` reverses true/false. `if not ip_list` means "if the list is empty."
It is another way to write the `else` idea from Lab 1.

---

## Part 6: Lab 2 Dry Run and Output Explained

The loop checks all 15 lines again, but now the condition is stricter:

| Line | Failed password? | Invalid user? | Both? | Action |
|---|---|---|---|---|
| 1. Accepted alice | No | No | No | Ignore |
| 2. Session opened | No | No | No | Ignore |
| 3. Failed invalid admin | Yes | Yes | Yes | Count 1, add 203.0.113.77, add admin |
| 4. Failed invalid admin | Yes | Yes | Yes | Count 2, add 203.0.113.77, add admin |
| 5. Failed invalid admin | Yes | Yes | Yes | Count 3, add 203.0.113.77, add admin |
| 6. Failed invalid test | Yes | Yes | Yes | Count 4, add 203.0.113.77, add test |
| 7. Failed root | Yes | No | No | Ignore (real user) |
| 8. Failed root | Yes | No | No | Ignore (real user) |
| 9. Failed invalid oracle | Yes | Yes | Yes | Count 5, add 198.51.100.23, add oracle |
| 10. Failed invalid oracle | Yes | Yes | Yes | Count 6, add 198.51.100.23, add oracle |
| 11. Failed postgres | Yes | No | No | Ignore (real user) |
| 12. Failed alice | Yes | No | No | Ignore (real user) |
| 13. Accepted alice | No | No | No | Ignore |
| 14. Sudo command | No | No | No | Ignore |
| 15. Session closed | No | No | No | Ignore |

Final values:

- `invalid_attempts_count` = **6**
- `ip_list` = 203.0.113.77 four times, 198.51.100.23 two times
- Top probing IP = **203.0.113.77** with **4** attempts
- `username_list` = admin, admin, admin, test, oracle, oracle
- Guessed usernames = `{'admin': 3, 'test': 1, 'oracle': 2}`

Full output:

```text
[+] File kamyabi se khul gayi hai!

[*] File SHA-256 Hash: bad9e86cd85ab18db99e15f894a18f32b911a4772ce5984c43cad70688db29ae

[*] Searching for Invalid User Attempts & Probing IPs...
 -> Alert Found: Dec 11 08:12:01 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:05 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:09 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
 -> Alert Found: Dec 11 08:12:14 server-core sshd[1058]: Failed password for invalid user test from 203.0.113.77 port 40130 ssh2
 -> Alert Found: Dec 11 08:13:02 server-core sshd[1071]: Failed password for invalid user oracle from 198.51.100.23 port 51002 ssh2
 -> Alert Found: Dec 11 08:13:07 server-core sshd[1071]: Failed password for invalid user oracle from 198.51.100.23 port 51002 ssh2
```

Final summary:

```text
[+] Total Invalid User Attempts Found: 6
 -> Top Probing IP Address: 203.0.113.77
 -> Total Invalid User Attempts from this IP: 4
 -> Guessed Usernames: {'admin': 3, 'test': 1, 'oracle': 2}
```

### The Combined Investigation Story

Lab 1 and Lab 2 together tell a complete story:

1. **203.0.113.77** first guessed usernames (`admin`, `test`) that do not
   exist. This is reconnaissance — exploring before attacking.
2. Then the same IP tried passwords against `root`, a real and powerful
   account.
3. A second IP, **198.51.100.23**, guessed `oracle` and tried `postgres`.
4. No attacker login succeeded in this log. The only successful logins
   belong to `alice` from the internal network.
5. Recommended response: block or rate-limit both attacker IPs, confirm
   root password login is disabled, prefer SSH keys, enable MFA where
   possible, and keep monitoring.

That is how small scripts support real incident analysis: evidence first,
counting second, story and response last.


---

## Part 7: Common Mistakes and Fixes

### Mistake 1: "File nahi mili" (FileNotFoundError)

**Cause:** `auth.log` is not in the same folder as the script, or the
terminal is standing in a different folder.

**Fix:**

1. Put `auth.log`, `investigation.py`, and
   `invalid_user_investigation.py` in one folder.
2. Open that folder in VS Code.
3. Run the script from VS Code's terminal.

To check where your terminal is standing, run `pwd` on Linux/macOS or
`cd` on Windows Command Prompt. To list files in the current folder, run
`ls` on Linux/macOS or `dir` on Windows.

### Mistake 2: The File Is Named `auth.log.txt`

**Cause:** Windows sometimes hides file extensions. When you create
`auth.log` in Notepad, it may secretly become `auth.log.txt`.

**Fix:** In Windows Explorer, enable **View → File name extensions**, then
rename the file to exactly `auth.log`. In VS Code, the file name is shown
fully, so creating the file inside VS Code avoids this problem.

### Mistake 3: `python` Is Not Recognized

**Cause:** Python is not installed, or it was installed without adding it
to the PATH environment variable.

**Fix:**

- Reinstall Python from python.org and tick **"Add Python to PATH"**.
- Or try the Windows launcher: `py investigation.py`.
- Or try `python3 investigation.py` on Linux/macOS.

### Mistake 4: Script Runs but Finds Zero Attempts

**Possible causes:**

- The log file is empty.
- The log is a Windows Event Log export or a website access log, which do
  not contain the words `Failed password`.
- The log uses different wording, for example `authentication failure`
  without `Failed password` lines.

**Fix:** Use the included `auth.log` first and confirm the expected
output. Then try other Linux SSH logs. Remember: the script searches for
exact text. Different log formats need different search patterns.

### Mistake 5: Hash Does Not Match the README

**Cause:** Your copy of `auth.log` is different. Even one extra space, one
changed letter, or a different line ending creates a completely different
hash. That is the whole point of hashing.

**Fix:** Download a fresh copy from the repository. Do not edit the
evidence file. If you want to experiment, edit a copy with a different
name.

### Mistake 6: IndentationError

**Cause:** Python uses indentation (spaces) to understand blocks. Mixing
tabs and spaces, or deleting spaces at the start of a line, breaks the
structure.

**Fix:** Use 4 spaces per level consistently. In VS Code, select the code
and check the indentation guides. The Python extension highlights many of
these problems.

### Mistake 7: Editing the Original Evidence

**Cause:** Opening a real log and accidentally saving changes destroys
evidence integrity. The hash will change, and the evidence can be
challenged.

**Fix:** Always follow the forensic order:

1. Hash the original.
2. Make a working copy.
3. Analyze only the copy.
4. Hash again at the end to prove nothing changed.

---

## Part 8: From Lab to Real Life

### Where Real Logs Live

| System | Location | Notes |
|---|---|---|
| Ubuntu / Debian | `/var/log/auth.log` | SSH and authentication events |
| CentOS / RedHat / Fedora / AlmaLinux | `/var/log/secure` | Same idea, different file name |
| Windows | Event Viewer → Windows Logs → Security | Event 4624 = success, 4625 = failure |
| Windows file | `C:\Windows\System32\winevt\Logs\Security.evtx` | Binary format, export before analysis |
| Windows OpenSSH | Event Viewer → Applications and Services Logs → OpenSSH → Operational | Or `C:\ProgramData\ssh\logs\sshd.log` if file logging is enabled |
| Shared web hosting | hPanel → Analytics → Access logs | Website visits only, not SSH logins |
| VPS with root/sudo | `/var/log/auth.log` or `/var/log/secure` | Full access, real investigation possible |

### Real Investigation Workflow

1. **Preserve:** Hash the original log immediately. Note the date, time,
   source system, and who provided the file. This record is part of the
   chain of custody.
2. **Copy:** Work only on a copy.
3. **Parse:** Run scripts like Lab 1 and Lab 2 to find failed attempts,
   invalid users, top attacker IPs, and guessed usernames.
4. **Check success:** The most important question is not "who failed?" but
   "did anyone succeed who should not have?" Search for
   `Accepted password` and `Accepted publickey` lines and verify each one.
5. **Check privilege:** Search for `sudo` lines. What powerful commands
   were run, by whom, and when?
6. **Build the timeline:** Put events in time order and tell the story:
   probing, password guessing, success or failure, actions after login.
7. **Respond:** Block or rate-limit attacker IPs, force password resets if
   needed, disable password login for root, prefer SSH keys, enable MFA,
   consider Fail2ban, and keep monitoring.
8. **Report:** Write findings in clear language: what happened, when, from
   where, what evidence proves it, and what was done about it. Include the
   hash so others can verify the evidence.

### Limitations of These Beginner Scripts

Honest limitations are part of professional work:

- The IP RegEx checks shape, not full validity (0–255 per part).
- Only IPv4 addresses are extracted, not IPv6.
- Only `Failed password` lines are counted. Other attack types, such as
  publickey failures or PAM authentication failures without that exact
  phrase, are not counted.
- The scripts analyze one file at a time and do not handle rotated or
  compressed logs like `auth.log.1` or `auth.log.2.gz`.
- Counting alone does not prove intent. Context, such as Alice's single
  typo, must be considered by a human analyst.

Knowing a tool's limits is as important as knowing how to run it.

---

## Part 9: Practice Exercises with Hints

### Exercise 1: Top 3 Attacker IPs

**Task:** Modify Lab 1 to print the top 3 IPs with their counts.

**Hint:** Change `most_common(1)` to `most_common(3)`. It returns a list of
pairs. Loop over the list:

```python
for ip, count in ip_counts.most_common(3):
    print(f" -> {ip}: {count} attempts")
```

### Exercise 2: Successful Logins

**Task:** Count `Accepted password` lines and list the users who logged in
successfully.

**Hint:** Check `if "Accepted password" in line:` and extract the username
with a RegEx like `r"Accepted password for (\S+)"`.

### Exercise 3: Failed Attempts per Username

**Task:** Find which username received the most failed attempts, including
real users like `root`.

**Hint:** Failed lines have two forms: `Failed password for root ...` and
`Failed password for invalid user admin ...`. Your RegEx must handle both.
One approach: search for `r"Failed password for (?:invalid user )?(\S+)"`.
The `(?:invalid user )?` part means "the words invalid user, optionally."

### Exercise 4: Export a CSV Report

**Task:** Save failed attempts to `report.csv` with columns for the full
line and the IP address.

**Hint:** Open a second file in write mode `"w"` and write lines like:

```python
report.write(f"{ip},{line}\n")
```

Remember to write a header row first, such as `ip_address,log_line`.

### Exercise 5: Your Own Scenario

**Task:** Create a new log file, for example `my_auth.log`, with your own
story: a different attacker IP, different usernames, one successful
attacker login. Predict the answers by hand, then run a modified script
and verify.

**Hint:** Change `file_name` in the script, or rename your file to
`auth.log` in a separate practice folder. Never overwrite the original
evidence file.

### Exercise 6: Combined Incident Summary

**Task:** Combine Lab 1 and Lab 2 into one script that prints: hash, total
failed attempts, top attacker IP, total invalid user attempts, top probing
IP, guessed usernames, and successful logins.

**Hint:** Read the file once and collect all counters in a single loop.
This is how real tools grow: small correct pieces combined carefully.

---

## Part 10: Viva Questions with Easy Answers

**Q1. What is scripting?**
Writing a small program to automate a repetitive task. Here, Python
automates checking log lines so we do not read thousands of lines by eye.

**Q2. What is `auth.log`?**
The authentication log on Ubuntu/Debian Linux, stored at
`/var/log/auth.log`. It records login activity, including SSH successes
and failures.

**Q3. Why calculate the SHA-256 hash before investigating?**
To prove evidence integrity. The hash is the file's digital fingerprint.
If the hash is the same later, the file was not changed.

**Q4. What does `hashlib` do?**
It is Python's built-in hashing module. We use `hashlib.sha256()` to
calculate the SHA-256 fingerprint.

**Q5. Why open the file in `"rb"` mode for hashing?**
Because hashing must use the exact original bytes. `"rb"` means read
binary. Text mode could change line endings on some systems.

**Q6. Why read the file in chunks?**
So very large log files can be hashed without loading everything into
memory at once. It works for small and huge files.

**Q7. What does `with open()` do?**
It opens the file and guarantees it is closed automatically when the block
ends, even if an error occurs.

**Q8. What is the purpose of `try-except`?**
To handle errors gracefully. If `auth.log` is missing, we print a friendly
message instead of crashing.

**Q9. What is a regular expression?**
A pattern for searching text. We use it to extract IP addresses and
usernames from log lines with the `re` module.

**Q10. Explain the IP RegEx.**
`from (\d{1,3}(?:\.\d{1,3}){3})` means: find the word "from", then capture
1–3 digits followed by three groups of dot-plus-digits. That matches the
shape of an IPv4 address like `203.0.113.77`.

**Q11. What does `Counter` do?**
It counts repetitions. Given a list of IPs, it tells us how many times
each IP appears. `most_common(1)` returns the top one.

**Q12. What does `invalid user` mean?**
The username does not exist on the server. Repeated invalid user attempts
usually mean an attacker is guessing usernames, called probing or
enumeration.

**Q13. What is the difference between Lab 1 and Lab 2?**
Lab 1 counts all failed password attempts and finds the top attacker IP.
Lab 2 counts only invalid user attempts, finds the top probing IP, and
lists guessed usernames.

**Q14. Where are authentication logs on Windows?**
In Event Viewer under Windows Logs → Security. Event ID 4624 is a
successful logon and 4625 is a failed logon. There is normally no
`auth.log` text file on Windows.

**Q15. Why can we not get `auth.log` from shared hosting?**
Because it is a system-level file managed by the hosting company. Shared
hosting gives website access logs, which record website visits, not SSH
login attempts. A VPS with root/sudo access is needed for the real file.

**Q16. What should an analyst do after finding the top attacker IP?**
Check whether any login succeeded, check sudo activity, build a timeline,
block or rate-limit the IP, strengthen authentication (SSH keys, MFA,
disable root password login), and write a clear report with the evidence
hash.

**Q17. What are the limitations of these scripts?**
They count only `Failed password` lines, extract only IPv4 addresses, check
IP shape rather than full validity, and analyze one uncompressed file at a
time. Human context is still required.

---

## Glossary — Difficult Words in Easy Language

| Word | Easy Meaning |
|---|---|
| Authentication | Proving who you are, usually with username and password |
| Authorization | What you are allowed to do after logging in |
| Brute force | Trying many passwords again and again until one works |
| Chain of custody | Record of who handled evidence, when, and how |
| Chunk | A small piece of a file read at one time |
| Counter | A Python tool that counts repeated values |
| Dictionary | Python data type of key-value pairs, like IP → count |
| Docstring | Description text at the top of a Python file |
| Encoding | Rules for converting bytes into text characters |
| Enumeration / probing | Guessing usernames or exploring a system before attacking |
| Evidence integrity | Proof that evidence was not changed |
| Exception | An error event in Python, handled with `try-except` |
| Forensics | Scientific investigation of digital evidence |
| Hash / SHA-256 | A fixed-length digital fingerprint of a file |
| Hostname | The name of a computer or server |
| Invalid user | A username that does not exist on the system |
| IP address | A number identifying a device on a network, like 203.0.113.77 |
| List | An ordered collection of items in Python |
| Log | A record of events, written automatically by a system |
| Loop | Code that repeats work, here once per log line |
| MFA | Multi-factor authentication: password plus another proof |
| Parsing | Reading structured meaning from text, piece by piece |
| Port | A numbered network doorway used by a connection |
| Process ID (PID) | A number identifying a running program |
| RegEx | Regular expression: a pattern for searching text |
| Root | The most powerful administrator account on Linux |
| Script | A small program that automates a task |
| Session | The period between login and logout |
| SSH | Secure Shell: encrypted remote login to a server |
| sshd | The SSH service program that accepts remote logins |
| String | Text data in Python, written in quotes |
| sudo | Running a command with administrator power on Linux |
| Tuple | A fixed pair/group of values, like (IP, count) |
| Variable | A named box that stores a value |

---

## Final Words

You started with a story: someone attacked a server at night. You protected
the evidence with a hash, let Python read the log, counted the failures,
found the attacker, and uncovered the username guessing that came before
the password attacks.

That is scripting for cybersecurity: small, clear programs that turn raw
logs into answers an analyst can act on.

Keep practicing. Change the log, change the questions, and always verify
the tool's answer against the evidence with your own eyes.
