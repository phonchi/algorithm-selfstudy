class DisjointSet:
    def __init__(self, elements):
        self.p, self.rank = {}, {}
        for x in elements:
            self.make_set(x)

    def make_set(self, x):
        self.p[x] = x                        # line 1
        self.rank[x] = 0                     # line 2

    def union(self, x, y):
        self.link(self.find_set(x), self.find_set(y))

    def link(self, x, y):                    # x and y are distinct roots
        if self.rank[x] > self.rank[y]:      # line 1
            self.p[y] = x                    # line 2
        else:
            self.p[x] = y                    # line 3
            if self.rank[x] == self.rank[y]: # line 4
                self.rank[y] += 1            # line 5

    def find_set(self, x):
        if x != self.p[x]:                   # not the root?
            self.p[x] = self.find_set(self.p[x])   # the root becomes the parent
        return self.p[x]                     # return the root

    def show(self):                          # x:parent/rank for every node
        return " ".join(f"{x}:{self.p[x]}/{self.rank[x]}" for x in sorted(self.p))

# Figure 19.4(a): the two trees, built directly from their parent pointers
def figure_19_4a():
    ds = DisjointSet("bcdefgh")
    ds.p.update(h="c", e="c", b="h", d="f", g="d")
    ds.rank.update(c=2, h=1, f=2, d=1)       # rank = height for these trees
    return ds

ds = figure_19_4a()
print("19.4(a)", ds.show())
ds.link("c", "f")                            # roots of e and g; equal ranks
print("19.4(b)", ds.show())
assert ds.p["c"] == "f" and ds.rank["f"] == 3 and ds.p["g"] == "d"
ds = figure_19_4a()
ds.union("e", "g")                           # FIND-SET(g) also compresses g
print("UNION  ", ds.show())
assert ds.p["c"] == "f" and ds.p["g"] == "f"

# Figure 19.5: the find path a -> b -> c -> d -> e -> f
ds = DisjointSet("abcdef")
for x, y in zip("abcde", "bcdef"):
    ds.p[x] = y
ds.rank.update(a=0, b=1, c=2, d=3, e=4, f=5)
ranks = dict(ds.rank)
print("19.5(a)", ds.show())
assert ds.find_set("a") == "f"
print("19.5(b)", ds.show())
assert all(ds.p[x] == "f" for x in "abcdef") and ds.rank == ranks

# Union by rank from singletons (ties: x.p = y, so y's rank grows)
ds = DisjointSet("abcd")
for x, y in ["ab", "cd", "ac"]:
    ds.union(x, y)
    print(f"UNION({x}, {y})", ds.show())
ds.find_set("a")
print("FIND-SET(a)", ds.show())
assert ds.p["a"] == "d" and ds.rank["b"] == 1 and ds.rank["d"] == 2

# The animation's first preset (10 elements, a 3-edge find path at the end)
ds = DisjointSet("abcdefghij")
for x, y in ["bh", "ec", "hc", "gd", "af", "df", "eg", "ia", "aj"]:
    ds.union(x, y)
print("before ", ds.show())
ds.find_set("b")
print("FIND-SET(b)", ds.show())
assert ds.p["b"] == ds.p["h"] == ds.p["c"] == "f" and ds.rank["f"] == 3
