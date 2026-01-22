import numpy as np 

n = int(input())
np.random.seed()
i = np.random.randint(5, size=(n, 3))
print(i)
mask = (i[:, 0] + i[:, 1] > i[:, 2]) & (i[:, 2] + i[:, 1] > i[:, 0]) & (i[:, 0] + i[:, 2] > i[:, 1])
a = i[mask]
print(a)

