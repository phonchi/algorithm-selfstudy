// Common mistakes: trial division is exponential in beta, computing a^b before
// reducing mod n, and RSA with a modulus small enough to factor.
#include <cmath>
#include <cstdio>
#include <initializer_list>
typedef unsigned long long ull;

ull tries;                               // divisions made by the last call
ull trial_division(ull n) {              // smallest divisor in [2, sqrt(n)], or 0 if prime
    tries = 0;
    for (ull d = 2; d * d <= n; d++) {
        tries++;
        if (n % d == 0) return d;
    }
    return 0;
}

int main() {
    // 1. A beta-bit prime needs about 2^(beta/2) trial divisions.
    printf("beta  largest prime < 2^beta  divisions\n");
    for (int beta : {8, 16, 24, 32}) {
        ull n = (1ULL << beta) - 1;
        while (trial_division(n) != 0) n -= 2;
        printf("%4d %23llu %10llu\n", beta, n, tries);
    }
    // 2. 7^560 needs about 560 lg 7 bits; a 64-bit variable silently wraps around.
    printf("bits of 7^560: about %.0f\n", std::floor(560 * std::log2(7.0)) + 1);
    ull naive = 1;
    for (int i = 0; i < 560; i++) naive *= 7;          // wraps modulo 2^64
    printf("(7^560 computed in 64 bits) mod 561 = %llu, but the true value is 1\n", naive % 561);
    // 3. Factor the tiny modulus of the public key (3, 319) and rebuild d.
    ull n = 319, p = trial_division(n), q = n / p, phi = (p - 1) * (q - 1), d = 1;
    while (3 * d % phi != 1) d++;                      // fine for a toy phi
    printf("319 = %llu * %llu after %llu divisions, phi = %llu, d = %llu\n", p, q, tries, phi, d);
}
