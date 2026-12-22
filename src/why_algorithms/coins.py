from math import inf


def greedy(coins, amount):
    count = 0
    for c in sorted(coins, reverse=True):
        count += amount // c
        amount %= c
    return count


def optimal(coins, limit):
    best = [0] + [inf] * limit
    for x in range(1, limit + 1):
        best[x] = 1 + min(best[x - c] for c in coins if c <= x)
    return best


for coins in ((1, 5, 10, 50), (1, 3, 4)):
    best = optimal(coins, 1000)
    wrong = [x for x in range(1001) if greedy(coins, x) != best[x]]
    print(coins, "wrong amounts:", len(wrong), wrong[:5])
print("amount 6 with (1, 3, 4):", greedy((1, 3, 4), 6), "vs", optimal((1, 3, 4), 6)[6])
