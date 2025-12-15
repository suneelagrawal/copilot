def details(name, **kwargs):
    print("Details for:", name)
    print("Number of attributes:", len(kwargs))
    print("Type:", type(kwargs))
    print("Height:", kwargs.get("height", "Not specified"))
    if len(kwargs) > 0:
        print("First attribute:", list(kwargs.items())[0])
    for key, value in kwargs.items():
        print(f"Attribute {key}: {value}")

details("Laptop", brand="Apple", model="MacBook Pro", year=2021)
#details("Tree", type="Oak", height=20, age=100)
#details("Sue", age=30, city="New York", occupation="Engineer",height=170)