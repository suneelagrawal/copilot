import numpy as np

a = np.arange(16).reshape(4,4)

print(a)

print(a[[0,2]])
print(a[:,[0,2]])
print(a[[0,2,2,3],[0,0,2,1]])