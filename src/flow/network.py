def network(vertices, edges):
    C = {u: {} for u in vertices}
    for u, v, capacity in edges:
        C[u][v] = capacity
    return C

# Figure 24.1(a): the Lucky Puck network
V = ['s', 'v1', 'v2', 'v3', 'v4', 't']
edges = [('s', 'v1', 16), ('s', 'v2', 13), ('v2', 'v1', 4),
         ('v1', 'v3', 12), ('v3', 'v2', 9), ('v2', 'v4', 14),
         ('v4', 'v3', 7), ('v3', 't', 20), ('v4', 't', 4)]
C = network(V, edges)
print(C['v2'])
# CLRS assumptions: no self-loops, no antiparallel edges
assert all(u not in C[v] for u in C for v in C[u])
assert len(edges) >= len(V) - 1

def check_flow(C, F, s, t):
    balance = dict.fromkeys(C, 0)
    for u in F:
        for v, f in F[u].items():
            if not 0 <= f <= C[u].get(v, 0):       # capacity constraint
                return False
            balance[u] -= f
            balance[v] += f
    return all(balance[u] == 0 for u in C          # flow conservation
               if u not in (s, t))

def value(F, s):                                   # equation (24.1)
    return sum(F[s].values()) - sum(
        row.get(s, 0) for row in F.values())

# Figure 24.1(b): every edge labelled f(u, v)/c(u, v)
amounts = [11, 8, 1, 12, 4, 11, 7, 15, 4]
F = network(V, [(u, v, f) for (u, v, c), f in zip(edges, amounts)])
assert check_flow(C, F, 's', 't')
print('Feasible flow, value:', value(F, 's'))
assert value(F, 's') == 19

for u in ['v1', 'v2', 'v3', 'v4']:                 # flow in = flow out
    into = [F[x][u] for x in F if u in F[x]]
    out = list(F[u].values())
    print(u, 'in', '+'.join(map(str, into)), '=', sum(into),
          '| out', '+'.join(map(str, out)), '=', sum(out))

F['v2']['v4'] += 1          # 12/14: v2 now sends out 13 but receives 12
print('after f(v2, v4) += 1:', check_flow(C, F, 's', 't'))
F['v2']['v4'] -= 1
F['v4']['t'] += 1           # 5/4 breaks the capacity constraint
print('after f(v4, t) += 1:', check_flow(C, F, 's', 't'))
F['v4']['t'] -= 1
