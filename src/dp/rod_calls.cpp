// 呼叫次數實驗（CLRS 式 14.3–14.4）：樸素遞迴 T(n) = 2^n，記憶化 1 + n(n+1)/2。
// 刻意只模擬呼叫結構、不算收益：每次呼叫 visit(j) 都對 j' = 0..j-1 再呼叫一次。
#include <cassert>
#include <cstdio>
#include <vector>

long long calls;

void visit(int j, bool memo, std::vector<bool>& seen) {
    ++calls;
    if (memo && seen[j])                 // 記憶化：算過的長度直接查表返回
        return;
    for (int i = 0; i < j; ++i)          // 剩餘長度 j - 1, ..., 0 各呼叫一次
        visit(i, memo, seen);
    seen[j] = true;
}

long long countCalls(int n, bool memo) {
    calls = 0;
    std::vector<bool> seen(n + 1, false);
    visit(n, memo, seen);
    return calls;
}

int main() {
    std::printf(" n      樸素    記憶化\n");
    for (int n : {5, 10, 15, 20}) {
        long long a = countCalls(n, false), b = countCalls(n, true);
        assert(a == (1LL << n) && b == 1 + 1LL * n * (n + 1) / 2);
        std::printf("%2d %9lld %9lld\n", n, a, b);
    }
    return 0;
}
