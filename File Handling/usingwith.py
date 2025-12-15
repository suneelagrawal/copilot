with open("test.txt") as file:
    content = file.read().splitlines()
    print(content)

# No need to explicitly close the file; it's done automatically