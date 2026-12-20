import random
def dfs(adj, order=None):
    color = {u: "WHITE" for u in adj}
    pi = {u: None for u in adj}
    d, f = {}, {}
    time = 0

    def visit(u):
        nonlocal time
        time += 1                  # white vertex u just discovered
        d[u] = time
        color[u] = "GRAY"
        for v in adj[u]:           # explore each edge (u, v)
            if color[v] == "WHITE":
                pi[v] = u
                visit(v)
        time += 1
        f[u] = time
        color[u] = "BLACK"         # u is finished

    for u in order or adj:
        if color[u] == "WHITE":
            visit(u)
    return d, f, pi
def transpose(adj):
    GT = {u: [] for u in adj}
    for u in adj:
        for v in adj[u]:
            GT[v].append(u)
    return GT

def scc(adj, order=None):
    _, f, _ = dfs(adj, order)                  # line 1
    GT = transpose(adj)                        # line 2
    comps, seen = [], set()

    def collect(u, comp):                      # DFS-VISIT on G^T
        seen.add(u)
        comp.append(u)
        for v in GT[u]:
            if v not in seen:
                collect(v, comp)

    finish_order = [None] * (2 * len(adj) + 1)
    for u in adj:
        finish_order[f[u]] = u
    for u in reversed(finish_order):  # line 3
        if u is None:
            continue
        if u not in seen:
            comps.append([])                   # line 4: a new tree
            collect(u, comps[-1])
    return comps

# Figure 20.9: the first DFS meets c first, then b.
G9 = {"a": ["b"], "b": ["c", "e", "f"], "c": ["g", "d"],
      "d": ["c", "h"], "e": ["a", "f"], "f": ["g"],
      "g": ["f", "h"], "h": ["h"]}
d, f, _ = dfs(G9, order="cbadefgh")
print(" ".join(f"{u}:{d[u]}/{f[u]}" for u in sorted(G9)))
print(scc(G9, order="cbadefgh"))
print(scc(G9))                     # alphabetical first pass

def brute_scc(adj):                    # mutual reachability
    R = {u: set(dfs(adj, [u])[0]) for u in adj}   # reached from u
    return {frozenset(v for v in adj if v in R[u] and u in R[v])
            for u in adj}

def as_sets(comps):
    return {frozenset(c) for c in comps}

assert as_sets(scc(G9, "cbadefgh")) == brute_scc(G9)
random.seed(205)
for _ in range(300):
    n = random.randint(1, 10)
    R = {u: [v for v in range(n) if random.random() < .2]
         for u in range(n)}
    assert as_sets(scc(R)) == brute_scc(R)
print("SCC = mutual reachability on 300 random digraphs")

# Deliberate error: second pass in INCREASING order of u.f
_, f, _ = dfs(G9, order="cbadefgh")
_, _, pi = dfs(transpose(G9), sorted(G9, key=f.get))
trees = {}
for u in G9:
    r = u
    while pi[r] is not None:           # climb to the tree's root
        r = pi[r]
    trees.setdefault(r, []).append(u)
print(list(trees.values()))
assert as_sets(trees.values()) != brute_scc(G9)
