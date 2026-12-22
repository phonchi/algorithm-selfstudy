#include <iostream>
#include <vector>
#include <stdexcept>
int main() {
    std::vector<int> a{2, 5, 8};
    std::cout << a.at(2) << '\n';
    try {
        std::cout << a.at(3) << '\n';
    } catch (const std::out_of_range&) {
        std::cout << "index out of range\n";
    }
}
