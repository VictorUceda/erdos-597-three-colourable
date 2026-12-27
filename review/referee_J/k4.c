#include <stdio.h>
#include <stdint.h>
static int graph[10],n,tri[120],nt;
int hit(int i,int selected,int available){
    while(i<nt && (tri[i]&selected)) i++;
    if(i==nt)return 1;
    for(int bits=tri[i]&available;bits;bits&=bits-1){
        int v=__builtin_ctz(bits);
        if(hit(i+1,selected|(1<<v),available&~graph[v]))return 1;
    }
    return 0;
}
int main(){
    char s[256];unsigned counts[11][2]={{0}};
    while(scanf("%255s",s)==1){
        n=s[0]-63;int k=0;nt=0;
        for(int i=0;i<n;i++){
            graph[i]=0;
            for(int j=0;j<i;j++,k++)if((s[k/6+1]-63)&(32>>(k%6))){
                for(int t=graph[i]&graph[j];t;t&=t-1)
                    tri[nt++]=(1<<i)|(1<<j)|(t&-t);
                graph[i]|=1<<j;graph[j]|=1<<i;
            }
        }
        counts[n][hit(0,0,(1<<n)-1)]++;
    }
    for(int i=1;i<=10;i++) printf("%d %u %u\n",i,counts[i][0],counts[i][1]);
}
