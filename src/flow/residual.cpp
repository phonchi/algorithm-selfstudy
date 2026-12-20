#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Edge = pair<string, string>;

vector<Edge> order = {{"s","v1"}, {"s","v2"}, {"v2","v1"}, {"v1","v3"},
                      {"v3","v2"}, {"v2","v4"}, {"v4","v3"}, {"v3","t"}, {"v4","t"}};
map<Edge, int> c = {{{"s","v1"},16}, {{"s","v2"},13}, {{"v2","v1"},4},
                    {{"v1","v3"},12}, {{"v3","v2"},9}, {{"v2","v4"},14},
                    {{"v4","v3"},7}, {{"v3","t"},20}, {{"v4","t"},4}};
map<Edge, int> f = {{{"s","v1"},11}, {{"s","v2"},8}, {{"v2","v1"},1},
                    {{"v1","v3"},12}, {{"v3","v2"},4}, {{"v2","v4"},11},
                    {{"v4","v3"},7}, {{"v3","t"},15}, {{"v4","t"},4}};

int cf(const string& u, const string& v) {        // equation (24.2)
    if (c.count({u, v})) return c[{u, v}] - f[{u, v}];
    if (c.count({v, u})) return f[{v, u}];
    return 0;
}

void show(const string& title) {
    cout << title;
    for (auto& [u, v] : order)
        for (auto& [a, b] : vector<Edge>{{u, v}, {v, u}})
            if (cf(a, b) > 0) cout << " " << a << ">" << b << ":" << cf(a, b);
    cout << "\n";
}

int main() {
    show("G_f:");
    vector<string> p = {"s", "v2", "v3", "t"};
    int cfp = 1 << 30;
    for (size_t i = 0; i + 1 < p.size(); i++) cfp = min(cfp, cf(p[i], p[i + 1]));
    cout << "c_f(p) = " << cfp << "\n";
    for (size_t i = 0; i + 1 < p.size(); i++) {       // equation (24.4)
        if (c.count({p[i], p[i + 1]})) f[{p[i], p[i + 1]}] += cfp;
        else f[{p[i + 1], p[i]}] -= cfp;
    }
    cout << "|f| = " << f[{"s","v1"}] + f[{"s","v2"}] << "\n";
    show("new G_f:");
}
