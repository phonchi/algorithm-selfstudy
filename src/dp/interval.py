# 加權區間排程（依 KT 6.1–6.2 改寫）：p(j)、M-COMPUTE-OPT、COMPUTE-OPT、FIND-SOLUTION。
# 工作 (s, f, v) 已依結束時間 f 排序；f_i <= s_j 就算相容（端點相接可以）。
# 狀態 j 代表「前 j 件工作」，Python 的第 j 件工作是 jobs[j-1]。
from bisect import bisect_right
from functools import lru_cache


def predecessors(jobs):
    ends = [f for s, f, v in jobs]
    # p[j-1] = 最大的 i < j 使 f_i <= s_j；沒有就是 0。二元搜尋只看前 j-1 件
    return [bisect_right(ends, s, 0, j) for j, (s, f, v) in enumerate(jobs)]


def interval_memo(jobs):                  # M-COMPUTE-OPT
    p = predecessors(jobs)

    @lru_cache(maxsize=None)
    def opt(j):
        if j == 0:                        # 行 1
            return 0                      # 行 2
        return max(jobs[j-1][2] + opt(p[j-1]), opt(j - 1))   # 行 3–5

    return opt(len(jobs))


def interval_table(jobs):                 # COMPUTE-OPT
    p = predecessors(jobs)
    M = [0] * (len(jobs) + 1)             # 行 1
    for j, (s, f, v) in enumerate(jobs, 1):        # 行 2
        M[j] = max(v + M[p[j-1]], M[j - 1])       # 行 3
    return M, p                           # 行 4


def find_solution(jobs, M, p):            # FIND-SOLUTION：尾遞迴改成迴圈，先收集再反轉
    j, chosen = len(jobs), []
    while j > 0:                          # 行 1–2
        if jobs[j-1][2] + M[p[j-1]] >= M[j - 1]:  # 行 3
            chosen.append(j)              # 行 4
            j = p[j-1]                    # 行 5
        else:
            j = j - 1                     # 行 6
    return chosen[::-1]


def earliest_finish(jobs):                # 不看權重的「最早結束」貪婪
    last, total, chosen = float("-inf"), 0, []
    for j, (s, f, v) in enumerate(jobs, 1):
        if s >= last:
            chosen.append(j)
            total, last = total + v, f
    return total, chosen


small = [(0, 2, 2), (2, 4, 2), (0, 4, 9)]          # 講義的反例 A、B、C
print("反例：貪婪", earliest_finish(small), "DP", interval_memo(small))

jobs = [(0, 3, 2), (1, 5, 4), (4, 6, 4), (2, 8, 7), (6, 9, 2), (7, 10, 5)]
M, p = interval_table(jobs)
print("p[1..6] =", p)
print("M[0..6] =", M)
print("選中工作", find_solution(jobs, M, p), "總價值", M[-1])
print("最早結束貪婪", earliest_finish(jobs))
assert interval_memo(jobs) == M[-1] == 11
