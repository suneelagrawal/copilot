import numpy as np

a = np.arange(16).reshape(4,4)
print(a)

print(a<9)

print(a%5==0)

print(a[a%5==0])

rng = np.random.default_rng()
b = rng.standard_normal(50)
print(b)
print(b.mean())

positive = b[b>0]
print(positive)

negative = b[b<0]
print(negative)