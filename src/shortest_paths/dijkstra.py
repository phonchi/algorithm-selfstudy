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

def dijkstra(G, s, trace=False):
    d, pi = initialize(G, s)
    heap = [(0, s)]                    # only s: others enter when reached
    order, settled = [], set()         # settled plays the role of S
    while heap:
        key, u = heappop(heap)         # EXTRACT-MIN
        if key != d[u]:                # stale pair: u was improved later
            continue
        settled.add(u)
        order.append(u)
        for v, w in G[u].items():
            if v not in settled and relax(u, v, w, d, pi):
                heappush(heap, (d[v], v))   # instead of DECREASE-KEY
        if trace:
            print("extract", u, ":", *[d[x] for x in G], " heap:", sorted(heap))
    return d, pi, order

# Figure 22.6
E = [('s', 't', 10), ('s', 'y', 5), ('t', 'x', 1), ('t', 'y', 2),
     ('y', 't', 3), ('y', 'x', 9), ('y', 'z', 2), ('z', 's', 7),
     ('z', 'x', 6), ('x', 'z', 4)]
G = graph("stxyz", E)
d, pi, order = dijkstra(G, "s", trace=True)
print(order)
print(d)
print(pi)
assert order == list("syztx")
assert list(d.values()) == [0, 8, 9, 5, 7]
assert pi == dict(s=None, t="y", x="t", y="s", z="y")
