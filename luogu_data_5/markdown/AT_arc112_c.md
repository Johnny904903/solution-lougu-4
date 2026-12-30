# AT_arc112_c [ARC112C] DFS Game

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 树形 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc112_c

## 题目描述

高桥君和青木君用一棵有 $n$ 个顶点的有根树进行游戏。树的每个顶点编号为 $1$ 到 $n$。树的根为顶点 $1$，对于 $v=2,\dots,n$，顶点 $v$ 的父节点为 $p_v$。最开始，每个顶点上都有 $1$ 枚硬币，且顶点 $1$ 上放有棋子。

高桥君和青木君轮流进行如下操作，高桥君先手：

- 如果棋子所在的顶点上有硬币，则获得该硬币，结束本回合。
- 如果棋子所在的顶点上没有硬币，则按以下规则移动棋子（或结束游戏）：
  - 如果该顶点的子节点中存在有硬币的顶点，可以选择其中任意一个，将棋子移动到该顶点，结束本回合。
  - 如果不存在这样的子节点，且当前顶点是根节点，则游戏结束。否则，将棋子移动到当前顶点的父节点，结束本回合。

高桥君和青木君都会采取最优策略，使自己获得的硬币数量最大。请你求出高桥君最终能获得的硬币数量。

## 输入格式

输入为以下格式，从标准输入读入。

> $n$ $p_2$ $p_3$ $\dots$ $p_n$

## 输出格式

输出在双方都采取最优策略时，高桥君能获得的硬币数量。

## 样例

### 样例输入 #1

```text
10
1 2 3 4 5 6 7 8 9
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
5
1 2 3 1
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
10
1 1 3 1 3 6 7 6 6
```

### 样例输出 #3

```text
5
```

## 提示

## 限制条件

- $2 \leq n \leq 10^5$
- $1 \leq p_v < v$

## 样例解释 1

由于双方都没有选择的余地，游戏必然按如下顺序进行，因此高桥君能获得所有硬币。
- 高桥君获得顶点 $1$ 上的硬币。
- 青木君将棋子移动到顶点 $2$。
- 高桥君获得顶点 $2$ 上的硬币。
- 青木君将棋子移动到顶点 $3$。
- $\vdots$
- 高桥君获得顶点 $10$ 上的硬币。
- 青木君将棋子移动到顶点 $9$。
- 高桥君将棋子移动到顶点 $8$。
- 青木君将棋子移动到顶点 $7$。
- $\vdots$
- 高桥君将棋子移动到顶点 $2$。
- 青木君将棋子移动到顶点 $1$。
- 游戏结束。

## 样例解释 2

首先，高桥君获得顶点 $1$ 上的硬币。之后，青木君可以选择将棋子移动到顶点 $2$ 或顶点 $5$。如果移动到顶点 $2$，青木君最终只能获得顶点 $5$ 上的硬币；如果移动到顶点 $5$，青木君最终能获得顶点 $2,3,4$ 上的硬币。由于青木君会采取最优策略，他会选择移动到顶点 $5$。因此，高桥君最终能获得 $2$ 枚硬币。

由 ChatGPT 4.1 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：时之虫（UID 368204）
- 发布时间：2024-09-13 16:31
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/dxb1tr3a

傻逼 szc 不会人均 C 来补了。感谢[这位老哥](https://www.luogu.com.cn/article/t1wjkgnp)的题解。

DP+贪心好题。设 $f_u$ 表示先手得到了 $u$ 上的硬币，即下一步**决策权在后手**，然后子树 $u$ 内**先手**能获得的最大收益。

首先显然的是这个过程形如 dfs，也就是一个子树不走完不会出来。

对于一个孩子 $v$，如果后手进了子树 $v$，那么根据规则可以得出，刚进到节点 $v$ 时 $v$ 的硬币还是被先手拿走，决策权还是在后手。也就是先手能获得 $f_v$，后手则获得 $sz_v-f_v$。

但是从 $v$ 出来回到 $u$ 后的决策权值得讨论。手模可以发现如果 $sz_v$ 为奇数则出来后决策权交换。否则不变。

根据上面两条规则，将所有的子树分成三类：
1. $sz_v$ 为偶数，且 $f_v<sz_v-f_v$，即后手也就是决策者选了子树 $v$ 后的收益比先手多。

2. $sz_v$ 为偶数，且 $f_v \geqslant sz_v-f_v$，即后手也就是决策者选了子树 $v$ 后的收益比先手少。

3. $sz_v$ 为奇数，代表后手选了子树 $v$ 出来后会交换决策权。

首先考虑 1 类点。显然这对后手是有利的。所以最优策略的第一步是后手将 1 类点全选了。

 2 类点对后手是不利的。所以要尽可能避免。那后手肯定要试图将这个点推给先手。具体地，后手选 3 类点。但是先手肯定也不想要这个对他不利的点，所以无疑会继续选 3 类点将 2 类点的决策推给后手。以此类推不断推脱，最后 3 类点肯定会选完。此时的“后手”也就是决策者就不得不选走全部 2 类点。由此可以得出，2 类点由谁选已经确定了。考虑 3 类点个数的奇偶性即可。

接下来考虑选 3 类点。由上面可以得出，3 类点被两名玩家轮流选取。对于一名玩家，由于决策者得到的是 $sz_v-f_v$ 而对方是 $f_v$，所以最优策略显然是选取 $(sz_v-f_v)-f_v$ 尽可能大的点。即尽可能让对方少得到收益。所以直接对 $(sz_v-f_v)-f_v$ 排序然后模拟即可。

## code

```cpp
#include <bits/stdc++.h>
#define ED cerr<<endl;
#define TS cerr<<"I AK IOI"<<endl;
#define cr(x) cerr<<x<<endl;
#define cr2(x,y) cerr<<x<<" "<<y<<endl;
#define cr3(x,y,z) cerr<<x<<" "<<y<<" "<<z<<endl;
#define cr4(x,y,z,w) cerr<<x<<" "<<y<<" "<<z<<" "<<w<<endl;
#define pii pair<int,int>
#define mk make_pair
#define fi first
#define se second
using namespace std;
const int N=1e5+5,INF=2e9,mod=1e9+7;
int n,m;
vector<int> e[N];
int f[N],sz[N];

void dfs(int u) {
	sz[u]=f[u]=1;
	int tot=0,cnt=0;priority_queue<pii> q;
	for(auto to:e[u]) {
		dfs(to),tot^=(sz[to]&1),sz[u]+=sz[to];
	} 
	for(auto to:e[u]) {
		if(!(sz[to]&1)) {
			if(f[to]<sz[to]-f[to]||f[to]>=sz[to]-f[to]&&!tot) f[u]+=f[to];
			else f[u]+=sz[to]-f[to];
		}
		else q.push({sz[to]-2*f[to],f[to]});
	}
	while(!q.empty()) {
		if(!(cnt&1)) f[u]+=q.top().se;
		else f[u]+=q.top().fi+q.top().se;
		q.pop(),++cnt;
	}
}

int main()
{
	scanf("%d",&n);
	int v;
	for(int i=2;i<=n;++i) {
		scanf("%d",&v);
		e[v].emplace_back(i);
	}
	dfs(1);
	printf("%d\n",f[1]);
	return 0;
}
```

---

### 题解 2：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：pyz51（UID 1188369）
- 发布时间：2026-10-13 19:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/l4wz3780

[题目传送门](https://www.luogu.com.cn/problem/AT_arc112_c)

[AtCoder](https://atcoder.jp/contests/arc112/tasks/arc112_c)

[AC 记录](https://atcoder.jp/contests/arc112/submissions/80005659)

设 $f_x$ 为先手拿了 $x$ 点上的硬币时，后手能获得的硬币数，$siz_x$ 为以 $x$ 为根的子树大小。

从下往上转移。对于当前节点，考虑以其儿子为根的每一棵子树对于先后手顺序的影响。对于一棵子树，其从根的父亲下来走一圈再回去的操作次数为边数乘 $2$ 加点数。所以当子树节点数为奇数时，走完这棵子树后会交换先后手。

以此将每棵子树分为两类，会影响先后手和没影响的。

其中没影响的还可以分成两类，先手拿的多和后手拿的多。

所以将子树分为三类：
1. 会影响先后手的子树。
2. 不会影响先后手，先手拿的多的子树。
3. 不会影响先后手，后手拿的多的子树。

对于当前节点，先手拿完这个节点的硬币后，走向哪棵子树是由后手决定的，考虑后手的策略。对于第三类子树，后手选择走之后能榨干这个子树的价值，并且不会把决定权拱手让人，所以一定最优。那么可以先走完全部的第三类子树。

对于第二类子树，后手的策略是尽可能使用第一类子树交换先后手顺序，所以先考虑第一类。

当后手选择了第一类子树，此时先手能决定下一个子树。现在已经没有第三类子树，所以显然先手的策略是尽可能用第一类子树交换先后手顺序。那么先后手就会依次走完所有第一类子树。

考虑先后手如何选择走第一类子树的顺序。显然应该最大化自己与对手的收益差，其中对于一个儿子 $y$，后手的收益为 $f_y$，先手的收益为 $siz_y-f_y$。那么后手对先手的差就是 $f_y-(siz_y-f_y)=2\cdot f_y-siz_y$。

先后手交换后差不变，所以直接对第一类子树按 $2\cdot f_y-siz_y$ 排序，隔一个取一个，就能得到后手收益减先手收益。

随后如果第一类子树个数为偶数，代表先后手未交换，后手在第二类子树只能得到较小的收益。否则先后手交换，后手就能拿到更大的部分。

这样就能完整从儿子到父亲的转移，最后输出 $n-f_1$ 即可。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) ((x)&-(x))
char tmp[10000000],*pp(0),*top(0);
#define gtc() (pp==top && (top=(pp=tmp)+fread(tmp,1,100000,stdin)),*pp++)
static inline int read(){
    int x;
    char c;
    bool f=0;
    while((c=gtc())<'0') if(c=='-') f=1;
    x=c^'0';
    while((c=gtc())>='0') x=x*10+(c^'0');
    return f?(-x):x;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(!x) putchar('0');
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
#define int ll
int n,dp[N],siz[N];
vector<int> g[N];
void dfs(int x){
    siz[x]=1;dp[x]=0;
    int cnt=0,sum1=0,sum2=0,sum=0;
    vector<int> v;
    for(auto y:g[x]){
        dfs(y);
        siz[x]+=siz[y];
        // dp[y]=siz[y]-dp[y];
        sum+=dp[y]*2-siz[y];//总差
        if((siz[y]&1)){//第一类
            v.push_back(dp[y]*2-siz[y]);
            ++cnt;
        }
        else{
            sum1+=2*dp[y]-siz[y];
            sum2+=min(2*dp[y]-siz[y],0ll);//单独分出较小收益
        }
    }
    sort(v.begin(),v.end(),greater<int>());
    for(int i=0;i<cnt;i+=2) sum1+=v[i]; //隔一个取一个
    if(cnt&1) sum1-=sum2;//可以取较大的部分
    dp[x]=(siz[x]+sum1-(sum-sum1))>>1;//根据差反推收益
    // cout<<x<<' ';
    // for(auto y:g[x]){
    //     cout<<dp[y]<<" ";
    // }
    // cout<<'\n';
}
signed main(){
    CLOSE
    // freopen("two.in","r",stdin);
    // freopen("two.out","w",stdout);
    cin>>n;
    for(int i=2;i<=n;i++){
        int x;
        cin>>x;
        g[x].push_back(i);
    }
    dfs(1);
    cout<<n-dp[1];
    return 0;
}
```

---

### 题解 3：题解：【ARC112C】 DFS Game

- 作者：iyaang（UID 739297）
- 发布时间：2023-03-19 09:04
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/t1wjkgnp

[这篇博客的摘要好有意思](https://www.cnblogs.com/LittleTwoawa/p/17232451.html)

[题目链接](https://www.luogu.com.cn/problem/AT_arc112_c)

题目里面的注意点还是很多的，如果读错了题整个思路可能会一点都不对。首先是移动和选取硬币的操作是分开的，所以移动到了一个有硬币的节点，将是你的对手获得硬币。然后移动和拿取都是单次操作的，进行后就换人了。

如果要使总答案最优，那每个节点的决策都要最优。选择了一个节点就要决策完他的整个子树。因此考虑树形 DP，我们用儿子来推父亲，当决策一个节点的时候，他的子节点信息我们都已经知道。

设 $g_i$ 表示点 $i$ 的子树大小，$f_i$ 表示在当前节点先手能够得到的最多硬币，那么后手能够得到的最多硬币我们记为 $h_i = g_i - f_i$。

模拟几个小数据，假设一个人选择了当前的一个子节点 $i$ 进入，能够发现当 $g_i$ 为奇数时，回到 $i$ 的父亲后变成他的对手进行子节点的选择；当 $g_i$ 为偶数时，回到 $i$ 的父亲后仍为他自己选择下一个进入的子节点。

所以一个节点如果有奇数个 $g$ 为奇数的子节点，最后会交换决策权；偶数个 $g$ 为奇数的子节点，决策权不变。

我们对子节点的状态分类讨论，均假设为先手拿取了该节点 $i$ 的硬币，接下来该由后手决策进入哪个子节点 $j \in son_i$：

1. $g_j$ 为偶数且 $f_j < h_j$，那么对于后手来说这个节点肯定是有利的，因为他能拿得多，还能回来后继续操控局面，所以只要有这类节点，后手必定会选，此类节点的转移方程为 $f_i = f_i + f_j$。
2. $g_j$ 为偶数且 $f_j \geq h_j$，那么对于后手来说这个节点不是亏的就是没有贡献，所以会尽量避免选这类节点，此类节点的转移为 $f_i = f_i + h_j$。
3. $g_j$ 为奇数，注意到选择了这类节点后会交换决策权，所以后手会尽量选择优秀的节点，即能让他比对手拿得更多的节点，即 $h_i - f_i$ 尽可能大的节点。

所以整个游戏的流程至此我们能够确定下来了：先拿第一类节点，然后拿第三类节点。判断一下第三类节点总数的奇偶性，看选完第三类节点后会不会交换决策权，从而看第二类节点的贡献到底是给先手还是后手。

整个遍历流程是 $\mathcal O(n)$ 的复杂度，由于需要我们决策具体哪个第三类节点更优，这里选择使用优先队列，所以总复杂度为 $\mathcal O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define ld long double
#define ui unsigned int
#define ull unsigned long long
#define int long long
#define eb emplace_back
#define pb pop_back
#define ins insert
#define mp make_pair
#define pii pair<int,int>
#define fi first
#define se second
#define power(x) ((x)*(x))
using namespace std;

namespace FastIO
{
    template<typename T=int> inline T read()
    {
        T s=0,w=1; char c=getchar();
        while(!isdigit(c)) {if(c=='-') w=-1; c=getchar();}
        while(isdigit(c)) s=(s*10)+(c^48),c=getchar();
        return s*w;
    }
    template<typename T> inline void read(T &s)
    {
        s=0; int w=1; char c=getchar();
        while(!isdigit(c)) {if(c=='-') w=-1; c=getchar();}
        while(isdigit(c)) s=(s*10)+(c^48),c=getchar();
        s=s*w;
    }
    template<typename T,typename... Args> inline void read(T &x,Args &...args)
    {
        read(x),read(args...);
    }
    template<typename T> inline void write(T x,char ch)
    {
        if(x<0) x=-x,putchar('-');
        static char stk[25]; int top=0;
        do {stk[top++]=x%10+'0',x/=10;} while(x);
        while(top) putchar(stk[--top]);
        if(ch!='~') putchar(ch);
        return;
    }
}
using namespace FastIO;

namespace MTool
{   
    #define TA template<typename T,typename... Args>
    #define TT template<typename T>
    static const int Mod=998244353;
    TT inline void Swp(T &a,T &b) {T t=a;a=b;b=t;}
    TT inline void cmax(T &a,T b) {a=max(a,b);}
    TT inline void cmin(T &a,T b) {a=min(a,b);}
    TA inline void cmax(T &a,T b,Args... args) {a=max({a,b,args...});}
    TA inline void cmin(T &a,T b,Args... args) {a=min({a,b,args...});}
    TT inline void Madd(T &a,T b) {a=a+b>=Mod?a+b-Mod:a+b;}
    TT inline void Mdel(T &a,T b) {a=a-b<0?a-b+Mod:a-b;}
    TT inline void Mmul(T &a,T b) {a=a*b%Mod;}
    TT inline void Mmod(T &a) {a=(a%Mod+Mod)%Mod;}
    TT inline T Cadd(T a,T b) {return a+b>=Mod?a+b-Mod:a+b;}
    TT inline T Cdel(T a,T b) {return a-b<0?a-b+Mod:a-b;}
    TT inline T Cmul(T a,T b) {return a*b%Mod;}
    TT inline T Cmod(T a) {return (a%Mod+Mod)%Mod;}
    TA inline void Madd(T &a,T b,Args... args) {Madd(a,Cadd(b,args...));}
    TA inline void Mdel(T &a,T b,Args... args) {Mdel(a,Cadd(b,args...));}
    TA inline void Mmul(T &a,T b,Args... args) {Mmul(a,Cmul(b,args...));}
    TA inline T Cadd(T a,T b,Args... args) {return Cadd(Cadd(a,b),args...);}
    TA inline T Cdel(T a,T b,Args... args) {return Cdel(Cdel(a,b),args...);}
    TA inline T Cmul(T a,T b,Args... args) {return Cmul(Cmul(a,b),args...);}
    TT inline T qpow(T a,T b) {int res=1; while(b) {if(b&1) Mmul(res,a); Mmul(a,a); b>>=1;} return res;}
    TT inline T qmul(T a,T b) {int res=0; while(b) {if(b&1) Madd(res,a); Madd(a,a); b>>=1;} return res;}
    TT inline T spow(T a,T b) {int res=1; while(b) {if(b&1) res=qmul(res,a); a=qmul(a,a); b>>=1;} return res;}
    TT inline void exgcd(T A,T B,T &X,T &Y) {if(!B) return X=1,Y=0,void(); exgcd(B,A%B,Y,X),Y-=X*(A/B);}
    TT inline T Ginv(T x) {T A=0,B=0; exgcd(x,Mod,A,B); return Cmod(A);}
    #undef TT
    #undef TA
}
using namespace MTool;

inline void file()
{
    freopen(".in","r",stdin);
    freopen(".out","w",stdout);
    return;
}

bool Mbe;

namespace LgxTpre
{
    static const int MAX=100010;
    static const int inf=2147483647;
    static const int INF=4557430888798830399;
    
    int n,x;
    vector<int> G[MAX];
    int siz[MAX],f[MAX];
    priority_queue<pii> q;
    
    inline void mian()
    {
    	read(n);
    	for(int i=2;i<=n;++i) read(x),G[x].eb(i);
    	
    	auto dfs=[&](auto dfs,int now)->void
    	{
    		siz[now]=1; int tot=0,cnt=0;
    		for(auto to:G[now]) dfs(dfs,to),siz[now]+=siz[to],tot^=siz[to]&1;
    		f[now]=1;
    		for(auto to:G[now])
    		{
    			if(siz[to]&1) q.emplace(mp(siz[to]-2*f[to],f[to]));
    			else
    			{
    				if(f[to]<siz[to]-f[to]||(f[to]>siz[to]-f[to]&&(!tot))) f[now]+=f[to];
    				else f[now]+=siz[to]-f[to];
				}
			}
			while(!q.empty()) {++cnt,f[now]+=q.top().se; if(!(cnt&1)) f[now]+=q.top().fi; q.pop();}
		};
		dfs(dfs,1);
		
		write(f[1],'\n');
	}
}

bool Med;

signed main()
{
//  file();
    fprintf(stderr,"%.3lf MB\n",abs(&Med-&Mbe)/1048576.0);
    int Tbe=clock();
    LgxTpre::mian();
    int Ted=clock();
    cerr<<1e3*(Ted-Tbe)/CLOCKS_PER_SEC<<" ms\n";
    return (0-0);
}
```

---

### 题解 4：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-10-13 15:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cbkf80wh

## 题目大意
给定一棵以 $1$ 为根的树，每个节点初始有一个印记，棋子从根开始。  
两人轮流操作：
- 当前节点有印记：拿走印记；
- 否则可以移动到有印记的儿子；
- 没有这样的儿子则回到父亲（根无路可走时结束）。

甲先手，双方都采取最优策略，求甲最终能拿到多少个印记。  
$n \le 2 \times 10^5$。
## Solution
首先看步数，在一个子树内，每条边经过两次，每个点取一次，因此进入的先手和出来的先手可以根据子树大小奇偶性求出。  
然后考虑树 dp。设 $dp_i$ 表示在 $i$ 子树内，不考虑 $i$ 这个点，先手能拿到的印记。然后子树分为大小偶数的和奇数的，大小偶数的我们可以决定要不要，因此优的要，不优的不要，奇数的先后手交替进行，于是先手能拿到排序后的奇数个，最后操作的人必须拿下那些不优的偶数子树。按照这个就能求出每个点的 dp 值。  
时间复杂度 $O(n \log n)$。瓶颈在每个子树内的排序。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define uni unsigned int
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
ll read()
{
    ll k=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(string s){for(char c:s)putchar(c);}
int St[100],Top;
void write(int x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
void write(ll x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
int n;
vector<int> g[200010];
int dp[200010],sz[200010];
void dfs(int x)
{
    sz[x]=1;
    vector<int> vec;
    int sum=0,res=0,num=0;
    for(int y:g[x])
    {
        dfs(y);
        sz[x]+=sz[y];
        sum+=2*dp[y]-sz[y];
        if(sz[y]%2==1)vec.pb(2*dp[y]-sz[y]);
        else
        {
            if(2*dp[y]-sz[y]>=0)res+=2*dp[y]-sz[y];
            else num+=2*dp[y]-sz[y];
        }
    }
    sort(vec.begin(),vec.end(),greater<int>());
    for(int i=0;i<vec.size();i+=2)res+=vec[i];
    if(vec.size()%2==0)res+=num;
    dp[x]=(sz[x]+2*res-sum)/2;
}
int main()
{
    //freopen("two.in","r",stdin);
    //freopen("two.out","w",stdout);
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    n=read();
    for(int i=2;i<=n;++i)g[read()].pb(i);
    dfs(1);
    write(n-dp[1]);
    return 0;
}
```

---

### 题解 5：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：Rainsleep（UID 666796）
- 发布时间：2025-11-18 11:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rbhxl7ir

[cnblog](https://www.cnblogs.com/Rainsheep/p/19231580)

操作的过程是类似 dfs 的过程，这意味着当我们进入一棵大小为奇数的子树时，出来后先后手反转；偶数则不反转。另外，你发现真正能操作的只有选儿子并进入，所以我们考虑对这个 dp，我们设 $dp_u$ 表示 $u$ 子树内 $u$ 先手能获得的最大价值，但棋子一旦落到 $u$ 这棵子树上，先手需要先获得 $u$ 上的金币，所以先获得选儿子权的是后手。那么我们考虑选择一棵子树 $v$，分别对先后手的贡献都是多少。具体来说，当棋子移动到 $v$，$v$ 上的金币依然会被先手拿走，然后依旧后手接着行动，于是先手获得 $dp_v$，后手获得 $sz_v - dp_v$。那么对于一个儿子 $v$，我们还需要考虑出来后是否会反转决策权，那么：
+ 当 $sz_v$ 为偶数，$sz_v - dp_v \ge dp_v$ 时，因为进入该子树再出来并不会改变决策权，并且该子树对后手是正贡献，那么这类子树一定是必选的。
+ 当 $sz_v$ 为偶数，但 $sz_v - dp_v < dp_v$，这样的子树虽然不改变决策权，但是该子树对后手是负贡献，如果不是没得选，后手一定不选。
+ 当 $sz_v$ 为奇数时，出入该子树会改变决策权，那么选完第一类点之后，两个人都想交换决策权把第二类的负贡献点交给对面，所以都会一直选该类点直到选完，而后手一定会选 $sz_v - dp_v - dp_v$ 最大的（即能拉开最大差距的点），于是我们贪心，模拟选点的过程即可。

根据最后的决策权，再把第二类点的贡献加上即可。

```cpp
// 如果命运对你缄默, 那就活给他看。
#pragma GCC optimize(1)
#pragma GCC optimize(2)
#pragma GCC optimize(3)
#pragma GCC optimize("Ofast", "inline", "-ffast-math")
#pragma GCC target("avx,sse2,sse3,sse4,mmx")
#include <bits/stdc++.h>
using namespace std;
typedef long long LL; 
// #define int LL
const int maxn = 1e5 + 10;
int dp[maxn], sz[maxn], n;
vector<int>e[maxn]; 
struct Node {
	int x;
	Node () {}
	Node (int a) { x = a; }
	inline bool operator < (const Node& t) const {
		return sz[x] - dp[x] - dp[x] < sz[t.x] - dp[t.x] - dp[t.x];
	}
}; 
inline void dfs(int u) { 
	// cerr << u << '\n'; 
	sz[u] = 1, dp[u] = 1;
	int s1 = 0, s2 = 0; 
	priority_queue<Node>q;
	for(int v : e[u]) {
		dfs(v), sz[u] += sz[v];
		if(!(sz[v] & 1)) {
			if(sz[v] - dp[v] >= dp[v]) dp[u] += dp[v];
			else s1 += dp[v], s2 += sz[v] - dp[v]; 
		} else {
			q.emplace(v); 
		}
	}
	int r = 1;
	while(q.size()) {
		int v = q.top().x; q.pop();
		if(r) dp[u] += dp[v];
		else dp[u] += sz[v] - dp[v];
		r ^= 1; 
	}
	if(r) dp[u] += s1;
	else dp[u] += s2;
}
signed main() {
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 2; i <= n; ++ i) {
		int x; cin >> x; 
		e[x].emplace_back(i); 
	}
	dfs(1);
	// for(int i = 1; i <= n; ++ i) cerr << dp[i] << ' '; cerr << '\n'; 
	cout << dp[1] << '\n'; 
	return 0;
}
```

---

### 题解 6：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-14 07:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/csi9spie

设 $f(i, 0 / 1)$ 表示在 $i$ 子树中，先手刚刚吃掉了 $i$ 号点的香蕉，此时轮到后手操作，先手 / 后手能吃到的香蕉数。

然后我们要先搞清楚一个问题：从 $i$ 走到 $i$ 的某棵子树，最后回到 $i$ 后，由谁操作。

考虑到：$i$ 的这棵子树每条边都被经过了两次（从上到下一次，从下到上一次），因此边数不影响子树操作数的奇偶性。

由于停留在每个节点都会吃一根香蕉，所以只有子树内节点个数决定了操作数的奇偶性。

如果子树内有偶数个节点，那么 $i$ 下去时谁先行，回到 $i$ 时仍然是谁先行。如果子树内有奇数个节点，那么 $i$ 下去时谁先行，回到 $i$ 时他就变成后走的人。

因此，如果子树内有偶数个节点，相当于后手走完子树回来仍然掌握主动权。反之则将主动权让给先手。

我们将子树分为几类讨论：

1. $sz_x$ 为偶数，且 $f(x, 0) \le f(x, 1)$。
2. $sz_x$ 为偶数，且 $f(x, 0) > f(x, 1)$。
3. $sz_x$ 为奇数。

对于 $1$ 类点，显然后手会全选到。

对于 $2$ 类点，两个人都不想选。

两个人都不想选 $2$ 类点，因此他们会轮流选 $3$ 类点，直到选完为止。最后轮到谁操作谁就会选完所有 $2$ 类点。

接下来考虑 $3$ 类点怎么选。

显然两个人会优先选 $f(x, 1) - f(x, 0)$ 最大的 $3$ 类点，排序之后轮流选即可。

一路转移上去，最后答案为 $f(1, 0)$。

[code](https://atcoder.jp/contests/arc112/submissions/59746825)

---

### 题解 7：我是啥博弈。

- 作者：Staque（UID 592463）
- 发布时间：2026-03-22 19:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lmq4597c

这期神了。

考虑到到一个子树时的后手是谁，谁就是有主动权的，那什么时候才会改变先后手？发现每个边都会经过两次，所以经过一个子树只有节点数是奇数才会改变先后手。

因此往动态规划上想，设 $f_i$ 为到子树 $i$ 的根时，先手能取到的点数，则 $siz_i - f_i$ 为后手取到的。

对其子树分讨，分成三类子树。

1. $siz_v$ 是奇数，则可以改变先后手，因为后手并不希望先手在子树上获得太多优势，所以这一定是按照 $f_v - (siz_v - f_v)$ 从小到大取的。
2. $siz_v$ 是偶数，且 $f_v \geq siz_v - f_v$。此时后手一定不希望先手取到这些优势，所以会博弈到最后，如果 $1$ 类子树有奇数个，则先手会取这些子树，否则后手取。
3. $siz_v$ 是偶数，且 $f_v < siz_v - f_v$。此时后手希望取到这些优势，所以一定会进入这些子树。

至此转移就推完了，需要排序，时间复杂度 $O(n \log n)$。

::::success[AC Code]
```
#include <bits/stdc++.h>

bool MED;
using i64 = long long;
using namespace std;

const int N = 100005;

int n, fa[N], siz[N], f[N];
vector<int> G[N];

inline bool cmp(int x, int y) {
    return f[x] * 2 - siz[x] < f[y] * 2 - siz[y];
}

void dfs(int u) {
    f[u] = 1;
    vector<int> tmp[3];
    for(auto v : G[u]) {
        dfs(v);
        if(siz[v] % 2 == 0) {
            if(f[v] >= siz[v] - f[v]) tmp[2].push_back(v);
            else tmp[1].push_back(v);
        } else tmp[0].push_back(v);
    }
    sort(tmp[0].begin(), tmp[0].end(), cmp);
    int now = 0;
    for(auto v : tmp[0]) {
        now ^= 1;
        f[u] += (now ? f[v] : siz[v] - f[v]);
    }
    for(auto v : tmp[2]) f[u] += (tmp[0].size() & 1 ? siz[v] - f[v] : f[v]);
    for(auto v : tmp[1]) f[u] += f[v];
}

void Main() {
    cin >> n;
    for(int i = 2; i <= n; i++)
        cin >> fa[i], G[fa[i]].push_back(i);
    for(int i = n; i >= 1; i--)
        siz[fa[i]] += (++siz[i]);
    dfs(1);
    cout << f[1] << "\n";
}

bool MST;
signed main() {
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    fprintf(stderr, "%.3lf MB\n", (&MED - &MST) / 1048576.0);
    int TC = 1; while(TC--) Main();
    return 0;
}
```
::::

---

### 题解 8：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-11-20 19:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tyi68wa5

感觉做这个题很好玩啊。

设 $f_i$ 表示先手得到了 $u$ 上的硬币，下一步决策权在后手，然后子树 $u$ 内先手能获得的最大收益。

首先观察到一个性质就是如果 $siz_{i}$ 为奇数那么先后手先取硬币的顺序就不一样了，否则还是原来那个顺序。所以对于一个点先手肯定优先走偶数保证自己占到主导权，并且肯定优先走 $siz_{v}-f_{v}>f_{v}$ 的点获得正收益，而对于 $\le$ 的那些点走了获得负收益还不如走改变先后手的这样还容易有机会让后手吃。

那么奇数的怎么走？你发现走奇数会轮流改变奇偶性，如果每次双方都尽可能扩大自己的话那么最后**相差**没有太大变化，所以我们这个时候就要拉开差距，选择 $siz_{v}-f_{v}-f_{v}$ 尽可能大的，这样我们就能先后手拉开差距。

当然啦，还要处理那些偶数负收益，记录一下奇数操作的先后手对应人，然后最后处理一下。模拟即可，时间复杂度 $O(n\log n)\sim O(n)$。

---

### 题解 9：AT_arc112_c [ARC112C] DFS Game

- 作者：Departure_（UID 544520）
- 发布时间：2025-11-17 19:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w3gsliom

[ARC112C](https://atcoder.jp/contests/arc112/tasks/arc112_c)

注意到，走完一棵子树后，控制移动的人是否改变，由子树大小的奇偶性确定。具体地，我们称 $2\mid siz$ 的子树为不换树，否则为换树。

设走完 $u$ 子树后先手与后手权值差最大为 $f(u)$。初始时 $f(u)=1$，对于每个儿子 $v$：

- 若 $v$ 是换树，将 $f(v)$ 加入换树贡献队列 $q$。
- 若 $v$ 是不换树，
  - 若 $f(v)<0$，**对手一定会先走进这棵子树**，直接 $f(u)\xleftarrow{+} f(v)$。
  - 若 $f(v)\ge 0$，计入剩余不换树贡献 $lst\xleftarrow{+} f(v)$。

处理 $q$ 是容易的，显然从小到大交替取。考虑 $|q|$ 的奇偶性，走完换树后最终持有控制移动权的人，不论对自己优劣都必须取走这个剩余不换树贡献 $lst$。

::::info[code]
```cpp
#include<iostream>
#include<algorithm>
#include<queue>
#include<array>
#include<numeric>
#include<random>
#include<bitset>
#if defined FIO
auto III=freopen("1.in","r",stdin);
auto OOO=freopen("1.out","w",stdout);
#endif
#if defined BUG
#define bug(x...) ({x;void();})
#else
#define bug(x...) ({})
#endif
#define LL long long
#define pb push_back
#define vec vector
#define arr array
#define SIZ(x) (signed)(x).size()
#define ALL(x) begin(x),end(x)
#define RNG(x,l,r) &(x)[l],1+&(x)[r]
#define rep(i,l,r) for(signed i=(l),i##_=(r);i<=i##_;i++)
#define per(i,l,r) for(signed i=(l),i##_=(r);i>=i##_;i--)
template<class U,class L> void tomin(U&x,L&&y){if(y<x)x=y;}
template<class U,class L> void tomax(U&x,L&&y){if(y>x)x=y;}
using namespace std; namespace __{

constexpr int N=1e5+5, INF32=1.01e9;
int n;
vec<int> G[N];
int siz[N],f[N];

void dfs(int u){
	siz[u]=1;
	f[u]=1;
	int lst=0;
	vec<int> ls;
	for(auto v:G[u]){
		dfs(v);
		if(siz[v]%2==0){
			if(f[v]<0) f[u]+=f[v];
			else lst+=f[v];
		}else{
			ls.pb(f[v]);
		}
		siz[u]+=siz[v];
	}
	sort(ALL(ls));
	rep(i,0,SIZ(ls)-1){
		if(i&1) f[u]-=ls[i];
		else f[u]+=ls[i];
	}
	if(SIZ(ls)&1) f[u]-=lst;
	else f[u]+=lst;
}

void main(){
	cin.tie(0)->sync_with_stdio(0);
	// signed cse=0; for(cin>>cse; cse--; clear())
[&](){
	cin>>n;
	rep(i,2,n){ int f; cin>>f; G[f].pb(i); }
	dfs(1);
	cout<<(f[1]+n)/2<<'\n';
}();}}
signed main(){__::main();}

/*
10
1 2 2 2 1 4 1 6 3 
:
4
*/
```
::::

---

### 题解 10：ARC112C 题解

- 作者：Xy_top（UID 637796）
- 发布时间：2023-10-28 13:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zpgf3470

一道简单的有趣分类讨论题。

很容易想到分先后手讨论，如果一个子树内节点的个数为偶数，那么谁操纵当前的节点进入这个子树，出来后继续做选择的还是他，反之也成立。

考虑用 DP 解决这个问题，设 $f_u$ 为以 $u$ 为根的子树，初始决策的人的期望得分，$g_u$ 为初始不决策的那个人的期望得分。当前的人会怎么决策呢，显然他会保留他的决策权，先去选择那些不会反转先后手状态的东西，如果这些东西里有 $v$ 使得 $f_v >g_v$，那么先把它选掉。

接着考虑 $f_v<g_v$ 又不会改变先后手状态的，显然的，选这个相当于先后手没变，反而拉近了决策者和对方的分数差，所以决策者一定不会这么傻，除了没有节点可供选择。

如果会反转先后手状态，那么还是先选 $f_v>g_v$ 的优，这十分显然，还有药选择 $f_v-g_v$ 最大的，使分数差进一步的拉开。

总结如下：

先选择不会改变先后手状态又是 $f_v>g_v$ 的点，然后选择会改变先后手状态的点，最后选择不会改变先后手状态的点又是 $f_v<g_v$ 的点。

过程中还是进行排序贪心。

代码如下：

```cpp
#include <bits/stdc++.h>
#define int long long
#define For(i, a, b) for (int i = (a); i <= (b); i ++)
#define foR(i, a, b) for (int i = (a); i >= (b); i --)
using namespace std;
int n;
int f[100005], g[100005], sz[100005];
//f[u]：从 u 出发，先手的期望得分
//g[u]：从 u 出发，后手的期望得分
vector <int> G[100005];
struct Node {int x, y;};
bool cmp (Node n1, Node n2) {return n1.x - n1.y > n2.x - n2.y;}
void dfs (int u) {
	vector <Node> a[2];
	g[u] = sz[u] = 1;
	for (int v : G[u]) {
		dfs (v);
		sz[u] += sz[v];
		a[sz[v] & 1].push_back ({f[v], g[v]});
	}
	sort (a[0].begin (), a[0].end (), cmp);
	sort (a[1].begin (), a[1].end (), cmp);
	int l0 = 10000000;
	For (i, 0, (int) (a[0].size () ) - 1) {
		if (a[0][i].x >= a[0][i].y) {
			f[u] += a[0][i].x;
			g[u] += a[0][i].y;
		} else {
			l0 = i;
			break;
		}
	}
	bool fi = 1;
	For (i, 0, (int) (a[1].size () ) - 1) {
		if (fi) {
			f[u] += a[1][i].x;
			g[u] += a[1][i].y;
		} else {
			g[u] += a[1][i].x;
			f[u] += a[1][i].y;
		}
		fi = !fi;
	}
	For (i, l0, (int) (a[0].size () ) - 1) {
		if (fi) {
			f[u] += a[0][i].x;
			g[u] += a[0][i].y;
		} else {
			g[u] += a[0][i].x;
			f[u] += a[0][i].y;
		}
	}
}
void solve () {
	cin >> n;
	For (i, 2, n) {
		int x;
		cin >> x;
		G[x].push_back (i);
	}
	dfs (1);
	cout << g[1];
}
signed main () {
	int _ = 1;
//	cin >> _;
	while (_ --) {
		solve ();
		cout << '\n';
	}
	return 0;
}
```

---

### 题解 11：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：fragile_cym（UID 532458）
- 发布时间：2026-10-13 18:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3xqwffl3

[AC 记录](https://atcoder.jp/contests/arc112/submissions/80014894)
# 分析

对于一棵以 $u$ 为根的树，先手毫无疑问先取 $u$ 处的硬币，然后后手选择接下来去哪个子树。

进入一个大小为 $sz$ 的子树后，要进行 $sz+2(sz-1)$ 次操作，如果其为奇数，那么出来后变为先手选择下一个子树，否则后手继续选择下一个子树。

我们考虑进行 DP，由于同时考虑两个人拿的硬币数太麻烦了，可以将问题转为求两个人求得硬币数之差。记 $f_u$ 为在以 $u$ 为根的子树，先手会比后手多拿多少硬币。

那么在先手拿完 $u$ 处的硬币后，后手面对的就是这样一个博弈：有若干个数，其中部分数取完后换对方取（下文称为“第一类数”，部分数取完后继续自己取（下文称为“第二类数”，最大化自己的总数减去对方的总数。

对于第二类数，其中的正数毫无疑问一开始就取完，其中的负数肯定到没有别的可取了再取。那么我们可以轻易的看出策略：先把第二类的正数取完，然后俩人从大到小轮流取第一类，最后取剩下的第二类。

那么我们只需每次 DFS 到节点 $u$ 后，将其大小为偶数的子树中 $-f_v$ 为负数和正数的 $v$ 分别求和，将大小为奇数的子树按 $-f_v$ 从大到小排序，记为序列 $a$，并将负数的和接在 $a$ 末尾，然后答案即为正数之和 $+a_1-a_2+a_3-a_4\cdots$。（这里用 $-f_v$ 是因为我们是在后手的视角下进行这个游戏的，而进入下一个子树后会变为先手进行操作，所以带来的硬币之差为 $-f_v$）最后 $f_u = 1-$ 上面算式的结果。

最后的答案为 $\frac{n+f_1}{2}$。

# AC 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N = 200010;
int n,p[N];
vector<int> e[N];
int sz[N];
void dfs1(int u){
    sz[u] = 1;
    for(auto v : e[u]){
        dfs1(v);
        sz[u] += sz[v];
    }
}
int f[N];
int arr_odd[N],top;
void dfs2(int u){
    for(auto v : e[u]){
        dfs2(v);
    }
    top = 0;
    int sum_even_neg = 0,sum_even_pos = 0;
    for(auto v : e[u]){
        if(sz[v]%2==1) arr_odd[++top] = -f[v];
        else{
        	int a = -f[v];
        	if(a>0) sum_even_pos += a;
        	else sum_even_neg += a;
		}
    }
    sort(arr_odd+1,arr_odd+top+1,greater<int>());
    f[u] = sum_even_pos;
    for(int i = 1;i <= top;i++){
        if(i%2==1) f[u] += arr_odd[i];
        else f[u] -= arr_odd[i];
    }
    if(top%2==1) f[u] -= sum_even_neg;
    else f[u] += sum_even_neg;
    f[u] = 1-f[u];
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin>>n;
    for(int i = 2;i <= n;i++){
        cin>>p[i];
        e[p[i]].push_back(i);
    }
    dfs1(1);
    dfs2(1);
    cout<<(n+f[1])/2<<'\n';
}
```

---

### 题解 12：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：_114514eggy_（UID 1258015）
- 发布时间：2026-10-13 15:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qns7wbp8

这道题目是一道典型的树形动态规划，分析奇偶性发现偶数子树大小是美味的，奇数子树大小虽然美味但是下一个就不是我吃了，于是分开讨论即可，代码还是很好写的。
## 代码
```cpp
//耍起
#include<bits/stdc++.h>
using namespace std;
#define int long long
vector<int>v[200010];
int dp[200010],sz[200010];
void dfs(int x,int _1987)
{
    priority_queue<pair<int,int>>q;
    dp[x]=sz[x]=1;
    int sum = 0,sun = 0;
    for(auto s:v[x])
    {
        if(s==_1987)
            continue;
        dfs(s,x);
        sz[x]+=sz[s];
    }
    for(auto s:v[x])
    {
        if(s==_1987)
            continue;
        if(sz[s]%2==0)
        {
            if(2*dp[s]<sz[s]||sz[x]%2==1)
            {
                dp[x]+=dp[s];
            }
            else
            {
                dp[x]+=sz[s]-dp[s];
            }
        }
        else
        {
            q.push({sz[s]-dp[s]*2,dp[s]});
        }
    }
    while(!q.empty())
    {
        sun++;
        if(sun%2==0)
        {
            dp[x]+=q.top().first+q.top().second;
        }
        else
        {
            dp[x]+=q.top().second;
        }
        q.pop();
    }
}
signed main()
{
    freopen("耍起.in","r",stdin);
    freopen("耍起.out","w",stdout);
    int a;
    cin>>a;
    for(int i = 2;i<=a;i++)
    {
        int x;
        cin>>x;
        v[x].push_back(i);
        v[i].push_back(x);
    }
    dfs(1,0);
    cout <<dp[1];
    return 0;
}
```

---

### 题解 13：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fq1015tb

记 $f(i)$ 表示 $i$ 的子树内（不包含 $i$）都放有硬币此时先手可以比后手多获得的硬币数。

我们注意到，在往下时先后手不会交换，而往上则会交换。

进一步分析，如果一个子树的 $sz$ 为偶数，则进入之后，再次回来的时候先后手不变；否则，先后手交换。

那么，先手在点 $i$ 肯定要考虑先让后手拿到尽可能少的硬币，然后再变成捡硬币的一方。

我们可以考虑先走 $f(j)\le 0$ 的偶子树，阴后手一手，然后剩下还有奇子树，就是两个人轮流给对方最小的，最后就再开剩下的偶子树，都归某一个人。

于是，我们可以快速求出偶子树的 $f(i)$ 贡献给谁，然后奇子树的需要排个序才能确定。

复杂度 $O(n\log n)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define pii pair<int,int>
#define x first
#define y second
const int N=100050;

namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
};using namespace Fastio;

int n,h[N],e[N],ne[N],idx=1,f[N];
inline void add(int a,int b) {e[idx]=b,ne[idx]=h[a],h[a]=idx++;}

int sz[N];

void dfs(int u,int fa){
    sz[u]=1;f[u]++;
    vector <int> V;
    int son=0;
    for (int i=h[u];i;i=ne[i]){
        int v=e[i];
        if (v^fa){
            dfs(v,u),sz[u]+=sz[v];
            if (sz[v]&1) son++,V.push_back(f[v]);
            else {
                if (f[v]<=0) f[u]+=f[v];
            }
        }
    }
    for (int i=h[u];i;i=ne[i]){
        int v=e[i];
        if (v^fa){
            if (sz[v]%2==0&&f[v]>0){
                if (son&1) f[u]-=f[v];
                else f[u]+=f[v]; 
            }
        }
    }
    sort(V.begin(),V.end());
    int o=0;
    for (int i:V){
        if (o&1) f[u]-=i;else f[u]+=i;
        o^=1;
    }
}

signed main(){
    n=read();
    for (int i=2;i<=n;i++) add(read(),i);
    dfs(1,0);
    printf("%d\n",(n+f[1])/2);
    return 0;
}
```
:::

---

### 题解 14：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：折雾赴海（UID 1690315）
- 发布时间：2026-09-24 20:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c3fco7h5

是不是，这个题不是很难。一开始读错题了，后来发现题意重点在于：进入子树的不是这个子树的先手，并且两人拿硬币的过程类似 DFS，只有一个子树走完了才会去下一个。明确这一点后，很自然的就可以想到 DP，这种博弈题目的经典方法是用差值考虑（但是这个题直接定义最值也能做我糖了qwq），我们定义 $f_u$ 表示在 $u$ 子树拿走 $u$ 硬币的人拿到的硬币数和对手拿到的硬币数的差值，答案即为 $\frac{f_1+n}{2}$。考虑一个儿子 $v$ 对 $u$ 有什么贡献，我们称拿走 $u$ 硬币的人为 Alice，他的对手叫 Bob，考虑一开始形式必然为：
- Alice 拿走 $u$。
- Bob 去到 $v$。
- Alice 继续拿 $v$。

因此这种情况下 $v$ 子树对两人差值的影响就是 $f_v$，更本质来说，如果是 Bob 先进入 $v$，则有 $f_v$ 的贡献，类似，如果 Alice 先进入 $v$，则有 $(-f_v)$ 的贡献。

考虑什么对两人进入先后是有影响的，显然是操作次数的奇偶性，具体的：要取 $sz_v$ 次硬币，同时每条边都要走两次，并且还有从 $v$ 回 $u$ 和 $u$ 到 $v$，共 $3sz_v$ 次，乘 $3$ 不影响奇偶性，故与 $sz_v$ 有关。我们分类讨论：
1. $sz_v$ 偶数且 $f_v<0$，对选择它的人有利，而且选择权不变。
2. $sz_v$ 偶数且 $f_v\ge 0$，对选择它的人不利，而且选择权不变。
3. $sz_v$ 奇数，选完之后选择权交换。



我们考虑一些具体的转移决策，一开始是 Bob 选择 $v$，那么 Alice 下一步就会拿到 $f_v$，因此他一定会选择 $f_v$ 最小的 $v$，就会先把 $1$ 类点选完，所以将 $1$ 类点的 $f_v$ 全部加入 $f_u$。考虑后续的 $3$ 类点的翻转，Bob 选 $v$ 还是一样的，同样，如果这一步是 Alice 决策，也会选择最小的 $f_v$，避免 Bob 拿太大的，因此这部分的贡献就是将 $f_v$ 排序后加减交替并求和。选 $2$ 类点对当前决策人没好处，他必然不会现在选，两人不断推脱，$2$ 类就是最后选的了，判断一下 $3$ 类点的奇偶性再加入这部分贡献即可。初始化就是 $f_u$ 一开始拿到 $u$ 上的硬币，即初始化为 $1$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=100005;
struct edge{
    int to,nxt;
}e[N];
int hd[N],tot;
int sz[N],f[N],a[N];
void add(int x,int y){
    e[++tot]={y,hd[x]},hd[x]=tot;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin>>n;
    for(int i=2,x;i<=n;i++)cin>>x,add(x,i);
    for(int u=n;u;u--){// 因为 p_v<v 直接遍历就能做
        sz[u]=1;
        int x=0,y=0,c=0;
        for(int i=hd[u];i;i=e[i].nxt){
            int v=e[i].to;
            sz[u]+=sz[v];
            if (sz[v]&1)a[++c]=f[v];
            else if (f[v]<0)x+=f[v];
            else y+=f[v];
        }
        sort(a+1,a+c+1);
        f[u]=1+x;
        for(int i=1;i<=c;i++){
            if (i&1)f[u]+=a[i];
            else f[u]-=a[i];
        }
        if (c&1)f[u]-=y;
        else f[u]+=y;
    }
    cout<<(n+f[1])/2<<"\n";
}
```

---

### 题解 15：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：deepthinker（UID 1017740）
- 发布时间：2026-09-01 17:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5yy4n80s

# [ARC112C] DFS Game 题解
省流：很有思维含量的 dp 题。
## 思路

设 $f_v$ 表示：当棋子到达 $v$ 且 $v$ 上有硬币时，当前操作者在 $v$ 的子树内最终能获得的硬币数。

设 $sz_v$ 表示以 $v$ 为根的子树大小。

对于节点 $v$，当前操作者先拿走 $v$ 上的硬币，之后轮到另一个人在 $v$ 上选择子节点移动。因此我们需要计算：在 $v$ 无硬币时，当前选择子节点的人能从所有子节点子树中获得多少硬币，记为 $R$。

那么有：

$$
f_v = sz_v - R
$$

因为 $v$ 子树内除 $v$ 外的硬币总数为 $sz_v-1$，若选择子节点的人获得 $R$，则拿 $v$ 硬币的人获得 $sz_v-R$。

---

我们现在考虑某个子节点 $u$：

- 进入 $u$ 时，拿 $u$ 硬币的人是选择子节点者的对手。
- 因此选择者从 $u$ 子树中获得 $a = sz_u - f_u$，对手获得 $f_u$。
- 若 $sz_u$ 为偶数，处理完 $u$ 后选择权不变；
- 若 $sz_u$ 为奇数，处理完 $u$ 后选择权交换。

因为偶数子节点不会改变选择权，所以当前选择者一定先拿走所有偶数子节点的 $a$。

对于奇数子节点，双方会轮流选择。对于奇数子节点 $u$，设

$$
d_u = 2a - sz_u
$$

$d_u$ 表示选择该子节点的人相对于对手的净收益。

双方都会优先选择 $d_u$ 大的奇数子节点。因此将所有奇数子节点按 $d_u$ 降序排序，当前选择者取第 $1,3,5,\dots$ 个，对手取第 $2,4,6,\dots$ 个。

累加即可得到 $R$。

然后直接 dp 即可。

---

### 题解 16：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：zhengpie（UID 677078）
- 发布时间：2026-02-23 23:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ubv39u4b

### 思路

看到这种类似于“树上游戏/博弈”的题目，不难想到树形 dp。

状态是容易设计的。考虑记 $f_i$ 表示在 $i$ 为根的子树上，先手拿到了点 $i$ 上的硬币，在这颗子树上先手能得到的最大收益。

首先手玩一下数据，不难发现一个事实：如果一个节点有**奇数个子树大小为奇数的子节点**，此时全部结算完退出该子树时的控制权会变化，否则不变。采用归纳法很容易证明，这里就不赘述了。

考虑 dp 的转移。转移显然与控制权的转化有关。此时，有两种子节点：

- 遍历该子树结束后，控制权不转换。对于这类节点，显然考虑比较该子树的根节点的先手在这颗子树上的利益与该子树的根节点的后手在这颗子树上的利益。不妨设能够使得前者大于等于后者的子节点为 I 类子节点，反之设为 II 类子节点。

- 遍历该子树结束后，控制权转换。对于这类节点，不妨称其为 III 类子节点。

注意到一个重要的细节：$f_i$ 表示**先手**取走 $i$ 上的硬币后的操作情况，那么此时是轮到**后手**操作。

后手显然会把 I 类子节点全部取完，因为这些点对他百利而无一害。

II 类点显然不会优先被取走。因为取走 II 类点后对手赚的更多。

于是在后手取完所有的 I 类点后，双方开始轮流取 III 类点，直至 III 类点取完后，就只剩 II 类点了。所以此时的先手只好把 II 类点全部取完。

那么对于 I 类点与 II 类点的控制权都已经确定了，只需确定 III 类点的决策顺序。显然贪心按照先手取得的利益排序后取就可以了。

---

### 题解 17：AT_arc112_c [ARC112C] DFS Game

- 作者：Beihai_Jiang（UID 359354）
- 发布时间：2025-11-19 22:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wqwb78wu

# AT_arc112_c [ARC112C] DFS Game

[C - DFS Game](https://atcoder.jp/contests/arc112/tasks/arc112_c?lang=en)

## Description

Takahashi 和 Aoki 在一棵有根树上轮流操作，Takahashi 先手。初始所有节点上都有一个硬币，从根节点 $1$ 出发。对于一次操作，如果当前节点有硬币，获得该硬币，否则，向一个有硬币的子节点移动，如果没有，向父节点移动。双方采取最优策略最大化自己获得的硬币数，求 Takahashi 最多获得多少硬币。

## Solution

设 $dp_u$ 为获得 $u$ 节点上硬币的人在以 $u$ 为根的子树内获得的最多硬币数。

在获得完 $u$ 上的硬币后，下一个人会选择 $u$ 的一个儿子 $v$ 走。其中，有的儿子的子树走完后先后手会变，有的不会。形式化地， $sz_v$ 为奇数的会变先后手。

贪心地，先手的人肯定会优先走 $sz_v$ 为偶数的儿子中，先手收益比后手多的儿子，即 $sz_v-dp_v>dp_v$。然后对于 $sz_v$ 为奇数的儿子，按照先手比后手获得的多的硬币数排序，即 $sz_v-dp_v-dp_v$，双方轮流选择。最后是先手的将剩下的 $sz_v$ 为偶数的儿子全选。
:::::info[code]

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+5;
int n;
vector<int> e[N];
int sz[N],dp[N];
void dfs(int u,int fa){
	for(int v : e[u]){
		if(v==fa) continue;
		dfs(v,u);
		sz[u]+=sz[v];
	}
	sz[u]++;
}
void solve(int u,int fa){
	priority_queue<pair<int,int>> q;
	vector<int> temp;
	for(int v : e[u]){
		if(v==fa) continue;
		solve(v,u);
		if(sz[v]&1){
			q.push({sz[v]-dp[v]-dp[v],v});
		}
		else{
			if(sz[v]-dp[v]>dp[v])
				dp[u]+=dp[v];
			else
				temp.push_back(v);
		}
	}
	int tot=0;
	if(q.size()&1){
		for(int v : temp)
			dp[u]+=sz[v]-dp[v];
	}
	else{
		for(int v : temp)
			dp[u]+=dp[v];
	}
	while(!q.empty()){
		auto p=q.top();
		q.pop();
		int v=p.second;
		if((++tot)&1)
			dp[u]+=dp[v];
		else
			dp[u]+=sz[v]-dp[v];
	}
	dp[u]++;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=2;i<=n;i++){
		int fa;
		cin>>fa;
		e[fa].push_back(i);
		e[i].push_back(fa);
	}
	dfs(1,0);
	solve(1,0);
	cout<<dp[1];
	return 0;
}
```
:::::

---

### 题解 18：题解：AT_arc112_c [ARC112C] DFS Game

- 作者：TLE_AK（UID 788951）
- 发布时间：2024-09-23 23:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nbbtvd7t

一种或许更顺畅的思路？
### 题意
给一棵树与一颗在 $1$ 号点的棋子，alice 与 bob 轮流进行操作（设棋子在 $u$ 号节点）：
- 若 $u$ 号节点没有标记，$u$ 号节点打上标记并为操作者加一分。
- 否则，若 $u$ 号节点有没标记的儿子，可以选择一个转移。
- 否则，返回父亲，若此时 $u$ 已经为根，游戏结束。
## 思路
由于操作仅在选择去哪个儿子的时候是自由的，不如设选择去儿子的那方为先手，什么情况下先后手产生改变。

很容易发现，仅当去的儿子子树为奇数时才会变先后手，同时子树的结果不会被父亲改变。  
设 $dp_{i}$ 表示节点 $i$ 的子树内先手最多取到多少香蕉，$size_{i}$ 表示节点 $i$ 子树大小。  
有转移方程： 
- 当 $sz_v$ 为偶数，$dp_{v}>size_v-dp_{v}$，此时先手必定选择（反正先后不变）
- 当 $sz_v$ 为偶数，$dp_{v}<size_v-dp_{v}$，此时先手必定不选择（除非只能选这个，理由同上）
- 当 $sz_v$ 为奇数，此时选择 $dp_{v}-(size_{v}-dp_{v})$ 最大的节点，因为此时等同于一个零和博弈（更容易拉出差距），所以选这种。
然后 dp 时对儿子以 $dp_{v}-(size_{v}-dp_{v})$ 为关键字排序，其余直接计算即可。
### 代码
```
#include<bits/stdc++.h>
using namespace std;

namespace acac
{
	int dp[100010],sz[100010];
	
	struct node
	{
		int id,val;
	};
	
	bool cmp(node a,node b)
	{
		return a.val>b.val;
	}
	
	struct edge
	{
		int to,ne;
	}e[200010];
	int H[100010];
	int cnt;
	
	void add(int a,int b)
	{
		e[++cnt].to=b;
		e[cnt].ne=H[a];
		H[a]=cnt;
	}
	
	void dfs(int u,int fa)
	{
		sz[u]=1;
		vector<node>q;
		int bad=0,all=0;
		for(int i=H[u];i;i=e[i].ne)
		{
			int v=e[i].to;
			if(v==fa)continue;
			dfs(v,u);
			sz[u]+=sz[v];
			if(sz[v]&1)q.push_back({v,dp[v]*2-sz[v]});
			else if(sz[v]-dp[v]<dp[v])dp[u]+=dp[v];
			else bad+=dp[v],all+=sz[v];
		}
    //排序
		sort(q.begin(),q.end(),cmp);
    //先轮流选
		bool tf=1;
		for(int i=0;i<q.size();i++)
		{
			int v=q[i].id;
			if(tf)dp[u]+=dp[v];
			else dp[u]+=sz[v]-dp[v];
			tf^=1;
		}
    //处理第2种情况
		if(tf)dp[u]+=bad;
		else dp[u]+=all-bad;
	}

	int main()
	{
		int n;
		scanf("%d",&n);
		for(int i=2;i<=n;i++)
		{
			int a;
			scanf("%d",&a);
			add(a,i),add(i,a);
		}
		dfs(1,0);
        //贡献取反
		cout<<n-dp[1];
		return 0;
	}
}

int main()
{
	acac::main();
	return 0;
}
```

---

