class DisjointSet:
    def __init__(self, vertices):
        self.parent = {x: x for x in vertices}
        self.rank = dict.fromkeys(vertices, 0)

    def find(self, x):
        if x != self.parent[x]:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] > self.rank[y]:
            self.parent[y] = x
        else:
            self.parent[x] = y
            if self.rank[x] == self.rank[y]:
                self.rank[y] += 1

def kruskal(vertices, edges, trace=False):
    A = []                                            # line 1
    ds = DisjointSet(vertices)                        # lines 2-3
    for step, (u, v, w) in enumerate(sorted(edges, key=lambda e: e[2])):   # 4-6
        ru, rv = ds.find(u), ds.find(v)
        if ru != rv:                                  # line 7
            A.append((u, v, w))                       # line 8
            ds.union(u, v)                            # line 9
        if trace:
            verdict = "accept" if ru != rv else "reject"
            print(f"({'abcdefghijklmn'[step]}) {u}{v} {w:2}  find {ru} {rv}  {verdict}")
    return A                                          # line 10

def weight(tree):
    return sum(w for u, v, w in tree)

# Figure 21.1, edges listed alphabetically; Python's sort is stable,
# so equal weights keep this order, as in Figure 21.4
V = "abcdefghi"
E = [("a","b",4), ("a","h",8), ("b","c",8), ("b","h",11), ("c","d",7),
     ("c","f",4), ("c","i",2), ("d","e",9), ("d","f",14), ("e","f",10),
     ("f","g",2), ("g","h",1), ("g","i",6), ("h","i",7)]
A = kruskal(V, E, trace=True)
print("A:", " ".join(u + v for u, v, w in A), " weight", weight(A))
assert [u + v for u, v, w in A] == ["gh", "ci", "fg", "ab", "cf", "cd", "ah", "de"]
assert len(A) == len(V) - 1 and weight(A) == 37
