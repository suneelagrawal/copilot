class Car:
    def start(self):
        print("Car started")

class Alarm:
    def alert(self):
        print("Alarm ringing!") 

class SafeCar(Car, Alarm):
    pass

sc = SafeCar()
sc.start()  # Inherited from Car
sc.alert()  # Inherited from Alarm