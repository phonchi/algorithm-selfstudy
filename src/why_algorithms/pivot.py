from random import Random


def comparisons(A):
    """Comparisons made by quicksort with the last element as pivot."""
    A = A[:]
    count = 0
    stack = [(0, len(A) - 1)]
    while stack:
        p, r = stack.pop()
        if p >= r:
            continue
        x, i = A[r], p - 1
        for j in range(p, r):
            count += 1
            if A[j] <= x:
                i += 1
                A[i], A[j] = A[j], A[i]
        A[i + 1], A[r] = A[r], A[i + 1]
        stack += [(p, i), (i + 2, r)]
    assert A == sorted(A)
    return count


rng = Random(211)
for n in (500, 1000, 2000):
    runs = [comparisons(rng.sample(range(n), n)) for _ in range(20)]
    print(f"n={n}: random average {sum(runs) / len(runs):.0f}, sorted {comparisons(list(range(n)))}")
