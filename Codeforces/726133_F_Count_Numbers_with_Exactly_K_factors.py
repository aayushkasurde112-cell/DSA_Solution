import sys

# Fast I/O
input = sys.stdin.readline
print_out = sys.stdout.write

def precompute_factors(max_val):
    # factor_counts[i] will store the number of factors of i
    factor_counts = [0] * (max_val + 1)
    
    # Sieve technique: Each 'i' acts as a factor for its multiples
    for i in range(1, max_val + 1):
        for j in range(i, max_val + 1, i):
            factor_counts[j] += 1
            
    return factor_counts

def main():
    # Read first line cleanly
    line = input().split()
    if not line:
        return
    
    n, q, k = map(int, line)
    a = list(map(int, input().split()))
    
    # 1. Find the maximum element in A to limit our sieve size
    max_a = max(a) if a else 0
    
    # 2. Precompute all factor counts up to max_a in O(max_a * log(max_a))
    factor_counts = precompute_factors(max_a)
    
    # 3. Build prefix sum array in O(N)
    p = [0] * n
    current_sum = 0
    for i in range(n):
        if factor_counts[a[i]] == k:
            current_sum += 1
        p[i] = current_sum
        
    # 4. Answer each query in O(1)
    output = []
    for _ in range(q):
        q_line = input().split()
        if not q_line:
            continue
        l, r = map(int, q_line)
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
