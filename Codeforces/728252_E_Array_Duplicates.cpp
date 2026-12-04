#include <bits/stdc++.h>
using namespace std;
 
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n;
    cin >> n;
    int A[n];
    
    const int K = 1e5 + 1;
    int freq[K] = {0};
    
	for (int i=0; i<n; i++){
	    cin >> A[i];
	    freq[A[i]]++;
	}
	vector<int> duplicates;
	for(int i=0; i<K; i++){
	    if (freq[i]>1){
	        duplicates.push_back(i);
	    }
	}
    if(duplicates.empty()){
        duplicates.push_back(-1);
    }
    for(int num: duplicates){
        cout << num <<" ";
    }
}