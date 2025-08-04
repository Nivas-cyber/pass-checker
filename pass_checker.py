#!/usr/bin/env python3

import re
import math
import getpass
import os
import sys
from pyfiglet import figlet_format
from termcolor import colored

COMMON_PASSWORD_FILE = "common_passwords.txt"

def print_banner():
    banner = figlet_format("pass-checker", font="slant")
    print(colored(banner, "cyan"))

def load_common_passwords():
    if not os.path.exists(COMMON_PASSWORD_FILE):
        print(f"[!] Missing '{COMMON_PASSWORD_FILE}'. Please add it.")
        sys.exit(1)
    with open(COMMON_PASSWORD_FILE, "r", encoding="utf-8") as f:
        return set(p.strip() for p in f.readlines())

def calculate_entropy(password):
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"\d", password): charset += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): charset += 32
    return round(len(password) * math.log2(charset), 2) if charset else 0

def check_password_strength(password, common_passwords):
    reasons = []

    if len(password) < 8:
        reasons.append("Too short (<8 characters)")

    if not re.search(r"[a-z]", password):
        reasons.append("Missing lowercase letter")

    if not re.search(r"[A-Z]", password):
        reasons.append("Missing uppercase letter")

    if not re.search(r"\d", password):
        reasons.append("Missing number")

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        reasons.append("Missing special character")

    if password.lower() in common_passwords:
        reasons.append("Password is too common")

    entropy = calculate_entropy(password)

    if entropy < 28:
        rating = "Very Weak"
    elif entropy < 36:
        rating = "Weak"
    elif entropy < 60:
        rating = "Moderate"
    else:
        rating = "Strong"

    return rating, entropy, reasons

def main():
    print_banner()
    common_passwords = load_common_passwords()
    password = getpass.getpass("Enter password to check: ")

    rating, entropy, issues = check_password_strength(password, common_passwords)

    print(f"\n[+] Entropy: {entropy} bits")
    print(f"[+] Strength: {colored(rating, 'green' if rating == 'Strong' else 'yellow' if rating == 'Moderate' else 'red')}")

    if issues:
        print("\n[!] Issues found:")
        for issue in issues:
            print(f"    - {issue}")
    else:
        print(colored("\n[+] Password looks good!", "green"))

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Aborted by user.")
