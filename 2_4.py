a = {"beatiful":"perfect","speed":"force","stupid" : "nedorazviti"}

b = input()

tr = b.split(' ')

for i in tr:
    if i in a.keys():
        print(a.get(i), end = " ")
    else:
        print(i,end = " ")
    
