def calculate_area(width, height, length=1):
    return width * height * length

area = calculate_area(10, 5 , 2)
print("Area:", area)

area = calculate_area(10, 5)
print("Area:", area)

area = calculate_area(length=2, width=7, height=4)
print("Area:", area)


area = calculate_area(2, length=7, height=4)
print("Area:", area)