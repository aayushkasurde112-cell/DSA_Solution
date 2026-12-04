import sys 
from functools import cmp_to_key
 
input = sys.stdin.readline
output = sys.stdout.write
 
def cmp(a,b):
    la = abs(a) % 10
    lb = abs(b) % 10
    
    if la != lb:
        return la - lb
     
    return a - b
    
def main():
    n = int(input())
    A = list(map(int ,input().split()))
    
    A.sort(key = cmp_to_key(cmp))
    
    output(" ".join(map(str, A)) + "\n")
 
if __name__ == "__main__":
    main()