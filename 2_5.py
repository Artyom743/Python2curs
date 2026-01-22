def sumi(a,b):
    return a+b
def fid(n,t,k):
    if k == n:
        return t[len(t)-1]
    else:
        t.append(sumi(t[len(t)-1],t[len(t)-2]))
        k+=1
        return fid(n,t,k)

t = [0]
n = int(input())
if n == 1:
    print(0)
else:
    t.append(1)
    print(fid(n,t,2))
