// 0/1 背包（依 KT 6.4 改寫）：KNAPSACK 填表、PRINT-KNAPSACK-ITEMS 回溯。
// items[i-1] = (w_i, v_i) 是第 i 件物品；M[i][c] = 只用物品 1..i、容量 c 的最大總價值。
// 容量的迴圈變數用 c，避免與物品重量 w_i 混淆。
#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <vector>

struct Item { int w, v; };
using Table = std::vector<std::vector<int>>;

Table knapsack(const std::vector<Item>& items, int W) {
    Table M(items.size() + 1, std::vector<int>(W + 1, 0));   // 行 1–3：第 0 列全是 0
    for (std::size_t i = 1; i <= items.size(); ++i) {       // 行 4
        int w = items[i-1].w, v = items[i-1].v;
        for (int c = 0; c <= W; ++c) {                       // 行 5
            if (w > c)                                       // 行 6：放不下
                M[i][c] = M[i-1][c];                         // 行 7
            else                                             // 行 8：不拿、拿取大
                M[i][c] = std::max(M[i-1][c], v + M[i-1][c - w]);
        }
    }
    return M;                                                // 行 9
}

std::vector<int> knapsackItems(const std::vector<Item>& items, const Table& M, int W) {
    std::vector<int> chosen;
    for (int i = static_cast<int>(items.size()); i >= 1; --i)   // 行 1
        if (M[i][W] != M[i-1][W]) {                          // 行 2：物品 i 被拿
            chosen.push_back(i);                             // 行 3
            W -= items[i-1].w;                               // 行 4
        }
    std::reverse(chosen.begin(), chosen.end());
    return chosen;
}

int greedyDensity(std::vector<Item> items, int W) {         // 依 v_i / w_i 由大到小，放得下就拿
    std::stable_sort(items.begin(), items.end(),
                     [](const Item& a, const Item& b) { return a.v * b.w > b.v * a.w; });
    int total = 0;
    for (const Item& it : items)
        if (it.w <= W) { W -= it.w; total += it.v; }
    return total;
}

int bruteKnapsack(const std::vector<Item>& items, int W) {
    int best = 0;
    for (unsigned mask = 0; mask < (1u << items.size()); ++mask) {
        int w = 0, v = 0;
        for (std::size_t k = 0; k < items.size(); ++k)
            if (mask >> k & 1) { w += items[k].w; v += items[k].v; }
        if (w <= W) best = std::max(best, v);
    }
    return best;
}

void printList(const std::vector<int>& a) {
    std::cout << '[';
    for (std::size_t k = 0; k < a.size(); ++k) std::cout << (k ? ", " : "") << a[k];
    std::cout << ']';
}

int main() {
    std::vector<Item> items = {{2, 3}, {3, 4}, {4, 5}};      // 講義的小例子，W = 5
    Table M = knapsack(items, 5);
    for (std::size_t i = 0; i < M.size(); ++i) {
        std::cout << "i=" << i << ' ';
        printList(M[i]);
        std::cout << '\n';
    }
    std::cout << "拿物品 "; printList(knapsackItems(items, M, 5));
    std::cout << " 總價值 " << M.back().back() << '\n';

    std::vector<int> weights = {2, 3, 7, 8, 10};             // 子集和：價值 = 重量
    std::vector<Item> same;
    for (int w : weights) same.push_back({w, w});
    for (int W : {6, 11})
        std::cout << "子集和 W=" << W << "：最多湊到 " << knapsack(same, W).back().back() << '\n';

    items = {{1, 2}, {2, 5}, {3, 7}, {5, 8}};                // 動畫的例子，W = 10
    M = knapsack(items, 10);
    std::cout << "W=10：DP " << M.back().back() << " 拿 "; printList(knapsackItems(items, M, 10));
    std::cout << "  密度貪婪 " << greedyDensity(items, 10) << '\n';

    items = {{10, 60}, {20, 100}, {30, 120}};                // 密度 6、5、4
    std::cout << "W=50：密度貪婪 " << greedyDensity(items, 50) << "  DP " << knapsack(items, 50).back().back() << '\n';

    std::mt19937 gen(214);
    for (int t = 0; t < 100; ++t) {
        items.clear();
        for (int k = 0; k < 8; ++k)
            items.push_back({static_cast<int>(gen() % 10) + 1, static_cast<int>(gen() % 21)});
        int W = static_cast<int>(gen() % 31);
        assert(knapsack(items, W).back().back() == bruteKnapsack(items, W));
    }
    std::cout << "100 組隨機例子與暴力法相同\n";
    return 0;
}
