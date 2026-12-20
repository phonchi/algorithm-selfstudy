from math import inf
from heapq import heappush, heappop

def graph(vertices, edges):
    G = {v: {} for v in vertices}
    for u, v, w in edges:
        G[u][v] = w
    return G

def initialize(G, s):
    d, pi = dict.fromkeys(G, inf), dict.fromkeys(G)
    d[s] = 0
    return d, pi

def relax(u, v, w, d, pi):
    if d[v] > d[u] + w:
        d[v], pi[v] = d[u] + w, u
        return True
    return False

def bellman_ford(G, s):
    edges = [(u, v, w) for u in G for v, w in G[u].items()]
    d, pi = initialize(G, s)
    for _ in range(len(G) - 1):
        for u, v, w in edges:
            relax(u, v, w, d, pi)
    ok = not any(d[v] > d[u] + w for u, v, w in edges)
    return ok, d

def dijkstra(G, s):
    d, pi = initialize(G, s)
    heap, settled = [(0, s)], set()
    while heap:
        key, u = heappop(heap)
        if key != d[u]:
            continue
        settled.add(u)
        for v, w in G[u].items():
            if v not in settled and relax(u, v, w, d, pi):
                heappush(heap, (d[v], v))
    return d

# Pitfall 1: one negative edge. a is settled at 2 before b is extracted.
bad = graph("sab", [('s', 'a', 2), ('s', 'b', 5), ('b', 'a', -4)])
wrong = dijkstra(bad, "s")
ok, right = bellman_ford(bad, "s")
print("Dijkstra:    ", wrong)
print("Bellman-Ford:", right)
assert ok and wrong["a"] == 2 and right["a"] == 1

# Pitfall 2: forgetting to skip stale heap pairs rescans adjacency lists.
E = [('s', 't', 10), ('s', 'y', 5), ('t', 'x', 1), ('t', 'y', 2),
     ('y', 't', 3), ('y', 'x', 9), ('y', 'z', 2), ('z', 's', 7),
     ('z', 'x', 6), ('x', 'z', 4)]
G = graph("stxyz", E)

def count_scans(G, s, skip_stale):
    d, pi = initialize(G, s)
    heap, scans = [(0, s)], 0
    while heap:
        key, u = heappop(heap)
        if skip_stale and key != d[u]:
            continue
        for v, w in G[u].items():
            scans += 1
            if relax(u, v, w, d, pi):
                heappush(heap, (d[v], v))
    return scans

print("With check:", count_scans(G, "s", True))
print("Without check:", count_scans(G, "s", False))
assert count_scans(G, "s", False) > len(E)

# Pitfall 3: k as the innermost loop of Floyd-Warshall
W = [[0, 3, 8, inf, -4],
     [inf, 0, inf, 1, 7],
     [inf, 4, 0, inf, inf],
     [2, inf, -5, 0, inf],
     [inf, inf, inf, 6, 0]]

def floyd_in_place(W):
    D = [row[:] for row in W]
    n = len(D)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    return D

def wrong_floyd(W):
    D = [row[:] for row in W]
    n = len(D)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    return D

D = floyd_in_place(W)
bad = wrong_floyd(W)
print("Wrong first row:", bad[0])
print("Right first row:", D[0])
assert bad != D
