#include <iostream>
int main() {
    int a = 5, b = 2;
    std::cout << a / b << '\n';
    std::cout << static_cast<double>(a) / b << '\n';
    std::cout << -a / b << '\n';
}
