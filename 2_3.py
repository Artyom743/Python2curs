import random

a = random.randint(1,10000)

tr = []
nech = 0
ch = 0
for i in range(a):
    b = random.randint(1,10000)
    tr.append(b)
for i in tr:
    if(i%2==0):
        ch+=1
    else:
        nech+=1
print("Чётных:",ch)
print("Нечётных:",nech)