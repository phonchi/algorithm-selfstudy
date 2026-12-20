// CLRS 32.1: NAIVE-STRING-MATCHER. CLRS T[j] is T[j - 1] here (0-indexed strings).
#include <iostream>
#include <string>
#include <vector>
using namespace std;

vector<int> naive_string_matcher(const string& T, const string& P) {
    int n = T.size(), m = P.size();
    vector<int> shifts;
    for (int s = 0; s <= n - m; s++)            // line 1: for s = 0 to n - m
        if (T.compare(s, m, P) == 0)            // line 2: P[1:m] == T[s+1:s+m]
            shifts.push_back(s);                // line 3
    return shifts;
}

// The implicit loop of line 2, which stops at the first mismatch.
vector<int> comparisons(const string& T, const string& P) {
    int n = T.size(), m = P.size();
    vector<int> per_shift;
    for (int s = 0; s <= n - m; s++) {
        int j = 0;                              // characters matched so far
        while (j < m && P[j] == T[s + j]) j++;
        per_shift.push_back(j == m ? j : j + 1);   // + 1 for the mismatch
    }
    return per_shift;
}

void show(const vector<int>& v) {
    cout << "[";
    for (size_t i = 0; i < v.size(); i++) cout << (i ? ", " : "") << v[i];
    cout << "]";
}

int main() {
    vector<pair<string, string>> tests = {{"acaabc", "aab"},             // Figure 32.3
                                          {"000010001010001", "0001"}};  // Exercise 32.1-1
    for (auto& [T, P] : tests) {
        vector<int> c = comparisons(T, P);
        int total = 0;
        for (int x : c) total += x;
        cout << "T = " << T << ", P = " << P << "\n  valid shifts: ";
        show(naive_string_matcher(T, P));
        cout << "\n  comparisons per shift: ";
        show(c);
        cout << " total " << total << "\n";
    }
    cout << "n = 64, m = 32 on a^n: ";
    string T(64, 'a'), P(32, 'a');
    int total = 0;
    for (int x : comparisons(T, P)) total += x;
    cout << total << " comparisons = (n - m + 1) m = " << 33 * 32 << "\n";
}
