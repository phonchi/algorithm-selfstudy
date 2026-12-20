// CLRS 32.4: COMPUTE-PREFIX-FUNCTION. q and k keep their CLRS (1-based) meaning;
// CLRS P[j] is P[j - 1] here, and CLRS pi[q] is stored in pi[q - 1].
#include <iostream>
#include <string>
#include <vector>
using namespace std;

vector<int> compute_prefix_function(const string& P) {
    int m = P.size();
    vector<int> pi(m);                          // line 1: pi[1 : m]
    pi[0] = 0;                                  // line 2: pi[1] = 0
    int k = 0;                                  // line 3
    for (int q = 2; q <= m; q++) {              // line 4
        while (k > 0 && P[k] != P[q - 1])       // line 5: P[k + 1] != P[q]
            k = pi[k - 1];                      // line 6: k = pi[k]
        if (P[k] == P[q - 1])                   // line 7
            k = k + 1;                          // line 8
        pi[q - 1] = k;                          // line 9: pi[q] = k
    }
    return pi;                                  // line 10
}

int main() {
    for (string P : {"ababaca", "ababbabbabbababbabb"}) {   // Figure 32.10, Exercise 32.4-1
        cout << P << ":";
        for (int v : compute_prefix_function(P)) cout << " " << v;
        cout << "\n";
    }
    vector<int> pi = compute_prefix_function("ababaca");
    cout << "pi*[5] =";                         // Lemma 32.5: iterate pi from q = 5
    for (int q = 5; q > 0;) { q = pi[q - 1]; cout << " " << q; }
    cout << "\n";
}
