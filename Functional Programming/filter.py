fruits = ['apple', 'banana', 'cherry', 'date', 'fig', 'grape']

filtered_fruits = filter(lambda fruit: len(fruit) > 4, fruits)

print(list(filtered_fruits))