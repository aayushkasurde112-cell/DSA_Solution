#include <bits/stdc++.h>
using namespace std;
#define K 26
 
int main(){
    int freq[K] = {0};
    string s;
    cin >> s;
    int N = s.length();
    
    for (int i=0; i<N; i++){
        freq[s[i]-'a']++;
    }
    
    bool res = false;
    // Loop through the string 's' (0 to N-1) instead of K
    for(int i=0; i<N; i++){
        if (freq[s[i]-'a'] == 1){
            cout << s[i];
            res = true;
            break;
        }
    }
    
    if(res!=true){
        cout<<"-1";
    }
}
