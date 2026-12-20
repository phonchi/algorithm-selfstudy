// CLRS 31.2: EXTENDED-EUCLID; Figure 31.1 and modular inverses (Corollary 31.26).
#include <cstdio>
#include <tuple>
#include <vector>
using namespace std;
typedef long long ll;

struct Row { ll a, b, q, d, x, y; };     // q = -1 marks the base case ("-")
vector<Row> rows;

tuple<ll, ll, ll> extended_euclid(ll a, ll b) {
    if (b == 0) {                                     // line 1
        rows.push_back({a, b, -1, a, 1, 0});
        return {a, 1, 0};                             // line 2
    }
    auto [d1, x1, y1] = extended_euclid(b, a % b);    // line 3: (d', x', y')
    ll d = d1, x = y1, y = x1 - (a / b) * y1;         // line 4
    rows.push_back({a, b, a / b, d, x, y});
    return {d, x, y};                                 // line 5
}

ll inverse(ll a, ll n) {                 // a^{-1} mod n, or -1 when gcd(a, n) != 1
    auto [d, x, y] = extended_euclid(a, n);
    return d == 1 ? ((x % n) + n) % n : -1;
}

int main() {
    rows.clear();                        // Figure 31.1: EXTENDED-EUCLID(99, 78)
    auto [d, x, y] = extended_euclid(99, 78);
    printf("  a   b  a/b  d    x    y\n");
    for (int i = (int)rows.size() - 1; i >= 0; i--) {   // recorded bottom-up
        Row r = rows[i];
        if (r.q < 0) printf("%3lld %3lld    - %2lld %4lld %4lld\n", r.a, r.b, r.d, r.x, r.y);
        else printf("%3lld %3lld %4lld %2lld %4lld %4lld\n", r.a, r.b, r.q, r.d, r.x, r.y);
        if (r.d != r.a * r.x + r.b * r.y) { printf("wrong row\n"); return 1; }
    }
    printf("gcd(99, 78) = %lld = 99*(%lld) + 78*%lld\n", d, x, y);
    printf("5^-1 mod 11 = %lld\n", inverse(5, 11));
    printf("3^-1 mod 280 = %lld\n", inverse(3, 280));
    printf("6^-1 mod 15: %s\n", inverse(6, 15) < 0 ? "none (gcd(6, 15) = 3)" : "?");
}
