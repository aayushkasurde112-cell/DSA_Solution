#include <bits/stdc++.h>
using namespace std;

bool bin_search(string S[],int N, string target){
    int l = 0;
    int r= N-1;
    while (l<=r){
        int mid = (l+r)/2;
        if (S[mid] == target){
            return true;
        }
        else if (S[mid] < target){
            l = mid + 1;
        }
        else {
            r = mid-1;
            
        }
    }
    return false;
}

int main() {
	int N;
	cin >> N ;
	string S[N];
	for(int i=0; i<N; i++){
	    cin >> S[i];
	}
	
    string target;
    cin >> target;
    if(bin_search(S, N, target)){
        cout << "YES" << "\n";
    }
    else{
        cout << "NO" << "\n";
    }
	return 0;
}
