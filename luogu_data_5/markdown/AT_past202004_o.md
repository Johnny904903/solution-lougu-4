# AT_past202004_o 可変全域木

- 难度：提高+/省选−（difficulty=5）
- 标签：倍增, 生成树, 树链剖分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_past202004_o

## 题目描述

给定一张 $n$ 点（编号 $1$ 到 $n$）$m$ 边（编号 $1$ 到 $m$）的简单联通无向图，边 $i$ 连接顶点 $a_i$ 和 $b_i$，边权为 $c_i$。

对于从 $1$ 到 $m$ 的每条边，找出包含该边且权重最小的生成树，并输出其权重（输入输出样例 #3 证明了结果可能会爆`int`）。

## 输入格式

第一行：$n,m$

接下来 $m$ 行：第 $i$ 行为 $a_i,b_i,c_i$

## 输出格式

$m$ 行，第 $i$ 行输出包含边 $i$ 的最小权重生成树的权重。

### 约束

$2 \le n\le 10^5$

$n-1 \le m \le \min(10^5,n(n-1)/2)$

$1 \le a_i,b_i \le n$

$a_i \neq b_i$

$1 \le c_i \le 10^9$

## 样例

### 样例输入 #1

```text
3 3
1 2 2
2 3 5
3 1 3
```

### 样例输出 #1

```text
5
7
5
```

### 样例输入 #2

```text
5 7
1 2 8
2 3 9
2 4 7
3 1 5
3 4 6
4 1 8
3 5 1
```

### 样例输出 #2

```text
20
21
19
19
19
21
19
```

### 样例输入 #3

```text
8 10
1 2 314159265
2 3 358979323
3 4 846264338
1 3 327950288
1 4 419716939
2 4 937510582
1 5 97494459
1 6 230781640
1 7 628620899
1 8 862803482
```

### 样例输出 #3

```text
2881526972
2912556007
3308074371
2881526972
2881526972
3399320615
2881526972
2881526972
2881526972
2881526972
```

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_past202004_o 可変全域木

- 作者：Bc2_Ch1ckenPr1nce（UID 814343）
- 发布时间：2026-09-22 19:20
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/td64rjy8

## Solution

超级数据结构大战 Kruskal 重构树！

首先求出原图的最小生成树的权值和 $S$。

手玩一下之后注意到只有两种情况：

第一种，第 $i$ 条边在原图的最小生成树上。

显然，不改动最优，所以答案不变（即答案为 $S$）。

第二种，第 $i$ 条边不在原图的最小生成树上。

这时候就有点难处理了。

手玩一下可以发现，这种情况只会在原来的最小生成树上改动一条边。

那么怎么处理可以让改动最优？

考虑先在原来的最小生成树上加上第 $i$ 条边（设权值为 $W$）。那么容易推出，改动之后原来的最小生成树会变成有 $n$ 条边的基环树。

由于基环树有且仅有一个环，所以，我们只需要在这个环上删除一条权值最大的边即可（注意需要避免加上的这条边）。

如何求出来呢？很简单，考虑把原来的最小生成树以 $1$ 为根做一个树链剖分。然后把第 $i$ 条边连接的两个点 $x, y$ 求一个两点路径求边权最大值即可（这样恰好避免了删除第 $i$ 条边）。

令删除的这一条边权值为 $M$，答案为 $S + W - M$。 

代码实现难度有点大，时间复杂度 $\mathcal{O}(m \log^2 n)$。

## Code

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using ull = unsigned long long;

const int kMaxN = 2e5 + 10, kMaxM = 2e5 + 10;

ll n, m, sz[kMaxN], dep[kMaxN], fa[kMaxN], son[kMaxN], dfn[kMaxN], top[kMaxN], seg[kMaxN], tim, val[kMaxN], valId[kMaxN], mstW, ans[kMaxM], par[kMaxN], rnk[kMaxN];
bool inMst[kMaxM];
vector<pair<ll, ll>> e[kMaxN];

struct Edge {
  ll u, v, w, id;
  bool operator<(const Edge& o) const {
    return w < o.w;
  }
} orig[kMaxM], ed[kMaxM];

ll F(ll x) {
  return par[x] == x ? x : par[x] = F(par[x]);
}

bool U(ll x, ll y) {
  x = F(x), y = F(y);
  if (x == y) {
    return 0;
  }
  if (rnk[x] < rnk[y]) {
    swap(x, y);
  }
  par[y] = x;
  if (rnk[x] == rnk[y]) {
    ++ rnk[x];
  }
  return 1;
}

struct Node {
  ll maxw, maxid;
} tr[kMaxN << 2];

ll ls(ll x) {
  return (x << 1);
}

ll rs(ll x) {
  return (x << 1 | 1);
}

Node Merge(Node a, Node b) {
  return a.maxw >= b.maxw ? a : b;
}

void PushUp(ll u) {
  tr[u] = Merge(tr[ls(u)], tr[rs(u)]);
}

void Build(ll u, ll l, ll r) {
  if (l == r) {
    tr[u] = {val[seg[l]], valId[seg[l]]};
    return;
  }
  ll mid = (l + r) >> 1;
  Build(ls(u), l, mid);
  Build(rs(u), mid + 1, r);
  PushUp(u);
}

Node Query(ll u, ll l, ll r, ll ql, ll qr) {
  if (ql <= l && r <= qr) {
    return tr[u];
  }
  ll mid = (l + r) >> 1;
  Node res = {-1, -1};
  if (ql <= mid) {
    res = Merge(res, Query(ls(u), l, mid, ql, qr));
  }
  if (qr > mid) {
    res = Merge(res, Query(rs(u), mid + 1, r, ql, qr));
  }
  return res;
}

void Dfs1(ll x, ll f) {
  sz[x] = 1;
  dep[x] = dep[f] + 1;
  fa[x] = f;
  for (auto [i, id] : e[x]) {
    if (i != f) {
      val[i] = orig[id].w;
      valId[i] = id;
      Dfs1(i, x);
      sz[x] += sz[i];
      if (!son[x] || sz[son[x]] < sz[i]) {
        son[x] = i;
      }
    }
  }
}

void Dfs2(ll x, ll tp) {
  dfn[x] = ++ tim;
  top[x] = tp;
  seg[tim] = x;
  if (!son[x]) {
    return;
  }
  Dfs2(son[x], tp);
  for (auto [i, id] : e[x]) {
    if (i != fa[x] && i != son[x]) {
      Dfs2(i, i);
    }
  }
}

Node PathMax(ll a, ll b) {
  Node res = {-1, -1};
  for (; top[a] != top[b]; ) {
    if (dep[top[a]] <= dep[top[b]]) {
      res = Merge(res, Query(1, 1, n, dfn[top[b]], dfn[b]));
      b = fa[top[b]];
    } else {
      res = Merge(res, Query(1, 1, n, dfn[top[a]], dfn[a]));
      a = fa[top[a]];
    }
  }
  if (a == b) { 
    return res;
  }
  if (dep[a] > dep[b]) {
    swap(a, b);
  }
  return Merge(res, Query(1, 1, n, dfn[a] + 1, dfn[b]));
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  for (ll i = 1; i <= m; ++ i) {
    cin >> orig[i].u >> orig[i].v >> orig[i].w;
    orig[i].id = i;
    ed[i] = orig[i];
  }
  for (ll i = 1; i <= n; ++ i) {
    par[i] = i;
  }
  sort(ed + 1, ed + m + 1);
  for (ll i = 1; i <= m; ++ i) {
    ll u = ed[i].u, v = ed[i].v;
    if (U(u, v)) {
      inMst[ed[i].id] = 1;
      mstW += ed[i].w;
      e[u].push_back({v, ed[i].id});
      e[v].push_back({u, ed[i].id});
    }
  }
  Dfs1(1, 0), Dfs2(1, 1);
  Build(1, 1, n);
  for (ll i = 1; i <= m; ++ i) {
    if (inMst[i]) {
      ans[i] = mstW;
    } else {
      Node mx = PathMax(orig[i].u, orig[i].v);
      ans[i] = mstW + orig[i].w - mx.maxw;
    }
  }
  for (ll i = 1; i <= m; ++ i) {
    cout << ans[i] << '\n';
  }
  return 0;
}
```

---

### 题解 2：AT_past202004_o 可変全域木 题解

- 作者：yangjinhua（UID 795212）
- 发布时间：2024-01-22 14:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t7oeqa6w

[原题链接](https://www.luogu.com.cn/problem/AT_past202004_o)

做过 [P4180 [BJWC2010] 严格次小生成树 ](https://www.luogu.com.cn/problem/P4180) 的应该都会这题吧。


------------
## 一. 题意
对于给定的简单连通无向图中每一条边 $(u,v)$，有边权 $w_{(u,v)}$，求出包含它的且权重最小的**一个**生成树 $T_{(u,v)}$ 的权重 $f_{(u,v)}$ 。

## 二. 题解

对于图的**一个**最小生成树 $M$（权重为 $m$），显然有下列**性质**：

- 存在一个 $T_{(u,v)}$ 与 $M$ 最多只差一条边，具体地：
	- 当 $(u,v) \in M$ 时，$T_{(u,v)}$ 与 $M$ 相同
	- 当 $(u,v) \notin M$ 时，$T_{(u,v)}$ 与 $M$ 有且仅有一条边不同，更具体地：
    	- $M$ 中的某一条边 $(x,y)$ 变为了 $(u,v)$，其他部分相同 
- $f_{(u,v)}$ 的值与 $m$ 的值有关，具体地：
	- $f_{(u,v)\,\in \,M}=m$
    - $f_{(u,v)\,\notin \,M}=m-w_{(x,y)}+w_{(u,v)}$
    

------------

**证明：**

当 $(u,v) \in M$ 时，由于 $M$ 为最小生成树，所以上述结论成立。

当 $(u,v) \notin M$ 时，使用反证法：

假设 $T_{(u,v)}$ 与 $M$ 存在两条不同的边，由于 $M$ 为最小生成树，所以保留 $(u,v)$ 将另外一条边替换为 $M$ 中一边不劣。所以一定存在一个 $T_{(u,v)}$ 使得 $T_{(u,v)}$ 与 $M$ 仅有一条边不同： $(x,y)$ 变为 $(u,v)$ ，而此时 $f_{(u,v)}=m-w_{(x,y)}+w_{(u,v)}$ 。

证毕。


------------

我们只要求出 $m$ 与 $(x,y)$ 即可求出答案。



------------
所以，我们先使用 [kruskal](https://oi-wiki.org/graph/mst/#kruskal-%E7%AE%97%E6%B3%95) 跑出图的最小生成树。那么 $(u,v)\in M$ 的情况就解决了。

再来解决 $(u,v)\notin M$ 的部分，将 $(u,v)$ 加入最小生成树中，就会形成基环树。显然，为了保证修改完后的生成树是一棵树，我们只能删除环上的边。显然，要想让其权重最小，需要删掉环中边权最大的边，也就是最小生成树中 $u$ 到 $v$ 间的最大边权，显然可以用**树链剖分**或**树上倍增**维护。

## 三. 代码
这里只写了**树上倍增**的：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
template<typename T>void read(T &x){
	x=0;int f=1;
	char c=getchar();
	for(;!isdigit(c);c=getchar()) if(c=='-') f=-1;
	for(;isdigit(c);c=getchar()) x=(x<<3)+(x<<1)+c-'0';
	x=x*f;
}
const int N=1e5+5;
struct EDGE
{
	int x,y,c;
	inline bool operator <(EDGE hh)
	{
		return c<hh.c;
	}
} path[N],cinx[N];
int fa[N],Size[N];
struct node
{
	int v,next,c;
} edge[2*N];
int head[N],cnt;
void add(int x,int y,int c)
{
	edge[++cnt]={y,head[x],c};
	head[x]=cnt;																											
}
int getfa(int x)
{
	if(fa[x]==x) return x;
	return fa[x]=getfa(fa[x]);
}
void merge(int x,int y)
{
	if(Size[x]>Size[y]) swap(x,y);
	fa[getfa(x)]=getfa(y);
}
int n,m,ans=0;
void kruskal()
{
	sort(path+1,path+m+1);
	int tot=0;
	for(int i=1;i<=m;i++)
	{
		if(getfa(path[i].x)!=getfa(path[i].y))
		{
			merge(path[i].x,path[i].y);
			add(path[i].x,path[i].y,path[i].c);
			add(path[i].y,path[i].x,path[i].c);
			tot++;
			ans+=path[i].c;
		}
		if(tot==n-1) break;
	}
}
int f[N][30],dist[N][30],dep[N];
void dfs(int s,int fa)
{
	for(int i=head[s];i!=-1;i=edge[i].next)
		if(edge[i].v!=fa)
		{
			dep[edge[i].v]=dep[s]+1;
			f[edge[i].v][0]=s;
			dist[edge[i].v][0]=edge[i].c;
			dfs(edge[i].v,s);
		}
}
void init()
{
	for(int i=1;i<24;i++)
		for(int j=1;j<=n;j++)
		    f[j][i]=f[f[j][i-1]][i-1],dist[j][i]=max(dist[j][i-1],dist[f[j][i-1]][i-1]);
}
int lca(int x,int y)
{
	int ans=-1;
	if(dep[x]<dep[y]) swap(x,y);
	for(int i=22;i>=0;i--)
		if(dep[f[x][i]]>=dep[y]) 
		{
			ans=max(ans,dist[x][i]);
			x=f[x][i];
		}
	if(x==y) return ans;
	for(int i=22;i>=0;i--)
		if(f[x][i]!=f[y][i])
		{
			ans=max(ans,max(dist[x][i],dist[y][i]));
			x=f[x][i];
			y=f[y][i];
		}
	ans=max(ans,max(dist[x][0],dist[y][0]));
	return ans;
}
signed main()
{
	memset(head,-1,sizeof(head));
	read(n);
	for(int i=1;i<=n;i++) fa[i]=i;
	read(m);
	for(int i=1;i<=m;i++) 
	{
		read(path[i].x);
		read(path[i].y);
		read(path[i].c);
		cinx[i]=path[i];
	}
	kruskal();
	f[1][0]=1;
	dfs(1,1);
	init();
	for(int i=1;i<=m;i++)
		printf("%lld\n",ans-lca(cinx[i].x,cinx[i].y)+cinx[i].c);
	return 0;
}

```

---

### 题解 3：题解：AT_past202004_o 可変全域木

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-09-26 15:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wa5pvh7e

这题有啥难的。P4180 削弱版。

先把这个 MST 求出来。显然对于在 MST 上的边，它的答案就是 MST。

那么剩下的边，在 MST 上增加这条边就会形成基环树。运用经典结论：只需要在环上删去除自己以外一条边就能得到这条边的答案。证明不难，这里就不提了。

贪心的，只需要环上删去最大的那条边就可以了。于是自己不删，就变成了维护路径最大值。这个东西树剖或者倍增都是随便维护的。

时间复杂度大概是 $O(m\log m+m\log n)$ 的。口胡的就不放代码了。

---

### 题解 4：题解：AT_past202004_o 可変全域木

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-09-22 19:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fznif00b

[双倍经验。](https://www.luogu.com.cn/problem/CF609E)

首先先求出原图的一棵 MST，对于每条边有两种情况：

- 在 MST 上：边权和即为 MST 边权和。
- 不在 MST 上：设这条边为 $(u,v)$，则这条边覆盖了 MST 上一条 $u$ 到 $v$ 的路径，形成了一个环。需要替换掉这条路径上的一条边，贪心选边权最大的边即可。

这个查路径最大边权用倍增啥的都能做，我这里用的 Kruskal 重构树。其实就是跑 MST 时每连一次边建一个虚点，作为两个端点的子树的新根，与原来两棵子树的根连边，点权为边权，可以并查集维护，查询直接跳 LCA 就行了，非常好写。

[Submission](https://atcoder.jp/contests/past202004-open/submissions/79436202)

---

### 题解 5：题解：AT_past202004_o 可変全域木

- 作者：zhoujiefu（UID 378915）
- 发布时间：2025-10-26 20:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vxsoxb7n

每条边可能是两种情况。第一种是原最小生成树上的边。此时不用管，直接输出原图最小生成树即可。第二种不是原最小生成树上的边。这种情况下加入这条边，原树会变成一颗基环树。此时我们需要在环上删一条边使得生成树仍然是一颗树。此时我们一定会选两点路径上边权最大的边删掉。所以问题被转化成了求树上两点间最大边权。可以树链剖分或树上倍增解决。这里给出树链剖分代码。
```cpp
#include<bits/stdc++.h>
#define int long long
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define debug(x) cerr<<#x<<'='<<x<<'\n'
using namespace std;
const int N=1e5+5,inf=1e18;
int n,m,mst,dfncnt;
bool vis[N];
struct Edge{
    int u,v,w,id;
}e[N];
inline bool cmp(Edge a,Edge b){
    return a.w<b.w;
}
inline bool cmp2(Edge a,Edge b){
    return a.id<b.id;
}
struct DSU{
    int fa[N];
    inline void init(int n){rep(i,1,n)fa[i]=i;}
    inline int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
    inline void merge(int u,int v){u=find(u),v=find(v);fa[u]=v;}
    inline bool query(int u,int v){return find(u)==find(v);}
}dsu;
struct edge{
    int v,w;
};
vector<edge>g[N];
int fa[N],dep[N],sz[N],hson[N],dfn[N],id[N],top[N],val[N];
struct ST{
    int mx[N][20];
    inline void build(){
        rep(i,1,n) mx[i][0]=val[id[i]];
        rep(j,1,19){
            rep(i,1,n-(1<<j)+1){
                mx[i][j]=max(mx[i][j-1],mx[i+(1<<(j-1))][j-1]);
            }
        }
    }
    inline int query(int l,int r){
        int k=__lg(r-l+1);
        return max(mx[l][k],mx[r-(1<<k)+1][k]);
    }
}st;
void dfs1(int u,int f){
    fa[u]=f,dep[u]=dep[f]+1;
    sz[u]=1;
    for(edge x:g[u]){
        int v=x.v,w=x.w;
        if(v==f) continue;
        val[v]=w,dfs1(v,u);
        sz[u]+=sz[v];
        if(sz[v]>sz[hson[u]]) hson[u]=v;
    }
}
void dfs2(int u,int tp){
    top[u]=tp;
    dfn[u]=++dfncnt,id[dfncnt]=u;
    if(hson[u]) dfs2(hson[u],tp);
    for(edge x:g[u]){
        int v=x.v;
        if(v==hson[u]||v==fa[u]) continue;
        dfs2(v,v);
    }
}
inline int query(int u,int v){
    int ans=-inf;
    while(top[u]!=top[v]){
        if(dep[top[u]]<dep[top[v]]) swap(u,v);
        ans=max(ans,st.query(dfn[top[u]],dfn[u]));
        u=fa[top[u]];
    }
    if(u==v) return ans;
    if(dep[u]>dep[v]) swap(u,v);
    ans=max(ans,st.query(dfn[u]+1,dfn[v]));
    return ans;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>m;
    rep(i,1,m){
        cin>>e[i].u>>e[i].v>>e[i].w;
        e[i].id=i;
    }
    sort(e+1,e+m+1,cmp),dsu.init(n);
    rep(i,1,m){
        int u=e[i].u,v=e[i].v,w=e[i].w;
        if(dsu.query(u,v)) continue;
        dsu.merge(u,v);
        mst+=w,vis[e[i].id]=1;
        g[u].push_back({v,w});
        g[v].push_back({u,w});
    }
    dfs1(1,0),dfs2(1,1);
    st.build();
    sort(e+1,e+m+1,cmp2);
    rep(i,1,m){
        if(vis[i]) cout<<mst<<'\n';
        else cout<<mst-query(e[i].u,e[i].v)+e[i].w<<'\n';
    }
    return 0;
}
```

---

### 题解 6：题解：AT_past202004_o 可変全域木

- 作者：andyli（UID 84282）
- 发布时间：2024-04-24 13:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ckts8981

先求原图的最小生成树，对于在最小生成树的边，答案为最小生成树的权重。对于不在最小生成树的边，可以证明包含该边且权重最小的生成树与原最小生成树相差最多一条边。设连接的两个点为 $u,v$，在最小生成树里 $u$ 到 $v$ 的路径上找一条边断掉，连接这条边，则得到的一定仍为原图的一颗生成树。断掉权值最大的边能使新树的权值最小，故只需每次求出路径最大值。  

```cpp
int main() {
    dR(int, n, m);
    auto g = read_graph<int>(n, m);
    auto [cost, in, mst] = kruskal<i64>(g);
    Tree tree(mst);
    Static_Tree_Monoid<decltype(tree), Monoid_Max<int>, true> st(tree, [&](int i) { return mst.edges[i].cost; });
    _for (i, m) {
        if (in[i]) {
            print(cost);
        }
        else {
            auto&& e = g.edges[i];
            print(cost + e.cost - st.prod_path(e.from, e.to));
        }
    }
    return 0;
}
```

---

