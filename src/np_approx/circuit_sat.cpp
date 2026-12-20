#include <iostream>
#include <vector>
#include <map>
#include <string>
using namespace std;
struct Gate { int out; string kind; vector<int> ins; };
// Figure 34.8(a) with the wire names x1..x10 of Figure 34.10
vector<Gate> G = {{4,"NOT",{3}}, {5,"OR",{1,2}}, {6,"NOT",{4}}, {7,"AND",{1,2,4}},
                  {8,"OR",{5,6}}, {9,"OR",{6,7}}, {10,"AND",{7,8,9}}};
int gate(const string& k, const vector<int>& v) {
    if (k == "NOT") return 1 - v[0];
    int all = 1, any = 0;
    for (int b : v) { all &= b; any |= b; }
    return k == "AND" ? all : any;
}
map<int,int> evaluate(int x1, int x2, int x3) {
    map<int,int> w{{1,x1},{2,x2},{3,x3}};
    for (auto& g : G) {
        vector<int> v;
        for (int i : g.ins) v.push_back(w[i]);
        w[g.out] = gate(g.kind, v);
    }
    return w;
}
bool verify_wires(map<int,int> c) {        // Lemma 34.5
    for (auto& g : G) {
        vector<int> v;
        for (int i : g.ins) v.push_back(c[i]);
        if (c[g.out] != gate(g.kind, v)) return false;
    }
    return c[10] == 1;
}
int main() {
    cout << "satisfying inputs:";
    for (int m = 0; m < 8; m++) {
        int a = m >> 2 & 1, b = m >> 1 & 1, c = m & 1;
        if (evaluate(a, b, c)[10]) cout << " (" << a << ", " << b << ", " << c << ")";
    }
    auto cert = evaluate(1, 1, 0);
    cout << "\nwires:";
    for (int i = 1; i <= 10; i++) cout << " " << cert[i];
    cout << "\nverified: " << boolalpha << verify_wires(cert);
    cert[7] = 0;
    cout << "\ntampered certificate accepted? " << verify_wires(cert) << "\n";
}
