import sys

input = sys.stdin.readline
output= sys.stdout.write

def main():
    n,q = map(int, input().split())
    A = [0] + list(map(int, input().split()))
    cont = [0]*(n+1)

    for i in range(1,n):
        if A[i]>A[i-1] and A[i]>A[i+1]:
            cont[i] = 1
        else:
            cont[i] = 0

    P = [0]*(n+1)
    summ = 0
    for i in range(1,n):
        summ += cont[i]
        P[i] = summ


    for _ in range(q):
        l, r = map(int, input().split())
        
        if r-l < 2:
            output("0\n")
        else:
            ans = P[r-1] - P[l]
            output(str(ans)+"\n")


if __name__ == "__main__":
    main()
