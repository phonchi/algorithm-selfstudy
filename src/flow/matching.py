from collections import deque
from itertools import combinations
from random import Random

def c_f(C, f, u, v):                       # residual capacity (24.2)
    if (u, v) in C:
        return C[u, v] - f[u, v]
    if (v, u) in C:
        return f[v, u]
    return 0

def bfs_path(V, C, f, s, t):
    parent, Q = {s: None}, deque([s])
    while Q and t not in parent:
        u = Q.popleft()
        for v in V:                        # heads scanned in the order of V
            if c_f(C, f, u, v) > 0 and v not in parent:
                parent[v] = u
                Q.append(v)
    if t not in parent:
        return None
    p = [t]
    while p[-1] != s:
        p.append(parent[p[-1]])
    return p[::-1]

def augment(C, f, p):                      # lines 4-8 of FORD-FULKERSON
    pe = list(zip(p, p[1:]))
    cfp = min(c_f(C, f, u, v) for u, v in pe)
    for u, v in pe:
        if (u, v) in C:
            f[u, v] += cfp
        else:
            f[v, u] -= cfp
    return cfp

def flow_network(L, R, E):                 # G' of Section 24.3
    V = ['s'] + L + R + ['t']
    C = {('s', u): 1 for u in L}
    C.update({(u, v): 1 for u, v in E})    # directed from L to R
    C.update({(v, 't'): 1 for v in R})
    return V, C

def matching(L, R, E, start=(), log=None):
    V, C = flow_network(L, R, E)
    f = {e: 0 for e in C}
    for p in start:                        # optional: given first paths
        augment(C, f, p)
    while (p := bfs_path(V, C, f, 's', 't')) is not None:
        augment(C, f, p)
        if log:
            M = [(u, v) for u, v in E if f[u, v] == 1]
            log(' '.join(p), '-> |M| =', len(M))
    M = [(u, v) for u, v in E if f[u, v] == 1]   # Lemma 24.9
    assert len({u for u, v in M}) == len(M) == len({v for u, v in M})
    assert len(M) == sum(f['s', u] for u in L)    # |M| = |f|
    return M

# Figure 24.8: vertices named l1..l5, r1..r4 from top to bottom
L = ['l1', 'l2', 'l3', 'l4', 'l5']
R = ['r1', 'r2', 'r3', 'r4']
E = [('l1', 'r1'), ('l2', 'r1'), ('l2', 'r3'), ('l3', 'r2'),
     ('l3', 'r3'), ('l3', 'r4'), ('l4', 'r3'), ('l5', 'r3')]
V, C = flow_network(L, R, E)
print('|V\'| =', len(V), ' |E\'| =', len(C), '= |E| + |V| =', len(E), '+', len(L) + len(R))

print('from f = 0:')
M = matching(L, R, E, log=print)
print('M =', M)
print('from Figure 24.8(a), M = {(l1, r1), (l3, r3)}:')
M = matching(L, R, E, start=[['s', 'l1', 'r1', 't'], ['s', 'l3', 'r3', 't']],
             log=print)
print('M =', M)

def brute_matching(E):                     # try every subset, largest first
    for k in range(len(E), -1, -1):
        for subset in combinations(E, k):
            if (len({u for u, v in subset}) == k and
                    len({v for u, v in subset}) == k):
                return k

print('brute force:', brute_matching(E))
assert brute_matching(E) == len(M) == 3

rng = Random(211)
for _ in range(100):
    L2 = ['l%d' % i for i in range(1, rng.randrange(2, 6))]
    R2 = ['r%d' % i for i in range(1, rng.randrange(2, 6))]
    E2 = [(u, v) for u in L2 for v in R2 if rng.random() < .5]
    assert len(matching(L2, R2, E2)) == brute_matching(E2)
print('100 random bipartite graphs: |M| = brute force')
