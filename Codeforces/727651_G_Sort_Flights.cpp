#include <bits/stdc++.h>
using namespace std;
struct timee{
    int flightNumber;
    int deptTime;
    string dest;
};
bool cmp(timee a, timee b){
    if (a.deptTime != b.deptTime){
        return a.deptTime < b.deptTime;
    }
    return a.flightNumber < b.flightNumber;
}
int main() {
	int n;
	cin >> n;
	timee arr[n];
	for(int i=0; i<n; i++){
	    cin >> arr[i].flightNumber >> arr[i].deptTime >> arr[i].dest;
	}
	sort(arr, arr+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << arr[i].flightNumber <<" "<<arr[i].deptTime<<" "<<arr[i].dest<<"\n";
	}
}