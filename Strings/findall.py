import re

menu = """
1. Dosa
2. Idli
3. Vada
4. Pongal
5. Upma
"""

result = re.findall(r"(\d+)\.\s+(\w+)", menu)

print("Found items:", result)
