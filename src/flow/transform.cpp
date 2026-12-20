#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <tuple>
#include <vector>
#include <algorithm>
using namespace std;
using Edges = vector<tuple<string, string, long long>>;

// Edmonds-Karp; R[u][v] = c(u, v) - f(u, v) + f(v, u)
long long maxFlow(const Edges& edges, const string& s, const string& t) {
    map<string, map<string, long long>> R;
    for (auto& [u, v, c] : edges) { R[u][v] += c; R[v][u] += 0; }
    long long total = 0;
    while (true) {
        map<string, string> parent{{s, s}};
        queue<string> Q; Q.push(s);
        while (!Q.empty() && !parent.count(t)) {
            string u = Q.front(); Q.pop();
            for (auto& [v, c] : R[u])
                if (c > 0 && !parent.count(v)) { parent[v] = u; Q.push(v); }
        }
        if (!parent.count(t)) return total;
        long long d = -1;
        for (string v = t; v != s; v = parent[v]) {
            long long r = R[parent[v]][v];
            d = d < 0 ? r : min(d, r);
        }
        for (string v = t; v != s; v = parent[v]) {
            R[parent[v]][v] -= d;
            R[v][parent[v]] += d;
        }
        total += d;
    }
}

int main() {
    Edges base = {{"s","v1",16}, {"s","v2",13}, {"v2","v1",4}, {"v1","v3",12},
                  {"v3","v2",9}, {"v2","v4",14}, {"v4","v3",7}, {"v3","t",20},
                  {"v4","t",4}};
    Edges anti = base, split = base;
    anti.push_back({"v1", "v2", 10});                 // Figure 24.2(a)
    split.push_back({"v1", "v'", 10});                // Figure 24.2(b)
    split.push_back({"v'", "v2", 10});
    cout << "Figure 24.2(a): " << maxFlow(anti, "s", "t") << "\n";
    cout << "Figure 24.2(b): " << maxFlow(split, "s", "t") << "\n";
    Edges multi = {{"s1","a",10}, {"s2","a",12}, {"s2","b",5}, {"s3","b",8},
                   {"s3","c",14}, {"a","t1",3}, {"b","t1",15}, {"b","t2",6},
                   {"c","t2",20}};
    const long long BIG = 1000000000;                 // stands for infinity
    for (string x : {"s1", "s2", "s3"}) multi.push_back({"s", x, BIG});
    for (string x : {"t1", "t2"}) multi.push_back({x, "t", BIG});
    cout << "Figure 24.3(b): " << maxFlow(multi, "s", "t") << "\n";
}
