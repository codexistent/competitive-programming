#include <bits/stdc++.h>
using namespace std;
#define int long long 

int a1, b1, a2, b2, L, R, T, M;

signed main(){
    cin>>a1>>b1>>a2>>b2>>L>>R;
    if(a1<a2)swap(a1,a2),swap(b1,b2);
    while(b1<=R&&((b2-b1)%a2+a2)%a2){
        b1+=a1;
        if(T++>a2)b1=R+1;
    }

    M=a1*a2/__gcd(a1,a2);
    b1=b1+max(0ll,max(L,b2)-(b1+1)+M)/M*M;
    
    if(b1>R)cout<<0;
    else cout<<(R-b1)/M+1;
}

/*
lessons:
- fast mod congruences
- do crt sometime
*/
