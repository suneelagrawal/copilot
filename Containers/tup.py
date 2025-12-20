stuff = ("Charles", 7, 8.3, True, False, "Cats")


person, number, amount, bool1, bool2, animal = stuff
print(person, number, amount, bool1, bool2, animal)

person, number, amount, *rest = stuff
print(person, number, amount, rest)
print(type(rest))


animals = "Cats", "Dogs", "Birds"
print(animals)