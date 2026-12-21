import re

text = "apple, banana; orange|grapes"
print(re.split(r"[,;|]\\s*", text))
