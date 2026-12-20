#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Edge = pair<string, string>;
using Path = vector<string>;

vector<string> V;
map<Edge, int> c, f;

int cf(const string& u, const string& v) {
    if (c.count({u, v})) return c[{u, v}] - f[{u, v}];
    if (c.count({v, u})) return f[{v, u}];
    return 0;
}
Path bfsPath() {
    map<string, string> parent{{"s", "s"}};
    queue<string> Q; Q.push("s");
    while (!Q.empty() && !parent.count("t")) {
        string u = Q.front(); Q.pop();
        for (auto& v : V)
            if (cf(u, v) > 0 && !parent.count(v)) { parent[v] = u; Q.push(v); }
    }
    if (!parent.count("t")) return {};
    Path p = {"t"};
    while (p.back() != "s") p.push_back(parent[p.back()]);
    reverse(p.begin(), p.end());
    return p;
}
void augment(const Path& p) {               // every c_f(p) is 1 here
    for (size_t i = 0; i + 1 < p.size(); i++) {
        if (c.count({p[i], p[i + 1]})) f[{p[i], p[i + 1]}] += 1;
        else f[{p[i + 1], p[i]}] -= 1;
    }
}

int main() {
    vector<string> L = {"l1", "l2", "l3", "l4", "l5"}, R = {"r1", "r2", "r3", "r4"};
    vector<Edge> E = {{"l1","r1"}, {"l2","r1"}, {"l2","r3"}, {"l3","r2"},
                      {"l3","r3"}, {"l3","r4"}, {"l4","r3"}, {"l5","r3"}};
    V = {"s"};                                      // G' of Section 24.3
    V.insert(V.end(), L.begin(), L.end());
    V.insert(V.end(), R.begin(), R.end());
    V.push_back("t");
    for (auto& u : L) c[{"s", u}] = 1;
    for (auto& e : E) c[e] = 1;
    for (auto& v : R) c[{v, "t"}] = 1;
    for (int start = 0; start < 2; start++) {
        for (auto& [e, x] : c) f[e] = 0;
        if (start) { augment({"s","l1","r1","t"}); augment({"s","l3","r3","t"}); }
        cout << (start ? "from Figure 24.8(a)\n" : "from f = 0\n");
        for (Path p = bfsPath(); !p.empty(); p = bfsPath()) {
            augment(p);
            for (size_t i = 0; i < p.size(); i++) cout << (i ? " " : "") << p[i];
            cout << "\n";
        }
        cout << "M =";
        for (auto& e : E) if (f[e] == 1) cout << " (" << e.first << ", " << e.second << ")";
        cout << "\n";
    }
}
