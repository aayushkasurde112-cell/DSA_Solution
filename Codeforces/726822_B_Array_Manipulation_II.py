import sys
input = sys.stdin.readline
output = sys.stdout.write

def main():
    n,q = map(int, input().split())
    A = [0] + list(map(int, input().split()))
    diff = [0]*(n+2)
    for _ in range (q):
        l,r,k = map(int, input().split())
        diff[l] += k 
        diff[r+1] -= k 
        
    for i in range (1,n+1):
        diff[i] += diff[i-1]
    
    for i in range (1,n+1):
        A[i] += diff[i]
    
    max_val = max(A[1:n+1])
    output(str(max_val))
            
if __name__ == "__main__":
    main()