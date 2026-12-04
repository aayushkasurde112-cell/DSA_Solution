#include <bits/stdc++.h>
using namespace std;

struct Student{
    string name;
    int marks;
};

bool cmp(Student a, Student b){
    if (a.marks != b.marks){
        return a.marks > b.marks;
    }
    return a.name < b.name;
}

int main() {
	int n;
	cin >> n;
	
	Student arr[n];
	for(int i=0; i<n; i++){
	    cin >> arr[i].name >> arr[i].marks;
	}
	
	sort(arr, arr+n, cmp);
	
	for(int i=0; i<n; i++){
	    cout << arr[i].name <<" "<<arr[i].marks<<"\n";
	}

}
