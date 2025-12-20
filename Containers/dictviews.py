people = {
    "Alice": 30,
    "Bob": 25,
    "Charlie": 35,
}

keys = people.keys()
values = people.values()
items = people.items()

print(type(people.keys()))
print(type(people.values()))
print(type(people.items()))
print(items)
items_list = list(items)
print(items_list)
del people["Bob"]
print(items)
print(items_list)