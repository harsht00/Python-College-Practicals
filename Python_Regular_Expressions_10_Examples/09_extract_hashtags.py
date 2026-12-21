import re

post = "Learning #Python and #Regex is fun! #MCA2026"
print(re.findall(r"(?<!\\w)#[A-Za-z0-9_]+", post))
