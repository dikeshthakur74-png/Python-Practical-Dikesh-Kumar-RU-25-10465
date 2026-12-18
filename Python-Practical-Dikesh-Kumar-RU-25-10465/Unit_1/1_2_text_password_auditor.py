# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

palindrome_words = [w for w in words if len(w) > 1 and w.lower().strip(".,!?;:") == w.lower().strip(".,!?;:")[::-1]]
reversed_words = [w[::-1] for w in words]

print("\\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", upper, "| Lowercase:", lower)
print("Digits:", digits, "| Special symbols:", special, "| Spaces:", spaces)
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", reversed_words)

# Mask email/phone-like sequences for a privacy-safe preview.
masked = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}",
                "[EMAIL MASKED]", paragraph)
masked = re.sub(r"\\b\\d{10}\\b", "[PHONE MASKED]", masked)
print("Masked preview:", masked[:180])

checks = {
    "At least 10 characters": len(password) >= 10,
    "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "Contains no spaces": not any(c.isspace() for c in password),
}
print("\\n--- PASSWORD AUDIT ---")
for rule, passed in checks.items():
    print(("PASS" if passed else "FAIL"), "-", rule)
score = sum(checks.values())
print(f"Strength score: {score}/5")
