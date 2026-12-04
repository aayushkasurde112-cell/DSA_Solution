import sys

input = sys.stdin.readline
print_out = sys.stdout.write


def main():
    # FIXED: Read both N and Q from the first line together
    n, q = map(int, input().split())

    a = list(map(int, input().split()))

    p = [0] * n
    current_sum = 0  # Renamed 'sum' to avoid shadowing built-in

    for i in range(n):
        current_sum += a[i] * a[i]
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
