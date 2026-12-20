#include <algorithm>
#include <cassert>
#include <climits>
#include <cstdio>
#include <numeric>
#include <random>
#include <vector>
using namespace std;

struct Edge { int u, v, w; };
struct DisjointSet {
    vector<int> p, rank;
    explicit DisjointSet(int n) : p(n), rank(n, 0) { iota(p.begin(), p.end(), 0); }
    int find(int x) { return x == p[x] ? x : p[x] = find(p[x]); }
    void link(int x, int y) {
        if (rank[x] > rank[y]) p[y] = x;
        else { p[x] = y; if (rank[x] == rank[y]) ++rank[y]; }
    }
    void unite(int x, int y) { x = find(x); y = find(y); if (x != y) link(x, y); }
};
int weight(const vector<Edge>& T) { int s = 0; for (auto& e : T) s += e.w; return s; }

vector<Edge> kruskal(int n, vector<Edge> E, bool check) {
    stable_sort(E.begin(), E.end(), [](const Edge& a, const Edge& b) { return a.w < b.w; });
    DisjointSet ds(n);
    vector<Edge> A;
    for (auto& e : E)
        if (!check || ds.find(e.u) != ds.find(e.v)) { A.push_back(e); ds.unite(e.u, e.v); }
    return A;
}

// Prim with an O(V) scan per step; dijkstra = true uses key[u] + w (the mistake)
int prim(int n, const vector<Edge>& E, bool dijkstra) {
    vector<int> key(n, INT_MAX), wpar(n, 0);
    vector<bool> used(n, false);
    key[0] = 0;
    for (int it = 0; it < n; ++it) {
        int u = -1;
        for (int v = 0; v < n; ++v) if (!used[v] && (u < 0 || key[v] < key[u])) u = v;
        used[u] = true;
        for (auto& e : E) {
            int v = e.u == u ? e.v : e.v == u ? e.u : -1;
            if (v < 0 || used[v]) continue;
            int cand = dijkstra ? key[u] + e.w : e.w;
            if (cand < key[v]) { key[v] = cand; wpar[v] = e.w; }
        }
    }
    return accumulate(wpar.begin(), wpar.end(), 0);   // weight of the edges (v, v.pi)
}

int brute(int n, const vector<Edge>& E) {              // all (n-1)-edge subsets
    int best = INT_MAX, m = E.size();
    for (int mask = 0; mask < (1 << m); ++mask) {
        if (__builtin_popcount(mask) != n - 1) continue;
        DisjointSet ds(n);
        int comps = n, w = 0;
        for (int i = 0; i < m; ++i)
            if (mask >> i & 1) {
                w += E[i].w;
                if (ds.find(E[i].u) != ds.find(E[i].v)) { ds.unite(E[i].u, E[i].v); --comps; }
            }
        if (comps == 1) best = min(best, w);
    }
    return best;
}

int main() {
    // Figure 21.1 with a..i = 0..8
    vector<Edge> E = {{0,1,4}, {0,7,8}, {1,2,8}, {1,7,11}, {2,3,7}, {2,5,4}, {2,8,2},
                      {3,4,9}, {3,5,14}, {4,5,10}, {5,6,2}, {6,7,1}, {6,8,6}, {7,8,7}};
    auto bad = kruskal(9, E, false), good = kruskal(9, E, true);
    printf("no line 7: %zu edges, weight %d; with it: %zu edges, weight %d\n",
           bad.size(), weight(bad), good.size(), weight(good));
    assert(weight(bad) == 93 && weight(good) == 37);

    for (int n : {8, 32, 128}) {                        // linking without rank
        vector<int> parent(n);
        iota(parent.begin(), parent.end(), 0);
        for (int x = 0; x + 1 < n; ++x) parent[x] = x + 1;
        int x = 0, depth = 0;
        while (parent[x] != x) { x = parent[x]; ++depth; }
        printf("%d nodes: %d parent links\n", n, depth);
    }

    vector<Edge> tri = {{0,1,2}, {0,2,3}, {1,2,2}};    // a, b, c
    printf("Dijkstra-style: %d  minimum: %d\n", prim(3, tri, true), brute(3, tri));

    mt19937 rng(211);
    for (int t = 0; t < 200; ++t) {
        int n = 2 + rng() % 5;
        vector<Edge> es;
        for (int u = 0; u < n; ++u)
            for (int v = u + 1; v < n; ++v)
                if (v == u + 1 || rng() % 2) es.push_back({u, v, int(rng() % 15) - 5});
        int best = brute(n, es);
        assert(weight(kruskal(n, es, true)) == best && prim(n, es, false) == best);
    }
    printf("200 random graphs: Kruskal = Prim = exhaustive minimum\n");
}
