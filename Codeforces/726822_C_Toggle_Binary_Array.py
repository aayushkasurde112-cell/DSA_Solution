import sys
input = sys.stdin.readline
output = sys.stdout.write

def main():
    n,q = map(int, input().split())
    A = [0] + list(map(int, input().split()))
    diff = [0]*(n+2)
    for _ in range (q):
        l,r = map(int, input().split())
        diff[l] += 1 
        diff[r+1] -= 1
        
    for i in range (1,n+1):
        diff[i] += diff[i-1]
    
    for i in range (1,n+1):
        if diff[i]%2 != 0:
            if A[i] == 0:
                A[i] = 1
            else :
                A[i] = 0
                
            
    for i in range (1,n+1):
        output(str(A[i]) + " ")
    
            
if __name__ == "__main__":
    main()