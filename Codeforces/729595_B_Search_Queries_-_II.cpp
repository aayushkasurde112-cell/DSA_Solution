#include <bits/stdc++.h>
using namespace std;

int bin_search(int A[],int N, int target){
    int l = 0;
    int r= N-1;
    while (l<=r){
        int mid = (l+r)/2;
        if (A[mid] == target){
            return mid+1;
        }
        else if (A[mid] < target){
            r = mid-1;
        }
        else {
            l = mid + 1;
            
        }
    }
    return -1;
}

int main() {
	int N,Q;
	cin >> N >> Q;
	int A[N];
	for(int i=0; i<N; i++){
	    cin >> A[i];
	}
	
	for (int i=0; i<Q; i++){
	    int target;
	    cin >> target;
	    cout << bin_search(A, N, target) << "\n";
	    
	}
	return 0;
}
