#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
using Edge = pair<string, string>;

map<Edge, int> c = {{{"s","v1"},16}, {{"s","v2"},13}, {{"v2","v1"},4},
                    {{"v1","v3"},12}, {{"v3","v2"},9}, {{"v2","v4"},14},
                    {{"v4","v3"},7}, {{"v3","t"},20}, {{"v4","t"},4}};
map<Edge, int> f = {{{"s","v1"},11}, {{"s","v2"},8}, {{"v2","v1"},1},
                    {{"v1","v3"},12}, {{"v3","v2"},4}, {{"v2","v4"},11},
                    {{"v4","v3"},7}, {{"v3","t"},15}, {{"v4","t"},4}};

int netFlow(const set<string>& S) {                 // equation (24.8)
    int x = 0;
    for (auto& [e, y] : f) {
        bool a = S.count(e.first), b = S.count(e.second);
        if (a && !b) x += y;
        if (!a && b) x -= y;
    }
    return x;
}
int capacity(const set<string>& S) {                // equation (24.9)
    int x = 0;
    for (auto& [e, y] : c)
        if (S.count(e.first) && !S.count(e.second)) x += y;
    return x;
}

int main() {
    set<string> S = {"s", "v1", "v2"};              // Figure 24.5
    cout << "f(S, T) = " << netFlow(S) << ", c(S, T) = " << capacity(S) << "\n";
    vector<string> mid = {"v1", "v2", "v3", "v4"};
    int best = 1 << 30; set<string> arg;
    for (int mask = 0; mask < 16; mask++) {         // all 2^4 cuts
        set<string> A = {"s"};
        for (int i = 0; i < 4; i++) if (mask >> i & 1) A.insert(mid[i]);
        if (netFlow(A) != 19) cout << "Lemma 24.4 fails\n";
        if (capacity(A) < best) { best = capacity(A); arg = A; }
    }
    cout << "minimum cut capacity " << best << ", S =";
    for (auto& v : arg) cout << " " << v;
    cout << "\n";
}
