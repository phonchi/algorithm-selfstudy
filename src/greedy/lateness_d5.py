# Jobs are (duration, deadline) pairs, indexed from 0.
def minimize_lateness(jobs):
    order = sorted(range(len(jobs)), key=lambda i: jobs[i][1])
    end, L = 0, 0
    for i in order:
        duration, deadline = jobs[i]
        end += duration
        L = max(L, end - deadline)
    return order, L

jobs = [(3, 6), (2, 8), (1, 9), (4, 9), (3, 14), (2, 15)]
print(minimize_lateness(jobs))

import random
from itertools import permutations

def max_lateness(jobs, order):
    end, L = 0, 0
    for i in order:
        end += jobs[i][0]
        L = max(L, end - jobs[i][1])
    return L

random.seed(42)
for _ in range(100):
    jobs = [(random.randint(1, 5), random.randint(1, 15))
            for _ in range(random.randint(1, 6))]
    best = min(max_lateness(jobs, p)
               for p in permutations(range(len(jobs))))
    assert minimize_lateness(jobs)[1] == best
print("EDF equals the brute-force optimum on 100 instances")
