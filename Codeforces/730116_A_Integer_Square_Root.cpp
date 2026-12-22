#include <bits/stdc++.h>
using namespace std;

#define int long long

signed main() {
	int N;
	cin >> N;
	int l= 1;
	int r = N;
	int ans = 0;
	while(l<=r){
	    int m = l+(r-l)/2;
	    if (m <= N/m){
	        ans = m;
	        l = m + 1;
	    }else{
	        r = m - 1;
	    }
	}
	cout << ans <<"\n";
	return 0;
}
