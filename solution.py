import sys
from collections import Counter

# cat exp1.txt | py solution.py
answer0=[]

result={}
lines = sys.stdin.read().splitlines()
#print(f"Debug {lines}")

for line in lines:
    if "#" in line:
        continue
    line=line.lower().strip()
    #print(f"DEBUG 2:  {line}")
    parts=line.split(',')
    #print(f'DEBUG 3:  {parts[0]}, {parts[1]}, {parts[2]}, {parts[3]}, {parts[4]} ')

    if float(parts[4]) == 200:
        answer0.append(parts[2].strip())
#print(f"ANSWER 0: {answer0}")
answer1=Counter(sorted(answer0))
#print(f"ANSWER 1: {answer1}")
result=list(answer1.most_common())
for res in result:
    print(f"User: {res[0]} | Success Count: {res[1]}")


