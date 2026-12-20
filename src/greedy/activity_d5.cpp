#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using Interval = pair<double,double>;
void visit(const vector<Interval>& a, int m, double finish, vector<int>& out) {
    while (m < int(a.size()) && a[m].first < finish) ++m; // CLRS 2–3
    if (m < int(a.size())) {
        out.push_back(m);
        visit(a, m+1, a[m].second, out); // CLRS 5
    }
}
vector<int> greedy(const vector<Interval>& a) {
    vector<int> out;
    double finish = 0;
    for (int m=0; m<int(a.size()); ++m)
        if (a[m].first >= finish) { // CLRS 4
            out.push_back(m);
            finish = a[m].second;
        }
    return out;
}
int main() {
    vector<Interval> a={{1,4},{3,5},{0,6},{5,7},{3,9},{5,9},
                        {6,10},{7,11},{8,12},{2,14},{12,16}};
    vector<int> r;
    visit(a,0,0,r);
    assert(r == greedy(a));
    for(int i:r) cout << "a" << i+1 << " ";
    cout << "\n";
}
