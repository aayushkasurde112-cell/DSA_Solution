#include <bits/stdc++.h>
using namespace std;

int first_search(int A[],int N, int target){
    int l = 0;
    int r= N-1;
    int ans = -1;
    while (l<=r){
        int mid = (l+r)/2;
        if (A[mid] == target){
            ans = mid;
            r = mid-1;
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

int last_search(int A[],int N, int target){
    int l = 0;
    int r= N-1;
    int ans = -1;
    while (l<=r){
        int mid = (l+r)/2;
        if (A[mid] == target){
            ans = mid;
            l = mid+1;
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
	
	for (int i=0; i<Q; i++){
	    int target;
	    cin >> target;
	    int first = first_search(A, N, target);
	    if (first == -1 ){
	        cout << "-1" << "\n";
	    }else {
	        cout << first << " " << last_search(A, N, target) << "\n";
	    }
	}
	return 0;
}
