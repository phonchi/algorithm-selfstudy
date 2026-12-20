// insertion_sort.cpp — CLRS 4e §2.1（索引改為 0-based）
#include <iostream>
#include <vector>

void insertionSort(std::vector<int>& A) {
    for (std::size_t i = 1; i < A.size(); ++i) {
        int key = A[i];
        // 將 key 插入已排序的 A[0..i-1]：把比 key 大的元素右移
        int j = static_cast<int>(i) - 1;
        while (j >= 0 && A[j] > key) {
            A[j + 1] = A[j];
            --j;
        }
        A[j + 1] = key;
    }
}

int main() {
    std::vector<int> A = {31, 41, 59, 26, 41, 58};
    insertionSort(A);
    for (std::size_t i = 0; i < A.size(); ++i)
        std::cout << (i ? " " : "") << A[i];
    std::cout << '\n';
    return 0;
}
