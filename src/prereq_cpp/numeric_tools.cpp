#include <iostream>
#include <numeric>
#include <vector>
int main() {
    std::vector<int> a(3);
    std::iota(a.begin(), a.end(), 1);
    for (int x : a) std::cout << x << '\n';
    std::cout << std::accumulate(a.begin(), a.end(), 0LL) << '\n';
    std::vector<int> weights(3, 1000000000);
    std::cout << std::accumulate(weights.begin(), weights.end(), 0LL) << '\n';
}
