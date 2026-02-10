import sys
from collections import Counter
# cat prob3.txt | py problem3.py

lines = sys.stdin.read().splitlines()

line0=lines[0]
lines=lines[1:]
grid=[]
index=[]
#print(f"debug  line0 : {line0}")
for line in lines:
    #print(f"debug lines: {line}")
    nums=line.split()
    arr=[]
    for num in nums:
        arr.append(int(num))
    #print(f"debug nums: {nums}")
    #print(f"debug arr: {arr}")
    grid.append(arr)

parts_line0=line0.split()
rows=int(parts_line0[0].strip())
cols=int(parts_line0[1].strip())

#print(f"rows: {rows} cols: {cols}")
#find the hottest

# max=0
# for row in grid:
#     for num in row:
#         if num > max:
#             max=num
# x=0
# while x<rows:
#     y=0
#     while y<cols:
#         if grid[x][y] == max:
#             index.append((x,y))
#         y+=1
#     x +=1
#print(f"debug MAX {max}")
#print(f"debug INDEX {index}")
#print(f"Max Temp: {max} at {index[0]}")


max_val = -1
best_loc = (-1, -1)

for r in range(rows):
    for c in range(cols):
        current_val = grid[r][c]
        
        # KEY LOGIC: Use '>' (Strictly Greater)
        # If current is 99 and max is 99, 99 > 99 is FALSE.
        # So we keep the OLD location (which was top-left).
        if current_val > max_val:
            max_val = current_val
            best_loc = (r, c)
print(f"Max Temp: {max_val} at {best_loc}")
