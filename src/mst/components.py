class DisjointSet:
    def __init__(self, vertices):            # MAKE-SET for every x
        self.parent = {x: x for x in vertices}
        self.rank = dict.fromkeys(vertices, 0)

    def find(self, x):                       # FIND-SET with path compression
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):                   # LINK(FIND-SET(x), FIND-SET(y))
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] > self.rank[y]:
            self.parent[y] = x
        else:
            self.parent[x] = y
            if self.rank[x] == self.rank[y]:
                self.rank[y] += 1

def sets(ds, vertices):
    groups = {}
    for v in vertices:
        groups.setdefault(ds.find(v), []).append(v)
    return " ".join("{" + ",".join(g) + "}" for g in groups.values())

def connected_components(vertices, edges, trace=False):
    ds = DisjointSet(vertices)               # lines 1-2
    if trace:
        print("initial ", sets(ds, vertices))
    for u, v in edges:                       # line 3
        if ds.find(u) != ds.find(v):         # line 4
            ds.union(u, v)                   # line 5
        if trace:
            print(f"({u}, {v})  ", sets(ds, vertices))
    return ds

def same_component(ds, u, v):
    if ds.find(u) == ds.find(v):
        return True
    else:
        return False

# Figure 19.1: edges in the order of the table in Figure 19.1(b)
V = "abcdefghij"
E = ["bd", "ef", "ac", "hi", "ab", "fg", "bc"]
ds = connected_components(V, E, trace=True)
print(same_component(ds, "a", "d"), same_component(ds, "d", "e"))
assert sets(ds, V) == "{a,b,c,d} {e,f,g} {h,i} {j}"
