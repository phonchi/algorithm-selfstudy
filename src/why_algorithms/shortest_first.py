from itertools import combinations
from random import Random


def compatible(a, b):
    return a[1] <= b[0] or b[1] <= a[0]


def greedy(activities, key):
    chosen = []
    for a in sorted(activities, key=key):
        if all(compatible(a, b) for b in chosen):
            chosen.append(a)
    return chosen


def brute_force(activities):
    for size in range(len(activities), -1, -1):
        for group in combinations(activities, size):
            if all(compatible(a, b) for a, b in combinations(group, 2)):
                return size


def shortest(a):
    return a[1] - a[0]


def earliest_finish(a):
    return a[1]


rng = Random(211)
trials = 10_000
passed = {"shortest": 0, "earliest finish": 0}
for _ in range(trials):
    data = []
    for _ in range(6):
        s = rng.randint(0, 14)
        data.append((s, s + rng.randint(1, 6)))
    best = brute_force(data)
    passed["shortest"] += len(greedy(data, shortest)) == best
    passed["earliest finish"] += len(greedy(data, earliest_finish)) == best

for name, count in passed.items():
    print(f"{name}: {count}/{trials} = {count / trials:.1%}")

bad = [(1, 5), (4, 7), (6, 10)]
print("counterexample:", greedy(bad, shortest), "best size:", brute_force(bad))
