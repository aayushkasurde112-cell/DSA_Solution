
import sys
 
input = sys.stdin.readline
print_out = sys.stdout.write

def digitsum( num) :
    ans = 0
    while(num!=0):
        ans += num%10
        num //= 10
    return ans
        
        
def main():
    n, q, k = map(int, input().split())
 
    a = list(map(int, input().split()))
 
    p = [0] * n
    current_sum = 0  
 
    for i in range(n):
        if digitsum(a[i]) == k:
            current_sum += 1
        p[i] = current_sum
        
    output = []
 
    for j in range(q):
        l, r = map(int, input().split())
 
        l -= 1
        r -= 1
 
        if l == 0:
            res = p[r]
        else:
            res = p[r] - p[l - 1]
 
        output.append(str(res))
 
    print_out("\n".join(output) + "\n")
 
 
if __name__ == "__main__":
    main()