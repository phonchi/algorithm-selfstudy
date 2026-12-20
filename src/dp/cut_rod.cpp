// 鋼條切割（CLRS 14.1）：CUT-ROD、MEMOIZED-CUT-ROD、BOTTOM-UP-CUT-ROD、
// EXTENDED-BOTTOM-UP-CUT-ROD、PRINT-CUT-ROD-SOLUTION。
// p[i] 是長度 i 的價格（p[0] 不使用），與 CLRS 的 p[1 : n] 同索引。
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>

const int NEG_INF = -1000000000;   // 收益都是非負整數，用很小的數代表 −∞

int cutRod(const std::vector<int>& p, int n) {
    if (n == 0)                                         // CLRS 1
        return 0;                                       // CLRS 2
    int q = NEG_INF;                                    // CLRS 3
    for (int i = 1; i <= n; ++i)                        // CLRS 4
        q = std::max(q, p[i] + cutRod(p, n - i));       // CLRS 5
    return q;                                           // CLRS 6
}

int memoizedCutRodAux(const std::vector<int>& p, int n, std::vector<int>& r) {
    if (r[n] >= 0)                                      // CLRS 1
        return r[n];                                    // CLRS 2
    int q;
    if (n == 0)                                         // CLRS 3
        q = 0;                                          // CLRS 4
    else {
        q = NEG_INF;                                    // CLRS 5
        for (int i = 1; i <= n; ++i)                    // CLRS 6
            q = std::max(q, p[i] + memoizedCutRodAux(p, n - i, r));  // CLRS 7
    }
    r[n] = q;                                           // CLRS 8
    return q;                                           // CLRS 9
}

int memoizedCutRod(const std::vector<int>& p, int n) {
    std::vector<int> r(n + 1, NEG_INF);                 // CLRS 1–3
    return memoizedCutRodAux(p, n, r);                  // CLRS 4
}

int bottomUpCutRod(const std::vector<int>& p, int n) {
    std::vector<int> r(n + 1, 0);                       // CLRS 1–2
    for (int j = 1; j <= n; ++j) {                      // CLRS 3
        int q = NEG_INF;                                // CLRS 4
        for (int i = 1; i <= j; ++i)                    // CLRS 5
            q = std::max(q, p[i] + r[j - i]);           // CLRS 6
        r[j] = q;                                       // CLRS 7
    }
    return r[n];                                        // CLRS 8
}

void extendedBottomUpCutRod(const std::vector<int>& p, int n,
                            std::vector<int>& r, std::vector<int>& s) {
    r.assign(n + 1, 0);                                 // CLRS 1–2
    s.assign(n + 1, 0);                                 // CLRS 1（s[0] 不使用）
    for (int j = 1; j <= n; ++j) {                      // CLRS 3
        int q = NEG_INF;                                // CLRS 4
        for (int i = 1; i <= j; ++i)                    // CLRS 5
            if (q < p[i] + r[j - i]) {                  // CLRS 6
                q = p[i] + r[j - i];                    // CLRS 7
                s[j] = i;                               // CLRS 8
            }
        r[j] = q;                                       // CLRS 9
    }
}                                                       // CLRS 10：r、s 由參數傳回

std::vector<int> printCutRodSolution(const std::vector<int>& p, int n) {
    std::vector<int> r, s, pieces;
    extendedBottomUpCutRod(p, n, r, s);                 // CLRS 1
    while (n > 0) {                                     // CLRS 2
        pieces.push_back(s[n]);                         // CLRS 3（收集後一起印）
        n = n - s[n];                                   // CLRS 4
    }
    return pieces;
}

void printList(const std::vector<int>& a, std::size_t from) {
    std::cout << '[';
    for (std::size_t k = from; k < a.size(); ++k)
        std::cout << (k > from ? ", " : "") << a[k];
    std::cout << ']';
}

int main() {
    std::vector<int> p = {0, 1, 5, 8, 9, 10, 17, 17, 20, 24, 30};   // 圖 14.1，p[0] 不用
    std::vector<int> r, s;
    extendedBottomUpCutRod(p, 10, r, s);
    std::cout << "r[0..10] = "; printList(r, 0); std::cout << '\n';
    std::cout << "s[1..10] = "; printList(s, 1); std::cout << '\n';
    assert((r == std::vector<int>{0, 1, 5, 8, 10, 13, 17, 18, 22, 25, 30}));
    for (int n : {4, 7, 10}) {
        std::cout << "n = " << (n < 10 ? " " : "") << n << "：切成 ";
        printList(printCutRodSolution(p, n), 0);
        std::cout << " 收益 " << r[n] << '\n';
    }
    for (int n = 0; n <= 10; ++n)
        assert(cutRod(p, n) == r[n] && memoizedCutRod(p, n) == r[n] && bottomUpCutRod(p, n) == r[n]);
    std::cout << "CUT-ROD、MEMOIZED、BOTTOM-UP 在 n = 0..10 的答案相同\n";
    return 0;
}
