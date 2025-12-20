import re

text = "ID: 123, Name: John Doe, Email: john@doe.com, Patents: 56789"

result = re.match(r".*?(\d{3}).*?(\d*)$", text)

if result is None:
    print("No match")
else:
    print("Match found:", result.group(1))
    print("Match found:", result.group(2))