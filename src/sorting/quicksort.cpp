// quicksort.cpp — CLRS 4e Ch7（Lomuto partition＋隨機化版本）
#include <iostream>
#include <random>
#include <vector>

int partition(std::vector<int>& A, int p, int r) {
    int x = A[r];                       // pivot 取最後一個元素
    int i = p - 1;                      // 「≤ x 區」的右邊界
    for (int j = p; j < r; ++j)
        if (A[j] <= x) std::swap(A[++i], A[j]);
    std::swap(A[i + 1], A[r]);          // pivot 歸位
    return i + 1;
}

int randomizedPartition(std::vector<int>& A, int p, int r, std::mt19937& rng) {
    std::uniform_int_distribution<int> d(p, r);
    std::swap(A[d(rng)], A[r]);         // 隨機挑 pivot 換到尾端
    return partition(A, p, r);
}

void randomizedQuicksort(std::vector<int>& A, int p, int r, std::mt19937& rng) {
    if (p >= r) return;
    int q = randomizedPartition(A, p, r, rng);
    randomizedQuicksort(A, p, q - 1, rng);   // pivot 已在正確位置，不再參與
    randomizedQuicksort(A, q + 1, r, rng);
}

long long comparisonCount(std::vector<int>& A, int p, int r, bool randomized, std::mt19937& rng) {
    if (p >= r) return 0;
    int q = randomized ? randomizedPartition(A, p, r, rng) : partition(A, p, r);
    return r-p + comparisonCount(A,p,q-1,randomized,rng)
               + comparisonCount(A,q+1,r,randomized,rng);
}

int main() {
    std::mt19937 rng(212);
    for (int n : {32,64,128,256,512}) {
        std::vector<int> A(n);
        for (int i=0; i<n; ++i) A[i]=i;
        auto B=A;
        auto fixed=comparisonCount(B,0,n-1,false,rng);
        long long total=0;
        for (int t=0;t<100;++t) {
            B=A;
            total+=comparisonCount(B,0,n-1,true,rng);
        }
        std::cout << n << " " << fixed << " " << total/100.0 << '\n';
    }
}
