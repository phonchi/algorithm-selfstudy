G = ["s", "a"]
print(dict.fromkeys(G, float("inf")))
print(dict.fromkeys(G))
shared = dict.fromkeys(G, [])
shared["s"].append("a")
print(shared)
separate = {v: [] for v in G}
separate["s"].append("a")
print(separate)
