// 最佳二元搜尋樹（CLRS 14.5）：OPTIMAL-BST。
// 機率以百分之一為單位存成整數，避免浮點誤差影響「t < e」的比較。
// 索引與 CLRS 相同：e、w 用 [1 : n+1, 0 : n]，root 用 [1 : n, 1 : n]。
#include <cassert>
#include <climits>
#include <cstdio>
#include <string>
#include <vector>

using Table = std::vector<std::vector<int>>;

void optimalBst(const std::vector<int>& p, const std::vector<int>& q, int n, Table& e, Table& root) {
    e.assign(n + 2, std::vector<int>(n + 1, 0));             // CLRS 1
    Table w(n + 2, std::vector<int>(n + 1, 0));
    root.assign(n + 1, std::vector<int>(n + 1, 0));
    for (int i = 1; i <= n + 1; ++i) {                       // CLRS 2
        e[i][i - 1] = q[i - 1];                              // CLRS 3
        w[i][i - 1] = q[i - 1];                              // CLRS 4
    }
    for (int l = 1; l <= n; ++l)                             // CLRS 5
        for (int i = 1; i <= n - l + 1; ++i) {               // CLRS 6
            int j = i + l - 1;                               // CLRS 7
            e[i][j] = INT_MAX;                               // CLRS 8
            w[i][j] = w[i][j - 1] + p[j] + q[j];             // CLRS 9：式 (14.15)
            for (int r = i; r <= j; ++r) {                   // CLRS 10
                int t = e[i][r - 1] + e[r + 1][j] + w[i][j]; // CLRS 11：式 (14.14)
                if (t < e[i][j]) {                           // CLRS 12
                    e[i][j] = t;                             // CLRS 13
                    root[i][j] = r;                          // CLRS 14
                }
            }
        }
}                                                            // CLRS 15：e、root 由參數傳回

void describe(const Table& root, int i, int j, int parent, const char* side) {   // 依 root 表寫出樹形
    if (j == i - 1) {                                        // 空區間：虛擬鍵 d_{i-1}
        std::printf("d%d 是 k%d 的%s子節點\n", i - 1, parent, side);
        return;
    }
    int r = root[i][j];
    if (parent == 0) std::printf("k%d 是根\n", r);
    else std::printf("k%d 是 k%d 的%s子節點\n", r, parent, side);
    describe(root, i, r - 1, r, "左");
    describe(root, r + 1, j, r, "右");
}

int main() {
    std::vector<int> p = {0, 15, 10, 5, 10, 20};             // 圖 14.9：p_1..p_5（×0.01），p[0] 不用
    std::vector<int> q = {5, 10, 5, 5, 5, 10};               //         q_0..q_5（×0.01）
    Table e, root;
    optimalBst(p, q, 5, e, root);
    std::printf("e[1, 5] = %d.%02d\n", e[1][5] / 100, e[1][5] % 100);
    for (int i = 1; i <= 5; ++i) {
        std::printf("root[%d, %d..5] = [", i, i);
        for (int j = i; j <= 5; ++j) std::printf("%s%d", j > i ? ", " : "", root[i][j]);
        std::printf("]\n");
    }
    assert(e[1][5] == 275);
    describe(root, 1, 5, 0, "");
    return 0;
}
