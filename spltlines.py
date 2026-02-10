# Enter your code here. Read input from STDIN. Print output to STDOUT
from collections import Counter
import sys

lines = sys.stdin.read().splitlines()

line0 = lines[0]
lines= lines[1:]

#print(f"Line0 {line0}")

#print(f"Other Lines: {lines}")

#sorted_lines = sorted(lines)
#print(f"Sorted Lines: {sorted_lines}")
result = Counter(lines)
length = len(result)
#print(f"Result length: {length}")

#print(f"Results: {result}")
print(f"{length}")
for values in result:
    print(result[values], end=" " )