# AT_abc463_e [ABC463E] Roads and Gates

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc463_e

## 题目描述

给定一个 $N$ 个结点 $M+\dfrac{N(N-1)}{2}$ 条边的无向图。结点编号 $1 \sim N$。

图中的边有以下两种类型：

+ 对于所有 $1 \le i \le M$，存在一条结点 $u_i$ 和结点 $v_i$ 之间的边权为 $T_i$ 的无向边。
+ 对于所有 $1 \le i < j \le N$，存在一条结点 $i$ 和结点 $j$ 之间的边权为 $X_i+X_j+Y$ 的无向边。

对于所有 $2 \le k \le n$，求出结点 $1$ 至结点 $k$ 的最短路径长度。

## 输入格式

第一行 $3$ 个整数 $N,M,Y$。

接下来 $M$ 行，第 $i$ 行 $3$ 个整数 $u_i,v_i,T_i$。

最后一行 $N$ 个整数 $X_1,X_2,\cdots,X_n$。

## 输出格式

一行 $n-1$ 个整数，第 $i$ 个整数为 $k=i+1$ 的答案。

## 样例

### 样例输入 #1

```text
7 7 3
1 2 1
1 3 6
2 3 4
3 5 8
3 7 4
4 5 2
4 7 9
3 1 4 1 5 9 2
```

### 样例输出 #1

```text
1 5 6 8 14 7
```

### 样例输入 #2

```text
2 0 1000000000
1000000000 1000000000
```

### 样例输出 #2

```text
3000000000
```

### 样例输入 #3

```text
12 20 873
2 7 940
6 9 444
6 11 809
7 8 786
9 10 468
7 10 234
6 10 660
4 12 939
8 10 896
1 11 953
8 10 818
4 8 967
3 9 724
6 7 929
3 4 948
1 3 999
10 11 724
7 10 338
1 8 967
1 12 733
581 978 950 629 583 729 554 712 438 930 774 279
```

### 样例输出 #3

```text
2432 999 1672 2037 1762 1753 967 1723 1677 953 733
```

## 提示

### 样例 1 解释

对于结点 $7$，路径 $1 \to 2 \to 7$ 的长度为 $7$，且不存在 $1 \to 7$ 的长度 $< 7$ 的路径，所以 $k=7$ 时答案为 $7$。

### 样例 2 解释

答案可能 $\ge 2^{31}$。

### 数据范围

+ $2 \le N \le 2 \times 10^5$
+ $0 \le M \le 2 \times 10^5$
+ $1 \le u_i < v_i \le N$
+ $1 \le T_i \le 10^9(1 \le i \le M)$
+ $1 \le X_i \le 10^9(1 \le i \le N)$
+ $1 \le Y \le 10^9$

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：[ABC463E] Roads and Gates

- 作者：XXh0919（UID 814145）
- 发布时间：2026-06-22 07:40
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/dj9y7c1u

这不是就是个板子题吗。

## 题意

给你一个 $n$ 个点，$m$ 条边的无向图，边有边权。每个点有一个传送门，从第 $i$ 个点通过传送门到第 $j$ 个点要花费的代价是 $X_i+X_j+Y$。求从 $1$ 出发到 $k$ 号点（$k\in[2,n]$）的最短路。

## 解法

首先这个题不好搞的肯定是传送门之间的代价（下称“传送代价”）。

显然，如果每两点间暴力建边，边的条数是 $O(n^2)$ 级别的，完全不可接受。根据经验，我们可以通过一个虚点 $0$ 作为中转点，将边数降到 $O(n)$。

所以为了通过 $0$ 号点凑出传送代价，我们可以从 $i$ 向 $0$ 建一条权为 $X_i$ 的有向边，$0$ 向 $i$ 建一条权为 $X_i+Y$ 的有向边，这样 $i$ 和 $j$ 之间的传送代价恰好就是 $X_i+X_j+Y$。

然后就是最短路模板。

时间复杂度 $O(n\log n)$。

:::success[Code]
```cpp
int n, m;
int head[N], to[N << 1], nxt[N << 1], idx;
i64 val[N << 1];
i64 x[N], y;

inline void add (int u, int v, int w) {
    to[idx] = v;
    val[idx] = w;
    nxt[idx] = head[u];
    head[u] = idx ++;
}

struct node {
    int u;
    i64 w;
    inline bool operator < (const node &x) const {
        return x.w < w;
    }
};
priority_queue <node> q;
i64 dis[N];
int vis[N];

inline void Dijkstra (int s) {
    Mem (dis, 0x3f);
    Mem (vis, 0);
    dis[s] = 0;
    q.push ({s, 0});
    while (!q.empty ()) {
        int u = q.top().u;
        q.pop ();
        if (vis[u]) continue;
        vis[u] = 1;
        for (int i = head[u]; ~i; i = nxt[i]) {
            int v = to[i];
            i64 w = val[i];
            if (dis[v] > dis[u] + w) {
                dis[v] = dis[u] + w;
                q.push ({v, dis[v]});
            }
        }
    }
}

bool MT;

int main () {
    Mem (head, -1);
    cin >> n >> m >> y;
    for (int i = 1; i <= m; ++ i) {
        int u, v, w;
        cin >> u >> v >> w;
        add (u, v, w);
        add (v, u, w);
    }
    for (int i = 1; i <= n; ++ i) cin >> x[i];
    for (int i = 1; i <= n; ++ i) {
        add (0, i, x[i] + y);
        add (i, 0, x[i]);
    }
    Dijkstra (1);
    for (int i = 2; i <= n; ++ i) cout << dis[i] << " ";
    return 0;
}
```
:::

---

### 题解 2：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：Small_Label_First（UID 1643834）
- 发布时间：2026-06-22 09:12
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hdse10bm

这道题看着挺复杂没法直接建 $\frac{n(n+1)}{2}$ 条无向边，但是我们可以用虚拟结点巧妙建图。

注意到式子是 $x_i+x_j+y$，可以将 $x\to y$ 转化为 $x\to 0\to y$，边权分别为 $x_i+\lfloor\frac{y}{2}\rfloor$，$x_j+\lceil\frac{y}{2}\rceil$。这样就可以将 $\frac{n(n+1)}{2}$ 条无向边巧妙转化为 $n$ 条无向边，就可以跑 $O((n+m)logn)$ 的 dijkstra 啦（$m$ 为原来边数加新建边数）。

赛时吃三罚，第一次因为没用优化版，第二次因为没优化到位，第三次因为一个地方没开 $long~long$，第四次就过啦。

::::success[[AC](https://atcoder.jp/contests/abc463/submissions/76848540)]
```cpp
#include <bits/stdc++.h>
using namespace std;
long long n, m, y, dis[200005];
vector<pair<long long, long long> > g[200005];
void bfs(){
    memset(dis, 0x3f, sizeof(dis));
    priority_queue<pair<long long, long long>, vector<pair<long long, long long> >, greater<pair<long long, long long> > > q;
    q.push(make_pair(0, 1));
    dis[1] = 0;
    while(!q.empty()){
        long long d = q.top().first, u = q.top().second;
        q.pop();
        if(d!=dis[u]){
            continue;
        }
        for(auto v : g[u]){
            if(dis[u] + v.second<dis[v.first]){
                dis[v.first] = dis[u] + v.second;
                q.push(make_pair(dis[v.first], v.first));
            }
        }
    }
}
int main(){
    scanf("%lld %lld %lld", &n, &m, &y);
    for(int i = 1;i<=m;i++){
        long long q, w, e;
        scanf("%lld %lld %lld", &q, &w, &e);
        g[q].push_back(make_pair(w, e));
        g[w].push_back(make_pair(q, e));
    }
    for(int i = 1;i<=n;i++){
        long long x;
        scanf("%lld", &x);
        g[i].push_back(make_pair(0, x + y / 2));
        g[0].push_back(make_pair(i, x + (y + 1) / 2));
    }
    bfs();
    for(int i = 2;i<=n;i++){
        printf("%lld ", dis[i]);
    }
    return 0;
}
```
::::

不开____ ____见祖宗。

---

### 题解 3：AT abc463 E - Roads and Gates 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2026-06-21 10:56
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/kwuvh729

提供一个别于建两个虚点的思路。对于特殊边而言，若真的建出 $\frac{1}{2}n(n-1)$ 条双向边，发现边数会爆炸。所以不可行。

考虑一下将 $\frac{1}{2}n(n-1)$ 条边不直接建出来，显然这之中大部分边是没用的。注意到 $w_{i,j}=x_i+Y+x_j$，观察 Dijkstra 的过程，对于已经找到最小值的点集 $S$，和尚未找到最小值的点集 $T$，显然有 $S\cap T=\varnothing,S\cup T=V$，下一个更新 $\text{dis}$ 的点必然是由 $S$ 中某一点 $u$ 所连一条边的另外一个端点 $v$，且 $v\in T$。实际上，对于特殊边，也是一样的。考虑 Dijkstra 堆优化每一次实际是把 $\text{dis}$ 最小的点拿出来，对于 $x_u+Y$ 的部分只要找到 $S$ 的某一个点使其最小即可，$x_v$ 的部分同理，那么我们在 Dijkstra 贪心过程中，每当 $S$ 发生变化，即找到一个点 $u$ 的 $\text{dis}$ 确定了，可以把这条没有建出来的边扔到堆里，实际上只会新增 $n-1$ 条虚边。

```cpp
void dijkstra(int S){
	memset(dis,0x3f,sizeof dis);
	memset(vis,0,sizeof vis);
	priority_queue<pli>q;
	dis[S]=0;
	q.push(mkp(-dis[S],S));
	ll minn=x[1]; // 记录集合 S 的最小 dis_u + x_u
	while(!q.empty()){
		int u=q.top().se;
		q.pop();
		if(vis[u])continue;
		vis[u]=1;
		Min(minn,dis[u]+x[u]);
		s.erase(mkp(x[u],u)); // 将 u 移出集合 T
		for(auto it:E[u]){
			int v=it.v,w=it.w;
			if(dis[v]>dis[u]+w){
				dis[v]=dis[u]+w;
				q.push(mkp(-dis[v],v));
			}
		}
        
		if(!s.empty()){ 
			auto it=*s.begin();
			int v=it.se;
			if(dis[v]>minn+y+x[v]){ // 找到连接 S - T 的最短特殊边
				dis[v]=minn+y+x[v];
				q.push(mkp(-dis[v],v));
			}
		}
	}
}
```

---

### 题解 4：大风起兮

- 作者：DX3906_ourstar（UID 1268524）
- 发布时间：2026-06-22 07:55
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/lvfl6kmq

首先想到的是直接按题意把图建出来，然后跑一遍 dijkstra；然而这样会产生 $O(n^2)$ 条边，是不可取的。

题目给定的公路还是正常建边，考虑如何处理传送门。一个常用的 trick 是建一个虚点 $s$，对于每个点 $u$，在 $u$ 和 $s$ 间连一条长为 $X_u+\frac{Y}{2}$ 的双向边。不难发现，这样建出来的图上，要从 $u$ 走传送门到 $v$，可以看作是从 $u$ 到 $s$ 再到 $v$，这条路径的长度刚好就是 $X_u+X_v+Y$，符合题意。

所以就变成单源最短路板子了。~~话说是不是可以线段树优化建图来着。~~

```
#include<iostream>
#include<queue>
#define int long long
#define db double
using namespace std;

const int N=1e6+5;
const int M=2e6+5;

int n,m;db y;

namespace OIfast{
	
	#define gc getchar()
	
	inline int read(){
		int n=0,f=1;static char c=gc;
		while(!isdigit(c)){if(c=='-')f=-1;c=gc;}
		while(isdigit(c))n=(n<<3)+(n<<1)+(c^48),c=gc;
		return n*f;
	}
	
}using namespace OIfast;

namespace graph{
	
	#define rep for(int i=head[u];~i;i=e[i].nxt)
	#define handle int v=e[i].v;
	
	int idx=-1;
	
	int head[N];
	int x[N];
	
	struct edge{
		int v,nxt;db w;
	}e[N<<3];
	
	inline void add(int u,int v,db w){
		return e[++idx]={v,head[u],w},head[u]=idx,void();
	}
	
	int tot;
	
	db dis[N];
	bool vis[N];
	
	#define pii pair<db,int>
	
	inline void dijkstra(int s){
		priority_queue<pii,vector<pii>,greater<pii> >q;
		for(int i=0;i<N;++i)dis[i]=1e18;
		dis[s]=0,q.push({0,s});
		while(!q.empty()){
			int u=q.top().second;q.pop(),vis[u]=0;
			rep{
				handle;
				if(dis[v]>dis[u]+e[i].w){
					dis[v]=dis[u]+e[i].w;
					if(!vis[v])vis[v]=1,q.push({dis[v],v});
				}
			}
		}
		return ;
	}
	
	#undef pii
	#undef rep
	#undef handle
	
}using namespace graph;

signed main(){
	idx=-1;for(int i=0;i<N;++i)head[i]=-1;
	n=read(),m=read(),y=read();
	for(int i=1;i<=m;++i){
		int u=read(),v=read(),w=read();
		add(u,v,w),add(v,u,w);
	}
	for(int i=1;i<=n;++i)x[i]=read();
  //这里虚点 s 的点号取 n+1
	for(int i=1;i<=n;++i)add(i,n+1,x[i]+y/2),add(n+1,i,x[i]+y/2);//如上所述
	dijkstra(1);for(int i=2;i<=n;++i)cout<<(int)dis[i]<<" ";
	return cout<<"\n",0;
}
```

---

### 题解 5：ABC463E

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-06-21 12:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ghjhkzpf

::::info[闲话]
写一篇题解纪念我 AtCoder 上青。都打了 $11$ 场才上青我是不是太菜了。

![](https://cdn.luogu.com.cn/upload/image_hosting/wnikdlkq.png)

话说这场比赛如果不清除作弊者的话我是 $520$ 名，清除作弊者我是 $512=2^9$ 名，感觉排名非常好捏。

![](https://cdn.luogu.com.cn/upload/image_hosting/lzjyt176.png)
::::

典型的虚点优化建图。

首先考虑将问题转化为标准的最短路，那么只需要添加 $O(n^2)$ 条边，在每一对点对 $(u, v)$ 中添加一条边权为 $X_u + X_v + Y$ 的边。

但是这样显然过不去，考虑优化建图。由于原图需要在每一个节点之间添加一条边，这样是不优秀的，对于这种多源多汇的问题，我们使用虚点优化建图。

考虑在最后添加两个特殊的点 $a,b$，有一条 $a\to b$，边权为 $Y$ 的边，对于每一个节点 $u$ 都添加两条边 $u\to a$，边权为 $X_u$，$b\to v$，边权为 $X_v$。这样就可以实现和上面相同的效果了。或者也可以只添加一个节点，每个节点连向它的边权改成 $X_u + Y$ 就可以了，但是感觉差不多。

下面的代码采用添加两个节点的方法。

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;

namespace Graph {
	const int INF = 0x3f3f3f3f3f3f3f3f;
	
	template<int V, int E>
	class Dijkstra {
		protected:
		
		struct Edge { int nex, to, w; } e[E];
		int head[V], tot;
		bool vis[V];
		priority_queue<pair<int, int>, vector<pair<int, int> >, greater<pair<int, int> > > pq;
		
		public:
		
		void adde(int u, int v, int w) {
			e[ ++ tot] = {head[u], v, w};
			head[u] = tot;
		}
		
		vector<int> dijkstra(int s) {
			vector<int> dis(V, INF);
			pq.push(make_pair(0, s));
			dis[s] = 0;
			while(!pq.empty()) {
				int u = pq.top().second; pq.pop();
				if(vis[u]) continue;
				vis[u] = true;
				for(int i = head[u]; i; i = e[i].nex) {
					int v = e[i].to;
					if(dis[v] > dis[u] + e[i].w) {
						dis[v] = dis[u] + e[i].w;
						if(!vis[v]) pq.push(make_pair(dis[v], v));
					}
				}
			}
			return dis;
		}
	};
}

const int N = 2e5 + 5;
Graph::Dijkstra<300005, 800005> d;
int n, m, y, x[N];

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> m >> y;
	d.adde(n + 1, n + 2, y);
	for(int i = 1; i <= m; i ++ ) {
		int u, v, t; cin >> u >> v >> t;
		d.adde(u, v, t), d.adde(v, u, t);
	}
	for(int i = 1; i <= n; i ++ ) {
		cin >> x[i];
		d.adde(i, n + 1, x[i]);
		d.adde(n + 2, i, x[i]);
	}
	vector<int> ans = d.dijkstra(1);
	for(int i = 2; i <= n; i ++ ) cout << ans[i] << " ";
	return 0; 
}
```

---

### 题解 6：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：wangbinfeng（UID 387009）
- 发布时间：2026-06-22 11:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wp7x8vx0

[![](https://img.shields.io/badge/题目-AT__abc463__e_[ABC463E]_Roads_and_Gates-blue)
![](https://img.shields.io/badge/难度-普及/提高—-yellow)
![](https://img.shields.io/badge/考点-最短路径（dijkstra）-red)
![](https://img.shields.io/badge/题型-传统题-green)](https://www.luogu.com.cn/problem/AT_abc463_e)
[![](https://img.shields.io/badge/作者-wangbinfeng(387009)-purple)](https://www.luogu.com.cn/user/387009)

---

- 前置知识：最短路径 Dijkstra 算法，你应当做过：[P4779 【模板】单源最短路径（标准版）](https://www.luogu.com.cn/problem/P4779)。

::::info[题目大意（由 DeepSeek 翻译，有删改）]
AtCoder 国有 $N$ 座城市和 $M$ 条道路。第 $i$ 条道路 $(1\le i\le M)$ 双向连接城市 $u_i$ 和 $v_i$，通过该道路从一端到另一端需要 $T_i$ 分钟。

此外，每座城市都安装了一个传送门。你可以使用传送门从城市 $i\ (1\le i\le N)$ 移动到城市 $j\ (1\le j\le N)$，所需时间为 $X_i+X_j+Y$ 分钟。

该国没有其他方式在城市之间移动。

对于每个 $k=2,3,\ldots,N$，解决以下问题：

- 求从城市 $1$ 到城市 $k$ 所需的最短时间。

在同一城市内，从道路或传送门换乘到另一道路或传送门所需的时间可以忽略不计。
::::

可以发现，如果没有传送门，那么本题就是经典的无向图最短路径，使用 Dijkstra 算法即可。

但是有传送门，可以考虑**引入虚拟节点**（记作节点 $0$）。对于每个城市 $i$：
- 从节点 $i$ 向虚拟节点 $0$ 连一条**有向边**，权值为 $X_i$（表示离开 $i$ 时传送的代价）；
- 从虚拟节点 $0$ 向节点 $i$ 连一条**有向边**，权值为 $X_i+Y$（表示到达 $i$ 时传送的代价）。

这样，从城市 $i$ 到城市 $j$ 就可以走 $i \to 0 \to j$，总权值 $X_i + (X_j+Y) = X_i + X_j + Y$，与原传送完全等价。

优化后图的点数为 $N+1$，边数为 $M+2N$。使用堆优化的 Dijkstra，时间复杂度为 $\mathrm{O}((N+M)\log N)$，可以轻松通过本题。

另外，所有道路时间 $T_i$ 和传送代价 $X_i+X_j+Y$ 均非负，因此 Dijkstra 算法适用。

::::error[一个会 TLE 的错误]{open}
如果不考虑虚拟节点，改在每次确定一个点后暴力枚举所有未访问的点，尝试用传送门更新距离，正确性没有问题，但时间复杂度会退化为 $\mathrm{O}(N^2)$，造成 TLE。具体见[测试](https://atcoder.jp/contests/abc463/submissions/76884954)。
::::

:::success[代码]
```cpp
//由 DeepSeek 修改本人原有代码使其可读性增加，有删改
#include<bits/stdc++.h>
using namespace std;
const int maxn = 2e5 + 9;
#define int long long
vector<pair<int, int>> g[maxn];
int dis[maxn], x[maxn], n, m, y;
priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> q;
bitset<maxn> vis(false);

// ============================
// 定义 ORIGINAL 使用 O(N^2) 暴力传送门
// 不定义则使用虚拟节点优化 (O((N+M)log N))
// #define ORIGINAL
// ============================

void dijkstra(const int s = 1) {
    memset(dis, 0x3f, sizeof dis);
    dis[s] = 0;
    q.push({0, s});

    while (!q.empty()) {
        auto [d, v] = q.top(); q.pop();
        if (vis[v]) continue;
        vis[v] = true;

        // 道路松弛
        for (auto [to, w] : g[v]) {
            if (dis[to] > d + w) {
                dis[to] = d + w;
                q.push({dis[to], to});
            }
        }

#ifdef ORIGINAL
        // 暴力传送门松弛：每次确定一个点后尝试更新所有未确定的点
        for (int i = 1; i <= n; ++i) {
            if (!vis[i] && dis[i] > dis[v] + x[v] + x[i] + y) {
                dis[i] = dis[v] + x[v] + x[i] + y;
                q.push({dis[i], i});
            }
        }
#endif
    }
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    cin >> n >> m >> y;
    for (int i = 1, u, v, t; i <= m; ++i) {
        cin >> u >> v >> t;
        g[u].emplace_back(v, t);
        g[v].emplace_back(u, t);
    }
    for (int i = 1; i <= n; ++i) cin >> x[i];

#ifndef ORIGINAL
    // 虚拟节点 0 优化传送门：i→0 代价 x[i]，0→i 代价 x[i]+y
    // 这样 i 到 j 可通过 i→0→j 实现，总代价 x[i]+x[j]+y
    for (int i = 1; i <= n; ++i) {
        g[0].emplace_back(i, x[i] + y);
        g[i].emplace_back(0, x[i]);
    }
#endif

    dijkstra();
    for (int i = 2; i <= n; ++i)
        cout << dis[i] << " \n"[i == n];    // 最后一个数字后换行
    return 0;
}
```
- 附上本人[原代码](https://atcoder.jp/contests/abc463/submissions/76869736)。
::::

---

### 题解 7：AT_abc463_e 题解

- 作者：ikunTLE（UID 890515）
- 发布时间：2026-06-20 22:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2osfdwy9

### 思路

建一个虚拟节点。将所有点 $i$ 向这个点建边，权值为 $x_i$；再将这个虚拟节点向所有点 $j$ 建边，权值为 $x_j+y$。

建完边跑一遍 Dijkstra 即可。

### AC CODE

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int read(){int x=0;char f=1,ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}while(ch>='0'&&ch<='9')x=x*10+ch-'0',ch=getchar();return x*f;}
const int N=2e5+10;
int x[N],f[N];
bool vis[N];
struct edge{
	int to,w;
};vector<edge>vc[N];
struct node{
	int u,dis;
	friend bool operator>(const node cmp1,const node cmp2){
		return cmp1.dis>cmp2.dis;
	}
};priority_queue<node,vector<node>,greater<node>>pq;
void dijkstra(int s){
	memset(f,0x3f,sizeof(f));
	f[s]=0,pq.push({s,0});
	while(!pq.empty()){
		auto[u,dis]=pq.top();pq.pop();
		if(vis[u])
			continue;
		vis[u]=true;
		for(auto[v,w]:vc[u]){
			int temp=dis+w;
			if(temp<f[v]){
				f[v]=temp;
				pq.push({v,temp});
			}
		}
	}
	return;
}
signed main(){
	int n=read(),m=read(),y=read();
	while(m--){
		int u=read(),v=read(),w=read();
		vc[u].push_back({v,w});
		vc[v].push_back({u,w});
	}
	for(int i=1;i<=n;++i)
		x[i]=read();
	for(int i=1;i<=n;++i){
		vc[0].push_back({i,x[i]+y});
		vc[i].push_back({0,x[i]});
	}
	dijkstra(1);
	for(int i=2;i<=n;++i)
		printf("%lld ",f[i]);
	printf("\n");
	return 0;
}
```

---

### 题解 8：AT_abc463_e [ABC463E] Roads and Gates

- 作者：shiziyu111（UID 615607）
- 发布时间：2026-06-22 07:51
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fe06u4qv

一般看到这种题，要看看能否建立虚点。

我们不妨先不看 $y$，来看看怎么做。

首先建立点 $z$，表示传送门的中转站。

从 $i$ 向 $z$ 连一条价值为 $x_i$ 的边，从 $z$ 向 $j$ 连一条价值为 $x_j$ 的边，这样从 $i$ 到 $j$ 的花费就是 $x_i+x_j$ 了。

因此我们从每个点 $i$ 向 $z$ 连一条 $x_i$ 的边，用于出去，再反向连接相同的边，用于进入（也就相当于无向边）。

接下来再考虑有 $y$ 的情况怎么做。

其实也很简单，将 $z$ 拆成 $z_1$ 和 $z_2$，从 $z_1$ 到 $z_2$ 连一条权值为 $y$ 的边，$z_1$ 负责进入，$z_2$ 负责离开，这样从 $x_i$ 到 $x_j$ 的路线即为：$x_i$、$z_1$、$z_2$、$x_j$，花费为 $x_i+y+x_j$。

最后跑一遍最短路即可。
# Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
vector<int> a[N],g[N];
int dis[N],vis[N];
struct node{
	int dis;
	int p;
	bool operator<(const node &x)const
	{
		return x.dis<dis;
	 } 
};
priority_queue<node> q;
void dij()
{
    int s=1;
	memset(dis,0x3f3f,sizeof(dis));
	dis[s]=0;
	q.push({0,s});
	while(!q.empty())
	{
		node tmp=q.top();
		int u=tmp.p;
		q.pop();
		if(!vis[u])
		{
			vis[u]=1;
			for(int i=0;i<a[u].size();i++)
			{
				int v=a[u][i];
				int w=g[u][i];
				if(dis[v]>dis[u]+w)
				{
					dis[v]=dis[u]+w;
					if(!vis[v])
					{
						q.push({dis[v],v});
					}
				}
			}
		}
	}
}
signed main()
{
    int n,m,y;
    scanf("%lld%lld%lld",&n,&m,&y);
    int s=n+1,t=n+2;
    for(int i=1;i<=m;i++)
    {
        int u,v,w;
        scanf("%lld%lld%lld",&u,&v,&w);
        a[u].push_back(v);
        g[u].push_back(w);
        a[v].push_back(u);
        g[v].push_back(w);
    }
    for(int i=1;i<=n;i++)
    {
        int x;
        scanf("%lld",&x);
        a[i].push_back(s);
        g[i].push_back(x);
        a[t].push_back(i);
        g[t].push_back(x);
    }
    a[s].push_back(t);
    g[s].push_back(y);
    dij();
    for(int i=2;i<=n;i++)
    {
        printf("%lld ",dis[i]);
    }
    return 0;
}
```

---

### 题解 9：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：Morvian（UID 1331638）
- 发布时间：2026-06-22 07:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/49jbazzb

## 题解：AT_abc463_e [ABC463E] Roads and Gates
### 题目大意
给你 $n$ 个点，$m$ 条边，以及一个常数 $y$。  
从 $u$ 到 $v$ 有两种方式。第一种走边，每条边需要 $w_i$ 的时间。  
第二种走传送门，每个点有一个传送门，点 $u$ 的传送门需要时间为 $X_u$，可以通过传送门从 $u$ 点到 $v$ 点，需要的时间为 $X_u + X_v + y$。  
求从点 $1$ 到点 $k (2 \le k \le n)$ 的最小时间花费。
### 思路
这是一道模板的最短路问题。  

唯一的难点在于正常建边的话，传送门的建边会超时，因为每个点都有一个传送门，所以每个点都要向其他所有点建边。  

这个时候就要一个建图很常用的思想，建一个虚点 $n+1$，讲每个点连向虚点，将虚点当作中转站，连向虚点的边权为 $X_i + y$，从虚点连出去的边权为 $X_j$，这样从 $i$ 到 $j$ 的边权还是为 $X_i + X_j + y$，还只需要遍历一遍，复杂度大大降低。 

剩下的便是套最短路板子。
### Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;

int n,m,y;
int head[N*4],cnt;
int vis[N],dis[N];
int ab[N];
struct node{
    int u,to,next,w;
}e[N*4];

namespace Flower{
    int read(){
        int x=0,f=1;char c=getchar();
        while (c<'0'||c>'9') {if (c=='-') f=-1;c=getchar();}
        while (c>='0'&&c<='9') {x=x*10+c-'0';c=getchar();}
        return x*f;
    }
    
    void write(int x){
        if (x<0){putchar('-');x=-x;}
        if (x>9) write(x/10);
        putchar(x%10+'0');
        return ;
    }
}using namespace Flower;

void adde(int u,int v,int w){
    e[++cnt].u=u;
    e[cnt].to=v;
    e[cnt].w=w;
    e[cnt].next=head[u];
    head[u]=cnt;
}

void SPFA(){
    typedef pair<int,int>pii;
	priority_queue<pii,vector<pii>,greater<pii> >q;
	dis[1]=0;
	q.push(make_pair(dis[1],1));
	while (!q.empty())
	{
		int u=q.top().second;
		q.pop();
		if (vis[u]==1)
			continue;
		vis[u]=1;
		for (int i=head[u];i!=-1;i=e[i].next)
		{
			if (dis[u]+e[i].w<dis[e[i].to])
			{
				dis[e[i].to]=dis[u]+e[i].w;
					q.push(make_pair(dis[e[i].to],e[i].to));
			}
		}
	}
}

signed main(){
    memset(head,-1,sizeof head);
    memset(dis,1e9+5,sizeof dis);
    n=read(),m=read(),y=read();
    for (int i=1;i<=m;i++){
        int x=read(),yy=read(),z=read();
        adde(x,yy,z);
        adde(yy,x,z);
    }
    for (int i=1;i<=n;i++){
        ab[i]=read();
        adde(i,n+1,ab[i]+y);
        adde(n+1,i,ab[i]);
    }
    SPFA();
    for (int i=2;i<=n;i++)
        cout <<dis[i]<<" ";
    cout <<endl;
    return 0;
}
```

---

### 题解 10：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-06-22 15:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hg03upw5

[$\mathcal{Link}$](https://atcoder.jp/contests/abc463/tasks/abc463_e)
## 思路
不用翘曲门的情况就是普通的 Dijkstra。

对于用翘曲门的情况，我们设起点为 $u$，终点为 $v$。代价分为 $3$ 段：$X_u$，$Y$，$X_v$。

因此，我们可以新建两个超级结点 $S,T$。对于每一个 $i$，我们从 $i$ 向 $S$ 连一条权值为 $X_i$ 的边，从 $T$ 向 $i$ 连一条权值为 $X_i$ 的边。最后再从 $S$ 向 $T$ 连一条权值为 $Y$ 的边。这样子翘曲门就可以从 $u$ 走到 $S$，再走到 $T$，最后走到 $v$。
## 代码
:::success[[AC](https://atcoder.jp/contests/abc463/submissions/76875368)]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define oo 1e18
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 2e5 + 5;
int TT = 1;
int x[N], dis[N];
bool vis[N];
vector<pii> G[N];

struct node{
	int v, w;
	bool cnt;
	bool operator<(const node& a) const{
		return w > a.w;
	}
};

void Dijkstra()
{
	memset(dis, 0x3f, sizeof dis);
	dis[1] = 0;
	priority_queue<node> q;
	q.push({1, 0, 0});
	while (!q.empty()){
		int u = q.top().v;
		bool cnt = q.top().cnt; 
		q.pop();
		if (vis[u]) continue;
		vis[u] = 1;
		for (pii v : G[u])
			if (dis[v.fi] > dis[u] + v.se){
				dis[v.fi] = dis[u] + v.se;
				q.push({v.fi, dis[v.fi], cnt});
			}
	}
}

void solve()
{
	int n, m, Y; cin >> n >> m >> Y;
	for1(i, 1, m){
		int u, v, w; cin >> u >> v >> w;
		G[u].push_back({v, w});
		G[v].push_back({u, w});
	}
	for1(i, 1, n) cin >> x[i];
	int s = 0, t = n + 1;
	for1(i, 1, n){
		G[i].push_back({s, x[i]});
		G[t].push_back({i, x[i]});
	}
	G[s].push_back({t, Y});
	G[t].push_back({s, Y});
	Dijkstra();
	for1(i, 2, n) cout << dis[i] << " ";
}	

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```
:::

---

### 题解 11：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：Jian_ak5ac_simple（UID 1343796）
- 发布时间：2026-06-22 14:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n4zm7a7r

感觉比上一题简单。

如果将边全部建出来再跑迪杰斯特拉的话时间复杂度 $O(n^2 \log n)$，所以不行，那么我们就可以建一个虚点 $n+1$，其到任意点的距离是 $x_i+y$，任意点到它的距离是 $x_i$。

再以这个图跑迪杰斯特拉就行，时间复杂度 $O(n \log n)$。

代码根正常迪杰斯特拉差不多就先不放了。

---

### 题解 12：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-06-22 13:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/01syx4wf

# AT_abc463_e 题解

赛时四分钟把这题秒了。

## 思路

考虑多出来的这些边要怎么处理，如果两两连边，边数是平方级别的，显然不行。我们不妨开一个额外点 $n+1$，表示使用 $X_i+X_j+Y$ 这种通行方式的中转节点。第 $i$ 个点向 $n+1$ 连单向边，权值为 $X_i+Y$。第 $n+1$ 个点向 $i$ 连单向边，权值为 $X_i$。这样一来，我们已经可以表示出每一个 $X_i+X_j+Y$ 的移动了，从 $i$ 走到 $j$ 相当于从 $i$ 先到 $n+1$ 再到 $j$，权值恰好为 $X_i+X_j+Y$。

建出这个图跑 dijkstra 即可。

---

### 题解 13：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：Kevin_Mu（UID 1088617）
- 发布时间：2026-06-22 11:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tvns9uok

## 题意简述

给定 $n$ 个点，$m$ 条边，以及一种特殊的移动方式：花费 $X_i+X_j+Y$ 从点 $i$ 移动到点 $j$。求从点 $1$ 到所有点的最短路。

## 题目解析

考虑如何描述特殊的移动方式，如果你写过 [[CSP-S 2025] 道路修复](https://www.luogu.com.cn/problem/P14362)，也许会有一点启发。

事实上，只需要新建两个点 $n+1$，$n+2$，新建一条从 $n+1$ 到 $n+2$，花费为 $Y$ 的边。同时对于所有点 $i$，新建两条边：一条从 $i$ 到 $n+1$，花费为 $X_i$，另一条从 $n+2$ 到 $i$，花费为 $X_i$。这样就可以保证所有的特殊移动方式都能走到。

然后跑一次 Dijkstra 求单源最短路即可。

::::info[代码]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int INF = 1e17;
const int maxn = 200010;
vector<pair<int,int> > G[maxn];
int n, m, x[maxn], y, dis[maxn], vis[maxn];
signed main()
{
	cin>>n>>m>>y;
	G[n+1].push_back({n+2,y});
	for(int i=1;i<=m;i++)
	{
		int u, v, w;
		cin>>u>>v>>w;
		G[u].push_back({v,w});
		G[v].push_back({u,w});
	}
	for(int i=1;i<=n;i++)
	{
		dis[i] = INF;
		int w;cin>>w;
		G[i].push_back({n+1,w});
		G[n+2].push_back({i,w});
	}
	dis[1] = 0;
	dis[n+1] = dis[n+2] = INF;
	priority_queue<pair<int,int> > q;
	q.push({0,1});
	while(!q.empty())
	{
		int u = q.top().second;
		q.pop();
		if(vis[u]) continue;
		vis[u] = 1;
		for(auto p:G[u])
		{
			int v = p.first, w = p.second;
			if(dis[u]+w<dis[v])
			{
				dis[v] = dis[u]+w;
				q.push({-dis[v],v});
			}
		} 
	}
	for(int i=2;i<=n;i++)
		cout<<dis[i]<<" ";
	return 0;
}
```

::::

---

### 题解 14：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：do_homework（UID 1039058）
- 发布时间：2026-06-22 10:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1amiaby5

### 题目描述
AtCoder 国有 $N$ 个城市和 $M$ 条道路。第 $i$ 条道路连接城市 $u_i$ 和 $v_i$，通行需要 $T_i$ 分钟。
此外，每个城市都安装了传送门，从城市 $i$ 传送到城市 $j$ 需要 $X_i + X_j + Y$ 分钟。

对于每个 $k=2,3,\ldots,N$，求从城市 $1$ 到城市 $k$ 的最短时间。
### 解题思路
考虑将传送门转换为边，$u\to v$ 的传送门边权为 $X_u+X_v+Y$.   
注意到除了传送们外这题就是普通的单源最短路，然而直接从每个点像其他所有点连边时间复杂度为 $O(n^2)$，考虑优化建图。  
传送门从 $i$ 到 $j$ 的代价是 $X_i + X_j + Y$，可以拆分为：
- 从 $i$ 到虚拟节点需要 $X_i+Y$ 分钟
- 从虚拟节点到 $j$ 需要 $X_j+Y$ 分钟

所以我们只需要建一个虚拟节点向所有点 $u$ 连 **有向边**，边权为 $X_u+Y$ 的边，再从所有节点向虚拟节点连有向边，边权为 $X_u$，最后跑单元最短路即可。
### 复杂度
- 时间复杂度：$O((N+M)\log N)$
- 空间复杂度：$O(N+M)$
### 代码
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
int dis[N],vis[N];
int n,m,u,v,w,Y;
int X[N];
struct node{
	int to;
	int val;
	bool operator < (const node& b) const{
		return b.val<val;
	}
};
priority_queue<node> q;
vector<node>vt[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	memset(dis,0x3f,sizeof dis);
	cin>>n>>m>>Y;
	for(int i=0;i<m;i++){
		cin>>u>>v>>w;
		vt[u].push_back({v,w});
		vt[v].push_back({u,w});
	}
	for(int i=1;i<=n;i++){
		cin>>X[i];
	}
	for(int i=1;i<=n;i++){
		vt[i].push_back({0,X[i]});
		vt[0].push_back({i,X[i]+Y});
	}
	dis[1]=0;
	q.push({1,0});
	while(!q.empty()){
		node now=q.top();
		q.pop();
		if(vis[now.to]) continue;
		vis[now.to]=1;
		for(auto x:vt[now.to]){
			if(vis[x.to]) continue;
			if(dis[x.to]>dis[now.to]+x.val){
				dis[x.to]=dis[now.to]+x.val;
				q.push({x.to,dis[x.to]});
			}
		}
	}
	for(int i=2;i<=n;i++){
		cout<<dis[i]<<" ";
	}
	return 0;
}

---

### 题解 15：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：xjsmsms（UID 723205）
- 发布时间：2026-06-22 09:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jp9o5i8m

这个题就是跑一个单源最短路，但是我们直接建图上会有一些困难，对于每个 $(i,j)$ 之间的传送门都建一条边总边数是 $O(n^2)$ 级别的。我们不能接受。所以这个题实际上解决了建图这个问题就是一个 dijkstra 的板子。

我们考虑怎么建图，$x_i + x_j + Y$ 这个式子很特殊的，我们考虑把它拆成一条 $i$ 的出边和一条 $j$ 的入边，这样我们建一个超级源点 $0$，对 $(i,0)$ 之间建一条边权为 $x_i + Y$ 的边，对 $(0,j)$ 之间建一条边权为 $x_j$ 的边就行了。

```cpp
#include <bits/stdc++.h>
#define ll long long 
#define rep(i,a,n) for(int i = (a);i<=(n);++i)
#define endl '\n'
#define INF 0x3f3f3f3f3f3f3f3f

using namespace std;
template<typename T>inline void read(T &x){
	char c = getchar();
	short int t = 1;x = 0;
	for(;!isdigit(c);c = getchar())if(c == '-')t=-1;
	for(;isdigit(c);c = getchar())x = (x<<1) + (x<<3) + (c^48);
	x*=t;
}
template<typename T>inline void write(T x){
	if(x < 0){
		x = -x;
		putchar('-');
	}
	if(x >= 10){
		write(x/10);
	}
	putchar(x%10 + '0');
}
const int N = 2e5 + 10;
int n = 0,m = 0,y = 0;

struct node{
	ll num,dis;
	node(ll a = 0,ll b = 0){
		num = a;dis = b;
	}
	bool operator < (const node a) const{
		return dis > a.dis;
	}
};
vector<node> vec[N];
priority_queue<node> q;
ll dis[N],x[N];
bool vis[N];

void dij(int s){
	rep(i,0,n){dis[i] = INF;vis[i] = 0;}
	dis[s] = 0;
	q.push(node(s,0));
	while(!q.empty()){
		node u = q.top();
		q.pop();
		if(vis[u.num]) continue;
		vis[u.num] = 1;
		for(auto v : vec[u.num]){
			if(dis[v.num] > dis[u.num] + v.dis){
				dis[v.num] = dis[u.num] + v.dis;
				q.push({v.num,dis[v.num]});
			}
		}
	}
}

signed main(){
	read(n);read(m);read(y);
	rep(i,1,m){
		int u = 0,v = 0,w =0 ;
		read(u);read(v);read(w);
		vec[u].push_back(node(v,w));
		vec[v].push_back(node(u,w));
	}
	
	rep(i,1,n){
		read(x[i]);
		vec[i].push_back(node(0,x[i] + y));
		vec[0].push_back(node(i,x[i]));
	}
 	dij(1);
	rep(i,2,n){
		write(dis[i]);
		putchar(' ');
	}
	
	return 0;
}
```

感觉 D,E 完全没上难度，然后后面 F,G 直接是不可做题。提前 40 分钟就下场了。

---

### 题解 16：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-06-22 07:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ffnqpzc9

## 思路
首先显然不可能建所有的边。我们可以构造一个超级原点，使得第 $i$ 座城市通向超级原点的道路的长度为 $X_i + Y$，超级原点通向第 $i$ 座城市的道路的长度为 $X_i$ 这样子即便不建所有的边也可以起到同样的效果。最后直接跑 Dijkstra 即可。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
struct city{
	long long shu,id;
	bool friend operator < (city shu1,city shu2){
		return shu1.id>shu2.id;
	}
};
long long n,m,k,l,r,z,a[200010],b[200010];
vector<long long> v[200010],w[200010];
priority_queue<city> q;
void zhi(long long shu){
	q.pop( ),a[shu]=1;
	for(int i=0;i<v[shu].size( );i++){
		if(a[v[shu][i]]) continue;
		b[v[shu][i]]=min(b[v[shu][i]],b[shu]+w[shu][i]);
		q.push({v[shu][i],b[v[shu][i]]});
	}
	while(q.empty( )==0&&a[q.top( ).shu]) q.pop( );
	if(q.empty( )==0) zhi(q.top( ).shu);
}
int main(  ){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m>>k;
	for(int i=1;i<=m;i++){
		cin>>l>>r>>z;
		v[l].push_back(r);
		w[l].push_back(z);
		v[r].push_back(l);
		w[r].push_back(z);
	}
	for(int i=1;i<=n;i++){
		cin>>l;
		v[i].push_back(0);
		w[i].push_back(l+k);
		v[0].push_back(i);
		w[0].push_back(l);
	}
	b[0]=1e17;
	for(int i=2;i<=n;i++) b[i]=1e17;
	q.push({1,0});
	zhi(1);
	for(int i=2;i<=n;i++) cout<<b[i]<<" ";
	return 0;
}
```

---

### 题解 17：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：good1210（UID 1497153）
- 发布时间：2026-06-21 09:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4kmrzg1l

## 题意

给定一张有 $n$ 个结点、$m$ 条双向边的图，给定序列 $x_1, x_2, \cdots, x_n$ 和 $y$，则结点 $i$ 至结点 $j$ 的边的边权为 $x_i + x_j + y$。求结点 $1$ 至其它结点的最短路。

## 做法

因为 $n\le 2\times 10^5$，所以不可以 $O(n^2)$ 建出完整的图。

我们考虑添加一个虚拟结点 $0$，规定结点 $i$ 至结点 $0$ 的边权为 $x_i$，结点 $0$ 至结点 $i$ 的边权为 $x_i + y$。

则我们可以对原图以结点 $1$ 为源点，跑一遍 Dijkstra。即可求出结点 $1$ 至其它节点的最短路。

## 代码

代码如下：

:::success[代码]
```cpp
#include <iostream>
#include <algorithm>
#include <bitset>
#include <stack>
#include <queue>
#include <vector>
#include <map>
#include <unordered_map>
#include <set>
#include <unordered_set>
#include <cmath>
#include <cstdlib>
#include <string>
#include <cstring>
#include <iomanip>

#define INF 1e18
#define int long long
#define pii pair<int, int>
#define fi first
#define se second

using namespace std;

int n, m, y, x[200005];
vector<pii> g[200005];
int vis[200005], dis[200005];
priority_queue<pii, vector<pii>, greater<pii>> q;

inline void dijkstra(int s) {
    for (int i = 0; i <= n; i++) dis[i] = INF;
    dis[s] = 0;
    q.push({dis[s], s});
    while (q.size()) {
        auto u = q.top().se; q.pop();
        if (vis[u]) continue;
        vis[u] = 1;
        for (auto p : g[u]) {
            int v = p.fi, w = p.se;
            if (dis[v] > dis[u] + w) {
                dis[v] = dis[u] + w;
                q.push({dis[v], v});
            }
        }
    }
    return;
}

signed main() {
    cin >> n >> m >> y;
    for (int i = 1, u, v, w; i <= m; i++) {
        cin >> u >> v >> w;
        g[u].push_back({v, w});
        g[v].push_back({u, w});
    }
    for (int i = 1; i <= n; i++) {
        cin >> x[i];
        g[i].push_back({0, x[i]});
        g[0].push_back({i, x[i] + y});
    }
    dijkstra(1);
    for (int i = 2; i <= n; i++) cout << dis[i] << " ";
    return 0;
}
```
:::

时间复杂度为 $O((n + m)\log n)$。

---

### 题解 18：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：_Seg_Wick_Tree_（UID 1288734）
- 发布时间：2026-06-22 15:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gwnfvkzl

典中典。

建立虚点 $n + 1$，对于每个满足 $1 \le i \le n$ 的点 $i$，向点 $n + 1$ 连一条 $X_i + Y$ 的边，再让 $n+1$ 向 $i$ 连一条 $X_i$ 的边，之后跑最短路即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define pii pair<ll,ll>
#define dgd priority_queue<ll>
#define xgd priority_queue<pii,vector<pii>,greater<pii>>
#define fi first
#define se second
#define pbk push_back
#define all(_c) _c.begin(),_c.end()
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define nl cout << "\n"
const int INF=1e9;
const ll Inf=4e18;
const int abc=26;
const double pi=3.1415926;
int read(){
    int x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-48;c=getchar();}
    return x*f;
}
ll n,m,y;
ll u,v,w,c[200010];
ll dis[200010],vis[200010];
vector<pii> g[200010];
xgd q;
void solve(){
	cin >> n >> m >> y;
	rep(i,1,m){
		cin >> u >> v >> w;
		g[u].pbk({v,w});
		g[v].pbk({u,w}); 
	}
	rep(i,1,n){
		cin >> c[i];
		g[i].pbk({n+1,c[i]+y});
		g[n+1].pbk({i,c[i]});
	}
	q.push({0,1});
	for(int i=2;i<=n+1;i++) dis[i]=Inf;
	while(!q.empty()){
		pii res=q.top();q.pop();
		w=res.fi;u=res.se;
		if(vis[u]) continue;
		vis[u]=1;
		for(int i=0;i<g[u].size();i++){
			ll v=g[u][i].fi,k=g[u][i].se;
			dis[v]=min(dis[v],w+k);
			q.push({dis[v],v});
		}
	}
	for(int i=2;i<=n;i++) cout << dis[i] << " ";
	nl;
    return;
}
int main(){
    ios::sync_with_stdio(false);
    cout.tie(0),cin.tie(0);
    int t=1;
    while(t--) solve();
    return 0;
}
```

---

### 题解 19：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-06-22 13:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/re422b0v

## 题意简述
给定一个 $n$ 个点 $m$ 条边的带权无向图。给定 $\{x_n\}$，除了图原有的边外，可以花费 $x_i + x_j + y$ 从 $i$ 点立即抵达 $j$ 点。问从 $1$ 号点到 $2 \sim n$ 号中的每一个点的最小花费。

## 思路
考虑建立虚点 $0$，花费 $x_i + x_j + y$ 从 $i$ 到 $j$ 可以理解为先花费 $x_i$ 从 $i$ 到 $0$，再花费 $x_j + y$ 从 $0$ 到 $j$。

发现 $0$ 和 $i$ 之间的边权只和 $i$ 与边的方向有关。这样，对于每个点 $i$，我们就可以在原图中连接从 $0$ 到 $i$ 长 $x_i + y$ 和从 $i$ 到 $0$ 长 $x_i$ 的两条有向边。

最后跑 Dijkstra 即可。新图的点数为 $n+1$，有向边数为 $2m + 2n$（无向边视为两条有向边），时间复杂度 $O((n+m) \log (n+m))$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
struct edge
{
	int v;
	ll w;
	edge(int _v=0,ll _w=0):v(_v),w(_w){}
};
struct node
{
	int u;
	ll d;
	node(int _u=0,ll _d=0):u(_u),d(_d){}
	bool operator<(const node& oth) const
	{
		return d > oth.d;
	}
};
int n,m;
ll y;
vector<edge> g[200007];
priority_queue<node> q;
ll dis[200007];
void dijkstra()
{
	memset(dis,0x3f,sizeof(dis));
	dis[1] = 0;
	q.emplace(node(1,0));
	while(!q.empty())
	{
		auto u = q.top();
		q.pop();
		if(u.d>dis[u.u])
			continue;
		for(auto v:g[u.u])
		{
			if(dis[v.v]<=dis[u.u]+v.w)
				continue;
			dis[v.v] = dis[u.u] + v.w;
			q.emplace(node(v.v,dis[v.v]));
		}
	}
}
int u,v;
ll t;
signed main()
{
	cin.tie(nullptr);
	cout.tie(nullptr);
	ios::sync_with_stdio(false);
	cin>>n>>m>>y;
	for(int i=1;i<=m;i++)
	{
		cin>>u>>v>>t;
		g[u].emplace_back(edge(v,t));
		g[v].emplace_back(edge(u,t));
	}
	for(int i=1;i<=n;i++)
	{
		cin>>t;
		g[i].emplace_back(edge(0,t));
		g[0].emplace_back(edge(i,t+y));
	}
	dijkstra();
	for(int i=2;i<=n;i++)
		cout<<dis[i]<<' ';
} 
```

---

### 题解 20：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：_OokoukioO_（UID 1665658）
- 发布时间：2026-06-22 13:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mvws2w5h

最短路模板。

## 思路
没有传送门时直接跑[单源最短路径](https://www.luogu.com.cn/problem/P3371)即可。

有传送门的话直接 $O(n^2)$ 建边肯定是不行的，但是很容易发现 $O(n^2)$ 建边每条边都会建 $n$ 遍，所以我们可以开一个**虚拟节点**，传送时都先经过这条边再走其他点：先连 $(i,n+1)$，边权为 $X_i$，$(n+1,i)$，边权为 $X_i+Y$。这样就不用重复建边了。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 2e5 + 5;
int n, m, Y, dis[N];
vector <pair <int, int>> e[N];
bool vis[N];
priority_queue <pair <int, int>, vector <pair <int, int>>, greater <pair <int, int>> > q;
signed main() {
	ios;
	memset(dis, 0x3f, sizeof(dis)), dis[1] = 0, q.push({0, 1});
	in >> n >> m >> Y;
	while (m--) {
		int u, v, w;
		in >> u >> v >> w;
		e[u].push_back({v, w}), e[v].push_back({u, w});
	}
	for (int i = 1; i <= n; i++) {
		int x;
		in >> x;
		e[i].push_back({n + 1, x}), e[n + 1].push_back({i, x + Y});
	}
	while (!q.empty()) {
		int u = q.top().second;
		q.pop();
		if (vis[u]) continue;
		vis[u] = true;
		for (auto [v, w] : e[u])
			if (dis[u] + w < dis[v]) dis[v] = dis[u] + w, q.push({dis[v], v});
	}
	for (int i = 2; i <= n; i++) out << dis[i] << ' ';
	return 0;
}
```

---

### 题解 21：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：yueyixuan1（UID 1557175）
- 发布时间：2026-06-22 12:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4f86lwq5

## 题意

有 $n$ 座城市和 $m$ 条连接城市间的双向路，每条路有一个费用。

此外，每个城市 $i$ 都有一个传送门参数 $X_i$。你可以从任意城市 $i$ 直接传送到任意城市 j，总花费为 $X_i+X_j+Y$，其中 $Y$ 输入中会给你。

求出从城市 $1$ 出发，分别到达城市 $2, 3,\dots, n$ 的最短花费。

## 思路

考虑连边，这样子是 $O(n^2)$ 的，显然不可行。

不妨建立一个 $0$ 号点：

- 首先节点 $i$ 连接节点 $0$，花费为 $X_i$。
- 然后节点 $0$ 连接节点 $j$，花费为 $X_j+Y$。
- 这样子 $i$ 通过 $0$ 点到 $j$，花费就是 $X_i+X_j+Y$，符合题意。

建好图之后直接跑一遍最短路就可以了。

## 代码

```cpp
struct node{
    int y,z;
    node(int yy, int zz){
        y=yy;
        z=zz;
    }
};
int n,m;
set<pair<int, int>> se;
vector<node> pic[200010];
int d[200010];int y;
int a[200005];

inline void Dijkstra(int S){
    fill(d,d+n+1, 2e18);
    d[S]=0;
    se.clear();
    for(int i=0;i<=n;i++){
        se.insert({d[i], i});
    }
    while(!se.empty()){
        int x=se.begin()->second;
        if (d[x]==2e18){
            break;
        }
        se.erase(se.begin());
        for(auto i : pic[x]){
            if (d[x]+i.z<d[i.y]){
                se.erase({d[i.y], i.y});
                d[i.y]=d[x]+i.z;
                se.insert({d[i.y], i.y});
            }
        }
    }
    
}

inline void solve(){
    n=read(),m=read(),y=read();
    for(int u,v,w,i=1;i<=m;i++){
        u=read(),v=read(),w=read();
        pic[u].pb(node(v,w));
        pic[v].pb(node(u,w));
    }
    for(int i=1;i<=n;i++){
        a[i]=read();
    }
    for(int i=1;i<=n;i++){
        pic[0].pb(node(i, a[i]+y));
        pic[i].pb(node(0, a[i]));
    }
    Dijkstra(1);
    for(int i=2;i<=n;i++){
        printf("%lld ", d[i]);
    }
}
```

## 双倍经验

类似题目 [P1550](https://www.luogu.com.cn/problem/P1550)。

---

### 题解 22：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：hui_ren（UID 1566493）
- 发布时间：2026-06-21 17:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6oucnhod

## AT_abc463_e [ABC463E] Roads and Gates 题解

### 题目翻译

给定一个有 $N$ 个点和 $M$ 条边的无向图，第 $i$ 条边连接着 $u_i$ 和 $v_i$，所需通行时间为 $T_i$ 分钟。

此外，你可以使用传送。在第 $i$ 个点使用传送到第 $j$ 个点需要 $X_i+X_j+Y$ 分钟。

对于 $k=2,3,\dots,N$，请回答：

- 点 $1$ 到点 $k$ 需要的最少时间是多少分钟？

### 思路解析

这是一张图，带着边权。求单源最短路。很明显，这是一道 Dijkstra 的题目。请先学习[【模板】单源最短路径（标准版）](https://www.luogu.com.cn/problem/P4779)，这篇文章中，不会对 Dijkstra 进行详细的讲述。

我们发现，本题与模板题最大的区别，是你可以用传送。那么，我们是不是可以认为，第 $i$ 个点到第 $j$ 个点，有一条边权为 $X_i+X_j+Y$ 的边？显然可以。但是，如果一个一个建边，点太多了，肯定会超时。

注意到每一次传送，在出发点或到达点相同的情况下，会有一段路程是重复的。具体的，如果出发点都是 $i$，那么重复的路程就是边权为 $X_i$ 的边；如果到达点都是 $i$，那么重复的路程就是边权为 $X_i+Y$ 的边。那么，我们就可以考虑，如何把重复的路程合并，只建一遍。

我们可以自己造一个点 $a$，第 $i$ 个点到 $a$ 的有向边边权为 $X_i$，$a$ 到第 $i$ 个点的有向边边权为 $X_i+Y$。这样，通过传送从点 $i$ 到点 $j$ 就相当于从点 $i$ 走了一条边权为 $X_i$ 的边到了 $a$，再从 $a$ 走了一条边权为 $X_j+Y$ 的路到了 $j$。

按照刚刚的流程重建好图之后，我们直接跑 Dijkstra 就行了。

### C++ 代码
```cpp
#include<iostream>
#include<vector>
#include<queue>
#include<utility>
#define int long long
using namespace std;
int n,m,s,t,x,y,z;
vector<bool> went;
vector<long long> dis;
vector<vector<pair<int,int>>> v;;
priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>> pq;
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin>>n>>m>>s;
	dis.resize(n+1,1e18);
    dis[1]=0;
    v.resize(n+1);
    went.resize(n+1,false);
	for(int i=1;i<=m;i++)
	{
		cin>>x>>y>>z;
		v[x].push_back(make_pair(y,z));
		v[y].push_back(make_pair(x,z));
	}
	for(int i=1;i<=n;i++)
	{
		cin>>x;
		v[i].push_back(make_pair(0,x));
		v[0].push_back(make_pair(i,x+s));
	}
	pq.push(make_pair(0,1));
	while(!pq.empty())
	{
		int id=pq.top().second;
        long long sum=pq.top().first;
        pq.pop();
		if(went[id]) continue;
		went[id]=true;
		for(int j=0;j<v[id].size();j++)
		{
			if(dis[v[id][j].first]>dis[id]+v[id][j].second)
			{
				dis[v[id][j].first]=dis[id]+v[id][j].second;
                pq.push(make_pair(dis[v[id][j].first],v[id][j].first));
			}
		}
	}
    for(int i=2;i<=n;i++)
    {
        cout<<dis[i]<<' ';
    }
	return 0;
}
```

---

### 题解 23：题解：AT_abc463_e [ABC463E] Roads and Gates

- 作者：kgai（UID 1843790）
- 发布时间：2026-06-20 21:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lkn62e5g

# [AT_abc463_e](https://luogu.com.cn/problem/AT_abc463_e) 题解

## 题意

给一张图，$N$ 个节点，$M$ 条道路，第 $i$ 条道路**双向**连接 $u_i$ 和 $v_i$ 两个节点，通过需要 $T_i$ 的时间。

在任意的节点 $i,j$ 之间，还存在一对传送门，可以花费 $X_i+X_j+Y$ 的时间从 $i$ 到 $j$。

求从节点 $1$ 到其它节点的最短路。

## 解法

如果没有传送门，这就是一道 Dijkstra 的裸题。

加上传送门后，如果直接建边，就要额外建 $n^2$ 条边。这显然会炸。

这时我们要用到图论题的一个小 trick：**如果需要建的边太多，就尝试加虚拟点**。

我们观察题目中给的传送门时间的式子，不难发现可以认为是三段路径的和。移项，得 $X_i+Y+X_j$。这时就可以建两个虚拟点 $P$ 和 $Q$，然后进行建边：将所有的 $i$ 向 $P$ 连一条边权为 $X_i$ 的边；$P$ 向 $Q$ 连一条权为 $Y$ 的边；$Q$ 向所有的 $i$ 连一条权为 $X_i$ 的边。（代码中，`VIR1` 就是 $P$，`VIR2` 就是 $Q$）

这样，我们就实现了“传送门”的建边啦！

最后跑一遍 Dijkstra 即可。

若是感性地理解，**这种优化方法就相当于将原本“凌乱”的边用几个点“捆扎”起来**。

希望对大家有帮助！

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10, VIR1=2e5+3, VIR2=2e5+4;//VIR1，VIR2 是两个虚拟点 
typedef pair<int, int> pii;
int n, m, y;
vector<pii>e[N];

priority_queue<pii, vector<pii>, greater<pii> >pq;//dis, u
bool vis[N];
int dis[N];
void Dijkstra(){
	memset(dis, 0x3f, sizeof dis);
	dis[1] = 0;
	pq.push({0, 1});
	while(!pq.empty()){
		int u = pq.top().second;
		pq.pop();
		if(vis[u]) continue;
		vis[u] = true;
		for(pii p : e[u]){
			int v = p.first, w = p.second;
			if(dis[v] > dis[u] + w){
				dis[v] = dis[u] + w;
				pq.push({dis[v], v});
			}
		}
	}
}
signed main()
{
	cin >>n >>m >>y;
	e[VIR1].push_back({VIR2, y});
	for(int i=1; i<=m; i++){//正常路 
		int u, v, t;
		cin >>u >>v >>t;
		e[u].push_back({v, t});
		e[v].push_back({u, t});
	}
	for(int i=1; i<=n; i++){//传送门 
		int x;
		cin >>x;
		e[i].push_back({VIR1, x});
		e[VIR2].push_back({i, x});
	}
	Dijkstra();
	for(int i=2; i<=n; i++)
		cout <<dis[i] <<(i == n ? '\n' : ' ');
	return 0;
}
```

---

