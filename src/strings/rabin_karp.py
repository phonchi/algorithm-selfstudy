# CLRS 32.2: RABIN-KARP-MATCHER. CLRS T[j] is T[j - 1] here (0-indexed strings).
def rabin_karp_matcher(T, P, d, q, digit=int):
    """digit maps a character to its value 0..d-1 (int for decimal digits)."""
    n, m = len(T), len(P)
    h = pow(d, m - 1, q)                        # line 1: h = d^(m-1) mod q
    p = 0                                       # line 2
    t = 0                                       # line 3: t_0
    for i in range(1, m + 1):                   # line 4  // preprocessing
        p = (d * p + digit(P[i - 1])) % q       # line 5
        t = (d * t + digit(T[i - 1])) % q       # line 6
    valid, spurious, windows = [], [], []
    for s in range(n - m + 1):                  # line 7  // matching
        windows.append(t)                       # t = t_s here (loop invariant)
        if p == t:                              # line 8  // a hit?
            if P == T[s:s + m]:                 # line 9  // valid shift?
                valid.append(s)                 # line 10
            else:
                spurious.append(s)
        if s < n - m:                           # line 11
            t = (d * (t - digit(T[s]) * h) + digit(T[s + m])) % q   # line 12
    return valid, spurious, windows

# Equation (32.1) without a modulus: 31415 -> 14152
ts, m = 31415, 5
print("t_{s+1} =", 10 * (ts - 10 ** (m - 1) * 3) + 2)

# Figure 32.4: d = 10, q = 13
T, P = "2359023141526739921", "31415"
valid, spurious, w = rabin_karp_matcher(T, P, 10, 13)
print("h =", pow(10, 4, 13), " p =", int(P) % 13)
print("t_s mod 13 for s = 0..14:", w)
assert w == [int(T[s:s + 5]) % 13 for s in range(len(T) - 4)]
print("valid shifts:", valid, " spurious hits:", spurious)

# Exercise 32.2-1: q = 11
valid, spurious, w = rabin_karp_matcher("3141592653589793", "26", 10, 11)
print("Exercise 32.2-1: valid", valid, "spurious", spurious)

# Any text: radix d = 256, characters mapped by ord
valid, spurious, _ = rabin_karp_matcher("abracadabra", "abra", 256, 101, ord)
print("abracadabra / abra:", valid, spurious)
