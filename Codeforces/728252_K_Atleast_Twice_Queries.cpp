#include <bits/stdc++.h>
using namespace std;
 
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int q;
    cin >> q;
    int cnt = 0;
    const int K = 1e5 + 1;
    int freq[K]={0};
    int ans = 0;
    
    for(int i=0; i<q; i++){
        
        int ch;
        cin >> ch;
        
        if(ch==1){
            int x;
            cin >> x;
            
            if (freq[x]==0){
                cnt ++;
            }
            
            freq[x]++;
            if (freq[x]==2){
                ans++;
            }
            
            
        }else if(ch==2){
            int x;
            cin >> x;
            
            if (freq[x]>0){
                freq[x]--;
                if (freq[x]==0){
                cnt --;
                }if (freq[x]==1){
                ans --;
            }
            }
            
            
        }else{
            cout << ans <<"\n";
            
        }
        
    }
}