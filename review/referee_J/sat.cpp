// Independent direct event order encoding, compile with c++ -std=c++17 -O3 sat.cpp -I/opt/homebrew/include /opt/homebrew/lib/libcadical.a -o sat
#include <cadical.hpp>
#include <iostream>
#include <vector>
#include <string>
#include <sstream>
#include <algorithm>
#include <cassert>
#include <ctime>
using namespace std;
struct Model {
    static const int M=18;
    CaDiCaL::Solver solver;
    int n, count=1, tr[M*2][M*2], sink[M],o[M][M][M]={},start[M][M][M]={},bound[M][M][M]={};
    vector<int> g[M];
    bool edge[M][M]={};
    int var(){return ++count;}
    void emit(initializer_list<int> lits){
        for(int x:lits) {assert(x);solver.add(x);}solver.add(0);
    }
    void encode(string s, bool noc, bool simple) {
        n=s[0]-63;assert(n<=M && n>0);
        solver.set("quiet",1);
        emit({1});
        for(int i=0;i<2*n;i++){
            tr[i][i]=-1;
            for(int j=0;j<i;j++) tr[i][j]=-(tr[j][i]=var());
        }
        for(int i=0;i<2*n;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++){
            emit({tr[i][j],tr[j][k],tr[k][i]});
            emit({tr[j][i],tr[k][j],tr[i][k]});
        }
        int pos=0;
        for(int i=0;i<n;++i){
            sink[i]=var();emit({tr[i][n+i]});
            for(int t=0;t<2*n;++t)emit({-sink[i],-tr[i][t],-tr[t][n+i]});
            for(int j=0;j<i;++j,++pos)if((s.at(1+pos/6)-63)&(32>>(pos%6))){
                g[i].push_back(j);g[j].push_back(i);edge[i][j]=edge[j][i]=true;
                emit({-tr[i][j],tr[n+j][n+i]});emit({-tr[j][i],tr[n+i][n+j]});
                emit({-sink[i],tr[j][i]});emit({-sink[j],tr[i][j]});
            }
        }
        // o[u][w][y] <=> w in O(u) at c(y); needed even when u is not adjacent to y
        for(int u=0;u<n;u++)for(int w:g[u])for(int y=0;y<n;y++){
            int t=o[u][w][y]=var();
            for(int l:{tr[u][w],tr[w][y],tr[y][n+w]}) emit({-t,l});
            emit({t,-tr[u][w],-tr[w][y],-tr[y][n+w]});
        }
        vector<pair<int,int>> starts[M];
        for(int u=0;u<n;u++) for(int y:g[u]) for(int w:g[u]) if(w!=y){
            int a=o[u][w][y];
            for(int z:g[w])emit({-a,-o[w][z][y]}); // both S2+ and S3+
            emit({-a,sink[y],tr[n+w][n+y]});
            if(edge[w][y])emit({-a,-sink[y]});
            for(int h:g[y])if(h!=u && edge[h][w])emit({-a,-sink[y],-o[h][w][y]});
            for(int x:g[u]) if(x!=w && x!=y){
                int b=o[u][x][y];
                emit({-a,-b,-sink[y]});
                if(simple){emit({-a,-b});continue;}
                for(int t:g[u])if(t>x && x>w && t!=y)emit({-a,-b,-o[u][t][y]});
                if(!start[w][x][y]){
                    start[w][x][y]=var();starts[y].push_back({w,x});
                }
                emit({-a,-b,-tr[w][x],start[w][x][y]});
            }
        }
        for(int y=0;y<n;y++)for(auto [w,x]:starts[y]){
            int k=start[w][x][y];
            for(auto [h,j]:starts[y])if(h==x || (x==j && w!=h))emit({-k,-start[h][j][y]});
            if(!noc)for(int z:g[x])emit({-k,-tr[y][n+z],tr[n+w][n+z]});
            for(int t=0;t<n;t++) if(t!=y){
                if(!bound[x][w][t])bound[x][w][t]=var();
                emit({-k,-tr[y][t],-tr[t][n+w],bound[x][w][t]});
            }
        }
        for(int x=0;x<n;x++)for(int w=0;w<n;w++)for(int y=0;y<n;y++) if(int l=bound[x][w][y]){
            // x bound to w just before c(y)
            if(edge[x][y]){
                emit({-l,-sink[y]});
                for(int z:g[x])emit({-l,-o[x][z][y]});
            }
            for(int u:g[y]) if(edge[u][x]){
                int b=o[u][x][y];
                emit({-l,-b,-sink[y]});
                if(edge[u][w]){emit({-l,-b,o[u][w][y]});emit({-l,-b,tr[w][x]});}
                else emit({-l,-b});
            }
        }
    }
    string run(){
        int ans=solver.solve();assert(ans==10 || ans==20);
        if(ans==20)return "UNSAT";
        string word(2*n,'?');
        for(int i=0;i<2*n;i++){
            int rank=0;for(int j=0;j<2*n;j++)rank+=solver.val(abs(tr[j][i]))==tr[j][i];
            word.at(rank)="0123456789abcdefgh"[i%n];
        }
        return word;
    }
};
int main(int argc,char**argv){
    string line,mode=argc>1?argv[1]:"all";while(getline(cin,line)){
        stringstream in(line);string s;if(!(in>>s)||s[0]=='#')continue;
        clock_t t=clock();
        Model m;m.encode(s,mode=="noc",mode=="simple");
        string answer=m.run();
        cout<<s<<" "<<answer<<" "<<double(clock()-t)/CLOCKS_PER_SEC<<endl;
    }
}
