from collections import deque
from fractions import Fraction

def search(V, C, f, s, t, reverse, first=None):
    """BFS for a path; reverse=False never uses residual reverse edges.
    `first` forces the first path (a poor early choice)."""
    if first and all(f[e] == 0 for e in C):
        return first
    def c_f(u, v):
        if (u, v) in C:
            return C[u, v] - f[u, v]
        return f.get((v, u), 0) if reverse else 0
    parent, Q = {s: None}, deque([s])
    while Q:
        u = Q.popleft()
        for v in V:
            if v not in parent and c_f(u, v) > 0:
                parent[v] = u
                Q.append(v)
    if t not in parent:
        return None
    p = [t]
    while p[-1] != s:
        p.append(parent[p[-1]])
    return p[::-1]

def run(V, C, s, t, reverse, first=None):
    f = {e: 0 for e in C}
    while (p := search(V, C, f, s, t, reverse, first)) is not None:
        pe = list(zip(p, p[1:]))
        d = min(C[u, v] - f[u, v] if (u, v) in C else f[v, u] for u, v in pe)
        for u, v in pe:
            if (u, v) in C:
                f[u, v] += d
            else:
                f[v, u] -= d
    return sum(x for (u, v), x in f.items() if u == s)

# 1. No reverse edges: one bad first path blocks everything
V = ['s', 'u', 'v', 't']
D = {('s', 'u'): 1, ('s', 'v'): 1, ('u', 'v'): 1, ('u', 't'): 1, ('v', 't'): 1}
bad = ['s', 'u', 'v', 't']
print('diamond, first path s u v t:',
      'without reverse edges', run(V, D, 's', 't', False, bad),
      '| with reverse edges', run(V, D, 's', 't', True, bad))

V6 = ['s', 'v1', 'v2', 'v3', 'v4', 't']
C = {('s', 'v1'): 16, ('s', 'v2'): 13, ('v2', 'v1'): 4,
     ('v1', 'v3'): 12, ('v3', 'v2'): 9, ('v2', 'v4'): 14,
     ('v4', 'v3'): 7, ('v3', 't'): 20, ('v4', 't'): 4}
bad = ['s', 'v1', 'v3', 'v2', 'v4', 't']      # Figure 24.6(a)
print('Figure 24.6, first path (a):',
      'without reverse edges', run(V6, C, 's', 't', False, bad),
      '| with reverse edges', run(V6, C, 's', 't', True, bad))

# 2. Cut capacity counts only edges from S to T (Figure 24.5)
f = {('s', 'v1'): 11, ('s', 'v2'): 8, ('v2', 'v1'): 1,
     ('v1', 'v3'): 12, ('v3', 'v2'): 4, ('v2', 'v4'): 11,
     ('v4', 'v3'): 7, ('v3', 't'): 15, ('v4', 't'): 4}
S = {'s', 'v1', 'v2'}
out = [e for e in C if e[0] in S and e[1] not in S]
back = [e for e in C if e[1] in S and e[0] not in S]
print('c(S, T) =', sum(C[e] for e in out),
      '| minus back capacity:', sum(C[e] for e in out) - sum(C[e] for e in back),
      '| both directions:', sum(C[e] for e in out + back),
      '| |f| =', sum(f[e] for e in out) - sum(f[e] for e in back))

# 3. A maximum flow that is not integer-valued (L = {1, 2}, R = {x, y})
half = Fraction(1, 2)
g = {('s', 1): 1, ('s', 2): 1, ('x', 't'): 1, ('y', 't'): 1}
g.update({(u, v): half for u in (1, 2) for v in 'xy'})
for w in (1, 2, 'x', 'y'):                          # conservation
    assert sum(x for (a, b), x in g.items() if b == w) == \
           sum(x for (a, b), x in g.items() if a == w)
pos = [(u, v) for u in (1, 2) for v in 'xy' if g[u, v] > 0]
print('fractional |f| =', g['s', 1] + g['s', 2], '; positive L-R edges', pos,
      '; vertex 1 is used', sum(1 for u, v in pos if u == 1), 'times')
