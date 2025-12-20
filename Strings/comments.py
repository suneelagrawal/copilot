import re

tag = r'<div id="123">Hello World</div>'

result = re.match(
    r"""
    <div\s+         # opening tag
    id="(\d+)"      # id attribute
    >               # close opening tag
    ([^<>]+)         # content
    </div>          # closing tag
    """, 
    tag,re.VERBOSE)

print("No match" if result is None else "Match found:", result.groups())