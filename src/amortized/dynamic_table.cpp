// CLRS 16.4.1: TABLE-INSERT with doubling, Phi(T) = 2(T.num - T.size/2).
#include <cstdio>
#include <iostream>
using namespace std;

struct Table {
    int* table = nullptr;
    int num = 0, size = 0;
    long copies = 0;
    void insert(int x) {
        if (size == 0) { table = new int[1]; size = 1; }        // lines 1-3
        if (num == size) {                                      // line 4
            int* fresh = new int[2 * size];                     // line 5
            for (int j = 0; j < num; j++) { fresh[j] = table[j]; copies++; }
            delete[] table;                                     // line 7
            table = fresh;                                      // line 8
            size = 2 * size;                                    // line 9
        }
        table[num] = x;                                         // line 10
        num++;                                                  // line 11
    }
    int potential() const { return 2 * num - size; }           // (16.4)
    ~Table() { delete[] table; }
};

int main() {
    Table T;
    long total = 0;
    cout << " i  size  c_i  Phi  c_hat\n";
    for (int i = 1; i <= 17; i++) {
        int old = T.potential();
        long before = T.copies;
        T.insert(i);
        long c = 1 + T.copies - before;
        total += c;
        int phi = T.potential();
        printf("%2d %5d %4ld %4d %6ld\n", i, T.size, c, phi, c + phi - old);
    }
    cout << "17 insertions: sum c = " << total << " <= 3n = " << 3 * 17 << "\n";

    // not in CLRS: start with 4 slots and grow by 4
    int size = 0, num = 0;
    long cost = 0;
    for (int i = 1; i <= 32; i++) {
        if (num == size) { cost += num; size = size ? size + 4 : 4; }
        num++; cost++;
    }
    cout << "grow by 4, 32 insertions: " << cost << "\n";
}
