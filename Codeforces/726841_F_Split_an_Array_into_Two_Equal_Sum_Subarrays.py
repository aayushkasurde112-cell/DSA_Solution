import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    a = [int(x) for x in input_data[1:n+1]]
    
    total_sum = sum(a)
    
    if total_sum % 2 != 0 or n < 2:
        print("NO")
        return
        
    target = total_sum // 2
    current_sum = 0
    
    for i in range(n - 1):
        current_sum += a[i]
        if current_sum == target:
            print("YES")
            return
            
    print("NO")

if __name__ == '__main__':
    solve()
