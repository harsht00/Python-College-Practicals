import re

text = "Dates: 21-12-2026, 05/01/2027 and 14-02-2027."
print(re.findall(r"\\b\\d{2}[-/]\\d{2}[-/]\\d{4}\\b", text))
