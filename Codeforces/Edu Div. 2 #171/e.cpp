#include <bits/stdc++.h>
using namespace std;
#define int long long 
const int N=105,K=65;

int n,p[K],b[N][K],v[K],s; 

// repeatedly flip aug paths
bool dfs(int x){
    for(int i=1;i<=60; i++){
        if(b[x][i] && !v[i]){
            v[i] = true;
            if(!p[i] || dfs(p[i])){
                p[i] = x;
                return true;
            }
        }
    }
    return false;
}

void solve(){
    cin>>n,s=0;
    for(int i=1;i<=60;i++)p[i]=0;
    for(int i=1,x;i<=n;i++){
        cin>>x;
        for(int j=0;j<60;j++)b[i][j+1]=(x>>j)&1;
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=60;j++)v[j]=false;
        s += dfs(i);
    }
    cout<<(n - s)<<'\n';
}

signed main(){
    int t;
    cin>>t;
    while(t--)solve();
}

/*
s = max matching
max matching = min vertex cover (konigs thm)
ans = n - min vertex cover
*/
