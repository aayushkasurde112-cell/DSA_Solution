import sys

def main():
    input_data = sys.stdin.read().split()
    n = int(input_data[0])
    a = [int(x) for x in input_data[1:n+1]]

    for l in range(n):
        sum = 0
        for r in range(l,n):
            sum += a[r]
            print(sum)
            

if __name__ == '__main__':
    main()        
