// 加權區間排程（依 KT 6.1–6.2 改寫）：p(j)、M-COMPUTE-OPT、COMPUTE-OPT、FIND-SOLUTION。
// 工作 (s, f, v) 已依結束時間 f 排序；f_i <= s_j 就算相容（端點相接可以）。
// 工作編號 1..n，job[j-1] 是第 j 件；M[j] 代表「前 j 件工作」的最佳總價值。
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>

struct Job { int s, f, v; };

std::vector<int> predecessors(const std::vector<Job>& jobs) {
    std::vector<int> ends, p;
    for (const Job& J : jobs) ends.push_back(J.f);
    for (std::size_t j = 0; j < jobs.size(); ++j)   // 二元搜尋只看前 j 件：最後一個 f_i <= s_j
        p.push_back(static_cast<int>(std::upper_bound(ends.begin(), ends.begin() + j, jobs[j].s) - ends.begin()));
    return p;
}

int mComputeOpt(int j, const std::vector<Job>& jobs, const std::vector<int>& p, std::vector<int>& M) {
    if (j == 0)                                     // 行 1
        return 0;                                   // 行 2
    if (M[j] < 0)                                   // 行 3：-1 代表未知
        M[j] = std::max(jobs[j-1].v + mComputeOpt(p[j-1], jobs, p, M),
                        mComputeOpt(j - 1, jobs, p, M));   // 行 4
    return M[j];                                    // 行 5
}

std::vector<int> computeOpt(const std::vector<Job>& jobs, const std::vector<int>& p) {
    std::vector<int> M(jobs.size() + 1, 0);         // 行 1
    for (std::size_t j = 1; j <= jobs.size(); ++j)  // 行 2
        M[j] = std::max(jobs[j-1].v + M[p[j-1]], M[j - 1]);   // 行 3
    return M;                                       // 行 4
}

std::vector<int> findSolution(const std::vector<Job>& jobs, const std::vector<int>& M, const std::vector<int>& p) {
    std::vector<int> chosen;                        // FIND-SOLUTION：尾遞迴改成迴圈，先收集再反轉
    int j = static_cast<int>(jobs.size());
    while (j > 0) {                                 // 行 1–2
        if (jobs[j-1].v + M[p[j-1]] >= M[j - 1]) {  // 行 3
            chosen.push_back(j);                    // 行 4
            j = p[j-1];                             // 行 5
        } else {
            j = j - 1;                              // 行 6
        }
    }
    std::reverse(chosen.begin(), chosen.end());
    return chosen;
}

std::pair<int, std::vector<int>> earliestFinish(const std::vector<Job>& jobs) {
    int last = -1000000000, total = 0;              // 不看權重的「最早結束」貪婪
    std::vector<int> chosen;
    for (std::size_t j = 0; j < jobs.size(); ++j)
        if (jobs[j].s >= last) {
            chosen.push_back(static_cast<int>(j) + 1);
            total += jobs[j].v;
            last = jobs[j].f;
        }
    return {total, chosen};
}

void printList(const std::vector<int>& a) {
    std::cout << '[';
    for (std::size_t k = 0; k < a.size(); ++k) std::cout << (k ? ", " : "") << a[k];
    std::cout << ']';
}

int memoValue(const std::vector<Job>& jobs) {
    std::vector<int> p = predecessors(jobs), M(jobs.size() + 1, -1);
    return mComputeOpt(static_cast<int>(jobs.size()), jobs, p, M);
}

int main() {
    std::vector<Job> small = {{0, 2, 2}, {2, 4, 2}, {0, 4, 9}};   // 講義的反例 A、B、C
    auto g = earliestFinish(small);
    std::cout << "反例：貪婪 (" << g.first << ", "; printList(g.second);
    std::cout << ") DP " << memoValue(small) << '\n';

    std::vector<Job> jobs = {{0, 3, 2}, {1, 5, 4}, {4, 6, 4}, {2, 8, 7}, {6, 9, 2}, {7, 10, 5}};
    std::vector<int> p = predecessors(jobs), M = computeOpt(jobs, p);
    std::cout << "p[1..6] = "; printList(p); std::cout << '\n';
    std::cout << "M[0..6] = "; printList(M); std::cout << '\n';
    std::cout << "選中工作 "; printList(findSolution(jobs, M, p)); std::cout << " 總價值 " << M.back() << '\n';
    g = earliestFinish(jobs);
    std::cout << "最早結束貪婪 (" << g.first << ", "; printList(g.second); std::cout << ")\n";
    assert(memoValue(jobs) == M.back() && M.back() == 11);
    return 0;
}
