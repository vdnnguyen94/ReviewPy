import sys
from collections import Counter
# 1. READ EVERYTHING (Best default choice)
#    splitlines() is better than split('\n') because it handles Windows/Linux endings
lines = sys.stdin.read().splitlines()

# 2. HANDLE HEADER (Generic Check)
#    If the first line looks like a title (contains letters), skip it.
#    ADJUST THIS LOGIC based on the question! 
if len(lines) > 0 and "PID" in lines[0]: 
    lines = lines[1:]

# 3. PROCESS
output = []
answer0 = []
answer1= []
for line in lines:
    clean = line.strip()
    
    if not clean:
        continue
    
    if "FAILED__PASSES__FILTER" in line:
        answer0.append(line)

    # --- LOGIC START ---
    # Example: Split by comma
    passwd_line = "user:pass:uid:gid:home"
    # Step 1: Split by specific delimiter
    parts = clean.split(":")

    # Step 2: Grab what you need
    username = parts[0] # Field 1
    state = parts[1]
    uid = parts[2]      # Field 3
    # 4. PRINT RESULTS (Usually at the end)
    # --- LOGIC END ---


date_str = "2023-10-25"

# Python Slicing Syntax: [start:stop]
# Stop index is EXCLUSIVE (it stops BEFORE index 4)
year = date_str[0:4]  
month = date_str[5:7]

print(f"Date: {date_str}")
print(f"Year: {year}")
print(f"Month: {month}")

data = {'apple': 5, 'banana': 2, 'cherry': 8, 'date': 1}

# ============================================================
# 1. SORT ASCENDING (Smallest Value First)
# ============================================================
# key=lambda x: x[1] means "Sort by the VALUE" (Index 1 of the tuple)
sorted_asc = sorted(data.items(), key=lambda x: x[1])

print(f"ASC:  {sorted_asc}")
# Output: [('date', 1), ('banana', 2), ('apple', 5), ('cherry', 8)]

# ============================================================
# 2. SORT DESCENDING (Biggest Value First) - Like Counter
# ============================================================
# Just add reverse=True
sorted_desc = sorted(data.items(), key=lambda x: x[1], reverse=True)

print(f"DESC: {sorted_desc}")
# Output: [('cherry', 8), ('apple', 5), ('banana', 2), ('date', 1)]

