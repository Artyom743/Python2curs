import numpy as np

def method1 (real_data, system_data, P):
    monetka = np.random.random(len(real_data))
    k = monetka < P
    t = np.where(k, real_data, system_data)
    return t

def method2 (real_data, system_data, P):
    vibor = np.array([0,1])
    veroyatnost = [1-P,P]
    e = np.random.choice(vibor,len(real_data),p=veroyatnost)
    t = np.where(e,real_data,system_data)
    return t 
def method3(real_data, system_data, P):
    real_arr = np.array(real_data)
    system_arr = np.array(system_data)
    peremesh = np.random.permutation(len(real_arr))  # Случайная перестановка индексов
    system_peremesh = peremesh[:int(len(real_arr) * P)]  # Первые P*100% индексов
    result = real_arr.copy()
    result[system_peremesh] = system_arr[system_peremesh]  # Замена выбранных элементов
    return result

real_data = []
with open("input4.txt","r") as f:
    content = f.read()
    content = content.split()
    for i in content:
        real_data.append(int(i))

system_data = []
with open("input5.txt","r") as f:
    content = f.read()
    content = content.split()
    for j in content:
        system_data.append(int(j))

P = float(input())
print(method1(real_data,system_data,P))
print(method2(real_data,system_data,P))
print(method3(real_data,system_data,P))

    