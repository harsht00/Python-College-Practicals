"""Level: Basic
Task: Count vowels using for and if."""

text = input("Enter text: ").lower()
count = 0
for ch in text:
    if ch in "aeiou":
        count += 1
print("Vowels:", count)
