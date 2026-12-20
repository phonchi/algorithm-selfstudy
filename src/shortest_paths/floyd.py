from math import inf

# Figure 23.1 = the graph of Figure 23.4, as the matrix W of (23.1)
W = [[0, 3, 8, inf, -4],
     [inf, 0, inf, 1, 7],
     [inf, 4, 0, inf, inf],
     [2, inf, -5, 0, inf],
     [inf, inf, inf, 6, 0]]

def initial_pi(W):                      # (23.7); book vertex numbers 1..n
    n = len(W)
    return [[i + 1 if i != j and W[i][j] != inf else None
             for j in range(n)] for i in range(n)]

def floyd_warshall(W):
    n = len(W)
    D = [row[:] for row in W]           # D^(0) = W
    P = initial_pi(W)
    history = [(D, P)]
    for k in range(n):                  # book's k = this k + 1
        new = [row[:] for row in D]     # a new n x n matrix D^(k)
        pred = [row[:] for row in P]
        for i in range(n):
            for j in range(n):
                candidate = D[i][k] + D[k][j]
                if candidate < D[i][j]:          # strict: (23.8)
                    new[i][j] = candidate
                    pred[i][j] = P[k][j]
        D, P = new, pred
        history.append((D, P))
    return D, P, history

D, P, stages = floyd_warshall(W)

def show_stage(k):
    Dk, Pk = stages[k]
    print("D^" + str(k) + "                  Pi^" + str(k))
    for row, pred in zip(Dk, Pk):
        left = " ".join(f"{v:>3}" for v in row)
        right = " ".join(f"{v or 'NIL':>3}" for v in pred)
        print(left, "   ", right)

for k in range(6):
    show_stage(k)
assert D == [[0, 1, -3, 2, -4], [3, 0, -4, 1, -1],
             [7, 4, 0, 5, 3], [2, -1, -5, 0, -2], [8, 5, 1, 6, 0]]
assert P == [[None, 3, 4, 5, 1], [4, None, 4, 2, 1],
             [4, 3, None, 2, 1], [4, 3, 4, None, 1],
             [4, 3, 4, 5, None]]
print("Figure 23.4: both final matrices verified")

def print_all_pairs_shortest_path(P, i, j):   # P holds book numbers
    if i == j:
        print(i, end=" ")
    elif P[i - 1][j - 1] is None:
        print("no path from", i, "to", j, "exists", end=" ")
    else:
        print_all_pairs_shortest_path(P, i, P[i - 1][j - 1])
        print(j, end=" ")

print_all_pairs_shortest_path(P, 1, 3); print("  weight", D[0][2])
print_all_pairs_shortest_path(P, 5, 2); print("  weight", D[4][1])

# A negative-weight cycle 2 -> 3 -> 1 -> 2 (-3 + 1 + 1 = -1): negative diagonal
N = [[0, 1, inf], [inf, 0, -3], [1, inf, 0]]
ND, _, _ = floyd_warshall(N)
print("Diagonal:", [ND[i][i] for i in range(3)])
assert any(ND[i][i] < 0 for i in range(3))

def floyd_in_place(W):                  # Exercise 23.2-4: Theta(n^2) space
    D = [row[:] for row in W]
    n = len(D)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])
    return D

assert floyd_in_place(W) == D
print("in-place version gives the same D")

def transitive_closure(W):              # TRANSITIVE-CLOSURE, (23.9)
    n = len(W)
    T = [[i == j or W[i][j] != inf for j in range(n)]
         for i in range(n)]
    for k in range(n):
        T = [[T[i][j] or (T[i][k] and T[k][j])
              for j in range(n)] for i in range(n)]
    return T

assert all(all(row) for row in transitive_closure(W))
print("Every vertex in Figure 23.1 reaches every other.")
