// Alternate test for cover graphs: every chordless cycle has >=2 edges in each direction.
// For a prescribed orientation of any triple of length-two paths exclude all six aligned edges.
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <sstream>
#include <algorithm>
#include <cassert>
using namespace std;
using B=uint64_t;
struct Law{B mask,ones;int allowance;};
static const int N=17;
struct Cycles{
    int n,m=0,g[N]={},num[N][N],a[64],b[64];
    vector<Law> rules[64];
    bool all=false,show=false;
    long long count=0;
    void add(B mask,B ones,int allowance){
        int i=63-__builtin_clzll(mask);
        rules[i].push_back({mask,ones,allowance});
    }
    void gen(int root,int v,int path,B mask,B ones){
        for(int s=g[v]&~path&~((1<<root)-1);s;s&=s-1){
            int w=__builtin_ctz(s),extra=g[w]&path&~(1<<v);
            if(extra&~(1<<root))continue;
            B t=B(1)<<num[v][w],q=mask|t,r=ones|(v<w?t:0);
            if(!extra)gen(root,w,path|(1<<w),q,r);
            else if(__builtin_ctz(g[root]&path)<w)
                add(q|(B(1)<<num[w][root]),r,1); // closing edge w->root goes downward
        }
    }
    void build(string s,bool triples){
        n=s[0]-63;assert(0<n&&n<=N);int k=0;
        for(int i=1;i<n;i++)for(int j=0;j<i;j++,k++)
            if((s.at(1+k/6)-63)&(32>>(k%6))){g[i]|=1<<j;g[j]|=1<<i;}
        // number edges greedily from a dense core
        int prep=0;
        for(int i=0;i<n;i++){
            int top=-1,x=-1;
            for(int j=0;j<n;j++)if(!(prep>>j&1)){
                int score=100*__builtin_popcount(g[j]&prep)+__builtin_popcount(g[j]);
                if(score>top)top=score,x=j;
            }
            for(int t=prep&g[x];t;t&=t-1){
                int y=__builtin_ctz(t);assert(m<63);num[x][y]=num[y][x]=m;
                a[m]=min(x,y);b[m++]=max(x,y);
            }
            prep|=1<<x;
        }
        for(int i=0;i<n;i++)gen(i,i,1<<i,0,0);
        if(triples)for(int i=0;i<n;i++)for(int j=0;j<i;j++){
            for(int x=g[i]&g[j];x;x&=x-1)
            for(int y=x&(x-1);y;y&=y-1)
            for(int z=y&(y-1);z;z&=z-1){
                B mask=0,ones=0;
                for(int bit:{x,y,z}){
                    int w=__builtin_ctz(bit);
                    B t=B(1)<<num[i][w],u=B(1)<<num[w][j];
                    mask|=t|u;if(i<w)ones|=t;if(w<j)ones|=u;
                }
                add(mask,ones,0);
            }
        }
        for(int i=0;i<m;i++)sort(rules[i].begin(),rules[i].end(),[](Law a,Law b){return __builtin_popcountll(a.mask)<__builtin_popcountll(b.mask);});
    }
    bool rec(int k=0,B val=0){
        if(k==m){
            count++;
            if(show){
                cout<<" ";
                for(int i=0;i<m;i++)cout<<"0123456789abcdef"[val>>i&1?a[i]:b[i]]<<"0123456789abcdef"[val>>i&1?b[i]:a[i]];
            }
            return !all;
        }
        for(int bit=0;bit<=int(k>0||all);bit++){
            B v=val|(B(bit)<<k);
            bool ok=true;
            for(auto q:rules[k]){
                B d=(v^q.ones)&q.mask,e=q.mask^d;
                if(q.allowance?(!(d&(d-1))||!(e&(e-1))):(!d||!e)){ok=false;break;}
            }
            if(ok&&rec(k+1,v))return true;
        }
        return false;
    }
};
int main(int argc,char**argv){
    string line,mode=argc>1?argv[1]:"";bool cover=mode=="cover"||mode=="hasse";
    while(getline(cin,line)){
        stringstream in(line);string s;if(!(in>>s)||s[0]=='#')continue;
        Cycles c;c.build(s,!cover);c.all=mode=="list"||mode=="hasse";c.show=mode=="list";
        cout<<s<<" "<<c.m;c.rec();cout<<" "<<c.count<<"\n";
    }
}
