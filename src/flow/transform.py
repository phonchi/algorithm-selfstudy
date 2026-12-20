from collections import deque

INF = float('inf')

def max_flow(edges, s, t):
    """Edmonds-Karp on a list of (u, v, c); returns |f|.
    R[u][v] starts at c(u, v); pushing on (u, v) adds to R[v][u]."""
    R = {}
    for u, v, c in edges:
        R.setdefault(u, {}).setdefault(v, 0)
        R.setdefault(v, {}).setdefault(u, 0)
        R[u][v] += c
    total = 0
    while True:
        parent, Q = {s: None}, deque([s])
        while Q and t not in parent:
            u = Q.popleft()
            for v, c in R[u].items():
                if c > 0 and v not in parent:
                    parent[v] = u
                    Q.append(v)
        if t not in parent:
            return total
        path, v = [], t
        while v != s:
            path.append((parent[v], v))
            v = parent[v]
        delta = min(R[u][v] for u, v in path)
        for u, v in path:
            R[u][v] -= delta
            R[v][u] += delta
        total += delta

base = [('s', 'v1', 16), ('s', 'v2', 13), ('v2', 'v1', 4),
        ('v1', 'v3', 12), ('v3', 'v2', 9), ('v2', 'v4', 14),
        ('v4', 'v3', 7), ('v3', 't', 20), ('v4', 't', 4)]

# Figure 24.2(a): Edmonton -> Calgary adds (v1, v2) of capacity 10,
# antiparallel to (v2, v1).
anti = base + [('v1', 'v2', 10)]
# Figure 24.2(b): split (v1, v2) with a new vertex v', both halves 10.
split = base + [('v1', "v'", 10), ("v'", 'v2', 10)]
heads = {}
for u, v, c in split:
    assert (v, u) not in heads, 'antiparallel pair left'
    heads[u, v] = c
print('Figure 24.1(a):', max_flow(base, 's', 't'))
print('Figure 24.2(a):', max_flow(anti, 's', 't'))
print('Figure 24.2(b):', max_flow(split, 's', 't'))
assert max_flow(anti, 's', 't') == max_flow(split, 's', 't')

# Figure 24.3(a): sources s1, s2, s3; sinks t1, t2;
# the unlabelled middle vertices are called a, b, c (top to bottom).
multi = [('s1', 'a', 10), ('s2', 'a', 12), ('s2', 'b', 5),
         ('s3', 'b', 8), ('s3', 'c', 14), ('a', 't1', 3),
         ('b', 't1', 15), ('b', 't2', 6), ('c', 't2', 20)]
# Figure 24.3(b): supersource s and supersink t, capacity infinity
star = (multi + [('s', x, INF) for x in ['s1', 's2', 's3']]
        + [(x, 't', INF) for x in ['t1', 't2']])
print('Figure 24.3(b):', max_flow(star, 's', 't'))
# a finite bound works too: the total capacity leaving the sources
cap_out = sum(c for u, v, c in multi if u in ('s1', 's2', 's3'))
finite = (multi + [('s', x, cap_out) for x in ['s1', 's2', 's3']]
          + [(x, 't', cap_out) for x in ['t1', 't2']])
print('with', cap_out, 'instead of infinity:', max_flow(finite, 's', 't'))
