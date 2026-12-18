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
        int ans = 0;
        int ans1 = -1;
        int ans2 = -1;

        while (l <= r) {
            int mid = l + (r - l) / 2;
            if (A[mid] >= x) {
                ans1 = mid; 
                r = mid - 1;
            } else {
                l = mid + 1;
            }
        }
        
        int y;
        cin >> y;

        l = 0;
        r = n - 1;
        // int ans = 0;

        while (l <= r) {
            int mid = l + (r - l) / 2;
            if (A[mid] <= y) {
                ans2 = mid; 
                l = mid + 1;
            } else {
                r = mid - 1;
            }
        }
        if (ans1 == -1 || ans2 == -1 || ans1 > ans2) {
            ans = 0;
        } else {
            ans = ans2 - ans1 + 1;
        }


        cout << ans << "\n";
    }

    return 0;
}
