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
    Graph g; for(char u:string("rstuvwxyz")) g[u]={};
    for(string edge:{"rs","rt","rw","su","sv","tu","uy","vw","vy","wx","wz","xy","xz"}){
        char u=edge[0],v=edge[1]; g[u].push_back(v);g[v].push_back(u);
    }
    map<char,int> d; map<char,char> pi;
    queue<char> q; q.push('s');d['s']=0;
    while(!q.empty()){
        char u=q.front();q.pop();
        for(char v:g[u]) if(!d.count(v)){d[v]=d[u]+1;pi[v]=u;q.push(v);}
    }
    for(auto [u,vs]:g) cout<<u<<": "<<d[u]<<" "<<(pi.count(u)?pi[u]:'-')<<"\n";
}
