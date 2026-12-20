#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Edge = pair<string, string>;

// Edmonds-Karp on capacities c; returns |f| and fills S (reachable in G_f)
int maxFlow(const vector<string>& V, map<Edge, int> c, vector<string>& S) {
    map<Edge, int> f;
    auto cf = [&](const string& u, const string& v) {
        if (c.count({u, v})) return c[{u, v}] - f[{u, v}];
        if (c.count({v, u})) return f[{v, u}];
        return 0;
    };
    int total = 0;
    while (true) {
        map<string, string> parent{{"s", "s"}};
        queue<string> Q; Q.push("s");
        while (!Q.empty()) {
            string u = Q.front(); Q.pop();
            for (auto& v : V)
                if (!parent.count(v) && cf(u, v) > 0) { parent[v] = u; Q.push(v); }
        }
        if (!parent.count("t")) {
            S.clear();
            for (auto& v : V) if (parent.count(v)) S.push_back(v);
            return total;
        }
        int d = 1 << 30;
        for (string v = "t"; v != "s"; v = parent[v]) d = min(d, cf(parent[v], v));
        for (string v = "t"; v != "s"; v = parent[v]) {
            string u = parent[v];
            if (c.count({u, v})) f[{u, v}] += d; else f[{v, u}] -= d;
        }
        total += d;
    }
}

int main() {
    vector<string> V = {"s", "a", "b", "c", "d", "e", "t"}, S;
    map<Edge, int> unit;                         // edge-disjoint paths
    for (Edge e : vector<Edge>{{"s","a"}, {"s","b"}, {"s","c"}, {"a","c"}, {"a","d"},
                               {"b","d"}, {"c","d"}, {"d","e"}, {"d","t"}, {"e","t"}})
        unit[e] = 1;
    cout << "edge-disjoint paths: " << maxFlow(V, unit, S) << ", S =";
    for (auto& v : S) cout << " " << v;
    cout << "\n";
    vector<string> W = {"s", "v1", "v2", "v3", "v4", "t"};
    map<Edge, int> c = {{{"s","v1"},16}, {{"s","v2"},13}, {{"v2","v1"},4},
                        {{"v1","v3"},12}, {{"v3","v2"},9}, {{"v2","v4"},14},
                        {{"v4","v3"},7}, {{"v3","t"},20}, {{"v4","t"},4}};
    for (int cap : {4, 5, 6, 7, 10}) {
        c[{"v4", "t"}] = cap;
        cout << "c(v4, t) = " << cap << ": max flow " << maxFlow(W, c, S) << "\n";
    }
}
