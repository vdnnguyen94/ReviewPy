import sys
from collections import Counter

lines= sys.stdin.read().splitlines()
result={}
ip=[]
for line in lines:
    if not line or "#" in line:
        continue
    parts=line.split("|")
    if len(parts) <4:
        continue
    #print(f"debug line: {line}")
    part0=parts[0].strip()
    part1=parts[1].strip()
    part2=int(parts[2].strip())
    part3=parts[3].strip()
    #print(f"debug part2: {part2}")
    if part2 == 404:
        ip.append(part1)
#print(f"debug {ip}")
ip_sorted=sorted(ip)
result=(Counter(ip_sorted).most_common())

list_result=list(result)
#print(f"debug {result}")
#print(f"debug list {list_result}")

for item in list_result:
    print(f"IP: {item[0]} | Errors: {item[1]}")

  
