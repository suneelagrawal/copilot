import re

text = "dog cat mouse"

compiled_regex = re.compile(r"C.*T", flags = re.IGNORECASE)

result = re.sub(compiled_regex, "hamster", text)

print(result)
