import random
a = random.randint(1,1000000000000000000000000000000000000000000000000000000)
print(a)
sum = 0
while a != 0:
    sum += a%10
    a //= 10 
print(sum)

