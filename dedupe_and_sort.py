# ============================================================
#py dedupe_and_sort.py
# Purpose: Mastering Counts, Uniques, and Complex Sorting
# ============================================================
from collections import Counter, defaultdict

print("===== 1) LETTERS IN A WORD (Frequency Count) =====")

word = "Mississippis"

# THE PRO WAY: Use collections.Counter
# It creates a dictionary-like object automatically counting items.
letter_counts = Counter(word)

print(f"Word: {word}")
print(f"Counts: {letter_counts}")
print(f"Counts 0: {letter_counts["M"]}")
print(f"Counts Key: {letter_counts.keys()}")
print(f"Counts Key Value: {letter_counts.values()}")
print(f"Counts LIST Key: {list(letter_counts.keys())}")
print(f"Counts LIST Key Value: {list(letter_counts.values())}")
# HOW TO USE IT:
# Get the top 2 most common letters
top_two = letter_counts.most_common(2) 
print(f"Top 2: {top_two}")
print(f"First item in Top 2: {top_two[0]}")
print(f"First item in Top 2: {(top_two[0][0])}   and     {(top_two[0][1])}")
print(f"Second Item in Top2: {top_two[1]}")
print(f"First item in Top 2: {(top_two[1][0])}   and     {(top_two[1][1])}")
# Expected Output:
# Counts: Counter({'i': 4, 's': 4, 'p': 2, 'M': 1})
# Top 2: [('i', 4), ('s', 4)]

print("\n===== 2) WORDS IN A SENTENCE (Unique & Case-Insensitive) =====")

sentence = "Data is new. Data is oil. data is POWER."

# Step 1: Clean and Normalize
# Remove dots, split by space, convert to lowercase
cleaned_words = sentence.replace(".", "").lower().split()

print(f"Raw List: {cleaned_words}")

# METHOD A: The Fast Way (Loses Order)
# sets {} cannot hold duplicates, but they scramble the order.
unique_set = list(set(cleaned_words))
print(f"Set Method (Random Order): {unique_set}")

# METHOD B: The HackerRank Way (Preserves Order)
# We use a 'seen' set to track what we've added.
seen = set()
unique_ordered = []

for w in cleaned_words:
    if w not in seen:
        unique_ordered.append(w)
        seen.add(w)

print(f"Loop Method (Ordered):   {unique_ordered}")

# Expected Output:
# Raw List: ['data', 'is', 'new', 'data', 'is', 'oil', 'data', 'is', 'power']
# Set Method: ['new', 'oil', 'data', 'is', 'power'] (Order varies)
# Loop Method: ['data', 'is', 'new', 'oil', 'power'] (Order kept)

print("\n===== 3) NUMBERS (Complex Sorting) =====")

# CHALLENGE: Sort these numbers based on TWO rules:
# Rule 1: Most frequent numbers come FIRST.
# Rule 2: If frequencies are equal, smaller number comes FIRST.

nums = [5, 5, 5, 2, 2, 8, 8, 1, 9,2,4,1]

# Step 1: Count them first
counts = Counter(nums) 
# counts = {5:3, 2:2, 8:2, 1:1, 9:1}

# Step 2: The Sort
# We use a tuple (Key 1, Key 2) inside the lambda.
# Key 1: -counts[x] (Negative because we want HIGHEST count first)
# Key 2: x (Positive because we want LOWEST number first)
sorted_nums = sorted(nums, key=lambda x: (-counts[x], x))

print(f"Original: {nums}")
print(f"Complex Sort: {sorted_nums}")

# Explanation of Logic:
# 5 appears 3 times -> First
# 2 and 8 appear 2 times -> Tie
# 2 is smaller than 8 -> 2 comes before 8
# Expected Output:
# Complex Sort: [5, 5, 5, 2, 2, 8, 8, 1, 9]

print("\n===== 4) THE 'BOSS' LEVEL: Grouping Anagrams =====")

# Scenario: Group words that have the same letters.
# Input: ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

words = ["eat", "tea", "tan", "ate", "nat", "bat"]

# We need a dictionary where values are LISTS.
# defaultdict(list) automatically creates an empty list if key is missing.
anagram_groups = defaultdict(list)

for w in words:
    # LOGIC:
    # 1. Sort the letters of the word: "tea" -> ['a', 'e', 't']
    # 2. Join them back to string: "aet"
    # 3. Use "aet" as the KEY to group them.
    sorted_letters = "".join(sorted(w))
    
    # Append the ORIGINAL word to that key
    anagram_groups[sorted_letters].append(w)

# Extract just the lists
result = list(anagram_groups.values())

print(f"Input: {words}")
print(f"Groups: {result}")

# Expected Output:
# Groups: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]