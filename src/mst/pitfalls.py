import random
from heapq import heappush, heappop
from itertools import combinations
from math import inf

class DisjointSet:
    def __init__(self, vertices):
        self.parent = {x: x for x in vertices}
        self.rank = dict.fromkeys(vertices, 0)

    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def link(self, x, y):                  # CLRS LINK: expects two distinct roots
        if self.rank[x] > self.rank[y]:
            self.parent[y] = x
        else:
            self.parent[x] = y
            if self.rank[x] == self.rank[y]:
                self.rank[y] += 1

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x != y:
            self.link(x, y)

def weight(tree):
    return sum(w for u, v, w in tree)

def kruskal(vertices, edges, check=True):
    ds, A = DisjointSet(vertices), []
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if not check or ds.find(u) != ds.find(v):
            A.append((u, v, w))
            ds.union(u, v)
    return A

def adjacency(vertices, edges):
    adj = {v: [] for v in vertices}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj

def prim(vertices, edges, root):           # lazy heapq version
    adj = adjacency(vertices, edges)
    key, parent = dict.fromkeys(vertices, inf), dict.fromkeys(vertices)
    key[root] = 0
    heap, used = [(0, root)], set()
    while heap:
        k, u = heappop(heap)
        if u in used or k != key[u]:
            continue
        used.add(u)
        for v, w in adj[u]:
            if v not in used and w < key[v]:
                parent[v], key[v] = u, w
                heappush(heap, (w, v))
    return [(parent[v], v, key[v]) for v in vertices if v != root]

V = "abcdefghi"                            # Figure 21.1
E = [("a","b",4), ("a","h",8), ("b","c",8), ("b","h",11), ("c","d",7),
     ("c","f",4), ("c","i",2), ("d","e",9), ("d","f",14), ("e","f",10),
     ("f","g",2), ("g","h",1), ("g","i",6), ("h","i",7)]

# 1. Kruskal without the test of line 7: every edge is accepted
bad = kruskal(V, E, check=False)
ds = DisjointSet(V)
for u, v, w in bad:                        # first edge whose endpoints are already joined
    if ds.find(u) == ds.find(v):
        print("no line 7:", len(bad), "edges, weight", weight(bad), "; first cycle edge", u + v)
        break
    ds.union(u, v)
assert len(bad) == 14 and weight(bad) == 93

# 2. LINK on the same root: CLRS assumes distinct roots
ds = DisjointSet("ab")
ds.union("a", "b")                         # b is the root, rank 1, height 1
ds.link(ds.find("a"), ds.find("b"))        # LINK(b, b)
print("LINK(b, b): b.p =", ds.parent["b"], " b.rank =", ds.rank["b"], "(height still 1)")

# 3. Linking without rank: always make the new singleton the parent
for n in (8, 32, 128):
    parent = list(range(n))
    for x in range(n - 1):
        parent[x] = x + 1                  # old root under new singleton
    x, depth = 0, 0
    while parent[x] != x:
        x, depth = parent[x], depth + 1
    print(n, "nodes: FIND-SET(0) follows", depth, "parent links")
    assert depth == n - 1

# 4. A Dijkstra-style key: key[u] + w instead of w
def wrong_prim(vertices, edges, root):
    adj = adjacency(vertices, edges)
    key = dict.fromkeys(vertices, inf)
    key[root] = 0
    parent, used = {}, set()
    while len(used) < len(vertices):
        u = min(set(vertices) - used, key=lambda v: key[v])
        used.add(u)
        for v, w in adj[u]:
            if v not in used and key[u] + w < key[v]:
                key[v] = key[u] + w        # wrong for MST
                parent[v] = (u, v, w)
    return list(parent.values())

def brute_mst(vertices, edges):            # exhaustive oracle
    best = inf
    for subset in combinations(edges, len(vertices) - 1):
        adj = adjacency(vertices, subset)
        seen, stack = {vertices[0]}, [vertices[0]]
        while stack:
            for v, w in adj[stack.pop()]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) == len(vertices):
            best = min(best, weight(subset))
    return best

small = [("a","b",2), ("a","c",3), ("b","c",2)]
print("Dijkstra-style:", weight(wrong_prim("abc", small, "a")),
      " minimum:", brute_mst("abc", small))
assert weight(wrong_prim("abc", small, "a")) == 5 and brute_mst("abc", small) == 4

# 5. Kruskal and Prim against the oracle on random connected graphs
random.seed(211)
for _ in range(200):
    n = random.randint(2, 6)
    vs = list(range(n))
    es = [(u, v, random.randint(-5, 9)) for u, v in combinations(vs, 2)
          if v == u + 1 or random.random() < .5]   # a path keeps it connected
    best = brute_mst(vs, es)
    assert weight(kruskal(vs, es)) == best == weight(prim(vs, es, 0))
print("200 random graphs: Kruskal = Prim = exhaustive minimum")
