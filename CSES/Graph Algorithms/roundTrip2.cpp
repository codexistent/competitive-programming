#include <bits/stdc++.h>
using namespace std;
#define int long long 
const int N=1e5+5;

int n,m,v[N];
vector<int>e[N],r;
stack<int>st;
bool done=false;

void dfs(int i,int p=-1){
    if(v[i]||done)return;
    v[i]=2,st.push(i);

    for(int i2:e[i]){
        if(v[i2]==2){ // in stack
            r.push_back(i2);
            while(st.top()!=i2)r.push_back(st.top()),st.pop();
            r.push_back(i2),done=true,reverse(begin(r),end(r));
            return;
        }else dfs(i2,i);
        if(done)return;
    }

    st.pop(),v[i]=1;
}

signed main(){
    cin>>n>>m;
    for(int i=1,a,b;i<=m;i++)cin>>a>>b,e[a].push_back(b);

    for(int i=1;i<=n;i++)if(!v[i])dfs(i);

    if(!done)cout<<"IMPOSSIBLE"<<endl;
    else{
        cout<<r.size()<<'\n';
        for(auto ri:r)cout<<ri<<' ';
    }
}
