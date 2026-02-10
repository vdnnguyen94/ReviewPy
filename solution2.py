import sys
## cat exp1.txt | solution2.py
def get_server_stats(lines):
    # Dictionary to store total time and count
    # Example: server_data = {"web-01": [total_time, count]} 
    # OR use two dicts: total_time = {}, counts = {}
    
    server_stats = {} 
    
    for line in lines:
        # --- YOUR LOGIC HERE ---
        if "#" in line:
            continue
        line=line.strip().replace(" ","").lower()
        parts=line.split(",")
        if float(parts[4]) == 200:
            server=parts[1]
            if server in server_stats:
                server_stats[server][0] += float(parts[3].strip())
                server_stats[server][1] += 1
            else:
                server_stats[server]=[float(parts[3].strip()),1]
    result1={}             
    for server in server_stats:
        res=server_stats[server][0]
        count=server_stats[server][1]
        avgres=float(res/count)
        result1[server]=avgres

    results=sorted(result1.items(), key=lambda x: x[1], reverse=True)
    
    return results # Should return list like [('app-01', 200.0), ('web-02', 150.0)]

# --- MAIN BLOCK (Do not change this part) ---
if __name__ == '__main__':
    input_lines = sys.stdin.read().splitlines()
    stats = get_server_stats(input_lines)
    
    for server, avg in stats:
        print(f"Server: {server} | Avg Latency: {avg:.2f}ms")