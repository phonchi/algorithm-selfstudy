#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int main(){
    vector<pair<int,int>> items={{10,60},{20,100},{30,120}};
    sort(items.begin(),items.end(),[](auto a,auto b){
        return a.second*b.first > b.second*a.first;
    });
    int W=50, remaining=W, wrong=0;
    double fractional=0;
    for(auto [w,v]:items){
        int take=min(remaining,w);
        fractional+=double(take)*v/w;
        remaining-=take;
    }
    remaining=W;
    vector<int> dp(W+1);
    for(auto [w,v]:items){
        if(w<=remaining){wrong+=v;remaining-=w;}
        for(int c=W;c>=w;--c) dp[c]=max(dp[c],v+dp[c-w]);
    }
    cout << fractional << "\n" << wrong << " " << dp[W] << "\n";
}
