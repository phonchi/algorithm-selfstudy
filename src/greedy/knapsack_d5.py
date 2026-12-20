def fractional_knapsack(items, W):
    value = 0
    for w, v in sorted(items, key=lambda x: -x[1]/x[0]):
        take = min(W, w)
        value += take*v/w
        W -= take
    return value

items = [(10, 60), (20, 100), (30, 120)]
assert fractional_knapsack(items, 50) == 240
print(fractional_knapsack(items, 50))

# Deliberate error: density greedy for indivisible items.
W, wrong = 50, 0
for w, v in sorted(items, key=lambda x: -x[1]/x[0]):
    if w <= W:
        W -= w
        wrong += v
d = [[0]*51 for _ in range(len(items)+1)]  # week-5 table DP
for i, (w, v) in enumerate(items, 1):
    for c in range(51):
        d[i][c] = d[i-1][c]
        if w <= c:
            d[i][c] = max(d[i][c], v + d[i-1][c-w])
best = d[-1][50]
print(wrong, best)
assert wrong == 160 and best == 220
