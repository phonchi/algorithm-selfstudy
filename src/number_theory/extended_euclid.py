# CLRS 31.2: EXTENDED-EUCLID; Figure 31.1 and modular inverses (Corollary 31.26).
def extended_euclid(a, b, rows=None):
    """Return (d, x, y) with d = gcd(a, b) = ax + by; rows records each level."""
    if b == 0:                                       # line 1
        if rows is not None:
            rows.append((a, b, None, a, 1, 0))
        return a, 1, 0                               # line 2
    d1, x1, y1 = extended_euclid(b, a % b, rows)     # line 3: (d', x', y')
    d, x, y = d1, y1, x1 - (a // b) * y1             # line 4
    if rows is not None:
        rows.append((a, b, a // b, d, x, y))
    return d, x, y                                   # line 5

def inverse(a, n):
    """a^{-1} mod n, or None when gcd(a, n) != 1."""
    d, x, y = extended_euclid(a, n)
    return x % n if d == 1 else None

# Figure 31.1: EXTENDED-EUCLID(99, 78), one line per level of recursion
rows = []
d, x, y = extended_euclid(99, 78, rows)
print("  a   b  a//b  d    x    y")
for a, b, q, dd, xx, yy in reversed(rows):       # rows were recorded bottom-up
    print(f"{a:3} {b:3} {'-' if q is None else q:>5} {dd:2} {xx:4} {yy:4}")
    assert dd == a * xx + b * yy
print(f"gcd(99, 78) = {d} = 99*({x}) + 78*{y}")

# Theorem 31.2: gcd is the smallest positive linear combination 99x + 78y
print("smallest positive 99x + 78y:",
      min(v for v in (99 * i + 78 * j for i in range(-40, 41) for j in range(-40, 41)) if v > 0))

# Inverses: Section 31.3 example (5 mod 11) and the RSA exponent of Exercise 31.7-1
print("EXTENDED-EUCLID(5, 11) =", extended_euclid(5, 11), "-> 5^-1 mod 11 =", inverse(5, 11))
print("EXTENDED-EUCLID(3, 280) =", extended_euclid(3, 280), "-> 3^-1 mod 280 =", inverse(3, 280))
print("6^-1 mod 15:", inverse(6, 15), "(gcd(6, 15) = 3)")
