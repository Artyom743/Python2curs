import os
pathi = input()
tree = os.walk(pathi)
for i in tree:
    if(i[2] != []):
        for y in i[2]:
            print(os.path.abspath(y))