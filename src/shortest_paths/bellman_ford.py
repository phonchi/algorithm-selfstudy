from math import inf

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

def bellman_ford(G, s, edges=None):
    if edges is None:
        edges = [(u, v, w) for u in G for v, w in G[u].items()]
    d, pi = initialize(G, s)                   # line 1
    history = [(d.copy(), pi.copy())]
    for _ in range(len(G) - 1):                # line 2: |V| - 1 passes
        for u, v, w in edges:                  # lines 3-4
            relax(u, v, w, d, pi)
        history.append((d.copy(), pi.copy()))
    for u, v, w in edges:                      # lines 5-7
        if relax(u, v, w, d, pi):              # v.d > u.d + w(u, v)
            return False, d, pi, history, v
    return True, d, pi, history, None          # line 8

# Figure 22.4, edges in the order of the caption
B = [('t', 'x', 5), ('t', 'y', 8), ('t', 'z', -4), ('x', 't', -2),
     ('y', 'x', -3), ('y', 'z', 9), ('z', 'x', 7), ('z', 's', 2),
     ('s', 't', 6), ('s', 'y', 7)]
G = graph("stxyz", B)
ok, d, pi, history, witness = bellman_ford(G, "s", B)
for i, (dd, pp) in enumerate(history):
    print(f"pass {i}" if i else "init  ", " d:", *[dd[v] for v in G],
          " pi:", *[pp[v] or "NIL" for v in G])
print("returned", ok)
assert ok and list(d.values()) == [0, 2, 4, 7, -2]
assert pi == dict(s=None, t="x", x="y", y="s", z="t")

# A reachable negative-weight cycle a -> b -> c -> a (1 - 3 + 1 = -1)
C = graph("abc", [('a', 'b', 1), ('b', 'c', -3), ('c', 'a', 1)])
ok, d, pi, _, v = bellman_ford(C, "a")
print("Success:", ok, " still relaxable at", v)
assert not ok

# The same cycle, unreachable from a new source s: BELLMAN-FORD returns TRUE
U = graph("sabc", [('a', 'b', 1), ('b', 'c', -3), ('c', 'a', 1)])
ok, d, _, _, _ = bellman_ford(U, "s")
print("Unreachable cycle:", ok, d)
assert ok and d["a"] == inf
