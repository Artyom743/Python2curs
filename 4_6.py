import math
import numpy as np

A = np.matrix("1 0 1; 0 1 0; 1 0 1")
L, v = np.linalg.eig(A.T @ A)
E = np.array([])
for i in L:
    E = np.append(E, math.sqrt(i))

# Упорядочиваем сингулярные значения по убыванию
sorted_indices = np.argsort(E)[::-1]
E = E[sorted_indices]
v = v[:, sorted_indices]

U = []
u = 0
for i in E:
    yu = v[:, u].T @ A  # Берем столбец v, а не строку
    omega = 1/i
    yu = yu * omega
    U.append(yu)
    u += 1
    
U = np.array(U).T  # Транспонируем U чтобы векторы были в столбцах
V = v  # V уже правильная

print("U =", U)
print("V =", V) 
print("E =", E)

Sigma = np.diag(E)
RES = U @ Sigma @ V.T  # Нужно V.T а не V
print("A =", A)
print("U * Sigma * V.T =", RES)


