# Section 34.1: the 0-1 knapsack DP (Exercise 15.2-2) runs in O(nW) time.
# W is written in binary, so the input holds only about lg W bits for it.

def lcg_items(n, seed=211):           # deterministic item list
    x, items = seed, []
    for _ in range(n):
        x = (1103515245 * x + 12345) % 2**31
        w = x % 99 + 1
        x = (1103515245 * x + 12345) % 2**31
        v = x % 99 + 1
        items.append((w, v))
    return items

items = lcg_items(30)

def knapsack(items, W):
    dp = [0] * (W + 1)                # dp[j] = best value with capacity j
    entries = 0                       # count table updates instead of timing
    for w, v in items:
        for j in range(W, w - 1, -1):
            dp[j] = max(dp[j], dp[j - w] + v)
            entries += 1
    return dp[W], entries

print("W     bits  entries  best")
for W in [256, 512, 1024, 2048, 4096]:
    best, entries = knapsack(items, W)
    print(f"{W:<5} {W.bit_length():<5} {entries:<8} {best}")

# One more bit for W roughly doubles the work: Theta(n * 2^b) in b = bits.
print("unary length of 4096:", len("1" * 4096), "symbols; binary:", len(bin(4096)) - 2, "bits")
