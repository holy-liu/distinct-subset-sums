/* C23. A bit per residue, for 3<=n<=9, n<=q<=160.
   Clang 18+ with unsigned _BitInt(192). No external libraries required.
   Run with: ./search n first_q last_q use_triple_pruning
   Return code 2 for invalid parameters. */
extern int puts(const char *);
extern int atoi(const char *);
typedef unsigned _BitInt(192) Bits;
typedef unsigned long long U;
static int n,q,a[12],prune;
static Bits mask,ok[160][160],delta[160];
static U calls[12];
static char buf[512], *end;
static void num(U v){
    if(v>=10)num(v/10);
    *end++='0'+(int)(v%10);
}
static void field(U v){*end++=' ';num(v);}
static int gcd(int x,int y){while(y){int z=x%y;x=y;y=z;}return x;}
static inline Bits bit(int j){return (Bits)1<<j;}
static inline Bits rot(Bits x,int j){return ((x<<j)&mask)|(x>>(q-j));}
static inline int first(Bits x){
    if((U)x)return __builtin_ctzll((U)x);
    if((U)(x>>64))return 64+__builtin_ctzll((U)(x>>64));
    return 128+__builtin_ctzll((U)(x>>128));
}
static inline int enough(Bits x,int cnt){
    while(x && --cnt>0)x&=x-1;
    return x!=0;
}
static Bits data[12][25];
static void add(int depth,int x){
    Bits *p=data[depth]+12,*s=data[depth+1]+12;
    int m=depth+1;
    if(n-m<m)m=n-m;
    for(int j=-m;j<=m;j++)
        s[j]=p[j]|rot(p[j-1],x)|rot(p[j+1],q-x);
}
static int visit(int depth,Bits choices){
    calls[depth]++;
    choices&=~data[depth][13];
    if(depth==n-1){
        if(!choices)return 0;
        a[depth]=first(choices);
        return 1;
    }
    while(enough(choices,n-depth)){
        int v=first(choices);
        choices &= choices-1;
        Bits rest=choices & delta[v];
        if(prune)
            for(int i=0;i<depth;i++)rest&=ok[a[i]][v];
        if(!enough(rest,n-depth-1))continue;
        a[depth]=v;
        add(depth,v);
        if(visit(depth+1,rest))return 1;
    }
    return 0;
}
static void block(int x,int y,int z){
    ok[x][y]&=~bit(z);ok[y][x]&=~bit(z);
}
static int solve(void){
    mask=bit(q)-1;
    for(int i=0;i<12;i++){
        calls[i]=0;
        for(int j=0;j<25;j++)data[i][j]=0;
    }
    data[0][12]=1;
    add(0,0);
    for(int g=1;g*n<=q;g++){
        if(q%g)continue;
        Bits good=0;
        for(int i=1;i<q;i++)if(gcd(i,q)>=g)good|=bit(i);
        for(int i=0;i<q;i++){
            delta[i]=rot(good,i);
            for(int j=0;j<q;j++)ok[i][j]=mask;
        }
        a[0]=0;a[1]=g;add(1,g);
        Bits rem=good&delta[g]&~(bit(g+1)-1);
        if(!prune){
            if(visit(2,rem))return 1;
            continue;
        }
        for(int t=g+1;t<q;t++){
            if(!(rem&ok[0][g]))break;
            if((bit(t)&rem&ok[0][g])!=0){
                a[2]=t;
                add(2,t);
                Bits opts=(rem&~(bit(t+1)-1))&delta[t]&ok[0][g]&ok[0][t]&ok[g][t];
                if(visit(3,opts))return 1;
            }
            rem&=~bit(t);
            for(int u=1;u<q;u++)if(gcd(u,q)==1){
                int v=u*g%q,w=u*t%q;
                for(int i=0;i<q;i++){
                    int j=(i+v)%q,k=(i+w)%q;
                    block(i,j,k);block(i,k,j);block(j,k,i);
                }
            }
        }
    }
    return 0;
}
int main(int argc,char**argv){
    if(argc!=5)return 2;
    n=atoi(argv[1]);int lo=atoi(argv[2]),hi=atoi(argv[3]);prune=atoi(argv[4]);
    if(n<4||n>9||lo<n||hi>160||hi<lo)return 2;
    for(q=lo;q<=hi;q++){
        int found=solve();
        end=buf;num(n);field(q);field(found);
        if(found)for(int i=0;i<n;i++)field(a[i]);
        *end++=' ';*end++='|';
        for(int i=2;i<n;i++)field(calls[i]);
        *end=0;puts(buf);
        if(found)break;
    }
    return 0;
}
