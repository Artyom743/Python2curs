import math 
import numpy as np

n = int(input())
a = np.array([1,5,2,7,4,4])
u = np.lib.stride_tricks.sliding_window_view(a,n)
u = np.mean(u,axis = 1)
print(u)