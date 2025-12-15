def PowersOfTwo():
    for n in range(8):
        yield 2 ** n

for i in PowersOfTwo():
    print(i)

print(type(PowersOfTwo()))