N = int(input())
y = []
z = []
for i in range(2,N+1):
    y.append(i)
    z.append(1)
for i in range (len(y)):
    if(z[i] == 1):
        for q in range(i,len(y),y[i]):
            if(q != i):
                z[q] = 0
for i in range(len(y)):
    if(z[i] == 1):
        print(y[i], end = ", ")
