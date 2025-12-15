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


class Employee(Person):
    def go_on_holiday(self):
        print(f"{self._name} is going on holiday !")

p = Person("Alice", "Wonderland")
e = Employee("Bob", "Builderland")
e.eating()
e.go_on_holiday()
