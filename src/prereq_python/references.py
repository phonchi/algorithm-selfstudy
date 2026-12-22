a = [3, 1, 2]
b = a
c = a[:]
result = b.sort()
print(a, c, result)

bad = [[0] * 3] * 2
good = [[0] * 3 for _ in range(2)]
bad[0][1] = good[0][1] = 7
print(bad)
print(good)

def record(x, history=None):
    if history is None:
        history = []
    history.append(x)
    return history

print(record(4), record(5))
