fruits = ["apple", "banana", "cherry"]
print(id(fruits))
fruits += ["orange", "kiwi", "mango"]
print(id(fruits))
print(fruits)

fruits[1] = "blueberry"
print(fruits)
fruits.append("grape")
print(fruits)
fruits.insert(1, "kiwi")
print(fruits)
fruits.remove("kiwi")
print(fruits)
fruits.extend(["melon", "peach"])
print(fruits)

fruits_tuple = tuple(fruits)
print(fruits_tuple)
print(type(fruits_tuple))

fruits_list = list(fruits_tuple)
print(fruits_list)
print(type(fruits_list))