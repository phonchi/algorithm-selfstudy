#include <iostream>
#include <queue>
#include <memory>
#include <string>
#include <vector>
using namespace std;
struct Node {int freq, serial; char ch; Node *left, *right;};
struct Compare {
    bool operator()(Node* a,Node* b) const {
        return pair{a->freq,a->serial}>pair{b->freq,b->serial};
    }
};
int walk(Node* x,string code){
    if(!x->left){
        cout << x->ch << " " << code << "\n";
        return x->freq*int(code.size());
    }
    return walk(x->left,code+"0")+walk(x->right,code+"1");
}
int main(){
    vector<unique_ptr<Node>> nodes;
    priority_queue<Node*,vector<Node*>,Compare> Q;
    auto add=[&](int f,char c,Node* x=nullptr,Node* y=nullptr){
        nodes.push_back(make_unique<Node>(Node{f,int(nodes.size()),c,x,y}));
        Q.push(nodes.back().get());
    };
    int freq[]={45000,13000,12000,16000,9000,5000};
    for(int i=0;i<6;++i) add(freq[i],'a'+i);
    while(Q.size()>1){ // CLRS 3–10
        Node* x=Q.top();Q.pop(); // 5
        Node* y=Q.top();Q.pop(); // 6
        add(x->freq+y->freq,'*',x,y); // 7–10
    }
    int cost=walk(Q.top(),"");
    cout << "cost = " << cost << "\n";
}
