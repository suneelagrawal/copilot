numbers = [i/2 for i in range(0, 6)]

print("Original numbers:", numbers)

animals1 = ["cat", "dog", "rabbit"]

animals2 = [animal for animal in animals1]

print("Animals from animals1:", animals2)



animals3 = [len(animal) for animal in animals1]

print("Animals length from animals1:", animals3)