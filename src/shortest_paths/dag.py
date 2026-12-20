from math import inf
from collections import deque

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

def topological_sort(adj, order=None):        # DFS, as in Section 20.4
    seen, L = set(), deque()

    def visit(u):
        seen.add(u)
        for v in adj[u]:
            if v not in seen:
                visit(v)
        L.appendleft(u)                        # u finished: insert at front

    for u in order or adj:
        if u not in seen:
            visit(u)
    return list(L)

def dag_shortest_paths(G, s, trace=False):
    order = topological_sort(G)                # line 1
    d, pi = initialize(G, s)                   # line 2
    for u in order:                            # line 3
        for v, w in G[u].items():              # line 4
            relax(u, v, w, d, pi)              # line 5
        if trace:
            print("after", u, ":", *[d[x] for x in G])
    return d, pi

# Figure 22.5
E = [('r', 's', 5), ('r', 't', 3), ('s', 't', 2), ('s', 'x', 6),
     ('t', 'x', 7), ('t', 'y', 4), ('t', 'z', 2), ('x', 'y', -1),
     ('x', 'z', 1), ('y', 'z', -2)]
G = graph("rstxyz", E)
print(topological_sort(G))
d, pi = dag_shortest_paths(G, "s", trace=True)
print(d)
print(pi)
assert list(d.values()) == [inf, 0, 2, 6, 5, 3]
assert pi == dict(r=None, s=None, t="s", x="s", y="x", z="y")
