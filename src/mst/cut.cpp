#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Edge { char u, v; int w; };
const string V = "abcdefghi";
const vector<Edge> E = {{'a','b',4}, {'a','h',8}, {'b','c',8}, {'b','h',11}, {'c','d',7},
    {'c','f',4}, {'c','i',2}, {'d','e',9}, {'d','f',14}, {'e','f',10},
    {'f','g',2}, {'g','h',1}, {'g','i',6}, {'h','i',7}};       // Figure 21.1

bool connected(int mask) {             // DFS over the edges selected by mask
    vector<bool> seen(9, false);
    vector<int> stack = {0};
    seen[0] = true;
    int count = 1;
    while (!stack.empty()) {
        int u = stack.back(); stack.pop_back();
        for (int i = 0; i < (int)E.size(); ++i) {
            if (!(mask >> i & 1)) continue;
            int a = E[i].u - 'a', b = E[i].v - 'a';
            int other = a == u ? b : b == u ? a : -1;
            if (other >= 0 && !seen[other]) { seen[other] = true; ++count; stack.push_back(other); }
        }
    }
    return count == 9;
}

int main() {
    string S = "abde";                 // Figure 21.2
    int light = 1 << 30;
    cout << "crossing:";
    for (auto e : E)
        if ((S.find(e.u) != string::npos) != (S.find(e.v) != string::npos)) {
            cout << " " << e.u << e.v << ":" << e.w;
            light = min(light, e.w);
        }
    cout << "\nlight weight: " << light << "\n";

    int trees = 0, best = 1 << 30, nbest = 0;
    for (int mask = 0; mask < (1 << E.size()); ++mask) {
        if (__builtin_popcount(mask) != 8 || !connected(mask)) continue;
        ++trees;
        int w = 0;
        for (int i = 0; i < (int)E.size(); ++i) if (mask >> i & 1) w += E[i].w;
        if (w < best) { best = w; nbest = 0; }
        if (w == best) ++nbest;
    }
    cout << trees << " spanning trees; minimum weight " << best << " reached by " << nbest << "\n";
    assert(light == 7 && trees == 662 && best == 37 && nbest == 2);
}
