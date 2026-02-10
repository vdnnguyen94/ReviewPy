# 'r' means Read mode
# 'f' is just a variable name for the file
try:
    with open('data.txt', 'r') as f:
        # This works EXACTLY like sys.stdin from here on!
        lines = f.read().splitlines()
        
    for line in lines:
        print(line)
        
except FileNotFoundError:
    print("Error: File not found")