import numpy as np

a = np.arange(16).reshape(4,4)*10

print(a)

view = a[:,1:3]
print(view)

view *= 3
print(view)

print(a)