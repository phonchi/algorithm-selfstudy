from collections import deque

def bfs(adj, s):
    color = {u: "WHITE" for u in adj}
    d = {u: float("inf") for u in adj}
    pi = {u: None for u in adj}
    color[s], d[s] = "GRAY", 0
    Q = deque([s])
    while Q:
        u = Q.popleft()
        for v in adj[u]:
            if color[v] == "WHITE":
                color[v] = "GRAY"
                d[v] = d[u] + 1
                pi[v] = u
                Q.append(v)
        color[u] = "BLACK"
    return d, pi

# Figure 20.3: 9 vertices, 13 undirected edges
E3 = ["rs", "rt", "rw", "su", "sv", "tu", "uy", "vw", "vy",
      "wx", "wz", "xy", "xz"]
G3 = {c: [] for c in "rstuvwxyz"}
for a, b in E3:
    G3[a].append(b)
    G3[b].append(a)
d, pi = bfs(G3, "s")
print("v ", *G3)
print("d ", *(d[v] for v in G3))
print("pi", *(pi[v] or "-" for v in G3))
assert d == dict(r=1, s=0, t=2, u=1, v=1, w=2, x=3, y=2, z=3)

def bfs_trace(adj, s):            # print Q at each test of line 10
    d, Q = {s: 0}, deque([s])
    while Q:
        print(" ".join(f"{v}:{d[v]}" for v in Q))
        u = Q.popleft()
        for v in adj[u]:
            if v not in d:        # white = not yet in d
                d[v] = d[u] + 1
                Q.append(v)

bfs_trace(G3, "s")

import random

def bellman_distances(adj, s):    # brute force: relax |V| times
    dist = {u: float("inf") for u in adj}
    dist[s] = 0
    for _ in adj:
        for u in adj:
            for v in adj[u]:
                dist[v] = min(dist[v], dist[u] + 1)
    return dist

random.seed(206)
for _ in range(300):
    n = random.randint(1, 9)
    R = {u: [v for v in range(n) if random.random() < .25]
         for u in range(n)}
    d, _ = bfs(R, 0)
    assert d == bellman_distances(R, 0)
    assert all(d[v] <= d[u] + 1 for u in R for v in R[u])  # 20.1
print("BFS distances = brute force on 300 random digraphs")

def print_path(pi, s, v):
    if v == s:
        print(s, end=" ")
    elif pi[v] is None:
        print("no path from", s, "to", v, "exists", end=" ")
    else:
        print_path(pi, s, pi[v])
        print(v, end=" ")

d, pi = bfs(G3, "s")
print_path(pi, "s", "z"); print()
d, pi = bfs(dict(G3, q=[]), "s")       # add an isolated vertex q
print_path(pi, "s", "q"); print()
