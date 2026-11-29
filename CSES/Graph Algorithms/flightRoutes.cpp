#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+5;
 
int n,m,k,f[N][10];
bool v[N][10];
vector<pair<int,int>>e[N];
 
signed main(){
    ios_base::sync_with_stdio(0),cin.tie(0),cout.tie(0);

    cin>>n>>m>>k;
    for(int i=1;i<=n;i++){
        for(int j=0;j<k;j++)f[i][j]=LLONG_MAX;
    }
    for(int i=1,a,b,w;i<=m;i++){
        cin>>a>>b>>w,e[a].emplace_back(b,w);
    }
 
    priority_queue<array<int,3>>q;
    f[1][0]=0,q.push({-f[1][0],1,0});
    while(q.size()){
        int i=q.top()[1],j=q.top()[2],w=-q.top()[0];
        q.pop();
        if(f[i][j]!=w||v[i][j])continue;
        v[i][j]=true;
 
        for(auto [i2, w2]:e[i]){
            for(int j2=0;j2<k;j2++)if(f[i2][j2] >= w + w2){
                for(int j3=k-1;j3>j2;j3--)f[i2][j3]=f[i2][j3-1];
                f[i2][j2] = w + w2,q.push({-f[i2][j2],i2,j2});
                break;
            }
        }

        if(j+1<k&&!v[i][j+1]&&f[i][j+1]!=LLONG_MAX)q.push({-f[i][j+1],i,j+1});
    }
 
    for(int i=0;i<k;i++)cout<<f[n][i]<<' ';
}
