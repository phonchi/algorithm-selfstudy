# Figure 20.1(a): undirected, so each edge is stored twice.
edges = [(1, 2), (1, 5), (2, 5), (2, 3), (2, 4), (3, 4), (4, 5)]
adj = {u: [] for u in range(1, 6)}
for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)
print(adj)
print(sum(len(adj[u]) for u in adj), "==", 2 * len(edges))

n = len(adj)
A = [[0] * (n + 1) for _ in range(n + 1)]   # row/column 0 unused
for u in adj:
    for v in adj[u]:
        A[u][v] = 1
for u in range(1, n + 1):
    print(u, A[u][1:])
assert all(A[i][j] == A[j][i] for i in adj for j in adj)  # A = A^T

# Deliberate error: [[0] * m] * m repeats ONE row object m times.
B = [[0] * (n + 1)] * (n + 1)
for u in adj:
    for v in adj[u]:
        B[u][v] = 1
print(B[1][1:], B[3][1:])        # every row is the same list
assert B[1] is B[3] and B[1][1:] != A[1][1:]

# Figure 20.2(a): out-degrees, in-degrees and the transpose
G = {1: [2, 4], 2: [5], 3: [6, 5], 4: [2], 5: [4], 6: [6]}
out_deg = {u: len(G[u]) for u in G}
in_deg = {u: 0 for u in G}
GT = {u: [] for u in G}          # transpose G^T: every edge reversed
for u in G:                      # one pass: Theta(V + E)
    for v in G[u]:
        in_deg[v] += 1
        GT[v].append(u)
print("out", out_deg)
print("in ", in_deg)
print("GT ", GT)
