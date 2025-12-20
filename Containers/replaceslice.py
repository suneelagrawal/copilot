numbers = list((1, 2, 3, 4, 5, 6, 7, 8, 9, 10))

print(numbers)
numbers[2:4] = (6, 7, 8)

print(numbers)

print(numbers[2:5])

numbers[2:5] = []

print(numbers)

print(numbers[1::2])
numbers[1::2] = ["a", "b", "c","d"]
print(numbers)
