# Section 34.2: polynomial-time verifiers A(x, y) and brute-force search.
from itertools import combinations, permutations

def edge(u, v):
    return tuple(sorted((u, v)))

def ham_verify(n, E, tour):           # HAM-CYCLE: y = vertices in cyclic order
    return (n >= 3 and len(tour) == n
            and set(tour) == set(range(n))
            and all(edge(u, v) in E for u, v in
                    zip(tour, tour[1:] + tour[:1])))   # last -> first too

def clique_verify(n, E, k, C):        # CLIQUE: y = a set of k vertices
    S = set(C)
    return (len(S) == k and S <= set(range(n))
            and all(edge(u, v) in E for u, v in combinations(S, 2)))

def cover_verify(n, E, k, C):         # VERTEX-COVER: y = a set of k vertices
    S = set(C)
    return (len(S) == k and S <= set(range(n))
            and all(u in S or v in S for u, v in E))

def subset_verify(A, t, I):           # SUBSET-SUM: y = distinct indices
    S = set(I)
    return (len(S) == len(I) and S <= set(range(len(A)))
            and sum(A[i] for i in S) == t)

square = {(0, 1), (1, 2), (2, 3), (0, 3)}
print(ham_verify(4, square, [0, 1, 2, 3]), ham_verify(4, square, [0, 2, 1, 3]))
path = {(0, 1), (1, 2), (2, 3)}           # a hamiltonian path is not enough
print(ham_verify(4, path, [0, 1, 2, 3]))
print(clique_verify(4, square, 2, [0, 1]), clique_verify(4, square, 3, [0, 1, 2]))
print(cover_verify(4, square, 2, [0, 2]), cover_verify(4, square, 2, [0, 1]))
print(subset_verify([1, 2, 7, 14], 9, [1, 2]), subset_verify([1, 2, 7, 14], 9, [1, 1]))

# Verifying one certificate is cheap; searching all of them is not.
def count_ham_search(n, E):           # certificates tried until rejected
    tried = 0
    for P in permutations(range(1, n)):
        tried += 1
        if ham_verify(n, E, [0, *P]):
            return tried, True
    return tried, False

def count_subset_search(A, t):
    tried = 0
    for k in range(len(A) + 1):
        for I in combinations(range(len(A)), k):
            tried += 1
            if subset_verify(A, t, I):
                return tried, True
    return tried, False

print("n  HAM-CYCLE certificates tried on a path graph")
for n in [5, 7, 9]:
    E = {edge(i, i + 1) for i in range(n - 1)}
    print(n, *count_ham_search(n, E))
print("n  SUBSET-SUM subsets tried for A = [2]*n, t = 1")
for n in [8, 12, 16]:
    print(n, *count_subset_search([2] * n, 1))
