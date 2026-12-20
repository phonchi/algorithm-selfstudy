E = {('s', 'v1'): 16, ('s', 'v2'): 13, ('v2', 'v1'): 4,
     ('v1', 'v3'): 12, ('v3', 'v2'): 9, ('v2', 'v4'): 14,
     ('v4', 'v3'): 7, ('v3', 't'): 20, ('v4', 't'): 4}
# Figure 24.4(a) = Figure 24.1(b)
f = {('s', 'v1'): 11, ('s', 'v2'): 8, ('v2', 'v1'): 1,
     ('v1', 'v3'): 12, ('v3', 'v2'): 4, ('v2', 'v4'): 11,
     ('v4', 'v3'): 7, ('v3', 't'): 15, ('v4', 't'): 4}

def c_f(u, v):                                  # equation (24.2)
    if (u, v) in E:
        return E[u, v] - f[u, v]
    if (v, u) in E:
        return f[v, u]
    return 0

def residual_edges():                           # equation (24.3)
    out = []
    for (u, v) in E:
        for a, b in [(u, v), (v, u)]:
            if c_f(a, b) > 0:
                out.append((a, b, c_f(a, b)))
    return out

def show(title):
    Ef = residual_edges()
    print(title, len(Ef), 'residual edges (at most 2|E| =', 2 * len(E), ')')
    print('  ', ' '.join(f'{a}>{b}:{c}' for a, b, c in Ef))

show('Figure 24.4(b):')
# the blue augmenting path p = s -> v2 -> v3 -> t
p = ['s', 'v2', 'v3', 't']
pe = list(zip(p, p[1:]))
cfp = min(c_f(u, v) for u, v in pe)            # c_f(p)
print('c_f along p:', [c_f(u, v) for u, v in pe], '-> c_f(p) =', cfp)

def augment(path_edges, delta):                # f up-arrow f_p, (24.4)
    for u, v in path_edges:
        if (u, v) in E:
            f[u, v] += delta                   # more flow on (u, v)
        else:
            f[v, u] -= delta                   # cancel flow on (v, u)

value = lambda: (sum(x for (u, v), x in f.items() if u == 's')
                 - sum(x for (u, v), x in f.items() if v == 's'))
before = value()
augment(pe, cfp)
print('|f| =', before, '->', value(), '= |f| + |f_p|')
print('Figure 24.4(c): s>v2', f['s', 'v2'], ' v3>v2', f['v3', 'v2'],
      ' v3>t', f['v3', 't'])
show('Figure 24.4(d):')
