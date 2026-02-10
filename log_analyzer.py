import sys
### cat data.txt | py log_analyzer.py
# ==============================================================================
# SCENARIO:
# You have a log file with mixed units (KB, MB, GB).
# You need to find out which user is using the most bandwidth.
#
# INPUT FORMAT:
# TIMESTAMP | STATUS | USER | DATA_SIZE
#
# INPUT DATA (Simulated):
# # This is a comment
# 10:00:01 | SUCCESS | admin  | 2.5 GB   <-- Needs conversion!
# 10:00:02 | FAIL    | guest  | 0 KB     <-- Should be ignored (FAIL)
# 10:00:03 | SUCCESS | dev    | 500 MB
# 10:00:04 | SUCCESS | admin  | 100 MB   <-- Add to admin's total
# 10:00:05 | SUCCESS | dev    | 1024 KB  <-- Convert to 1MB
# ==============================================================================

def convert_to_mb(size_str):
    """
    Helper function to convert strings like '2.5 GB' or '500KB' into plain Megabytes (float).
    This handles the "Many Steps Manipulation" logic.
    """
    # 1. Clean the string (remove spaces, make uppercase)
    #    " 2.5 gb " -> "2.5GB"
    s = size_str.strip().upper()
    
    # 2. Logic to detect units and do math
    if "GB" in s:
        # Remove 'GB', convert to float, multiply by 1024
        number = float(s.replace("GB", ""))
        return number * 1024
        
    elif "MB" in s:
        # Just remove 'MB'
        return float(s.replace("MB", ""))
        
    elif "KB" in s:
        # Remove 'KB', divide by 1024
        number = float(s.replace("KB", ""))
        return number / 1024
        
    else:
        # Assume it's just raw bytes or invalid
        return 0.0

# ==============================================================================
# MAIN LOGIC
# ==============================================================================

# Dictionary to hold running totals: {'admin': 2660.0, 'dev': 501.0}
user_usage = {}

# 1. READ (The Input Loop)
for line in sys.stdin:
    line = line.strip()
    
    # FILTER 1: Skip comments and empty lines
    if not line or line.startswith("#"):
        continue
        
    # SPLIT: Log format uses pipes '|'
    parts = line.split('|')
    
    # Safety Check
    if len(parts) < 4:
        continue
        
    # EXTRACT COLUMNS (Strip whitespace immediately!)
    status = parts[1].strip()
    user = parts[2].strip()
    size_raw = parts[3].strip()
    
    # FILTER 2: Only process SUCCESS logs
    if status != "SUCCESS":
        continue
        
    # MANIPULATION: Convert mixed units to MB
    try:
        megabytes = convert_to_mb(size_raw)
    except ValueError:
        continue # Skip lines with bad numbers
        
    # AGGREGATE: Add to user's total
    if user in user_usage:
        user_usage[user] += megabytes
    else:
        user_usage[user] = megabytes

# ==============================================================================
# OUTPUT STAGE
# ==============================================================================

# 1. CONVERT Dict to List for sorting
#    [('admin', 2660.0), ('dev', 501.0)]
results = list(user_usage.items())

# 2. SORT by Usage (Descending)
#    x[1] refers to the 2nd item in the tuple (the usage)
results.sort(key=lambda x: x[1], reverse=True)

print("--- BANDWIDTH REPORT (MB) ---")

# 3. FORMAT and PRINT
for user, total_mb in results:
    # f"{total_mb:.2f}" limits output to 2 decimal places
    print(f"User: {user:<10} | Usage: {total_mb:.2f} MB")