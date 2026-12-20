// CLRS 31.7: RSA with the small key set of Exercise 31.7-1 (p = 11, q = 29, e = 3).
#include <cstdio>
#include <initializer_list>
#include <tuple>
using namespace std;
typedef long long ll;

ll euclid(ll a, ll b) { return b == 0 ? a : euclid(b, a % b); }

tuple<ll, ll, ll> extended_euclid(ll a, ll b) {
    if (b == 0) return {a, 1, 0};
    auto [d1, x1, y1] = extended_euclid(b, a % b);
    return {d1, y1, x1 - (a / b) * y1};
}

ll modular_exponentiation(ll a, ll b, ll n) {     // n is small: products fit in ll
    if (b == 0) return 1;
    if (b % 2 == 0) { ll d = modular_exponentiation(a, b / 2, n); return (d * d) % n; }
    ll d = modular_exponentiation(a, b - 1, n);
    return (a * d) % n;
}

int main() {
    ll p = 11, q = 29;                    // step 1
    ll n = p * q;                         // step 2
    ll phi = (p - 1) * (q - 1);           // equation (31.21)
    printf("n = %lld  phi(n) = %lld\n", n, phi);
    for (ll e : {5, 7}) printf("e = %lld: gcd(e, phi(n)) = %lld, no inverse\n", e, euclid(e, phi));
    ll e = 3;                             // step 3
    auto [g, x, y] = extended_euclid(e, phi);
    ll d = ((x % phi) + phi) % phi;       // step 4: x may be negative
    printf("e = 3: EXTENDED-EUCLID(3, %lld) = (%lld, %lld, %lld), d = %lld\n", phi, g, x, y, d);
    if (g != 1 || e * d % phi != 1) return 1;
    printf("P = (%lld, %lld)  S = (%lld, %lld)\n", e, n, d, n);   // steps 5, 6

    ll M = 100;
    ll C = modular_exponentiation(M, e, n);        // (31.37)
    ll back = modular_exponentiation(C, d, n);     // (31.38)
    printf("encrypt M = %lld: C = %lld\ndecrypt: %lld^%lld mod %lld = %lld\n", M, C, C, d, n, back);
    for (ll m = 0; m < n; m++)                     // Theorem 31.36 for every M in Z_n
        if (modular_exponentiation(modular_exponentiation(m, e, n), d, n) != m ||
            modular_exponentiation(modular_exponentiation(m, d, n), e, n) != m) return 1;
    printf("all %lld messages decrypt correctly\n", n);
    ll sigma = modular_exponentiation(42, d, n);   // digital signature of M' = 42
    printf("sign M' = 42: sigma = %lld, verify P(sigma) = %lld\n", sigma,
           modular_exponentiation(sigma, e, n));
}
