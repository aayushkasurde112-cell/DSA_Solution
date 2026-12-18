#include <bits/stdc++.h>
using namespace std;

int const FIRST = 1;
int const LAST = 2;

int search(int A[],int N, int target, int config){
    int l = 0;
    int r= N-1;
    int ans = -1;
    while (l<=r){
        int mid = (l+r)/2;
        if (A[mid] == target){
            ans = mid;
            if (config == FIRST){
                r = mid -1;
            }else if( config == LAST) {
                l = mid + 1;
            }
        }
        else if (A[mid] < target){
            l = mid + 1;
        }
        else {
            r = mid-1;
        }
    }
    return (ans == -1)? -1 : ans+1;
}

int main() {
	int N,Q;
	cin >> N >> Q;
	int A[N];
	for(int i=0; i<N; i++){
	    cin >> A[i];
	}
	
    sort(A, A+N);
    
	for (int i=0; i<Q; i++){
	    int target;
	    cin >> target;
	    int first = search(A, N, target, FIRST);
	    int last = search(A, N, target, LAST);
	    if (first == -1){
	        cout << "0" << "\n";
	    }
	    else{
	        cout << last - first + 1 << "\n";
	    }
	}
	return 0;
}
