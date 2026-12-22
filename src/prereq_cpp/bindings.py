edges = [(1, 4), (2, 6)]
for v, w in edges:
    w += 1
    print(f"{v}:{w}")
print(edges[0][1])
edges = [(v, w + 1) for v, w in edges]
for v, w in edges:
    print(f"{v}:{w}")
