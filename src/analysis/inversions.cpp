#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <vector>

using Array = std::vector<int>;

long long merge_count(Array& A, int p, int q, int r) {
    // CLRS MERGE lines 1–7: copy the two sorted subarrays.
    Array L(A.begin() + p, A.begin() + q + 1);
    Array R(A.begin() + q + 1, A.begin() + r + 1);
    int nL = L.size(), nR = R.size();
    int i = 0, j = 0, k = p;
    long long count = 0;
    while (i < nL && j < nR) {     // Lines 12–18
        if (L[i] <= R[j]) {
            A[k] = L[i];
            ++i;
        } else {
            A[k] = R[j];
            ++j;
            count += nL - i;       // Added after line 17
        }
        ++k;
    }
    while (i < nL) A[k++] = L[i++];
    while (j < nR) A[k++] = R[j++];
    return count;
}

long long sort_and_count(Array& A, int p, int r) {
    if (p >= r) return 0;
    int q = p + (r - p) / 2;
    long long left = sort_and_count(A, p, q);
    long long right = sort_and_count(A, q + 1, r);
    return left + right + merge_count(A, p, q, r);
}

long long brute_count(const Array& A) {
    long long count = 0;
    for (std::size_t i = 0; i < A.size(); ++i)
        for (std::size_t j = i + 1; j < A.size(); ++j)
            if (A[i] > A[j]) ++count;
    return count;
}

int main() {
    Array A = {2, 3, 8, 6, 1};
    std::cout << "brute force: " << brute_count(A) << '\n';
    std::cout << "inversions: "
              << sort_and_count(A, 0, int(A.size()) - 1) << '\n';
    std::cout << "sorted:";
    for (int x : A) std::cout << ' ' << x;
    std::cout << '\n';

    std::mt19937 rng(213);
    std::uniform_int_distribution<int> length(0, 40), value(-10, 10);
    for (int t = 0; t < 1000; ++t) {
        Array data(length(rng));
        for (int& x : data) x = value(rng);
        A = data;
        assert(sort_and_count(A, 0, int(A.size()) - 1) == brute_count(data));
        std::sort(data.begin(), data.end());
        assert(A == data);
    }
    std::cout << "1000 random inversion tests passed\n";
}
