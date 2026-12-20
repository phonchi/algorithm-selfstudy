from math import log2

class Node:
    def __init__(self, member):
        self.member, self.next, self.set = member, None, None

class ListSets:
    def __init__(self, weighted):
        self.weighted = weighted
        self.node = {}
        self.updates = 0                 # pointers back to a set object rewritten

    def make_set(self, x):               # O(1): a one-object list
        n = Node(x)
        n.set = {"head": n, "tail": n, "size": 1}
        self.node[x] = n

    def find_set(self, x):               # O(1): follow the set pointer to the head
        return self.node[x].set["head"].member

    def union(self, x, y):               # append y's list onto x's list
        Sx, Sy = self.node[x].set, self.node[y].set
        if self.weighted and Sx["size"] < Sy["size"]:
            Sx, Sy = Sy, Sx              # weighted union: shorter onto longer
        Sx["tail"].next = Sy["head"]
        Sx["tail"] = Sy["tail"]
        Sx["size"] += Sy["size"]
        n = Sy["head"]
        while n is not None:             # every appended object changes set pointer
            n.set = Sx
            self.updates += 1
            n = n.next                   # the set object Sy is destroyed

    def members(self, x):
        out, n = [], self.node[x].set["head"]
        while n is not None:
            out.append(n.member)
            n = n.next
        return out

# Figure 19.2: S1 = f, g, d and S2 = c, h, e, b; then UNION(g, e)
L = ListSets(weighted=False)
for x in "fgdcheb":
    L.make_set(x)
for a, b in ["fg", "gd", "ch", "he", "eb"]:
    L.union(a, b)
L.updates = 0
L.union("g", "e")
print("UNION(g, e):", L.members("e"), "rep", L.find_set("e"), "updates", L.updates)

def figure_19_3(n, weighted):       # n MAKE-SETs, then UNION(x2, x1), ..., UNION(xn, xn-1)
    L = ListSets(weighted)
    for i in range(1, n + 1):
        L.make_set(i)
    for i in range(1, n):
        L.union(i + 1, i)
    return L.updates

def doubling(n, weighted):          # pairs, then pairs of pairs, ... (n a power of 2)
    L = ListSets(weighted)
    for i in range(n):
        L.make_set(i)
    step = 1
    while step < n:
        for i in range(0, n, 2 * step):
            L.union(i, i + step)
        step *= 2
    return L.updates

print("   n  simple  weighted  weighted(doubling)  n lg n")
for n in (16, 64, 256):
    s, w, d = figure_19_3(n, False), figure_19_3(n, True), doubling(n, True)
    assert s == n * (n - 1) // 2 and w == n - 1 and d <= n * log2(n)
    print(f"{n:4} {s:7} {w:9} {d:19} {int(n * log2(n)):7}")
