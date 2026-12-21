import re

text = "Python is easy to learn, and Python is powerful."
print(re.findall(r"\\b[A-Za-z]+\\b", text))
