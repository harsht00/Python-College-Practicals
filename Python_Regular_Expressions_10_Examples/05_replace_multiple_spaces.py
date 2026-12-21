import re

text = "Python    is   a      useful language."
print(re.sub(r"\\s+", " ", text))
