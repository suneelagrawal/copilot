class Person:
    def __init__(self, name, place):
        self._name = name
        self._place = place
    
    def eating(self):
        print(f"{self._name} from {self._place} is eating !")

    def __str__(self):
        return f"Person(name={self._name}, place={self._place})"
    
    def __repr__(self):
        return f"Person(name={self._name!r}, place={self._place!r})"

p = Person("Alice", "Wonderland")
p.eating()
print(p)

text = str(p)
print("String representation:", text)

print("Official representation:", repr(p))
print(eval(repr(p)))