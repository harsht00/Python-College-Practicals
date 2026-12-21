import re

text = "I have 2 notebooks, 15 pens, and 300 rupees."
print(re.findall(r"\\d+", text))
