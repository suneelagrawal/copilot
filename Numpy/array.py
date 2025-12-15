import numpy as np

values1 = np.array([1, 2, 3], dtype=np.int32)

print(values1[2])
print(values1.dtype)
print(values1.shape)
print(values1.ndim)
print(values1.size)
print(len(values1))


values2 = np.array([[1.2,3.2],[45.67,11.44],[3.14,8.99]], dtype=np.float64)

print(values2[2])
print(values2.dtype)
print(values2.shape)
print(values2.ndim)
print(values2.size)
print(len(values2))