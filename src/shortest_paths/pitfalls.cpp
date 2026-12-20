#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
#include <limits>
#include <algorithm>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Graph = map<char, vector<pair<char, double>>>;

string fmt(double x) { return x == INF ? "inf" : to_string((long long)x); }

// DIJKSTRA with DECREASE-KEY; ext[u] = u.d at the moment u is extracted
map<char, double> dijkstra(Graph& G, char s, map<char, double>& ext) {
    map<char, double> d;
    for (auto& [v, adj] : G) d[v] = INF;
    d[s] = 0;
    set<pair<double, char>> Q;
    for (auto& [u, adj] : G) Q.insert({d[u], u});
    while (!Q.empty()) {
        char u = Q.begin()->second; Q.erase(Q.begin());
        ext[u] = d[u];
        for (auto [v, w] : G[u])
            if (d[v] > d[u] + w) {
                bool inQ = Q.erase({d[v], v});
                d[v] = d[u] + w;
                if (inQ) Q.insert({d[v], v});      // v already in S: too late
            }
    }
    return d;
}

map<char, double> bellmanFord(Graph& G, char s) {
    map<char, double> d;
    for (auto& [v, adj] : G) d[v] = INF;
    d[s] = 0;
    for (size_t i = 1; i < G.size(); i++)
        for (auto& [u, adj] : G)
            for (auto [v, w] : adj) d[v] = min(d[v], d[u] + w);
    return d;
}

int main() {
    Graph bad{{'s', {{'a', 2}, {'b', 5}}}, {'a', {}}, {'b', {{'a', -4}}}};
    map<char, double> ext;
    dijkstra(bad, 's', ext);
    auto r = bellmanFord(bad, 's');
    // a is extracted before b; relaxing (b, a) later lowers a.d, but a's own
    // edges were already relaxed with the old value.
    cout << "Dijkstra extracted a with a.d = " << fmt(ext['a'])
         << "; delta(s, a) = " << fmt(r['a']) << "\n";

    vector<vector<double>> W{{0, 3, 8, INF, -4}, {INF, 0, INF, 1, 7}, {INF, 4, 0, INF, INF},
                             {2, INF, -5, 0, INF}, {INF, INF, INF, 6, 0}};
    auto right = W, wrong = W;
    int n = 5;
    for (int k = 0; k < n; k++)                       // k outermost: correct
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                right[i][j] = min(right[i][j], right[i][k] + right[k][j]);
    for (int i = 0; i < n; i++)                       // k innermost: wrong
        for (int j = 0; j < n; j++)
            for (int k = 0; k < n; k++)
                wrong[i][j] = min(wrong[i][j], wrong[i][k] + wrong[k][j]);
    cout << "Wrong first row:";
    for (double x : wrong[0]) cout << " " << fmt(x);
    cout << "\nRight first row:";
    for (double x : right[0]) cout << " " << fmt(x);
    cout << "\n";
}
