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
	bool found = false;
	for(int i=0; i<K; i++){
	    if (freq[i]>1){
	        cout << (char)('a'+i);
	        found = true;
	    }
	}
    if(!found){
        cout<<"-1";
    }
}