import sys

input = sys.stdin.readline
output= sys.stdout.write

def main():
    n = int(input())
    A = list(map(int, input().split()))
    
    sumt = 0
    for i in range(n):
        sumt += A[i]
    
    suml = 0
    for i in range(n):
        if suml == sumt - suml - A[i]:
            output(str(i))
            return
        suml += A[i]
        
    output("-1\n")

if __name__ == "__main__":
    main()
