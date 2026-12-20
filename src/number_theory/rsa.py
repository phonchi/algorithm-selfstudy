# CLRS 31.7: RSA with the small key set of Exercise 31.7-1 (p = 11, q = 29, e = 3).
def euclid(a, b):
    return a if b == 0 else euclid(b, a % b)

def extended_euclid(a, b):
    if b == 0:
        return a, 1, 0
    d1, x1, y1 = extended_euclid(b, a % b)
    return d1, y1, x1 - (a // b) * y1

def modular_exponentiation(a, b, n):
    if b == 0:
        return 1
    elif b % 2 == 0:
        d = modular_exponentiation(a, b // 2, n)
        return (d * d) % n
    else:
        d = modular_exponentiation(a, b - 1, n)
        return (a * d) % n

p, q = 11, 29                          # step 1: two distinct primes
n = p * q                              # step 2
phi = (p - 1) * (q - 1)                # phi(n) = (p - 1)(q - 1), equation (31.21)
print("n =", n, " phi(n) =", phi)
for e in (5, 7):
    print(f"e = {e}: gcd(e, phi(n)) = {euclid(e, phi)}, no inverse")
e = 3                                  # step 3: small odd e with gcd(e, phi(n)) = 1
g, x, y = extended_euclid(e, phi)      # step 4: d = e^{-1} mod phi(n)
d = x % phi
print(f"e = {e}: EXTENDED-EUCLID({e}, {phi}) = {(g, x, y)}, d = {x} mod {phi} = {d}")
assert g == 1 and e * d % phi == 1
print("public key P = (e, n) =", (e, n), " secret key S = (d, n) =", (d, n))   # steps 5, 6

M = 100
C = modular_exponentiation(M, e, n)    # P(M) = M^e mod n, equation (31.37)
back = modular_exponentiation(C, d, n) # S(C) = C^d mod n, equation (31.38)
print(f"encrypt M = {M}: C = {M}^{e} mod {n} = {C}")
print(f"decrypt: {C}^{d} mod {n} = {back}")
assert back == M

# Theorem 31.36: S(P(M)) = P(S(M)) = M for every M in Z_n, including multiples of p or q
assert all(modular_exponentiation(modular_exponentiation(m, e, n), d, n) == m and
           modular_exponentiation(modular_exponentiation(m, d, n), e, n) == m for m in range(n))
print("all", n, "messages decrypt correctly")

# Digital signature: sigma = S_A(M'), Bob checks P_A(sigma) == M'
M2 = 42
sigma = modular_exponentiation(M2, d, n)
print(f"sign M' = {M2}: sigma = {sigma}, verify P(sigma) = {modular_exponentiation(sigma, e, n)}")
print("forged sigma + 1 verifies to", modular_exponentiation(sigma + 1, e, n))
