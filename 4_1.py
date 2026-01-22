import math 
import numpy as np 

np.random.seed(18182)
a = np.random.randint(5, size=100)
b,c =  np.unique(a, return_counts=True)
t = c.argsort(-1)
y = []
print(b, c,t)
for e in t:
    print(b[e])
    for i in range(c[e]):
        y.append(int(b[e]))
print(y)
