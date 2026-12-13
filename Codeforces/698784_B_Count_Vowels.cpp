#include <bits/stdc++.h>
using namespace std;

 bool isVowel( char ch ){
    ch = tolower(ch);
    return (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch =='u');
}

int main() {
    int N, K;
    cin >> N >> K;
    
    char S[N];
    for (int i = 0; i < N; i++) {
        cin >> S[i];
    }
    
    int cnt = 0;
    for (int i = 0; i < K; i++) {
        if (isVowel(S[i])){
            cnt ++;
        }
    }
    cout << cnt << " ";
    
    for (int i = K; i < N; i++) {
        if (isVowel(S[i])){
            cnt ++;
        }
        if (isVowel(S[i - K])){
            cnt --;
        }
        cout << cnt << " " ;
    }

    return 0;
}
