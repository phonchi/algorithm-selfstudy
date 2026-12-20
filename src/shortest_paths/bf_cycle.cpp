#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <tuple>
#include <limits>
#include <algorithm>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Edge = tuple<char, char, double>;

// BELLMAN-FORD; on FALSE, returns the vertex v whose v.d could still decrease
char bellmanFord(const string& V, const vector<Edge>& E, char s, map<char, char>& pi) {
    map<char, double> d;
    for (char v : V) { d[v] = INF; pi[v] = '-'; }
    d[s] = 0;
    for (size_t i = 1; i < V.size(); i++)
        for (auto [u, v, w] : E)
            if (d[v] > d[u] + w) { d[v] = d[u] + w; pi[v] = u; }
    for (auto [u, v, w] : E)
        if (d[v] > d[u] + w) { pi[v] = u; return v; }   // record the new v.pi
    return 0;                                             // TRUE: no witness
}

vector<char> extractCycle(map<char, char>& pi, char v) {
    for (size_t i = 0; i < pi.size(); i++) v = pi[v];     // now on the cycle
    vector<char> cycle{v};
    for (char u = pi[v]; u != v; u = pi[u]) cycle.push_back(u);
    cycle.push_back(v);
    reverse(cycle.begin(), cycle.end());                  // edge direction
    return cycle;
}

int main() {
    vector<pair<string, vector<Edge>>> tests{
        {"abc", {{'a','b',1}, {'b','c',-3}, {'c','a',1}}},
        {"stxy", {{'s','t',4}, {'s','y',5}, {'t','x',3}, {'x','y',-6}, {'y','t',2}}}};
    for (auto& [V, E] : tests) {
        map<char, char> pi;
        char v = bellmanFord(V, E, V[0], pi);
        double total = 0;
        vector<char> c = extractCycle(pi, v);
        for (size_t i = 0; i + 1 < c.size(); i++)
            for (auto [a, b, w] : E) if (a == c[i] && b == c[i + 1]) total += w;
        for (char x : c) cout << x << " ";
        cout << "weight " << total << "\n";
    }
}
