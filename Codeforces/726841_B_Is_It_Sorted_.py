# cook your dish here
import sys
input = sys.stdin.readline
output = sys.stdout.write
 
def main():
    n,q = map(int, input().split())
    A = [0] + list(map(int, input().split()))
    cont = [0]*(n)
    
    for i in range(1,n):
        if A[i] <= A[i+1]:
            cont[i]=1 
        else:
            cont[i]=0
            
    P = [0]*(n)
    summ = 0
    for i in range(1,n):
        summ += cont[i]
        P[i] = summ
        
    for i in range(q):
        l,r = map(int, input().split())
        
        if l == 0:
            sum = P[r-1]
        else :
            sum = P[r-1] - P[l-1]
            
        if sum == r-l:
            output("YES\n")
            
        else :
            output("NO\n")
 
            
if __name__ == "__main__":
    main()