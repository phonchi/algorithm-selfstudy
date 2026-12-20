# Section 35.2: APPROX-TSP-TOUR on Figure 35.2 (euclidean costs).
from itertools import permutations
from math import dist
from random import Random

def prim(cost, r=0):                        # MST-PRIM on a dense cost matrix
    n = len(cost)
    key = [float("inf")] * n
    parent = [None] * n
    key[r] = 0
    Q = set(range(n))
    order = []
    while Q:
        u = min(Q, key=lambda v: (key[v], v))   # ties: smaller label first
        Q.remove(u)
        order.append(u)
        for v in Q:
            if cost[u][v] < key[v]:
                key[v] = cost[u][v]
                parent[v] = u
    return parent, order

def approx_tsp(cost, r=0):
    parent, _ = prim(cost, r)               # line 2
    children = [[] for _ in parent]
    for v in range(len(parent)):
        if parent[v] is not None:
            children[parent[v]].append(v)
    tour = []
    def preorder(u):                        # line 3: list u before its children
        tour.append(u)
        for v in children[u]:
            preorder(v)
    preorder(r)
    return tour                             # line 4: the cycle returns to r

def tour_cost(cost, tour):
    return sum(cost[u][v] for u, v in zip(tour, tour[1:] + tour[:1]))

def brute_tsp(cost):
    return min(tour_cost(cost, [0, *P]) for P in permutations(range(1, len(cost))))

names = "abcdefgh"
P = [(1, 4), (1, 2), (0, 1), (3, 4), (4, 3), (3, 2), (5, 2), (2, 0)]
cost = [[dist(p, q) for q in P] for p in P]
parent, order = prim(cost)
T = [(names[parent[v]], names[v]) for v in range(8) if parent[v] is not None]
cT = sum(cost[parent[v]][v] for v in range(8) if parent[v] is not None)
print("MST-PRIM adds:", " ".join(names[u] for u in order))
print("tree edges:", T)

children = [[] for _ in range(8)]
for v in range(8):
    if parent[v] is not None:
        children[parent[v]].append(v)
W = []
def full_walk(u):                           # list u on arrival and on every return
    W.append(u)
    for v in children[u]:
        full_walk(v)
        W.append(u)
full_walk(0)
cW = sum(cost[u][v] for u, v in zip(W, W[1:]))
H = approx_tsp(cost)
cH = tour_cost(cost, H)
opt = brute_tsp(cost)
print("full walk W:", ", ".join(names[u] for u in W))
print("tour H:", ", ".join(names[u] for u in H))
print(f"c(T) = {cT:.3f}  c(W) = {cW:.3f}  c(H) = {cH:.3f}  c(H*) = {opt:.3f}")
print("c(T) <= c(H*):", cT <= opt, " c(W) = 2c(T):", abs(cW - 2 * cT) < 1e-9,
      " c(H) <= c(W):", cH <= cW, " c(H)/c(H*) =", round(cH / opt, 3))

rng = Random(211)
ratios = []
for _ in range(100):
    Q = [(rng.random(), rng.random()) for _ in range(7)]
    c = [[dist(p, q) for q in Q] for p in Q]
    tour = approx_tsp(c)
    assert sorted(tour) == list(range(7))
    ratios.append(tour_cost(c, tour) / brute_tsp(c))
assert all(1 - 1e-9 <= x <= 2 + 1e-9 for x in ratios)
print(len(ratios), "random point sets: ratio from", round(min(ratios), 3),
      "to", round(max(ratios), 3))

# Deliberate error: costs that violate the triangle inequality.
bad = [[0, 1, 1, 1, 1],
       [1, 0, 100, 2, 2],
       [1, 100, 0, 2, 2],
       [1, 2, 2, 0, 2],
       [1, 2, 2, 2, 0]]                     # c(1,2) = 100 > c(1,0) + c(0,2) = 2
tour = approx_tsp(bad)
print("nonmetric:", tour, tour_cost(bad, tour), "vs optimal", brute_tsp(bad))
