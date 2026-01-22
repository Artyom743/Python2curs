def generator_progresii(a,b):
    print(a*b,end = " ")
    if(a*b > 1000):
        return (a*b)*b
    return generator_progresii(a*b,b)

a,b = map(int, input().split())
print(a, end = " ")

print (generator_progresii(a,b))

