#include <iostream>
#include <string>
#include <set>
#include <utility>
using namespace std;
int main() {
    string V = "uvwxyz";                       // Figure 34.15(a)
    set<pair<char,char>> E;
    for (string e : {"uv","ux","uy","uz","vx","vy","wy","wz","xy","xz"}) E.insert({e[0], e[1]});
    set<pair<char,char>> Ebar;                 // complement: O(V^2) pairs
    for (size_t i = 0; i < V.size(); i++)
        for (size_t j = i + 1; j < V.size(); j++)
            if (!E.count({V[i], V[j]})) Ebar.insert({V[i], V[j]});
    cout << "G-bar edges:";
    for (auto [a, b] : Ebar) cout << " " << a << b;
    int k = 4, n = V.size();
    cout << "\n|V| - k = " << n - k << "\n";
    // minimum vertex cover of G-bar by brute force over all 2^6 subsets
    int best = n;
    for (int m = 0; m < (1 << n); m++) {
        bool ok = true;
        for (auto [a, b] : Ebar)
            if (!(m >> V.find(a) & 1) && !(m >> V.find(b) & 1)) ok = false;
        if (ok) best = min(best, __builtin_popcount(m));
    }
    cout << "minimum cover of G-bar: " << best << " = |V| - 4, so omega(G) = 4\n";
}
