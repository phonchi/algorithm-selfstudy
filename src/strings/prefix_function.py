# CLRS 32.4: COMPUTE-PREFIX-FUNCTION. q and k keep their CLRS (1-based) meaning;
# CLRS P[j] is P[j - 1] here, and CLRS pi[q] is stored in pi[q - 1].
def compute_prefix_function(P):
    m = len(P)
    pi = [0] * m                               # line 1: pi[1 : m]
    pi[0] = 0                                  # line 2: pi[1] = 0
    k = 0                                      # line 3
    for q in range(2, m + 1):                  # line 4: for q = 2 to m
        while k > 0 and P[k] != P[q - 1]:      # line 5: P[k + 1] != P[q]
            k = pi[k - 1]                      # line 6: k = pi[k]
        if P[k] == P[q - 1]:                   # line 7: P[k + 1] == P[q]
            k = k + 1                          # line 8
        pi[q - 1] = k                          # line 9: pi[q] = k
    return pi                                  # line 10

def by_definition(P):
    """pi[q] = max{k : k < q and P[:k] is a suffix of P[:q]}, straight from the definition."""
    return [max(k for k in range(q) if P[:q].endswith(P[:k])) for q in range(1, len(P) + 1)]

def pi_star(pi, q):
    """Lemma 32.5: pi*[q] = {pi[q], pi^(2)[q], ...}, stopping at 0."""
    out = []
    while q > 0:
        q = pi[q - 1]
        out.append(q)
    return out

P = "ababaca"
pi = compute_prefix_function(P)
print("i     :", list(range(1, len(P) + 1)))
print("P[i]  :", list(P))
print("pi[i] :", pi)
print("pi*[5] =", pi_star(pi, 5))              # Figure 32.10: {3, 1, 0}

P2 = "ababbabbabbababbabb"                     # Exercise 32.4-1
print(P2, compute_prefix_function(P2))
for P in ["ababaca", P2, "aaaaa", "abcabcab", "aabaaab"]:
    assert compute_prefix_function(P) == by_definition(P)
print("matches the definition on 5 patterns")
