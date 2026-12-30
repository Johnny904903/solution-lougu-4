# AT_agc011_c [AGC011C] Squared Graph

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc011_c

## 题目描述

高桥君得到了一个包含 $N$ 个顶点 $1,2,\ldots,N$ 的无向图。图的每条边表示为 $(u_i, v_i)$。该图中不存在自环或重边。

高桥君决定以这个图为基础，构建一个包含 $N^2$ 个顶点 $(a, b)$（$1 \leq a \leq N, 1 \leq b \leq N$）的新图。新图中的边按如下规则确定：

- 当且仅当原图中 $a$ 与 $a'$ 之间有一条边，且 $b$ 与 $b'$ 之间也有一条边时，在新图中的 $(a, b)$ 与 $(a', b')$ 之间连一条边。

请你求出高桥君构建的新图中的连通分量个数。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $M$ $u_1$ $v_1$ $u_2$ $v_2$ … $u_M$ $v_M$

## 输出格式

输出高桥君构建的新图中的连通分量个数。

## 样例

### 样例输入 #1

```text
3 1
1 2
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
7 5
1 2
3 4
3 5
4 5
2 6
```

### 样例输出 #2

```text
18
```

## 提示

## 限制条件

- $2 \leq N \leq 100,\!000$
- $0 \leq M \leq 200,\!000$
- $1 \leq u_i < v_i \leq N$
- 不存在满足 $u_i = u_j$ 且 $v_i = v_j$ 的不同 $i, j$ 的组

## 样例解释 1

高桥君构建的新图如下图所示。  
![示意图](https://atcoder.jp/img/agc011/6d34a4ddeba67b2286c00acda56abbcc.png)

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解 AT2339 【[AGC011C] Squared Graph】

- 作者：w4p3r（UID 72419）
- 发布时间：2020-12-15 13:32
- 点赞：29
- 原文链接：https://www.luogu.com.cn/article/k9znhoom

可以考虑点$(x,y)$和点$(x',y')$在同一个连通块需要满足什么条件。

新图点$(a,b)$和点$(a',b')$有边的条件是$a$到$a'$有边，$b$到$b'$有边，可以把这个过程视作我们从$a$走到了$a'$，从$b$走到了$b'$。

那么这个条件就比较直观了，为：

在原图中存在一条$x$到$x'$，$y$到$y'$，且长度相同的路径。

因为我们可以在两点间来回走动，所以可以进一步把这个条件简化为：

在原图中存在一条$x$到$x'$，$y$到$y'$，且长度奇偶性相同的**简单路径**。

此时可以发现，若一个连通块中存在奇环，则该连通块任意两点间既存在一条偶路径，又存在一条奇路径。否则可以对该连通块进行黑白染色，相同颜色的点之间路径为偶数，不同颜色的点之间为奇数。

对于只有一个点的连通块因为其无法走动，所以需要单独处理。

可以发现该问题与每个连通块的大小并无关（因为相同属性的二元点新图中一定在同一个连通块），至于三种连通块的数量有关，不妨假设其数量分别为$A,B,C$，分别为$a$类，$b$类，$c$类。

（相同属性同一维指在同一个连通块，且该连通块有奇环或两点颜色相同）

略加推导可以发现（统计答案是先统计$a$类，再统计$b$类，最后统计$c$类）：

对于一个$a$类，自己可以产生$1$的贡献（两维都属于该连通块），可以与其它$a$类造成$2$的贡献（自己在第一维/第二维）。

对于一个$b$类，自己可以产生$2$的贡献（两维颜色相同/颜色不同），可以与其他$b$类造成$4$的贡献（自己在第一维/第二维，两维颜色相同/不同），可以与其他$a$类造成$2$的贡献（自己在第一维/第二维）。

对于一个$c$类，假设现在有$num$个**节点**（不是连通块），那么其可以造成$2*num+1$的贡献（自己在第一维/第二维+自己跟自己）。

直接$O(n)$统计即可。

### 代码

```cpp
//W4P3R
#include<bits/stdc++.h>
#define inf 1e9
#define eps 1e-6
#define mp make_pair
#define pb push_back
#define re register ll
#define fr first
#define sd second
#define pa pair<ll,ll>
#define FOR(i,a,b) for(re i=a;i<=b;i++)
#define REP(i,a,b) for(re i=a;i>=b;i--)
#define N 100010
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
inline ll read()
{
	char ch=getchar();
	ll s=0,w=1;
	while(ch<'0'||ch>'9'){if(ch=='-')w=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){s=s*10+ch-'0';ch=getchar();}
	return s*w;
}
inline ll lowbit(ll x){return x&(-x);}
ll n,m,vis[N],deg[N],A,B,C;vector<ll>e[N];
ll dfs(ll x,ll col)
{
	vis[x]=col;ll flag=1;
	for(ll y:e[x])
	{
		if(vis[y]){if(vis[y]!=3-vis[x]){flag=0;}}//有奇环
		else {flag&=dfs(y,3-col);}
	}
	return flag;
}//黑白染色
int main()
{
	//ios::sync_with_stdio(false);
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	n=read(),m=read();
	FOR(i,1,m)
	{
		ll x=read(),y=read();
		e[x].pb(y),e[y].pb(x);
		deg[x]++,deg[y]++;
	}
	FOR(i,1,n)if(!vis[i])
	{
		if(!deg[i]){C++;continue;}//c类
		else dfs(i,1)?B++:A++;
	}
	ll s=0,ans=0;
	while(A--)
	{
		ans++;
		ans+=2*s;
		s++;
	}
	while(B--)
	{
		ans+=2;
		ans+=2*s;
		s+=2;
	}
	s=n-C;//num
	while(C--)
	{
		ans++;
		ans+=s*2;
		s++;
	}
	cout<<ans<<'\n';
	return 0;
}
//gl

```

**如果你觉得这篇题解对你有帮助，那你可以点个赞支持我一下qwq。如果你对题解有任何问题/认为我的题解有任何问题，可以私信/在评论区发出来，当然如果你对我的题解有任何意见/建议也欢迎指出。我会尽我全力把我题解写到最好的qwq**

---

### 题解 2：题解：AT_agc011_c [AGC011C] Squared Graph

- 作者：WorldMachine（UID 879904）
- 发布时间：2025-10-06 15:36
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/moml1rwe

考虑新图上 $(a,b)$ 和 $(c,d)$ 连通的充要条件。对于新图上的一条边 $((a,b),(c,d))$，其意味这原图上存在边 $(a,c),(b,d)$，即 $a$ 和 $b$ 分别走了一条边到达 $c$ 和 $d$。因此，$(a,b)$ 能走到 $(c,d)$，当且仅当存在一对 $a$ 到 $c$ 和 $b$ 到 $d$ 的长度相等的路径。

发现一条边可以反复走，因此只要存在一对 $a$ 到 $c$ 和 $b$ 到 $d$ 的奇偶性相等的路径即可。而如果一个连通块内有奇环，则该连通块内任意两点间同时存在长度为奇数的路径和长为偶数的路径；如果没有奇环，即二分图，那么将该连通块黑白染色，同色点之间只有长为偶数的路径，异色点之间只有长为奇数的路径。

因此将连通块分为三类：孤立点、二分图和非二分图，设其个数分别为 $a,b,c$。对于孤立点，只要它存在在某一维中就一定会在新图上产生一个孤立点，因此共会产生 $2an-a^2$ 个连通块；对于非二分图与另一个非孤立点的连通块，其中每个点对都是连通的，因此有 $2bc+c^2$ 个连通块；而一对二分图之间，相同颜色和不同颜色的点对会分别构成一个连通块，因此有 $2b^2$ 个连通块。综上所述，答案为 $2an-a^2+2bc+c^2+2b^2$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1e5 + 5;
int n, m, a, b, c, col[N], cnt, flg;
basic_string<int> G[N];
void dfs(int u, int f) {
	cnt++, col[u] = f;
	for (int v : G[u]) if (!~col[v]) dfs(v, f ^ 1); else if (col[u] == col[v]) flg = 1;
}
signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n >> m, memset(col, -1, sizeof(col));
	for (int i = 1, u, v; i <= m; i++) cin >> u >> v, G[u] += v, G[v] += u;
	for (int i = 1; i <= n; i++) if (!~col[i]) cnt = flg = 0, dfs(i, 0), (cnt == 1 ? a : flg ? c : b)++;
	cout << 2 * a * n - a * a + 2 * b * c + c * c + 2 * b * b;
}
```

---

### 题解 3：agc011_c

- 作者：myee（UID 105050）
- 发布时间：2023-02-20 10:30
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/z4atzyti

### 思路

考虑找到一个奇环 $(p_1,p_2,\dots,p_m)$，则考虑一条边 $(a,b)$，我们有

$$(a,p_1)-(b,p_2)-(a,p_3)-\dots-(a,p_m)-(b,p_1)$$

因此一个第二维含奇环的联通块，对于第一维的各个联通块，都是分别联通的。**只要第一维不是单点**。

第一维含奇环同理。

对于单点，其作为第一维或第二维时，仍然不与其他点联通。

考虑两维都不含奇环的非单点的联通块，那就是二分图，点集总可分成左、右部。

容易发现这样的情况恰有 $2$ 个联通块：两维均在左部，或均在右部；两维一个在左部，一个在右部。这两类分别构成一个联通块。

因此，设单点有 $a$ 个，含奇环的联通块有 $b$ 个，非单点的二分图联通块有 $c$ 个，总点数有 $n$ 个，则总答案为

$$a(2n-a)+(b+c)^2+c^2$$

直接二分图染色判奇环即可解决。

总复杂度 $O(n)$。

### Code

核心代码很短。

```cpp
std::vector<uint>Way[100005];
uint Dfn[100005],cnt;
bol C[100005];
bol dfs(uint p){
    Dfn[p]=cnt++;
    bol op=false;
    for(auto s:Way[p])if(~Dfn[s])op|=C[p]==C[s];else C[s]=!C[p],op|=dfs(s);
    return op;
}
int main()
{
#ifdef MYEE
    freopen("QAQ.in","r",stdin);
    // freopen("QAQ.out","w",stdout);
#endif
    uint n,m;scanf("%u%u",&n,&m);for(uint i=0;i<n;i++)Dfn[i]=-1;
    while(m--){uint u,v;scanf("%u%u",&u,&v),Way[--u].push_back(--v),Way[v].push_back(u);}
    uint a=0,b=0,c=0;
    for(uint i=0;i<n;i++)if(!~Dfn[i]){if(Way[i].empty())a++;else(dfs(i)?b:c)++;}
    // printf("%u %u %u\n",a,b,c);
    printf("%llu\n",(ullt)a*(2*n-a)+(ullt)(b+c)*(b+c)+(ullt)c*c);
    return 0;
}
```

---

### 题解 4：[AGC011C] Squared Graph

- 作者：Gorenstein（UID 246979）
- 发布时间：2023-11-07 16:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/yx3atwf6

考虑 $(a,b)$ 和 $(c,d)$ 在一个连通块的条件。

观察新图上一条边的涵义：$(u,v)\leftrightarrow(p,q)$ 则说明原图有 $u\to p$ 和 $v\to q$，即有两个点能从 $u,v$ 走到 $p,q$。

顺着这个思路，因为一个点可以来回走（$u\to p\to w,v\to q\to v\;\Longrightarrow\;(u,v)\leftrightarrow(w,v)$），所以 $(a,b)$ 与 $(c,d)$ 处于一个连通块表明原图存在 $a$ 到 $c$ 与 $b$ 到 $d$ 的简单路径，满足它们的长度相差偶数。

我们将图的连通块分为以下三种情况考虑：
1. 含奇环的图。每个点到另一个点存在一奇一偶两条路径。
2. 二分图。进行黑白染色，两种颜色之间的点距离为奇数，同色点距离为偶数。
3. 孤立点。它不与其他点连通。

现在把某个连通块的点放到其中一维上，考虑另一维。设奇环、二分图、孤立点的数量是 $a,b,c$。

以下先不考虑孤立点。对于一个奇环，其中的两点定能适配第一维，故能和第一维的连通块分别形成一个连通块。考虑到两维之间的顺序，其贡献是 $a^2+2ab$。

对于二分图与二分图之间的计数，由上面的讨论可得两个二分图的同色和不同色能分别形成一个新图的连通块，这部分的贡献是 $2b^2$。

最后算上孤立点的贡献。设 $x$ 是孤立点，则 $\forall y$，$(x,y)$ 与 $(y,x)$ 是孤立点，$(x,x)$ 也是孤立点。于是它的贡献是 $c^2+2c(n-c)$。

---

### 题解 5：题解 AT2339 【Squared Graph】

- 作者：Ebola（UID 20158）
- 发布时间：2018-09-29 18:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/d54m9gq7

# 【AGC011C】Squared Graph

一道结论题。题解的结论真是神了，并不知道出题人是怎么想到这东西的，这里说一下结论吧

1. 对于一个原图中独立的点x，新图的(x,i)与(i,x)均为独立的点。故设原图中独立点数量为p，那么独立点对答案的贡献就是pn+(n-p)p

2. 对于原图中的一个无奇环联通块，它可以与任一联通块组成新图的两个不同联通块。那么设这种联通块有c个，这种联通块两两组合对答案的贡献就是c\*c\*2
3. 对于原图种的一个有奇环联通块，它可以与任一联通块组成新图的一个联通块（若与它组合的是无奇环联通块，则两个）。设这种联通块有d个，则它与其它联通块组合对答案的贡献就是d\*(d+c\*2)

严格证明我也不会。但仔细思考，正确性还是比较显然的。YY过程比较乱，就不献丑了

```cpp
#include<bits/stdc++.h>
#define MP make_pair
#define FR first
#define SE second
using namespace std;

const int S=(1<<20)+5;
char buf[S],*H,*T;
inline char Get()
{
    if(H==T) T=(H=buf)+fread(buf,1,S,stdin);
    if(H==T) return -1;return *H++;
}
inline int read()
{
    int x=0;char c=Get();
    while(!isdigit(c)) c=Get();
    while(isdigit(c)) x=x*10+c-'0',c=Get();
    return x;
}

const int N=200010;
struct Edge{int to,next;} e[N<<1];
int fa[N],sz[N],n,m,h[N],sum=0;
pair<int,int> circle[N];
bool parity[N],odd[N];
int cnt[2];

int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}

void add_edge(int u,int v)
{
    e[++sum].to=v;
    e[sum].next=h[u];
    h[u]=sum;
}

void dfs(int u,int fa)
{
    parity[u]=parity[fa]^1;
    for(int t=h[u];t;t=e[t].next)
        if(e[t].to!=fa) dfs(e[t].to,u);
}

int main()
{
    int u,v,tot=0;
    n=read();m=read();
    for(int i=1;i<=n;i++) fa[i]=i,sz[i]=1;
    for(int i=1;i<=m;i++)
    {
        u=read();v=read();
        if(find(u)!=find(v))
        {
            add_edge(u,v);
            add_edge(v,u);
            u=find(u);v=find(v);
            fa[u]=v;sz[v]+=sz[u];
        }
        else circle[++tot]=MP(u,v);
    }
    for(int i=1;i<=n;i++)
        if(fa[i]==i) dfs(i,0);
    for(int i=1;i<=tot;i++)
        if(parity[circle[i].FR]==parity[circle[i].SE])
            odd[find(circle[i].FR)]=1;
    int alone=0;
    long long ans=0;
    for(int i=1;i<=n;i++)
    {
        if(fa[i]!=i) continue;
        if(sz[i]==1) alone++,ans+=n;
        else cnt[odd[i]]++;
    }
    ans+=1ll*(n-alone)*alone;
    ans+=2ll*cnt[0]*cnt[0];
    ans+=1ll*cnt[1]*(cnt[1]+2*cnt[0]);
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 6：题解：AT_agc011_c [AGC011C] Squared Graph

- 作者：jltyzy（UID 1359616）
- 发布时间：2026-11-25 20:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mkz706jv

先考虑两个不同的图 $A,B$ 生成的新图为 $C$，在 $C$ 中走一步 $(a,b)\rightarrow(a',b')$，相当于在 $A,B$ 中的对应边上都走了一步，如果在 $C$ 中可以找到长为 $l$ 的路径，则在 $A,B$ 中也可以找到对应的。

因为在原图上一条边可以反复走，实际上只需要 $A,B$ 上的路径奇偶性相同。

对图中的每个连通块分别考虑。对于 $A$ 是孤点的情况，$A$ 无法给 $C$ 提供边，连通块数就是 $V_C=V_AV_B=V_B$。考虑什么样的图永远无法改变路径的奇偶性，只有二分图，两个二分图形成的 $C$ 会分为两个连通块，分别是 $A_0B_0+A_1B_1,A_0B_1+A_1B_0$。包含边的连通块，只要其中有一个是非二分图，就可以纠正奇偶性，$C$ 连通。

对于 $A,B$ 都是原图，$i,p,q$ 分别为孤点、二分图连通块、非二分图连通块的数量，最后的答案就是 $i^2+2i(n-i)+2p^2+q^2+2pq$。

```cpp
#include <bits/stdc++.h>
using namespace std;
vector <int> mp[100005];
int vis[100005],clr[100005];
bool dfs(int u)
{
    vis[u]=1;
    bool flag=0;
    for(int v:mp[u])
    {
        if(vis[v])
        {
            if(clr[v]==clr[u])
                flag=1;
            continue;
        }
        clr[v]=1-clr[u];
        flag|=dfs(v);
    }
    return flag;
}
int main()
{
    int n,m;
    scanf("%d%d",&n,&m);
    for(int i=1;i<=m;i++)
    {
        int u,v;
        scanf("%d%d",&u,&v);
        mp[u].push_back(v);
        mp[v].push_back(u);
    }
    long long cnt1=0,cnt2=0,cnt3=0;
    for(int i=1;i<=n;i++)
    {
        if(vis[i])
            continue;
        if(mp[i].empty())
        {
            cnt1++;
            continue;
        }
        if(dfs(i))
            cnt2++;
        else
            cnt3++;
    }
    long long ans=cnt1*cnt1+2*cnt1*(n-cnt1)+cnt2*cnt2+2*cnt2*cnt3+2*cnt3*cnt3;
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 7：题解：AT_agc011_c [AGC011C] Squared Graph

- 作者：_cout_（UID 1585174）
- 发布时间：2026-11-21 13:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/czwof3ry

审核题解，管理员辛苦了。

首先建边就是不可维护的，我们考虑能否快速知道新图上的两个点能否到达。

按题意所说，新点 $(x,y)$ 与 $(a,b)$ 联通当且仅当存在一种方案使得从原图的 $x$ 走到 $a$ 的步数等于 $y$ 走到 $b$ 的步数，其实就是奇偶性相同，因为你是可以来回兜的。

然后我们考虑需要什么情况才能改变路径的奇偶性。

显然就是存在两条 $x$ 到 $a$ 的路径且两条路径长度奇偶性不同，也就是出现了奇环，由于我们不需要限制长度，所以只要原图上的点所在的联通块有奇环就能随意改变路径奇偶性了。

于是我们可以将原图的联通块分为 $3$ 类。
1. 孤点（因为没有路可走，得特殊处理一下）
2. 二分图
3. 非二分图

将它们分别所占联通块数设为 $x$，$y$，$z$。

那么我们考虑它们分别的贡献。
1. 孤点，没法走，只要有孤点就自己形成一个联通块，答案 $2\times (n-x)+x^2$。
2. 二分图，二分图与二分图之间按黑白分成两部分，分别能形成一个联通块，数量为 $2\times y^2$，然后二分图与非二分图同理，数量为 $2\times y\times z$。
3. 非二分图，非二分图与非二分图一定只会构出一个联通块，数量为 $z^2$。

将式子加和输出即可。

```cpp
#include <bits/stdc++.h>
#define int long long
#define N 100005
using namespace std;
int vis[N],c[N],sz,flag;
vector <int> mp[N]; 
void dfs(int u,int fa)
{
	vis[u]=1;
	sz++;
	c[u]=c[fa]^1;
	for(int i=0;i<mp[u].size();i++)
	{
		int v=mp[u][i];
		if(vis[v])
		{
			if(c[v]==c[u])
				flag=1;
			continue;
		}
		dfs(v,u);
	}
}
signed main()
{
	int n,m,x=0,y=0,z=0;
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		int u,v;
		cin>>u>>v;
		mp[u].push_back(v);
		mp[v].push_back(u);
	}
	for(int i=1;i<=n;i++)
	{
		if(!vis[i])
		{
			sz=flag=0;
			dfs(i,0);
			if(sz==1)
			{
				x++;
				continue;
			}
			if(!flag)
				y++;
			else
				z++;
		}
	}	
	cout<<2*x*(n-x)+x*x+2*y*y+2*y*z+z*z<<endl;
}
//孤点 x
//二分图 y
//非二分图 z
//2*x*(n-x)+x*x+2*y*y+2*y*z+z*z 

```

---

### 题解 8：题解：AT_agc011_c [AGC011C] Squared Graph

- 作者：Qfaiser（UID 1112689）
- 发布时间：2026-03-29 17:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nnryv2ng

## solution

考虑 $(a,b)$ 和 $(x,y)$ 联通的条件：新图存中 $(a, b)$ 和 $(x, y)$ 联通，当且仅当原图存在 $a\to x$ 和 $b\to y$ 且长度相同的路径。又因为无向图，只要两路径奇偶性相同即可。

对于原图两个联通的点，分类讨论：
1. 只存在长度奇数的路径。
2. 只存在长度偶数的路径。
3. 既存在奇数也存在偶数的路径。

那么路径匹配方式就有这么几种：第一种和第一种、第一种和第三种、第二种和第二种、第二种和第三种、第三种和第三种。

统计这几种的数量，再考虑下孤立点即可。

---

### 题解 9：题解：AT_agc011_c [AGC011C] Squared Graph

- 作者：lhz2022（UID 822439）
- 发布时间：2025-10-16 19:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7evjqnhq

:::info[前提概要]
由于在与某位 au 佬交流时不小心问到了有没有什么好点的题面让我做做，于是他把他的 agc011 开始的做题记录发给了我，发现他的记录是从 agc011\_d 开始的，而我做到 agc011\_c 就不会了，遂补充题解。
:::

首先考虑两个节点联通的充要条件，假设这两个节点是 $(a,b)$ 和 $(a',b')$，则新图中有一条连接这两个节点的路径。

假设这条路径是 $(a,b),(a_1,b_1),(a_2,b_2)\dots (a',b')$，这意味着

同时存在两条从 $a$ 到 $a'$ 的和从 $b$ 到 $b'$ 且长度相等到的路径。

也就是说，存在两条从 $a$ 到 $a'$ 的和从 $b$ 到 $b'$ 且长度奇偶性相等的路径。

我们可以对原图上所有连通分量进行分类讨论，我们发现，对于一个含有奇环的图，则图中任意两个节点都有一条长度是奇数或者偶数的路径，不包含奇环的二分图，则两个节点要么只包含长度为奇数的路径，要么只包含长度是偶数的路径。一个连通分量可能只是一个孤立点，需要特殊处理。

那么我们记这三种连通分量的个数是 $a$, $b$, $c$。

首先我们考虑 $a$ 对答案的贡献。由于它和任意一个其他节点都只能形成一个大小为 $1$ 的连通分量，而且这个节点可以在第一个位置或者第二个位置，所以贡献是

$$
2an-a^2
$$

即与所有其他节点结合，减去所有孤立节点两辆之间结合的方案数

对于 $c$ 来说，由于它里面任意节点都存在奇长路径和偶长路径，所以对一个二分图来说有 $2bc$ 个连通分量（长度是奇数 / 偶数）, 与另一个 $c$ 有 $c^2$ 个连通分量。

对于两个二分图之间的贡献，则对于长度是奇数和偶数来说，加起来一共有 $2b^2$ 个连通分量。

于是简单的相加即可。

[代码](https://atcoder.jp/contests/agc011/submissions/70179856)

---

### 题解 10：题解 [AGC011C] Squared Graph

- 作者：Graphcity（UID 148913）
- 发布时间：2023-02-20 15:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vcexr15f

首先我们思考 $(a,b)$ 和 $(c,d)$ 怎样才能够连通，答案是存在一条路径 $a\to s_1\to s_2\to \cdots \to s_n\to c$，且有一条同样长度的路径 $b\to t_1\to t_2\to \cdots\to t_n\to d$ 时才能够连通。

先从简单的情况开始考虑：

- 孤立点与其它所有点之间的二元组都不互相连通，因为孤立点没有一条路径可走。

- 对于一棵树，可以发现距离奇偶性相同的点对之间可以连边，方案可以由同时尽量移到直径两端的方法来构造。

- 扩展一下：对于一张连通二分图，可以根据点对所在集合的相同 / 不同来划分成两个连通块。首先这两个连通块直接一定不能互相连边，因为同时走一步不能改变所在集合的相同或不同，充分性易证。必要性可以找一棵生成树。

- 对于有奇环的连通图，将两个点同时移到奇环处就可以改变所在集合的相同或不同。这个时候只有一个连通块。

- 对于两个不同连通块之间的点，显然它们不会跟其它连通块扯上关系。根据之前的论证，可以得到这条法则：

|     | 孤立点 | 二分图 | 奇环图 |
| :----------: | :----------: | :----------: | :----------: |
| **孤立点** | 1 | 二分图大小 | 奇环图大小 |
| **二分图** | 二分图大小 | 2 | 1 |
| **奇环图** | 奇环图大小 | 1 | 1 |

统计有多少个连通块是孤立点 / 二分图 / 奇环图即可。时间复杂度 $O(n+m)$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define For(i,a,b) for(int i=(a);i<=(b);++i)
#define Rof(i,a,b) for(int i=(a);i>=(b);--i)
using namespace std;
const int Maxn=2e5;

inline int read()
{
    int x=0,f=1;
    char ch=getchar();
    while(ch<'0' || ch>'9')
    {
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0' && ch<='9')
    {
        x=x*10+ch-'0';
        ch=getchar();
    }
    return x*f;
}

int n,m,col[Maxn+5],cnt[3],tot,chk; ll ans;
vector<int> v[Maxn+5];
// 孤立点,二分图,奇环图

inline void dfs(int x,int id)
{
    col[x]=id,++tot;
    for(auto y:v[x])
    {
        if(!col[y]) dfs(y,id^1);
        else if(col[x]==col[y]) chk=1;
    }
}
inline void Solve(int x)
{
    tot=0,chk=0,dfs(x,2);
    if(tot==1) cnt[0]++;
    else if(!chk) cnt[1]++;
    else cnt[2]++;
}

int main()
{
    n=read(),m=read();
    For(i,1,m)
    {
        int a=read(),b=read();
        v[a].push_back(b),v[b].push_back(a);
    }
    For(i,1,n) if(!col[i]) Solve(i);
    ans=cnt[0]+cnt[1]*2+cnt[2];
    // 孤立点+孤立点
    ans+=1ll*cnt[0]*(cnt[0]-1);
    // 孤立点+其它点
    ans+=2ll*cnt[0]*(n-cnt[0]);
    // 二分图+二分图
    ans+=2ll*cnt[1]*(cnt[1]-1);
    // 二分图+奇环图
    ans+=2ll*cnt[1]*cnt[2];
    // 奇环图+奇环图
    ans+=1ll*cnt[2]*(cnt[2]-1);
    cout<<ans<<endl;
    return 0;
}
```

---

