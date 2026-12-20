#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
int main() {
    vector<pair<int,int>> jobs={{3,6},{2,8},{1,9},{4,9},{3,14},{2,15}};
    vector<int> order(jobs.size());
    iota(order.begin(),order.end(),0);
    stable_sort(order.begin(),order.end(),[&](int a,int b){
        return jobs[a].second < jobs[b].second;
    });
    int end=0,L=0;
    for(int i:order){
        end+=jobs[i].first;
        L=max(L,end-jobs[i].second);
        cout << i << " ";
    }
    cout << "\nL = " << L << "\n";
}
