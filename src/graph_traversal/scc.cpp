#include <iostream>
#include <map>
#include <vector>
#include <queue>
#include <string>
#include <functional>
#include <algorithm>
using namespace std;
using Graph = map<char, vector<char>>;
map<char,int> d,f;
map<char,char> pi;
vector<char> finished;
int timer=0;
void dfs(const Graph& g, string order) {
    d.clear(); f.clear(); pi.clear(); finished.clear(); timer=0;
    function<void(char)> visit = [&](char u) {
        d[u]=++timer;
        for(char v:g.at(u)) {
            char kind = !d.count(v)?'T':!f.count(v)?'B':d[u]<d[v]?'F':'C';
            cout<<u<<v<<": "<<kind<<"\n";
            if(kind=='T') { pi[v]=u; visit(v); }
        }
        f[u]=++timer;
        finished.push_back(u);
    };
    for(char u:order) if(!d.count(u)) visit(u);
    for(auto [u,vs]:g) cout<<u<<": "<<d[u]<<"/"<<f[u]<<"\n";
}
int main(){
    Graph g={{'a',{'b'}},{'b',{'c','e','f'}},{'c',{'g','d'}},{'d',{'c','h'}},{'e',{'a','f'}},{'f',{'g'}},{'g',{'f','h'}},{'h',{'h'}}}, gt;
    dfs(g,"cbadefgh");
    for(auto [u,vs]:g) gt[u]={};
    for(auto [u,vs]:g) for(char v:vs) gt[v].push_back(u);
    map<char,bool> seen;
    function<void(char)> visit=[&](char u){
        seen[u]=true;cout<<u<<" ";
        for(char v:gt[u]) if(!seen[v]) visit(v);
    };
    for(auto it=finished.rbegin();it!=finished.rend();++it) if(!seen[*it]){
        visit(*it);cout<<"\n";
    }
}
