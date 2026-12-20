from math import inf

def graph(vertices, edges):
    G = {v: {} for v in vertices}      # G[u][v] = w(u, v)
    for u, v, w in edges:
        G[u][v] = w
    return G

def initialize(G, s):                  # INITIALIZE-SINGLE-SOURCE(G, s)
    d, pi = dict.fromkeys(G, inf), dict.fromkeys(G)   # NIL -> None
    d[s] = 0
    return d, pi

def relax(u, v, w, d, pi):             # RELAX(u, v, w); True if v.d decreased
    if d[v] > d[u] + w:
        d[v], pi[v] = d[u] + w, u
        return True
    return False

# Figure 22.3 (a): v.d = 9 > 5 + 2, so v.d drops to 7 and v.pi = u
d, pi = {"u": 5, "v": 9}, {"u": None, "v": None}
assert relax("u", "v", 2, d, pi)
print("(a)", d, pi)
# Figure 22.3 (b): v.d = 6 <= 5 + 2, nothing changes
d, pi = {"u": 5, "v": 6}, {"u": None, "v": None}
assert not relax("u", "v", 2, d, pi)
print("(b)", d, pi)

# inf + w is still inf, so an edge out of an unreached vertex never helps
d, pi = {"u": inf, "v": inf}, {"u": None, "v": None}
print("inf:", relax("u", "v", -5, d, pi), d)

# Figure 22.1: three cycles and their weights
F = graph("sabcdefghij",
          [("s", "a", 3), ("s", "c", 5), ("s", "e", 2), ("a", "b", -4),
           ("b", "g", 4), ("c", "d", 6), ("d", "c", -3), ("d", "g", 8),
           ("e", "f", 3), ("f", "e", -6), ("f", "g", 7),
           ("h", "i", 2), ("i", "j", 3), ("j", "h", -8)])

def weight(G, path):
    return sum(G[u][v] for u, v in zip(path, path[1:]))

for cycle in ["cdc", "efe", "hijh"]:
    print("cycle", "-".join(cycle), "weight", weight(F, cycle))
print("s->a->b:", weight(F, "sab"), " s->c->d:", weight(F, "scd"))
d, pi = initialize(F, "s")
print(d["s"], d["a"], pi["a"])
