#include <bits/stdc++.h>
using namespace std;
 
struct stock{
    string stockName;
    int price;
    int marketCap;
};
 
bool cmp(stock a, stock b){
    if (a.price != b.price){
        return a.price < b.price;
    }
    else if(a.price == b.price && a.marketCap == b.marketCap){
        return a.stockName < b.stockName;
    }
    else if(a.price == b.price){
        return a.marketCap > b.marketCap;
    }
}
 
int main() {
	int n;
	cin >> n;
	
	stock arr[n];
	for(int i=0; i<n; i++){
	    cin >> arr[i].stockName >> arr[i].price >> arr[i].marketCap;
	}
	
	sort(arr, arr+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << arr[i].stockName <<" "<<arr[i].price<<" "<<arr[i].marketCap<<"\n";
	}
 }