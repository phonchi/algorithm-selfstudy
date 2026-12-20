#include <cassert>
#include <climits>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;

int main() {
    const int INF = INT_MAX;
    string V = "abcdefghi";                                        // Figure 21.1
    vector<tuple<char, char, int>> E = {{'a','b',4}, {'a','h',8}, {'b','c',8}, {'b','h',11},
        {'c','d',7}, {'c','f',4}, {'c','i',2}, {'d','e',9}, {'d','f',14}, {'e','f',10},
        {'f','g',2}, {'g','h',1}, {'g','i',6}, {'h','i',7}};
    map<char, vector<pair<char, int>>> adj;
    for (auto [u, v, w] : E) { adj[u].push_back({v, w}); adj[v].push_back({u, w}); }

    map<char, int> key;
    map<char, char> pi;
    for (char u : V) { key[u] = INF; pi[u] = 0; }                  // lines 1-3 (0 = NIL)
    char r = 'a';
    key[r] = 0;                                                    // line 4
    set<pair<int, char>> Q;                                        // lines 5-7: ordered by (key, name)
    for (char u : V) Q.insert({key[u], u});
    auto inQ = [&](char v) { return Q.count({key[v], v}) > 0; };
    string order;
    while (!Q.empty()) {                                           // line 8
        char u = Q.begin()->second;                                // line 9: EXTRACT-MIN
        Q.erase(Q.begin());
        order += u;
        for (auto [v, w] : adj[u])                                 // line 10
            if (inQ(v) && w < key[v]) {                            // line 11
                Q.erase({key[v], v});
                pi[v] = u;                                         // line 12
                key[v] = w;                                        // line 13
                Q.insert({key[v], v});                             // line 14: DECREASE-KEY
            }
        cout << u << " (key " << key[u] << ", π " << (pi[u] ? string(1, pi[u]) : "NIL") << ")  Q:";
        for (char v : V)
            if (inQ(v))
                cout << " " << v << ":" << (key[v] == INF ? "∞" : to_string(key[v])) << "/"
                     << (pi[v] ? string(1, pi[v]) : "NIL");
        if (Q.empty()) cout << " ∅";
        cout << "\n";
    }
    int total = 0;
    for (char v : V) if (v != r) total += key[v];
    cout << "order: " << order << "  weight " << total << "\n";
    assert(order == "abcifghde" && total == 37);
}
