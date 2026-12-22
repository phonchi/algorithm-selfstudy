#include <cassert>
#include <iostream>
#include <limits>
#include <random>
int main() {
    std::mt19937 a(42), b(42);
    auto x = a(), y = b();
    assert(x == y);
    std::cout << x << ' ' << y << '\n';
    std::uniform_int_distribution<int> die(1, 6);
    for (int i = 0; i < 3; ++i) {
        int d = die(a);
        assert(d >= 1 && d <= 6);
        std::cout << d << '\n';
    }
    assert(std::numeric_limits<long long>::max() > 50000LL * 50000);
    std::cout << "checks passed\n";
}
