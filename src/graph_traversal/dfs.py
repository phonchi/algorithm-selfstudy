# Figure 20.3: 9 vertices, 13 undirected edges
E3 = ["rs", "rt", "rw", "su", "sv", "tu", "uy", "vw", "vy",
      "wx", "wz", "xy", "xz"]
G3 = {c: [] for c in "rstuvwxyz"}
for a, b in E3:
    G3[a].append(b)
    G3[b].append(a)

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

# Figure 20.4 (= Figure 20.2 with vertices u, v, w, x, y, z)
G4 = {"u": ["v", "x"], "v": ["y"], "w": ["y", "z"],
      "x": ["v"], "y": ["x"], "z": ["z"]}
d, f, pi = dfs(G4)
for u in G4:
    print(u, f"{d[u]}/{f[u]}", "pi =", pi[u])
assert {u: (d[u], f[u]) for u in G4} == dict(
    u=(1, 8), v=(2, 7), w=(9, 12), x=(4, 5), y=(3, 6), z=(10, 11))
events = sorted([(d[u], "(" + u) for u in G4]
                + [(f[u], u + ")") for u in G4])
print(" ".join(e for _, e in events))     # parenthesis structure

def nested_or_disjoint(a, b):     # Theorem 20.7 for one pair
    (p, q), (r, s) = (d[a], f[a]), (d[b], f[b])
    return q < r or s < p or p < r < s < q or r < p < q < s

assert all(nested_or_disjoint(a, b) for a in G4 for b in G4
           if a != b)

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

# Figure 20.5(a); the main loop meets s before t.
G5 = {"s": ["z", "w"], "t": ["v", "u"], "u": ["t", "v"],
      "v": ["s", "w"], "w": ["x"], "x": ["z"], "y": ["x"],
      "z": ["y", "w"]}
kind = classify(G5)
for k in "TBFC":
    print(k, sorted(a + b for (a, b), c in kind.items() if c == k))
assert kind == {("s", "z"): "T", ("z", "y"): "T", ("y", "x"): "T",
                ("x", "z"): "B", ("z", "w"): "T", ("w", "x"): "C",
                ("s", "w"): "F", ("t", "v"): "T", ("v", "s"): "C",
                ("v", "w"): "C", ("t", "u"): "T", ("u", "t"): "B",
                ("u", "v"): "C"}

# Theorem 20.10 on the undirected graph of Figure 20.3
first = {}
for (u, v), k in classify(G3).items():     # in exploration order
    first.setdefault(frozenset((u, v)), k)
print(len(first), "edges:", sorted(set(first.values())))
print("tree edges:", list(first.values()).count("T"),
      "= |V| - 1 =", len(G3) - 1)

# Each DFS-VISIT call is a Python frame; Python stops at
# sys.getrecursionlimit() frames (1000 in CPython, 3000 in IPython).
# sys.setrecursionlimit only moves the check: the C stack can
# overflow and crash the kernel. The fix is an explicit stack.
import sys

n = 3 * sys.getrecursionlimit()
path = {i: [i + 1] for i in range(n - 1)}   # 0 -> 1 -> ... -> n-1
path[n - 1] = []
try:
    dfs(path)
except RecursionError:
    print("RecursionError")

def dfs_iter(adj, order=None):     # explicit stack of iterators
    d, f, pi, time = {}, {}, {}, 0
    for s in order or adj:
        if s in d:
            continue
        time += 1
        d[s], pi[s] = time, None
        stack = [(s, iter(adj[s]))]
        while stack:
            u, it = stack[-1]
            v = next(it, None)
            if v is None:            # Adj[u] exhausted: finish u
                stack.pop()
                time += 1
                f[u] = time
            elif v not in d:         # white: discover v, go deeper
                time += 1
                d[v], pi[v] = time, u
                stack.append((v, iter(adj[v])))
    return d, f, pi

assert dfs_iter(G4) == dfs(G4)          # same timestamps as before
d, f, _ = dfs_iter(path)
print(len(d), "vertices; root finishes at", f[0], "= 2|V|")

for u in G5:
    print(u, *[t[u] for t in dfs(G5)[:2]])
