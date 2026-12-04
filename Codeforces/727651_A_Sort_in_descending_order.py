import sys 
from functools import cmp_to_key
 
input = sys.stdin.readline
output = sys.stdout.write

def cmp(a,b):
    if a != b:
        return b-a
    return 0
    
def main():
    n = int(input())
    A = list(map(int ,input().split()))
    
    A.sort(key = cmp_to_key(cmp))
    
    output(" ".join(map(str, A)) + "\n")

if __name__ == "__main__":
    main()