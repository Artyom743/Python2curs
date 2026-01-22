a = input()

tr = a.split(' ')
ty = 0
er = " "
for i in tr:
    if len(i) > ty:
        ty = len(i)
        er = i
print(er)