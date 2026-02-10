import sys
# cat prob4_1.txt | py problem4.py
class Solution:
    @staticmethod
    def main():
        lines=sys.stdin.read().splitlines()
        size=int(lines[0].strip())
        line1=lines[1].strip()
        array=list(map(int, line1.split()))
        print(f"line1: {line1}")
        print(f"array: {array}")
        k=int(lines[2].strip())
        print(f"k: {k}")
        current_sum=0
        max_sum=0
        for i in range(size):
            current_sum += array[i]

            if i >= k:
                current_sum -= array[i- k]
            
            if i >= k-1:
                max_sum=max(current_sum,max_sum)
        
        print(max_sum)

if __name__ == "__main__":
    Solution.main()