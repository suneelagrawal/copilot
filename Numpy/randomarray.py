import numpy as np

a = np.random.rand(2,3)
print(a)

rng = np.random.default_rng()
b = rng.standard_normal((4,3))
print(b)

print(b.reshape(2,6))