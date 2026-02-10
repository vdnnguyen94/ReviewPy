# ============================================================
# strip_examples.py
# Purpose: Learn how to use .strip() to clean input data
# ============================================================
#
# WHAT IS IT?
# .strip() is the Python equivalent of:
# Bash: echo "  data  " | sed 's/^[ \t]*//;s/[ \t]*$//'
#
# It removes leading (start) and trailing (end) characters.
# By default, it removes WHITESPACE (spaces, tabs, newlines).
# ============================================================

print("===== 1) BASIC USAGE (The 'Master Key') =====")

# Scenario: Reading from STDIN often leaves a '\n' at the end.
# We simulate a "dirty" line read from a file.
raw_line = "   User: Admin   \n"

# We use repr() to print the raw string representation (shows \n)
print(f"RAW INPUT: {repr(raw_line)}")

# ------------------------------------------------------------
# THE MAGIC COMMAND: .strip()
# ------------------------------------------------------------
clean_line = raw_line.strip()

print(f"CLEANED:   {repr(clean_line)}")

# Expected Output:
# RAW INPUT: '   User: Admin   \n'
# CLEANED:   'User: Admin'

print("\n============================================================")
print("2) LEFT vs RIGHT Strip")
print("============================================================")

text = ">>> Hello World <<<"

# .lstrip() = Removes from the Left (Start)
left_clean = text.lstrip("> ")
print(f"Original: {text}")
print(f"L-Strip:  {left_clean}")

# .rstrip() = Removes from the Right (End)
# Useful for removing just the newline '\n' but keeping indentation
right_clean = text.rstrip("< ")
print(f"R-Strip:  {right_clean}")

# Expected Output:
# Original: >>> Hello World <<<
# L-Strip:  Hello World <<<
# R-Strip:  >>> Hello World

print("\n============================================================")
print("3) REMOVING SPECIFIC CHARACTERS")
print("============================================================")

# You can tell strip exactly what to remove.
# Note: It removes ANY combination of these characters from the ends.

dirty_data = "...---...ERROR...---..."

# Remove dots (.) and dashes (-) from both ends
clean_data = dirty_data.strip(".-")

print(f"Dirty: {dirty_data}")
print(f"Clean: {clean_data}")

# Expected Output:
# Dirty: ...---...ERROR...---...
# Clean: ERROR

print("\n============================================================")
print("4) REAL WORLD: CLEANING A DIRTY CSV LIST")
print("============================================================")

# Imagine this list came from a messy user input or file
# Notice the tabs (\t), newlines (\n), and random spaces
csv_input = [
    "\n  apple  ",
    "\tbanana\n",
    "  orange  ", 
    "mango"      # This one is already clean
]

cleaned_list = []

for fruit in csv_input:
    # STEP 1: Clean the whitespace
    clean = fruit.strip()
    
    # STEP 2: Add to our new list
    cleaned_list.append(clean)

print(f"Dirty List: {csv_input}")
print(f"Clean List: {cleaned_list}")

# Expected Output:
# Dirty List: ['\n  apple  ', '\tbanana\n', '  orange  ', 'mango']
# Clean List: ['apple', 'banana', 'orange', 'mango']

print("\n============================================================")
print("5) COMMON MISTAKE: STRINGS ARE IMMUTABLE")
print("============================================================")

password = "  secret123  "

# This does NOT change the variable 'password'
password.strip() 

print(f"Wrong: {repr(password)} (It didn't change!)")

# You MUST save the result back to a variable
password = password.strip()

print(f"Right: {repr(password)} (Now it is saved)")

# Expected Output:
# Wrong: '  secret123  ' (It didn't change!)
# Right: 'secret123' (Now it is saved)

print("\n============================================================")
print("6) STRIP IS NOT REPLACE")
print("============================================================")

# .strip() only looks at the ENDS. It does not touch the middle.

sentence = "   space in the middle   "
cleaned = sentence.strip()

print(f"Original: {repr(sentence)}")
print(f"Stripped: {repr(cleaned)}")

# Notice: The spaces between 'in' and 'the' are STILL THERE.
# If you want to remove ALL spaces, use .replace(" ", "")

print("\n==================== END OF FILE ===========================")