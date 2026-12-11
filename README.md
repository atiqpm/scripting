<p align="center">
  <img src="assets/hamdard-university-logo.png" alt="Hamdard University Logo" width="220">
</p>

<h1 align="center">Hamdard University</h1>

<p align="center">
  <strong>Islamabad Campus</strong>
</p>

<p align="center">
  <strong>Subject: Scripting for CyberSecurity</strong>
</p>

---

# Scripting — Python Labs for Cybersecurity Log Analysis

Welcome. This repository teaches **Python scripting for cybersecurity and
digital forensics** in very easy words, step by step.

You will learn how a security analyst investigates a server login attack:

1. First, protect the evidence with a **SHA-256 hash**.
2. Then, read the server log file with **Python**.
3. Find the **failed login attempts**.
4. Find the **attacker IP address** that tried the most times.
5. Find the IP address that was **guessing usernames that do not exist**.

No previous forensic experience is needed. If you can open a folder in
VS Code and type one command in a terminal, you can do these labs.

> **Important:** The included `auth.log` is a **synthetic practice log**.
> It was created only for learning. It is not a real server log, and it
> does not contain any real person's data. The attacker IP addresses use
> special documentation ranges (`203.0.113.0/24` and `198.51.100.0/24`)
> that are reserved for examples and training.

---

## Table of Contents

- [What Is This Repository?](#what-is-this-repository)
- [Who Is This For?](#who-is-this-for)
- [What You Will Learn](#what-you-will-learn)
- [Quick Start](#quick-start)
- [Repository Structure](#repository-structure)
- [Lab 1: The Suspicious Server Log Investigation](#lab-1-the-suspicious-server-log-investigation)
- [Lab 2: The Invalid User Account Probe Investigation](#lab-2-the-invalid-user-account-probe-investigation)
- [Understanding the auth.log File](#understanding-the-authlog-file)
- [Main Concepts in Easy Words](#main-concepts-in-easy-words)
- [Where Do Real Log Files Come From?](#where-do-real-log-files-come-from)
- [Safety and Ethics](#safety-and-ethics)
- [Troubleshooting](#troubleshooting)
- [Full Guide](#full-guide)
- [Practice Exercises](#practice-exercises)

---

## What Is This Repository?

This is a **scripting** repository. Scripting means writing a small program
that automates a repetitive task, so the computer does the boring checking
work for you.

Imagine a server log with 10,000 lines. Checking every line by eye is slow
and easy to get wrong. A Python script can read all 10,000 lines in less
than a second, find every failed login, extract every attacker IP address,
count them, and tell you the most dangerous one.

That is exactly what the scripts in this repository do.

This repository contains **two complete labs**:

| Lab | Name | Main Question It Answers |
|---|---|---|
| Lab 1 | The Suspicious Server Log Investigation | Which IP address made the most failed password attempts? |
| Lab 2 | The Invalid User Account Probe Investigation | Which IP address guessed the most usernames that do not exist? |

Both labs use the same practice log file, `auth.log`, so you can see how
one piece of evidence can answer different investigation questions.

---

## Who Is This For?

This repository is for:

- Cybersecurity students learning scripting.
- Digital forensics students learning log analysis.
- Python beginners who want a real security use case, not only theory.
- Teachers who want a ready-made classroom lab with expected answers.
- Anyone who wants to understand how failed SSH login attacks look in a log.

---

## What You Will Learn

After finishing both labs, you will understand:

1. **Digital evidence integrity** — why we calculate a SHA-256 hash before
   starting an investigation.
2. **Python file handling** — how to open and read a file safely with
   `with open()`.
3. **Error handling** — how `try-except` stops your program from crashing
   when a file is missing.
4. **Log parsing** — how to search inside unstructured log lines.
5. **Regular expressions (RegEx)** — how to extract an IP address from a
   long log line using the `re` module.
6. **Frequency analysis** — how `collections.Counter` counts repeated
   values and finds the most common one.
7. **Threat identification** — how to decide which IP address is the top
   attacker and why.
8. **Username probing** — why `invalid user` attempts are an early warning
   sign of an attack.

---

## Quick Start

### Step 1: Download the repository

Option A — clone with Git:

```bash
git clone https://github.com/atiqpm/scripting.git
cd scripting
```

Option B — download as ZIP:

1. Open this repository on GitHub.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Extract the ZIP file.
5. Open the extracted folder.

### Step 2: Check Python is installed

```bash
python --version
```

On some Linux/macOS systems, use:

```bash
python3 --version
```

### Step 3: Run Lab 1

```bash
python investigation.py
```

### Step 4: Run Lab 2

```bash
python invalid_user_investigation.py
```

That is all. No extra libraries need to be installed, because both scripts
use only Python's built-in modules: `hashlib`, `re`, and `collections`.

---

## Repository Structure

```text
scripting/
├── assets/
│   └── hamdard-university-logo.png  <- Hamdard University logo
├── README.md                        <- You are reading this file
├── GUIDE.md                         <- Very detailed, line-by-line guide
├── auth.log                         <- Synthetic practice log file
├── investigation.py                 <- Lab 1 script
├── invalid_user_investigation.py    <- Lab 2 script
└── .gitignore                       <- Ignores Python cache files
```

Keep `auth.log` and the `.py` scripts in the **same folder**. The scripts
look for a file named exactly `auth.log` in the current folder. If the log
file is somewhere else, Python will show a `FileNotFoundError`.

---

## Lab 1: The Suspicious Server Log Investigation

### The Story

Imagine you are working as a **Cybersecurity Forensic Analyst** in an IT
company. This morning, the server administrator reported that last night,
someone attempted unauthorized access to the main server. The admin has
provided you with a log file named `auth.log`.

### Your Two Tasks

**Task 1 — Evidence Integrity**

Before starting the investigation, calculate the **SHA-256 hash** of the
`auth.log` file. A hash is like a digital fingerprint of the file. If
anyone later claims that you changed the evidence, you can calculate the
hash again. If the hash is the same, the file was not changed. If even one
character in the file changes, the hash becomes completely different.

**Task 2 — Log Parsing and Analysis**

Write (or run) a Python script to analyze the file and find out **which IP
address attempted the most failed password logons**.

### How to Run

```bash
python investigation.py
```

### Expected Result

With the included practice log, you should get:

```text
[+] Total Failed Attempts Found: 10
 -> Top Attacker IP Address: 203.0.113.77
 -> Total Attempts from this IP: 6
```

### How to Understand the Result

- There were **10 failed password attempts** in total.
- The IP address **203.0.113.77** made **6** of those attempts, more than
  any other IP address.
- So, **203.0.113.77 is the top attacker IP** in this log.
- A second IP, **198.51.100.23**, made 3 failed attempts.
- One failed attempt came from **192.168.1.15**, which is also the address
  of a successful legitimate login by user `alice`. That single failure
  looks like a normal typing mistake, not an attack. A good analyst does
  not only count failures; a good analyst also checks the context.

### SHA-256 Hash of the Included Log

```text
bad9e86cd85ab18db99e15f894a18f32b911a4772ce5984c43cad70688db29ae
```

If your script prints this same hash, your copy of `auth.log` is identical
to the original file in this repository.

---

## Lab 2: The Invalid User Account Probe Investigation

### The Story

Today, the security team reported that before launching full attacks, an
attacker was **probing** the server by guessing system usernames that do
not even exist. The admin has provided the same log file, `auth.log`.

Probing means the attacker is testing and exploring. Common guessed
usernames are `admin`, `test`, `oracle`, `root`, and `postgres`. When the
log says `invalid user`, it means that username does not exist on the
server.

### Your Two Tasks

**Task 1 — Evidence Integrity**

Calculate the SHA-256 hash of `auth.log` before investigating, exactly as
in Lab 1.

**Task 2 — Log Parsing and Analysis**

Find out **which IP address attempted the most invalid user logons**, and
which usernames were guessed.

### How to Run

```bash
python invalid_user_investigation.py
```

### Expected Result

```text
[+] Total Invalid User Attempts Found: 6
 -> Top Probing IP Address: 203.0.113.77
 -> Total Invalid User Attempts from this IP: 4
 -> Guessed Usernames: {'admin': 3, 'test': 1, 'oracle': 2}
```

### How to Understand the Result

- There were **6 invalid user attempts** in total.
- **203.0.113.77** made **4** of them, so it is the top probing IP.
- The attacker guessed `admin` three times, `test` once, and `oracle`
  twice.
- This is the same IP address that was the top attacker in Lab 1. Together,
  the two labs tell one story: first the attacker guessed usernames, then
  the attacker tried passwords against real accounts like `root`.

---

## Understanding the auth.log File

`auth.log` is an **authentication log**. Authentication means proving who
you are, usually with a username and password. This log records login
activity on a Linux server, especially SSH logins.

Here is one line from the practice log:

```text
Dec 11 08:12:01 server-core sshd[1055]: Failed password for invalid user admin from 203.0.113.77 port 40122 ssh2
```

Let us break it into small pieces:

| Piece | Meaning |
|---|---|
| `Dec 11 08:12:01` | Date and time of the event |
| `server-core` | Name of the server (hostname) |
| `sshd[1055]` | The SSH service, with its process ID number |
| `Failed password` | The login attempt failed because of a wrong password |
| `invalid user admin` | The username `admin` does not exist on this server |
| `from 203.0.113.77` | The IP address the attempt came from |
| `port 40122` | The network port used by the attacker's computer |
| `ssh2` | SSH protocol version 2 |

Other important phrases in the log:

| Phrase | Meaning |
|---|---|
| `Accepted password` | Login succeeded with a correct password |
| `Failed password` | Login failed with a wrong password |
| `invalid user` | The guessed username does not exist |
| `session opened` | A user session started after login |
| `session closed` | A user session ended (logout) |
| `sudo:` | A user ran a command with administrator power |

The practice log contains 15 lines: successful logins, failed attempts,
invalid user probing, a sudo command, and a session closing. This mixture
is intentional, because a real log is never only attack lines. Your script
must find the dangerous lines inside normal activity.

---

## Main Concepts in Easy Words

### 1. Scripting

A script is a small program that automates a task. Instead of reading every
log line yourself, you write instructions once, and Python repeats the
checking work for every line, every time, without getting tired.

### 2. SHA-256 Hashing — The Digital Fingerprint

Hashing turns any file into a fixed-length fingerprint made of letters and
numbers. The same file always produces the same hash. Changing even one
letter produces a completely different hash. Forensic analysts calculate
the hash **before** investigating, so they can later prove the evidence was
not changed.

In Python, hashing is done with the built-in `hashlib` module.

### 3. File Handling — Opening the Evidence Safely

Python opens files with `open()`. The `with` keyword makes sure the file
is closed automatically when the work is done, even if an error occurs.
This is the safe and professional way to read files.

### 4. Error Handling — Do Not Crash

If `auth.log` is missing, Python normally crashes with an ugly error.
A `try-except` block catches that problem and prints a friendly message
instead, telling the user what to fix.

### 5. Regular Expressions — Finding Patterns in Text

A regular expression (RegEx) is a pattern for searching text. Our script
uses RegEx to find an IP address inside a long log line. Python's built-in
`re` module does this work.

### 6. Counter — Counting and Ranking

`Counter` from the `collections` module counts how many times each value
appears. If we give it a list of attacker IP addresses, it tells us how
many attempts came from each IP, and `most_common(1)` gives us the top
attacker.

---

## Where Do Real Log Files Come From?

In these labs, we create a practice `auth.log` ourselves so we can control
the scenario and know the correct answer in advance. In real life, the log
comes from the server. The name and location depend on the operating
system:

| System | Authentication Log Location |
|---|---|
| Ubuntu / Debian Linux | `/var/log/auth.log` |
| CentOS / RedHat / Fedora / AlmaLinux | `/var/log/secure` |
| Windows | Event Viewer → Windows Logs → Security |
| Windows OpenSSH Server | Event Viewer → Applications and Services Logs → OpenSSH → Operational |

Important notes:

- On Windows, there is normally **no `auth.log` file**. Failed logons are
  recorded as **Event ID 4625** and successful logons as **Event ID 4624**
  in the Security log, stored in
  `C:\Windows\System32\winevt\Logs\Security.evtx`.
- On shared/cloud web hosting (for example, a normal Hostinger website
  plan), you usually **cannot** download the server's real `auth.log`,
  because that is a system-level file managed by the hosting company. You
  can download website access logs, but those record website visits, not
  SSH login attempts.
- On a VPS (virtual private server) where you have root/sudo access, you
  can read the real log, for example with
  `sudo tail -n 50 /var/log/auth.log` on Ubuntu/Debian.
- Never edit an original evidence log. Hash it first, make a copy, and
  analyze only the copy.

You can also download practice logs from public GitHub repositories or
forensic training platforms. Always use sample/training logs for practice,
never another company's real logs.

---

## Safety and Ethics

- Only analyze log files from systems you own or have written permission
  to investigate.
- Practice logs in this repository are synthetic and safe to share.
- Real logs can contain usernames, IP addresses, and other sensitive
  information. Do not publish real logs publicly.
- Finding an attacker IP in a log is the start of a response, not the end.
  In a real incident, the next steps usually include checking whether any
  login succeeded, blocking or rate-limiting the attacker IP, enabling
  multi-factor authentication (MFA), preferring SSH keys over passwords,
  disabling direct root password login, and using tools such as Fail2ban.

---

## Troubleshooting

| Problem | Likely Cause | Solution |
|---|---|---|
| `FileNotFoundError` / "file nahi mili" | `auth.log` is not in the same folder as the script | Put `auth.log` and the `.py` file in the same folder and run from that folder |
| File is named `auth.log.txt` | Windows hid the real extension | Rename it to exactly `auth.log` |
| `python` is not recognized | Python is not installed or not in PATH | Install Python and tick "Add Python to PATH", or try `py investigation.py` on Windows |
| Script runs but finds 0 attempts | The log file has no `Failed password` lines, or it is a Windows/website log | Use the included `auth.log`, or a Linux SSH authentication log |
| Hash is different from the README | Your `auth.log` content is different, even by one space or line ending | Download a fresh copy from this repository |
| Output shows a different top IP | You are analyzing a different log file | That is expected; the result depends on the evidence |

---

## Full Guide

For a **very detailed, line-by-line explanation of every line of code** in
very easy words, including dry runs, output explanation, common mistakes,
exercises, and viva questions with answers, read:

### [GUIDE.md](GUIDE.md)

---

## Practice Exercises

Try these after finishing both labs:

1. Modify Lab 1 to print the **top 3 attacker IPs**, not only the top 1.
2. Count **successful logins** (`Accepted password`) and list which users
   logged in successfully.
3. Count failed attempts **per username** to see which account is attacked
   most.
4. Export the failed attempts to a **CSV file** for a report.
5. Create your own `auth.log` scenario with a different attacker IP and
   confirm your script finds it.
6. Combine both labs into one script that prints a full incident summary.

Hints and explanations for these ideas are discussed in [GUIDE.md](GUIDE.md).

---

## License / Use

This repository is made for education. You may use it for learning,
teaching, and classroom labs. Please keep the note that the included
`auth.log` is synthetic practice data.
