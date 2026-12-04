#include <bits/stdc++.h>
using namespace std;
 
struct order{
    int orderId;
    int timestamp;
    int priority;
};
 
bool cmp(order a, order b){
    if (a.priority != b.priority){
        return a.priority > b.priority;
    }
    else if(a.priority == b.priority && a.timestamp == b.timestamp){
        return a.orderId < b.orderId;
    }
    else if(a.priority == b.priority){
        return a.timestamp < b.timestamp;
    }
}
 
int main() {
	int n;
	cin >> n;
	
	order arr[n];
	for(int i=0; i<n; i++){
	    cin >> arr[i].orderId >> arr[i].timestamp >> arr[i].priority;
	}
	
	sort(arr, arr+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << arr[i].orderId <<" "<<arr[i].timestamp<<" "<<arr[i].priority<<"\n";
	}
 
}