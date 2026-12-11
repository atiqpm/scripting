# Scripting — Python Labs for Cybersecurity Log Analysis

Python scripting labs for digital forensics and server log investigation.
Each lab starts with evidence integrity (SHA-256 hashing) and then uses
Python to parse authentication logs and identify suspicious activity.

> The included `auth.log` is a **synthetic practice log** created for
> learning. It does not contain real server data. Attacker addresses use
> documentation IP ranges (203.0.113.0/24 and 198.51.100.0/24).

## Lab 1: The Suspicious Server Log Investigation

**Scenario:** Someone attempted unauthorized access to the main server last
night. The admin provided the `auth.log` file.

**Tasks:**

1. Calculate the SHA-256 hash of `auth.log` before investigating, so the
   evidence integrity can be proven later.
2. Write/run a Python script to find which IP address attempted the most
   failed password logons.

**Run:**

```bash
python investigation.py
```

**Expected result with the included log:**

- Total failed attempts: **10**
- Top attacker IP: **203.0.113.77** (6 attempts)

## Lab 2: The Invalid User Account Probe Investigation

**Scenario:** Before launching full attacks, an attacker was probing the
server by guessing usernames that do not exist.

**Tasks:**

1. Calculate the SHA-256 hash of `auth.log`.
2. Find which IP address attempted the most **invalid user** logons, and
   which usernames were guessed.

**Run:**

```bash
python invalid_user_investigation.py
```

**Expected result with the included log:**

- Total invalid user attempts: **6**
- Top probing IP: **203.0.113.77** (4 attempts)
- Guessed usernames: `admin`, `test`, `oracle`

## Concepts Covered

- Digital evidence integrity with SHA-256 hashing (`hashlib`)
- Python file handling with `with open()` and `try-except`
- Log parsing with regular expressions (`re`)
- Frequency analysis with `collections.Counter`
- Linux authentication logs: `/var/log/auth.log` (Ubuntu/Debian),
  `/var/log/secure` (CentOS/RedHat/Fedora)
- Windows authentication logs: Event Viewer → Windows Logs → Security
  (Event ID 4624 = successful logon, 4625 = failed logon)

## Setup

You need three tools:

1. **VS Code** — the editor where you write and organize code.
2. **Python Engine (interpreter)** — runs the script.
3. **Python Extension for VS Code** — syntax highlighting and error checking.

Keep `auth.log` and the `.py` scripts in the **same folder**, open that
folder in VS Code, and run the script from the terminal. If the files are
in different folders, Python will raise `FileNotFoundError`.

## Files

| File | Purpose |
|---|---|
| `auth.log` | Synthetic practice authentication log |
| `investigation.py` | Lab 1 — failed password attempts and top attacker IP |
| `invalid_user_investigation.py` | Lab 2 — invalid user probing and guessed usernames |
