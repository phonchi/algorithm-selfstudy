// CLRS 16.4.2: halve at alpha < 1/2 (thrashing) versus alpha < 1/4.
#include <iostream>
#include <string>
using namespace std;

long run(const string& ops, int den) {   // contract when num/size < 1/den
    long size = 0, num = 0, cost = 0;
    for (char op : ops) {
        if (op == 'I') {
            if (num == size) { cost += num; size = size ? 2 * size : 1; }
            num++;
        } else {
            num--;
            if (num == 0) size = 0;
            else if (num * den < size) { size /= 2; cost += num; }
        }
        cost++;
    }
    return cost;
}

int main() {
    for (int n : {16, 64, 256, 1024}) {
        string ops(n / 2, 'I'), tail = "I";
        while ((int)tail.size() < n / 2) tail += "DDII";
        ops += tail.substr(0, n / 2);
        cout << "n = " << n << ": halve at 1/2 costs " << run(ops, 2)
             << ", halve at 1/4 costs " << run(ops, 4) << "\n";
    }
}
