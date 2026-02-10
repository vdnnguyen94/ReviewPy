import sys

# cat prob4_2.txt | py problem4_2.py
class Solution:
    @staticmethod
    def main():
        lines=sys.stdin.read().splitlines()
        array=list(map(int, (lines[1].split())))
        #print(f"debug: {array}")
        size=len(array)
        k=int(lines[2].strip())
        #print(f"debug size: {size}, k: {k}")

        max_read=0
        cur_read=0

        for i in range(size):
            num=array[i]

            if num >= 80:
                cur_read += 1
            if i>=k and array[i-k] >= 80:
                cur_read -=1
            if i>=k-1:
                max_read=max(cur_read,max_read)

        return(max_read)


        

if __name__=="__main__":
    result=Solution.main()
    print(f"max read: {result}")