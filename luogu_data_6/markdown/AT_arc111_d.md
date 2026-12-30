# AT_arc111_d [ARC111D] Orientation

- 难度：省选/NOI−（difficulty=6）
- 标签：强连通分量, 构造, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc111_d

## 题目描述

给定一个有 $N$ 个顶点、$M$ 条边的简单无向图。顶点编号为 $1,\cdots,N$。第 $i$ 条边连接顶点 $a_i$ 和 $b_i$。此外，还给定一个正整数序列 $c_1,c_2,\cdots,c_N$。

请将该无向图转换为满足下述条件的有向图。也就是说，对于每一条无向边 $(a_i, b_i)$，请删除该无向边，并选择只保留 $a_i \to b_i$ 或 $b_i \to a_i$ 其中之一作为有向边。

- 对于所有 $i=1,2,\cdots,N$，从顶点 $i$ 出发（可以多次使用有向边）能够到达的顶点数恰好为 $c_i$。其中，顶点 $i$ 本身也计入 $1$ 个。

保证输入数据一定存在满足条件的解。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $a_1$ $b_1$  
> $a_2$ $b_2$  
> $\vdots$  
> $a_M$ $b_M$  
> $c_1$ $c_2$ $\cdots$ $c_N$

## 输出格式

输出 $M$ 行。

第 $i$ 行，对于第 $i$ 条边，如果要将其定向为 $a_i \to b_i$，则输出 `->`；如果要将其定向为 $a_i \gets b_i$，则输出 `<-`。

如果有多组解，输出任意一组均可。

## 样例

### 样例输入 #1

```text
3 3
1 2
2 3
3 1
3 3 3
```

### 样例输出 #1

```text
->
->
->
```

### 样例输入 #2

```text
3 2
1 2
2 3
1 2 3
```

### 样例输出 #2

```text
<-
<-
```

### 样例输入 #3

```text
6 3
1 2
4 3
5 6
1 2 1 2 2 1
```

### 样例输出 #3

```text
<-
->
->
```

## 提示

### 限制条件

- $1 \leq N \leq 100$
- $0 \leq M \leq \frac{N(N-1)}{2}$
- $1 \leq a_i, b_i \leq N$
- 给定的图中不存在自环或重边
- $1 \leq c_i \leq N$
- **一定存在满足题意的解**

### 样例解释 1

对于长度为 $3$ 的环，无论从哪个顶点出发都可以到达所有顶点。

### 样例解释 3

图可能是非连通的。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc111_d [ARC111D] Orientation

- 作者：SkyWave（UID 234992）
- 发布时间：2025-11-14 16:38
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/9as9tnot

# 简要题意

给定一张 $n$ 个点 $m$ 条边的简单无向图与一个正整数序列 $c_1,c_2, \dots,c_n$。

目标是将每条无向边 $(u_i, v_i)$ 定向成 $u_i \to v_i$ 或 $v_i \to u_i$，得到一张有向图，使得对于每个点 $i$，从 $i$ 出发可达的点（包括 $i$ 自己）恰好有 $c_i$ 个，报告任意一种合法的定向方案。

- $1 \le n \le 100$，$0 \le m \le \frac{n(n-1)}{2}$
- $1 \le u_i, v_i \le n$
- $1 \le c_i \le n$
- 保证输入**一定存在至少一种合法定向**

---

设 $R(i)$ 为点 $i$ 可达的点集（包括 $i$ 自己），题目给出的 $c_i$ 即是对 $|R(i)|$ 的要求。


# 关键观察

## 假设有一条有向边 $u \to v$，一定有 $R(v) \subseteq R(u)$


证明：$\forall \ x \in R(v)$，都可以走 $u \to v \leadsto x$，所以一定有 $x \in R(u)$，符合 $R(v) \subseteq R(u)$ 的定义。

有了这个观察，可以立刻得到：

1. $|R(v)| \leq |R(u)|$，即 $c_v \leq c_u$ 是必要的。
2. 如果 $|R(v)| = |R(u)|$，即 $c_v = c_u$ 是必要的，又因为 $R(v) \subseteq R(u)$，只能是 $R(v) = R(u)$。


---

设有一条无向边 $\{u, v\}$：

## 若 $c_u < c_v$：$u \gets v$ 是必要的

反证，设 $u \to v$，根据 1.，要求 $c_v \leq c_u$，与 $c_u < c_v$ 矛盾，因此 $u \gets v$ 是必要的。

## 若 $c_u > c_v$：$u \to v$ 是必要的

证明同上。

## 若 $c_u = c_v$：强连通是必要的

假设是 $u \to v$，根据 2.，要求 $R(v) = R(u)$。由于一定有 $u \in R(u)$，因此 $u \in R(v)$，即 $u$ 与 $v$ 强连通。

假设 $u \gets v$ 会获得一样的结果。因此，只能得到 $u$ 与 $v$ 强连通是必要的。

# 着手解决

当问题似乎无法变得更简单时，或许可以试着开始着手解决了。

先总结一下目前拥有的观察：

- 对于 $c_u < c_v$，$u \gets v$ 是必要的

- 对于 $c_u > c_v$，$u \to v$ 是必要的

直接按必要性定向，这部分必要性自然满足。

- 对于 $c_{u_i} = c_{v_i}$，$u_i$ 与 $v_i$ 强连通是必要的

注意到强连通是有传递性的，即，若 $u$ 与 $v$ 强连通，$v$ 与 $w$ 强连通，则 $u$ 与 $w$ 强连通。

因此考虑构建一张子图，所有满足 $c_{u_i} = c_{v_i}$ 的 $(u_i, v_i)$ 为元素组成的集合为该子图的边集，每条边的两个顶点分别为元素组成的集合为该子图的点集。

还需满足的必要条件：为这张子图的每个极大连通子图（连通块）的每条边定向，使得每个极大连通子图都是强连通图。

## 为一张无向图的每条边定向，使得其强连通

小名鼎鼎的 [Robbins 定理](https://handwiki.org/wiki/Robbins%27_theorem)指出：存在方案的充要条件为：此图无桥（割边）。

> In graph theory, Robbins' theorem, named after Herbert Robbins (1939), states that the graphs that have strong orientations are exactly the 2-edge-connected graphs. That is, it is possible to choose a direction for each edge of an undirected graph G, turning it into a directed graph that has a path from every vertex to every other vertex, if and only if G is connected and has no bridge.

由于题目保证有解，且此为必要条件，因此一定存在方案，即子图的每个极大连通子图一定不存在桥。

而[定理](https://handwiki.org/wiki/Robbins%27_theorem)附上的构造，这是我们所关心的：

> A strong orientation of a given bridgeless undirected graph may be found in linear time by performing a depth-first search of the graph, orienting all edges in the depth-first search tree away from the tree root, and orienting all the remaining edges (which must necessarily connect an ancestor and a descendant in the depth-first search tree) from the descendant to the ancestor.

1. 任取此图的任意一棵 DFS 生成树

由于是无向图的 DFS 生成树，因此只存在树边与返祖边。

2. 将每条树边按父亲指向儿子定向

3. 将每条返祖边按后代指向祖先定向

流程结束，若此图无桥，此图一定强连通。

### 比具体的、严谨的证明更易懂的，本质的观察是：

由求桥时的 tarjan 算法：

图无桥 $\iff$ 对于图的 DFS 树上每个非根结点 $u$，都有 $\text{low}_u < \text{dfn}_u$

由求强连通分量时的 tarjan 算法：

对于图的 DFS 树上每个非根结点 $u$，都有 $\text{low}_u < \text{dfn}_u$ $\iff$ 没有任何一棵非根结点 $u$ 的子树单独形成一个强连通分量

又因为对于根 $r$ 一定有 $\text{low}_r = \text{dfn}_r$，因此此图只有一个强连通分量，即整张图，即此图强连通。

## 充分性呢？

有没有发现，目前为止都只研究了必要性，即在题目给定的信息下，有哪些条件是必须满足的，若不满足，一定与给定的信息矛盾。

但充分性该如何保证？即，还需要满足哪些条件，才能符合题目的信息？即满足 $\forall i \in \{1,2,\dots,n\}, \ |R(i)| = c_i$。


实际上，已经充分了。因为在满足这些必要条件的前提下，所有合法的定向，计算出的 $|R(i)|$ 序列始终唯一，而题目保证一定有解，因此必要也一定是充分的。

非严谨证明，大概的观察：

在必要条件的前提下，无论怎么定向：

- 根据**关键观察** 2.，同一强连通分量内的 $R(i)$ 始终相等
- 将每个强连通分量缩点之后的图称为新图，新图始终唯一

由此每个点的可达点集 $R(i)$ 序列始终唯一，因此 $|R(i)|$ 序列始终唯一，证毕。

至此，思路部分完结散花！

# 实现

## 伪代码

- 读入 $n, m$
- 读入 $(u_i, v_i)$
- 读入 $c_i$
- 对于每条边 $(u, v)$:
  - 如果 $c_u < c_v$，将此条边定向标记为 $u \gets v$
  - 如果 $c_u > c_v$，将此条边定向标记为 $u \to v$
  - 如果 $c_u = c_v$，将 $u, v$ 分别加入子图的点集，将 $(u, v)$ 加入子图的边集
- 对于子图的每个连通块
  - 任取该连通块的一棵 DFS 生成树
  - 将每条树边的定向标记为父亲指向儿子
  - 将每条返祖边的定向标记为后代指向祖先
- 报告每条边的定向

## 真代码，C++14 标准
```cpp
#include <iostream>
#include <vector>
#include <bitset>
using namespace std;

constexpr int N = 100 + 1, M = 100 * (100 - 1);

int u[M], v[M], c[N];
vector<pair<int, int>> adj[N];
bitset<N> vis;
bitset<M> way;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; ++i) {
        cin >> u[i] >> v[i];
    }
    for (int i = 1; i <= n; ++i) {
        cin >> c[i];
    }
    for (int i = 0; i < m; ++i) if (c[u[i]] == c[v[i]]) {
        adj[u[i]].emplace_back(v[i], i << 1);
        adj[v[i]].emplace_back(u[i], i << 1 | 1);
    }

    auto dfs = [](const auto &self, int u) -> void {
        vis[u] = true;
        for (const auto &i : adj[u]) {
            const int &v = i.first, &eid = i.second;
            if (way[eid ^ 1]) {
                continue;//防止一条无向返祖边被标记两次
            }
            way[eid] = true;
            if (!vis[v]) {
                self(self, v);
            }
        }
    };
    for (int i = 1; i <= n; ++i) if (!vis[i]) {
        dfs(dfs, i);
    }

    for (int i = 0; i < m; ++i) {
        if (c[u[i]] == c[v[i]]) {
            cout << (way[i << 1] ? "->\n" : "<-\n");
        } else {
            cout << (c[u[i]] < c[v[i]] ? "<-\n" : "->\n");
        }
    }
    return 0;
}
```

时空复杂度：$O(n + m)$。

# Extra：解决之后的思考

## 若不保证有解

若题目不保证一定有解，如何判断是否存在解？

在**着手解决**的**充分性呢？** 一节中，可以得知，在满足**着手解决**的所有必要条件后，对于所有合法的定向，$R(i)$ 序列始终唯一。

因此可以在定向完所有边后的图中，计算 $|R(i)|$ 序列，与 $c_i$ 序列对比即可。

朴素实现的时空复杂度为 $O(n + m + n(n + m))$。缩点后使用 bitset 加速 dag 上的可达性统计可以做到 $O(n + m + \frac{n(n + m)}{w})$ 的时间，$O(n^2 + m)$ 的空间，具体实现碍于篇幅不再赘述，洛谷有道[例题](https://www.luogu.com.cn/problem/P10480)。

## 一些启示

- 当从满足充分条件的角度不方便思考时，可以先想想满足必要条件，说不定满足足够多的必要条件后，条件就变充分了

- ~~可以从 ChatGPT 那里得知很多小名鼎鼎的定理~~

# 后记

- 感谢 ChatGPT-5.1 与 ChatGPT-5.1 Thinking 对本文严谨性的大力支持（未用其辅助生成本文文字）

由于更新一篇已经被洛谷全站推荐的文章需要重新审核，审核期间文章将被撤下全站推荐；因此若有一些小勘误或补充，会优先在[博客园同步发布的本文](https://www.cnblogs.com/SkyWave20100601/p/19223335)做出更新，视重要程度在洛谷后更新。欢迎在任意一个平台的本文评论区指出错误和学术讨论！感谢能看到这里的大家！

---

### 题解 2：arc111d || [ARC111D] Orientation

- 作者：AnllAn（UID 556545）
- 发布时间：2025-11-19 16:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ufr8vomt

板刷这么久，终于自己切了一道，看来我还是没那么菜。

## 思路
先考虑如果是树的情况，然后会发现只要连边的两个点它们的值是一定不能相等的，原因也很简单，因为它们做不到**互相可达**，所以只能其中一个到另一个。拓展一下，你发现相邻的点值相等当且仅当它们在同一个强连通分量里。反过来亦然，即同一个强连通分量里的值都相等。

剩下不等的点一定不在同一个强连通分量。那么很快就能想到，谁小谁就被指向。

至于强连通分量的构造，由于本题保证有解，所以一定能构造出来。这个也是很典的 trick（虽然想了一会才想起来），建立一棵 dfs 树，树上的边都向下，其余边向上即可。

## 代码
挺丑。
```cpp
#include<vector>
#include<iostream>
#define int long long
using namespace std;
const int N=105,M=N*N;
int n,m,A[N],fas[N],dep[N];
string anu[M];
vector<int> id[N],edges[N];
pair<int,int> ed[M];
int Findfa(int x){
	if(fas[x]!=x) fas[x]=Findfa(fas[x]);
	return fas[x];
}
void dfs(int x){
	for(int i=1;i<=m;i++){
		if(A[ed[i].first]!=A[ed[i].second]) continue;
		if((ed[i].first!=x&&ed[i].second!=x)) continue;
		if(anu[i]!="") continue;
		if(ed[i].first!=x){
			int y=ed[i].first;
			if(!dep[y]){
				anu[i]="<-";dep[y]=dep[x]+1;
				dfs(y);
			}
			else if(dep[y]) anu[i]="<-";
		}
		else{
			int y=ed[i].second;
			if(!dep[y]){
				anu[i]="->";dep[y]=dep[x]+1;
				dfs(y);
			}
			else if(dep[y]) anu[i]="->";
		}
	}
}
void work(int x){
	dep[x]=1;int st=1;
	dfs(x);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;int f,l;
	for(int i=1;i<=n;i++) fas[i]=i;
	for(int i=1;i<=m;i++)
		cin>>f>>l,ed[i]={f,l};
	for(int i=1;i<=n;i++) cin>>A[i],id[A[i]].push_back(i);
	for(int i=1;i<=m;i++){
		int x=ed[i].first,y=ed[i].second;
		if(A[x]!=A[y]) anu[i]=(A[x]<A[y]?"<-":"->");
		else{
			int fx=Findfa(x),fy=Findfa(y);
			if(fx!=fy) fas[fx]=fy;
		}
	}
	for(int i=1;i<=n;i++) if(i==Findfa(i)) work(i);
	for(int i=1;i<=m;i++) cout<<anu[i]<<"\n";
	return 0;
}
```

---

### 题解 3：题解：AT_arc111_d [ARC111D] Orientation

- 作者：Leaper_lyc（UID 623557）
- 发布时间：2024-09-10 11:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s7b1v2vz

对于边 $(u,v)$。

假如 $c_u>c_v$，那么边的方向肯定是 $u\to v$ 的，因为 $v$ 能到达的点 $u$ 也能到达，否则 $v$ 能到达的点就比 $u$ 能到达的点数多了。

$c_u<c_v$，同理。

接下来考虑 $c_u=c_v$ 的情况。由于大家都相等，那么结构一定是等价的，容易想到环的结构，这样就只要确定一条边的方向，其他环上边的方向是一样的。

代码很简单：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 110;
const int M = 1e5 + 10;
int n, m;
int a[N];
bool g[N][N], fl[M], vis[N];
vector <int> G[N];
struct edge { int x, y; } e[M];
void dfs(int u) {
	vis[u] = true;
	for (int v : G[u]) {
		if (g[v][u]) continue;
		g[u][v] = true;
		if (!vis[v]) dfs(v);
	}
}
signed main() {
	ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
	cin >> n >> m;
	for (int i = 1; i <= m; i++) cin >> e[i].x >> e[i].y;
	for (int i = 1; i <= n; i++) cin >> a[i];
	for (int i = 1, x, y; i <= m; i++) {
		x = e[i].x, y = e[i].y;
		fl[i] = (a[x] > a[y]);
		if (a[x] == a[y])
			G[x].push_back(y), G[y].push_back(x);
	}
	for (int i = 1; i <= n; i++)
		if (!vis[i]) dfs(i);
	for (int i = 1; i <= m; i++)
		if (a[e[i].x] == a[e[i].y])
			fl[i] = g[e[i].x][e[i].y];
	for (int i = 1; i <= m; i++)
		if (fl[i]) cout << "->\n";
		else cout << "<-\n";
}
```

---

### 题解 4：ARC111D Orientation

- 作者：MSqwq（UID 247269）
- 发布时间：2022-12-03 16:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1s243xn2

简单构造，挺有趣的  
感觉 $n$ 还可以更大一点


------------
题意：  
给定 $n$ 个点 $m$ 条边的无向图，现在要求给每条边定向，使得最后第 $i$ 个点能够到达的点数量为 $c_i$，最后输出定向方案。  


------------
题解：  
首先对于每条边 $(x,y)$ 考虑，如果$c_x < c_y$ 那么一定是大的连向小的，不然肯定不满足关系，即是 $y$ 连向 $x$。反之如果 $c_x > c_y$ 那么一定是一条 $x$ 连向 $y$ 的边。本题重要讨论 $c_x = c_y$ 的情况。  
不难发现，我们把不等的边全部可以定向，剩下的肯定是若干堆 $c$ 相等的点，因为保证有解，所以没堆的 $c$ 相同，不难想到构造环，环上的元素 $c$ 值都相等。那么如果有 $c_x = c_y$ 我们就将 $x$ 和 $y$ 连一条边，然后把环上的边定向即可。  
拓展想一下，如果要判无解（本题不用），其实即使如果一个环上的 $c$ 出现了矛盾，那么就无解了。  
细节（如果你 WA1）：注意一下在 $dfs$ 的时候，因为最开始存的是双向边，那么在我们定向一条边后，回溯的时候就不要再更改这条边状态了。  

代码如下：  
```
#include<cstdio>
#include<cstring>
#include<cstdlib>
#include<algorithm>
#include<iostream>
#include<vector>
#include<set>
#include<string>
#include<map>
#include<queue>
#include<stack>
#include<cmath>
#include<functional>
#define ll long long
using namespace std;
const int mod=1e9+7;
const int INF=0x3f3f3f3f;

inline int read()
{
	int x=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9'){x=(x<<3)+(x<<1)+c-'0',c=getchar();}
	return x*f;
}
const int N=110,M=1e5+10;
struct qwq{
	int x,y;
	int ans;
}e[M];
int g[N][N];
vector<int>v[N];
int a[N],vis[N];

void dfs(int x)
{
	vis[x]=1;
	for(auto to:v[x])
	{
		if(g[to][x])continue;
		g[x][to]=1;
		if(!vis[to])dfs(to);
	}
}

int main()
{
	int n=read(),m=read();
	for(int i=1;i<=m;i++)e[i].x=read(),e[i].y=read();
	for(int i=1;i<=n;i++)a[i]=read();
	
	for(int i=1;i<=m;i++)
	{
		if(a[e[i].x]<a[e[i].y])e[i].ans=0;
		if(a[e[i].x]>a[e[i].y])e[i].ans=1;
		if(a[e[i].x]==a[e[i].y])v[e[i].x].push_back(e[i].y),v[e[i].y].push_back(e[i].x);
	}
	
	for(int i=1;i<=n;i++)
		if(!vis[i])dfs(i);
	
	for(int i=1;i<=m;i++)
	{
		if(a[e[i].x]==a[e[i].y])
		{
			if(g[e[i].x][e[i].y])e[i].ans=1;
			else e[i].ans=0;
		}
	}
	
	for(int i=1;i<=m;i++)
	{
		if(e[i].ans)cout<<"->"<<endl;
		else cout<<"<-"<<endl;
	}
    return 0;
}
```

---

### 题解 5：题解：AT_arc111_d [ARC111D] Orientation

- 作者：zhengpie（UID 677078）
- 发布时间：2026-02-19 22:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/midhr3i7

构造题。

### 思路

考虑一条边 $(x,y)$，比较这两个点的点权，如果 $c_x \ne c_y$ 的话，那么边**一定是从点权较大的指向点权较小**的。

::::success[上述命题的证明]
反证法，如果有一条边是从点权较小的点指向点权较大的点，那么点权较大的点能到达的所有点点权较小的点也一定能到达，根据数组 $c$ 的定义，此时原本点权“小”的点的实际点权大于原本点权“大”的点的实际点权，矛盾！因此有向边一定是从点权较大的指向点权较小的。
::::

那么我们就只要考虑 $c_x = c_y$ 的情形。不妨建一个新图，只留下满足 $c_x = c_y$ 的边，发现建出来的图一定是由若干个环组成的（否则就矛盾了），那么只要每个节点都指向它的后继节点就可以了。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
int n,m,c[105],vis[114514],ring[105][105];
vector<int> g[105];
struct edge
{
	int u,v,sign;
}e[114514];
void dfs(int root)
{
	vis[root] = 1;
	for(auto to : g[root])
	{
		if(ring[to][root]) continue;//注意不要重复修改 
		ring[root][to] = 1;
		if(!vis[to]) dfs(to);
	}
	return;
}
signed main()
{
	ioimprove();
	cin>>n>>m;
	for(int i = 1;i <= m;i++) cin>>e[i].u>>e[i].v; 
	for(int i = 1;i <= n;i++) cin>>c[i];
	for(int i = 1;i <= m;i++)
	{
		if(c[e[i].u] > c[e[i].v]) e[i].sign = 1;
		else if(c[e[i].u] < c[e[i].v]) e[i].sign = -1;
		else g[e[i].u].push_back(e[i].v),g[e[i].v].push_back(e[i].u);
	}
	for(int i = 1;i <= n;i++)
		if(!vis[i]) dfs(i);
	for(int i = 1;i <= m;i++)
	{
		if(e[i].sign == 1) cout<<"->\n";
		else if(e[i].sign == -1) cout<<"<-\n";
		else cout<<((ring[e[i].u][e[i].v] == 1) ? "->\n" : "<-\n");
	}
	
	return 0;
}
```

---

### 题解 6：题解：AT_arc111_d [ARC111D] Orientation

- 作者：TLEWA（UID 515129）
- 发布时间：2024-08-23 18:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9gugp56x

萌萌可爱构造题。

考虑给边定向对 $c_i$ 造成的影响。显然如果钦定一条有向边 $u \to v$，有 $c_u \ge c_v$。则对于任意 $c_u \ne c_v$，他们之间的直接连边方向一定确定。

接下来考虑 $c_u = c_v$ 的情况，显然 $u,v$ 可以到达的点集相同，则 $u,v$ 在一个强联通分量内，由于题目保证有解，所以我们通过一遍 dfs 确定边的方向即可。

## AC 代码


```cpp
#include<bits/stdc++.h>

using namespace std;

/*
考虑如何决策每一条边

首先考虑点权不等的情况

肯定是高点权联向低点权

然后点权相等的情况呢？

若他们之间有连边，则他们肯定在一个联通块内
dfs 即可
*/

const int N=10005;

int n,m;

struct Node {int v,Id,p;};
vector<Node> vec[N];
int id[N],val[N]; // -1 表示 <-，1 表示 -> 

bool vis[N];
void dfs(int u) {
	vis[u]=1;
	for(auto& [v,Id,p]:vec[u]) {
		if(id[Id] || val[v]>val[u]) continue;
		id[Id]=p;
		if(!vis[v]) dfs(v);
	}
}

int main() {
	cin >> n >> m;
	
	int u,v;
	for(int i=1;i<=m;++i) {
		cin >> u >> v;
		vec[u].push_back({v,i,1});
		vec[v].push_back({u,i,-1});
	}
	for(int i=1;i<=n;++i) cin >> val[i];
	
	for(int i=1;i<=n;++i) if(!vis[i]) dfs(i);
	
	for(int i=1;i<=m;++i) {
		if(id[i]==-1) cout << "<-";
		else cout << "->";
		cout << endl;
	}
	
	return 0;
}

```

时间复杂度 $O(n)$

---

### 题解 7：AT_arc111_d [ARC111D] Orientation

- 作者：Beihai_Jiang（UID 359354）
- 发布时间：2025-11-12 18:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9ogbvtwl

# AT_arc111_d [ARC111D] Orientation

[D - Orientation](https://atcoder.jp/contests/arc111/tasks/arc111_d?lang=en)

## Description

给定一个 $n$ 个点、$m$ 条边的无向图和一个正整数序列 $c_i$。要求为无向图中每条边确定方向，使得点 $i$ 能到达的点的个数为 $c_i$。

## Solution

首先，对于一条有向边 $u \to v$，一定有 $c_u\ge c_v$。所以对于一条无向边 $(u,v)$，如果 $c_u \neq c_v$，就可以确定它的方向。

然后考虑 $c_u=c_v$ 的情况。关注所有 $c_u=i$ 的点 $u$。因为题目保证一定有解，所以连通的 $u$ 一定在同一个强连通分量里。通过对每个连通块 dfs 来确定方向。

当前 dfs 到的点为 $u$，对于满足 $c_u=c_v$ 且 $(u,v)$ 没有确定方向的邻点 $v$，将无向边确定为 $u \to v$。如果 $v$ 没有 dfs 过，就对 $v$ 进行 dfs。题目保证有解，所以这样做完后就可以得到一个强连通分量。 
:::::info[code]

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=105;
int n,m;
vector<pair<int,int>> e[N];
vector<int> buc[N];
bool vis[N];
int c[N],ans[N*N<<1];
struct Edge{
	int u,v;
}edge[N*N<<1];
void dfs(int u){
	for(auto p : e[u]){
		int v=p.first,id=p.second;
		if(c[u]==c[v] && ans[id]==-1){
			if(u<v) ans[id]=0;
			else ans[id]=1;
			if(!vis[v]){
				vis[v]=1;
				dfs(v);
			}
		}
	}
}
void solve(){
	for(int i=1;i<=n;i++){
		for(int u : buc[i])
			if(!vis[u]){
				vis[u]=1;
				dfs(u);
			}
	}
	for(int i=1;i<=m;i++){
		if(ans[i]!=-1) continue;
		int u=edge[i].u,v=edge[i].v;
		if(u>v) swap(u,v);
		if(c[u]>c[v]) ans[i]=0;
		else ans[i]=1;
	}
	for(int i=1;i<=m;i++){
		if(ans[i]==0){
			if(edge[i].u<edge[i].v)
				cout<<"->\n";
			else
				cout<<"<-\n";
		}
		else{
			if(edge[i].u<edge[i].v)
				cout<<"<-\n";
			else
				cout<<"->\n";
		}
	}
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		edge[i]={u,v};
		e[u].push_back({v,i});
		e[v].push_back({u,i});
	}
	for(int i=1;i<=n;i++){
		cin>>c[i];
		buc[c[i]].push_back(i);
	}
	fill(ans,ans+m+1,-1);
	solve();
	return 0;
}
```
:::::

---

### 题解 8：[AT_arc111_d] [ARC111D] Orientation 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2025-11-10 21:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y9qqv73c

小清新思维题！

题目加粗了**有解**条件，这是一个关键信息。

注意到有向图形如若干个 SCC 缩点成一个 DAG，显然 SCC 内 $c_i$ 相等，而拓扑序下最大（即没有出度）的 SCC，其 $c$ 值必然是最小的，于是从小到大枚举 $c$，对这些 $c$ 相等的点所在的 SCC，内部可以通过一遍 dfs 直接确定边的定向，对这些 SCC 向外连的还没有确定的边，直接连向这个 SCC 自身（保证拓扑序最大），不断模拟即可。

复杂度差不多是 $\mathcal{O}(n(n+m))$ 的。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define mp make_pair
using namespace std;
typedef long long ll;
const ll maxn=107,ee=1e18,p=1e9+7;
struct Edge{ll v,id;};
ll n,m,c[maxn],ans[maxn*maxn],vis[maxn],col[maxn];
vector<Edge> edge[maxn];
vector<ll> vec;
void dfs(ll u){
	if(vis[u]) return;
	ll v,id,tid;
	vis[u]=1;
	for(auto x:edge[u]){
		v=x.v,id=x.id,tid=abs(id);
		if(!ans[tid]){
			if(col[v]){
				if(id>0) ans[tid]=1;
				else ans[tid]=-1;
				dfs(v);
			}else if(id>0) ans[tid]=-1;
			else ans[tid]=1;
		}
	}
}
int main(void){
	//freopen("data.in","r",stdin);
	//freopen("data.out","w",stdout);
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>m;
	for(ll i=1,u,v;i<=m;i++){
		cin>>u>>v;
		edge[u].pb(Edge{v,i}),edge[v].pb(Edge{u,-i});
	}
	for(ll i=1;i<=n;i++) cin>>c[i];
	for(ll t=1;t<=n;t++){
		for(ll i=1;i<=n;i++) vis[i]=col[i]=0;
		for(ll i=1;i<=n;i++)if(c[i]==t) vec.pb(i),col[i]=1;
		for(auto x:vec)if(!vis[x]) dfs(x);
	}
	for(ll i=1;i<=m;i++){
		if(ans[i]>0) cout<<"->\n";
		else cout<<"<-\n";
	}
	return 0;
}
```
::::

---

### 题解 9：arc111D

- 作者：Liyunze123（UID 816821）
- 发布时间：2025-04-26 13:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lhz5gqs8

考虑 $c_{a_i}$ 和 $c_{b_i}$ 的大小。

如果小于，一定是从 $b_i$ 连到 $a_i$。证明很简单，反证，若不然，$b_i$ 能到达的点 $a_i$ 都能到达。与小于矛盾。大于同理。

对于等于的情况，将这些边连出来，显然有同一连通块内 $c_i$ 相等。对于不在环上的边，如果从 $a_i$ 连到 $b_i$，所有 $b_i$ 能到达的点，$a_i$ 都能到达；而 $b_i$ 不能到达 $a_i$，同理如果从 $b_i$ 连到 $a_i$，所有 $b_i$ 能到达的点，$a_i$ 都能到达；而 $b_i$ 不能到达 $a_i$，与同一连通块内 $c_i$ 相等矛盾。所以，新图只有环。对于环上的边，保持方向一致即可。

上代码：
```
#include<bits/stdc++.h>
using namespace std;
int n,m,a[10010],b[10010],c[110],e[20010],ne[20010],ans[10010],st[110],h[110],v[110][110],idx;
void add(int a,int b){e[++idx]=b,ne[idx]=h[a],h[a]=idx;}
void dfs(int i){
	if(st[i])return;
	st[i]=1;
	for(int w=h[i];w;w=ne[w])if(!v[e[w]][i])v[i][e[w]]=1,dfs(e[w]);
}
int main(){
	scanf("%d%d",&n,&m);
	for(int w=1;w<=m;w++)scanf("%d%d",&a[w],&b[w]);
	for(int w=1;w<=n;w++)scanf("%d",&c[w]);
	for(int w=1;w<=m;w++)if(c[a[w]]<c[b[w]])ans[w]=0;else if(c[a[w]]>c[b[w]])ans[w]=1;else add(a[w],b[w]),add(b[w],a[w]);
	for(int w=1;w<=n;w++)if(!st[w])dfs(w);
	for(int w=1;w<=m;w++){
		if(c[a[w]]==c[b[w]])ans[w]=v[a[w]][b[w]];
		if(ans[w])printf("->\n");
		else printf("<-\n");
	}
	return 0;
}
```

---

### 题解 10：题解：AT_arc111_d Orientation

- 作者：Filberte（UID 324412）
- 发布时间：2024-10-16 16:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pzcnjizk

枚举每条边 $(u,v)$，对于 $a_u \not= a_v$ 的边，肯定是从大的往小的那边连边。因此只需要给 $a_u = a_v$ 的边定向，这说明 $u,v$ 在同一个强连通分量内。问题转化为给定一个无向图，给边定向，使得任意相邻的两点在同一个强连通分量内。对于每一个连通块考虑，构造其 dfs 树，任意钦定根，树边向叶节点方向连，非树边向根节点方向连即为方案。

补充一下如果不保证有解如何解决。需要判断原图中任意一个连通块能否通过定向变成强连通分量，这个的充要条件是原来的无向图没有桥。但其实你按本题构造，判断其是不是强连通分量即可。因为若原图无桥，则每条树边肯定对应至少 $1$ 条返祖边，肯定是一个强连通分量。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int M = 5050, N = 105;
int n, m, a[N];
pair<int, int> e[M];
vector<int> g[N];
bool vis[N];
bool con[N][N];
void dfs(int u){
    vis[u] = 1;
    for(int v : g[u]){
        if(con[v][u]) continue;
        con[u][v] = 1;
        if(!vis[v]) dfs(v);
    }
}
int main(){
    cin >> n >> m;
    for(int i = 1;i <= m;i++) cin >> e[i].first >> e[i].second;
    for(int i = 1;i <= n;i++) cin >> a[i];
    for(int i = 1;i <= m;i++){
        int u = e[i].first, v = e[i].second;
        if(a[u] == a[v]){
            g[u].push_back(v);
            g[v].push_back(u);
        }
    }
    for(int i = 1;i <= n;i++) if(!vis[i]) dfs(i);
    for(int i = 1;i <= m;i++){
        int u = e[i].first, v = e[i].second;
        if(a[u] > a[v]) cout << "->" << endl;
        else if(a[u] < a[v]) cout << "<-" << endl;
        else if(con[u][v]) cout << "->" << endl;
        else cout << "<-" << endl;
    }
    return 0;
}
```

---

### 题解 11：题解：AT_arc111_d [ARC111D] Orientation

- 作者：cyq32ent（UID 435347）
- 发布时间：2024-09-01 16:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3kvih1hm

考虑一条从 $u$ 连向 $v$ 的边。那么如果从 $v$ 可以到达 $w$，那么从 $u$ 也能通过 $u \rightarrow v \rightarrow w$ 的路径到达 $w$。所以 $c_u\geq c_v$。

考虑上述命题的逆命题。当 $c_u>c_v$，显然 $u$ 要连向 $v$；但是当 $c_u=c_v$，那么就不一定。进一步地，$u$ 和 $v$ 必定相互连通。

`dfs` 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
vector<pair<int,int>>G[111];//v id
int n,m,t,c[111],vis[111],d[5555];
map<pair<int,int>,int>M;
void dfs(int u){
	vis[u]=1;
	for(auto v:G[u])
		if((c[v.first]<=c[u])&&!d[v.second]){
			d[v.second]=M[make_pair(u,v.first)];
			if(!vis[v.first])dfs(v.first);
		}
}
signed main(){
	cin>>n>>m;t=m;
	for(int u,v;m--;){
		cin>>u>>v;
		G[u].push_back({v,m});
		G[v].push_back({u,m});
		M[make_pair(u,v)]=1;
		M[make_pair(v,u)]=-1;
	}for(int i=1;i<=n;i++)cin>>c[i];
	for(int i=1;i<=n;i++)if(!vis[i])dfs(i);
	for(int i=t;~(--i);)cout<<((~d[i])?"->\n":"<-\n");
	return 0;
}
```

---

### 题解 12：题解：AT_arc111_d [ARC111D] Orientation

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2024-09-06 13:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8h0wvrdz

显然对于两个相邻的点 $u,v$ 假若 $c_u \not = c_v$，那么 $c$ 大的连向小的 $c$ 即可，因为假若存在一条 $u \to v$ 则 $c_u > c_v$。

否则我们考虑为什么 $c$ 会相等，显然一个强联通分量内所有点 $c$ 相等，而假若不同强联通分量之间有边相连则两个强联通分量内的点的 $c$ 不同，所以我们找出无向图上所有 $c_i$ 相等的极大连通块，将其定向为强联通分量即可。

连通块定向为强联通分量考虑建立 dfs 生成树后，树边向下，返祖边向上，由于不存在割边（保证有解，即存在合法定向）所以一个点重复向下走，跳返祖边的操作一定会回到根，即到任意点均可达。


```cpp
#include<bits/stdc++.h>
using namespace std;
//#define int long long
//#define lowbit(x) (x&(-x))
//#define bp push_back
//#define sz size
//#define cl clear
const int maxn = 1e5+114;
vector<int> E[maxn];
int n,m,U[maxn],V[maxn];
int c[maxn];
map<int,int> id[maxn];
int vis[maxn];
void dfs(int u){
	vis[u]=1;
	for(int v:E[u]){
		if(vis[v]==0){
			id[u][v]=1;
			id[v][u]=0;
			dfs(v);
			//u \to v
		}else{
			id[u][v]=0;
			id[v][u]=1;
		}
	}
}
void work(int C){
	for(int i=1;i<=m;i++){
		if(c[U[i]]==C&&c[V[i]]==C){
			E[U[i]].push_back(V[i]);
			E[V[i]].push_back(U[i]); 
		}
	}
	for(int i=1;i<=n;i++){
		if(c[i]==C&&vis[i]==0){
			dfs(i);
		} 
	}
}
int main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++) cin>>U[i]>>V[i];
	for(int i=1;i<=n;i++) cin>>c[i];
	for(int i=1;i<=n;i++) work(i);
	for(int i=1;i<=m;i++){
		cout<<(c[U[i]]==c[V[i]]?(id[U[i]][V[i]]==1?"->":"<-"):(c[U[i]]>c[V[i]]?"->":"<-"))<<'\n';
	}
	return 0;
}
```

---

