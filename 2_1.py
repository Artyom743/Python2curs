b = input().split()
a = ""
for i in b:
    a += i
print(a)
f = 0
for i in range(len(a)):
    if(a[i] == a[(i*(-1))-1]):
        f+=1
    else:
        print("NO")
        break
if(f == len(a)):
    print("YES")
