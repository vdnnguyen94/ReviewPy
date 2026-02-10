#1. The Switch: reverse=TrueBy default, Python sorts Ascending (Small $\to$ Big).To sort Descending (Big $\to$ Small), you just add reverse=True.Pythonnums = [5, 2, 9, 1, 5]
from collections import Counter, defaultdict
nums = [5, 2, 9, 1, 5]

# Ascending (Default)
print(sorted(nums))       # Output: [1, 2, 5, 5, 9]

# Descending (The Switch)
sort_ASC=sorted(nums)
##REVERE SORTED
sort_DESC=sorted(nums,reverse=True)
print(sort_DESC)# Output: [9, 5, 5, 2, 1]
#2. Workflow: Deduplicate $\to$ SortIf you want to remove duplicates AND sort, do it in one line.Ascending Unique:Python# set(nums) removes duplicates -> {1, 2, 5, 9}
# sorted() turns it back into a list and sorts it
clean_sorted = sorted(set(nums)) 

print(clean_sorted) # [1, 2, 5, 9]
# Descending Unique:Pythonclean_desc = sorted(set(nums), reverse=True)

print(sort_DESC)   # [9, 5, 2, 1]
#3. Sorting a Counter (The Tricky Part)A Counter is a dictionary, so it doesn't have an order. You must convert it to a List of Tuples to sort it.Scenario: Sort numbers by Frequency (Most frequent first).Pythonfrom collections import Counter
nums = [5, 5, 5, 2, 2, 1,1,1,1]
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
# Summary TableGoalCodeSort Ascnums.sort()Sort Descnums.sort(reverse=True)Sort Unique Ascsorted(set(nums))Sort Unique Descsorted(set(nums), reverse=True)Sort by Count (High $\to$ Low)Counter(nums).most_common()Would you like a "Speed Quiz" where I give you a messy list (like [10, -2, 5, 10, -2]) and you write the line to sort it by absolute value or frequency?