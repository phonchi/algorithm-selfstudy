#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Edge = pair<string, string>;
using Path = vector<string>;

// Ford-Fulkerson with BFS after a forced first path; useReverse = allow reverse residual edges
int run(const vector<string>& V, map<Edge, int> c, Path first, bool useReverse) {
    map<Edge, int> f;
    auto cf = [&](const string& u, const string& v) {
        if (c.count({u, v})) return c[{u, v}] - f[{u, v}];
        if (useReverse && c.count({v, u})) return f[{v, u}];
        return 0;
    };
    int total = 0;
    while (true) {
        Path p;
        if (!first.empty()) { p = first; first.clear(); }
        else {
            map<string, string> parent{{"s", "s"}};
            queue<string> Q; Q.push("s");
            while (!Q.empty()) {
                string u = Q.front(); Q.pop();
                for (auto& v : V)
                    if (!parent.count(v) && cf(u, v) > 0) { parent[v] = u; Q.push(v); }
            }
            if (!parent.count("t")) return total;
            p = {"t"};
            while (p.back() != "s") p.push_back(parent[p.back()]);
            std::reverse(p.begin(), p.end());
        }
        int d = 1 << 30;
        for (size_t i = 0; i + 1 < p.size(); i++) d = min(d, cf(p[i], p[i + 1]));
        for (size_t i = 0; i + 1 < p.size(); i++) {
            if (c.count({p[i], p[i + 1]})) f[{p[i], p[i + 1]}] += d;
            else f[{p[i + 1], p[i]}] -= d;
        }
        total += d;
    }
}

int main() {
    map<Edge, int> D = {{{"s","u"},1}, {{"s","v"},1}, {{"u","v"},1}, {{"u","t"},1}, {{"v","t"},1}};
    vector<string> VD = {"s", "u", "v", "t"};
    cout << "diamond: without reverse edges " << run(VD, D, {"s","u","v","t"}, false)
         << ", with " << run(VD, D, {"s","u","v","t"}, true) << "\n";
    map<Edge, int> c = {{{"s","v1"},16}, {{"s","v2"},13}, {{"v2","v1"},4},
                        {{"v1","v3"},12}, {{"v3","v2"},9}, {{"v2","v4"},14},
                        {{"v4","v3"},7}, {{"v3","t"},20}, {{"v4","t"},4}};
    vector<string> V = {"s", "v1", "v2", "v3", "v4", "t"};
    Path a = {"s", "v1", "v3", "v2", "v4", "t"};
    cout << "Figure 24.6 after path (a): without reverse edges " << run(V, c, a, false)
         << ", with " << run(V, c, a, true) << "\n";
}
