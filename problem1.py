import sys
from collections import Counter
# cat prob1.txt | py problem1.py
lines = sys.stdin.read().splitlines()
nums=[]

for line in lines:
    if not line:
        continue
    #print(f"debug {line}")
    try:
        num = int(line.strip())
        #print(f"debug2 :{num}")
        nums.append(num)
    except:
        continue
#rint(f"debug num: {nums}")
result=0
for num in nums:
    if num % 2 ==0:
        result += num
print(f"result {result}")