class Person:
    def __init__(self, name, place):
        self._name = name
        self._place = place
    
    def eating(self):
        print(f"{self._name} from {self._place} is eating !")

p = Person("Alice", "Wonderland")
p.eating()
print(p)