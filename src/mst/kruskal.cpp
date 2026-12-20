#include <algorithm>
#include <cassert>
#include <cstdio>
#include <map>
#include <string>
#include <vector>
using namespace std;

struct DisjointSet {
    map<char, char> p;
    map<char, int> rank;
    explicit DisjointSet(const string& vertices) { for (char v : vertices) { p[v] = v; rank[v] = 0; } }
    char find(char x) {
        if (x != p[x]) p[x] = find(p[x]);
        return p[x];
    }
    void unite(char x, char y) {
        x = find(x); y = find(y);
        if (rank[x] > rank[y]) p[y] = x;
        else {
            p[x] = y;
            if (rank[x] == rank[y]) ++rank[y];
        }
    }
};
struct Edge { char u, v; int w; };

int main() {
    string V = "abcdefghi";
    vector<Edge> E = {{'a','b',4}, {'a','h',8}, {'b','c',8}, {'b','h',11}, {'c','d',7},
        {'c','f',4}, {'c','i',2}, {'d','e',9}, {'d','f',14}, {'e','f',10},
        {'f','g',2}, {'g','h',1}, {'g','i',6}, {'h','i',7}};          // Figure 21.1
    vector<Edge> A;                                                    // line 1
    DisjointSet ds(V);                                                 // lines 2-3
    stable_sort(E.begin(), E.end(), [](const Edge& a, const Edge& b) { return a.w < b.w; });
    int total = 0;
    for (size_t i = 0; i < E.size(); ++i) {                            // line 6
        auto [u, v, w] = E[i];
        char ru = ds.find(u), rv = ds.find(v);
        bool ok = ru != rv;                                            // line 7
        if (ok) { A.push_back(E[i]); ds.unite(u, v); total += w; }     // lines 8-9
        printf("(%c) %c%c %2d  find %c %c  %s\n", char('a' + i), u, v, w, ru, rv, ok ? "accept" : "reject");
    }
    printf("A:");
    for (auto e : A) printf(" %c%c", e.u, e.v);
    printf("  weight %d\n", total);
    assert(A.size() == V.size() - 1 && total == 37);
}
