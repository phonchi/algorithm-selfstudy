#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <limits>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Graph = map<char, vector<pair<char, double>>>;

string fmt(double x) { return x == INF ? "inf" : to_string((long long)x); }

int main() {
    Graph G;                                            // Figure 22.6
    for (char v : string("stxyz")) G[v];
    for (auto [u, v, w] : {tuple{'s','t',10}, {'s','y',5}, {'t','x',1}, {'t','y',2},
             {'y','t',3}, {'y','x',9}, {'y','z',2}, {'z','s',7}, {'z','x',6}, {'x','z',4}})
        G[u].push_back({v, w});

    map<char, double> d; map<char, char> pi;
    for (auto& [v, adj] : G) { d[v] = INF; pi[v] = '-'; }   // line 1
    d['s'] = 0;
    set<pair<double, char>> Q;                          // ordered by (v.d, v)
    for (auto& [u, adj] : G) Q.insert({d[u], u});       // lines 4-5: INSERT
    string S;                                           // line 2
    while (!Q.empty()) {                                // line 6
        char u = Q.begin()->second;                     // line 7: EXTRACT-MIN
        Q.erase(Q.begin());
        S += u;                                         // line 8
        for (auto [v, w] : G[u])                        // lines 9-12
            if (d[v] > d[u] + w) {
                Q.erase({d[v], v});                     // DECREASE-KEY:
                d[v] = d[u] + w; pi[v] = u;             // remove, update,
                Q.insert({d[v], v});                    // insert again
            }
        cout << "extract " << u << ":";
        for (auto& [v, adj] : G) cout << " " << fmt(d[v]);
        cout << "\n";
    }
    cout << "S order: " << S << "\n";
    for (auto& [v, adj] : G) cout << v << ": d=" << fmt(d[v]) << " pi=" << pi[v] << "\n";
}
