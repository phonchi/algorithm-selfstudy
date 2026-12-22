edges = [("a", "b", 4), ("b", "c", 1), ("a", "c", 3)]
weights = [w for u, v, w in edges]
print(weights)
print(sum(w for u, v, w in edges))
print(min(weights), max(weights))
print(all(w > 0 for w in weights))
print(any(w > 3 for w in weights))
print(["heavy" if w > 2 else "light" for w in weights])
print(list(zip(weights, weights[1:])))
for i, (u, v, w) in enumerate(edges, start=1):
    print(f"{i}: {u}-{v} ({w})")
print({u + v: w for u, v, w in edges})
