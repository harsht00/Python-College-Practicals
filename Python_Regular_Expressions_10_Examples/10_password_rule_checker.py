import re

password = input("Create a password: ")
checks = {
    "At least 8 characters": r".{8,}",
    "At least one uppercase letter": r"[A-Z]",
    "At least one lowercase letter": r"[a-z]",
    "At least one digit": r"\\d",
    "At least one special character": r"[^A-Za-z0-9\\s]",
}

valid = True
for description, pattern in checks.items():
    passed = re.search(pattern, password) is not None
    print(("PASS: " if passed else "FAIL: ") + description)
    if not passed:
        valid = False

print("Password meets the example rules." if valid else "Password does not meet all rules.")
