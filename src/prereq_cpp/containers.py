from collections import deque
import heapq
a = [(0,4),(1,1),(2,2)]
for v, w in sorted(a, key=lambda e: e[1]):
    print(f"{v}:{w}")
m, h = {}, {}
m[4] = m.get(4, 0) + 1
h[4] = h.get(4, 0) + 1
print(m[4], h[4])
q = deque([4,1,2])
big, small = [-4,-1,-2], [4,1,2]
heapq.heapify(big)
heapq.heapify(small)
while q:
    print(q.popleft(), -heapq.heappop(big), heapq.heappop(small))
