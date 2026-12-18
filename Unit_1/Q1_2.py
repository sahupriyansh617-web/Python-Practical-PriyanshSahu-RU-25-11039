# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 1 | Question: 1.2
import re
import string

text = input("Enter a paragraph: ").strip()
password = input("Enter candidate password: ")

words = re.findall(r"\b[\w']+\b", text)
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
print("\nTEXT REPORT")
print("Words:", len(words))
print("Sentences:", len(sentences))
print("Characters:", len(text))
print("Uppercase:", sum(c.isupper() for c in text))
print("Lowercase:", sum(c.islower() for c in text))
print("Digits:", sum(c.isdigit() for c in text))
print("Special symbols:", sum(c in string.punctuation for c in text))
print("Spaces:", text.count(" "))
pal_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
print("Palindrome words:", pal_words)
print("Reversed words:", [w[::-1] for w in words])

masked = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", lambda m: m.group(0)[:2] + "***@" + m.group(0).split("@")[-1], text)
masked = re.sub(r"\b(\d{2})\d{5,}(\d{2})\b", r"\1*****\2", masked)
print("Masked preview:", masked[:160])

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password)
]
print("\nPASSWORD AUDIT")
for i, result in enumerate(rules, 1):
    print(f"Rule {i}: {'PASS' if result else 'FAIL'}")
score = sum(rules)
print("Strength:", score, "/ 5")
