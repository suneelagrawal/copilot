import re

text = """
one
two
three
four
"""
x = re.search(r"(t.*e)", text)

print("No match" if x is None else "Match found:", x.groups())