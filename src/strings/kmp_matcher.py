# CLRS 32.4: KMP-MATCHER. i and q keep their CLRS (1-based) meaning;
# CLRS T[i] is T[i - 1], P[q + 1] is P[q], and pi[q] is pi[q - 1] here.
import random

def compute_prefix_function(P):
    m = len(P)
    pi = [0] * m
    k = 0
    for q in range(2, m + 1):
        while k > 0 and P[k] != P[q - 1]:
            k = pi[k - 1]
        if P[k] == P[q - 1]:
            k = k + 1
        pi[q - 1] = k
    return pi

def kmp_matcher(T, P):
    n, m = len(T), len(P)
    pi = compute_prefix_function(P)            # line 1
    q = 0                                      # line 2: number of characters matched
    shifts, steps = [], 0
    for i in range(1, n + 1):                  # line 3: scan the text from left to right
        while q > 0 and P[q] != T[i - 1]:      # line 4: P[q + 1] != T[i]
            q = pi[q - 1]                      # line 5: next character does not match
            steps += 1
        if P[q] == T[i - 1]:                   # line 6
            q = q + 1                          # line 7: next character matches
        if q == m:                             # line 8: is all of P matched?
            shifts.append(i - m)               # line 9: "Pattern occurs with shift" i - m
            q = pi[q - 1]                      # line 10: look for the next match
            steps += 1
    return shifts, steps

for T in ["bacbababaabcbab",                   # the text of Figure 32.9
          "bacbabababacababacab"]:             # two overlapping occurrences
    shifts, steps = kmp_matcher(T, "ababaca")
    print(f"{T}: shifts {shifts}, q decreased {steps} times (n = {len(T)})")

# Every decrease of q is paid for by an earlier increase, so steps <= n.
rng = random.Random(32)
for trial in range(2000):
    T = "".join(rng.choice("ab") for _ in range(rng.randint(0, 40)))
    P = "".join(rng.choice("ab") for _ in range(rng.randint(1, 5)))
    shifts, steps = kmp_matcher(T, P)
    assert shifts == [s for s in range(len(T) - len(P) + 1) if T[s:s + len(P)] == P]
    assert steps <= len(T)
print("2000 random tests agree with the naive matcher")
