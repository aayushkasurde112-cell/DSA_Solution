#include <bits/stdc++.h>
using namespace std;
long long refx, refy;
struct integer{
    long long x;
    long long y;
};
 
bool cmp(integer a, integer b){
    long long distA = (((a.x-refx)*(a.x-refx))+((a.y-refy)*(a.y-refy)));
    long long distB = (((b.x-refx)*(b.x-refx))+((b.y-refy)*(b.y-refy)));
    if(distA != distB){
        return distA < distB;
    }else if(distA == distB && a.x == b.x){
        return a.y < b.y;
    }else{
        return a.x < b.x;
    }
}
 
int main() {
	int n;
	cin >> n >> refx >> refy;

	integer arr[n];
	for(int i=0; i<n; i++){
	    cin >> arr[i].x >> arr[i].y;
	}
	
	sort(arr, arr+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << arr[i].x <<" "<<arr[i].y<<"\n";
	}
 
}