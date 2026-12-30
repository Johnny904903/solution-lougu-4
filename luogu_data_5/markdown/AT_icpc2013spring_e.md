# AT_icpc2013spring_e 最小生成树

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 倍增, 生成树, 树链剖分
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_icpc2013spring_e

## 题目描述

给定一个 $n$ 个点 $m$ 条边（$n\le 10^5,m\le 2\times 10^5$）的无向带权图。
求出分别删除每一条边后，最小生成树的权值。无解输出 `-1`。

## 输入格式

第一行输入两个数，$n$ 和 $m$。
接下来 $m$ 行，对于第 $i+1$ 行，输入 $a_i\ b_i\ w_i$，代表一条边连接 $a_i,b_i$，边权为 $w_i$。
保证输入的图是简单图，即没有重边和自环。

## 输出格式

输出 $m$ 行。
第 $i$ 行代表删去第 $i$ 条边后最小生成树的权值。无解输出 `-1`。

## 样例

### 样例输入 #1

```text
4 6
1 2 2
1 3 6
1 4 3
2 3 1
2 4 4
3 4 5
```

### 样例输出 #1

```text
8
6
7
10
6
6
```

### 样例输入 #2

```text
4 4
1 2 1
1 3 10
2 3 100
3 4 1000
```

### 样例输出 #2

```text
1110
1101
1011
-1
```

### 样例输入 #3

```text
7 10
1 2 1
1 3 2
2 3 3
2 4 4
2 5 5
3 6 6
3 7 7
4 5 8
5 6 9
6 7 10
```

### 样例输出 #3

```text
27
26
25
29
28
28
28
25
25
25
```

### 样例输入 #4

```text
3 1
1 3 999
```

### 样例输出 #4

```text
-1
```

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_ICPC2013SPRING_E 最小生成树

- 作者：Harekaze（UID 581199）
- 发布时间：2025-09-30 18:41
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/7yu55nwq

话说现在都流行出原题了吗。

## 1. 题目分析

为了表述简便，我们记在最小生成树中的边为树边，不在最小生成树中的边为非树边。

很显然，如果删除的这条边不属于最小生成树的话，对答案没有影响。

那么如果在最小生成树里呢？我们就要对这条边进行替换。一棵树里如果断掉其中一条边 $u-v$，那么整棵树会变成两个连通分量，我们记这两个连通分量为 $S_1$ 与 $S_2$。现在 $S_2$ 需要连上 $S_1$，其实从 $v$ 引一条边到 $S_1$ 就可以保证联通。如果要找最小生成树呢？就找以 $v$ 开始连向 $S_1$ 的最小的边就行了。我们用线段树维护每条边删除后可替换的最小的边，这是容易的。

对于非树边 $u-v$，它可以替换 $u$ 到 $v$ 路径上的任何一条树边。因为移除路径上的任意树边都会断开  $u$ 和 $v$ 所在的连通分量，而这条非树边正好可以重新连接它们。

复杂度是 $O(m\log^2n)$ 的。

## 2. 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+5;bool vis[N];
ll cnt,f[N],p[N],id[N],top[N];
ll dep[N],dfn[N],siz[N],son[N],ans[N];
vector<pair<ll,ll>>g[N];
struct node{ll l,r,w,lz;};
struct edge{ll u,v,w,id;}a[N];
inline ll find(ll x){return f[x]==x?x:f[x]=find(f[x]);}
inline bool cmp(edge a,edge b){return a.w<b.w;}
void dfs1(ll u,ll fa)
{
	p[u]=fa,dep[u]=dep[fa]+1,siz[u]=1;
	for(auto i:g[u])
	{
		ll v=i.first,x=i.second;
		if(v==fa)continue;
		dfs1(v,u);
		siz[u]+=siz[v],id[x]=v;
		if(!son[u]||siz[son[u]]<siz[v])son[u]=v; 
	}
}
void dfs2(ll u,ll t)
{
	top[u]=t,dfn[u]=++cnt;
	if(!son[u])return;
	dfs2(son[u],t);
	for(auto i:g[u])
	{
		int v=i.first;
		if(v!=p[u]&&v!=son[u])dfs2(v,v);
	}
}
struct SEG
{
	ll n;
	vector<node>t;
	SEG(ll x):n(x),t(x*4+5){}
	inline void pushup(ll x){t[x].w=min(t[x*2].w,t[x*2+1].w);}
	inline void pushdown(ll x)
	{
		t[x*2].w=min(t[x*2].w,t[x].lz);
		t[x*2+1].w=min(t[x*2+1].w,t[x].lz);
		t[x*2].lz=min(t[x*2].lz,t[x].lz),t[x*2+1].lz=min(t[x*2+1].lz,t[x].lz);
		t[x].lz=1e18;
	}
	void build(ll x,ll l,ll r)
	{
		t[x].l=l;
		t[x].r=r;
		t[x].w=t[x].lz=1e18;
		if(l==r)return;
		ll mid=(l+r)>>1;
		build(x*2,l,mid);
		build(x*2+1,mid+1,r);
		pushup(x);
	}
	void update(ll x,ll l,ll r,ll k)
	{
		if(t[x].l>r||t[x].r<l)return;
		if(t[x].l>=l&&t[x].r<=r)
		{
			t[x].w=min(t[x].w,k);
			t[x].lz=min(t[x].lz,k);
			return;
		}
		if(t[x].lz!=1e18)pushdown(x);
		ll mid=(t[x].l+t[x].r)>>1;
		if(l<=mid)update(x*2,l,r,k);
		if(r>mid)update(x*2+1,l,r,k);
		pushup(x);
	}
	ll query(ll x,ll d)
	{
		if(t[x].l==t[x].r)return t[x].w;
		if(t[x].lz!=1e18)pushdown(x);
		ll ans=1e18,mid=(t[x].l+t[x].r)>>1;
		if(d<=mid)ans=min(ans,query(x*2,d));
		else ans=min(ans,query(x*2+1,d));
		return ans; 
	}
};
void update(SEG &t,ll u,ll v,ll k)
{
	while(top[u]!=top[v])
	{
		if(dep[top[u]]<dep[top[v]])swap(u,v);
		t.update(1,dfn[top[u]],dfn[u],k);
		u=p[top[u]];
	}
	if(dep[u]>dep[v])swap(u,v);
	t.update(1,dfn[u]+1,dfn[v],k);
}
int main()
{
	ll n,m,now=0;
	scanf("%lld%lld",&n,&m);
	for(ll i=1;i<=m;i++)scanf("%lld%lld%lld",&a[i].u,&a[i].v,&a[i].w),a[i].id=i;
	for(ll i=1;i<=n;i++)f[i]=i;
	sort(a+1,a+1+m,cmp);
	for(ll i=1;i<=m;i++)
	{
		ll x=find(a[i].u);
		ll y=find(a[i].v);
		if(x!=y)
		{
			f[x]=y,now+=a[i].w;
			g[a[i].u].emplace_back(a[i].v,i);
			g[a[i].v].emplace_back(a[i].u,i);
			vis[i]=true;
		}
	}
	for(ll i=1;i<=n;i++)
	{
		if(find(i)!=find(1))
		{
			for(int i=1;i<=m;i++)printf("-1\n");
			return 0;
		}
	}
	SEG t(n);t.build(1,1,n);
	dfs1(1,0),dfs2(1,1);
	for(ll i=1;i<=m;i++)if(!vis[i])update(t,a[i].u,a[i].v,a[i].w);
	for(ll i=1;i<=m;i++)
	{
		if(!vis[i])
		{
			ans[a[i].id]=now;
			continue;
		}
		ll rnow=t.query(1,dfn[id[i]]);
		if(rnow==1e18)ans[a[i].id]=-1;
		else ans[a[i].id]=now-a[i].w+rnow;
	}
	for(ll i=1;i<=m;i++)printf("%lld\n",ans[i]);
	return 0;
}
```

---

### 题解 2：题解：AT_icpc2013spring_e 最小生成树

- 作者：Fire_flys（UID 803348）
- 发布时间：2025-09-30 12:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/er5oefwa

跟今年某比赛八级的题目一毛一样的题来了。

题面是个人都能看懂，不过多赘述。一个很显然的想法：如果当前这条边不在最小生成树上，那么删掉这条边以后不改变原先图的最小生成树权值大小，所以只要判断一下是否在生成树上即可。

我们主要看在最小生成树上的边怎么处理。

我们可以贪心地想：把当前这条边换掉以后，我们就要选取一条能让树再次联通的一条边并且边的权值最小。那怎么去找到这条边呢？注意到，对于一条不在最小生成树上的边连接的两个节点 $u$，$v$，可以对最小生成树上 $u$ 到 $v$ 的路径上的所有边产生贡献，即当最小生成树上 $u$，$v$ 两个节点之间路径上的某条边被删除掉时，这条非树边就有可能代替被删掉的边变成新的最小生成树上的边。

这时候，我们就要提到[某个特别喜欢用线段树乱搞任何题目的人](https://www.luogu.com.cn/user/801106)最爱的算法树链剖分了。树链剖分可以维护树上任意两个节点的路径。我们只需要对最小生成树进行树链剖分，然后将每条非树边对可能产生的贡献通过树链剖分记录在两个点的路径上，然后每次计算的时候就只需要用线段树啥的去维护一下记录的贡献里面最小的那条边，用原先的最小生成树权值减去当前要删除的这条边的权值再加上你线段树维护的最小值那条边即可。至于删掉以后无法生成最小生成树的情况，我们初始化一个极小值，如果你最后在统计答案的时候发现删除这条边后两个节点中间的路径用线段树维护后还是极大值，那就说明这条被删除的边是唯一连接两个节点的边。

代码扔下面了，感谢[某个特别喜欢用线段树乱搞任何题目的人](https://www.luogu.com.cn/user/801106)帮我调代码。不然我感觉我还得因为一个树上转区间问题调很久。

```
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10;
#define int long long
#define pii pair<int,int>
#define mp(i,j) make_pair(i,j)
const int inf=1e18;
int dep[N],fa[N],f[N],son[N],n,m,siz[N];
struct ed{
	int a,b,c,id;
}e[N],edge[N];
int ans[N],tot=0,w[N],num,dfn[N],top[N];
vector<pii> g[N];
int findx(int x){
	if(f[x]!=x)f[x]=findx(f[x]);
	return f[x];
}
bool vis[N];
bool cmp(ed &x,ed &y){
	return x.c<y.c;
}
void kruscal(){
	for(int i=1;i<=n;i++)f[i]=i;
	sort(e+1,e+1+m,cmp);
	int cnt=0;
	for(int i=1;i<=m;i++){
		if(e[i].a==e[i].b)continue;
		int fx=findx(e[i].a),fy=findx(e[i].b);
		if(fx!=fy){
			f[fx]=fy;
			tot+=e[i].c;
			cnt++;vis[e[i].id]=true;
			g[e[i].a].push_back(mp(e[i].b,e[i].c));
			g[e[i].b].push_back(mp(e[i].a,e[i].c));
		}
		if(cnt==n-1)break;
	}
}
//kruscal部分 
void dfs(int u,int ff){
	fa[u]=ff;dep[u]=dep[ff]+1;siz[u]=1;
	for(pii p:g[u]){
		int v=p.first;
		//cout<<"v:"<<v<<"\n";
		if(v==ff)continue;
		dfs(v,u);
		siz[u]+=siz[v];
		if(son[u]==0||siz[v]>siz[son[u]])son[u]=v;
	}
}
void dfs2(int u,int topx){
	top[u]=topx;
	dfn[u]=++num;
	if(!son[u])return;
	dfs2(son[u],topx);
	for(pii p:g[u]){
		int v=p.first;
		if(v!=son[u]&&v!=fa[u])dfs2(v,v);
	}
}

//线段树 
struct seg{
	int tag[N<<2],minn[N<<2];
	void push_up(int x){
		minn[x]=min(minn[x*2],minn[x*2+1]);
	}
	void addtag(int x,int val){
		tag[x]=min(tag[x],val);
		minn[x]=min(minn[x],val);
	}
	void push_down(int x){
		if(tag[x]!=inf){
			addtag(x*2,tag[x]);
			addtag(x*2+1,tag[x]);
			tag[x]=inf;
		}
	}
	void build(int l,int r,int x){
		tag[x]=inf;
		if(l==r){
			minn[x]=inf;
			tag[x]=inf;
			return;
		}
		int mid=l+r>>1;
		build(l,mid,x*2);
		build(mid+1,r,x*2+1);
		push_up(x);
	}
	void update(int L,int R,int l,int r,int x,int k){
		if(L<=l&&r<=R){
			addtag(x,k);
			return;
		}
		push_down(x);
		int mid=l+r>>1;
		if(L<=mid)update(L,R,l,mid,x*2,k);
		if(R>mid)update(L,R,mid+1,r,x*2+1,k);
		push_up(x);
	}
	int ask(int L,int R,int l,int r,int x){
		if(L<=l&&r<=R)return minn[x];
		push_down(x);
		int mid=l+r>>1,res=inf;
		if(L<=mid)res=min(res,ask(L,R,l,mid,x*2));
		if(R>mid)res=min(res,ask(L,R,mid+1,r,x*2+1));
		return res;
	}
}tree;
void update(int u,int v,int k){
	while(top[u]!=top[v]){
		//cout<<"u="<<u<<" v="<<v<<"\n";
		if(dep[top[u]]<dep[top[v]])swap(u,v);
		tree.update(dfn[top[u]],dfn[u],1,n,1,k);
		u=fa[top[u]];
	}
	if(dep[u]>dep[v])swap(u,v);
	if(u!=v)tree.update(dfn[son[u]],dfn[v],1,n,1,k);
}
int ask(int u,int v){
	int res=inf;
	while(top[u]!=top[v]){
		if(dep[top[u]]<dep[top[v]])swap(u,v);
		res=min(res,tree.ask(dfn[top[u]],dfn[u],1,n,1));
		u=fa[top[u]];
	}
	if(dep[u]>dep[v])swap(u,v);
	if(u!=v)res=min(res,tree.ask(dfn[son[u]],dfn[v],1,n,1));
	return res;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>e[i].a>>e[i].b>>e[i].c;
		edge[i].a=e[i].a;edge[i].b=e[i].b;edge[i].c=e[i].c;
		e[i].id=i;
	}
	kruscal();
	dfs(1,0);dfs2(1,1);
//	for(int i=1;i<=n;i++) cout<<top[i]<<" ";
//	cout<<"\n";
	tree.build(1,n,1);
	for(int i=1;i<=m;i++){
		int u=edge[i].a,v=edge[i].b;
		if(!vis[i]){
			ans[i]=tot;
			update(u,v,edge[i].c);
		}
	}
	for(int i=1;i<=m;i++){
		if(!vis[i])cout<<tot<<"\n";
		else{
			int res=ask(edge[i].a,edge[i].b);
			if(res>=inf)cout<<"-1\n";
			else cout<<tot-edge[i].c+res<<"\n";
		}
	}
	return 0;
}
```

---

### 题解 3：题解：AT_icpc2013spring_e 最小生成树

- 作者：Your_Name（UID 681229）
- 发布时间：2025-09-29 09:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9b6lfegx

## 题解
这里提供一种非常好写的做法——并查集。

遇到这种和最小生成树有关的题，一个基础的想法是先把不做修改的最小生成树求出来。然后发现只有在这个最小生成树上的边删掉才对答案有影响，不然就是原来的答案。

再看图：

![](https://cdn.luogu.com.cn/upload/image_hosting/im76grgt.png)

发现当我们把任意一条蓝色边删掉之后只要把红色边加上就可以让树重新联通，因为他们整体构成了一个环。

这时候我们再发现答案一定是把要删的边去掉再加一条边，即为原来的最小生成树边权和减去这条边的边权再加上新加的那条边。因为只要加一条边就能让两个联通块联通了。那么显然与自身无关的变量只有新加的那条边。

于是问题就变成了用非树边 $(u,v)$ 覆盖树上路径 $(u,v)$，并找到覆盖了每条边的边权最小的非树边。

直接树剖显然可以，但这里讲的是更好写的并查集。

首先发现，如果我们的非树边是按照边权升序排序的，那么每条树边的有效覆盖只有第一次，也就是说每条树边只会被覆盖一次。

于是直接用并查集暴力跳，每次把自己和父亲合并，直到两端点相会。具体实现上，我们只要把边挂在深度较大的点上就行，细节看代码。

总体来说还是很好写的。
## AC_Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define PII pair<int, int>
#define xx first
#define yy second
const int N = 1e6 + 10;
int ww[N], n, m, fa[N], mi, dep[N], ans[N], f[N], re[N];
struct node{int u, v, w, id;};
vector<node> e, g;
vector<PII> G[N];
bool fl[N];
int find(int x){
	if(fa[x] != x)fa[x] = find(fa[x]);
	return fa[x];
}
void dfs(int x, int fa){
	f[x] = fa;
	dep[x] = dep[fa] + 1;
	for(auto i : G[x]){
		if(i.xx == fa)continue;
		re[i.yy] = i.xx;//映射一下是哪个点
		dfs(i.xx, x);
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	for(int i = 1; i <= n; i ++)fa[i] = i;
	for(int i = 1; i <= m; i ++){
		int u, v, w;
		cin >> u >> v >> w;
		ww[i] = w;
		e.push_back({u, v, w, i});
	}
	sort(e.begin(), e.end(), [](auto a, auto b){
		return a.w < b.w;
	});
	for(int i = 0; i < m; i ++){
		int x = find(e[i].u), y = find(e[i].v);
		if(x == y){
			g.push_back(e[i]);
			continue;
		}
		fl[e[i].id] = 1;
		G[e[i].u].push_back({e[i].v, e[i].id});
		G[e[i].v].push_back({e[i].u, e[i].id});//建树
		mi += e[i].w;//原来的答案
		fa[x] = y;
	}
	for(int i = 2; i <= n; i ++){
		if(find(i) != find(1)){
			for(int j = 1; j <= m; j ++)cout << -1 << '\n';//注意要输出m个，卡了我半天
			return 0;
		}
	}
	dfs(1, 0);
	for(int i = 1; i <= n; i ++)ans[i] = -1, fa[i] = i;
	for(auto i : g){
		int u = find(i.u), v = find(i.v), w = i.w;
		while(u != v){
			if(dep[u] < dep[v])swap(u, v);//跳深的
			ans[u] = w;//第一次覆盖更新答案
			fa[u] = find(f[u]);//合并
			u = find(u);//跳
		}
	}
	for(int i = 1; i <= m; i ++){
		if(fl[i]){
			if(ans[re[i]] == -1)cout << -1 << '\n';
			else cout << mi - ww[i] + ans[re[i]] << '\n';
		}else cout << mi << '\n';
	}
	return 0;
}
```
_完结撒花。_

---

### 题解 4：题解：AT_icpc2013spring_e 最小生成树

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-09-27 19:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wc6n93ph

今天的 GESP 八级原题！

一亿做法，这里讲几种。


## 暴力

~~常熟小，在 GESP 中过了。~~

## 树剖

最显然的，先求出最小生成树，然后对非树边删了没关系，对于树边，找出经过它的非树边中最小值即可。

于是按边权从大到小加入非树边，就变成链上覆盖了，时间复杂度 $O (n\log^2n)$。

## 线段树分治与 LCT

注意到是删边，于是规定时刻 $i$ 第 $i$ 条边不存在，线段树分治后用 LCT 维护动态 MST 即可，也是 $O(n\log^2n)$ 的，但常数略大。

## 维护从子树出发的边

求出最小生成树，设 $f_x$ 为以 $x$ 为根的子树中的点为起点连出子树的非树边，那么断掉 $x$ 到 $fa_x$ 的边的答案就是 $f$ 中的最小值，可用启发式合并、线段树合并、可并堆都可以维护，$O(n\log n) \sim O(n\log^2n)$。

## 差分

还是求出最小生成树，对于一条非树边设连接了 $x,y$，在同时满足以下条件的点中打上一个加入这条边的标记：

1. 是 $x,y$ 的 LCA 的儿子。

2. 是 $x$ 或 $y$ 的祖先。

再在 $x,y$ 上打一个删除的标记，最后遍历这棵树，用个堆维护即可。注意特判返祖边的情况。

还有很多，就不一一列举了，欢迎补充！毕竟是板子，代码很好写，就不放了。

---

### 题解 5：题解：AT_icpc2013spring_e 最小生成树

- 作者：beloved_vocaloid（UID 678881）
- 发布时间：2025-08-25 17:47
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/at9d4262

~~MST 可爱！~~

--------------------

UPD：改正了一个拼写错误，感谢管理。

当年就个位数的人过的题现在变成了板子，这就是 OI 的进化速度吗。

先跑一遍 kruskal，求出原图的最小生成树。

考虑两种边，在原图的最小生成树上的边和不在的边。

不在的边，删了也没有影响，所以直接输出。

所以重点是如何处理在最小生成树上的边。

注意到，如果你删了一条边，一定需要另外找一条路径连接这条边的两个端点。

那么这个可以直接跑倍增解决。

---

### 题解 6：题解：AT_icpc2013spring_e 最小生成树

- 作者：ZHR100102（UID 947153）
- 发布时间：2025-09-30 17:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wjt3ahvb

[Blog](https://www.cnblogs.com/zhr0102/p/19121537)

板、典、原。

不难想到我们可以**先找出原图的 MST**，然后对于不在 MST 上的边，删掉它也不会影响答案。因此我们**只需要考虑在 MST 上的边**删掉有什么影响即可。

假设当前被删掉的边为 $e$，两个端点为 $u, v$，那么如果要使得 MST 继续保持连通，则添加的新边 $(a, b)$ 需要满足 $e$ 在**原 MST 里 $\bm{a \to b}$ 的路径上**。在此基础上，找到这些边的边权最小值，就可以求出新的 MST 了。

考虑如何找到满足要求的边权最小值，显然我们可以让**非 MST 边去反过来贡献树边**，给 $a\to b$ 路径上的每一条边取一个最小值。最后删除边 $e$ 的时候只需查询 $e$ 上被覆盖的边权最小值即可。显然可以用**树剖**实现，时间复杂度 $O(n\log^2 n)$。

但是树剖还是太困难了，于是我们换一种简单的思路来实现。注意到这是个**树链覆盖**的操作，且最后覆盖的值**由最小值决定**。所以可以将边按权值排序之后，从小到大依次覆盖未被覆盖过的 MST 树边，这个显然可以用**并查集**进行维护，具体维护的是每个节点未被覆盖的深度最深的祖先（包括自己）。因为均摊下来**每条边最多只会覆盖一次**，所以最后的时间复杂度为 $O(n\log n)$。瓶颈在于排序。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
using pi = pair<int, int>;
const int N = 100005, M = 400005;
const ll inf = 0x3f3f3f3f3f3f3f3f;
int n, m;
ll res = 0, ans[M], ysans[M];
vector<pi> g[N];
bool inmst[M];
struct Edge{
    int u, v, id;
    ll w;
    bool operator < (const Edge & t) const{
        return (w < t.w);
    }
}e[M];
struct DSU{
    int fa[N];
    void init()
    {
        for(int i = 1; i <= n; i++) fa[i] = i;
    }
    int findf(int x)
    {
        if(fa[x] != x) fa[x] = findf(fa[x]);
        return fa[x];
    }
    void combine(int x, int y)
    {
        int fx = findf(x), fy = findf(y);
        fa[fx] = fy;
    }
}dsu1, dsu2;
int dep[N], bleg[N], fax[N];
void dfs(int u, int fa)
{
    dep[u] = dep[fa] + 1;
    fax[u] = fa;
    for(auto eg : g[u])
    {
        int v = eg.fi, eid = eg.se;
        if(v == fa) continue;
        dfs(v, u);
        bleg[v] = eid;
    }
}
void update(int u, int v, ll w)
{
    u = dsu2.findf(u), v = dsu2.findf(v);
    while(u != v)
    {
        if(dep[u] < dep[v]) swap(u, v);
        ans[bleg[u]] = w;
        dsu2.combine(u, fax[u]);
        u = dsu2.findf(u);
    }
}
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for(int i = 1; i <= m; i++)
    {
        int u, v, w;
        cin >> u >> v >> w;
        e[i] = {u, v, i, w};
    }
    sort(e + 1, e + m + 1);
    memset(ans, -0x3f, sizeof(ans));
    dsu1.init();
    dsu2.init();
    for(int i = 1; i <= m; i++)
    {
        int u = e[i].u, v = e[i].v, w = e[i].w;
        if(dsu1.findf(u) != dsu1.findf(v))
        {
            dsu1.combine(u, v);
            res += w;
            g[u].push_back({v, i});
            g[v].push_back({u, i});
            inmst[i] = 1;
        }
    }
    dfs(1, 0);
    for(int i = 1; i <= m; i++)
    {
        int u = e[i].u, v = e[i].v, w = e[i].w;
        if(!inmst[i]) update(u, v, w);
    }
    for(int i = 1; i <= m; i++)
    {
        int u = e[i].u, v = e[i].v, w = e[i].w, qid = e[i].id;
        if(!inmst[i]) ysans[qid] = res;
        else ysans[qid] = res - w + ans[i];
    }
    for(int i = 1; i <= m; i++) cout << (ysans[i] < 0 ? -1 : ysans[i]) << "\n";
    return 0;
}
```

另一种做法好像是类似次小生成树，用倍增去做，但是我不会。

---

### 题解 7：题解：AT_icpc2013spring_e 最小生成树

- 作者：forever516（UID 808773）
- 发布时间：2025-09-29 20:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6l15bh4d

看了题解区居然没人给出代码，于是我痛定思痛，来写一篇题解。
# 题意
题意十分清晰，不做赘述。

# 解法
其实~~非常简单~~，我们可以发现，只要先跑一遍 kruskal，求出原图的最小生成树，然后接下来的操作就变简单了。

删边的时候，我们要注意这些边可以分成两类：
1. 在原图的最小生成树上的边。
2. 不在原图的最小生成树上的边。

对于不在的边，删了也没有影响，所以直接输出原本跑一遍生成树的答案。

对于在的边，就稍微有一点麻烦了，可以发现，如果删了一条边，一定需要另外找一条路径连接这条边的两个端点。

那么应该怎么找？

我们对于水一点的数据可以暴力往上跳：
```cpp
void jump(int x,int y,int z) {
    while(top[x]!=top[y]){
    	if(d[top[x]]<d[top[y]])swap(x,y);
    	int tmp=x;
    	while(d[tmp]>=d[top[x]])s[tmp]=min(s[tmp],z),tmp=fa[tmp];
    	x=fa[top[x]];
	}
	if(d[x]<d[y])swap(x,y);
	while(d[x]>d[y])s[x]=min(s[x],z),x=fa[x];
}
```
每一个在生成树上的边，都去预处理一下，找到删掉后的最优替换路径。

于是代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10,INF=1e18;
int n,m,s[N],f[N],fa[N],d[N],top[N],ans=0,si[N],son[N];
bool fl[N];
struct edge {
    int u,v,w,num;
}e[N];
bool cmp(edge &x, edge &y) {
    return x.w<y.w;
}
bool cmp2(edge &x, edge &y) {
    return x.num<y.num;
}
int find(int u) {
    if (f[u]!=u)return f[u]=find(f[u]);
    return f[u];
}
vector<int> g[N];
void dfs1(int u,int fat){
	fa[u]=fat,d[u]=d[fat]+1,si[u]=1;
	for(int v:g[u]){
		if(v!=fat){
			dfs1(v,u),si[u]+=si[v];
			if(!son[u]||si[son[u]]<si[v])son[u]=v;
		}
	}
}
void dfs2(int u,int to){
	top[u]=to;
	if(!son[u])return;
	dfs2(son[u],to);
	for(int v:g[u])if(v!=fa[u]&&v!=son[u])dfs2(v,v);
}
void jump(int x,int y,int z) {
    while(top[x]!=top[y]){
    	if(d[top[x]]<d[top[y]])swap(x,y);
    	int tmp=x;
    	while(d[tmp]>=d[top[x]])s[tmp]=min(s[tmp],z),tmp=fa[tmp];
    	x=fa[top[x]];
	}
	if(d[x]<d[y])swap(x,y);
	while(d[x]>d[y])s[x]=min(s[x],z),x=fa[x];
}
signed main() {
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>m,fill(s,s+n+1,INF);
    for (int i=1;i<=m;i++)cin>>e[i].u>>e[i].v>>e[i].w,e[i].num=i;
    sort(e+1,e+m+1,cmp),iota(f+1,f+n+1,1);
    for (int i =1;i<=m;i++){
        int a=find(e[i].u),b=find(e[i].v),w=e[i].w;
        if(a!=b)f[a]=b,ans+=w,g[e[i].u].push_back(e[i].v),g[e[i].v].push_back(e[i].u),fl[e[i].num]=1;
    }
    dfs1(1,0),dfs2(1,1),sort(e+1,e+m+1,cmp2);
    for(int i=1;i<=m;i++)if(!fl[i])jump(e[i].u,e[i].v,e[i].w);
    for(int i=1;i<=m;i++){
    	if(!fl[i])cout<<ans<<"\n";
    	else{
    		int t=d[e[i].u]>d[e[i].v]?e[i].u:e[i].v;
    		if(s[t]<INF)cout<<(ans-e[i].w+s[t])<<"\n";
    		else cout<<"-1\n";
		}
	}
    return 0;
}
```
对于这个代码，可以通过那道数据更水的[题目](https://www.luogu.com.cn/problem/P14080)，但是这题会在最后两个点超时。

那么怎么优化？

可以发现，时间复杂度瓶颈在于往上跳，所以要想办法优化这里。

对于树链剖分上跳，其实可以用线段树优化，这样一个线性上跳就可以优化为一个 log。

综上，本题真正的代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ls(x) x<<1
#define rs(x) x<<1|1 
const int N =2e5+10,INF=1e18;
int n,m,s[N<<2],f[N],fa[N],d[N],top[N],ans=0,si[N],son[N],pos[N],idx=0;
bool fl[N];
struct edge {
    int u,v,w,num;
}e[N];
bool cmp(edge &x, edge &y) {
    return x.w<y.w;
}
bool cmp2(edge &x, edge &y) {
    return x.num<y.num;
}
int find(int u) {
    if (f[u]!=u)return f[u]=find(f[u]);
    return f[u];
}
vector<int> g[N];
void pushdown(int p) {
    if(s[p]!=INF)s[ls(p)]=min(s[ls(p)],s[p]),s[rs(p)]=min(s[rs(p)],s[p]),s[p]=INF;
}
void update(int p,int l,int r,int ql,int qr,int k){
	if(ql<=l&&r<=qr)return s[p]=min(s[p],k),void();
	pushdown(p);
	int mid=(l+r)>>1;
	if(ql<=mid)update(ls(p),l,mid,ql,qr,k);
	if(qr>mid)update(rs(p),mid+1,r,ql,qr,k);
}
int query(int p,int l,int r,int k){
	if(l==r)return s[p];
	pushdown(p);
	int mid=(l+r)>>1;
	if(k<=mid)return query(ls(p),l,mid,k);
	return query(rs(p),mid+1,r,k);
}
void dfs1(int u,int fat){
	fa[u]=fat,d[u]=d[fat]+1,si[u]=1;
	for(int v:g[u]){
		if(v!=fat){
			dfs1(v,u),si[u]+=si[v];
			if(!son[u]||si[son[u]]<si[v])son[u]=v;
		}
	}
}
void dfs2(int u,int to){
	top[u]=to,pos[u]=++idx;
	if(!son[u])return;
	dfs2(son[u],to);
	for(int v:g[u])if(v!=fa[u]&&v!=son[u])dfs2(v,v);
}
void jump(int x,int y,int z) {
    while(top[x]!=top[y]){
    	if(d[top[x]]<d[top[y]])swap(x,y);
    	update(1,1,n,pos[top[x]],pos[x],z);
    	x=fa[top[x]];
	}
	if(d[x]<d[y])swap(x,y);
	if(x!=y)update(1,1,n,pos[y]+1,pos[x],z);
}
signed main() {
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>m,fill(s+1,s+4*n+1,INF);
    for (int i=1;i<=m;i++)cin>>e[i].u>>e[i].v>>e[i].w,e[i].num=i;
    sort(e+1,e+m+1,cmp),iota(f+1,f+n+1,1);
    for (int i =1;i<=m;i++){
        int a=find(e[i].u),b=find(e[i].v),w=e[i].w;
        if(a!=b)f[a]=b,ans+=w,g[e[i].u].push_back(e[i].v),g[e[i].v].push_back(e[i].u),fl[e[i].num]=1;
    }
    dfs1(1,0),dfs2(1,1),sort(e+1,e+m+1,cmp2);
    for(int i=1;i<=m;i++)if(!fl[i])jump(e[i].u,e[i].v,e[i].w);
    for(int i=1;i<=m;i++){
    	if(!fl[i])cout<<ans<<"\n";
    	else{
    		int t=d[e[i].u]>d[e[i].v]?e[i].u:e[i].v;
    		int res=query(1,1,n,pos[t]);
    		if(res<INF)cout<<(ans-e[i].w+res)<<"\n";
    		else cout<<"-1\n";
		}
	}
    return 0;
}
```
[提交记录](https://atcoder.jp/contests/JAG2013Spring/submissions/69730595)在这。

---

### 题解 8：题解：AT_icpc2013spring_e 最小生成树

- 作者：MoCaRabbit（UID 886055）
- 发布时间：2025-08-25 19:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u2h8cigs

先求出整个图的最小生成树，如果删的这条边不在最小生成树上，那么整个图的最小生成树就是删掉那条边的最小生成树。

如果那条边在最小生成树上，那我们需要找一条边替换。

发现我们需要找来替换的边 $(u,v)$ 必须满足我们删的那条边在最小生成树上连接 $(u,v)$ 的路径上。

所以对于每条非树边 $(u,v)$，可以对树上路径 $(u,v)$ 上的所有边产生贡献，对于一条边，我们一定会替换能替换的最小的边。

所以这里这道题就转化为了一个路径取 $\min$ 的问题。

随便用树剖线段树之类的维护一下就做完了。

---

### 题解 9：题解：AT_icpc2013spring_e 最小生成树

- 作者：Crzy（UID 1657448）
- 发布时间：2025-09-27 20:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u51smunt

先把最小生成树搞出来，如果删的边不在最小生成树上，自然是没有影响，否则，考虑使用一条非树边替换这条边，我们需要的是经过 $(u,v)$ 且权值最小的那条边，考虑树剖。硬做区间取 min 可以 segment tree beats，考虑在询问之前把所有非树边按边权从大到小排序之后做区间覆盖即可。

upd 2025.10.6：补个代码，然后区间取 min 单点查显然是不用 beats 的，当时好像脑抽了。

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define arr array <int, 3>

const int N = 2e5 + 5;
int n, m, sum, p[N], x[N], y[N], z[N]; bool tag[N]; vector <int> g[N];
int fa[N]; int find(int x) { return fa[x] == x ? x : fa[x] = find(fa[x]); } 
void merge(int x, int y) { fa[find(x)] = find(y); }
namespace SGT {
    struct Seg { int l, r, v; } s[N << 2];
    #define ls (pos << 1)
    #define rs (pos << 1 | 1)
    #define mid ((s[pos].l + s[pos].r) >> 1)
    void pushdown(int pos) { if (s[pos].v != -1) s[ls].v = s[rs].v = s[pos].v, s[pos].v = -1; }
    void build(int l, int r, int pos = 1) {
        s[pos] = {l, r, -1}; if (l == r) return;
        build(l, mid, ls); build(mid + 1, r, rs);
    }
    void mdf(int l, int r, int k, int pos = 1) {
        if (l > r) return; if (l <= s[pos].l && s[pos].r <= r) return s[pos].v = k, void(); 
        pushdown(pos); if (l <= mid) mdf(l, r, k, ls); if (r > mid) mdf(l, r, k, rs);
    }
    int qry(int o, int pos = 1) {
        if (s[pos].l == s[pos].r) return s[pos].v;
        pushdown(pos); return qry(o, ls | (o > mid));
    }
}
int dep[N], f[N], siz[N], son[N], idx, dfn[N], top[N];
void dfs1(int u, int fa) {
    dep[u] = dep[f[u] = fa] + (siz[u] = 1);
    for (int v : g[u]) if (v != fa) {
        dfs1(v, u); siz[u] += siz[v];
        if (siz[v] > siz[son[u]]) son[u] = v;
    }
}
void dfs2(int u, int tp) {
    dfn[u] = ++idx; top[u] = tp; if (son[u]) dfs2(son[u], tp);
    for (int v : g[u]) if (v != f[u] && v != son[u]) dfs2(v, v);
}
void mdf(int x, int y, int k) {
    for (; top[x] != top[y]; x = f[top[x]]) {
        if (dep[top[x]] < dep[top[y]]) swap(x, y);
        SGT::mdf(dfn[top[x]], dfn[x], k);
    } if (dep[x] > dep[y]) swap(x, y);
    SGT::mdf(dfn[x] + 1, dfn[y], k);
}
int qry(int i) {
    int x = dfn[::x[i]], y = dfn[::y[i]];
    int t = SGT::qry(max(x, y)); return t == -1 ? -1 : sum - z[i] + t;
} 

signed main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    cin >> n >> m; SGT::build(1, n);
    for (int i = 1; i <= max(n, m); i++) fa[i] = p[i] = i;
    for (int i = 1; i <= m; i++) cin >> x[i] >> y[i] >> z[i];
    sort(p + 1, p + m + 1, [](int x, int y) { return z[x] < z[y]; });
    for (int i = 1; i <= m; i++) if (find(x[p[i]]) != find(y[p[i]])) {
        merge(x[p[i]], y[p[i]]); tag[p[i]] = true; sum += z[p[i]];
        g[x[p[i]]].push_back(y[p[i]]); g[y[p[i]]].push_back(x[p[i]]);
    } vector <array <int, 3>> e;
    for (int i = 1; i <= m; i++) if (!tag[i]) e.push_back({z[i], x[i], y[i]});
    sort(e.begin(), e.end(), greater <arr>()); dfs1(1, 0); dfs2(1, 1);
    for (auto [z, x, y] : e) mdf(x, y, z); 
    for (int i = 1; i <= m; i++) cout << (!tag[i] ? sum : qry(i)) << '\n';
    return 0;
}
```

---

### 题解 10：AT_icpc2013spring_e 最小生成树

- 作者：_Yonder_（UID 696078）
- 发布时间：2025-09-27 18:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/toauz3i4

神人做法。

先求出最小生成树。

删掉的边若不在最小生成树上，则对答案无影响。

若在，则需找到一条边连接断开的两部分，注意到一个部分是原图的子树，跑 dfs 序后，问题变成求一个端点在 $[\text{dfn}_i,\text{dfn}_{i+size_i-1}]$ 内，一个端点在这之外的边，且边的值第二小，这玩意可以用 k-d tree 维护。

时间复杂度 $O(m\sqrt m)$。

---

### 题解 11：题解：AT_icpc2013spring_e 最小生成树

- 作者：a1a2a3a4a5（UID 658008）
- 发布时间：2025-09-29 20:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b93fihdm

[更好的阅读体验：](https://www.cnblogs.com/a1a2a3a4a5/p/19119498)

跑原图最小生成树，删的边不在树上答案就是这个，在树上考虑如何连接 $u$ 的连通块和 $v$ 的连通块，从非树边中选，脑子空想是类似路径差分 $\min$，但**手画**一下其实就是路径 $\min$。~~自己画！~~

非树边 $(a,b,c)$，在最小生成树上 $a→b$ 的边区间 $\min$ 一下 $c$（边权下发），查询树边输出当前边 $\min$。

---

### 题解 12：题解：AT_icpc2013spring_e 最小生成树

- 作者：zhoujiefu（UID 378915）
- 发布时间：2025-09-28 20:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w1jl6yb1

## 前言
把 $m$ 写成 $n$ 调了半个多小时。

## 做法
首先把最小生成树求出来。然后考虑删一条边。如果删的不是最小生成树上的边，对最小生成树没有任何影响，直接输出最小生成树即可。否则，一定会删掉当前边使最小生成树变成两个连通块，再加入一条端点在两个连通块中的边权最小的边。

我们站在非最小生成树边（以下简称非树边）的视角来看，对于一条非树边 $(u,v)$，它可以成为树边中在 $u$ 到 $v$ 路径上的所有边的潜在答案。

于是问题转化成了路径取 $\min$，路径求 $\min$，直接树剖就做完了。

## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define debug(x) cerr<<#x<<'='<<x<<'\n'
using namespace std;
const int N=2e5+5,inf=9e18;
int n,m,mst,dfncnt;
int fa[N],dep[N],sz[N],hson[N],top[N],dfn[N];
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
vector<int>g[N];
void dfs1(int u,int f){
    fa[u]=f,dep[u]=dep[f]+1;
    sz[u]=1;
    for(int v:g[u]){
        if(v==f) continue;
        dfs1(v,u);
        sz[u]+=sz[v];
        if(sz[v]>sz[hson[u]]) hson[u]=v;
    }
}
void dfs2(int u,int tp){
    top[u]=tp;
    dfn[u]=++dfncnt;
    if(hson[u]) dfs2(hson[u],tp);
    for(int v:g[u]){
        if(v==fa[u]||v==hson[u]) continue;
        dfs2(v,v);
    }
}
struct SGT{
    #define ls i<<1
    #define rs i<<1|1
    struct node{
        int l,r,mn,tag;
    }t[N<<2];
    inline void addtag(int i,int x){
        t[i].mn=min(t[i].mn,x);
        t[i].tag=min(t[i].tag,x);
    }
    inline void pushup(int i){
        t[i].mn=min(t[ls].mn,t[rs].mn);
    }
    inline void pushdown(int i){
        if(t[i].tag!=inf){
            addtag(ls,t[i].tag);
            addtag(rs,t[i].tag);
            t[i].tag=inf;
        }
    }
    void build(int i,int l,int r){
        t[i]={l,r,inf,inf};
        if(l==r) return;
        int mid=l+r>>1;
        build(ls,l,mid);
        build(rs,mid+1,r);
    }
    void update(int i,int l,int r,int x){
        if(l<=t[i].l&&t[i].r<=r){
            addtag(i,x);
            return;
        }
        pushdown(i);
        int mid=t[i].l+t[i].r>>1;
        if(l<=mid) update(ls,l,r,x);
        if(r>mid) update(rs,l,r,x);
        pushup(i);
    }
    int query(int i,int l,int r){
        if(l<=t[i].l&&t[i].r<=r) return t[i].mn;
        pushdown(i);
        int mid=t[i].l+t[i].r>>1,ans=inf;
        if(l<=mid) ans=query(ls,l,r);
        if(r>mid) ans=min(ans,query(rs,l,r));
        return ans;
    }
}sgt;
inline void update(int u,int v,int w){
    while(top[u]!=top[v]){
        if(dep[top[u]]<dep[top[v]]) swap(u,v);
        sgt.update(1,dfn[top[u]],dfn[u],w);
        u=fa[top[u]];
    }
    if(u==v) return;
    if(dep[u]>dep[v]) swap(u,v);
    sgt.update(1,dfn[u]+1,dfn[v],w);
}
inline int query(int u,int v){
    int ans=9e18;
    while(top[u]!=top[v]){
        if(dep[top[u]]<dep[top[v]]) swap(u,v);
        ans=min(ans,sgt.query(1,dfn[top[u]],dfn[u]));
        u=fa[top[u]];
    }
    if(u==v) return ans;
    if(dep[u]>dep[v]) swap(u,v);
    ans=min(ans,sgt.query(1,dfn[u]+1,dfn[v]));
    return ans;
}
struct DSU{
    int fa[N],sz[N];
    inline void init(int n){rep(i,1,n)fa[i]=i,sz[i]=1;}
    inline int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
    inline bool query(int x,int y){return find(x)==find(y);}
    inline void merge(int x,int y){x=find(x),y=find(y);if(x==y)return;if(sz[x]>sz[y])swap(x,y);fa[x]=y,sz[y]+=sz[x];}
}dsu;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>m;
    dsu.init(n);
    rep(i,1,m) cin>>e[i].u>>e[i].v>>e[i].w,e[i].id=i;
    sort(e+1,e+m+1,cmp);
    rep(i,1,m){
        int u=e[i].u,v=e[i].v,w=e[i].w;
        if(dsu.query(u,v)) continue;
        mst+=e[i].w,vis[e[i].id]=1;
        dsu.merge(u,v);
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs1(1,0),dfs2(1,1);
    sgt.build(1,1,n);
    sort(e+1,e+m+1,cmp2);
    rep(i,1,m){
        if(vis[i]) continue;
        update(e[i].u,e[i].v,e[i].w);
    }
    rep(i,1,m){
        if(!vis[i]) cout<<mst<<'\n';
        else{
            if(query(e[i].u,e[i].v)<inf) cout<<mst-e[i].w+query(e[i].u,e[i].v)<<'\n';
            else cout<<"-1\n";
        }
    }
    return 0;
}
```

---

### 题解 13：题解：AT_icpc2013spring_e 最小生成树

- 作者：coding_goat（UID 928805）
- 发布时间：2025-09-28 19:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yv0q5slz

~~这不是我们【数据删除】原题吗，下次使用请表明出处。~~

首先我们感受到跑出来一颗最小生成树之后，断树边之后再在外面找一条最小的能连接两棵树的边是最优的。

证明：假设有一条不连接两个不连通的边会被加入最终答案里面，那么就会在跑 MST 的时候被加入进去，不会出现在这里。

其次我们对于每条树外的边考虑它能对哪些东西造成贡献。一条连接 $u,v$ 的边能被选中，当且仅当断掉的边为 $u$ 在树上到 $v$ 的路径。所以就变成了一个给一条路径对边权取 $\min$ 的一个过程了。

前面跑 MST 可以用 Kruskal，这部分时间复杂度 $O(m\log m)$；后面可以用树剖实现，这部分时间复杂度 $O(n \log^2 n)$。

```cpp
#include<bits/stdc++.h>

#define pii pair<int,int> 
#define pll pair<long long,long long> 
#define ll long long
#define i128 __int128

#define mem(a,b) memset((a),(b),sizeof(a))
#define m0(a) memset((a),0,sizeof(a))
#define m1(a) memset(a,-1,sizeof(a))
#define lb(x) ((x)&-(x))
#define lc(x) ((x)<<1)
#define rc(x) (((x)<<1)|1)
#define pb(G,x) (G).push_back((x))
#define For(a,b,c) for(int a=(b);a<=(c);a++)
#define Rep(a,b,c) for(int a=(b);a>=(c);a--)
#define in1(a) a=read()
#define in2(a,b) a=read(), b=read()
#define in3(a,b,c) a=read(), b=read(), c=read()
#define in4(a,b,c,d) a=read(), b=read(), c=read(), d=read()
#define fst first 
#define scd second 
#define dbg puts("IAKIOI")

using namespace std;

int read() {
	int x=0,f=1; char c=getchar();
	for(;c<'0'||c>'9';c=getchar()) f=(c=='-'?-1:1); 
	for(;c<='9'&&c>='0';c=getchar()) x=(x<<1)+(x<<3)+(c^48);
	return x*f;
}
void write(int x) { if(x>=10) write(x/10); putchar('0'+x%10); }

const int mod = 998244353;
int qpo(int a,int b) {int res=1; for(;b;b>>=1,a=(a*a)%mod) if(b&1) res=res*a%mod; return res; }
int inv(int a) {return qpo(a,mod-2); }

#define maxn 200050

int n,m;
struct edge{
	int u,v,d,idx;
	bool operator<(const edge &x) const {
		return d<x.d;
	}
}ed[maxn];
bool vis[maxn];
vector<int> G[maxn];
struct Dsu {
	int fa[maxn];
	void pre(int n) {
		For(i,1,n) fa[i]=i;
	}
	int fnd(int x) {return fa[x]==x?fa[x]:fa[x]=fnd(fa[x]); }
	void uni(int x,int y) {
		fa[fnd(x)]=fnd(y);
	}
}dsu;

struct node {
	int dep,fa,siz,mxs;
	int dfn,top;
}tr[maxn]; int dfntop;

void dfs1(int u,int fa) {
	tr[u].fa=fa,tr[u].dep=tr[fa].dep+1;
	tr[u].siz=1;
	for(auto v:G[u]) if(v!=fa) {
		dfs1(v,u);
		tr[u].siz+=tr[v].siz;
		if(tr[v].siz>tr[tr[u].mxs].siz) tr[u].mxs=v;
	}
}
void dfs2(int u,int Ltop) {
	tr[u].dfn=++dfntop; tr[u].top=Ltop;
	if(tr[u].mxs) dfs2(tr[u].mxs,Ltop);
	for(auto v:G[u]) if(v!=tr[u].fa&&v!=tr[u].mxs) dfs2(v,v);
}

struct SegT {
	struct Tnode {
		int mn,tag;
	}tr[maxn<<2];
	void psu(int idx) {
		tr[idx].mn=min(tr[lc(idx)].mn,tr[rc(idx)].mn);
	}
	void psd(int idx,int l,int r) {
		if(tr[idx].tag==1e9) return ;
		tr[lc(idx)].mn=min(tr[lc(idx)].mn,tr[idx].tag);
		tr[rc(idx)].mn=min(tr[rc(idx)].mn,tr[idx].tag);
		tr[lc(idx)].tag=min(tr[lc(idx)].tag,tr[idx].tag);
		tr[rc(idx)].tag=min(tr[rc(idx)].tag,tr[idx].tag);
		tr[idx].tag=1e9;
	}
	void build(int idx,int l,int r) {
		tr[idx].mn=tr[idx].tag=1e9;
		if(l==r) return ;
		int mid=l+r>>1;
		build(lc(idx),l,mid);
		build(rc(idx),mid+1,r);
		psu(idx);
	}
	void modi(int idx,int l,int r,int L,int R,int val) {
		if(L<=l&&r<=R) {
			tr[idx].mn=min(tr[idx].mn,val);
			tr[idx].tag=min(tr[idx].tag,val);
			return;
		}
		psd(idx,l,r);
		int mid=l+r>>1;
		if(L<=mid) modi(lc(idx),l,mid,L,R,val);
		if(R>mid) modi(rc(idx),mid+1,r,L,R,val);
		psu(idx);
	}
	int query(int idx,int l,int r,int L,int R) {
		if(L<=l&&r<=R) return tr[idx].mn;
		int mid=l+r>>1,res=1e9; psd(idx,l,r);
		if(L<=mid) res=query(lc(idx),l,mid,L,R);
		if(R>mid) res=min(res,query(rc(idx),mid+1,r,L,R));
		return res;
	}
}Tr;

void add(int u,int v,int c) {
	while(tr[u].top!=tr[v].top) {
		if(tr[tr[u].top].dep<tr[tr[v].top].dep) swap(u,v);
		Tr.modi(1,1,n,tr[tr[u].top].dfn,tr[u].dfn,c);
		u=tr[tr[u].top].fa;
	}
	if(tr[u].dep>tr[v].dep) swap(u,v);
	if(tr[u].dep<tr[v].dep) Tr.modi(1,1,n,tr[u].dfn+1,tr[v].dfn,c);
}

int query(int u,int v) {
	int res=1e9;
	while(tr[u].top!=tr[v].top) {
		if(tr[tr[u].top].dep<tr[tr[v].top].dep) swap(u,v);
		res=min(res,Tr.query(1,1,n,tr[tr[u].top].dfn,tr[u].dfn));
		u=tr[tr[u].top].fa;
	}
	if(tr[u].dep>tr[v].dep) swap(u,v);
	if(tr[u].dep<tr[v].dep) res=min(res,Tr.query(1,1,n,tr[u].dfn+1,tr[v].dfn));
	return res;
}

ll totans[maxn];

void work() {
	in2(n,m);
	For(i,1,m) {
		in3(ed[i].u,ed[i].v,ed[i].d);
		ed[i].idx=i;
	}
	sort(ed+1,ed+m+1);
	dsu.pre(n);
	ll ans=0;
	For(i,1,m) {
		auto [u,v,d,idx]=ed[i];
		if(dsu.fnd(u)!=dsu.fnd(v)) {
			G[u].push_back(v);
			G[v].push_back(u);
			dsu.uni(u,v); ans+=d; vis[i]=1;
		}
	}
	dfs1(1,0);dfs2(1,1);
	Tr.build(1,1,n);
	For(i,1,m) if(!vis[i]){
		add(ed[i].u,ed[i].v,ed[i].d);
	}
	For(i,1,m) {
		if(!vis[i]) {
			totans[ed[i].idx]=ans;
		} else {
			int res=query(ed[i].u,ed[i].v);
			totans[ed[i].idx]=ans-ed[i].d+res;
			if(res==1e9) totans[ed[i].idx]=-1;
		}
	}
	For(i,1,m) cout<<totans[i]<<'\n';
}

signed main() {
//	freopen("data.in","r",stdin);
//	freopen("myans.out","w",stdout);
//	ios::sync_with_stdio(false); 
//	cin.tie(0); cout.tie(0);
	double stt=clock();
	int _=1;
//	_=read();
//	cin>>_;
	For(i,1,_) {
		work();
	}
	cerr<<"\nTotal Time is:"<<(clock()-stt)*1.0/1000<<" second(s)."<<'\n';
	return 0;
}
```

---

