numbers = [1, 2, 3, 4, 5]
numbers.remove(3)
print("After removing 3:", numbers)

value = numbers.pop(1)
print("After popping :", numbers)
print("Popped value:", value)

del numbers[1]
print("After deleting first element:", numbers)

numbers.clear()
print("After clearing:", numbers)