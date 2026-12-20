#include <iostream>
#include <vector>
#include <set>
#include <utility>
#include <cstdlib>
using namespace std;
int main() {
    vector<vector<int>> F = {{1, -2, -3}, {-1, 2, 3}, {1, 2, 3}};   // Figure 34.14
    int k = F.size(), n = 3 * k;
    vector<int> lit, tri;                         // vertex id = 3(r-1) + (i-1)
    for (int r = 0; r < k; r++)
        for (int i = 0; i < 3; i++) { lit.push_back(F[r][i]); tri.push_back(r); }
    set<pair<int,int>> E;
    for (int u = 0; u < n; u++)
        for (int v = u + 1; v < n; v++)
            if (tri[u] != tri[v] && lit[u] != -lit[v]) E.insert({u, v});
    cout << "|V| = " << n << ", |E| = " << E.size() << ", k = " << k << "\n";
    int cliques = 0;                              // one vertex per triple
    for (int a = 0; a < 3; a++) for (int b = 3; b < 6; b++) for (int c = 6; c < 9; c++)
        if (E.count({a, b}) && E.count({a, c}) && E.count({b, c})) cliques++;
    int sat = 0;
    for (int m = 0; m < 8; m++) {
        int x[4] = {0, m >> 2 & 1, m >> 1 & 1, m & 1};
        bool ok = true;
        for (auto& C : F) {
            bool t = false;
            for (int l : C) if (x[abs(l)] == (l > 0)) t = true;
            ok = ok && t;
        }
        sat += ok;
    }
    cout << "3-cliques: " << cliques << ", satisfying assignments: " << sat << "\n";
}
