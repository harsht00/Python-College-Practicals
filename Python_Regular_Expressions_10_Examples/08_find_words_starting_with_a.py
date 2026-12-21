import re

text = "An apple and an avocado are available. Banana is also available."
print(re.findall(r"\\bA\\w*", text, flags=re.IGNORECASE))
