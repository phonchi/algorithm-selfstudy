#include <iostream>
#include <vector>
#include <cmath>
#include <functional>
#include <cstdio>
using namespace std;
int main() {
    const char* names = "abcdefgh";            // Figure 35.2
    vector<pair<double,double>> P = {{1,4},{1,2},{0,1},{3,4},{4,3},{3,2},{5,2},{2,0}};
    int n = P.size();
    auto c = [&](int u, int v) { return hypot(P[u].first - P[v].first, P[u].second - P[v].second); };
    vector<double> key(n, 1e18); vector<int> parent(n, -1); vector<bool> inQ(n, true);
    key[0] = 0;                                // root r = a
    for (int it = 0; it < n; it++) {           // MST-PRIM, O(V^2)
        int u = -1;
        for (int v = 0; v < n; v++) if (inQ[v] && (u < 0 || key[v] < key[u])) u = v;
        inQ[u] = false;
        for (int v = 0; v < n; v++) if (inQ[v] && c(u, v) < key[v]) { key[v] = c(u, v); parent[v] = u; }
    }
    vector<vector<int>> ch(n);
    double cT = 0;
    for (int v = 1; v < n; v++) { ch[parent[v]].push_back(v); cT += c(parent[v], v); }
    vector<int> H;
    function<void(int)> pre = [&](int u) { H.push_back(u); for (int v : ch[u]) pre(v); };
    pre(0);
    double cH = 0;
    cout << "tour H:";
    for (int i = 0; i < n; i++) { cout << " " << names[H[i]]; cH += c(H[i], H[(i + 1) % n]); }
    printf("\nc(T) = %.3f  2c(T) = %.3f  c(H) = %.3f\n", cT, 2 * cT, cH);
}
