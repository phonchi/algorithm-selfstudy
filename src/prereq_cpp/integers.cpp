#include <iostream>
#include <vector>
#include <limits>
#include <cstddef>
int main() {
    int n = 50000;
    std::cout << 1LL * n * n << '\n';
    std::vector<int> a{4, 8, 9};
    for (std::size_t i = a.size(); i > 0;) {
        --i;
        std::cout << a[i] << '\n';
    }
    const long long INF = std::numeric_limits<long long>::max();
    long long u = INF, v = INF, w = -4;
    if (u != INF && u + w < v) v = u + w;
    std::cout << (v == INF ? "INF" : "finite") << '\n';
    u = 6;
    if (u != INF && u + w < v) v = u + w;
    std::cout << v << '\n';
}
