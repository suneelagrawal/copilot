fruits = ("apple", "banana", "cherry", "orange")
days = ("Mon", "Tue", "Wed", "Thu")

for i, fruit in enumerate(fruits):
    print(i, fruit) 

for fruit, day in zip(fruits, days):
    print(day, "->", fruit)

