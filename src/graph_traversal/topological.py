from collections import deque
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
def classify(adj, order=None):
    d, f, kind = {}, {}, {}
    time = 0

    def visit(u):
        nonlocal time
        time += 1
        d[u] = time                  # gray: in d, not yet in f
        for v in adj[u]:
            if v not in d:
                kind[u, v] = "T"     # v white: tree edge
                visit(v)
            elif v not in f:
                kind[u, v] = "B"     # v gray: back edge
            else:                    # v black: compare d values
                kind[u, v] = "F" if d[u] < d[v] else "C"
        time += 1
        f[u] = time

    for u in order or adj:
        if u not in d:
            visit(u)
    return kind
def topological_sort(adj, order=None):
    seen, L = set(), deque()           # L: the linked list

    def visit(u):
        seen.add(u)
        for v in adj[u]:
            if v not in seen:
                visit(v)
        L.appendleft(u)                # u finished: insert at front

    for u in order or adj:
        if u not in seen:
            visit(u)
    return list(L)

def is_topological(adj, order):
    pos = {u: i for i, u in enumerate(order)}
    return len(pos) == len(adj) and all(
        pos[u] < pos[v] for u in adj for v in adj[u])

# Figure 20.7: main loop meets shirt, watch, undershorts, socks
G7 = {"shirt": ["tie", "belt"], "tie": ["jacket"], "jacket": [],
      "belt": ["jacket"], "watch": [],
      "undershorts": ["pants", "shoes"],
      "pants": ["shoes", "belt"], "shoes": [], "socks": ["shoes"]}
order = topological_sort(G7)
print(" ".join(order))
assert order == ["socks", "undershorts", "pants", "shoes", "watch",
                 "shirt", "belt", "tie", "jacket"]
assert is_topological(G7, order)

# Deliberate error: increasing finish time or discovery time.
d, f, _ = dfs(G7)
for name, t in [("increasing f", f), ("increasing d", d)]:
    L = sorted(G7, key=t.get)
    bad = [(u, v) for u in G7 for v in G7[u]
           if L.index(u) > L.index(v)]
    print(f"{name}: valid = {is_topological(G7, L)},",
          f"{len(bad)} backward edges, e.g. {bad[0]}")
    assert not is_topological(G7, L)

# Lemma 20.11: a cycle shows up as a back edge.
cyc = {u: list(vs) for u, vs in G7.items()}
cyc["jacket"].append("shirt")            # shirt -> tie -> jacket
print([e for e, k in classify(cyc).items() if k == "B"])
print(is_topological(cyc, topological_sort(cyc)))

def kahn(adj):
    indeg = {u: 0 for u in adj}
    for u in adj:
        for v in adj[u]:
            indeg[v] += 1
    Q = deque(u for u in adj if indeg[u] == 0)
    out = []
    while Q:
        u = Q.popleft()
        out.append(u)
        for v in adj[u]:              # delete u's outgoing edges
            indeg[v] -= 1
            if indeg[v] == 0:
                Q.append(v)
    return out                        # shorter than |V| iff a cycle

print(" ".join(kahn(G7)))
print(len(kahn(cyc)), "of", len(cyc), "vertices output: a cycle")

import random
random.seed(204)
for _ in range(300):
    n = random.randint(1, 9)
    rank = random.sample(range(n), n)       # hidden order: a dag
    D = {u: [v for v in range(n)
             if rank[u] < rank[v] and random.random() < .3]
         for u in range(n)}
    assert is_topological(D, topological_sort(D))
    assert is_topological(D, kahn(D))
print("both orders valid on 300 random dags")
