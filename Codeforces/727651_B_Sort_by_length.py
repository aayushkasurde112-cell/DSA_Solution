import sys 
from functools import cmp_to_key
 
input = sys.stdin.readline
output = sys.stdout.write

def cmp(a,b): 
    if len(a) != len(b):
        return len(a)-len(b)
    
    if a< b:
        return -1
    if a > b:
        return 1
        
    return 0 
def main():
    n = int(input())
    A = [input().strip() for _ in range(n)]
    
    A.sort(key = cmp_to_key(cmp))
    
    output("\n".join(A) + "\n")

if __name__ == "__main__":
    main()