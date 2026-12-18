#include <iostream>
#include <algorithm>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);

    int n, q;
    cin >> n >> q;

    int A[n];
    for (int i = 0; i < n; i++) {
        cin >> A[i];
    }

    sort(A, A + n);

    while (q--) {
        int x;
        cin >> x;

        int l = 0;
        int r = n - 1;
        int ans = -1;

        while (l <= r) {
            int mid = l + (r - l) / 2;
            if (A[mid] >= x) {
                ans = A[mid]; // Store the value itself, not the index
                r = mid - 1;
            } else {
                l = mid + 1;
            }
        }

        cout << ans << "\n";
    }

    return 0;
}
