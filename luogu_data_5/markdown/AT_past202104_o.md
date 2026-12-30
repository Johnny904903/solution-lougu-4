# AT_past202104_o 最短距離クエリ

- 难度：提高+/省选−（difficulty=5）
- 标签：最短路, 生成树, 最近公共祖先 LCA
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_past202104_o

## 题目描述

给定一个有 $N$ 个顶点、$M$ 条边的简单连通无向图。这里 $M \leq N + 10$。  
顶点编号为 $1, 2, \dots, N$，边编号为 $1, 2, \dots, M$，第 $i$ 条边连接顶点 $a_i$ 和顶点 $b_i$。所有边的长度均为 $1$。

请依次处理 $Q$ 个查询。第 $i$ 个查询如下：

- 给定整数 $u_i, v_i$，输出顶点 $u_i$ 和顶点 $v_i$ 之间的最短距离。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $M$  
> $a_1$ $b_1$  
> $a_2$ $b_2$  
> $\vdots$  
> $a_M$ $b_M$  
> $Q$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_Q$ $v_Q$

## 输出格式

请按照题目要求，输出 $Q$ 个整数，每个整数占一行。

## 样例

### 样例输入 #1

```text
7 6
1 2
2 3
3 4
4 5
5 6
6 7
3
4 6
1 5
1 2
```

### 样例输出 #1

```text
2
4
1
```

### 样例输入 #2

```text
8 8
1 6
6 7
2 5
2 3
1 8
1 5
5 6
4 8
8
4 6
1 3
1 4
4 7
5 6
6 7
1 8
3 7
```

### 样例输出 #2

```text
3
3
2
4
1
1
1
4
```

### 样例输入 #3

```text
11 12
6 10
9 10
8 11
3 5
1 8
7 9
2 6
3 6
4 7
3 10
1 7
1 2
6
7 10
3 8
4 7
5 9
4 5
5 10
```

### 样例输出 #3

```text
2
4
1
3
5
2
```

## 提示

### 注意

本题在 2021 年 4 月 24 日 18:00（日本标准时间）之前禁止讨论。如有讨论，可能会被要求赔偿。考试结束后可以公开总分和认证等级，但请不要透露解答了哪些题目等信息。

### 数据范围

- 所有输入均为整数。
- $2 \leq N \leq 10^5$
- $N - 1 \leq M \leq N + 10$
- $1 \leq a_i < b_i \leq N$
- 若 $i \neq j$，则 $(a_i, b_i) \neq (a_j, b_j)$
- 给定的图是连通的。
- $1 \leq Q \leq 10^4$
- $1 \leq u_i < v_i \leq N$

### 样例解释 1

给定的图如下所示。  
![](https://img.atcoder.jp/ghi/9d1abed40060dab44f6617d1fba55c24.png)  
因此，
- 顶点 $4$ 和顶点 $6$ 之间的最短距离为 $2$；
- 顶点 $1$ 和顶点 $5$ 之间的最短距离为 $4$；
- 顶点 $1$ 和顶点 $2$ 之间的最短距离为 $1$。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：[6th PAST O] Shortest Distance Query 题解

- 作者：Shiina_Mahiru（UID 897035）
- 发布时间：2022-12-02 11:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dqwo6v8j

本题同步收录在 [Atcoder 题目补全计划](https://www.luogu.com.cn/training/256520) 中，欢迎支持。

### 题目分析：

显然要从 $m \le n+10$ 这个性质下手，我们将原图的边划分为两部分，一部分在原图的一颗生成树上，另一部分就是非树边。原图两点之间的最短路可以分类讨论成不经过非树边和经过非树边。

对于原图的生成树来说，任意两点之间的最短路径只有一条，可以 `dep[u]+dep[v]-2*dep[lca(u,v)]` 这样 $O(\log n)$ 的快速求出；对于非树边，边数不会超过 $11$ 条，边连接的点的个数不会超过 $22$ 个，我们可以对每个被非树边连接的点 $O(n)$ 的 bfs 预处理，表示经过这个点，两点间的最短距离是多少，可以 $O(1)$ 的查询，表示出来就是 `d[i][u]+d[i][v]`。

答案就是对上述所有讨论取 $\min$。

时间复杂度：$O(n(m-n+1)+ q \log n)$。

说一个不是很重要但是很坑的东西，三目运算符问号后面两个操作的返回值类型要求相同，`emplace_back` 等操作没有返回值，如果前后两个操作的返回类型不同，本地编译是没有问题的，但交上去会 CE，可以额外加个 `void()` 保证前后相同。

### Code.

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+50;
vector<int> G[N],kl; bitset<N> st;
int n,m,h[N],ne[N<<1],e[N<<1],top[N],sz[N],son[N],fa[N],dep[N],idx,d[30][N],f[N],Q,mn;
int find(int x) {if(f[x] != x) f[x]=find(f[x]); return f[x];}
void add(int u,int v) {ne[++idx]=h[u],e[idx]=v,h[u]=idx;}
void dfs(int u,int father,int depth)
{
	dep[u]=depth; fa[u]=father; sz[u]=1;
	for(int i=h[u];~i;i=ne[i])
	{
		int j=e[i]; if(j == father) continue ;
		dfs(j,u,depth+1); sz[u]+=sz[j];
		if(sz[son[u]] < sz[j]) son[u]=j;
	}
}
void dfs2(int u,int t)
{
	top[u]=t; if(! son[u]) return ; dfs2(son[u],t);
	for(int i=h[u];~i;i=ne[i])
	{
		int j=e[i]; if(j == fa[u] || j == son[u]) continue ;
		dfs2(j,j);
	}
}
int lca(int u,int v)
{
	while(top[u] != top[v])
	{
		if(dep[top[u]] < dep[top[v]]) swap(u,v);
		u=fa[top[u]];
	}
	return dep[u] < dep[v] ? u : v;
}
inline void bfs(int id)
{
	st.reset(); queue<int> q; q.emplace(kl[id]);
	while(! q.empty())
	{
		int u=q.front(); q.pop(); if(st[u]) continue ; st[u]=1;
		for(int j : G[u])
			if(! d[id][j] && j != kl[id]) d[id][j]=d[id][u]+1,q.emplace(j);
	}
}
int main()
{
	memset(h,-1,sizeof h); scanf("%d%d",&n,&m); iota(f+1,f+1+n,1);
	for(int i=1,u,v;i<=m;i++) 
	{
		scanf("%d%d",&u,&v); G[u].emplace_back(v); G[v].emplace_back(u);
		int pu=find(u),pv=find(v);
		(pu != pv) ? (f[pu]=pv,add(u,v),add(v,u)) : (kl.emplace_back(u),kl.emplace_back(v),void());
	}
	dfs(1,0,1); dfs2(1,1);
	for(int i=0;i<(int)kl.size();i++) bfs(i);
	scanf("%d",&Q);
	while(Q -- )
	{
		int u,v; scanf("%d%d",&u,&v); mn=dep[u]+dep[v]-2*dep[lca(u,v)];
		for(int i=0;i<(int)kl.size();i++) mn=min(mn,d[i][u]+d[i][v]);
		printf("%d\n",mn);
	}
	return 0;
}
```

---

### 题解 2：题解：AT_past202104_o 最短距離クエリ

- 作者：Crzy（UID 1657448）
- 发布时间：2025-11-07 16:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fsgtzsah

纯简单题。先把一个生成树搞出来，显然答案只有两种。

- 两个点只在生成树上走。
- 两个点经过了若干条非树边。

第一种是树上距离。第二种可以考虑在非树边的端点集合 $S$ 处考虑，根据题意 $|S|\le 22$，于是 $S$ 中所有点作为源点跑 bfs。对于询问 $(x,y)$，第二种答案就是 $\min\limits_{t\in S}dis(x,t)+dis(y,t)$。

复杂度即为 $O(n|S|+q|S|)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

const int N = 1e5 + 15;
int n, m, q, fa[N], dep[N], f[N][20], tot, o[N], dis[25][N]; vector <int> t[N], g[N], p;
int find(int x) { return fa[x] == x ? x : fa[x] = find(fa[x]); }
bool merge(int x, int y) { return (x = find(x)) != (y = find(y)) ? (fa[x] = y, true) : false; }
void dfs0(int u, int fa) {
    dep[u] = dep[f[u][0] = fa] + 1;
    for (int i = 1; i <= 19; i++) f[u][i] = f[f[u][i - 1]][i - 1];
    for (int v : t[u]) if (v != fa) dfs0(v, u);
}
int lca(int x, int y) {
    if (dep[x] < dep[y]) swap(x, y);
    while (dep[x] > dep[y]) x = f[x][__lg(dep[x] - dep[y])];
    if (x == y) return x;
    for (int i = 19; i >= 0; i--) if (f[x][i] != f[y][i]) x = f[x][i], y = f[y][i];
    return f[x][0];
}
void bfs(int s) {
    queue <int> q; q.push(s); auto &d = dis[o[s]]; memset(d, 0x3f, sizeof d); d[s] = 0;
    while (!q.empty()) { int u = q.front(); q.pop(); for (int v : g[u]) if (d[v] > d[u] + 1) d[v] = d[u] + 1, q.push(v); }
}

signed main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) fa[i] = i;
    for (int i = 1, u, v; i <= m; i++) {
        cin >> u >> v; g[u].push_back(v); g[v].push_back(u);
        if (!merge(u, v)) {
            if (!o[u]) o[u] = ++tot, p.push_back(u);
            if (!o[v]) o[v] = ++tot, p.push_back(v);
        } else t[u].push_back(v), t[v].push_back(u);
    } dfs0(1, 0); for (int x : p) bfs(x);
    cin >> q; for (int x, y; q--; ) {
        cin >> x >> y; int ans = dep[x] + dep[y] - 2 * dep[lca(x, y)];
        for (int t : p) ans = min(ans, dis[o[t]][x] + dis[o[t]][y]);
        cout << ans << '\n';
    }
    return 0;
}
```

---

