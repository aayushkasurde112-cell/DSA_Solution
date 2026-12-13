#include <bits/stdc++.h>
using namespace std;

bool isGood(long long sum, long long T, long long K){
    return sum >= T*K;
}

int main() {
    int N, K;
    long long T;
    cin >> N >> K >> T;
    
    int A[N];
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }
    
    long long sum = 0;
    int cnt = 0;
    for (int i = 0; i < K; i++) {
        sum += A[i];
    }
    if (isGood(sum, T, K)){
            cnt++;
        };
    
    for (int i = K; i < N; i++) {
        sum += A[i];
        sum -= A[i - K];
        if (isGood(sum, T, K)){
            cnt++;
        };
    }
    cout << cnt << " ";
    return 0;
}
