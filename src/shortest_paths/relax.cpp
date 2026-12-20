#include <iostream>
#include <map>
#include <string>
#include <limits>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Graph = map<char, map<char, double>>;   // G[u][v] = w(u, v)

string fmt(double x) { return x == INF ? "inf" : to_string((long long)x); }

// INITIALIZE-SINGLE-SOURCE(G, s); NIL is the character '-'
void initialize(const Graph& G, char s, map<char, double>& d, map<char, char>& pi) {
    for (auto& [v, adj] : G) { d[v] = INF; pi[v] = '-'; }
    d[s] = 0;
}

// RELAX(u, v, w); returns true if v.d decreased
bool relax(char u, char v, double w, map<char, double>& d, map<char, char>& pi) {
    if (d[v] > d[u] + w) { d[v] = d[u] + w; pi[v] = u; return true; }
    return false;
}

int main() {
    map<char, double> d{{'u', 5}, {'v', 9}};
    map<char, char> pi{{'u', '-'}, {'v', '-'}};
    bool c = relax('u', 'v', 2, d, pi);              // Figure 22.3(a)
    cout << "(a) changed=" << c << " v.d=" << fmt(d['v']) << " v.pi=" << pi['v'] << "\n";
    d['v'] = 6; pi['v'] = '-';
    c = relax('u', 'v', 2, d, pi);                   // Figure 22.3(b)
    cout << "(b) changed=" << c << " v.d=" << fmt(d['v']) << " v.pi=" << pi['v'] << "\n";
    d['u'] = INF; d['v'] = INF;
    c = relax('u', 'v', -5, d, pi);                  // inf + w is still inf
    cout << "inf: changed=" << c << " v.d=" << fmt(d['v']) << "\n";

    Graph F;                                         // Figure 22.1
    for (char v : string("sabcdefghij")) F[v];
    for (auto [u, v, w] : {tuple{'s','a',3}, {'s','c',5}, {'s','e',2}, {'a','b',-4},
             {'b','g',4}, {'c','d',6}, {'d','c',-3}, {'d','g',8}, {'e','f',3},
             {'f','e',-6}, {'f','g',7}, {'h','i',2}, {'i','j',3}, {'j','h',-8}})
        F[u][v] = w;
    for (string cyc : {"cdc", "efe", "hijh"}) {
        double t = 0;
        for (size_t i = 0; i + 1 < cyc.size(); i++) t += F[cyc[i]][cyc[i + 1]];
        cout << "cycle " << cyc << " weight " << fmt(t) << "\n";
    }
    initialize(F, 's', d, pi);
    cout << fmt(d['s']) << " " << fmt(d['a']) << " " << pi['a'] << "\n";
}
