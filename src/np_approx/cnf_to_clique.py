# Theorem 34.11: 3-CNF-SAT <=_P CLIQUE.  Vertex (r, i) is v_i^r, literal l_i^r.
from itertools import combinations, product
from random import Random

def cnf_to_clique(F):
    lit = {(r, i): x for r, C in enumerate(F, 1) for i, x in enumerate(C, 1)}
    V = list(lit)
    E = {(u, v) for u, v in combinations(V, 2)
         if u[0] != v[0]                  # different triples: r != s
         and lit[u] != -lit[v]}           # consistent literals
    return V, E, len(F), lit              # k = number of clauses

def is_clique(K, E):
    return all((u, v) in E or (v, u) in E for u, v in combinations(K, 2))

def cnf_verify(F, bits):
    return all(any(bits[abs(x) - 1] == (x > 0) for x in C) for C in F)

F = [(1, -2, -3), (-1, 2, 3), (1, 2, 3)]   # Figure 34.14
V, E, k, lit = cnf_to_clique(F)
name = lambda x: ("~x" if x < 0 else "x") + str(abs(x))
cross = sum(1 for u, v in combinations(V, 2) if u[0] != v[0])
print("|V| =", len(V), " pairs in different triples =", cross, " |E| =", len(E), " k =", k)
print("complementary pairs:", [(name(lit[u]) + "@C%d" % u[0], name(lit[v]) + "@C%d" % v[0])
                               for u, v in combinations(V, 2)
                               if u[0] != v[0] and lit[u] == -lit[v]])
sats = [a for a in product([0, 1], repeat=3) if cnf_verify(F, a)]
cliques = [K for K in combinations(V, k) if is_clique(K, E)]
print("satisfying assignments:", sats)
print("cliques of size 3:", len(cliques))
K = ((1, 2), (2, 3), (3, 3))               # ~x2 from C1, x3 from C2, x3 from C3
print("blue clique of Figure 34.14:", [name(lit[v]) for v in K], is_clique(K, E))

def brute_sat(F, n):
    return any(cnf_verify(F, a) for a in product([0, 1], repeat=n))

def has_clique(V, E, k):
    return any(is_clique(K, E) for K in combinations(V, k))

rng = Random(211)
for _ in range(100):
    F = [tuple(i * rng.choice([-1, 1]) for i in rng.sample(range(1, 5), 3))
         for _ in range(rng.randrange(1, 6))]
    V, E, k, _ = cnf_to_clique(F)
    assert brute_sat(F, 4) == has_clique(V, E, k)
print("100 random formulas: satisfiable == has a k-clique")

F_no = list(product(*[(i, -i) for i in range(1, 4)]))   # all 8 sign patterns
V, E, k, _ = cnf_to_clique(F_no)
one_per_triple = product(*[[(r, i) for i in (1, 2, 3)] for r in range(1, k + 1)])
print("8 clauses, satisfiable:", brute_sat(F_no, 3),
      " 8-clique:", any(is_clique(K, E) for K in one_per_triple))
