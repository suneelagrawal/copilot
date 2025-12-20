distance = 1.26
height = 2.34

print(f"Distance: {distance}, Height: {height}")
print(f"Distance: {distance:.1f}, Height: {height:.3f}")
print("Distance: {}, Height: {}".format(distance, height))
print("Distance: {1}, Height: {0}".format(height,distance))
print("Distance: {1:.1f}, Height: {0:.4f}".format(height,distance))
print("Distance: %.1f, Height: %.2f" % (distance, height))
print("one\ntwo")
print(r"one\ntwo")