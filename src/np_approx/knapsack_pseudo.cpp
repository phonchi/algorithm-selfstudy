#include <iostream>
#include <vector>
#include <utility>
#include <algorithm>
using namespace std;
int main() {
    long long x = 211;                       // deterministic LCG items
    vector<pair<int,int>> items;
    for (int i = 0; i < 30; i++) {
        x = (1103515245LL * x + 12345) % (1LL << 31);
        int w = x % 99 + 1;
        x = (1103515245LL * x + 12345) % (1LL << 31);
        int v = x % 99 + 1;
        items.push_back({w, v});
    }
    cout << "W     bits  entries  best\n";
    for (int W : {256, 512, 1024, 2048, 4096}) {
        vector<int> dp(W + 1, 0);
        long long entries = 0;
        for (auto [w, v] : items)
            for (int j = W; j >= w; j--) {
                dp[j] = max(dp[j], dp[j - w] + v);
                entries++;
            }
        int bits = 0;
        for (int t = W; t > 0; t >>= 1) bits++;
        cout << W << string(6 - to_string(W).size(), ' ') << bits
             << string(6 - to_string(bits).size(), ' ') << entries
             << string(9 - to_string(entries).size(), ' ') << dp[W] << "\n";
    }
}
