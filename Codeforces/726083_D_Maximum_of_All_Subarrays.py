import sys

def main():
    input_data = sys.stdin.read().split()
    n = int(input_data[0])
    arr = [int(x) for x in input_data[1:n+1]]

    for l in range(n):
        mx = arr[l]
        for r in range(l,n):
            mx = max(mx, arr[r])
            print(mx)
            

if __name__ == '__main__':
    main()        

