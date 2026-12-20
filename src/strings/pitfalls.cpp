// Common mistakes in string matching; each part prints what goes wrong.
#include <iostream>
#include <string>
#include <vector>
using namespace std;

long long mod(long long a, long long q) { return ((a % q) + q) % q; }

// 4. With pi[q - 1] holding CLRS pi[q], line 6 must read k = pi[k - 1].
string prefix_function(const string& P, bool wrong) {
    int m = P.size(), k = 0, steps = 0;
    vector<int> pi(m, 0);
    for (int q = 2; q <= m; q++) {
        while (k > 0 && P[k] != P[q - 1]) {
            k = wrong ? pi[k] : pi[k - 1];
            if (++steps > 100) return "stuck in the while loop";
        }
        if (P[k] == P[q - 1]) k++;
        pi[q - 1] = k;
    }
    string s;
    for (int v : pi) s += (s.empty() ? "" : " ") + to_string(v);
    return s;
}

int main() {
    // 1. T.substr(s, m) == P copies m characters and compares up to m of them.
    string T(40, 'a'), P(20, 'a');
    long long work = 0;
    for (int s = 0; s + 20 <= 40; s++) {
        string w = T.substr(s, 20);
        int j = 0;
        while (j < 20 && w[j] == P[j]) j++;
        work += j;
    }
    cout << "1. a^40 vs a^20: " << work << " character comparisons = (n-m+1)m\n";

    // 2. Without mod q, h = d^(m-1) = 256^19 = 2^152 does not fit in 64 bits.
    unsigned long long h = 1;
    for (int i = 1; i < 20; i++) h *= 256;
    cout << "2. 256^19 in 64 bits wraps around to " << h << "\n";

    // 3. q too small gives many spurious hits.
    string text;
    for (int i = 1; i <= 2000; i++) text += to_string(i * i);
    string pat = "99856";                                 // 316 * 316
    int n = text.size();
    for (long long q : {13LL, 101LL, 10007LL}) {
        long long hh = 1, p = 0, t = 0;
        for (int i = 1; i < 5; i++) hh = hh * 10 % q;
        for (int i = 0; i < 5; i++) { p = (10 * p + pat[i] - '0') % q; t = (10 * t + text[i] - '0') % q; }
        int hits = 0, valid = 0;
        for (int s = 0; s <= n - 5; s++) {
            if (p == t) { hits++; valid += text.compare(s, 5, pat) == 0; }
            if (s < n - 5) t = mod(10 * (t - (text[s] - '0') * hh) + (text[s + 5] - '0'), q);
        }
        cout << "3. q = " << q << ": " << hits << " hits, " << hits - valid << " spurious\n";
    }

    // 4.
    for (string pp : {"ababaca", "aab"})
        cout << "4. " << pp << ": correct " << prefix_function(pp, false)
             << ", k = pi[k]: " << prefix_function(pp, true) << "\n";
}
