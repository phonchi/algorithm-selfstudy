# Common mistakes: trial division is exponential in beta, computing a^b before
# reducing mod n, and RSA with a modulus small enough to factor.
from math import isqrt

def trial_division(n):
    """Smallest divisor d of n with 2 <= d <= sqrt(n) (None if n is prime) and the count of tries."""
    tries = 0
    for d in range(2, isqrt(n) + 1):
        tries += 1
        if n % d == 0:
            return d, tries
    return None, tries

# 1. For a beta-bit prime n, trial division tries about sqrt(n) ~ 2^(beta/2) divisors.
print("beta  largest prime < 2^beta  divisions")
for beta in (8, 16, 24, 32):
    n = 2**beta - 1
    while trial_division(n)[0] is not None:
        n -= 2
    print(f"{beta:4} {n:23} {trial_division(n)[1]:10}")

# 2. 7^560 has 1573 bits before the final "mod 561"; repeated squaring keeps
#    every intermediate value below 561, so no product exceeds 560 * 560.
big = 7**560
print("bits of 7^560:", big.bit_length(), " 7^560 mod 561 =", big % 561)
print("bits of 560 * 560:", (560 * 560).bit_length())

# 3. A public key (e, n) = (3, 319) with a tiny n: factor n and rebuild d.
e, n = 3, 319
p, tries = trial_division(n)
q = n // p
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)                    # the attacker repeats steps 3-4 of RSA
print(f"319 = {p} * {q} after {tries} divisions, phi = {phi}, d = {d}")
print("decrypt C = 254:", pow(254, d, n))
