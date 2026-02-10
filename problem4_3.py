import sys

# cat prob4_3.txt | py problem4_3.py

class Solution:
    @staticmethod
    def main():
        lines=sys.stdin.read().splitlines()
        array=list(map(int, lines[1].strip().split()))
        print(f"Debug lines: {lines}")
        print(f"array: {array}")

        size=len(array)
        min_sum = int(lines[2].strip())
        print(f"size: {size}, k {min_sum}")

        cur_sum=0
        smallest_size=float('inf')
        left=0
        for i in range(size):

            cur_sum += array[i]

            while cur_sum>= min_sum:
                smallest_size=min(smallest_size, i - left +1)
                cur_sum -= array[left]
                left +=1


        print(0 if smallest_size == float('inf') else smallest_size)



if __name__=="__main__":
    Solution.main()

