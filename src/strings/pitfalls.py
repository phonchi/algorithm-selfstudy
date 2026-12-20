# Five common mistakes; each part prints what goes wrong.

# 1. A slice comparison is not one step: it copies m characters and compares
#    up to m of them. Count the comparisons with a character class.
class Ch:
    count = 0
    def __init__(self, c):
        self.c = c
    def __eq__(self, other):
        Ch.count += 1
        return self.c == other.c

n, m = 40, 20
T, P = [Ch("a") for _ in range(n)], [Ch("a") for _ in range(m)]
hits = sum(T[s:s + m] == P for s in range(n - m + 1))
print(f"1. a^{n} vs a^{m}: {hits} shifts, {Ch.count} character comparisons = (n-m+1)m")

# 2. Rabin-Karp without "mod q": the window values become huge integers.
text = "Rabin and Karp proposed a string-matching algorithm"
d, m = 256, 20
t = 0
for c in text[:m]:
    t = d * t + ord(c)
print("2. a 20-character window without mod has", t.bit_length(), "bits; with mod 101 it is", t % 101)

# 3. q too small: many spurious hits, each costing up to an O(m) check in line 9.
T = "".join(str(i * i) for i in range(1, 2001))
P = "99856"                                 # 316 * 316
for q in (13, 101, 10007):
    h, p, t, hits, valid = pow(10, 4, q), int(P) % q, int(T[:5]) % q, 0, 0
    for s in range(len(T) - 4):
        if p == t:
            hits += 1
            valid += T[s:s + 5] == P
        if s < len(T) - 5:
            t = (10 * (t - int(T[s]) * h) + int(T[s + 5])) % q
    print(f"3. n = {len(T)}, q = {q:5}: {hits:4} hits, {valid} valid, {hits - valid} spurious")

# 4. Mixing 0- and 1-indexing in line 6: with pi[q - 1] holding CLRS pi[q],
#    writing k = pi[k] instead of k = pi[k - 1] can loop forever.
def prefix_function(P, wrong=False, limit=100):
    pi, k, steps = [0] * len(P), 0, 0
    for q in range(2, len(P) + 1):
        while k > 0 and P[k] != P[q - 1]:
            k = pi[k] if wrong else pi[k - 1]
            steps += 1
            if steps > limit:
                return "stuck in the while loop"
        if P[k] == P[q - 1]:
            k += 1
        pi[q - 1] = k
    return pi
for P in ("ababaca", "aab"):
    print(f"4. {P}: correct {prefix_function(P)}, k = pi[k]: {prefix_function(P, True)}")

# 5. After a match, line 10 sets q = pi[q]. Resetting q = 0 misses overlaps.
def kmp(T, P, reset_to_zero=False):
    pi, q, out = prefix_function(P), 0, []
    for i in range(1, len(T) + 1):
        while q > 0 and P[q] != T[i - 1]:
            q = pi[q - 1]
        if P[q] == T[i - 1]:
            q += 1
        if q == len(P):
            out.append(i - len(P))
            q = 0 if reset_to_zero else pi[q - 1]
    return out
for T, P in (("aaaaaa", "aaa"), ("bacbabababacababacab", "ababaca")):
    print(f"5. {T} / {P}: q = pi[q] gives {kmp(T, P)}, q = 0 gives {kmp(T, P, True)}")
