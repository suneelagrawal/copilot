import re

text = "The rain in Spain"
x = re.match(r"t.*?ypain", text, flags=re.IGNORECASE)

if x is None:
    print("No match")
else:
    print("Match found:", x.group())