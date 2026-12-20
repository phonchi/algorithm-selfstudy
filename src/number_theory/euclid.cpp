// CLRS 31.2: EUCLID and Lame's theorem (Theorem 31.11) on Fibonacci inputs.
#include <cstdio>
#include <iostream>
#include <vector>
using namespace std;

long long euclid(long long a, long long b) {
    if (b == 0)                      // line 1
        return a;                    // line 2
    return euclid(b, a % b);         // line 3 (else return ...)
}

int calls(long long a, long long b) {    // recursive calls made by EUCLID(a, b)
    return b == 0 ? 0 : 1 + calls(b, a % b);
}

int main() {
    long long a = 30, b = 21;            // gcd(30, 21), as traced in Section 31.2
    cout << "EUCLID(" << a << ", " << b << ")";
    while (b != 0) {
        long long r = a % b;
        a = b; b = r;
        cout << " = EUCLID(" << a << ", " << b << ")";
    }
    cout << " = " << euclid(30, 21) << "\n";
    cout << "recursive calls: " << calls(30, 21) << "\n";
    cout << "gcd(24, 30) = " << euclid(24, 30) << "  gcd(5, 7) = " << euclid(5, 7)
         << "  gcd(0, 9) = " << euclid(0, 9) << "\n";

    vector<long long> F = {0, 1};        // Fibonacci numbers
    while (F.size() < 20) F.push_back(F[F.size() - 1] + F[F.size() - 2]);
    cout << " k  F(k+1)  F(k)  calls  max over b < F(k+1)\n";
    for (int k = 2; k < 12; k++) {
        int c = calls(F[k + 1], F[k]), worst = 0;
        for (long long y = 1; y < F[k + 1]; y++)
            for (long long x = y + 1; x < 300; x++) worst = max(worst, calls(x, y));
        if (c != k - 1 || worst != k - 1) { cout << "Lame bound violated\n"; return 1; }
        printf("%2d %7lld %5lld %6d %6d\n", k, F[k + 1], F[k], c, worst);
    }
}
