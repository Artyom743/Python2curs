god = int(input())
if god % 400 == 0:
    print("Високосный")
elif god%4 == 0 and god % 100 != 0:
    print("Високосный")
else:
    print("Невисокосный")