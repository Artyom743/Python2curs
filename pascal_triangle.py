import argparse 
parser = argparse.ArgumentParser()
parser.add_argument('N', type = int)
args = parser.parse_args()
N = (args.N) - 1
r = [[1],[1,1]]
for i in range((args.N)-1):
    if i == 0:
        continue 
    t = []
    for y in range(len(r[i])+1):
        if y == 0 or y == len(r[i]):
            t.append(1)
        else:
            t.append(r[i][y] + r[i][y-1])
    r.append(t)
    N-=1
tr = []
tr1 = 0
tr2 = 0
for i in range(len(r)-1, -1, -1):
    if(i == len(r)-1):
        tr.append(tr2)
        tr2+=1
        tr1 = len(str(r[i]))
    else:
        tr2+=((tr1 - (len(str(r[i])))))
        tr.append(tr2)
        tr2+=1
        tr1 = len(str(r[i]))
e = len(tr)-1
for i in range(args.N):
    print(' '*e,end = ' ')
    for y in r[i]:
        print(y,end = ' ')
    print()
    e-=1

        

