#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Edge = pair<string, string>;
using Path = vector<string>;

const vector<string> V = {"s", "v1", "v2", "v3", "v4", "t"};
map<Edge, int> c = {{{"s","v1"},16}, {{"s","v2"},13}, {{"v2","v1"},4},
                    {{"v1","v3"},12}, {{"v3","v2"},9}, {{"v2","v4"},14},
                    {{"v4","v3"},7}, {{"v3","t"},20}, {{"v4","t"},4}};
map<Edge, int> f;

int cf(const string& u, const string& v) {          // equation (24.2)
    if (c.count({u, v})) return c[{u, v}] - f[{u, v}];
    if (c.count({v, u})) return f[{v, u}];
    return 0;
}

Path bfsPath(const string& s, const string& t) {     // Edmonds-Karp
    map<string, string> parent{{s, s}};
    queue<string> Q; Q.push(s);
    while (!Q.empty() && !parent.count(t)) {
        string u = Q.front(); Q.pop();
        for (auto& v : V)                            // heads in the order of V
            if (cf(u, v) > 0 && !parent.count(v)) { parent[v] = u; Q.push(v); }
    }
    if (!parent.count(t)) return {};
    Path p = {t};
    while (p.back() != s) p.push_back(parent[p.back()]);
    reverse(p.begin(), p.end());
    return p;
}

int value() { return f[{"s","v1"}] + f[{"s","v2"}]; }

void fordFulkerson(vector<Path> fixed) {
    for (auto& [e, x] : c) f[e] = 0;                 // lines 1-2
    size_t k = 0;
    while (true) {
        Path p = k < fixed.size() ? fixed[k++] : bfsPath("s", "t");
        if (p.empty()) break;                        // line 3
        int cfp = 1 << 30;                           // line 4
        for (size_t i = 0; i + 1 < p.size(); i++) cfp = min(cfp, cf(p[i], p[i + 1]));
        for (size_t i = 0; i + 1 < p.size(); i++) {  // line 5
            string u = p[i], v = p[i + 1];
            if (c.count({u, v})) f[{u, v}] += cfp;   // lines 6-7
            else f[{v, u}] -= cfp;                   // line 8
        }
        for (size_t i = 0; i < p.size(); i++) cout << (i ? " " : "") << p[i];
        cout << "  c_f(p) = " << cfp << "  |f| = " << value() << "\n";
    }
}

int main() {
    cout << "Figure 24.6\n";
    fordFulkerson({{"s","v1","v3","v2","v4","t"}, {"s","v2","v1","v3","t"},
                   {"s","v1","v2","v3","t"}, {"s","v2","v4","v3","t"},
                   {"s","v1","v3","t"}});
    cout << "Edmonds-Karp\n";
    fordFulkerson({});
}
