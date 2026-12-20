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

def bellman_ford(G, s):
    edges = [(u, v, w) for u in G for v, w in G[u].items()]
    d, pi = initialize(G, s)
    for _ in range(len(G) - 1):
        for u, v, w in edges:
            relax(u, v, w, d, pi)
    for u, v, w in edges:
        if relax(u, v, w, d, pi):     # also records the new v.pi = u
            return False, d, pi, v
    return True, d, pi, None

def extract_cycle(pi, v):
    for _ in pi:                      # |V| steps back: now surely on the cycle
        v = pi[v]
    cycle = [v]
    u = pi[v]
    while u != v:
        cycle.append(u)
        u = pi[u]
    return list(reversed(cycle + [v]))

C = graph("abc", [('a', 'b', 1), ('b', 'c', -3), ('c', 'a', 1)])
ok, d, pi, v = bellman_ford(C, "a")
cycle = extract_cycle(pi, v)
print(ok, cycle, sum(C[u][v] for u, v in zip(cycle, cycle[1:])))

# The negative-cycle preset of the animation: t -> x -> y -> t
N = graph("stxy", [('t', 'x', 3), ('x', 'y', -6), ('y', 't', 2),
                   ('s', 't', 4), ('s', 'y', 5)])
ok, d, pi, v = bellman_ford(N, "s")
cycle = extract_cycle(pi, v)
print(ok, cycle, sum(N[u][v] for u, v in zip(cycle, cycle[1:])))
assert not ok and sum(N[u][v] for u, v in zip(cycle, cycle[1:])) < 0
