#include <bits/stdc++.h>
using namespace std;

bool possible(long long mid, const vector<int>& A, int d) {
    int n = A.size();
    int dayR = 1;
    long long initA = A[0];
    
    for (int i = 1; i < n; i++) {
        if (initA + A[i] <= mid) {
            initA += A[i];
        } else {
            dayR++;
            initA = A[i];
        }
    }
    return dayR <= d;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int n, d;
    if (!(cin >> n >> d)) return 0;

    vector<int> A(n);
    for (int i = 0; i < n; i++) {
        cin >> A[i];
    }

    long long l = *max_element(A.begin(), A.end());
    long long r = accumulate(A.begin(), A.end(), 0LL);
    long long ans = -1;

    while (l <= r) {
        long long mid = l + (r - l) / 2;

        if (possible(mid, A, d)) {
            ans = mid;
            r = mid - 1;
        } else {
            l = mid + 1;
        }
    }

    cout << ans << "\n";
    return 0;
}
