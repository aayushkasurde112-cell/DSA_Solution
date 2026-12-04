#include <bits/stdc++.h>
using namespace std;
 
struct points{
    int x;
    int y;
};
 
bool cmp(points a, points b){
    if (a.x != b.x){
        return a.x < b.x;
    }
    return a.y < b.y;
}
 
int main() {
	int n;
	cin >> n;
	
	points arr[n];
	for(int i=0; i<n; i++){
	    cin >> arr[i].x >> arr[i].y;
	}
	
	sort(arr, arr+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << arr[i].x <<" "<<arr[i].y<<"\n";
	}
 
}