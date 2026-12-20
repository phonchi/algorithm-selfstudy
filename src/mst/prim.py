from heapq import heappush, heappop
from math import inf

class MinPQ:
    """Binary min-heap of vertices ordered by (key[v], v), with a position map,
    so membership tests and DECREASE-KEY take O(1) and O(lg V)."""
    def __init__(self, key):
        self.key, self.heap, self.pos = key, [], {}

    def __contains__(self, v):                   # v in Q, O(1)
        return v in self.pos

    def __len__(self):
        return len(self.heap)

    def _less(self, i, j):
        a, b = self.heap[i], self.heap[j]
        return (self.key[a], a) < (self.key[b], b)

    def _swap(self, i, j):
        h = self.heap
        h[i], h[j] = h[j], h[i]
        self.pos[h[i]], self.pos[h[j]] = i, j

    def _up(self, i):
        while i > 0 and self._less(i, (i - 1) // 2):
            self._swap(i, (i - 1) // 2)
            i = (i - 1) // 2

    def insert(self, v):
        self.heap.append(v)
        self.pos[v] = len(self.heap) - 1
        self._up(len(self.heap) - 1)

    def extract_min(self):
        top = self.heap[0]
        self._swap(0, len(self.heap) - 1)
        self.heap.pop()
        del self.pos[top]
        i = 0
        while True:                              # MIN-HEAPIFY
            m = i
            for c in (2 * i + 1, 2 * i + 2):
                if c < len(self.heap) and self._less(c, m):
                    m = c
            if m == i:
                return top
            self._swap(i, m)
            i = m

    def decrease_key(self, v, k):
        self.key[v] = k
        self._up(self.pos[v])

def adjacency(vertices, edges):
    adj = {v: [] for v in vertices}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj

def mst_prim(vertices, edges, r, trace=False):
    adj = adjacency(vertices, edges)
    key = {u: inf for u in vertices}             # lines 1-2
    pi = {u: None for u in vertices}             # line 3
    key[r] = 0                                   # line 4
    Q = MinPQ(key)                               # line 5
    for u in vertices:                           # lines 6-7
        Q.insert(u)
    order = []
    while len(Q):                                # line 8
        u = Q.extract_min()                      # line 9
        order.append(u)
        for v, w in adj[u]:                      # line 10
            if v in Q and w < key[v]:            # line 11
                pi[v] = u                        # line 12
                Q.decrease_key(v, w)             # lines 13-14
        if trace:
            show = lambda v: f"{v}:{'∞' if key[v] == inf else key[v]}/{pi[v] or 'NIL'}"
            print(f"{u} (key {key[u]}, π {pi[u] or 'NIL'})  Q:",
                  " ".join(show(v) for v in vertices if v in Q) or "∅")
    return order, key, pi

V = "abcdefghi"                                  # Figure 21.1
E = [("a","b",4), ("a","h",8), ("b","c",8), ("b","h",11), ("c","d",7),
     ("c","f",4), ("c","i",2), ("d","e",9), ("d","f",14), ("e","f",10),
     ("f","g",2), ("g","h",1), ("g","i",6), ("h","i",7)]
order, key, pi = mst_prim(V, E, "a", trace=True)
print("order:", " ".join(order), " weight", sum(key[v] for v in V if v != "a"))
assert order == list("abcifghde")
assert pi == dict(a=None, b="a", c="b", d="c", e="d", f="c", g="f", h="g", i="c")

def prim_lazy(vertices, edges, root):            # heapq has no DECREASE-KEY
    adj = adjacency(vertices, edges)
    key = dict.fromkeys(vertices, inf)
    parent = dict.fromkeys(vertices)
    key[root] = 0
    heap, order, used = [(0, root)], [], set()
    while heap:
        k, u = heappop(heap)
        if u in used or k != key[u]:             # stale entry: skip it
            continue
        used.add(u)
        order.append(u)
        for v, w in adj[u]:
            if v not in used and w < key[v]:
                parent[v], key[v] = u, w
                heappush(heap, (w, v))           # push a new entry instead
    return order, parent

assert prim_lazy(V, E, "a") == (order, pi)
print("lazy heapq version: same order and parents")
