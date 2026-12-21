import re

mobile = input("Enter a 10-digit mobile number: ").strip()
if re.fullmatch(r"\\d{10}", mobile):
    print("Valid format")
else:
    print("Invalid format")
