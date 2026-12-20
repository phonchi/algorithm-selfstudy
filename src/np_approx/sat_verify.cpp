#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
using Formula = vector<vector<int>>;        // literal j = x_j, -j = NOT x_j
bool cnf_verify(const Formula& F, const vector<int>& bits) {
    for (auto& C : F) {
        bool ok = false;
        for (int x : C) if (bits[abs(x) - 1] == (x > 0)) ok = true;
        if (!ok) return false;               // a clause with no true literal
    }
    return true;
}
int imp(int a, int b) { return !a || b; }
int iff(int a, int b) { return a == b; }
int phi(int x1, int x2, int x3, int x4) {   // formula (34.2)
    return (imp(x1, x2) || !(iff(!x1, x3) || x4)) && !x2;
}
int main() {
    cout << "phi(0, 0, 1, 1) = " << phi(0, 0, 1, 1) << "\n";
    int cnt = 0;
    for (int m = 0; m < 16; m++) cnt += phi(m >> 3 & 1, m >> 2 & 1, m >> 1 & 1, m & 1);
    cout << "satisfying assignments of phi: " << cnt << "\n";
    Formula F = {{1, -2, -3}, {-1, 2, 3}, {1, 2, 3}};
    for (int m = 0; m < 8; m++) {
        vector<int> b = {m >> 2 & 1, m >> 1 & 1, m & 1};
        cout << b[0] << b[1] << b[2] << " " << (cnf_verify(F, b) ? "satisfies" : "fails") << "\n";
    }
}
