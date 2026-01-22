import math 
import numpy as np

A = np.array([3,4,2,5,2,3,4,3,2])
A = A.reshape(3,3)
print(A)
A_new = np.zeros((3,3))
B = np.array([17,23,19])

for i in range(3):
    r = []
    for j in range(3):
        dop = []
        for i2 in range(3):
            if(i2 != i):
                r = []
                for j2 in range(3):
                    if(j2 != j):
                        r.append(A[i2][j2])
                dop.append(r)
        A_new[i][j] = ((-1)**(i+1 + j + 1)) * np.linalg.det(dop) 

A_new = A_new.T
det = (1/np.linalg.det(A))
for i in range(3):
    for j in range(3):
        A_new[i][j] = det * A_new[i][j]
X = A_new @ B
print(X)


