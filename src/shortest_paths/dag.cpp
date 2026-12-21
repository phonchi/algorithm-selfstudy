#include <algorithm>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <limits>
#include <functional>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Graph = map<char, vector<pair<char, double>>>;   // Adj[u] = (v, w(u, v))

string fmt(double x) { return x == INF ? "inf" : to_string((long long)x); }

int main() {
    Graph G;                                           // Figure 22.5
    for (char v : string("rstxyz")) G[v];
    for (auto [u, v, w] : {tuple{'r','s',5}, {'r','t',3}, {'s','t',2}, {'s','x',6},
             {'t','x',7}, {'t','y',4}, {'t','z',2}, {'x','y',-1}, {'x','z',1}, {'y','z',-2}})
        G[u].push_back({v, w});

    vector<char> order; map<char, bool> seen;          // line 1: DFS topological sort
    function<void(char)> visit = [&](char u) {
        seen[u] = true;
        for (auto [v, w] : G[u]) if (!seen[v]) visit(v);
        order.push_back(u);                            // finished: append
    };
    for (auto& [u, adj] : G) if (!seen[u]) visit(u);
    reverse(order.begin(), order.end());               // decreasing finish time

    map<char, double> d; map<char, char> pi;           // line 2
    for (auto& [v, adj] : G) { d[v] = INF; pi[v] = '-'; }
    d['s'] = 0;
    for (char u : order) {                             // lines 3-5
        for (auto [v, w] : G[u])
            if (d[v] > d[u] + w) { d[v] = d[u] + w; pi[v] = u; }
        cout << "after " << u << ":";
        for (auto& [v, adj] : G) cout << " " << fmt(d[v]);
        cout << "\n";
    }
    for (auto& [v, adj] : G) cout << v << ": d=" << fmt(d[v]) << " pi=" << pi[v] << "\n";
}
