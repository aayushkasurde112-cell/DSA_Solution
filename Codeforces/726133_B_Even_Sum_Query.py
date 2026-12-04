import sys

input = sys.stdin.readline

def main():
    n = int(input())
    a = list(map(int, input().split()))
    q = int(input())

    p = [0] * n
    sum = 0

    for i in range(n):
        if i%2 == 1:
            sum += a[i]
        else:
            sum += 0
        p[i] = sum

    for j in range(q):
        l ,r = map(int, input().split())

        l -= 1
        r -= 1

        if l == 0:
            print (p[r])
        else :
            print (p[r]-p[l-1])


if __name__ == '__main__':
    main()        
