#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;

struct DisjointSet {
    map<char, char> p;
    map<char, int> rank;
    explicit DisjointSet(const string& elements) { for (char x : elements) make_set(x); }
    void make_set(char x) { p[x] = x; rank[x] = 0; }
    void unite(char x, char y) { link(find_set(x), find_set(y)); }    // UNION
    void link(char x, char y) {                                        // distinct roots
        if (rank[x] > rank[y]) p[y] = x;
        else {
            p[x] = y;
            if (rank[x] == rank[y]) rank[y] += 1;
        }
    }
    char find_set(char x) {
        if (x != p[x]) p[x] = find_set(p[x]);    // the root becomes the parent
        return p[x];
    }
    string show() {
        string s;
        for (auto [x, px] : p) s += string(1, x) + ":" + px + "/" + to_string(rank[x]) + " ";
        return s;
    }
};

DisjointSet figure_19_4a() {
    DisjointSet ds("bcdefgh");
    ds.p['h'] = 'c'; ds.p['e'] = 'c'; ds.p['b'] = 'h'; ds.p['d'] = 'f'; ds.p['g'] = 'd';
    ds.rank['c'] = 2; ds.rank['h'] = 1; ds.rank['f'] = 2; ds.rank['d'] = 1;
    return ds;
}

int main() {
    DisjointSet a = figure_19_4a();
    cout << "19.4(a) " << a.show() << "\n";
    a.link('c', 'f');                                 // Figure 19.4(b)
    cout << "19.4(b) " << a.show() << "\n";
    assert(a.p['c'] == 'f' && a.rank['f'] == 3 && a.p['g'] == 'd');

    DisjointSet b("abcdef");                          // Figure 19.5
    string path = "abcdef";
    for (int i = 0; i < 5; ++i) { b.p[path[i]] = path[i + 1]; b.rank[path[i + 1]] = i + 1; }
    cout << "19.5(a) " << b.show() << "\n";
    assert(b.find_set('a') == 'f');
    cout << "19.5(b) " << b.show() << "\n";
    for (char x : path) assert(b.p[x] == 'f');

    DisjointSet c("abcdefghij");                      // the animation's first preset
    for (string e : {"bh", "ec", "hc", "gd", "af", "df", "eg", "ia", "aj"}) c.unite(e[0], e[1]);
    c.find_set('b');
    cout << "FIND-SET(b) " << c.show() << "\n";
    assert(c.p['b'] == 'f' && c.p['h'] == 'f' && c.rank['f'] == 3);
}
