# CLRS 31.2: EUCLID and Lame's theorem (Theorem 31.11) on Fibonacci inputs.
def euclid(a, b):
    """gcd of nonnegative integers a, b."""
    if b == 0:                       # line 1
        return a                     # line 2
    return euclid(b, a % b)          # line 3 (else return ...)

def calls(a, b):
    """Number of recursive calls made by EUCLID(a, b)."""
    return 0 if b == 0 else 1 + calls(b, a % b)

# gcd(30, 21), as traced in Section 31.2
a, b = 30, 21
chain = [f"EUCLID({a}, {b})"]
while b != 0:
    a, b = b, a % b
    chain.append(f"EUCLID({a}, {b})")
print(" = ".join(chain), "=", euclid(30, 21))
print("recursive calls:", calls(30, 21))
print("gcd(24, 30) =", euclid(24, 30), " gcd(5, 7) =", euclid(5, 7),
      " gcd(0, 9) =", euclid(0, 9))

# Fibonacci numbers F_0, F_1, ... (equation (3.31))
F = [0, 1]
while len(F) < 20:
    F.append(F[-1] + F[-2])

# EUCLID(F_{k+1}, F_k) makes exactly k - 1 recursive calls ...
# ... and no pair a > b >= 1 with b < F_{k+1} makes k or more (Theorem 31.11)
print(" k  F(k+1)  F(k)  calls  max over b < F(k+1)")
for k in range(2, 12):
    c = calls(F[k + 1], F[k])
    worst = max(calls(a, b) for b in range(1, F[k + 1]) for a in range(b + 1, 300))
    assert c == k - 1 and worst == k - 1
    print(f"{k:2} {F[k + 1]:7} {F[k]:5} {c:6} {worst:6}")
