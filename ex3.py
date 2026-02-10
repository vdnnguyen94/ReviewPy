# ============================================================
# 1. SETUP: A List with Duplicates
# ============================================================
nums = [12, 45, 2, 12, 99, 45, 2, 8, 12]

print(f"Original: {nums}")

# ============================================================
# 2. BASIC STATISTICS (Min, Max, Sum, Count)
# ============================================================
# These are built-in functions. Memorize them!
minimum = min(nums)
maximum = max(nums)
total   = sum(nums)
count   = len(nums)
average = total / count

print(f"Min: {minimum} | Max: {maximum}")
print(f"Sum: {total}   | Avg: {average:.2f}")

# ============================================================
# 3. FINDING & COUNTING
# ============================================================
target = 12

# Check IF it exists (True/False)
if target in nums:
    print(f"Yes, {target} is in the list.")

# Count how many times it appears
frequency = nums.count(target)
print(f"Number {target} appears {frequency} times.")

# Find the FIRST index (location) of a number
# Warning: Crashes if number isn't found!
first_index = nums.index(target) 
print(f"First occurrence of {target} is at index {first_index}")

# ============================================================
# 4. HANDLING DUPLICATES
# ============================================================

# Method A: Remove Duplicates (Fastest)
# converting to 'set' removes duplicates, converting back to 'list' keeps it usable
unique_nums = list(set(nums)) 
print(f"Unique (Unordered): {unique_nums}")

# Method B: Find ONLY the Duplicates (The "Interview" Way)
from collections import Counter
counts = Counter(nums) # {12: 3, 45: 2, 2: 2, 99: 1, 8: 1}

duplicates = [num for num, count in counts.items() if count > 1]
print(f"These numbers are duplicated: {duplicates}")

# ============================================================
# 5. SORTING
# ============================================================

# Method A: sorted() -> Returns a NEW list (Original stays same)
sorted_copy = sorted(nums)
print(f"Sorted Copy: {sorted_copy}")

# Method B: .sort() -> Sorts IN-PLACE (Original is changed forever)
nums.sort()
print(f"In-Place Sort: {nums}")

# Reverse Sort (Big to Small)
nums.sort(reverse=True)
print(f"Reverse Sort:  {nums}")