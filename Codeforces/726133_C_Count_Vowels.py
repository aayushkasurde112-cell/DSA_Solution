import sys
input = sys.stdin.readline

def main():
    n = int(input())
    a = input().strip()
    q = int(input())

    p = [0] * n
    vowels = {"a", "e", "i", "o", "u"}
    sum = 0

    for i in range(n):
        char = a[i]
        if char.lower() in vowels:
            sum += 1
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
