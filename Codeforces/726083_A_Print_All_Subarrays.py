import sys

def main():
    # Read all input from standard input efficiently
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    # Parse the number of elements
    n = int(input_data[0])
    
    # Parse the array elements
    a = [int(x) for x in input_data[1:n+1]]
    
    # Loop through each starting index L
    for L in range(n):
        # Loop through each ending index R (from L to the end of the array)
        for R in range(L, n):
            # Extract the subarray from index L to R (inclusive)
            # In Python slicing, a[L:R+1] includes elements from index L up to R
            subarray = a[L:R+1]
            
            # Print the subarray elements separated by spaces
            print(*(subarray))

if __name__ == '__main__':
    main()
