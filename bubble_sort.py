import argparse 
import random
parser = argparse.ArgumentParser()
parser.add_argument('N', type = int)
args = parser.parse_args()
r = []
for i in range(args.N):
    r.append(random.random())
for t in range(args.N):
    for i in range(1,len(r)):
        if(r[i] < r[i-1]):
            y = r[i-1]
            r[i-1] = r[i]
            r[i] = y 
print(r)

