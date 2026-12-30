# AT_kupc2021_e PERMST

- 难度：省选/NOI−（difficulty=6）
- 标签：线段树, 并查集, 最近公共祖先 LCA, 树链剖分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2021_e

## 题目描述

有一个包含 $N$ 个顶点、$M$ 条边的无向简单连通图 $G$。$G$ 的顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。第 $i$ 条边连接顶点 $u_i$ 和顶点 $v_i$。

给定一个长度为 $M$ 的只包含 $0$ 和 $1$ 的数列 $C = (c_1, c_2, \ldots, c_M)$。当 $c_i = 0$ 时，第 $i$ 条边被涂成蓝色；当 $c_i = 1$ 时，第 $i$ 条边被涂成红色。满足 $c_i = 1$ 的 $i$ 恰好有 $N-1$ 个，并且所有红色的边构成 $G$ 的一棵生成树。

请在满足下述条件的所有 $1$ 到 $M$ 的排列 $P = (p_1, p_2, \ldots, p_M)$ 中，输出字典序最小的一个：

- 若将第 $i$ 条边的权值设为 $p_i$，则 $G$ 的最小生成树所用的所有边都是红色的。
- 此时，$G$ 的最小生成树是唯一确定的。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$ $u_1$ $v_1$ $c_1$ $u_2$ $v_2$ $c_2$ $\vdots$ $u_M$ $v_M$ $c_M$

## 输出格式

请输出满足条件的排列 $P = (p_1, p_2, \ldots, p_M)$ 中字典序最小的一个，格式如下，末尾需换行。

不得包含多余的空格或除末尾外的换行。（2021年10月31日 14:21 补充）

> $p_1$ $p_2$ $\ldots$ $p_M$

## 样例

### 样例输入 #1

```text
4 5
1 2 0
2 3 1
3 4 1
2 4 0 
1 3 1
```

### 样例输出 #1

```text
3 1 4 5 2
```

## 提示

### 限制条件

- $2 \le N \le 2 \times 10^5$
- $N - 1 \le M \le 2 \times 10^5$
- $1 \le u_i < v_i \le N$
- 对于 $1 \leq i < j \leq M$，有 $(u_i, v_i) \neq (u_j, v_j)$
- $c_i \in \{0, 1\}$
- $\{ \text{边 } i \mid c_i = 1 \}$ 构成 $G$ 的一棵生成树。

### 样例解释 1

当 $P = (3, 1, 4, 5, 2)$ 时，将第 $i$ 条边的权值设为 $P_i$，此时最小生成树所用的所有边都是红色的。$P = (4, 1, 2, 5, 3)$ 也满足条件，但字典序最小的是 $(3, 1, 4, 5, 2)$。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_kupc2021_e PERMST

- 作者：IEadCa（UID 1458545）
- 发布时间：2025-09-09 20:21
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/m3q49k0h

# AT_kupc2021_e PERMST题解

[题目传送门（Luogu）](https://www.luogu.com.cn/problem/AT_kupc2021_e)

[题目传送门（Atcoder）](https://atcoder.jp/contests/kupc2021/tasks/kupc2021_e)

模拟赛考到这到题了，来写一篇题解加深一下。

## 思路

我们回顾一下最小生成树 [Kruskal](https://oi-wiki.org/graph/mst/#kruskal-%E7%AE%97%E6%B3%95) 算法的建树过程。我们从最小边权的边开始，按边权从小到大依次加入，如果某次加边产生了环，就扔掉这条边，直到加入了 $n - 1$ 条边，即形成了一棵树。

我们要求每次加入的都是红边。所以，对于任意的蓝边 $(u, v)$，我们必须在前面总有一条权值更小的红边去将 $u, v$ 集合连接起来。

而我们又知道红边构成了一棵生成树。

如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/o8he49n5.png)

此时，如果我们新增连接 $(u, v)$ 一条蓝色边。

![](https://cdn.luogu.com.cn/upload/image_hosting/ouz5c7mv.png)

那么对于所有在 $(u, v)$ 简单路径上的红色边，他们的权值都要小于蓝色边。

有了这一个结论，我们就可以设计算法。

考虑暴力算法，我们对于每条蓝色边 $(u, v)$，都去暴力跳到他们的最近公共祖先（下面简称为 lca），将路径上的所有以前没有赋值过的点全部赋值，然后给当前的蓝色边赋值。

这样的复杂度显然是不行的。考虑优化。

![](https://cdn.luogu.com.cn/upload/image_hosting/clv4f25j.png)

处理蓝边 $(2, 3)$ 时，如果我们之前已经处理过蓝边 $(1, 2)$，那么我们不需要再次处理 $(1, 2)$ 上简单路径的所有边。而这样的边肯定是将一段连续的集合连接起来的，所以我们可以使用并查集优化。

我们让一段已经处理过的路径的集合深度最高的节点作为当前集合的头结点，这样我们就可以直接跳到没有处理过的节点。

直到跳到 $u, v$ 属于同一集合为止。

## AC code
```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define debug "-------------------\n"
#define rep(I, A, B) for (int I = (A); I <= (B); I++)
#define dwn(I, A, B) for (int I = (A); I >= (B); I--)
#define int long long
using namespace std;
const int INF = 0x3f3f3f3f3f3f3f3f, mod = 1e9 + 7;
int add(int a, int b){ a += b; if(a >= mod) a -= mod; return a;}
int sub(int a, int b){ a-= b; if(a < 0) a += mod; return a;}
template <typename T>
inline void read(T &x) {
    x = 0; char c = getchar();
    int f = 0;
    for (; !isdigit(c); c = getchar()) f |= c == '-';
    for (; isdigit(c); c = getchar()) x = x * 10 + (c ^ 48);
    if (f) x = -x;
}

template <typename T, typename ...Args>
inline void read(T &x, Args &...args) {
    read(x), read(args...);
}
template <typename T>
inline void write(T x, char ch) {
    if (x < 0) x = -x, putchar('-');
    static short st[70], tp;
    do st[++tp] = x % 10, x /= 10; while (x);
    while (tp) putchar(st[tp--] | 48);
    putchar(ch);
}

template <typename T, typename ...Args>
inline void write(T x, char ch, Args ...args) {
    write(x, ch), write(args...);
}

const int N = 5e5 + 5;
vector<pair<int, int> > g[N];
struct Edge{
	int u, v, c;
}E[N];
int fa[N];
int n, m;
void init(){
	rep(i, 1, m) fa[i] = i;
}
int find(int x){
	if(fa[x] == x) return x;
	return fa[x] = find(fa[x]);
}
void merge(int x, int y){
	x = find(x), y = find(y);
	if(x == y) return;
	fa[x] = y;
}
int fat[N], dep[N];
int id[N];
int w[N];
void dfs(int u, int f, int i){
	fat[u] = f;
	id[u] = i;
	dep[u] = dep[f] + 1;
	for(auto p : g[u]){
		int v = p.first;
		if(v == f) continue;
		dfs(v, u, p.second);
	}
}
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	read(n, m);
	init();
	rep(i, 1, m){
		int u, v, c;
		read(u, v, c);
		E[i] = {u, v, c};
		if(c == 1){
			g[u].push_back({v, i});
			g[v].push_back({u, i});
		}
	}
	dfs(1, 0, 0);
	int cnt = 0;
	rep(i, 1, m){
		int u = E[i].u, v = E[i].v;
		if(dep[u] < dep[v]) swap(u, v);
		if(E[i].c == 1){
			if(w[i]) continue;
			w[i] = ++cnt;
			merge(u, v);
		}else{
			vector<int> ve;
			while(find(u) != find(v)){
				u = find(u), v = find(v);
				if(dep[u] < dep[v]) swap(u, v);
				ve.push_back(id[u]);
				merge(u, fat[u]);
			}
			sort(ve.begin(), ve.end());
			for(int x : ve){
				w[x] = ++cnt;
			}
			w[i] = ++cnt;
		}
	}
	rep(i, 1, m) cout << w[i] << " \n"[i == m];
	return 0;
}
```
# 题外话
初赛马上就要到了，希望大家都能打响2026赛季的第一枪。
祝我 rp++。
祝wzw@[oSomiwww](https://www.luogu.com.cn/user/760898)，zsr@[\_zsr311\_](https://www.luogu.com.cn/user/952524)，tsy@[tsy34](https://www.luogu.com.cn/user/1066643)，
rxr@[rxr2018360074](https://www.luogu.com.cn/user/1176168)。

rp++

---

### 题解 2：AT_kupc2021_e

- 作者：bijhla（UID 708102）
- 发布时间：2024-10-04 20:41
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/terykz2v

# AT_kupc2021_e

## 题目大意

给定一张**无向连通图**以及一颗**生成树**，要求给这张图的每条边赋权值，使得这颗生成树为**最小生成树**，且边权按照**给定**的顺序排列起来的**字典序最小**。

## 做法

我们将其视作向树上加边，而每添加一条边就会出现一个环（只考虑树边），而这条边的权值应该比环上的边的权值（还没赋权的）都小。

e.g.

![](https://cdn.luogu.com.cn/upload/image_hosting/p3t1nubh.png)

在这张图中，黑色和红色的边是树边，蓝色是要添加的边，红色表示已经确定了边权的边，黑色表示还没确定，边上的数字表示这条边在给定顺序的下标。

1. 将这 $1, 3, 5, 6$ 几条边按大小排序，并依次赋权

2. 最后再给蓝色边赋权

我们按给定的顺序从左往右依次计算，如果是树边并且没赋权就直接赋权，如果是非树边就按照上面的方法构造即可。

那么现在的问题就是如何更新环上的边以及查询那些边没有被赋权。

这里提供两种方法。

### 树剖

线段树每个节点维护一个 set，表示有哪些点没有被赋权，实现单点修改，区间查询即可（因为每个节点只会被计算一次，所以还是 $O (n \log n)$ 的）。

~~代码太丑就不放了。~~

### 并查集

将赋过权的点缩成一个，然后将这条边的两端点分别暴力向上跳到 lca 即可。

详见代码。


```cpp
#include <bits/stdc++.h>
#define PII pair <int, int>
#define ll long long
#define MP make_pair
#define PB push_back
using namespace std;
constexpr int N = 5e5 + 10;
//存边
struct node
{
    int u, v, ty;
} e[N];
vector <PII> g[N];
//fat是并查集，f是lca，ed[u]表示u和u的父亲组成边的编号，cnt用来记录当前赋的边权
int n, m, ans[N], fat[N], d[N], f[N][50], ed[N], M, cnt;
//存有哪些边这次需要计算
set <int> s;
//初始化并查集
inline void init (int n) {for (int i = 1; i <= n; i++) fat[i] = i;}
int find (int x) {return fat[x] == x ? x : fat[x] = find (fat[x]);}
//将深度大的合并到深度小的
inline void merge (int x, int y)
{
    int p = find (x), q = find (y);
    if (p == q) return;
    if (d[p] > d[q]) fat[p] = q;
    else fat[q] = p;
}
//预处理
void dfs (int u, int fa, int from)
{
    f[u][0] = fa, d[u] = d[fa] + 1, ed[u] = from;
    for (int i = 1; i <= M; i++) f[u][i] = f[f[u][i - 1]][i - 1];
    for (int i = 0; i < (int) g[u].size (); i++)
    {
        int v = g[u][i].first, w = g[u][i].second;
        if (v == fa) continue;
        dfs (v, u, w);
    }
}
//求lca
inline int lca (int x, int y)
{
    if (d[y] < d[x]) swap (x, y);
    for (int i = M; i >= 0; i--) {if (d[f[y][i]] >= d[x]) y = f[y][i];}
    if (x == y) return x;
    for (int i = M; i >= 0; i--) {if (f[y][i] != f[x][i]) x = f[x][i], y = f[y][i];}
    return f[x][0];
}
//fat也表示组成这个所成的点中深度最浅的点
inline void update (int u, int v)
{
    if (find (u) == find (v)) return;
    int fa = lca (u, v);
    u = find (u), v = find (v);
    //跳u点
    while (d[u] > d[fa]) 
    {
        if (!ans[ed[u]]) s.insert (ed[u]);
        merge (u, f[u][0]);
        //每次跳到缩成点深度最浅的地方
        u = find (f[u][0]);
        if (d[u] <= d[fa]) break;
    }
    //跳v点
    while (d[v] > d[fa]) 
    {
        if (!ans[ed[v]]) s.insert (ed[v]);
        merge (v, f[v][0]);
        //每次跳到缩成点深度最浅的地方
        v = find (f[v][0]);
        if (d[v] <= d[fa]) break;
    }
    //给边赋权
    while (!s.empty ()) 
    {
        ans[*s.begin ()] = ++cnt;
        s.erase (s.begin ());
    }
}
int main()
{
    ios::sync_with_stdio (false);
    cin.tie (0);
    cout.tie (0);
    cin >> n >> m;
    init (n);
    M = log2 (n) + 1;
    for (int i = 1; i <= m; i++) cin >> e[i].u >> e[i].v >> e[i].ty;
    for (int i = 1; i <= m; i++) if (e[i].ty) g[e[i].u].PB (MP (e[i].v, i)), g[e[i].v].PB (MP (e[i].u, i));
    dfs (1, 0, 0);
    for (int i = 1; i <= m; i++)
    {
        //如果是非树边就先处理环上的，再给自己赋值
        if (!e[i].ty) update (e[i].u, e[i].v), ans[i] = ++cnt;
        else if (!ans[i]) ans[i] = ++cnt, merge (e[i].u, e[i].v);
        //如果是树边就给自己赋权并合并边所连接的点
    }
    for (int i = 1; i <= m; i++) cout << ans[i] << " \n"[i == m];
    return 0;
}
/*
4 5
1 2 0
2 3 1
3 4 1
2 4 0
1 3 1

3 1 4 5 2
*/
```

---

### 题解 3：题解：AT_kupc2021_e PERMST

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-08-03 13:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/b0h2vvsz

很有意思的一个题。

我们考虑从前往后对于边权进行赋值。对于当前枚举到的一条边，如果是红色，就让它取当前能取的最小值。考虑枚举到蓝色怎么做。

设这条蓝色的边为 $(u,v)$，由于这条蓝色的边不可能在最小生成树上，因此它的取值最小为最小生成树上，$u$ 到 $v$ 路径上的最大值加一。而我们要让这条边权值最小。

首先，先前已经进行过赋值的边，权值一定小于当前的这条边。因此，只用考虑先前没有赋值的边。我们只需要贪心，按输入顺序从小到大对这些边进行赋值即可。

现在问题转化为如何快速找没有赋值的边，考虑并查集，如果一条边已经赋值过了，我们就从这条边深度较大的点连向深度较小的点。找的时候直接并查集跳就好了。

这个并查集不能按秩合并，总的时间复杂度 $O(n \log n)$。

## AC Code
```cpp
#include<bits/stdc++.h>
#define pii pair<int , int>
using namespace std ;
const int MAXN = 5e5 + 7 ;
const int MAXL = 20 ;
struct Edge {
	int u , v ;
	int num ;
};

vector<Edge> g , h ;
vector<pii> dir[MAXN] ;

struct DSU {
	int fa[MAXN] ;
	
	void init(int n) {
		for (int i = 0 ; i <= n + 2 ; i ++) {
			fa[i] = i ;
		}
	}
	
	int get_fa(int u) {
		if (fa[u] == u)	return u ;
		return fa[u] = get_fa(fa[u]) ;
	}
	
	bool merge(int u , int v) {
		int Fau = get_fa(u) , Fav = get_fa(v) ;
		if (Fau == Fav)	return 0 ;
		
		fa[Fav] = Fau ;
		
		return 1 ;
	}
	
	bool check(int u , int v) {
		return get_fa(u) == get_fa(v) ;
	}
}e;

int fa[MAXN] , num[MAXN] , dep[MAXN] ;
int st[MAXN][MAXL] ;
void dfs(int u , int f , int d) {
	fa[u] = f ;
	st[u][0] = f ;
	dep[u] = d ;
	for (int i = 1 ; i < MAXL ; i ++) {
		st[u][i] = st[st[u][i - 1]][i - 1] ;
	}
	for (auto e : dir[u]) {
		int v = e.first , w = e.second ;		
		if (v == f)	continue ;
		num[v] = w ;
		dfs(v , u , d + 1) ;
	}
	return ;
}

int LCA(int u , int v) {
	if (dep[u] < dep[v])	swap(u , v) ;
	
	for (int i = MAXL - 1 ; i >= 0 ; i --) {
		if (dep[st[u][i]] >= dep[v]) {
			u = st[u][i] ;
		}
	}
	
	if (u == v)	return u ;
	
	for (int i = MAXL - 1 ; i >= 0 ; i --) {
		if (st[u][i] != st[v][i]) {
			u = st[u][i] ;
			v = st[v][i] ;
		}
	}
	
	return st[u][0] ;
}
int last ;
int ans[MAXN] ; 
void GetAns(int u , int v , int l) {
	vector<pii> b ;
	while (1) {
		u = e.get_fa(u) ;
		if (dep[u] <= dep[l])	break ;
		
		b.push_back({num[u] , u}) ;
		u = fa[u] ;
	}
	
	while (1) {
		v = e.get_fa(v) ;
		if (dep[v] <= dep[l])	break ;
		
		b.push_back({num[v] , v}) ;
		v = fa[v] ;
	}
	
	sort (b.begin() , b.end()) ;
	
	for (auto w : b) {
		ans[w.first] = ++last ;
		e.merge(fa[w.second] , w.second) ;
	}
}

bool vis[MAXN] ;
signed main() {
//	freopen("series.in" , "r" , stdin) ;
//	freopen("series.out" , "w" , stdout) ;
	
	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	int n , m ;
	cin >> n >> m ;
	vector<Edge> d ;
	for (int i = 1 ; i <= m ; i ++) {
		int u , v ;
		cin >> u >> v ;
		d.push_back({u , v , i}) ;
	}
	
	for (int i = 1 ; i < n ; i ++) {
		int c ;
		cin >> c ;
		vis[c - 1] = 1 ;
	}
	for (int i = 0 ; i < m ; i ++) {
		if (!vis[i]) {
			g.push_back(d[i]) ;
		}
		else {
			h.push_back(d[i]) ;
			dir[d[i].u].push_back({d[i].v , i + 1}) ;
			dir[d[i].v].push_back({d[i].u , i + 1}) ;
		}
	}
	
	e.init(n) ;
	
	dfs(1 , 0 , 1) ;
	
	int now = 0 ;
	int sz = h.size() ;
	
	for (auto z : g) {
		while (now < sz and z.num > h[now].num) {
			if (dep[h[now].u] > dep[h[now].v]) {
				swap(h[now].u , h[now].v) ;
			}
			if (!e.check(h[now].u , h[now].v)) {
				ans[h[now].num] = ++last ;
				e.merge(h[now].u , h[now].v) ;
			}
			now ++ ;
		}
		
		int l = LCA(z.u , z.v) ;
		GetAns(z.u , z.v , l) ;
		ans[z.num] = ++last ;
	}
	
	while (now < sz) {
		if (dep[h[now].u] > dep[h[now].v]) {
			swap(h[now].u , h[now].v) ;
		}
		if (!e.check(h[now].u , h[now].v)) {
			ans[h[now].num] = ++last ;
			e.merge(h[now].u , h[now].v) ;
		}
		now ++ ;
	}
	
	for (int i = 1 ; i <= m ; i ++) {
		cout << ans[i] ;
		if (i < m)	cout << " " ;
	}
	
	return 0 ;
}

```

---

### 题解 4：题解：AT_kupc2021_e PERMST

- 作者：AutumnQ（UID 1038710）
- 发布时间：2025-05-31 21:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/r5r2po7r

校内模拟赛考了，虽然挂惨了，但来写篇题解总结一下。

## 题意简述
给定一个图，并告诉你这个图上的最小生成树，输出字典序最小排列的权值。

## 前置芝士
最小生成树，并查集。

## 题解
虽然上一篇题解已经讲得很明白了，但是我们再说一遍。如下图，左边是该图的最小生成树，右边是原图。假设绿色边的输入顺序最早，为了符合题意，不应让绿色的边被选中最小生成树。那么根据 Kruscal 的思想，红色的边权应当都小于绿色边权，这样若再选绿色，就会构成环，不形成树。我们暂且叫它“抢环”思想。

![](https://cdn.luogu.com.cn/upload/image_hosting/azewb5e4.png)

接着，利用暴力的思想，枚举每一条这样的非最小生成树边，一层一层向上跳，直到两个点汇合。利用刚才说的“抢环”的思想，将路径上所有边给一个小边权。

但是，显然暴力是不能通过的，我们考虑优化。

利用并查集，每次上跳的过程中把儿子归到父亲并查集下，这样下一次上跳的时候就不用一层一层往上，直接利用前面点所处理好的并查集，可以搭顺风车一样迅速到达顶部。

## 时间复杂度
因为有并查集，所以时间复杂度是 $O(m \times  \alpha(m))$ 的。

## 代码
```cpp
int n,m;
int p[12100000];
void make_set(){
	for(int i=1;i<=m;i++)p[i]=i;
}
int find(int x){
	if(x!=p[x])p[x]=find(p[x]);
	return p[x];
}
void union1(int x,int y){
	x=find(x);
	y=find(y);
	if(x!=y)p[x]=y;
}

struct edge{
	int u,v,w;
	bool c;
}e[12100000];

struct Graph{
	int v;
	int id;
	Graph(int _v,int _id){
		v=_v,id=_id;
	}
};

vector<Graph> G[800800];

int fa[800800];
int dep[800800];
int Edge_id[800800];

void dfs(int u,int fath,int id){
	dep[u]=dep[fath]+1;
	//cout<<"dep"<<dep[u]<<' '<<dep[fath]<<endl;
	fa[u]=fath;
	Edge_id[u]=id;
	for(int i=0;i<G[u].size();i++){
		int v=G[u][i].v,nowid=G[u][i].id;
		if(v==fath)continue;
		dfs(v,u,nowid);
	}
}

vector<int> path;
signed main(){
//	free();
	n=read(),m=read();
	make_set();
	for(int i=1;i<=m;i++){
		int u=read(),v=read(),w=read();
		e[i].u=u,e[i].v=v,e[i].c=w;
	}
	for(int i=1;i<=m;i++){
		if(e[i].c)G[e[i].v].pb((Graph){e[i].u,i}),G[e[i].u].pb((Graph){e[i].v,i});
	}
	dfs(1,0,-1);
	int w_cnt=0;
	for(int i=1;i<=m;i++){
		int u=e[i].u,v=e[i].v;
		if(dep[u]<dep[v])swap(u,v);
		if(e[i].c){
			if(e[i].w)continue;
			e[i].w=++w_cnt;
			union1(u,v);
		}else{
			path.clear();
			while(find(u)!=find(v)){
				u=find(u),v=find(v);
				//cout<<find(u)<<' '<<find(v)<<' '<<dep[3]<<endl;
				if(dep[v]>dep[u])swap(u,v);
				path.pb(Edge_id[u]);
				union1(u,fa[u]);
			}
			sort(path.begin(),path.end());
			for(int ii=0;ii<path.size();ii++){
				int x=path[ii];
				e[x].w=++w_cnt;
			}
			e[i].w=++w_cnt;
		}
	}
	for(int i=1;i<=m;i++)cout<<e[i].w<<' ';
	return 0;
}
```

---

### 题解 5：PERMST

- 作者：Mier_Samuelle（UID 883170）
- 发布时间：2026-08-03 13:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8x8rck9g

[双倍经验](https://www.luogu.com.cn/problem/P13078)

既然要字典序最小，那编号越小的边权值就要越小。从 $1 \sim m$ 枚举图上的所有边：

- 若当前边是树边，直接将可用的最小权值赋给它；
- 若当前边是非树边，则该边连接的两节点在树上的路径上，不能有权值比该边还小的边，否则一定不是 MST。取出这条路径上所有未赋值的节点，按编号从小到大依次赋值，最后再给这条非树边赋值即可。

这样是 $O(nm)$ 的，瓶颈在第二种情况，重复遍历了许多已被赋值的边。考虑维护一个 DSU，每次将一个节点赋值之后，就将其与其父节点并入一个连通块，然后直接跳到该连通块的顶部。这样便可做到每个节点只遍历一次。

:::success[Code]{open}

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN = 5e5 + 10;
vector <pair<int, int>> adj[MAXN];
int ui[MAXN], vi[MAXN], ci[MAXN], dep[MAXN], idx[MAXN], val[MAXN], fa[MAXN], n, m;
void dfs(int u, int p){
	dep[u] = dep[p] + 1;
	fa[u] = p;
	for (auto [v, i] : adj[u]){
		if (v == p){
			continue;
		}
		idx[v] = i;
		dfs(v, u);
	}
	return;
}
struct DSU{
	int fa[MAXN];
	void init(int x){
		for (int i = 1; i <= x; i++){
			fa[i] = i;
		}
		return;
	}
	int find(int x){
		if (fa[x] == x){
			return x;
		}
		return fa[x] = find(fa[x]);
	}
	void modify(int x, int y){
		int a = find(x), b = find(y);
		fa[a] = b;
		return;
	}
}dsu;
signed main(){
//	freopen("series.in", "r", stdin);
//	freopen("series.out", "w", stdout);
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> m;
	for (int i = 1; i <= m; i++){
		cin >> ui[i] >> vi[i] >> ci[i];
		if (ci[i]){
			adj[ui[i]].push_back({vi[i], i});
			adj[vi[i]].push_back({ui[i], i});
		}
	}
	dfs(1, 0);
	dsu.init(n);
	int cnt = 0;
	for (int i = 1; i <= m; i++){
		int u = ui[i], v = vi[i], c = ci[i];
		if (val[i]){
			int x = (dep[u] > dep[v]) ? u : v;
			dsu.modify(x, fa[x]); 
			continue;
		}
		if (c){
			val[i] = ++cnt;
		}
		else{
			if (dep[u] < dep[v]){
				swap(u, v);
			}
			vector <int> ed;
			while (u != v){
				if (dep[u] < dep[v]){
					swap(u, v);
				}
				if (!val[idx[u]]){
					ed.push_back(idx[u]);
					dsu.modify(u, fa[u]);
				}
				u = dsu.find(fa[u]);
			}
			sort(ed.begin(), ed.end());
			for (int x : ed){
				val[x] = ++cnt;
			}
			val[i] = ++cnt;
		}
	}
	for (int i = 1; i <= m; i++){
		cout << val[i];
		if (i != m){
			cout << " ";
		}
	}
	cout << "\n";
	return 0;
}
```

:::

---

### 题解 6：题解：AT_kupc2021_e PERMST

- 作者：KidA（UID 542221）
- 发布时间：2026-08-16 11:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pbm9q5ab

提供一种树剖的实现。

乍一看这题似乎不可做，此时我们应当考虑**提炼模型**。

仔细观察，直觉告诉我们蓝边和红边之间存在约束关系。

具体的，对于一条蓝边，它不会成为最小生成树的树边且最小生成树唯一，当且仅当其两个端点路径上的红边边权严格小于其边权。

这似乎已经形成了一种约束条件，我们称这种关系为**覆盖**。有了约束，我们就能建图。若蓝边 $i$“覆盖”了红边 $j$，则考虑连一条由 $j$ 指向 $i$ 的边。

现在回到题目所求。题目希望我们找到一个赋权值的方法，使所有的“覆盖”都被满足，且字典序最小。

我们一个一个来解决：

- 为了满足所有的覆盖，我们显然可以让蓝边赋更大的权值。在蓝边赋上权值后，那些被这条蓝边“覆盖”的红边相当于失去了约束（因为更大的权值已经被蓝边抢走了），所以它们也可以参与竞争大的权值，以便给尚有约束的边提供更小的权值。

- 由于要求字典序最小，我们可以在相同条件下先给编号大的边分配。

根据上述思考，我们已经可以总结出分配权值的算法流程：

- 维护一个大根堆，保存候选边的编号。
- 倒序枚举权值，取出大根堆堆顶，将权值分配给它。
- 对于蓝边，将它端点路径上的红边约束全部去除。
- 寻找那些已经没有约束的红边，将其加入候选堆中。

这样直接做是 $O(M^2 \log M)$ 的（$N,M$ 同阶），无法通过，考虑数据结构优化之。

我们想起了我们一开始建立的图论模型，容易发现去除约束相当于图中红边的出度减一。而我们需要对一条路径上的所有红边都执行这一操作，不难想到使用重链剖分维护。

对于寻找候选红边，我们发现直接找是 $O(M)$ 的，可以利用线段树维护区间内红边出度的最小值，然后进行单点修改，但区间内最小值大于 $0$ 的就进行剪枝，每找到一条红边入堆下次就不再找它（这个可以设其最小值为正无穷来解决）。由于红边数量最多 $n-1$ 条，因此时间复杂度可以接受。

实现有一定难度，因此给出[代码](https://atcoder.jp/contests/kupc2021/submissions/78452299)。

综上所述，本题考查了对最小生成树的深层理解，对于**图论建模**、**数据结构优化**的能力有较高要求，是一道不可多得的好题。

---

### 题解 7：题解：AT_kupc2021_e PERMST

- 作者：CuteGirlGC（UID 681755）
- 发布时间：2026-08-17 14:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0vlejkui

感谢 [@apple365](/user/123216)。

## Solution

题目告诉我们红边组成了一颗树，所以我们在红边的基础上加蓝边这个角度考虑。下文中的树都是以所有红边锁构建成的树。

考虑什么情况下我们才会选择蓝边：一条蓝边 $x\rightarrow y$ 会使得树上 $x$ 到 $y$ 的路径上的所有边可能被替换。所以说树上 $x$ 到 $y$ 路径上的所有边的权值都应该小于这一条蓝边的权值。

所有的蓝边和没有被覆盖过的红边都是可以被赋予权值的，题目要求最小字典序，我们考虑使用大根堆，然后从大到小枚举权值，赋予在堆里面的编号最大的点这个权值。

现在考虑如何维护没有被覆盖过的红边，我们可以先边转点，然后考虑维护每个点被覆盖的次数。这个显然使用线段树加上树链剖分是好维护的。

然后我们现在需要找出来没有被覆盖过的红边。没有被覆盖过意味着覆盖次数为 $0$，于是我们又可以维护最小覆盖次数和对应的坐标。每次如果整棵树的最小覆盖次数为 $0$ 就可以直接找到最小坐标。

然后我们就需要在从大到小枚举权值的时候如果遇到蓝边就让这条蓝边覆盖的红边的覆盖次数减一。

每个点只会被删除一次，删除的复杂度是 $O(n\log n)$。树链剖分加上线段树是 $O(n\log^2 n)$。所以最后总复杂度是 $O(n\log^2 n)$。

具体一点的可以看看代码，自认为码风还是比较优良的。

## Code

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kMaxN = 2e5 + 1;

int n, m, tot, rk[kMaxN], dep[kMaxN], fr[kMaxN], top[kMaxN], siz[kMaxN], son[kMaxN],
    dfn[kMaxN], fa[kMaxN], du[kMaxN], ans[kMaxN];
vector<int> g[kMaxN], e[kMaxN];
struct S {
  int u, v, c;
} s[kMaxN];
struct N {
  int m, d, g;

  N(int m, int d, int g) : m(m), d(d), g(g) {}
  N() { m = d = g = 0; }

  friend N operator+(N a, N b) {
    return N(min(a.m, b.m), a.m < b.m ? a.d : b.d, 0);
  }
} t[kMaxN << 2];
priority_queue<int> q;

void dfs1(int x, int fa) {
  dep[x] = dep[fa] + 1;
  ::fa[x] = fa;
  siz[x] = 1;
  for (int i : g[x]) {
    if (i != fa) {
      dfs1(i, x);
      siz[x] += siz[i];
      if (siz[i] > siz[son[x]]) {
        son[x] = i;
      }
    }
  }
}

void dfs2(int x, int t) {
  dfn[x] = ++tot;
  top[x] = t;
  rk[tot] = x;
  if (son[x]) {
    dfs2(son[x], t);
  }
  for (int i : g[x]) {
    if (i != fa[x] && i != son[x]) {
      dfs2(i, i);
    }
  }
}

int lca(int x, int y) {
  for (; top[x] != top[y]; x = fa[top[x]]) {
    if (dep[top[x]] < dep[top[y]]) {
      swap(x, y);
    }
  }
  return dep[x] < dep[y] ? y : x;
}

void B(int x, int l, int r) {
  if (l == r) {
    t[x].d = rk[l];
    return;
  }
  int m = l + r >> 1;
  B(x << 1, l, m), B(x << 1 | 1, m + 1, r);
  t[x] = t[x << 1] + t[x << 1| 1];
}

void A(int x, int d) { t[x].m += d, t[x].g += d; }

void D(int x) {
  if (t[x].g) {
    A(x << 1, t[x].g);
    A(x << 1 | 1, t[x].g);
    t[x].g = 0;
  }
}

void M(int x, int l, int r, int a, int b, int d) {
  if (l > b || r < a) {
    return;
  }
  if (a <= l && r <= b) {
    return A(x, d);
  }
  D(x);
  int m = l + r >> 1;
  M(x << 1, l, m, a, b, d), M(x << 1 | 1, m + 1, r, a, b, d);
  t[x] = t[x << 1] + t[x << 1 | 1];
}

N Q(int x, int l, int r, int a, int b) {
  if (l > b || r < a) {
    return N(1e9, 0, 0);
  }
  if (a <= l && r <= b) {
    return t[x];
  }
  D(x);
  return Q(x << 1, l, m, a, b) + Q(x << 1 | 1, m + 1, r, a, b);
}

void modify(int x, int y, int d) {
  for (; top[x] != top[y]; x = fa[top[x]]) {
    if (dep[top[x]] < dep[top[y]]) {
      swap(x, y);
    }
    M(1, 1, n, dfn[top[x]], dfn[x], d);
  }
  if (dep[x] < dep[y]) {
    swap(x, y);
  }
  (x != y) && (M(1, 1, n, dfn[son[y]], dfn[x], d), 0);
}

void insert() {
  for (; t[1].m == 0; ) {
    int x = t[1].d;
    M(1, 1, n, dfn[x], dfn[x], 1e9);
    q.push(fr[x]);
  }
}

int main() {
  cin >> n >> m;
  for (int i = 1, u, v, c; i <= m; i++) {
    cin >> u >> v >> c, s[i] = {u, v, c};
    if (c) {
      g[u].push_back(v);
      g[v].push_back(u);
    }
  }
  dfs1(1, 0), dfs2(1, 1);
  B(1, 1, n);
  for (int i = 1; i <= m; i++) {
    if (s[i].c == 0) {
      modify(s[i].u, s[i].v, 1);
      q.push(i);
    } else {
      fr[dep[s[i].u] > dep[s[i].v] ? s[i].u : s[i].v] = i;
    }
  }
  for (int i = m; i >= 1; i--) {
    insert();
    int x = q.top();
    q.pop();
    ans[x] = i;
    if (!s[x].c) {
      modify(s[x].u, s[x].v, -1);
    }
  }
  for (int i = 1; i <= m; i++) {
    cout << ans[i] << " \n"[i == m];
  }
  return 0;
}
```

---

