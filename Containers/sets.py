numbers = {1, 2, 3, 4, 5,1}
print("Initial set:", numbers)

numbers.add(6)
print("After adding 6:", numbers)
numbers.update([7, 8, 9])
print("After adding multiple elements:", numbers)
numbers.discard(3)
print("After discarding 3:", numbers)
numbers.remove(4)
print("After removing 4:", numbers)
numbers.discard(10) 
print("After attempting to remove 10:", numbers)

print(set([1,2,3,4,5,6,7,8,9,10]))  
print({n for n in range(5,8)})