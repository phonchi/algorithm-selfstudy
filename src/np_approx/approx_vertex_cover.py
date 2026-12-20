# Section 35.1: APPROX-VERTEX-COVER, line by line, on Figure 35.1.
from itertools import combinations
from random import Random

def approx_vertex_cover(E, trace=False):
    C = set()                               # line 1
    Ep = list(E)                            # line 2: E' = G.E (a copy)
    A = []
    while Ep:                               # line 3
        u, v = Ep[0]                        # line 4: an arbitrary edge of E'
        C |= {u, v}                         # line 5
        gone = [e for e in Ep if u in e or v in e]
        Ep = [e for e in Ep if e not in gone]   # line 6
        A.append((u, v))
        if trace:
            print("pick", (u, v), "remove", gone)
    return C, A                             # line 7 returns C

def approx_cover(E):                        # one pass over the edges: O(V + E)
    C = set()
    for u, v in E:
        if u not in C and v not in C:       # (u, v) is still in E'
            C.update((u, v))
    return C

def is_cover(S, E):
    return all(u in S or v in S for u, v in E)

def brute_cover(V, E):                      # an optimal cover, exponential time
    for k in range(len(V) + 1):
        for S in combinations(V, k):
            if is_cover(S, E):
                return set(S)

# Figure 35.1, listing first the edges the figure picks in line 4.
E = [("b", "c"), ("e", "f"), ("d", "g"), ("a", "b"),
     ("c", "d"), ("c", "e"), ("d", "e"), ("d", "f")]
C, A = approx_vertex_cover(E, trace=True)
opt = brute_cover("abcdefg", E)
print("C =", sorted(C), "|C| =", len(C), " A =", A)
print("C* =", sorted(opt), "|C*| =", len(opt), " |C| = 2|A| =", 2 * len(A),
      "<= 2|C*| =", 2 * len(opt))
assert approx_cover(E) == C and is_cover(C, E)

rng = Random(211)
ratios = []
for _ in range(200):
    n = rng.randrange(3, 10)
    Er = [e for e in combinations(range(n), 2) if rng.random() < .4]
    C = approx_cover(Er)
    opt = brute_cover(range(n), Er)
    assert is_cover(C, Er) and len(C) <= 2 * len(opt)
    ratios.append(len(C) / len(opt) if opt else 1)
print(len(ratios), "random graphs: ratio from", min(ratios), "to", max(ratios))

# The factor 2 is tight for this algorithm: K_{3,3} always gives 6, C* has 3.
K33 = [(u, v) for u in "abc" for v in "xyz"]
print("K33:", len(approx_cover(K33)), len(brute_cover("abcxyz", K33)))
