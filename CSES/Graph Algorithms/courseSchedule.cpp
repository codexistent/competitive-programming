#include <bits/stdc++.h>
using namespace std;
const int N=1e5+5;

int n,m,in[N];
vector<int>e[N],r;

signed main(){
    cin>>n>>m;
    for(int i=1,a,b;i<=m;i++)cin>>a>>b,e[a].push_back(b),in[b]++;

    queue<int>q;
    for(int i=1;i<=n;i++)if(!in[i])q.push(i);

    while(q.size()){
        int i=q.front();
        q.pop(),r.push_back(i);

        for(int i2:e[i]){
            in[i2]--;
            if(!in[i2])q.push(i2);       
        }
    }

    if(r.size()!=n)return cout<<"IMPOSSIBLE\n",0;
    for(int i:r)cout<<i<<' ';
}
