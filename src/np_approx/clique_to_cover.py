# Theorem 34.12: CLIQUE <=_P VERTEX-COVER via the complement graph.
from itertools import combinations
from random import Random

def complement(V, E):
    return {(u, v) for u, v in combinations(V, 2)
            if (u, v) not in E and (v, u) not in E}

def clique_to_cover(V, E, k):             # <G, k>  ->  <G-bar, |V| - k>
    return V, complement(V, E), len(V) - k

def is_clique(K, E):
    return all((u, v) in E or (v, u) in E for u, v in combinations(K, 2))

def is_cover(S, E):
    return all(u in S or v in S for u, v in E)

def has_clique(V, E, k):
    return any(is_clique(K, E) for K in combinations(V, k))

def has_cover(V, E, k):                   # a vertex cover of size k
    return any(is_cover(S, E) for S in combinations(V, k))

V = list("uvwxyz")                        # Figure 34.15(a)
E = {tuple(e) for e in "uv ux uy uz vx vy wy wz xy xz".split()}
_, Ebar, t = clique_to_cover(V, E, 4)
print("G-bar edges:", sorted("".join(e) for e in Ebar), " |V| - k =", t)
K = set("uvxy")
print("clique", sorted(K), is_clique(K, E), "-> cover", sorted(set(V) - K),
      is_cover(set(V) - K, Ebar))
print("<G, 4> in CLIQUE:", has_clique(V, E, 4),
      " <G-bar, 2> in VERTEX-COVER:", has_cover(V, Ebar, 2))

E2 = E - {("u", "x")}                     # remove the edge (u, x)
_, Ebar2, t2 = clique_to_cover(V, E2, 4)
print("without (u, x):", has_clique(V, E2, 4), has_cover(V, Ebar2, t2),
      " G-bar has", len(Ebar2), "edges")

rng = Random(211)
for _ in range(100):
    n = rng.randrange(3, 9)
    Vr = list(range(n))
    Er = {e for e in combinations(Vr, 2) if rng.random() < .5}
    k = rng.randrange(1, n + 1)
    _, H, s = clique_to_cover(Vr, Er, k)
    assert has_clique(Vr, Er, k) == has_cover(Vr, H, s)
print("100 random graphs: <G, k> in CLIQUE == <G-bar, |V| - k> in VERTEX-COVER")
