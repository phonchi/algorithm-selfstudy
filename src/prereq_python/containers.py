from collections import deque
from heapq import heappush, heappop

adj = {"s": ["a", "b"], "a": ["b"], "b": []}
q = deque(["s"])
d = {"s": 0}
seen = {"s"}
while q:
    u = q.popleft()
    for v in adj[u]:
        if v not in seen:
            seen.add(v)
            d[v] = d[u] + 1
            q.append(v)
    print(u, list(q))
print(d)

heap = []
for pair in [(5, "b"), (2, "c"), (2, "a")]:
    heappush(heap, pair)
while heap:
    print(heappop(heap))
