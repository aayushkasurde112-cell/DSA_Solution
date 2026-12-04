#include <bits/stdc++.h>
using namespace std;

bool cmp(int a, int b){
    int maga = abs(a);
    int magb = abs(b);
    if(maga != magb){
        return maga < magb;
    }
    return a<b;
}

int main() {
	int n;
	cin >> n;
	
	int A[n];
	for(int i=0; i<n; i++){
	    cin >> A[i];
	}
	
	sort(A, A+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << A[i] <<" ";
	}

}
