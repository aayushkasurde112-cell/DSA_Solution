#include <bits/stdc++.h>
using namespace std;

bool isPrime( int n){
    if (n <= 1){
        return false;
    }
    for(long long i=2; i*i<=n; i++){
        if(n%i ==0 ){
            return false;
        }
    }
    return true;
}

int main() {
    int N,K;
    cin >> N  >> K;
    
    int A[N];
    for (int i = 0; i < N; i++) {
        cin >> A[i];
    }

    int cnt = 0;
    int maxx = 0;
    int bestStart = 0;
    for (int i = 0; i < K; i++) {
        if (isPrime(A[i])){
            cnt++;
        };
    }
    maxx = cnt;
    
    
    for (int i = K; i < N; i++) {
        if (isPrime(A[i])){
            cnt++;
        };
        if (isPrime(A[i-K])){
            cnt--;
        };
    
        if (cnt > maxx){
            maxx = cnt;
            bestStart = i-K+1;
        };
    }
    
    for (int i = bestStart ; i< bestStart+K ; i++){
        cout << A[i] << " ";
    }
    
    return 0;
}
