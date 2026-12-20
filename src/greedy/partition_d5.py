import random
import heapq

# Heap entries (finish, room) are comparable; O(n lg n) total.
def partition(intervals):
    rooms, assignment = [], [None]*len(intervals)
    for i in sorted(range(len(intervals)),
                    key=lambda i: intervals[i][0]):
        s, f = intervals[i]
        if rooms and rooms[0][0] <= s:
            _, room = heapq.heappop(rooms)
        else:
            room = len(rooms)
        assignment[i] = room
        heapq.heappush(rooms, (f, room))
    return assignment, len(rooms)

print(partition([(0, 3), (1, 4), (3, 5)]))

def depth(intervals):
    events = sorted([(s, 1) for s, f in intervals]
                    + [(f, -1) for s, f in intervals])
    best = cur = 0
    for _, delta in events:     # a finish at t sorts before a start
        cur += delta
        best = max(best, cur)
    return best

random.seed(7)
for _ in range(300):
    I = [tuple(sorted(random.sample(range(20), 2)))
         for _ in range(random.randint(1, 12))]
    assert partition(I)[1] == depth(I)
print("rooms used = depth on 300 random instances")
