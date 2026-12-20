// CLRS 32.4: KMP-MATCHER. i and q keep their CLRS (1-based) meaning;
// CLRS T[i] is T[i - 1], P[q + 1] is P[q], and pi[q] is pi[q - 1] here.
#include <iostream>
#include <string>
#include <vector>
using namespace std;

vector<int> compute_prefix_function(const string& P) {
    int m = P.size(), k = 0;
    vector<int> pi(m, 0);
    for (int q = 2; q <= m; q++) {
        while (k > 0 && P[k] != P[q - 1]) k = pi[k - 1];
        if (P[k] == P[q - 1]) k = k + 1;
        pi[q - 1] = k;
    }
    return pi;
}

vector<int> kmp_matcher(const string& T, const string& P) {
    int n = T.size(), m = P.size();
    vector<int> pi = compute_prefix_function(P);   // line 1
    int q = 0;                                     // line 2: number of characters matched
    vector<int> shifts;
    for (int i = 1; i <= n; i++) {                 // line 3: scan the text from left to right
        while (q > 0 && P[q] != T[i - 1])          // line 4
            q = pi[q - 1];                         // line 5: next character does not match
        if (P[q] == T[i - 1])                      // line 6
            q = q + 1;                             // line 7: next character matches
        if (q == m) {                              // line 8: is all of P matched?
            shifts.push_back(i - m);               // line 9
            q = pi[q - 1];                         // line 10: look for the next match
        }
    }
    return shifts;
}

int main() {
    for (string T : {"bacbababaabcbab", "bacbabababacababacab", "aaaaaa"}) {
        string P = T == "aaaaaa" ? "aaa" : "ababaca";
        cout << T << " / " << P << ": shifts";
        for (int s : kmp_matcher(T, P)) cout << " " << s;
        cout << "\n";
    }
}
