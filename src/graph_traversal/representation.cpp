#include <iostream>
#include <map>
#include <vector>
#include <queue>
#include <string>
#include <functional>
#include <algorithm>
using namespace std;
using Graph = map<char, vector<char>>;
int main(){
    vector<vector<int>> adj(6), A(6,vector<int>(6));
    for(auto [u,v]:vector<pair<int,int>>{{1,2},{1,5},{2,5},{2,3},{2,4},{3,4},{4,5}}){
        adj[u].push_back(v); adj[v].push_back(u);
        A[u][v]=A[v][u]=1;
    }
    for(int u=1;u<=5;u++){
        cout<<u<<": "; for(int v:adj[u]) cout<<v<<" ";
        cout<<"| "; for(int v=1;v<=5;v++) cout<<A[u][v]<<" ";
        cout<<"\n";
    }
}
