#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <tuple>
#include <limits>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Edge = tuple<char, char, double>;

string fmt(double x) { return x == INF ? "inf" : to_string((long long)x); }

// BELLMAN-FORD(G, w, s): V = vertex labels, E = edges in relaxation order
bool bellmanFord(const string& V, const vector<Edge>& E, char s,
                 map<char, double>& d, map<char, char>& pi, bool trace) {
    for (char v : V) { d[v] = INF; pi[v] = '-'; }          // line 1
    d[s] = 0;
    for (size_t i = 1; i <= V.size() - 1; i++) {             // line 2
        for (auto [u, v, w] : E)                             // lines 3-4: RELAX
            if (d[v] > d[u] + w) { d[v] = d[u] + w; pi[v] = u; }
        if (trace) {
            cout << "pass " << i << " d:";
            for (char v : V) cout << " " << fmt(d[v]);
            cout << "  pi:";
            for (char v : V) cout << " " << pi[v];
            cout << "\n";
        }
    }
    for (auto [u, v, w] : E)                                 // lines 5-7
        if (d[v] > d[u] + w) return false;
    return true;                                             // line 8
}

int main() {
    vector<Edge> B{{'t','x',5}, {'t','y',8}, {'t','z',-4}, {'x','t',-2}, {'y','x',-3},
                   {'y','z',9}, {'z','x',7}, {'z','s',2}, {'s','t',6}, {'s','y',7}};
    map<char, double> d; map<char, char> pi;
    bool ok = bellmanFord("stxyz", B, 's', d, pi, true);     // Figure 22.4
    cout << "returned " << (ok ? "TRUE" : "FALSE") << "\n";
    vector<Edge> C{{'a','b',1}, {'b','c',-3}, {'c','a',1}};
    cout << "negative cycle reachable: " << (bellmanFord("abc", C, 'a', d, pi, false) ? "TRUE" : "FALSE") << "\n";
    cout << "negative cycle unreachable: " << (bellmanFord("sabc", C, 's', d, pi, false) ? "TRUE" : "FALSE") << "\n";
}
