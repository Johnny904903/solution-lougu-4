# AT_agc064_b [AGC064B] Red and Blue Spanning Tree

- 难度：提高+/省选−（difficulty=5）
- 标签：生成树, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc064_b

## 题目描述

有一个包含 $N$ 个顶点、$M$ 条边的连通无向图 $G$。对于 $i=1,2,\ldots,M$，第 $i$ 条边连接顶点 $a_i$ 和 $b_i$，如果 $c_i=$ `R`，则该边为红色；如果 $c_i=$ `B`，则该边为蓝色。

请判断是否存在满足以下条件的 $G$ 的一棵生成树。如果存在，请给出其中一棵。

- 对于所有 $i=1,2,\ldots,N$，
  - 如果 $s_i=$ `R`，则顶点 $i$ 至少有一条红色的边作为端点。
  - 如果 $s_i=$ `B`，则顶点 $i$ 至少有一条蓝色的边作为端点。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $M$  
> $a_1$ $b_1$ $c_1$  
> $\vdots$  
> $a_M$ $b_M$ $c_M$  
> $s_1\ s_2\ \ldots\ s_N$

## 输出格式

如果不存在满足条件的 $G$ 的生成树，输出 `No`。

```
No
```

如果存在，输出如下格式：

> Yes $t_1$ $t_2$ $\ldots$ $t_{N-1}$

其中 $t_i$ 表示生成树中第 $i$ 条边在 $G$ 中的编号。  
如果存在多种满足条件的生成树，输出其中任意一种均可。

## 样例

### 样例输入 #1

```text
3 3
1 2 R
1 3 B
2 3 B
RRB
```

### 样例输出 #1

```text
Yes
2 1
```

### 样例输入 #2

```text
3 4
1 2 R
1 2 B
1 3 B
2 3 B
RRR
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
8 16
5 7 B
2 7 R
1 6 R
1 4 R
6 7 R
4 6 B
4 8 R
2 3 R
3 5 R
6 7 B
2 6 B
5 6 R
1 3 B
4 5 B
2 7 B
1 8 B
BRBRRBRB
```

### 样例输出 #3

```text
Yes
1 2 4 9 11 13 16
```

### 样例输入 #4

```text
8 10
1 7 R
1 3 B
2 5 B
2 8 R
1 5 R
3 6 R
2 6 B
3 4 B
2 8 B
4 6 B
RRRBBBRB
```

### 样例输出 #4

```text
No
```

## 提示

### 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $N-1 \leq M \leq 2 \times 10^5$
- $1 \leq a_i < b_i \leq N$
- $c_i$ 为 `R` 或 `B`
- 若 $i \neq j$，则 $(a_i, b_i, c_i) \neq (a_j, b_j, c_j)$
- 给定的图是连通的
- $s_i$ 为 `R` 或 `B`
- $N, M, a_i, b_i$ 均为整数

### 样例解释 1

由 $G$ 的第 1、2 条边组成的生成树满足条件，具体如下：  
- $s_1=$ `R`，因此对于 $i=1$，要求顶点 1 至少有一条红色的边作为端点。第 1 条边满足此条件。  
- $s_2=$ `R`，因此对于 $i=2$，要求顶点 2 至少有一条红色的边作为端点。第 1 条边满足此条件。  
- $s_3=$ `B`，因此对于 $i=3$，要求顶点 3 至少有一条蓝色的边作为端点。第 2 条边满足此条件。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_agc064_b 题解

- 作者：yuanruiqi（UID 706028）
- 发布时间：2023-08-15 16:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5ptqs3gu

## 题意

给定一个边和点有颜色的无向图，求一棵生成树，满足树上每一个点都存在邻边与之颜色相同。

## 思路

有一个很显然~~无脑~~的想法，是先贪心地考虑能满足两个点的边；然后再寻找能满足一个点，且另一个点已经被满足的边，或者能将当前答案中两个连通块连接的边，只要不会使得当前答案构成的森林出现环，就加入。

那么如何证明这样做是对的呢？

首先不必担心找不到满足两个点的边，否则 $n-1$ 条边无法满足 $n$ 个点，一定无解。

我们可以参考 boruvka 生成树，也就是依次检查从当前森林的点向外扩展的边，能否加入到答案里。具体的，只要加入的过程不会出现环，那么加边的顺序不会影响最后能成为一棵树。所以我们可以放心的决定加边的顺序。接下来要考虑的，是会不会因为贪心加入了满足两个点的边，导致接下来没法找到能满足一个点，且另一个点已经被满足的边，从而无解。这也是不可能发生的。因为发生这种情况仅当在考虑到这条边前，该边能满足的点就已经被满足了，此时便没有加入这条边的意义。

综上，只需要先考虑第一种边，然后以 boruvka 的过程，使用一个队列记录向外扩展的边，依次考虑能否满足第二三种边的要求，即可完成本题。

## 代码

[赛时代码](https://atcoder.jp/contests/agc064/submissions/44564895)

---

### 题解 2：题解：AT_agc064_b [AGC064B] Red and Blue Spanning Tree

- 作者：cbcyh（UID 1597658）
- 发布时间：2026-02-24 20:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z2zmzm20

## 题意
给定一个无向连通图，每个点是红色或蓝色的，每条边也是红色或蓝色的。每种颜色的点都得有一条相应颜色的边连向它，要求在这种限制下构造出一棵生成树。
## 思路
把边分 $3$ 类：
- 第 $1$ 类：这条边的颜色和这条边两个端点的颜色都相同。
- 第 $2$ 类：这条边的颜色和这条边其中一个端点的颜色相同。
- 第 $3$ 类：这条边的颜色和这条边两个端点的颜色都不相同。

首先，我们把第 $1$ 类边尽可能地选，要保证不会构成环。  
其次，我们来选第 $2$ 类边，设与这条边颜色相同地那个端点为 $x$ 点，颜色不同的点为 $y$ 点，只有当 $y$ 之前满足了条件且 $x$ 之前没有满足条件时，我们才会选这条边。这里的满足条件指有一条和该点颜色相同的边被选择了。还要注意一下选边的顺序，我们应以一种 bfs 的顺序来枚举点，然后枚举这条点连出去的边。  
具体实现：我们用一个队列来记录已经满足条件了的点，每次把队首的点出队，枚举它连出去的 $2$ 类边，如果这条边的另一个端点之前没有满足条件且不在一个连通块，就把那个点标记为满足条件，加入队尾。实际上只需要不在一个连通块就可以加入队尾，因为加了肯定不劣。  
证明：如果我们选了一条 $2$ 类边，它两个端点都还没有满足条件，那么我们肯定会留下一个顶点仍然没满足条件。我们是按 bfs 的顺序来枚举边的，所以之前的 $1$ 类边肯定不可能帮上忙，如果能帮上忙我们应该是一路 bfs 过来的，肯定有一个端点满足条件。这样地话，仅靠 $2$ 类边的话，除非练成环，否则不可能凭空让一个连通块的点全部满足条件。这样就证明成功了。  
最后，我们把**所有之前没选的边**都尽可能地选以保证连通性。当然，不能构成环。
## 时间复杂度
因为用到并查集，所以时间复杂度要带 $\alpha(n)$。  
时间复杂度：$(n+m) \cdot \alpha(n)$
## 代码实现
[AC link](https://atcoder.jp/contests/agc064/submissions/73583541)
```
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define unll unsigned long long
#define bint __int128
#define set_q priority_queue
#define unmp unordered_map
mt19937_64 mrand((unll) std::chrono::steady_clock::now().time_since_epoch().count());

inline ll in () {
	ll x = 0; bool f = false; char ch = getchar();
	while (ch < '0' || ch > '9') {f |= ch == '-'; ch = getchar();}
	while (ch >= '0' && ch <= '9') {x = x * 10 + ch - '0'; ch = getchar();}
	return f ? -x : x;
}

const ll p = 1000000007, inf = 1ll << 60ll, infless = -(1ll << 60ll);

inline ll quickpow (const ll &a, const ll &n) {
	ll res = 1ll, t = a;
	for (ll y = n; y > 0; y >>= 1) {
		if (y & 1) {
			res *= t;
			res %= p;
		}
		t *= t;
		t %= p;
	}
	return res;
}

const int N = 200100, M = 520;

int test, n, m, a[N], len1, len2, fa[N];
char s[N], t[M];
bool b[N];
vector<array<int, 2> > edges[N];
vector<int> e;
array<int, 4> edges1[N], edges2[N], edge[N];
ll ans = 0ll;

inline int findset (int x) {
	return x == fa[x] ? x : fa[x] = findset(fa[x]);
}

inline void bfs () {
	queue<int> q;
	for (int i = 1; i <= n; i++) {
		if (b[i]) {
			q.push(i);
		}
	}
	while (!q.empty()) {
		auto x = q.front();
		q.pop();
		for (auto [y, id] : edges[x]) {
			int fx = findset(x), fy = findset(y);
			if (fx != fy) {
				fa[fy] = fx;
				if (!b[y]) {
					b[y] = true;
					q.push(y);
				}
				e.push_back(id);
			}
		}
	}
}

inline void solve () {
	ans = 0ll;
	//solve clear !
	n = in(), m = in();
	for (int i = 1; i <= m; i++) {
		int x = in(), y = in();
		scanf("%s", t + 1);
		int ty = 0;
		if (t[1] == 'B') {
			ty = 1;
		}
		edge[i] = {x, y, ty, i};
	}
	scanf("%s", s + 1);
	for (int i = 1; i <= n; i++) {
		a[i] = s[i] == 'B' ? 1 : 0;
	}
	for (int i = 1; i <= m; i++) {
		auto [x, y, ty, id] = edge[i];
		if (ty == a[x] && ty == a[y]) {
			edges1[++len1] = edge[i];
		} else {
			if (ty != a[x] && ty != a[y]) {
				edges2[++len2] = edge[i];
			} else {
				if (ty == a[x]) {
					edges[y].push_back({x, id});
				} else {
					edges[x].push_back({y, id});
				}
			}
		}
	}
	for (int i = 1; i <= n; i++) {
		fa[i] = i;
	}
	for (int i = 1; i <= len1; i++) {
		auto [x, y, ty, id] = edges1[i];
		int fx = findset(x), fy = findset(y);
		if (fx != fy) {
			fa[fx] = fy;
			b[x] = b[y] = true;
			e.push_back(id);
		}
	}
	bfs();
	for (int i = 1; i <= m; i++) {
		auto [x, y, ty, id] = edge[i];
		int fx = findset(x), fy = findset(y);
		if (fx != fy) {
			e.push_back(id);
			fa[fx] = fy;
		}
	}
	for (int i = 1; i <= n; i++) {
		int fx = findset(i);
		if (!b[i] || fx != findset(1)) {
			puts("No");
			return;
		}
	}
	sort(e.begin(), e.end());
	e.erase(unique(e.begin(), e.end()), e.end());
	puts("Yes");
	for (auto x : e) {
		printf("%d ", x);
	}
	puts("");
	return;
}

int main() {
	for (test = 1; test--; solve());
	return 0;
}
```

---

### 题解 3：AGC064B 题解

- 作者：LKY928261（UID 615290）
- 发布时间：2023-08-14 08:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3nqo6hc3

称一个点“满足条件”，当且仅当该点在当前图中已经有同色边与之相连。

首先贪心地加入与两端点都同色的边，显然不劣。

如果一条边一端连了已经被加过的点，另一端的点与它同色，那么加入这条边同样不劣，直接贪心加入。

此时如果所有点都已经满足条件，只要随意加边使它变成一棵树即可。

反之则一定不存在合法方案，证明如下：

>假设剩下 $k$ 个点。
>
>根据之前的操作方式，可知这 $k$ 点与其余点之间的连边，不会使这 $k$ 个点有同色边相连。
>
>所以需要使用这 $k$ 个点导出子图上的边使 $k$ 个点全部被覆盖。
>
>而最后要求构成一棵生成树，所以导出子图内不能有环，于是其中选出的边数小于 $k$。
>
>由于能使两点满足条件的边已经在之前被选完，所以导出子图内的每条边只能使至多一个点满足条件。
>
>所以剩余点中能满足条件的点数小于 $k$。
>
>所以 `No`。

[赛时 AC 代码](https://atcoder.jp/contests/agc064/submissions/44563000)。

---

### 题解 4：题解 AGC064B Red and Blue Spanning Tree

- 作者：GI录像机（UID 142969）
- 发布时间：2023-08-14 19:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zmn80v3f

## 思路：

发现连着颜色和本身相同两点的边选入生成树一定是不劣的，考虑在不出现环的情况下直接加进来，我们叫这种边关键边。

每条边的加入可以让未满足条件的 $0$，$1$ 或 $2$ 个点满足条件。那么生成树中必然有一条关键边，否则生成树最多使 $n-1$ 个点满足条件。

把关键边所连的点加入一个队列中，每次使队列中的点遍历所连的边。所连的边有 $3$ 中情况：

1. 所连点已经与该点属于同一个联通块内。
2. 所连点未被加入过队列。
3. 所连点已被加入过队列但与该点不属于同一个联通块内。

对于情况 $1$，显然无需再选。

对于情况 $2$，如果边的颜色能满足所连点的条件就直接选择这条边并把这个点加入队列。因为加入相连点使至多产生 $1$ 的贡献。

对于情况 $3$，直接选择这条边即可。使两个联通块相连的边必然不会产生贡献，可以直接选择。

每个点只会被加入队列一次，边也不会被多次遍历，可以通过。

## 参考代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int read() {
	int x = 0, f = 1;
	char c = getchar();
	while (c > '9' || c < '0') {
		if (c == '-')f = -1;
		c = getchar();
	}
	while (c <= '9' && c >= '0') {
		x = x * 10 + c - '0';
		c = getchar();
	}
	return x * f;
}
bool bit_read() {
	char c = getchar();
	while (c != 'R' && c != 'B')c = getchar();
	return c == 'R';
}
void write(int x) {
	if (x < 0) {
		x = -x;
		putchar('-');
	}
	if (x > 9)write(x / 10);
	putchar(x % 10 + '0');
}
const int N = 2e5 + 10, INF = 0x3f3f3f3f, MOD = 1e9 + 7;
int n = read(), m = read(), head[N], tot = 1, fa[N], siz[N];
bool col[N], ans[N];
struct Edge {
	int to, nxt, w;
} e[N << 2];
void add(int u, int v, int w) {
	e[++tot].to = v;
	e[tot].w = w;
	e[tot].nxt = head[u];
	head[u] = tot;
}
struct Node {
	int u, v, w;
} a[N];
int find(int x) {
	if (fa[x] == x)return x;
	return fa[x] = find(fa[x]);
}
signed main() {
	//freopen(".in", "r", stdin);
	//freopen(".out", "w", stdout);
	for (int i = 1; i <= m; i++) {
		a[i].u = read(), a[i].v = read(), a[i].w = bit_read();
		add(a[i].u, a[i].v, a[i].w), add(a[i].v, a[i].u, a[i].w);
	}
	for (int i = 1; i <= n; i++)col[i] = bit_read(), fa[i] = i, siz[i] = 1;
	queue<int>q;
	for (int i = 1; i <= m; i++)
		if (col[a[i].u] == col[a[i].v] && a[i].w == col[a[i].u]) {
			if (find(a[i].u) == find(a[i].v))continue;
			if (siz[find(a[i].u)] == 1)q.push(a[i].u);
			if (siz[find(a[i].v)] == 1)q.push(a[i].v);
			ans[i] = 1;
			if (siz[find(a[i].u)] == 1)q.push(a[i].u);
			if (siz[find(a[i].v)] > siz[find(a[i].u)]) {
				siz[find(a[i].v)] += siz[find(a[i].u)];
				fa[find(a[i].u)] = find(a[i].v);
			} else {
				siz[find(a[i].u)] += siz[find(a[i].v)];
				fa[find(a[i].v)] = find(a[i].u);
			}
		}
	while (!q.empty()) {
		int pos = q.front();
		q.pop();
		for (int i = head[pos]; i; i = e[i].nxt) {
			if (find(pos) == find(e[i].to))continue;
			if (siz[find(e[i].to)] != 1) {
				ans[i >> 1] = 1;
				if (siz[find(e[i].to)] > siz[find(pos)]) {
					siz[find(e[i].to)] += siz[find(pos)];
					fa[find(pos)] = find(e[i].to);
				} else {
					siz[find(pos)] += siz[find(e[i].to)];
					fa[find(e[i].to)] = find(pos);
				}
			} else if (e[i].w == col[e[i].to]) {
				siz[find(pos)] += siz[find(e[i].to)];
				fa[find(e[i].to)] = find(pos);
				ans[i >> 1] = 1;
				q.push(e[i].to);
			}
		}
	}
	if (siz[find(1)] == n) {
		puts("Yes");
		for (int i = 1; i <= m; i++)
			if (ans[i]) {
				write(i);
				putchar(' ');
			}
	} else puts("No");
	return 0;
}
```

---

### 题解 5：题解：AT_agc064_b [AGC064B] Red and Blue Spanning Tree

- 作者：Halberd_Cease（UID 441247）
- 发布时间：2024-10-31 09:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ml6d568a

首先，因为要用 $n-1$ 条边满足 $n$ 个条件，因此一定有一条及以上的边满足两个条件，也就是一条边的两个端点和这条边同色。

如果不存在这种情况，可以直接输出 `No`。

否则，我们可以找到一个及以上的连通块，满足：连通块中的点和边同色。如果连通块点数为 $x$，那么在其中随便选 $x-1$ 条边可以使这 $x$ 个点全部满足条件。

然后考虑扩展这些连通块使得其它节点满足条件。

从一个红色连通块发散出的边只会有以下几种情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/ucm4ph7q.png)

前面两种都没啥用，我们每次寻找后面一种的边，即边的颜色和另一个点的颜色相同，然后选择这条边，满足另一个点的条件，打上标记，然后再进行 dfs。

如果 dfs 时发现有一条边连接了两个已经满足条件的点，先不管即可。

对于所有的连通块 dfs 过后，如果有一个点没有被选中，那么直接无解输出 `No`。

否则，图上现在应该是一个森林，我们再枚举一遍所有的边，加入能将两棵树合并在一起的边，最终使森林合并成一整棵树，并查集维护联通块（森林）即可。

---

### 题解 6：[AGC064B] Red and Blue Spanning Tree

- 作者：exCat（UID 361932）
- 发布时间：2023-10-19 21:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/trj6qxez

注意到能同时满足两个点的边被选进去肯定不劣，我们贪心的先选这样的边。这样图上会形成若干个连通块。

对于一个大于 $1$ 的连通块，里面的点一定都已经被满足了。我们考虑使用类似 boruvka 算法的过程，从一个大连通块出发选择一条能满足一个孤立点的边加入，并将孤立点并入该连通块。有解当且仅当最后所有连通块大小大于 1。我们随便选剩下的边将他们连通即可。

算法的正确性是显然的。由于生成树上没有环，要想每个点都满足，必须选择至少一条同时满足两个点的边。那么一定存在一个合法的生成树通过上述方法拓展到。

---

