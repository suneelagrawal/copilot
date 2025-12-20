class Machine:
    def __init__(self):
        print("Machine initialized")

class Vehicle(Machine):
    def __init__(self):
        super().__init__()  # Call the constructor of the parent class
        print("Vehicle initialized")

v = Vehicle()