edges = [("c", "d", 2), ("b", "c", 1), ("a", "b", 2)]
print(sorted(edges))
print(sorted(edges, key=lambda e: e[2]))
print(sorted(edges, key=lambda e: (e[2], e[0])))
print(edges)
