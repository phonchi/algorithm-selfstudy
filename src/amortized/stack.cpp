// CLRS 16.1: stack with MULTIPOP; one unit per elementary push or pop.
#include <iostream>
#include <vector>
using namespace std;

struct Stack {
    vector<int> items;          // top of stack = back()
    long cost = 0;
    void push(int x) { items.push_back(x); cost++; }
    int pop() { int x = items.back(); items.pop_back(); cost++; return x; }
    void multipop(int k) {      // MULTIPOP(S, k)
        while (!items.empty() && k > 0) {   // line 1
            pop();                          // line 2
            k--;                            // line 3
        }
    }
};

void show(const char* tag, const Stack& s) {
    cout << tag << " [";
    for (int j = (int)s.items.size() - 1; j >= 0; j--)
        cout << s.items[j] << (j ? ", " : "");
    cout << "]";
}

int main() {
    Stack S;                    // Figure 16.1(a): top 23 ... bottom 47
    for (int x : {47, 10, 39, 6, 17, 23}) S.push(x);
    show("(a)", S); cout << "\n";
    long before = S.cost;
    S.multipop(4);
    show("(b)", S); cout << " cost " << S.cost - before << "\n";
    before = S.cost;
    S.multipop(7);
    show("(c)", S); cout << " cost " << S.cost - before << "\n";

    Stack s;                    // n operations cost at most 2n
    for (int n = 1; n <= 16; n++) {
        if (n % 4) s.push(n); else s.multipop(5);
        if (s.cost > 2 * n) { cout << "bound violated\n"; return 1; }
        if (n % 4 == 0) cout << "n = " << n << ": total " << s.cost << "\n";
    }
}
