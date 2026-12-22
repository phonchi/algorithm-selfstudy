import heapq

heap = [3, 7, 5, 12, 9]
heapq.heappush(heap, 2)
print("insert:", heap)
print("minimum:", heapq.heappop(heap))
print("remaining:", heap)
