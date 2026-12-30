# AT_abc239_g [ABC239G] Builder Takahashi

- 难度：省选/NOI−（difficulty=6）
- 标签：网络流, 最小割
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc239_g

## 题目描述

给定一张 $n$ 个点 $m$ 条边的连通无向图，要求在某些点（不能为 $1$ 号点或者 $n$ 号点）设立障碍，在 $i$ 号点建立障碍的费用为 $c_i$，要使得 $1$ 号点和 $n$ 号点不连通，求最小花费的方案。

## 输入格式

第一行两个整数 $n,m(3\leq n\leq 100,n−1\leq m\leq \frac{n(n−1)}{2}−1)$。

接下来 $m$ 行，每行两个数 $a_i,b_i(1\leq a_i < b_i\leq n)$，保证没有重边自环，并且 $1$ 与 $n$ 不直接相连。

接下来一行 $n$ 个整数 $c_1,c_2,…,c_n(0\le c_i\le 10^9)$，保证 $c_1=c_n=0$，且对于 $2\le i\le n-1$，$c_i\ge1$。

## 输出格式

第一行输出一个数，表示最小的花费。

接下来输出一个数 $k$，表示建立障碍的个数。接下来一行 $k$ 个数，表示建立障碍的 $k$ 个点。

## 样例

### 样例输入 #1

```text
5 5
1 2
2 3
3 5
2 4
4 5
0 8 3 4 0
```

### 样例输出 #1

```text
7
2
3 4
```

### 样例输入 #2

```text
3 2
1 2
2 3
0 1 0
```

### 样例输出 #2

```text
1
1
2
```

### 样例输入 #3

```text
5 9
1 2
1 3
1 4
2 3
2 4
2 5
3 4
3 5
4 5
0 1000000000 1000000000 1000000000 0
```

### 样例输出 #3

```text
3000000000
3
2 3 4
```

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：ABC239G,又是 AtCoder Library 的一天

- 作者：EyanDZ（UID 121995）
- 发布时间：2024-02-03 17:07
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/n404usd7

你发现一个点可以拆成两个点，中间连一条代价为 $c_i$ 的边，然后就转成最小割做就行了。

大家可以手写网络流，也可以想我一样用 AtCoder Library 的 `maxflow`。

这里稍微讲一下它输出最小割残量网络的功能：有一个函数 `mincut`，返回类型为 `vector<bool>`，代表每个节点是否能通过网络流的 $s$ 点到达。

然后我只需要判断 $i$ 点在残量网络中，且 $i+n$ 号点不在残量网络，那么这条边就被割掉了。

这个 `mincut` 函数的功能或许可以启发我们残量网络的代码实现。

```cpp
#include<bits/stdc++.h>
#include<atcoder/maxflow>
#define fo(i,a,b) for(I i(a),_ed(b);i<=_ed;++i)
using namespace std;using I=int;using LL=long long;using V=void;
I n,m;
#define ade add_edge
const LL Linf=1ll<<60;
vector<I>v;
I main(){ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>m;
	atcoder::mf_graph<LL>g(n+n+1);
	fo(i,1,m){I u,v;cin>>u>>v;
		g.ade(u+n,v,Linf);
		g.ade(v+n,u,Linf);}
	fo(i,1,n){I x;cin>>x;
		g.ade(i,i+n,x);}
	printf("%lld\n",g.flow(n+1,n));
	vector<bool>ans=g.min_cut(n+1);
	fo(i,1,n)if(ans[i]&&!ans[i+n])v.push_back(i);
	printf("%d\n",v.size());
	for(I i:v)printf("%d ",i);
	return 0;}
```

---

### 题解 2：题解：AT_abc239_g [ABC239G] Builder Takahashi

- 作者：KaedeTwilight（UID 1037841）
- 发布时间：2026-03-18 18:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1ywe0tt2

# 思路
考虑到题意与最小割高度相似（将割边改为割点），考虑将点转化为边跑最小割即可。

具体地，将一个点分为入点和出点，之间连一条容量为 $c_{i}$ 的边；对于原图的边，将一个点的处点与另一点的入点连起来，容量为正无穷防止隔断。注意，编号为 $1$ 和 $n$ 的点的出点和入点之间的边的容量应为正无穷防止隔断而不是题目给的 $0$。

# 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=50001,inf=1e18;
struct edge
{
	int id,to,w;
};
vector<edge> v[N];
vector<int> out;
int n,m,uu,vv,c[N],ans=0,t,now[N],d[N],vis[N];
queue<int> q;
void add(int x,int y,int z)
{
	int s1=v[x].size(),s2=v[y].size();
	v[x].push_back({s2,y,z});
	v[y].push_back({s1,x,0});
	return;
}
bool bfs()
{
	for(int i=1;i<=t;i++)
	{
		now[i]=d[i]=0;  
	}
	d[1]=1;
	q.push(1);
	while(!q.empty())
	{
		int i=q.front();
		q.pop();
		for(auto j:v[i])
		{
			if(j.w&&!d[j.to])
			{		
				d[j.to]=d[i]+1;
				q.push(j.to);
			}
		}
	}
	return d[t]!=0;
}
int dfs(int x,int flow)
{
	if(x==t)
	{
		return flow;
	}
	for(int i=now[x];i<v[x].size();i++)
	{
		now[x]=i;
		if(v[x][i].w&&d[v[x][i].to]==d[x]+1)
		{
			int k=dfs(v[x][i].to,min(flow,v[x][i].w));
			if(k)
			{
				v[x][i].w-=k;
				v[v[x][i].to][v[x][i].id].w+=k;
				return k;
			}
		}
	}
	return 0;
}
void check(int x)
{
	vis[x]=1;
	for(auto i:v[x])
	{
		if(!vis[i.to]&&i.w)
		{
			check(i.to);
		}
	}
	return;
}
signed main()
{
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>uu>>vv;
		add(uu+n,vv,inf);
		add(vv+n,uu,inf);
	}
	for(int i=1;i<=n;i++)
	{
		cin>>c[i];
		if(i==1||i==n)
		{
			c[i]=inf;
		}
		add(i,i+n,c[i]);
	}
	t=n*2;
	while(bfs())
	{
		ans+=dfs(1,inf);
	}
	cout<<ans<<"\n";
	check(1);
	for(int i=1;i<=n;i++)
	{
		if(vis[i]+vis[n+i]==1)
		{
			out.push_back(i);
		}
	}
	cout<<out.size()<<"\n";
	for(auto i:out)
	{
		cout<<i<<" ";
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc239_g [ABC239G] Builder Takahashi

- 作者：yedalong（UID 1237680）
- 发布时间：2026-02-22 15:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r3xcj5df

## Solution

简单网络流模版题。

将每一个点拆了，边权为点权，原图的边边权为正无穷，表示不能割掉。然后跑一遍最小割，把点割了，使得图不连通，就可以了。

然后方案输出很简单。假如说点 $i$ 被拆成 $i$ 和 $i+n$，$i$ 和 $1$ 连通但是 $i+n$ 不和 $1$ 连通，意味着 $i\rightarrow i+n$ 被割了，就是这个点被割了。

由于 Remote Judge 炸了，代码不想写。

---

### 题解 4：题解：AT_abc239_g [ABC239G] Builder Takahashi

- 作者：zhangxiaoyu008（UID 461043）
- 发布时间：2026-01-06 22:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ti0he7jm

最小割的板子题。

因为费用设置在点上，于是考虑拆点，把每个点拆成两个点，$u_i$（入点）和 $v_i$（出点），然后考虑建图：

1. $\forall i \in [1..n]$，建立一条从 $u_i$ 到 $v_i$ 边权为 $c_i$ 的边。（建立障碍相当于断开 $u_i$，$v_i$。）
3. $\forall i \in [1..m]$，建立一条从 $v_{a_i}$ 到 $u_{b_i}$ 边权为 $+\infty$ 的边和另一条从 $v_{b_i}$ 到 $u_{a_i}$ 边权为 $+\infty$ 的边。（原来图上的边不能被断开，故边权为 $+\infty$。）

答案：源点为 $v_1$，汇点为 $u_n$ 的最小割（最大流）。

:::info[$\large{\mathbf{Code}}$]{open}
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
const int V = 200 + 10, E = 1e4 + 10;
const LL INF = 1e18;
int n, m, a, b, S, T, x, stk[V];
template<typename T>
struct FlowGraph{
	int s, t, vtot;
	int h[V], etot;
	int dist[V], cur[V];
	bool st[V];
	struct Edge{
		int v, nxt;
		T f;
	}e[E << 1];
	void add_edge(int u, int v, T f, T f2 = 0) {
		e[etot] = {v, h[u], f}; h[u] = etot ++;
		e[etot] = {u, h[v], f2}; h[v] = etot ++;
	}
	bool bfs() {
		for(int i = 1; i <= vtot; i ++) {
			dist[i] = 0;
			cur[i] = h[i];
		}
		queue<int> q;
		q.push(s); dist[s] = 1;
		while(!q.empty()) {
			int u = q.front(); q.pop();
			for(int i = h[u]; ~i; i = e[i].nxt) {
				int v = e[i].v;
				if(e[i].f && !dist[v]) {
					dist[v] = dist[u] + 1;
					if(v == t) return true;
					q.push(v);
				}
			}
		}
		return false;
	}
	T dfs(int u, T m) {
		if(u == t) return m;
		T flow = 0;
		for(int &i = cur[u]; ~i; i = e[i].nxt) {
			int v = e[i].v;
			if(e[i].f && dist[v] == dist[u] + 1) {
				T f = dfs(v, min(m, e[i].f));
				e[i].f -= f;
				e[i ^ 1].f += f;
				flow += f;
				if(!(m -= f)) break;
			}
		}
		if(!flow) dist[u] = -1;
		return flow;
	}
	T dinic() {
		T flow = 0;
		while(bfs()) flow += dfs(s, numeric_limits<T>::max());
		return flow;
	}
	void init(int s_, int t_, int vtot_) {
		s = s_;
		t = t_;
		vtot = vtot_;
		etot = 0;
		for(int i = 1; i <= vtot; i ++) h[i] = -1;
	}
	void set_S(int u) {
		st[u] = true;
		for(int i = h[u]; ~i; i = e[i].nxt) {
			int v = e[i].v;
			if(e[i].f && !st[v]) set_S(v);
		}
	}
	void solve() {
		set_S(s);
		int top = 0;
		for(int i = 1; i <= n; i ++)
			if(st[i] && !st[i + n])
				stk[++ top] = i;
		printf("%d\n", top);
		for(int i = 1; i <= top; i ++) printf("%d%c", stk[i], " \n"[i == top]);
	}
};
FlowGraph<LL> G;
int main()
{
	scanf("%d%d", &n, &m);
	S = 1 + n, T = n;
	G.init(S, T, n << 1);
	while(m --) {
		scanf("%d%d", &a, &b);
		G.add_edge(a + n, b, INF);
		G.add_edge(b + n, a, INF);
	}
	for(int i = 1; i <= n; i ++) {
		scanf("%d", &x);
		G.add_edge(i, i + n, x);
	}
	printf("%lld\n", G.dinic());
	G.solve();
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc239_g [ABC239G] Builder Takahashi

- 作者：WuMin4（UID 766913）
- 发布时间：2025-10-21 19:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oe4raqm4

## 思路

怎么给我看到板子题了。

考虑最小割，把每个点拆成入点和出点。对于一条双向边从一个点的出点连向另一个点的入点，容量无限大，表示不能割掉边；对于每个点从入点连向出点，容量为放置障碍的代价，然后跑网络流即可。

对于方案，求出残量网络并找出起点能到达的点集。若一个点的入点能被到达但是出点不能被到达，则表示这个点被放置了障碍。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
namespace mf{
	const int N=205,INF=0x3f3f3f3f3f3f3f3f;
	struct node{
		int x,w,rev;
	};
	vector<node> t[N];
	int dep[N],gap[N],maxflow;
	int n,S,T;
	void init(int nn){
		for(int i=1;i<=nn+2;i++)
			t[i].clear();
		n=nn+2,S=nn+1,T=nn+2;
	}
	void add(int x,int y,int w){
		t[x].push_back({y,w,t[y].size()});
		t[y].push_back({x,0,t[x].size()-1});
	}
	void bfs(){
		memset(gap,0,sizeof(gap));
		memset(dep,-1,sizeof(dep));
		queue<int> q;
		q.push(T),dep[T]=0,gap[dep[T]]++;
		while(!q.empty()){
			int u=q.front();q.pop();
			for(node v:t[u])
				if(!~dep[v.x])
					dep[v.x]=dep[u]+1,gap[dep[v.x]]++,q.push(v.x);
		}
	}
	int dfs(int x,int flow){
		if(x==T) return maxflow+=flow,flow;
		int used=0;
		for(auto&[v,w,rev]:t[x]){
			if(w&&dep[v]+1==dep[x]){
				int mn=dfs(v,min(w,flow-used));
				if(mn) w-=mn,t[v][rev].w+=mn,used+=mn;
				if(flow==used) return used;
			}
		}
		gap[dep[x]]--;
		if(!gap[dep[x]]) dep[S]=n+1;
		dep[x]++,gap[dep[x]]++;
		return used;
	}
	int isap(){
		maxflow=0;
		bfs();
		if(dep[S]==-1) return 0;
		while(dep[S]<n) dfs(S,INF);
		return maxflow;
	}
}
int n,m;
vector<int> ans;
bool vis[205];
void dfs(int x){
	vis[x]=true;
	for(mf::node v:mf::t[x])
		if(v.w&&!vis[v.x]) dfs(v.x);
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n>>m;
	mf::init(2*n);
	mf::add(mf::S,1,mf::INF);
	mf::add(n+n,mf::T,mf::INF);
	for(int x,y,i=1;i<=m;i++){
		cin>>x>>y;
		mf::add(x,y+n,mf::INF);
		mf::add(y,x+n,mf::INF);
	}
	for(int x,i=1;i<=n;i++){
		cin>>x;
		if(i==1||i==n) mf::add(i+n,i,mf::INF);
		else mf::add(i+n,i,x);
	}
	cout<<mf::isap()<<endl;
	dfs(1);
	for(int i=1;i<=n;i++)
		if(vis[i+n]&&!vis[i]) ans.push_back(i);
	cout<<ans.size()<<endl;
	for(int v:ans) cout<<v<<" ";
	return 0;
}
```

---

### 题解 6：ABC239G

- 作者：Link_Cut_Y（UID 519384）
- 发布时间：2024-02-15 17:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z8db6xqa

简单网络牛蹄。

拆点，拆出来两个点分别为出点和入点。从出点到入点连接容量为 $c_i$ 的边。以 $1$ 号点的出点为源点，$n$ 号点的入点为汇点做最小割即可。

对于方案的输出：对于最终选上的点，在最后一次 bfs 建分层图后，一定有入点可以被遍历到，出点不可以被遍历到。输出即可。

```cpp
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdio>
#include <queue>
#include <vector>
#define int long long
#define rep(i, a, b) for (int i = (a); i <= (b); i ++ )

using namespace std;

const int INF = 2e9;
const int N = 200010;
int h[N], e[N], ne[N], f[N], idx = 1;
int n, m, S, T, cur[N], d[N], a[N], b[N], c[N];
vector<int> ans;
void add(int a, int b, int c) {
    e[ ++ idx] = b, ne[idx] = h[a], h[a] = idx, f[idx] = c;
    e[ ++ idx] = a, ne[idx] = h[b], h[b] = idx, f[idx] = 0;
}
bool bfs() {
    queue<int> q; memcpy(cur, h, sizeof cur); 
    memset(d, -1, sizeof d); q.push(S); d[S] = 0;
    while (q.size()) {
        auto u = q.front(); q.pop(); if (u == T) return 1;
        for (int i = h[u]; i; i = ne[i]) {
            int v = e[i]; if ((~d[v]) || (!f[i])) continue;
            d[v] = d[u] + 1; cur[v] = h[v], q.push(v);
        }
    } return 0;
}
int dfs(int u, int F) {
    if (u == T) return F; int now = 0;
    for (int &i = cur[u]; i; i = ne[i]) {
        int v = e[i]; if (d[v] == d[u] + 1 and f[i]) {
            if (now = dfs(v, min(F, f[i]))) {
                f[i] -= now, f[i ^ 1] += now; return now;
            }
        }
    } return 0;
}
int dinic(int s = 0, int nw = 0) {
    while (bfs()) while (nw = dfs(S, INF)) s += nw; return s;
}
signed main() {
    scanf("%lld%lld", &n, &m);
    rep(i, 1, m) scanf("%lld%lld", &a[i], &b[i]);
    rep(i, 1, n) scanf("%lld", &c[i]);
    rep(i, 1, n) add(i, i + n, c[i]);
    rep(i, 1, m) add(a[i] + n, b[i], INF), add(b[i] + n, a[i], INF);
    S = 1 + n, T = n; printf("%lld\n", dinic());
    rep(i, 2, n - 1) if ((~d[i]) and (d[i + n] == -1))
    	ans.push_back(i);
    sort(ans.begin(), ans.end()); printf("%lld\n", (int)ans.size());
    for (auto i : ans) printf("%lld ", i); return 0;
}
```

---

### 题解 7：[ABC239G] Builder Takahashi

- 作者：junxis（UID 551375）
- 发布时间：2022-12-24 14:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eoa75c2k

# Perface
最小割求方案板子题。
# Analysis
首先，我们拆点，将点权转化为原点和虚点之间的一条可割边，而原图中的所有边都是不可割边，即边权为无穷。

形式化地，记网络的边集为 $F$，原图 $G=(V,E)$。

$\forall (u,v)\in E:F \gets F \cup (u',v,+\infty)\cup(v,u',+\infty)$。

$\forall u\in V:F \gets F \cup (u,u',c_u)\cup(u',u,c_u)$。

这样我们就建好了图，用 dinic 求出最小割即可。

接着，我们需要求出方案。

不妨记最终图中与原点联通的点集为 $S$，与汇点联通的点集为 $T$。

显然，根据最小割的定义，方案即为所有 $(u,v) \in E$ 满足 $u\in S, v \in T$。

考虑 dinic 的最后一次增广，此次增广的网络已然不连通，那么所有被增广到的点即为 $S$ 集，没被增广到的即为 $T$ 集。

至此，问题解决。

# CODE
```cpp
/**
 * 	  author: 	 spoonjunxi
 * 	  created:   2022-12-24 14:05:02
**/
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

#ifdef LOCAL
#include "C:/algo/debug.h"
#else
#define debug(...) 42
#endif

const int V = 210, E = 11000;
template<typename T> 
struct FlowGraph {
    int s, t, vtot, etot, dis[V], cur[V], head[V];
    struct edge {
        int v, nxt;
        T f; 
    } e[E * 2];

    void addedge(int u, int v, T f, T f2 = 0) {
        e[etot] = {v, head[u], f}; head[u] = etot++;
        e[etot] = {u, head[v], f2}; head[v] = etot++;
    }
    
    bool bfs() {
        for (int i = 1; i <= vtot; i++) {
            dis[i] = 0;
            cur[i] = head[i];
        }
        queue<int> q;
        q.push(s); dis[s]=1;
        while (!q.empty()) {
            int u = q.front(); q.pop();
            for (int i = head[u]; ~i; i = e[i].nxt) {
                int v = e[i].v;
                if (e[i].f > 0 && !dis[v]) {
                    dis[v] = dis[u] + 1;
                    if (v == t) return true;
                    q.push(v);
                }
            }
        } 
        return false;
    }

    T dfs(int u, T m) {
        if (u == t) return m;
        T flow = 0;
        for (int i = cur[u]; ~i; cur[u] = i = e[i].nxt) {
            if (e[i].f && dis[e[i].v] == dis[u] + 1) {
                T f = dfs(e[i].v, min(m, e[i].f));
                e[i].f -= f;
                e[i^1].f += f;
                m -= f;
                flow += f;
                if (!m) break;
            }
        }
        if (!flow) dis[u] = -1;
        return flow;
    }

    T dinic() {
        T flow = 0;
        while (bfs()) flow += dfs(s, std::numeric_limits<T>::max());
        return flow;
    }

    void init(int s_, int t_, int vtot_) {
        vtot=vtot_; s=s_; t=t_;
        for (int i = 1; i <= vtot; i++) head[i] = -1;
    }
};

int n, m;
FlowGraph<ll> g;

int main() {
    scanf("%d%d", &n, &m);
    g.init(n + 1, n, n + n);
    for (int i = 0; i < m; i++) {
        int u, v;
        scanf("%d%d", &u, &v);
        g.addedge(u + n, v, 1ll << 60);
        g.addedge(v + n, u, 1ll << 60);
    }
    for (int i = 1; i <= n; i++) {
        int c;
        scanf("%d", &c);
        g.addedge(i, i + n, c);
        g.addedge(i + n, i, c);
    }
    printf("%lld\n", g.dinic());
    vector<int> ans;
    for (int i = 2; i < n; i++) if (g.dis[i] && !g.dis[i + n]) 
        ans.push_back(i);
    printf("%d\n", (int)ans.size());
    for (auto v : ans) printf("%d ", v);
    puts("");
}
```

---

### 题解 8：ATabc239g题解

- 作者：ethan0328（UID 310581）
- 发布时间：2023-12-09 07:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ynkf77nd

## 题意

求删除一些点使 $1$ 和 $n$ 不连通的最小代价和方案。

## 思路

首先是删点，所以拆点，把每个点拆成 $i$ 和 $i+n$，$i$ 到 $i+n$ 连边的容量为删点的代价。

然后根据最大流最小割定理，这张图的最大流即为最小割，即答案。

最后考虑输出方案。发现残图从 $1$ 开始可以到达的点与无法到达的点间的边应被删除，所以只要 $i$ 和 $i+n$ 一个可到达，一个无法到达，$i$ 就会被删除。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e3+10;
struct edge
{
	int next,to,mx;
};
int n,m,ind=1,cnt,out[N],a[N],head[N];
edge e[N*N];
int pos[N],now[N];
queue<int> q;
void add(int x,int y,int z)
{
	e[++ind].to=y;e[ind].mx=z;
	e[ind].next=head[x];head[x]=ind;
}
bool bfs(int s,int t)
{
	int x,y;
	for(int i=1;i<=n*2;i++)
	{
		pos[i]=-1;
		now[i]=head[i];
	}
    while(!q.empty())
    {
        q.pop();
    }
	pos[s]=1;
	q.push(s);
	while(!q.empty())
	{
		x=q.front();
		q.pop();
		for(int i=head[x];i;i=e[i].next)
		{
			y=e[i].to;
			if(pos[y]!=-1||!e[i].mx)
			{
				continue;
			}
			pos[y]=pos[x]+1;
			q.push(y);
			if(y==t)
			{
				return 1;
			}
		}
	}
	return 0;
}
int dfs(int x,int flow,int t)
{
	if(x==t)
	{
		return flow;
	}
	int rst=flow;
	for(;now[x];now[x]=e[now[x]].next)
	{
		int p=now[x];
		int y=e[p].to;
		if(pos[y]!=pos[x]+1||!e[p].mx)
		{
			continue;
		}
		int v=dfs(y,min(e[p].mx,rst),t);
		if(!v)
		{
			pos[y]=-1;
		}
		e[p].mx-=v;
		e[p^1].mx+=v;
		rst-=v;
		if(!rst)
		{
			break;
		}
	}
	return flow-rst;
}
int dinic(int s,int t)
{
	int ret=0;
	while(bfs(s,t))
	{
		ret+=dfs(s,2e18,t);
	}
	return ret;
}
signed main()
{
	int x,y;
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>x>>y;
		add(x+n,y,2e18);
		add(y,x+n,0);
		add(y+n,x,2e18);
		add(x,y+n,0);
	}
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		add(i,i+n,a[i]);
		add(i+n,i,0);
	}
	cout<<dinic(1+n,n)<<"\n";
	for(int i=2;i<n;i++)
	{
		if(pos[i]==-1&&pos[i+n]!=-1||pos[i]!=-1&&pos[i+n]==-1)
		{
			out[++cnt]=i;
		}
	}
	cout<<cnt<<"\n";
	for(int i=1;i<=cnt;i++)
	{
		cout<<out[i]<<" ";
	}
}
```

---

