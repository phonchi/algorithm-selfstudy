// CLRS 31.6: MODULAR-EXPONENTIATION (recursive repeated squaring); Figure 31.4.
#include <cstdio>
#include <initializer_list>
#include <vector>
using namespace std;
typedef unsigned long long ull;

struct Level { ull b; long long d; ull value; };   // d = -1 marks "-"
vector<Level> levels;                              // innermost call first

ull record(ull b, long long d, ull value) {
    levels.push_back({b, d, value});
    return value;
}

// n < 2^32, so every product below fits in 64 bits
ull modular_exponentiation(ull a, ull b, ull n) {
    if (b == 0)                                            // line 1
        return record(b, -1, 1);                           // line 2
    else if (b % 2 == 0) {                                 // line 3
        ull d = modular_exponentiation(a, b / 2, n);       // line 4: b is even
        return record(b, d, (d * d) % n);                  // line 5
    } else {
        ull d = modular_exponentiation(a, b - 1, n);       // line 6: b is odd
        return record(b, d, (a * d) % n);                  // line 7
    }
}

int main() {
    ull r = modular_exponentiation(7, 560, 561);           // Figure 31.4
    int m = levels.size();
    printf("b       ");
    for (int i = m - 1; i >= 0; i--) printf(" %3llu", levels[i].b);
    printf("\nd       ");
    for (int i = m - 1; i >= 0; i--)
        if (levels[i].d < 0) printf("   -"); else printf(" %3lld", levels[i].d);
    printf("\nreturned");
    for (int i = m - 1; i >= 0; i--) printf(" %3llu", levels[i].value);
    printf("\nMODULAR-EXPONENTIATION(7, 560, 561) = %llu\n", r);

    printf("      b  beta  ones  calls\n");
    for (ull b : {560ULL, 512ULL, 1023ULL, 65537ULL, 1000000ULL}) {
        levels.clear();
        modular_exponentiation(3, b, 1000003);
        int beta = 64 - __builtin_clzll(b), ones = __builtin_popcountll(b);
        int calls = (int)levels.size() - 1;
        if (calls != beta + ones - 1 || calls < beta || calls > 2 * beta - 1) return 1;
        printf("%7llu %5d %5d %6d\n", b, beta, ones, calls);
    }
}
