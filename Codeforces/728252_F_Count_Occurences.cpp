#include <bits/stdc++.h>
using namespace std;
 
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n;
    cin >> n;
    int A[n];
    
    const int K = 1e6 + 1;
    int freq[K] = {0};
    
	for (int i=0; i<n; i++){
	    cin >> A[i];
	    freq[A[i]]++;
	}
	for(int i=0; i<K; i++){
	    if (freq[i]>0){
	        cout << i <<" "<< freq[i]<<"\n";
	}
	}
    
}