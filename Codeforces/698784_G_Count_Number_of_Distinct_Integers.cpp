#include <bits/stdc++.h>
using namespace std;

int main() {
    int N, K;
    cin >> N >> K;
    
    int A[N];
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }
    
    map<int, int> mp;
    
    for (int i = 0; i < K; i++) {
        mp[A[i]]++;
    }
    cout << mp.size() << " ";
    
    for (int i = K; i < N; i++) {
        mp[A[i]]++;
        mp[A[i-K]]--;
        if (mp[A[i-K]] == 0){
            mp.erase(A[i-K]);
        }
        cout << mp.size() << " ";
    }
    return 0;
}
