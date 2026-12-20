#include <iostream>
#include <vector>
#include <set>
#include <utility>
#include <algorithm>
using namespace std;
using Edges = set<pair<int,int>>;
pair<int,int> edge(int u, int v) { return {min(u, v), max(u, v)}; }

bool ham_verify(int n, const Edges& E, const vector<int>& tour) {
    if (n < 3 || (int)tour.size() != n) return false;
    if (set<int>(tour.begin(), tour.end()).size() != (size_t)n) return false;
    for (int v : tour) if (v < 0 || v >= n) return false;
    for (int i = 0; i < n; i++)                       // includes last -> first
        if (!E.count(edge(tour[i], tour[(i + 1) % n]))) return false;
    return true;
}
int main() {
    Edges square{{0,1},{1,2},{2,3},{0,3}}, path{{0,1},{1,2},{2,3}};
    cout << boolalpha << ham_verify(4, square, {0,1,2,3}) << " "
         << ham_verify(4, square, {0,2,1,3}) << " "
         << ham_verify(4, path, {0,1,2,3}) << "\n";
    cout << "n  HAM-CYCLE certificates tried on a path graph\n";
    for (int n : {5, 7, 9}) {
        Edges E;
        for (int i = 0; i + 1 < n; i++) E.insert({i, i + 1});
        vector<int> rest;
        for (int i = 1; i < n; i++) rest.push_back(i);
        long long tried = 0; bool found = false;
        do {
            tried++;
            vector<int> tour{0};
            tour.insert(tour.end(), rest.begin(), rest.end());
            if (ham_verify(n, E, tour)) { found = true; break; }
        } while (next_permutation(rest.begin(), rest.end()));
        cout << n << " " << tried << " " << (found ? "True" : "False") << "\n";
    }
}
