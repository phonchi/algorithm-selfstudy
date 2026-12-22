import heapq
from math import inf
from random import Random


def dijkstra(graph, s):
    d = {v: inf for v in graph}
    d[s] = 0
    done = set()
    queue = [(0, s)]
    while queue:
        _, u = heapq.heappop(queue)
        if u in done:
            continue
        done.add(u)
        for v, w in graph[u]:
            if v not in done and d[u] + w < d[v]:
                d[v] = d[u] + w
                heapq.heappush(queue, (d[v], v))
    return d


def bellman_ford(graph, s):
    d = {v: inf for v in graph}
    d[s] = 0
    for _ in range(len(graph) - 1):
        for u in graph:
            for v, w in graph[u]:
                d[v] = min(d[v], d[u] + w)
    return d


rng = Random(211)
trials = 10_000
passed = 0
for _ in range(trials):
    graph = {u: [(v, rng.randint(0, 9)) for v in range(6)
                 if v != u and rng.random() < 0.4] for u in range(6)}
    passed += dijkstra(graph, 0) == bellman_ford(graph, 0)
print(f"weights 0..9: {passed}/{trials} passed")

graph = {"s": [("a", 2), ("b", 5)], "a": [("c", 1)], "b": [("a", -4)], "c": []}
print("Dijkstra:    ", dijkstra(graph, "s"))
print("Bellman-Ford:", bellman_ford(graph, "s"))
