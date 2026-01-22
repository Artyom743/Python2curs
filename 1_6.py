X,Y = map(int, input().split())
for i in range(Y):
    t = X/100
    X += (t*10)
print(X)