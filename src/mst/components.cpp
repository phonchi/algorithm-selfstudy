#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;

struct DisjointSet {
    map<char, char> p;
    map<char, int> rank;
    explicit DisjointSet(const string& vertices) {      // MAKE-SET for every x
        for (char x : vertices) { p[x] = x; rank[x] = 0; }
    }
    char find(char x) {                                  // FIND-SET
        if (x != p[x]) p[x] = find(p[x]);
        return p[x];
    }
    void link(char x, char y) {                          // LINK on two roots
        if (rank[x] > rank[y]) p[y] = x;
        else {
            p[x] = y;
            if (rank[x] == rank[y]) rank[y] += 1;
        }
    }
    void unite(char x, char y) { link(find(x), find(y)); }   // UNION
};

string sets(DisjointSet& ds, const string& vertices) {
    map<char, string> groups;
    string order;
    for (char v : vertices) {
        char r = ds.find(v);
        if (groups[r].empty()) order += r;
        groups[r] += v;
    }
    string out;
    for (char r : order) {
        out += "{";
        for (size_t i = 0; i < groups[r].size(); ++i)
            out += (i ? "," : "") + string(1, groups[r][i]);
        out += "} ";
    }
    return out;
}

int main() {
    string V = "abcdefghij";
    vector<string> E = {"bd", "ef", "ac", "hi", "ab", "fg", "bc"};   // Figure 19.1
    DisjointSet ds(V);                                   // lines 1-2
    cout << "initial  " << sets(ds, V) << "\n";
    for (const string& e : E) {                          // line 3
        char u = e[0], v = e[1];
        if (ds.find(u) != ds.find(v)) ds.unite(u, v);    // lines 4-5
        cout << "(" << u << ", " << v << ")   " << sets(ds, V) << "\n";
    }
    auto same_component = [&](char u, char v) { return ds.find(u) == ds.find(v); };
    cout << boolalpha << same_component('a', 'd') << " " << same_component('d', 'e') << "\n";
    assert(sets(ds, V) == "{a,b,c,d} {e,f,g} {h,i} {j} ");
}
