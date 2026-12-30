# AT_arc215_e [ARC215E] CNOT Party

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc215_e

## 题目描述

给定两个长度为 $N$ 的二进制字符串 $A = A_1 A_2 \ldots A_N$ 和 $B = B_1 B_2 \ldots B_N$。

你可以进行 $M$ 种不同类型的操作。第 $i$ 种操作由一对整数 $(x_i, y_i)$ 表示，$1 \le x_i, y_i \le N$。当 $A_{x_i} = 1$ 时，该操作会将 $A_{y_i}$ 的值翻转（$0$ 变为 $1$，$1$ 变为 $0$）。允许 $x_i = y_i$。这里“翻转”是指将 $0$ 变为 $1$，将 $1$ 变为 $0$。

请判断是否有办法最多通过 $2N$ 次上述操作，将 $A$ 变为与 $B$ 完全相同的字符串。如果可以，请构造出一种可行方案。

共有 $T$ 组测试数据，请分别解决每一组。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  $\text{case}_1$  $\text{case}_2$  $\vdots$  $\text{case}_T$

每组测试数据格式如下：

> $N$  $A$  $B$  $M$  $x_1$  $y_1$  $x_2$  $y_2$  $\vdots$  $x_M$  $y_M$

## 输出格式

按顺序输出 $T$ 组测试数据的答案。

对于每组测试，如果不存在符合要求的操作序列，输出一行 `-1`。

如果存在一种可行操作方式，假设总共进行了 $K$ 次操作，分别选择了第 $C_1, C_2, \ldots, C_K$ 种操作，则输出：

> $K$  $C_1$  $C_2$  $\ldots$  $C_K$

其中 $K$ 不超过 $2N$，且在进行第 $i$ 次操作时，不能使 $A_{x_i}=0$。

## 样例

### 样例输入 #1

```text
3
4
0100
1010
4
1 2
2 1
2 3
4 3
2
10
01
1
1 2
2
01
00
3
1 1
1 2
2 1
```

### 样例输出 #1

```text
3
2 3 1
-1
3
3 2 1
```

## 提示

### 样例解释 1

对于第一组测试，操作如下：

- 初始 $A = 0100$。
- 执行第 $2$ 次操作，$A = 1100$。
- 执行第 $3$ 次操作，$A = 1110$。
- 执行第 $1$ 次操作，$A = 1010$。

对于第二组测试，无论如何操作，也无法使 $A_1$ 变为 $0$。

注意，如第三组测试所示，允许 $x_i = y_i$。

### 约束条件

- $1 \le T \le 2\times 10^5$
- $1 \le N \le 2\times 10^5$
- $1 \le M \le 2\times 10^5$
- $A$ 与 $B$ 均为长度为 $N$ 的二进制串。
- $A \neq B$
- $1 \le x_i \le N$  ($1 \le i \le M$)
- $1 \le y_i \le N$  ($1 \le i \le M$)
- 所有测试数据中 $N$ 与 $M$ 之和不超过 $2 \times 10^5$。
- $T, N, M, x_i, y_i$ 均为整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_arc215_e [ARC215E] CNOT Party

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-02-25 10:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3hk9a1if

## 题意

给定两个 $01$ 串 $A,B$ 和 $m$ 种操作，每种操作形如当 $A_{x_i}=1$ 时可以翻转 $A_{y_i}$，构造一种长度不超过 $2N$ 的操作方案使得 $A=B$，无解输出 $-1$。

## Solution

由于有 $2N$ 次操作，不难想到类似 DFS 的方式进行构造。

首先我们根据限制连边，即 $x_i\rightarrow y_i$，可以得到一个有向图，我们再将它进行 SCC 缩点，可以得到一个 DAG。我们称一个强联通分量为一个连通块，然后我们分类讨论一下。

+ 若能到达当前联通块（包括本身）的所有联通块内都不包含 $1$，则无论如何当前连通块显然不能进行任何操作，则若存在一个 $B_i=1$ 就无解，否则完全不需要动它。
+ 若当前连通块包含 $1$，且能到达当前连通块的所有连通块都是全 $0$，则由于一旦操作就要求 $A_{x_i}=1$，因此除非存在一个 $x_i=y_i$，否则这个连通块内总是存在一个 $1$，如果此时所有 $B_i=0$ 则无解。
+ 否则可以证明其他情况都有解。我们可以以包含 1 的那个连通块开始拓展把下面的所有连通块内的点全部赋值成 $1$，这里最多只会用到 $N-1$ 步。

  然后再在最顶部的连通块内找到一个 $B_i=1$ 的点，若没有，就一定存在一个 $i$ 使得存在一个操作为 $x_j=y_j=i$，我们也可以找到这个点。

  我们以找到的这个点 $i$ 为根 DFS 出一棵生成树，设当前点为 $u$，我们以如下方式进行构造。

  - 若 $B_u=1$ 我们不需要对它操作，直接继续构造它的子树。
  - 若 $B_u=0$ 则我们先对其子树构造完了之后再对它和它的父亲进行一次操作，使它变成 $0$。

  现在唯一的问题就是根不能操作，然而由于我们找到的根要么 $B_i=1$ 不需要操作，要么存在 $x_j=y_j=i$ 自己再和自己操作一次即可。容易发现这一步也只需要 $N$ 次操作。

因此我们通过不超过 $2N$ 次操作解决了这道题。

注意多测有一大堆东西要清零。

::::success[Code]
```cpp
const int N=2e5+5;
int dfn[N],low[N],stk[N],top,scc[N],sc,dfncnt,n,m,deg[N],T;
char a[N],b[N];
vector<int>g[N],s[N],ans;
struct edge{
	int v,id;
};
vector<edge>e[N];
bool in_stack[N],ck1[N],ck2[N],vis[N],ck3[N],ok[N],vis2[N],wn[N],ck4[N];
void Tarjan(int u){
	dfn[u]=low[u]=++dfncnt;
	in_stack[u]=1;
	stk[++top]=u;
	for(auto E : e[u]){
		int v=E.v;
		if(!dfn[v]){
			Tarjan(v);
			low[u]=min(low[u],low[v]);
		}
		else if(in_stack[v])
			low[u]=min(low[u],low[v]);
	}
	if(dfn[u]==low[u]){
		++sc;
		do{
			in_stack[stk[top]]=0;
			scc[stk[top]]=sc;
			s[sc].push_back(stk[top]);
		}while(stk[top--]!=u);
	}
}
void init(){
	ans.clear();
	dfncnt=top=sc=0;
	for(int i=1;i<=n;++i){
		e[i].clear(),g[i].clear(),s[i].clear();
		dfn[i]=low[i]=scc[i]=deg[i]=in_stack[i]=ck1[i]=ck2[i]=ck3[i]=ck4[i]=vis[i]=ok[i]=vis2[i]=wn[i]=0;
	}
}
void dfs3(int u){
	ck3[u]=1;
	for(auto v : g[u])
		if(!ck3[v])dfs3(v);
}
void full(int u){
	vis[u]=1;
	for(auto E : e[u]){
		int v=E.v;
		if(ok[scc[v]]||vis[v])continue;
		if(a[v]=='0')ans.push_back(E.id),a[v]='1';
		full(v);
	}
}
void mk(int u,int rt){
	vis2[u]=1;
	for(auto E : e[u]){
		int v=E.v;
		if(ok[scc[v]]||vis2[v])continue;
		mk(v,rt);
		if(v!=u&&a[v]=='1'&&b[v]=='0')ans.push_back(E.id),a[v]='0';
	}
	if(wn[u]&&b[u]=='0'&&u==rt)
		for(auto E : e[u]){
			int v=E.v;
			if(v==u){
				ans.push_back(E.id),a[v]='0';
				break;
			}
		}
}
void solve(){
	scanf("%d%s%s%d",&n,a+1,b+1,&m);
	init();
	for(int i=1,u,v;i<=m;++i){
		scanf("%d%d",&u,&v);
		if(u==v)wn[u]=1;
		e[u].push_back({v,i});
	}
	for(int i=1;i<=n;++i)
		if(!dfn[i])
			Tarjan(i);
	for(int i=1;i<=n;++i){
		if(a[i]=='1')ck1[scc[i]]=1;
		if(b[i]=='1')ck2[scc[i]]=1;
		if(wn[i])ck4[scc[i]]=1;
	}
	for(int i=1;i<=n;++i)
		for(auto E : e[i]){
			int v=E.v;
			if(scc[v]!=scc[i])
				g[scc[i]].push_back(scc[v]),deg[scc[v]]++;
		}
	for(int i=1;i<=sc;++i)
		if(ck1[i])
			for(auto v : g[i])
				if(!ck3[v])dfs3(v);
	for(int i=1;i<=sc;++i){
		if(ck3[i])continue;
		if((!ck1[i]&&ck2[i])||(ck1[i]&&!ck4[i]&&!ck2[i])){
			puts("-1");
			return;
		}
	}
	for(int i=1;i<=sc;++i)
		if(!ck3[i]&&ck1[i]){
			for(auto v : s[i])
				if(a[v]=='1'){
					full(v);
					break;
				}
			for(auto v : s[i])
				if(b[v]=='1'||wn[v]){
					mk(v,v);
					break;
				}
		}
	printf("%d\n",(int)ans.size());
	for(auto v : ans)printf("%d ",v);
	puts("");
}
```

::::

---

### 题解 2：题解：AT_arc215_e [ARC215E] CNOT Party

- 作者：LiaoYF（UID 633466）
- 发布时间：2026-07-17 14:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e1jo8um5

## 做法

因为只有 $A_x=1$ 能操作，所以先跑一个 BFS，将尽量多的位变成 $1$（变成 $1$ 之后也可以再变回去，肯定是更优的），剩下的还是 $0$ 的位无论怎么操作也是 $0$ 了，直接删掉，如果 $B$ 上面是 $1$ 的话就无解。

然后，连边 $x\to y$，可以得到一个有向图。考虑建一个生成树来构造操作。

对于一个外向生成树，从下往上构造操作即可造出任何想要的序列，即先完成子节点子树里面的操作，再用连向子节点的边调整子节点。但是如果根节点没有连自环的话那么它一定是 $1$。

于是我们先把原来的 DAG 缩 SCC，然后从所有入度为 $0$ 的 SCC 中，选择一个 $B_u=0$ 的 $u$，或者连了自环的点，DFS 一遍（不走以前访问过的点），这样可以得到一个包含所有点的生成森林。如果找不到满足要求的根就无解，否则按照上面所说构造即可。

第一部分最多 $N$ 步，第二部分每个点最多被调整 $1$ 次，也是最多 $N$ 步。所以不会超过 $2N$ 步。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define ll long long
#define ull unsigned long long
#define pii pair<ll,ll>
#define fi first
#define se second
#define i128 __int128
#define ALL(x) x.begin(),x.end()
#define popcount(x) __builtin_popcountll(x)
#ifdef LOCAL
#include "debug.h"
#else
#define debug(...) 42
#endif
using namespace std;
const ll INF=1e18;
const int N=200005;
const int MOD1=1e9+7,MOD2=998244353;
const int MOD=MOD1;
int n,m;
int a[N],b[N];
vector<pii> G[N];
bool vis[N];
bool del[N];
vector<int> ans;
bool instk[N];
int low[N],dfn[N],tot;
stack<int> stk;
int scc[N],cntscc;
vector<int> vecscc[N];
void tarjan(int u){
    if(del[u])return;
    low[u]=dfn[u]=++tot;
    stk.push(u);
    instk[u]=1;
    vis[u]=1;
    for(auto [v,id]:G[u]){
        if(del[v])continue;
        if(!vis[v]){
            tarjan(v);
            low[u]=min(low[u],low[v]);
        }else if(instk[v]){
            low[u]=min(low[u],dfn[v]);
        }
    }
    if(low[u]==dfn[u]){
        cntscc++;
        while(stk.top()!=u){
            int t=stk.top();
            vecscc[cntscc].push_back(t);
            instk[t]=0;
            scc[t]=cntscc;
            stk.pop();
        }
        instk[u]=0;
        scc[u]=cntscc;
        vecscc[cntscc].push_back(u);
        stk.pop();
    }
}
int indeg[N];
void dfs(int u){
    vis[u]=1;
    for(auto [v,id]:G[u]){
        if(vis[v])continue;
        dfs(v);
        if(b[v]==0){
            a[v]^=1;
            ans.push_back(id);
        }
    }
}
int c[N];//自环
void solve_(){
    cin>>n;
    tot=cntscc=0;
    for(int i=1;i<=n;i++){
        G[i].clear();
        vis[i]=0;
        indeg[i]=0;
        vecscc[i].clear();
        del[i]=0;
        c[i]=0;
    }
    ans.clear();
    for(int i=1;i<=n;i++){
        char c;
        cin>>c;
        a[i]=c-'0';
    }
    for(int i=1;i<=n;i++){
        char c;
        cin>>c;
        b[i]=c-'0';
    }
    cin>>m;
    for(int i=1;i<=m;i++){
        int u,v;
        cin>>u>>v;
        G[u].push_back({v,i});
        if(u==v){
            c[u]=i;
        }
    }
    queue<int> q;
    for(int i=1;i<=n;i++){
        if(a[i]==1){
            q.push(i);
            vis[i]=1;
        }
    }
    while(!q.empty()){
        int u=q.front();
        q.pop();
        vis[u]=1;
        for(auto [v,id]:G[u]){
            if(a[v]==0){
                a[v]=1;
                ans.push_back(id);
            }
            if(!vis[v]){
                vis[v]=1;
                q.push(v);
            }
        }
    }
    for(int i=1;i<=n;i++){
        //debug(i,a[i]);
        if(b[i]==1&&a[i]==0){
            cout<<"-1\n";
            return;
        }
        if(a[i]==0){
            del[i]=1;
        }
    }
    for(int i=1;i<=n;i++){
        vis[i]=0;
    }
    for(int i=1;i<=n;i++){
        if(del[i])continue;
        if(!vis[i]){
            tarjan(i);
        }
    }
    //debug(cntscc);
    for(int i=1;i<=n;i++){
        if(del[i])continue;
        for(auto [v,id]:G[i]){
            if(del[v])continue;
            if(scc[i]!=scc[v]){
                //debug(i,v,scc[i],scc[v]);
                indeg[scc[v]]++;
            }
        }
    }
    for(int i=1;i<=n;i++){
        vis[i]=0;
    }
    for(int i=1;i<=cntscc;i++){
        if(!indeg[i]){
            int x=0;
            for(auto v:vecscc[i]){
                if(del[v])continue;
                if(b[v]==1||c[v]){
                    x=v;
                    break;
                }
            }
            if(!x){
                cout<<"-1\n";
                return;
            }
            dfs(x);
            if(c[x]&&b[x]==0){
                ans.push_back(c[x]);
                a[x]^=1;
            }
        }
    }
    cout<<ans.size()<<"\n";
    for(auto i:ans){
        cout<<i<<" ";
    }
    cout<<"\n";
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int testcase,multitest=1;
    if(multitest)cin>>testcase;
    else testcase=1;
    while(testcase--){
        solve_();
    }
    return 0;
}
```

---

### 题解 3：题解：AT_arc215_e [ARC215E] CNOT Party

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-06-04 20:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e1tjowm9

本篇题解主要“翻译”并拓展证明一下这个属实简略但做法精妙的[官方题解](https://atcoder.jp/contests/arc215/editorial/16382)。
:::info[中文翻译]

对于操作 $(x, y)$，如果 $x \neq y$，则该操作是可逆的，且其逆操作就是它本身。因此，如果按顺序对字符串 $T$ 应用可逆操作 $i_1, i_2, \ldots, i_k$ 得到了字符串 $T'$，那么按 $i_k, \ldots, i_2, i_1$ 的顺序对 $T'$ 应用操作就会还原出 $T$。

我们可以按如下方式从两端构造操作序列：

* 对 $S$ 应用操作，尽可能多地增加 $1$ 的数量。
* 对于 $T$ 中的每个位置 $i$，如果 $T_i = 0$ 且 $S_i = 1$，并且存在操作 $(i, i)$，则决定将操作 $(i, i)$ 放在最后执行，并将 $T_i$ 设为 $1$。
* 对 $T$ 应用操作，尽可能多地增加 $1$ 的数量。

此时，如果 $S = T$，则说明转换已经正确完成。

每次操作都会使 $S$ 或 $T$ 中 $1$ 的数量增加 $1$，因此总操作次数最多为 $2N$。
:::
首先，尽可能增加 $1$ 的数量是为了拓展出更多的状态，加上只使用可逆操作，这么做一定不会损失可能解。\
相对应地，想让 $T$ 变成操作后的 $S$，让 $T$ 中出现尽可能多地可以被处理掉的 $1$ 是更优的。\
此时选择可以自己销毁的位置。然后让 $T$ 使用 $S$ 的规则，然后尽可能多出 $1$。\
然后若 $S=T$ 则有解，否则无解。
:::info[code]
```cpp
#include<bits/stdc++.h>
#define F(x,l,r) for(int x=(l);x<=(r);x++)
#define D(x,r,l) for(int x=(r);x>=(l);x--)
#define inv(x) qpow(x,mod-2)
#define pb emplace_back
#define mp make_pair
#define fir first
#define sec second
#define ptc putchar
#define pii pair<int,int>
#define i128 __int128
//#define int long long
//#define gc() (_b1==_b2&&(_b2=(_b1=buf)+fread(buf,1,1<<21,stdin),_b1==_b2)?EOF:*_b1++)
#define gc() getchar()
using namespace std;
typedef long long ll;
typedef double db;
typedef long double ldb;
int rd();int qpow(int x,int y);
template<class T1,class T2>void chkmax(T1&a,const T2&b){if(a<b)a=b;}
template<class T1,class T2>void chkmin(T1&a,const T2&b){if(b<a)a=b;}
template<typename...T>void rd(T&...t);
char buf[1<<21],*_b1=buf,*_b2=buf;
const int N=2e5+50,mod=998244353,inf=1e9;
int T,n,m,x[N],y[N];
char a[N],b[N];
int h[N],e[N],to[N],idx;
int k[N];
vector<int>opt1,opt2,opt3;
void add(int x,int y){
	e[++idx]=y,to[idx]=h[x],h[x]=idx;
}
bool sol(){
	scanf("%d%s%s%d",&n,a+1,b+1,&m);
	opt1.clear(),opt2.clear(),opt3.clear();
	F(i,1,n)h[i]=0;idx=0;
	F(i,1,n)k[i]=0; 
	F(i,1,m){
		scanf("%d%d",&x[i],&y[i]);
		add(x[i],y[i]);
		if(x[i]==y[i])k[x[i]]=i;
	}
	queue<int>q;
	F(i,1,n)if(a[i]-'0')q.push(i);
	while(!q.empty()){
		int t=q.front();q.pop();
		for(int i=h[t];i;i=to[i]){
			if(a[e[i]]=='0'){
				a[e[i]]='1';
				opt1.pb(i);
				q.push(e[i]);
			}
		}
	}
	F(i,1,n){
		if(a[i]=='1'&&b[i]=='0'){
			if(k[i])opt2.pb(k[i]),b[i]='1'; 
		}else{
			if(a[i]=='0'&&b[i]=='1')return false;
		}
	}
	F(i,1,n)if(b[i]-'0')q.push(i);
	while(!q.empty()){
		int t=q.front();q.pop();
		for(int i=h[t];i;i=to[i]){
			if(b[e[i]]=='0'){
				b[e[i]]='1';
				opt3.pb(i);
				q.push(e[i]);
			}
		}
	}
	F(i,1,n)if(a[i]!=b[i])return false;
	printf("%d\n",(int)(opt1.size()+opt2.size()+opt3.size()));
	F(i,0,(int)opt1.size()-1)printf("%d ",opt1[i]);
	D(i,(int)opt3.size()-1,0)printf("%d ",opt3[i]);
	F(i,0,(int)opt2.size()-1)printf("%d ",opt2[i]);
	printf("\n");
	return true;
}
signed main(){
	scanf("%d",&T);
	while(T--){
		if(!sol())printf("-1\n");
	}
}
int rd(){
    int x=0,f=1,ch=gc();
    while(ch!=EOF&&!isdigit(ch))f=ch=='-'?-1:f,ch=gc();
    if(ch==EOF)return 0;
    while(isdigit(ch))x=x*10+ch-'0',ch=gc();
    return x*f;
}
int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=(1ll*res*x)%mod;
		x=(1ll*x*x)%mod,y>>=1;
	}
	return res;
}
template<typename...T>void rd(T&...t){
	int _rd[]={(t=rd(),0)...};(void)_rd;
}
```
:::

---

### 题解 4：题解：AT_arc215_e [ARC215E] CNOT Party

- 作者：zxh923（UID 795784）
- 发布时间：2026-03-24 08:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/izkbvod7

### 思路

首先这个条件看起来有点难受，我们把它转化成：你可以将 $A_{y_i}$ 异或上 $A_{x_i}$。

于是可以很自然的考虑建图。

显然的是，只有 $A_{x_i}$ 为 $1$ 时我们的操作才真正有用，于是考虑先把尽可能多的 $A$ 变成 $1$。这个只需要写一个 BFS 即可。

然后现在我们肯定已经把所有能变成 $1$ 的位置全都变成 $1$ 了，此时如果有 $A_i=0,B_i=1$ 的 $i$ 存在，那么一定无解。

接下来我们要把一些 $1$ 还原成 $0$，显然考虑按照拓扑序的倒序进行还原，否则可能出现下面还有要还原的但是这个 scc 里已经无法真正操作了的情况。

于是问题变成了怎么还原一个 scc 为一个给定值，同时还附加了怎么选定根的问题。

先假设我们选好根了，那么我们考虑跑出来该 scc 的 dfs 树，然后按照 dfn 的倒序进行还原即可。

然后就只需要选好根就行了。我们不希望最后出现根无法还原的情况，所以要么根有一个自环，要么根上面有至少一个 $1$，要么根不需要动，其它情况下随一个根即可，因为后面会被判成无解的。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define ll __int128
#define ull unsigned ll
#define N 200005
#define M 4005
// #define B 500
#define mod 1000000007
#define pii pair<int,int>
#define x first
#define y second
#define pct __builtin_popcount
#define mpi make_pair
#define inf 2e18
using namespace std;
int Tc=1,n,m;
string a,b;
vector<pii>e[N],g[N];
void add(int a,int b,int c){
	e[a].push_back({b,c});
	g[b].push_back({a,c});
}
int dfn[N],low[N],stk[N],top,ts,id[N],cnt;
bool ist[N];
vector<int>f[N];
void tar(int u){
	dfn[u]=low[u]=++ts;
	stk[++top]=u;
	ist[u]=1;
	for(auto it:e[u]){
		int j=it.x;
		if(!dfn[j]){
			tar(j);
			low[u]=min(low[u],low[j]);
		}
		else if(ist[j])low[u]=min(low[u],dfn[j]);
	}
	if(low[u]==dfn[u]){
		int y;
		cnt++;
		do{
			y=stk[top--];
			ist[y]=0;
			id[y]=cnt;
			f[cnt].push_back(y);
		}while(y!=u);
	}
}
bool st[N];
int df[N],tot,nw[N];
pii fa[N];
void dfs(int u){
	st[u]=1;
	df[u]=++tot;
	nw[tot]=u;
	for(auto it:e[u]){
		int j=it.x,id=it.y;
		if(!st[j]){
			fa[j]={u,id};
			dfs(j);
		}
	}
}
void solve(int cs){
    if(!cs)return;
	cin>>n>>a>>b>>m;
	a=' '+a;b=' '+b;
	for(int i=1;i<=n;i++){
		e[i].clear();
		f[i].clear();
		g[i].clear();
		dfn[i]=st[i]=0;
	}
	top=ts=cnt=0;
	for(int i=1;i<=m;i++){
		int a,b;
		cin>>a>>b;
		add(a,b,i);
	}
	for(int i=1;i<=n;i++){
		if(!dfn[i]){
			tar(i);
		}
	}
	vector<int>res;
	queue<int>q;
	for(int i=1;i<=n;i++){
		if(a[i]=='1'){
			q.push(i);
		}
	}
	while(!q.empty()){
		auto t=q.front();
		q.pop();
		for(auto it:e[t]){
			int j=it.x,id=it.y;
			if(a[j]=='0'){
				res.push_back(id);
				a[j]='1';
				q.push(j);
			}
		}
	}
	for(int i=1;i<=n;i++){
		if(a[i]=='0'&&b[i]=='1'){
			cout<<"-1\n";
			return;
		}
	}
	for(int i=1;i<=cnt;i++){
		int rt=f[i][0],pre=0,idd=0;
		for(auto it:f[i]){
			if(pre)break;
			for(auto itt:g[it]){
				if(a[itt.x]=='1'&&(itt.x==it||id[itt.x]!=id[it])){
					rt=it;
					pre=itt.x;
					idd=itt.y;
					break;
				}
			}
		}
		if(!pre){
			for(auto it:f[i]){
				if(a[it]==b[it]){
					rt=it;
					break;
				}
			}
		}
		// cerr<<"??? "<<rt<<'\n';
		fa[rt]={pre,idd};
		tot=0;
		dfs(rt);
		for(int j=tot;j;j--){
			int cur=nw[j];
			// cerr<<"dududu "<<cur<<' '<<fa[cur].x<<'\n';
			if(b[cur]=='0'&&a[cur]=='1'&&a[fa[cur].x]=='1'){
				res.push_back(fa[cur].y);
				a[cur]='0';
			}
		}
	}
	if(a!=b){
		cout<<"-1\n";
		return;
	}
	cout<<res.size()<<'\n';
	for(auto it:res){
		cout<<it<<' ';
	}
	cout<<'\n';
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>Tc;
	// init();
	for(int cs=1;cs<=Tc;cs++){
		solve(cs);
	}
    // cerr<<clock()*1.0/CLOCKS_PER_SEC<<'\n';
	return 0;
}
```

---

