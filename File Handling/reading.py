file = open("test.txt")
content = file.read().splitlines()
print(content)
file.close()
