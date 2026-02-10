from collections import Counter
nums = [5, 5, 5, 2, 2, 1]
counts = Counter(nums) 
# counts looks like: {5: 3, 2: 2, 1: 1}

# METHOD A: Get Most Common (Built-in Descending Sort)
print(counts.most_common()) 
# Output: [(5, 3), (2, 2), (1, 1)]

# METHOD B: Custom Sort (e.g., Ascending by Count)
# x[0] is the Number (Key)
# x[1] is the Count (Value)
sorted_by_count = sorted(counts.items(), key=lambda x: x[1])

print(sorted_by_count)
# Output: [(1, 1), (2, 2), (5, 3)] (Least frequent first)