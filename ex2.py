# ============================================================
# text_processing.py
# Purpose: The Bash-to-Python Rosetta Stone
# Covers: grep, awk, sed, cut equivalents
# ============================================================
import re  # "re" stands for Regular Expressions (needed for advanced grep/sed)

print("===== 1) GREP: Filtering Lines (The 'in' operator) =====")

# Bash Equivalent: 
# echo "$LOGS" | grep "ERROR"

logs = [
    "INFO: System started",
    "ERROR: Connection refused",
    "WARN: High memory usage",
    "ERROR: Timeout"
]

print(f"INPUT LOGS: {logs}")
print("--- Result of grep 'ERROR' ---")

for line in logs:
    # THE LOGIC: Check if substring exists in string
    if "ERROR" in line:
        print(line)

# Expected Output:
# ERROR: Connection refused
# ERROR: Timeout

print("\n===== 2) AWK: Splitting Columns (The .split() method) =====")

# Bash Equivalent:
# echo "root 4000 /bin/bash" | awk '{print $1, $3}'

raw_data = "root    4000    /bin/bash" 
# Note the multiple spaces! .split() handles this automatically.

# STEP 1: Split into a list
columns = raw_data.split() 

print(f"Raw Line: {repr(raw_data)}")
print(f"Split List: {columns}")

# STEP 2: Access by Index (Remember: Python starts at 0, awk starts at 1)
user = columns[0]   # awk $1
shell = columns[2]  # awk $3

print(f"User: {user}")
print(f"Shell: {shell}")

# Expected Output:
# User: root
# Shell: /bin/bash

print("\n===== 3) SED: Replacing Text (The .replace() method) =====")

# Bash Equivalent:
# echo "I like apples" | sed 's/apples/bananas/g'

text = "I like apples. Apples are red."

# Case-sensitive replacement
# Note: It replaces ALL occurrences by default (global)
new_text = text.replace("apples", "bananas")

print(f"Original: {text}")
print(f"Modified: {new_text}")

# Expected Output:
# Modified: I like bananas. Apples are red. (Note: Capital 'Apples' was ignored)

print("\n===== 4) ADVANCED SED: Regex Replacement (re.sub) =====")

# Bash Equivalent:
# echo "ID: 555-1234" | sed 's/[0-9]/X/g'

sensitive_data = "ID: 555-1234"

# Use re.sub(pattern, replacement, string)
# r"\d" means "any digit"
masked_data = re.sub(r"\d", "X", sensitive_data)

print(f"Original: {sensitive_data}")
print(f"Masked:   {masked_data}")

# Expected Output:
# Masked:   ID: XXX-XXXX

print("\n===== 5) CUT: Slicing by Character Position =====")

# Bash Equivalent:
# echo "2023-10-25" | cut -c 1-4

date_str = "2023-10-25"

# Python Slicing Syntax: [start:stop]
# Stop index is EXCLUSIVE (it stops BEFORE index 4)
year = date_str[0:4]  
month = date_str[5:7]

print(f"Date: {date_str}")
print(f"Year: {year}")
print(f"Month: {month}")

# Expected Output:
# Year: 2023
# Month: 10

print("\n===== 6) CUT: Slicing by Delimiter =====")

# Bash Equivalent:
# echo "user:pass:uid" | cut -d: -f1,3

passwd_line = "user:pass:uid:gid:home"

# Step 1: Split by specific delimiter
parts = passwd_line.split(":")

# Step 2: Grab what you need
username = parts[0] # Field 1
uid = parts[2]      # Field 3

print(f"Original: {passwd_line}")
print(f"Username: {username}")
print(f"UID:      {uid}")

print("\n===== 7) PUTTING IT ALL TOGETHER (The Pipeline) =====")

# Scenario: "grep 'ERROR' | awk '{print $2}' | sed 's/://'"
# We have a list of messy log lines. We want the Time of the ERRORs.

server_logs = [
    "10:00:01 [INFO] Status:OK",
    "10:00:05 [ERROR] Status:Failed",
    "10:00:10 [WARN] Status:HighLoad",
    "10:00:15 [ERROR] Status:Timeout"
]

print("--- Processing Pipeline ---")

for line in server_logs:
    # 1. GREP (Filter)
    if "ERROR" not in line:
        continue  # Skip to next iteration
    
    # 2. AWK (Split)
    # Line is: "10:00:05 [ERROR] Status:Failed"
    # parts:   ['10:00:05', '[ERROR]', 'Status:Failed']
    parts = line.split() 
    timestamp = parts[0]
    
    # 3. SED (Replace/Clean)
    # We want to remove the seconds (last 3 chars) just to be fancy
    # "10:00:05" -> "10:00"
    short_time = timestamp[:5]
    
    print(f"Found Error at: {short_time}")

# Expected Output:
# Found Error at: 10:00
# Found Error at: 10:00