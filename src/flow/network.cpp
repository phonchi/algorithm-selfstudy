#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using Edge = pair<string, string>;

// Figure 24.1(a) capacities and the flow of Figure 24.1(b)
const vector<string> V = {"s", "v1", "v2", "v3", "v4", "t"};
map<Edge, int> c = {{{"s","v1"},16}, {{"s","v2"},13}, {{"v2","v1"},4},
                    {{"v1","v3"},12}, {{"v3","v2"},9}, {{"v2","v4"},14},
                    {{"v4","v3"},7}, {{"v3","t"},20}, {{"v4","t"},4}};

bool checkFlow(const map<Edge, int>& f, const string& s, const string& t) {
    map<string, int> balance;
    for (auto& [e, x] : f) {
        if (x < 0 || x > c.at(e)) return false;     // capacity constraint
        balance[e.first] -= x;
        balance[e.second] += x;
    }
    for (auto& u : V)                               // flow conservation
        if (u != s && u != t && balance[u] != 0) return false;
    return true;
}

int value(const map<Edge, int>& f, const string& s) {   // equation (24.1)
    int out = 0;
    for (auto& [e, x] : f) {
        if (e.first == s) out += x;
        if (e.second == s) out -= x;
    }
    return out;
}

int main() {
    map<Edge, int> f = {{{"s","v1"},11}, {{"s","v2"},8}, {{"v2","v1"},1},
                        {{"v1","v3"},12}, {{"v3","v2"},4}, {{"v2","v4"},11},
                        {{"v4","v3"},7}, {{"v3","t"},15}, {{"v4","t"},4}};
    cout << "feasible: " << boolalpha << checkFlow(f, "s", "t")
         << ", value " << value(f, "s") << "\n";
    for (string u : {"v1", "v2", "v3", "v4"}) {
        int in = 0, out = 0;
        for (auto& [e, x] : f) {
            if (e.second == u) in += x;
            if (e.first == u) out += x;
        }
        cout << u << ": in " << in << ", out " << out << "\n";
    }
    f[{"v2","v4"}] += 1;
    cout << "after f(v2, v4) += 1: " << checkFlow(f, "s", "t") << "\n";
}
