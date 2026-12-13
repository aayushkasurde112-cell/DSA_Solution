#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, K;
    cin >> N >> K;
    
    int A[N];
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }
    
    long long sum = 0;
    for (int i = 0; i < K; i++) {
        sum += A[i];
    }
    long long maxn = sum;
    
    for (int i = K; i < N; i++) {
        sum += A[i];
        sum -= A[i - K];
        maxn = max(maxn, sum); 
    }
    
    cout << maxn ;
    return 0;
}
