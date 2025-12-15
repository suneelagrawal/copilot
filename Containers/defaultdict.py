from collections import defaultdict


people = {
    "Alice": 30,
    "Bob": 25,
    "Charlie": 35,
}

print(people["Alice"])
#print(people["John"])
print(people.get("John",99))

days = defaultdict(str)
days.update({"Mon":"Monday", "Tue":"Tuesday"})
print(days)
print(days["Wed"])
print(days["Mon"])