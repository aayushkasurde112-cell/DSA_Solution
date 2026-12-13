#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, K;
    cin >> N >> K;
    
    int A[N];
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }

    int ones = 0, zeros = 0;
    
    for (int i = 0; i < K; i++) {
        if (A[i] == 1) ones++;
        else zeros++;
    }
    int maxx = ones + min(zeros, 1);
    
    for (int i = K; i < N; i++) {

        if (A[i] == 1) ones++;
        else zeros++;
        

        if (A[i - K] == 1) ones--;
        else zeros--;
        
        maxx = max(maxx, ones + min(zeros, 1));
    }
    
    cout << maxx << "\n";
    return 0;
}
