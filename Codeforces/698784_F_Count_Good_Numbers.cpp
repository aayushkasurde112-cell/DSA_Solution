#include <bits/stdc++.h>
using namespace std;

bool isGood( int n, set<int>& st){
    return st.count(n);
}

int main() {
    int N,M,K;
    cin >> N >> M >> K;
    
    int A[N];
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }
    
    set<int>st;
 
    for (int i = 0; i < M; i++) {
        int x;
        cin >> x;
        st.insert(x);
    }
    
    int cnt = 0;
    for (int i = 0; i < K; i++) {
        if (isGood(A[i], st)){
            cnt++;
        };
    }
    cout << cnt << " ";
    
    
    for (int i = K; i < N; i++) {
        if (isGood(A[i], st)){
            cnt++;
        };
        if (isGood(A[i-K], st)){
            cnt--;
        };
        cout << cnt << " ";
    }
    return 0;
}
