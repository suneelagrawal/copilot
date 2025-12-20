import numpy as np

a = np.arange(0,16,1).reshape(4,4)
print(a)
print(a[:2])
print(a[::2])
print(a[::2,1:3])