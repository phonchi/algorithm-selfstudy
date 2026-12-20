# 0/1 背包（依 KT 6.4 改寫）：KNAPSACK 填表、PRINT-KNAPSACK-ITEMS 回溯。
# items[i-1] = (w_i, v_i) 是第 i 件物品；M[i][c] = 只用物品 1..i、容量 c 的最大總價值。
# 容量的迴圈變數用 c，避免與物品重量 w_i 混淆。
import random
from itertools import combinations


def knapsack(items, W):
    M = [[0] * (W + 1) for _ in range(len(items) + 1)]   # 行 1–3：第 0 列全是 0
    for i, (w, v) in enumerate(items, 1):                # 行 4
        for c in range(W + 1):                           # 行 5
            if w > c:                                    # 行 6：放不下
                M[i][c] = M[i-1][c]                      # 行 7
            else:                                        # 行 8：不拿、拿取大
                M[i][c] = max(M[i-1][c], v + M[i-1][c - w])
    return M                                             # 行 9


def knapsack_items(items, M, W):
    chosen = []
    for i in range(len(items), 0, -1):                   # 行 1
        if M[i][W] != M[i-1][W]:                         # 行 2：物品 i 被拿
            chosen.append(i)                             # 行 3
            W -= items[i-1][0]                           # 行 4
    return chosen[::-1]


def greedy_density(items, W):                            # 依 v_i / w_i 由大到小，放得下就拿
    total = 0
    for w, v in sorted(items, key=lambda t: -t[1] / t[0]):
        if w <= W:
            W, total = W - w, total + v
    return total


def brute_knapsack(items, W):
    return max(sum(v for w, v in sub) for k in range(len(items) + 1)
               for sub in combinations(items, k) if sum(w for w, v in sub) <= W)


items = [(2, 3), (3, 4), (4, 5)]                         # 講義的小例子，W = 5
M = knapsack(items, 5)
for i, row in enumerate(M):
    print(f"i={i}", row)
print("拿物品", knapsack_items(items, M, 5), "總價值", M[-1][-1])

weights = [2, 3, 7, 8, 10]                               # 子集和：價值 = 重量
for W in (6, 11):
    M = knapsack([(w, w) for w in weights], W)
    print(f"子集和 W={W}：最多湊到 {M[-1][-1]}")

items = [(1, 2), (2, 5), (3, 7), (5, 8)]                 # 動畫的例子，W = 10
M = knapsack(items, 10)
print("W=10：DP", M[-1][-1], "拿", knapsack_items(items, M, 10), " 密度貪婪", greedy_density(items, 10))

items = [(10, 60), (20, 100), (30, 120)]                 # 密度 6、5、4
print("W=50：密度貪婪", greedy_density(items, 50), " DP", knapsack(items, 50)[-1][-1])

random.seed(214)
for _ in range(100):
    items = [(random.randint(1, 10), random.randint(0, 20)) for _ in range(8)]
    W = random.randint(0, 30)
    assert knapsack(items, W)[-1][-1] == brute_knapsack(items, W)
print("100 組隨機例子與暴力法相同")
