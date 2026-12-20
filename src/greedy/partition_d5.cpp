#include <algorithm>
#include <functional>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
int main(){
    vector<pair<int,int>> intervals={{0,3},{1,4},{3,5}};
    sort(intervals.begin(),intervals.end());
    priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> Q;
    int count=0;
    for(auto [s,f]:intervals){
        int r;
        if(!Q.empty() && Q.top().first<=s){
            r=Q.top().second;
            Q.pop();
        } else r=count++;
        Q.push({f,r});
        cout << r << " ";
    }
    cout << "\nrooms = " << count << "\n";
}
