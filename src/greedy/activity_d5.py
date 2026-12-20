def recursive_selector(activities):
    chosen = []

    def visit(m, finish):
        while m < len(activities) and activities[m][0] < finish:  # CLRS 2
            m += 1  # CLRS 3
        if m < len(activities):  # CLRS 4
            chosen.append(m)
            visit(m+1, activities[m][1])  # CLRS 5

    visit(0, 0)
    return chosen

def greedy_selector(activities):
    chosen, finish = [], 0
    for i, (s, f) in enumerate(activities):
        if s >= finish:  # CLRS 4
            chosen.append(i)  # CLRS 5
            finish = f  # CLRS 6
    return chosen

activities = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9),
              (5, 9), (6, 10), (7, 11), (8, 12),
              (2, 14), (12, 16)]
g = greedy_selector(activities)
assert g == recursive_selector(activities) == [0, 3, 7, 10]
print([f"a{i+1}" for i in g])

from itertools import combinations

def compatible(intervals):
    ordered = sorted(intervals)
    return all(a[1] <= b[0]
               for a, b in zip(ordered, ordered[1:]))

def brute_activity(intervals):
    return max(k for k in range(len(intervals)+1)
               for subset in combinations(intervals, k)
               if compatible(subset))

import random
random.seed(215)
for _ in range(200):
    intervals = [tuple(sorted(random.sample(range(15), 2)))
                 for _ in range(random.randrange(10))]
    intervals.sort(key=lambda a: a[1])
    for selector in (greedy_selector, recursive_selector):
        selected = [intervals[i] for i in selector(intervals)]
        assert compatible(selected)
        assert len(selected) == brute_activity(intervals)
print("200 instances, 400 brute-force comparisons passed")
def by_rule(intervals, key):
    chosen = []
    for a in sorted(intervals, key=key):
        if compatible(chosen + [a]):
            chosen.append(a)
    return chosen

start = [(0,10),(1,3),(3,5),(5,7)]
short = [(0,4),(4,8),(3,5)]
conflicts = [(0,2),(2,4),(4,6),(6,8),(3,5),
             (.5,2.5),(1,3),(1.5,2.8),(5.5,7.5),(5,7),(5.2,6.5)]
def degree(a):
    return sum(not compatible([a,b]) for b in conflicts if a != b)
for name, I, key in [('start',start,lambda a:a[0]),
                     ('duration',short,lambda a:a[1]-a[0]),
                     ('conflicts',conflicts,degree)]:
    got, best = len(by_rule(I,key)), brute_activity(I)
    assert got < best
    print(name, got, best)
assert brute_activity(activities) == 4
