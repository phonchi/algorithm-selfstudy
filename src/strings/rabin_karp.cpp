// CLRS 32.2: RABIN-KARP-MATCHER on decimal digits. CLRS T[j] is T[j - 1] here.
#include <iostream>
#include <string>
#include <vector>
using namespace std;

long long mod(long long a, long long q) { return ((a % q) + q) % q; }  // never negative

struct Result { vector<int> valid, spurious, windows; };

Result rabin_karp_matcher(const string& T, const string& P, long long d, long long q) {
    int n = T.size(), m = P.size();
    auto digit = [](char c) { return (long long)(c - '0'); };
    long long h = 1;
    for (int i = 1; i < m; i++) h = h * d % q;           // line 1: h = d^(m-1) mod q
    long long p = 0;                                      // line 2
    long long t = 0;                                      // line 3: t_0
    for (int i = 1; i <= m; i++) {                        // line 4  // preprocessing
        p = (d * p + digit(P[i - 1])) % q;                // line 5
        t = (d * t + digit(T[i - 1])) % q;                // line 6
    }
    Result r;
    for (int s = 0; s <= n - m; s++) {                    // line 7  // matching
        r.windows.push_back(t);
        if (p == t) {                                     // line 8  // a hit?
            if (T.compare(s, m, P) == 0) r.valid.push_back(s);   // lines 9-10
            else r.spurious.push_back(s);
        }
        if (s < n - m)                                    // line 11
            t = mod(d * (t - digit(T[s]) * h) + digit(T[s + m]), q);   // line 12
    }
    return r;
}

void show(const char* tag, const vector<int>& v) {
    cout << tag << "[";
    for (size_t i = 0; i < v.size(); i++) cout << (i ? ", " : "") << v[i];
    cout << "]";
}

int main() {
    Result r = rabin_karp_matcher("2359023141526739921", "31415", 10, 13);  // Figure 32.4
    show("t_s mod 13: ", r.windows);
    show("\nvalid shifts: ", r.valid);
    show("  spurious hits: ", r.spurious);
    r = rabin_karp_matcher("3141592653589793", "26", 10, 11);               // Exercise 32.2-1
    show("\nExercise 32.2-1: valid ", r.valid);
    show(" spurious ", r.spurious);
    cout << "\nC++ % keeps the sign: (7 - 3*3) % 13 = " << (7 - 3 * 3) % 13
         << ", mod() gives " << mod(7 - 3 * 3, 13) << "\n";
}
