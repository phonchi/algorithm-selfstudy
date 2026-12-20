from itertools import combinations

# Figure 21.1: 9 vertices, 14 weighted undirected edges
V = "abcdefghi"
E = [("a","b",4), ("a","h",8), ("b","c",8), ("b","h",11), ("c","d",7),
     ("c","f",4), ("c","i",2), ("d","e",9), ("d","f",14), ("e","f",10),
     ("f","g",2), ("g","h",1), ("g","i",6), ("h","i",7)]

def name(e):
    return e[0] + e[1]

# Figure 21.2: the cut (S, V - S) and the blue edge set A
S = set("abde")
A = {"ab", "ci", "cf", "gh", "fg"}
crossing = [e for e in E if (e[0] in S) != (e[1] in S)]
print("crossing:", " ".join(f"{name(e)}:{e[2]}" for e in crossing))
print("respects A:", not any(name(e) in A for e in crossing))
light = min(w for u, v, w in crossing)
print("light edge(s):", [name(e) for e in crossing if e[2] == light])

def connected(edges):
    adj = {v: [] for v in V}
    for u, v, w in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen, stack = {"a"}, ["a"]
    while stack:
        for v in adj[stack.pop()]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == len(V)

# every spanning tree: |V| - 1 edges that connect all vertices
trees = [T for T in combinations(E, len(V) - 1) if connected(T)]
best = min(sum(w for u, v, w in T) for T in trees)
msts = [T for T in trees if sum(w for u, v, w in T) == best]
print(len(trees), "spanning trees; minimum weight", best, "reached by", len(msts))
for T in msts:
    print("  ", " ".join(name(e) for e in T))

# Theorem 21.1: some MST contains A together with the light edge (c, d)
assert any(A | {"cd"} <= {name(e) for e in T} for T in msts)
# Cycle property: (d, f) is the strict maximum on the cycle d-e-f
assert not any("df" in {name(e) for e in T} for T in msts)
