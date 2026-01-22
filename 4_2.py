import math 
import numpy as np 

h,w = map(int,input().split())
np.random.seed(18182)
a = np.random.randint(256, size=(h,w,3))
vec = a.reshape(-1, 3)
print(vec)
b,c =  np.unique(vec, axis = 0, return_counts=True)
print(len(c))