// 最長單調遞增（非遞減）子序列，O(n^2) 版（CLRS Exercise 14.4-5；本頁補充）。
// L[i] = 以 a[i] 結尾的最長遞增子序列長度；prev[i] 記前一個元素的位置，供回溯。
#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <vector>

std::vector<int> lis(const std::vector<int>& a, std::vector<int>& L) {
    int n = static_cast<int>(a.size());
    L.assign(n, 1);
    std::vector<int> prev(n, -1), seq;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < i; ++j)                  // 所有能接在 a[i] 前面的 a[j]
            if (a[j] <= a[i] && L[j] + 1 > L[i]) {
                L[i] = L[j] + 1;
                prev[i] = j;
            }
    if (n == 0) return seq;
    int k = static_cast<int>(std::max_element(L.begin(), L.end()) - L.begin());   // L 最大者中最左邊的
    for (; k != -1; k = prev[k]) seq.push_back(a[k]);
    std::reverse(seq.begin(), seq.end());
    return seq;
}

int bruteLis(const std::vector<int>& a) {
    int best = 0;
    for (unsigned mask = 0; mask < (1u << a.size()); ++mask) {
        int last = -1, len = 0;
        bool ok = true;
        for (std::size_t k = 0; k < a.size() && ok; ++k)
            if (mask >> k & 1) {
                ok = a[k] >= last;
                last = a[k];
                ++len;
            }
        if (ok) best = std::max(best, len);
    }
    return best;
}

void printList(const std::vector<int>& a) {
    std::cout << '[';
    for (std::size_t k = 0; k < a.size(); ++k) std::cout << (k ? ", " : "") << a[k];
    std::cout << ']';
}

int main() {
    std::vector<int> a = {10, 9, 2, 5, 3, 7, 101, 18}, L;
    std::vector<int> seq = lis(a, L);
    std::cout << "L = "; printList(L); std::cout << '\n';
    std::cout << "一個 LIS： "; printList(seq); std::cout << " 長度 " << seq.size() << '\n';

    std::mt19937 gen(1445);
    for (int t = 0; t < 200; ++t) {
        a.assign(gen() % 10, 0);
        for (int& x : a) x = static_cast<int>(gen() % 10);
        assert(static_cast<int>(lis(a, L).size()) == bruteLis(a));
    }
    std::cout << "200 組隨機數列與窮舉相同\n";
    return 0;
}
