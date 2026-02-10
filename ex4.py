my_list = ["apple", "banana"]

# --- ADDING ---
my_list.append("cherry")       # Adds to the END: ["apple", "banana", "cherry"]
my_list.insert(1, "orange")    # Inserts at INDEX 1: ["apple", "orange", "banana", "cherry"]
my_list.extend(["grape", "kiwi"]) # Adds MULTIPLE items at end

# --- REMOVING ---
my_list.remove("banana")       # Removes by VALUE (First occurrence only)
popped_item = my_list.pop()    # Removes & Returns the LAST item ("kiwi")
my_list.pop(0)                 # Removes item at INDEX 0 ("apple")
del my_list[1]                 # Deletes item at INDEX 1 directly

# --- UPDATING ---
my_list[0] = "mango"           # Changes item at Index 0 to "mango"

my_dict = {"name": "Alex", "role": "Admin", "score": 85}

# --- ADDING / UPDATING ---
# If key exists, it updates. If not, it adds new.
my_dict["location"] = "Toronto"  # Adds new key
my_dict["score"] = 90            # Updates existing key

# --- REMOVING ---
my_dict.pop("role")              # Removes key "role" and returns value "Admin"
del my_dict["location"]          # Deletes key "location" (No return)

# --- ACCESSING ---
# Safe way (Doesn't crash if key missing)
print(my_dict.get("salary", 0))  # Returns 0 if "salary" doesn't exist

# --- LOOPING ---
# Getting Keys
keys = list(my_dict.keys())      # ["name", "score"]

# Getting Values
values = list(my_dict.values())  # ["Alex", 90]

# Getting Both
items = list(my_dict.items())    # [("name", "Alex"), ("score", 90)]