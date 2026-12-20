#include <cassert>
#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;

// Linked-list disjoint sets: next pointer, pointer back to the set object
struct SetObj { int head, tail, size; };
struct ListSets {
    bool weighted;
    vector<int> next, set;
    vector<SetObj> sets;
    long updates = 0;
    ListSets(int n, bool w) : weighted(w), next(n, -1), set(n) {
        for (int x = 0; x < n; ++x) { set[x] = x; sets.push_back({x, x, 1}); }   // MAKE-SET
    }
    int find_set(int x) { return sets[set[x]].head; }                           // O(1)
    void unite(int x, int y) {                                                  // append y's list
        int sx = set[x], sy = set[y];
        if (weighted && sets[sx].size < sets[sy].size) swap(sx, sy);
        next[sets[sx].tail] = sets[sy].head;
        sets[sx].tail = sets[sy].tail;
        sets[sx].size += sets[sy].size;
        for (int v = sets[sy].head; v != -1; v = next[v]) { set[v] = sx; ++updates; }
    }
};

long figure_19_3(int n, bool weighted) {   // UNION(x2, x1), ..., UNION(xn, xn-1)
    ListSets L(n + 1, weighted);
    for (int i = 1; i < n; ++i) L.unite(i + 1, i);
    return L.updates;
}

long doubling(int n, bool weighted) {      // pairs, pairs of pairs, ...
    ListSets L(n, weighted);
    for (int step = 1; step < n; step *= 2)
        for (int i = 0; i < n; i += 2 * step) L.unite(i, i + step);
    return L.updates;
}

int main() {
    printf("   n  simple  weighted  weighted(doubling)  n lg n\n");
    for (int n : {16, 64, 256}) {
        long s = figure_19_3(n, false), w = figure_19_3(n, true), d = doubling(n, true);
        long nlgn = lround(n * log2(n));
        assert(s == (long)n * (n - 1) / 2 && w == n - 1 && d <= nlgn);
        printf("%4d %7ld %9ld %19ld %7ld\n", n, s, w, d, nlgn);
    }
}
