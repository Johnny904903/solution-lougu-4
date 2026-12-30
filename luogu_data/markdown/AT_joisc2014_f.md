# AT_joisc2014_f 友だちをつくろう

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2014_f

## 题目描述

你是活跃在历史幕后的一名特工，为了世界和平而夜以继日地努力着。

这个世界有 $N$ 个国家，编号为 $1…N$，你的目的是在这 $N$ 个国家之间建立尽可能多的友好关系。你为了制定一个特工工作的计划，作出了一张当今国际关系的示意图。
你准备了一张非常大的画纸，先画下了代表每个国家的 $N$ 个点。接下来，为了表示现在的国际关系，画下了 $M$ 个连接两个国家的有向边，其中从国家 $a$ 连向国家 $b$ 的有向边，表示「现在国家 $a$ 向国家 $b$ 派遣了大使」，下文称作边 $(a,b)$。这样就做出了 $N$ 个点 $M$ 条边的当今国际关系示意图。

作为两国友好关系的开端，两国之间需要进行「友好条约缔结会议」，以下简称会议。如果某两个国家 $p$ 和 $q$ 要进行会议，那么需要一个向两国都派遣了大使的国家 $x$ 作为中介。会议结束后，会议的双方相互向对方的国家派遣大使。换句话说，为了让国家 $p$ 和国家 $q$ 进行会议，必须存在一个国家 $x$ 满足边 $(x,p)$ 和边 $(x,q)$ 都存在，并且在会议后添加两条边 $(p,q)$ 和 $(q,p)$（如果需要添加的某条边已经存在则不添加）。

你的工作是对于可以进行会议的两国，选择会议的中介并促使会议进行。使用这张图进行工作的模拟的话，世界距离和平还有多远的一个重要的基准就是这张图上的边数。

现在给出国家的个数以及当今国际关系的情报，请你求出反复「选择两个国家，促使它们其进行会议」后，图上最多会有多少条边。

## 输入格式

第一行两个空格分隔的整数 $N$ 和 $M$，分别表示世界上国家的个数和图中的边数。

接下来 $M$ 行描述画纸上的有向边的信息，其中第 $i$ 行有两个空格分隔的整数 $A_i$ 和 $B_i$，表示图中有一条从 $A_i$ 到 $B_i$ 的有向边。

## 输出格式

输出一行一个整数，表示能实现的边数的最大值。注意这个边数包括原有的边数和新连接的边数。

## 输入输出样例

### 样例输入 #1

```
5 4
1 2
1 3
4 3
4 5
```

### 样例输出 #1

```
10
```

## 提示

【样例解释 1】

国家 $1$ 作为中介国，国家 $2$ 与 $3$ 开会。

国家 $4$ 作为中介国，国家 $3$ 与 $5$ 开会。

国家 $3$ 作为中介国，国家 $2$ 与 $5$ 开会。

因此最多的边数就是 $4+6=10$ 条。


对于 $100\%$ 的数据，$1≤N≤10^5,1≤M≤2\times 10^5,1≤A_i,B_i≤N,A_i≠B_i,(A_i,B_i)≠(A_j,B_j)$。

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT1222 【友だちをつくろう】

- 作者：dsidsi（UID 119899）
- 发布时间：2018-11-28 19:30
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/st2yjvjn

考虑到对于一个点如果它有$\geq2$条出边，那么这些出边连出去的点肯定是可以相互连边的。

对于某些点$u$如果只有一条出边$u->v$，那么可能出现这样一种情况，在$u$与其他点相互连边后，$u$与它相互连边的点也能与$v$相互连边。

所以只需要先把出度$\geq2$的点的出点缩起来。然后把这些缩起来的点丢进队列，再原图中bfs，把它的出点全部与它缩起来(因为缩起来的点的大小一定超过$2$)。最后在加上输入中没有反向边的有向边即可。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int maxn = 100005, maxm = 200005;

int n, m, u[maxm], v[maxm];

struct edge {
	int to, next;
} e[maxn * 2];
int h[maxn], tot, deg[maxn], vis[maxn];

int f[maxn], siz[maxn];
int l, r, q[maxn];

inline int gi()
{
	char c = getchar();
	while (c < '0' || c > '9') c = getchar();
	int sum = 0;
	while ('0' <= c && c <= '9') sum = sum * 10 + c - 48, c = getchar();
	return sum;
}

inline void add(int u, int v)
{
	e[++tot] = (edge) {v, h[u]};
	h[u] = tot;
}

inline int find(int x)
{
	if (f[x] == x) return x;
	return f[x] = find(f[x]);
}

inline void merge(int x, int y)
{
	x = find(x); y = find(y);
	if (x == y) return ;
	f[x] = y; siz[y] += siz[x];
}

int main()
{
	n = gi(); m = gi();
	for (int i = 1; i <= m; ++i) u[i] = gi(), v[i] = gi(), add(u[i], v[i]), ++deg[u[i]];
	for (int i = 1; i <= n; ++i) f[i] = i, siz[i] = 1;
	for (int u = 1; u <= n; ++u)
		if (deg[u] > 1)
			for (int i = h[u], v, fa = 0; v = e[i].to, i; i = e[i].next) {
				if (!vis[v]) vis[v] = 1, q[++r] = v;
				if (!fa) fa = v;
				else merge(fa, v);
			}

	while (l < r) {
		int u = q[++l];
		for (int i = h[u], v; v = e[i].to, i; i = e[i].next) {
			merge(u, v);
			if (!vis[v]) vis[v] = 1, q[++r] = v;
		}
	}
	
	long long ans = 0;
	for (int i = 1; i <= n; ++i)
		if (f[i] == i) ans += (long long)siz[i] * (siz[i] - 1);
	
	for (int i = 1; i <= m; ++i)
		if (find(u[i]) != find(v[i])) ++ans;

	printf("%lld\n", ans);
	
	return 0;
}
```

---

