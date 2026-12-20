from collections import deque

def c_f(C, f, u, v):                       # residual capacity (24.2)
    if (u, v) in C:
        return C[u, v] - f[u, v]
    if (v, u) in C:
        return f[v, u]
    return 0

def neighbors(V, C, f, u):                 # residual edges leaving u
    return [v for v in V if c_f(C, f, u, v) > 0]

def bfs_path(V, C, f, s, t):               # Edmonds-Karp: fewest edges
    parent, Q = {s: None}, deque([s])
    while Q and t not in parent:
        u = Q.popleft()
        for v in neighbors(V, C, f, u):    # scanned in the order of V
            if v not in parent:
                parent[v] = u
                Q.append(v)
    if t not in parent:
        return None
    p = [t]
    while p[-1] != s:
        p.append(parent[p[-1]])
    return p[::-1]

def ford_fulkerson(V, C, s, t, find_path=bfs_path, log=print):
    f = {e: 0 for e in C}                              # lines 1-2
    while (p := find_path(V, C, f, s, t)) is not None:   # line 3
        pe = list(zip(p, p[1:]))
        cfp = min(c_f(C, f, u, v) for u, v in pe)      # line 4
        cancelled = []
        for u, v in pe:                                # line 5
            if (u, v) in C:                            # line 6
                f[u, v] += cfp                         # line 7
            else:
                f[v, u] -= cfp                         # line 8
                cancelled.append(v + '>' + u)
        if log:
            log(' '.join(p) + f'  c_f(p) = {cfp}  |f| = {value(f, s)}'
                + ('  cancel ' + ', '.join(cancelled) if cancelled else ''))
    return f                                           # line 9

def value(f, s):
    return (sum(x for (u, v), x in f.items() if u == s)
            - sum(x for (u, v), x in f.items() if v == s))

V = ['s', 'v1', 'v2', 'v3', 'v4', 't']
C = {('s', 'v1'): 16, ('s', 'v2'): 13, ('v2', 'v1'): 4,
     ('v1', 'v3'): 12, ('v3', 'v2'): 9, ('v2', 'v4'): 14,
     ('v4', 'v3'): 7, ('v3', 't'): 20, ('v4', 't'): 4}

# Figure 24.6: the book's five augmenting paths, in this order
book = [['s', 'v1', 'v3', 'v2', 'v4', 't'], ['s', 'v2', 'v1', 'v3', 't'],
        ['s', 'v1', 'v2', 'v3', 't'], ['s', 'v2', 'v4', 'v3', 't'],
        ['s', 'v1', 'v3', 't']]

def book_paths(V, C, f, s, t):
    if book_paths.k < len(book):
        p = book[book_paths.k]
        assert all(c_f(C, f, u, v) > 0 for u, v in zip(p, p[1:]))
        book_paths.k += 1
        return p
    return bfs_path(V, C, f, s, t)       # finally: is there any path?
book_paths.k = 0

print('Figure 24.6')
f = ford_fulkerson(V, C, 's', 't', book_paths)
print('  ', ' '.join(f'{u}>{v}:{f[u, v]}/{C[u, v]}' for u, v in C))
assert value(f, 's') == 23

print('Edmonds-Karp')
g = ford_fulkerson(V, C, 's', 't')
assert value(g, 's') == 23

def reachable(V, C, f, s):              # S in the proof of Theorem 24.6
    seen, Q = [s], deque([s])
    while Q:
        u = Q.popleft()
        for v in neighbors(V, C, f, u):
            if v not in seen:
                seen.append(v)
                Q.append(v)
    return seen

for name, h in [('book', f), ('Edmonds-Karp', g)]:
    S = reachable(V, C, h, 's')
    cross = [(u, v) for u, v in C if u in S and v not in S]
    back = [(u, v) for u, v in C if v in S and u not in S]
    print(name, 'S =', S, 'c(S, T) =',
          ' + '.join(str(C[e]) for e in cross), '=',
          sum(C[e] for e in cross), '; T->S flow', [h[e] for e in back])
    assert all(h[e] == C[e] for e in cross) and all(h[e] == 0 for e in back)

# Figure 24.7 with capacity 1000 instead of 1,000,000 on the outer edges
H = {('s', 'u'): 1000, ('s', 'v'): 1000, ('u', 'v'): 1,
     ('u', 't'): 1000, ('v', 't'): 1000}
VH = ['s', 'u', 'v', 't']

def zigzag(V, C, f, s, t):
    """DFS that tries t last and, at s, the larger residual edge first:
    it alternates s u v t and s v u t."""
    def visit(u, seen):
        if u == t:
            return [t]
        order = sorted(neighbors(V, C, f, u), key=lambda v: (
            v == t, -c_f(C, f, u, v) if u == s else 0))
        for v in order:
            if v not in seen:
                rest = visit(v, seen | {v})
                if rest:
                    return [u] + rest
        return None
    return visit(s, {s})

for rule in [zigzag, bfs_path]:
    count = []
    h = ford_fulkerson(VH, H, 's', 't', rule, log=lambda *a: count.append(a))
    print(rule.__name__, 'value', value(h, 's'), 'augmentations', len(count),
          'first two:', count[0][0].split('  ')[0], '|',
          count[1][0].split('  ')[0])
