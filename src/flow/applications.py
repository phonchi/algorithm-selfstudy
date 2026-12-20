from collections import deque
from itertools import combinations

def max_flow(V, C, s, t):
    """Edmonds-Karp; returns (|f|, f, S) with S reachable in G_f."""
    f = {e: 0 for e in C}
    def c_f(u, v):
        return C[u, v] - f[u, v] if (u, v) in C else f.get((v, u), 0)
    while True:
        parent, Q = {s: None}, deque([s])
        while Q:
            u = Q.popleft()
            for v in V:
                if v not in parent and c_f(u, v) > 0:
                    parent[v] = u
                    Q.append(v)
        if t not in parent:
            val = sum(x for (u, v), x in f.items() if u == s)
            return val, f, [v for v in V if v in parent]
        p, v = [], t
        while v != s:
            p.append((parent[v], v))
            v = parent[v]
        d = min(c_f(u, v) for u, v in p)
        for u, v in p:
            if (u, v) in C:
                f[u, v] += d
            else:
                f[v, u] -= d

# Edge-disjoint paths (KT 7.6): every edge gets capacity 1
V = ['s', 'a', 'b', 'c', 'd', 'e', 't']
E = [('s', 'a'), ('s', 'b'), ('s', 'c'), ('a', 'c'), ('a', 'd'),
     ('b', 'd'), ('c', 'd'), ('d', 'e'), ('d', 't'), ('e', 't')]
val, f, S = max_flow(V, {e: 1 for e in E}, 's', 't')
print('max flow with unit capacities:', val)

used = {e for e in E if f[e] == 1}         # decompose the integer flow
paths = []
while any(u == 's' for u, v in used):
    p = ['s']
    while p[-1] != 't':
        e = next(e for e in sorted(used) if e[0] == p[-1])
        used.remove(e)
        p.append(e[1])
    paths.append(p)
print('paths:', [' '.join(p) for p in paths])

def simple_paths(u, seen):                 # brute force: all s-t paths
    if u == 't':
        yield ['t']
        return
    for a, b in E:
        if a == u and b not in seen:
            for rest in simple_paths(b, seen | {b}):
                yield [u] + rest

allp = [list(zip(p, p[1:])) for p in simple_paths('s', {'s'})]
best = max(k for k in range(len(allp) + 1) for group in combinations(allp, k)
           if len({e for p in group for e in p}) == sum(map(len, group)))
print(len(allp), 'simple paths; at most', best, 'pairwise edge-disjoint')
assert best == val == len(paths)
print('cut certificate S =', S, 'edges', [e for e in E if e[0] in S and e[1] not in S])

# A cut as a bottleneck: raise c(v4, t) on the minimum cut of Fig. 24.1(a)
V = ['s', 'v1', 'v2', 'v3', 'v4', 't']
C = {('s', 'v1'): 16, ('s', 'v2'): 13, ('v2', 'v1'): 4,
     ('v1', 'v3'): 12, ('v3', 'v2'): 9, ('v2', 'v4'): 14,
     ('v4', 'v3'): 7, ('v3', 't'): 20, ('v4', 't'): 4}
for cap in [4, 5, 6, 7, 10]:
    val, f, S = max_flow(V, {**C, ('v4', 't'): cap}, 's', 't')
    print(f'c(v4, t) = {cap:2}: max flow {val}, S = {S}')
