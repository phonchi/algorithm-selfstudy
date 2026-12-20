from itertools import combinations

V = ['s', 'v1', 'v2', 'v3', 'v4', 't']
c = {('s', 'v1'): 16, ('s', 'v2'): 13, ('v2', 'v1'): 4,
     ('v1', 'v3'): 12, ('v3', 'v2'): 9, ('v2', 'v4'): 14,
     ('v4', 'v3'): 7, ('v3', 't'): 20, ('v4', 't'): 4}
f = {('s', 'v1'): 11, ('s', 'v2'): 8, ('v2', 'v1'): 1,      # Figure 24.1(b)
     ('v1', 'v3'): 12, ('v3', 'v2'): 4, ('v2', 'v4'): 11,
     ('v4', 'v3'): 7, ('v3', 't'): 15, ('v4', 't'): 4}

def net_flow(f, S):                              # equation (24.8)
    return (sum(x for (u, v), x in f.items() if u in S and v not in S)
            - sum(x for (u, v), x in f.items() if v in S and u not in S))

def capacity(S):                                 # equation (24.9)
    return sum(x for (u, v), x in c.items() if u in S and v not in S)

S = {'s', 'v1', 'v2'}                            # Figure 24.5
fwd = [f[e] for e in c if e[0] in S and e[1] not in S]
back = [f[e] for e in c if e[1] in S and e[0] not in S]
print('Figure 24.5: forward', fwd, 'backward', back)
print('f(S, T) =', net_flow(f, S), ' c(S, T) =', capacity(S))

# every cut (S, T): s in S, t in T, any subset of the middle vertices
cuts = [{'s', *sub} for k in range(5)
        for sub in combinations(['v1', 'v2', 'v3', 'v4'], k)]
print(len(cuts), 'cuts')
assert all(net_flow(f, S) == 19 for S in cuts)          # Lemma 24.4
assert all(net_flow(f, S) <= capacity(S) for S in cuts)  # Corollary 24.5
caps = sorted(capacity(S) for S in cuts)
print('cut capacities:', caps)
best = [sorted(S) for S in cuts if capacity(S) == caps[0]]
print('minimum cut:', best, 'capacity', caps[0])

# the flow of Figure 24.4(c) has value 23 = the minimum cut capacity,
# so by Corollary 24.5 both the flow and the cut are optimal
g = dict(f)
g['s', 'v2'], g['v3', 'v2'], g['v3', 't'] = 12, 0, 19
print('|g| =', net_flow(g, {'s'}), '= min c(S, T) =', caps[0])
assert all(net_flow(g, S) == 23 for S in cuts)
