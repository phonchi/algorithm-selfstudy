#include <iostream>
#include <vector>
#include <set>
#include <utility>
using namespace std;
int main() {
    // Figure 35.1, the edges picked by the figure first
    vector<pair<char,char>> E = {{'b','c'},{'e','f'},{'d','g'},{'a','b'},
                                 {'c','d'},{'c','e'},{'d','e'},{'d','f'}};
    set<char> C;                                   // line 1
    vector<pair<char,char>> Ep = E;                // line 2
    while (!Ep.empty()) {                          // line 3
        auto [u, v] = Ep[0];                       // line 4
        C.insert(u); C.insert(v);                  // line 5
        vector<pair<char,char>> rest;              // line 6
        cout << "pick (" << u << ", " << v << ") remove";
        for (auto e : Ep) {
            if (e.first == u || e.first == v || e.second == u || e.second == v)
                cout << " " << e.first << e.second;
            else rest.push_back(e);
        }
        cout << "\n";
        Ep = rest;
    }
    cout << "C = {";                               // line 7
    for (char x : C) cout << " " << x;
    cout << " }, |C| = " << C.size() << "; optimal {b, d, e} has 3\n";
}
