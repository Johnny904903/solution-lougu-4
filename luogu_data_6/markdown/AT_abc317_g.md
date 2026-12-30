# AT_abc317_g [ABC317G] Rearranging

- 难度：省选/NOI−（difficulty=6）
- 标签：网络流, 二分图
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc317_g

## 题目描述

有一个 $N$ 行 $M$ 列的网格。自上而下第 $i$ 行、从左到右第 $j$ 列的格子中写有整数 $A_{i,j}$。  
这里，网格中所有 $NM$ 个整数恰好包含 $1,\ldots,N$ 各 $M$ 个。

你可以按如下步骤对格子中的数进行交换操作：

- 按照 $i=1,\ldots,N$ 的顺序进行如下操作：
  - 可以任意重新排列第 $i$ 行中的数。也就是说，可以任意选择 $1,\ldots,M$ 的一个排列 $P=(P_1,\ldots,P_M)$，并将 $A_{i,1},\ldots,A_{i,M}$ 同时替换为 $A_{i,P_1},\ldots,A_{i,P_M}$。

你的目标是，经过操作后，使得每一列都恰好包含 $1,\ldots,N$ 各一次。请判断是否可能做到，如果可能，请输出操作后的网格状态。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $A_{1,1}$ $\ldots$ $A_{1,M}$  
> $\vdots$  
> $A_{N,1}$ $\ldots$ $A_{N,M}$

## 输出格式

如果无法通过操作使每一列都恰好包含 $1,\ldots,N$ 各一次，则输出 `No`。  
如果可以做到，第一行输出 `Yes`，接下来 $N$ 行输出操作后的网格状态，使得每一列都恰好包含 $1,\ldots,N$ 各一次。  
令操作后自上而下第 $i$ 行、从左到右第 $j$ 列的数为 $B_{i,j}$，则对于每个 $1\leq i\leq N$，第 $i+1$ 行输出 $B_{i,1},\ldots,B_{i,M}$，各数之间用空格分隔。

若有多组合法答案，输出任意一组均可。

## 样例

### 样例输入 #1

```text
3 2
1 1
2 3
2 3
```

### 样例输出 #1

```text
Yes
1 1
3 2
2 3
```

### 样例输入 #2

```text
4 4
1 2 3 4
1 1 1 2
3 2 2 4
4 4 3 3
```

### 样例输出 #2

```text
Yes
1 4 3 2
2 1 1 1
4 2 2 3
3 3 4 4
```

## 提示

### 限制条件

- $1\leq N,M\leq 100$
- $1\leq A_{i,j}\leq N$
- 输入均为整数
- $NM$ 个数 $A_{1,1},\ldots,A_{N,M}$ 恰好包含 $1,\ldots,N$ 各 $M$ 个

### 样例说明 1

除此之外，以下输出也是正确答案。
```
Yes
1 1
2 3
3 2
```

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：ABC317G 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-08-27 21:33
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/97isd4ls

考虑转化成匹配问题。

对每行建点 $p_i$，每个数建点 $q_i$，$\forall i \in [1, n], j \in [1, m]$，连边 $(p_i, q_{a_{i, j}})$，问题转化成求这个二分图能否恰好被分解成 $m$ 组完美匹配以及方案。

直接给出做法：每次任意找出一组完美匹配，并把边从图中删除，做 $m$ 次。若有一次找不出完美匹配就无解。

为什么是对的呢？

考虑 Hall 定理。二分图有完美匹配的充要条件是，对于左部点集的任意一个子集 $S$，它的邻居集合 $N(S)$（可重集）均满足 $|S| \le |N(S)|$。

Hall 定理是可以推广的，二分图有 $m$ 组完美匹配的充要条件是，对于左部点集的任意一个子集 $S$，它的邻居集合 $N(S)$ 均满足 $m|S| \le |N(S)|$。

如果原图满足这个条件，那么随便删除一组完美匹配后也依然满足。如果原图不满足这个条件，那么它就找不出来 $m$ 组完美匹配。

使用 Dinic 求二分图匹配，复杂度 $O(n^{1.5}m^2)$。

[code](https://atcoder.jp/contests/abc317/submissions/44982376)

---

### 题解 2：AT_abc317_g [ABC317G] Rearranging 题解

- 作者：Tom17（UID 523119）
- 发布时间：2025-05-26 11:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/h1fqk2ny

代码实现比较简单，稍微补一下证明。

前置：**Hall's Marriage 定理**。

## 前言

**首先对于所有合法输入，都有合法方案。**

记 $V_{i,j}$ 为输入第 $i$ 行中 $j$ 出现的次数。

可以发现 $V$ 满足每行或每列的和均为 $m$。

选出一个排列，等价于在 $V$ 中选出一个 $n$ 阶置换矩阵并减去。 

**置换矩阵**：置换矩阵是一个方阵，满足每一行和每一列都有且仅有一个 $1$，其余均为 $0$。

定理：
> 若一个 $n$ 阶非负整数方阵 $V$ 满足每行每列的和均为 $m$，那么 $V$ 可以被**分解**为 $m$ 个 $n$ 阶置换矩阵的和。

**方阵和阶**：矩阵的行数与列数相等的矩阵，称为方矩阵或**方阵**。矩阵的行列数称为方阵的**阶**。

## 方阵分解

我们的策略是：**不断减去一个合法的置换矩阵，使得最终矩阵变为零矩阵。**

把矩阵元素是否不为 $0$ 连边，那么图为二分图，选出排列等价于在其中找到一个完全匹配。

对于完美匹配的存在性：由 **Hall's Marriage 定理**，只需证明任意行集合 $S$，对于其相邻接的列集合 $N(S)$ 都有 $|N(S)|\ge |S|$。

> 反证法。假设 $|N(S)|<|S|$。
> 
> $S$ 这若干行的和为 $|S|\cdot m$。
> 
> $N(S)$ 这若干列的和为 $|N(S)|\cdot m$。
> 
> 形式上看：$|S|\cdot m>|N(S)|\cdot m$。
> 
> 实际意义上：由于 $N(S)$ 是 $S$ 的邻接的集合，$S$ 的所有出边都指向 $N(S)$，所以 $S$ 的出边 $\subseteq$ $N(S)$ 的出边。即：$|S|\cdot m\le|N(S)|\cdot m$。
>
> 矛盾。故任意 $S$ 均有 $|N(S)|\ge |S|$。

可知 $V$ 一定有完美匹配。每个完美匹配对应一个置换矩阵。减去这个置换矩阵后，矩阵每一行/列的元素和依然相同。由数学归纳法可知，该矩阵一定能分为 $m$ 个置换矩阵的和。

## 算法实现

**每一个合法矩阵都有合法方案。**

说明我们不论我们减去哪一个置换矩阵，都一定合法。

所以直接每次**贪心**地选择一个完美匹配（置换矩阵）并减去。

算法使用二分图最大匹配。在 $V$ 不为 $0$ 的位置建边。搭配网络流 Dinic 算法可以做到复杂度为 $O(n^3)$。

每一次匹配完后将 $V$ 减去这个置换矩阵。不断重复该操作直至 $V$ 变为零矩阵。

时间复杂度：$O(n^3m)$。

---

### 题解 3：题解：AT_abc317_g [ABC317G] Rearranging

- 作者：yimuhua（UID 374330）
- 发布时间：2026-09-14 14:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7zdlr6kv

考虑建图，行向值连边，问题变为求 $m$ 次完美匹配。

限制满足每个点的度数都是 $m$，这个图是正则二分图。根据霍尔定理，正则二分图必有完美匹配，每次求一个完美匹配删掉即可。

证明：令 $N(s)$ 表示 $s$ 的邻点集合，$E(s)$ 表示 $s$ 的邻边集合。

$\forall s,E(s)\subseteq E(N(s))\Rightarrow d|s|\le d|N(s)|\Rightarrow|s|\le|N(s)|$，所以存在左部点完美匹配。左右点数相同，所以存在完美匹配。

然后[正则二分图完美匹配](https://www.luogu.com/article/j989a4hs)可以做到 $O(nd+n\log n)$。暴力做 $m$ 次复杂度 $O(m^2n+mn\log n)$。

可以分治，如果 $d$ 为奇数直接找一组匹配删除，否则找一组欧拉回路对边定向，均匀分成两个 $\dfrac d2-$ 正则二分图。

复杂度 $T(n,m)=2T(n,\dfrac m2)+O(nm+n\log n)$，即 $O(nm\log nm)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
struct node {
	int x, id;
};
bool vis[10005];
vector<node> e[205];
int n, m, k, cnt, v[105][105], b[105], p[105], match[105], ans[105][105];
mt19937 g(time(0));
void calc(int l, int r) {
	int d = r - l + 1;
	shuffle(b + 1, b + n + 1, g), fill(match, match + n + 1, 0);
	for(int i = 1; i <= n; i++) {
		int c = l + g() % d, x = b[i], y = v[x][c];
		while(match[y])
			p[x] = c, swap(x, match[y]), c = l + g() % (d - 1), y = v[x][c += c >= p[x]];
		p[match[y] = x] = c;
	}
	return;
}
void dfs(int x) {
	while(e[x].size()) {
		auto y = e[x].back();
		if(e[x].pop_back(), !vis[y.id]) {
			if(x > n)
				v[y.x][p[y.x]++] = x - n;
			else
				v[x][match[x]++] = y.x - n;
			vis[y.id] = 1, dfs(y.x);
		}
	}
	return;
}
void divide(int l, int r) {
	if(l >= r)
		return;
	if(r - l & 1) {
		int mid = l + r >> 1;
		fill(vis, vis + cnt, 0), cnt = 0;
		for(int i = 1; i <= n; p[i] = l, match[i++] = mid + 1)
			for(int j = l; j <= r; j++)
				e[i].push_back({v[i][j] + n, cnt}), e[v[i][j] + n].push_back({i, cnt++});
		for(int i = 1; i <= (n << 1); i++)
			dfs(i);
		return divide(l, mid), divide(mid + 1, r);
	}
	calc(l, r);
	for(int i = 1; i <= n; i++)
		swap(v[i][p[i]], v[i][r]);
	return divide(l, r - 1);
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> m, k = m, iota(b, b + n + 1, 0);
	for(int i = 1; i <= n; i++)
		for(int j = 0; j < m; j++)
			cin >> v[i][j], p[v[i][j]]++;
	divide(0, k - 1), cout << "Yes\n";
	for(int i = 1; i <= n; i++, cout << '\n')
		for(int j = 0; j < m; j++)
			cout << v[i][j] << ' ';
	return 0;
}
```

---

### 题解 4：题解：AT_abc317_g [ABC317G] Rearranging

- 作者：cosf（UID 516725）
- 发布时间：2025-11-05 08:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6lm3hr1q

### 二分图边着色

对于一个无向图，定义一个着色方案为给每一条边进行染色，使得每一个点的所有邻边颜色不同。记这样需要的最少颜色数量为 $\chi(G)$。

Vizing 定理：

> 设图 $G$ 中具有最大度数的点的度数为 $d(G)$，则有 $d(G) \le \chi(G) \le d(G) + 1$。称左侧取等的为一类图，右侧取等的为二类图。
>
> 对于一般图，判别它属于哪一类是 NP 困难的。但是，所有的二分图都属于一类图。

对于二分图有构造性证明。

> 设二分图的左右部为 $X, Y$。考虑从无边图开始，依次往图中加入一条边，并调整图的着色。
>
> 我们给每种颜色进行标号。当我们加入边 $(x, y)$ 时，设 $c_x, c_y$ 分别为 $x, y$ 邻边中没有出现的最小颜色（就是颜色中的 $\operatorname{mex}$）。
>
> 如果 $c_x = c_y$，那么将这条边的颜色设为 $c_x$ 即可。
>
> 否则假设 $c_x \lt c_y$，我们需要将与 $y$ 相邻的 $c_x$ 边颜色改为 $c_y$。对此，我们可以找最长的一条增广路 $y - x_1 - y_1 - x_2 - y_2 - \dots$，满足 $y_i - x_{i + 1}$ 边颜色为 $c_x$，$x_i - y_i$ 边颜色为 $c_y$。这样的增广路显然是唯一的，并且不包含 $x$（因为 $x$ 没有 $c_x$ 边，自然不会有某个 $y_i$ 连向它）。然后，我们将这些边的颜色翻转即可。
>
> 然后就可以在 $c_x, c_y$ 之间连边了。
>
> 容易发现 $c_x, c_y$ 在 $x, y$ 度数还没达到 $d(G)$ 之前都会 $\le d(G)$，因此最终用到的颜色数量是 $d(G)$。$\square$

:::info[模板题与代码]{open}
#### [CF600F Edge coloring of bipartite graph](https://www.luogu.com.cn/problem/CF600F)

真的就是模板。

```cpp
#include <iostream>
#include <cstring>
using namespace std;

#define MAXN 2005
#define MAXM 200005

struct Edge
{
    int u, v;
    int col;
} e[MAXM];
int idx = 1;
int h[MAXN], d[MAXN];
int fr[MAXN][MAXN]; // fr[i][c] 表示点 i 邻边中颜色为 c 的那条
int res[MAXN][MAXN];

void add(int u, int v)
{
    e[++idx] = {h[u], v};
    h[u] = idx;
    d[u]++;
    e[++idx] = {h[v], u};
    h[v] = idx;
    d[v]++;
}

int a, b, m;

void dfs(int p, int o, int n) // 寻找增广路，将 p 中颜色为 o 的出边改成 n
{
    if (!fr[p][o])
    {
        fr[p][n] = 0;
        return;
    }
    int ei = fr[p][o];
    int u = e[ei].v;
    dfs(u, n, o);
    fr[p][n] = ei;
    fr[u][n] = ei ^ 1;
    e[ei].col = e[ei ^ 1].col = n;
}

int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> a >> b >> m;
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        cin >> u >> v;
        add(u, v + a);
    }
    int mx = 0;
    for (int i = 1; i <= a + b; i++)
    {
        mx = max(mx, d[i]);
    }
    cout << mx << '\n';
    for (int i = 2; i < idx; i += 2)
    {
        int u = e[i].v, v = e[i ^ 1].v;
        int lu = 1, lv = 1;
        while (fr[u][lu])
        {
            lu++;
        }
        while (fr[v][lv])
        {
            lv++;
        }
        if (lu < lv)
        {
            dfs(v, lu, lv);
        }
        if (lv < lu)
        {
            dfs(u, lv, lu);
        }
        int l = min(lu, lv);
        fr[u][l] = i ^ 1;
        fr[v][l] = i;
        e[i].col = e[i ^ 1].col = l;
    }
    for (int i = 2; i < idx; i += 2)
    {
        cout << e[i].col << ' ';
    }
    cout << '\n';
    return 0;
}
```

#### [UVA10615 Rooks](https://www.luogu.com.cn/problem/UVA10615)

另一个模板题，边以邻接矩阵的形式给出。

```cpp
#include <iostream>
#include <cstring>
using namespace std;

#define MAXN 305
#define MAXM 100005

// Vizing Theorem: Chi(G) = max Deg(i)

struct Edge
{
    int u, v;
    int col;
} e[MAXM];
int idx = 1;
int h[MAXN], d[MAXN];
int fr[MAXN][MAXN];
int res[MAXN][MAXN];

void add(int u, int v)
{
    e[++idx] = {h[u], v};
    h[u] = idx;
    d[u]++;
    e[++idx] = {h[v], u};
    h[v] = idx;
    d[v]++;
}

int n;

void dfs(int p, int o, int n)
{
    if (!fr[p][o])
    {
        fr[p][n] = 0;
        return;
    }
    int ei = fr[p][o];
    int u = e[ei].v;
    dfs(u, n, o);
    fr[p][n] = ei;
    fr[u][n] = ei ^ 1;
    e[ei].col = e[ei ^ 1].col = n;
}

void solve()
{
    memset(e, 0, sizeof(e));
    memset(h, 0, sizeof(h));
    memset(d, 0, sizeof(d));
    memset(fr, 0, sizeof(fr));
    memset(res, 0, sizeof(res));
    idx = 1;
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        for (int j = n + 1; j <= 2 * n; j++)
        {
            char ch;
            cin >> ch;
            if (ch == '*')
            {
                add(i, j);
            }
        }
    }
    int mx = 0;
    for (int i = 1; i <= 2 * n; i++)
    {
        mx = max(mx, d[i]);
    }
    cout << mx << '\n';
    for (int i = 2; i < idx; i += 2)
    {
        int u = e[i].v, v = e[i ^ 1].v;
        int lu = 1, lv = 1;
        while (fr[u][lu])
        {
            lu++;
        }
        while (fr[v][lv])
        {
            lv++;
        }
        if (lu < lv)
        {
            dfs(v, lu, lv);
        }
        if (lv < lu)
        {
            dfs(u, lv, lu);
        }
        int l = min(lu, lv);
        fr[u][l] = i ^ 1;
        fr[v][l] = i;
        e[i].col = e[i ^ 1].col = l;
    }
    for (int i = 2; i < idx; i += 2)
    {
        int u = e[i].v - n, v = e[i ^ 1].v;
        res[v][u] = e[i].col;
    }
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= n; j++)
        {
            cout << res[i][j] << ' ';
        }
        cout << '\n';
    }
}

int main()
{
    int t;
    cin >> t;
    while (t--)
    {
        solve();
    }
    return 0;
}
```

:::

### 本题题解

每一列都是一个排列，自然想到这是一个完美匹配状物。

我们对行和数值建点，对于给定的 $A_{i, j}$，我们让行 $i$ 和值 $A_{i, j}$ 建边，这样可以得到一个度数为 $M$ 的正则二分图。

我们只需要将其拆成 $M$ 个完美匹配即可解决问题。

:::info[正则二分图必有完美匹配的证明]

由 Hall 定理，一个二分图有完美当且仅当对于左部点的任意一个子集 $S$，和与其直接相邻的右部点集 $N(S)$ 满足 $|N(S)| \ge |S|$。

在正则二分图中，$S$ 内部点的度数和 $\ge M \times |S|$。若 $|N(S)| \lt |S|$，则 $N(S)$ 内部点的度数和 $\lt M \times |S|$，这与 $N(S)$ 包含所有与 $S$ 相邻的右部点矛盾。$\square$

:::

至于怎么求，显然我们对这个图进行边着色即可。

:::success[代码]
```cpp
#include <iostream>
using namespace std;

#define MAXN 205
#define MAXM 100005

int n, m;

struct Edge
{
    int u, v, rc;
    int col;
} e[MAXM];
int h[MAXN];
int idx = 1;

int fr[MAXN][MAXN], ed[MAXN][MAXN];

void add(int u, int v, int rc)
{
    e[++idx] = {h[u], v, rc};
    h[u] = idx;
    e[++idx] = {h[v], u, rc};
    h[v] = idx;
}

void dfs(int p, int f, int t)
{
    if (!fr[p][f])
    {
        fr[p][t] = 0;
        return;
    }
    int ei = fr[p][f];
    int u = e[ei].v;
    dfs(u, t, f);
    fr[p][t] = ei;
    fr[u][t] = ei ^ 1;
    e[ei].col = e[ei ^ 1].col = t;
}

int a[MAXN][MAXN];

int main()
{
    cin >> n >> m;
    idx = 1;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= m; j++)
        {
            int v;
            cin >> v;
            a[i][j] = v;
            v += n;
            add(i, v, j);
            int ic = 1, vc = 1;
            while (fr[i][ic])
            {
                ic++;
            }
            while (fr[v][vc])
            {
                vc++;
            }
            if (ic < vc)
            {
                dfs(v, ic, vc);
            }
            if (ic > vc)
            {
                dfs(i, vc, ic);
            }
            int c = min(ic, vc);
            fr[i][c] = idx ^ 1;
            fr[v][c] = idx;
            e[idx].col = e[idx ^ 1].col = c;
        }
    }
    cout << "Yes\n";
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= m; j++)
        {
            cout << a[i][e[fr[i][j]].rc] << ' ';
        }
        cout << '\n';
    }
    return 0;
}

```

:::

## 拓展

:::info[AGC037D]

题目链接：[AGC037D Sorting a Grid](https://www.luogu.com.cn/problem/AT_agc037_d)

观察到在最后一步前，我们要使得同一行内的数都在 $[(i-1)M + 1, iM]$ 之间，所以子先将所有数替换成其最后所在行的编号。

则第一步中，我们重排列行，使得每一列都是一个排列。

第二步，我们重排列列，使得每一列都是 $1, \dots, N$ 依次递增。此时每一个数都已经位于它目标的行里面了。

第三步，我们重排列行，最终得到答案。

后面两步是容易的，第一步就是二分图着色。

```cpp
#include <algorithm>
#include <iostream>
using namespace std;

#define MAXN 205
#define MAXM 100005

int n, m;

struct Edge
{
    int u, v, rc;
    int col;
} e[MAXM];
int h[MAXN];
int idx = 1;

int fr[MAXN][MAXN], ed[MAXN][MAXN];

void add(int u, int v, int rc)
{
    e[++idx] = {h[u], v, rc};
    h[u] = idx;
    e[++idx] = {h[v], u, rc};
    h[v] = idx;
}

void dfs(int p, int f, int t)
{
    if (!fr[p][f])
    {
        fr[p][t] = 0;
        return;
    }
    int ei = fr[p][f];
    int u = e[ei].v;
    dfs(u, t, f);
    fr[p][t] = ei;
    fr[u][t] = ei ^ 1;
    e[ei].col = e[ei ^ 1].col = t;
}

int a[MAXN][MAXN], b[MAXN][MAXN], c[MAXN];

int main()
{
    cin >> n >> m;
    idx = 1;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= m; j++)
        {
            int v;
            cin >> v;
            a[i][j] = v;
            v = (v - 1) / m + 1 + n;
            add(i, v, j);
            int ic = 1, vc = 1;
            while (fr[i][ic])
            {
                ic++;
            }
            while (fr[v][vc])
            {
                vc++;
            }
            if (ic < vc)
            {
                dfs(v, ic, vc);
            }
            if (ic > vc)
            {
                dfs(i, vc, ic);
            }
            int c = min(ic, vc);
            fr[i][c] = idx ^ 1;
            fr[v][c] = idx;
            e[idx].col = e[idx ^ 1].col = c;
        }
    }
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= m; j++)
        {
            cout << (b[i][j] = a[i][e[fr[i][j]].rc]) << ' ';
        }
        cout << '\n';
    }
    for (int j = 1; j <= m; j++)
    {
        for (int i = 1; i <= n; i++)
        {
            c[i] = b[i][j];
        }
        sort(c + 1, c + n + 1);
        for (int i = 1; i <= n; i++)
        {
            b[i][j] = c[i];
        }
    }
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= m; j++)
        {
            cout << b[i][j] << ' ';
        }
        cout << '\n';
    }
    return 0;
}

```

:::

:::info[P9070]

题目链接：[P9070 [CTS2023] 琪露诺的符卡交换 ](https://www.luogu.com.cn/problem/P9070)

如果我们有办法重排每一行，使得每一列都是一个排列的话，那么交换 $(i, j)$ 和 $(j, i)$ 就可以使每一行都是一个排列。

因此边着色即可。

```cpp
#include <iostream>
using namespace std;

#define MAXN 405
#define MAXM 200005

int n;

struct Edge
{
    int u, v, rc;
    int col;
} e[MAXM];
int h[MAXN];
int idx = 1;

int fr[MAXN][MAXN], ed[MAXN][MAXN];

void add(int u, int v, int rc)
{
    e[++idx] = {h[u], v, rc};
    h[u] = idx;
    e[++idx] = {h[v], u, rc};
    h[v] = idx;
}

void dfs(int p, int f, int t)
{
    if(!fr[p][f])
    {
        fr[p][t] = 0;
        return;
    }
    int ei = fr[p][f];
    int u = e[ei].v;
    dfs(u, t, f);
    fr[p][t] = ei;
    fr[u][t] = ei ^ 1;
    e[ei].col = e[ei ^ 1].col = t;
}

void solve()
{
    cin >> n;
    for (int i = 1; i <= 2 * n; i++)
    {
        h[i] = 0;
        for (int j = 1; j <= n; j++)
        {
            fr[i][j] = 0;
        }
    }
    idx = 1;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= n; j++)
        {
            int v;
            cin >> v;
            v += n;
            add(i, v, j);
            int ic = 1, vc = 1;
            while (fr[i][ic])
            {
                ic++;
            }
            while (fr[v][vc])
            {
                vc++;
            }
            if (ic < vc)
            {
                dfs(v, ic, vc);
            }
            if (ic > vc)
            {
                dfs(i, vc, ic);
            }
            int c = min(ic, vc);
            fr[i][c] = idx ^ 1;
            fr[v][c] = idx;
            e[idx].col = e[idx ^ 1].col = c;
        }
    }
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= n; j++)
        {
            ed[i][j] = e[fr[i][j]].rc;
        }
    }
    cout << n * (n - 1) / 2 << '\n';
    for (int i = 1; i < n; i++)
    {
        for (int j = i + 1; j <= n; j++)
        {
            cout << i << ' ' << ed[i][j] << ' ' << j << ' ' << ed[j][i] << '\n';
        }
    }
}

int main()
{
    int t;
    cin >> t;
    while (t--)
    {
        solve();
    }
    return 0;
}

```

:::

---

### 题解 5：题解：AT_abc317_g [ABC317G] Rearranging

- 作者：CatFromMars（UID 350270）
- 发布时间：2025-08-27 09:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ccxecdtg

我 Hall 定理怎么学的这么烂，我学。

对于每一列都有 $1\sim n$ 个，如果只要构造一列那么就是做一次左部点位 $n$ 个代表 $n$ 行，右部点 $n$ 个代表数，若第 $x$ 行存在数 $y$ 则 $x,y$ 连边，问题转化为能否将这张二分图找到 $m$ 个完美匹配。

看到完美匹配，想到 Hall 定理进行刻画。

Hall 定理的描述为：最大匹配数为 $V_l - \max\{|S| - |N(S)|\}$，$S$ 为左部点点集，$N(S)$ 为邻居集合，为可重集。若存在一组完美匹配则说明 $\forall S, |S|\le |N(S)|$。若进行多次完美匹配，每次匹配后删除匹配边， $|N(S)|$ 必然减小 $|S|$，匹配 $m$ 次后若仍有完美匹配则应该存在 $|N(S)| - (m - 1)|S|\ge |S|$ 即 $m|S|\le |N(S)|$。由此也可以知道无论如何删除匹配，对 $N(S)$ 和 $S$ 的影响都是一样的，所以求 $m$ 次二分图最大匹配即可。

代码很好写。
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 100;
vector <int> gra[N + 10];
int mat[N + 10], d[N + 10][N + 10];
bool vis[N + 10];
bool dfs(int u) {
	for(int i = 0; i < gra[u].size(); i++) {
		int v = gra[u][i];
		if(!d[u][v]) continue;
		if(vis[v]) continue;
		vis[v] = 1;
		if(!mat[v] || dfs(mat[v])) {
			mat[v] = u;
			return 1; 
		}
	}
	return 0;
}
int b[N + 10][N + 10], n, m;
bool err = 0;
void getmatch(int x) {
	for(int i = 0; i <= n; i++)
		mat[i] = 0;
	int ans = 0;
	for(int i = 1; i <= n; i++) {
		for(int j = 1; j <= n; j++) vis[j] = 0;
		ans += dfs(i);
	}
	if(ans < 0) {
		cout << "No\n";
		err = 1;
		return ;
	}
	for(int i = 1; i <= n; i++)
		b[i][x] = mat[i], d[mat[i]][i]--;
}

int main() {
	cin >> n >> m;
	for(int i = 1, x; i <= n; i++) {
		for(int j = 1; j <= m; j++) {
			cin >> x;
			d[x][i]++;
			gra[x].push_back(i);
		}
	}
	
	for(int i = 1; i <= m; i++) {
		getmatch(i);
		if(err) return 0;
	}
	cout << "Yes\n";
	for(int i = 1; i <= n; i++) {
		for(int j = 1; j <= m; j++)
			cout << b[i][j] << ' ';
		cout << '\n';
	}
}
```

---

### 题解 6：[ABC317G] Rearranging 题解

- 作者：SunnyYuan（UID 520333）
- 发布时间：2023-08-27 13:46
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/lirs2fok

借鉴了官方题解思路。

## 思路

首先我们要建立一个二分图。

对于输入的 $a_{i, j}$，我们可以连接 左侧的 $i$ 和 右侧的 $a_{i, j}$。

![](https://cdn.luogu.com.cn/upload/image_hosting/cqtder53.png)

比如样例 $1$：

注意：左边的 $1, 2, 3$ 和 右边的 $1, 2, 3$ 完全不一样，一个是行数，一个是数字。

![](https://cdn.luogu.com.cn/upload/image_hosting/4qzh8f73.png)

1. 那我们现在找出一组二分图的最大匹配，那么就代表对于固定的一列，第 $i$ 行的数字就可以确定了。

   比如上图中橙色的边，它们就是一组二分图的最大匹配，我们可以通过其知道对于一列，可以这么填：

$$
\begin{aligned}
1\\
3\\
2\\
\end{aligned}
$$

2. 我们将已经匹配的边删去，然后再跑下一次的二分图，构建下一列的数字。就这样执行 $m$ 遍，就可以做出答案。

   ![](https://cdn.luogu.com.cn/upload/image_hosting/zqiw3mq9.png)
    
   可以得到最大匹配，然后构建出这一列数字：


$$
\begin{aligned}
1\\
2\\
3\\
\end{aligned}
$$

3. 最后将这么多列数字按任意顺序输出就可以了。

$$
\begin{aligned}
\text{1 1}\\
\text{2 3}\\
\text{3 2}\\
\end{aligned}
$$

## 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 210, M = 40010, INF = 0x3f3f3f3f;

struct edge {
	int to, next, w;
} e[M];

int head[N], idx = 1;

void add(int u, int v, int w) {
	idx++, e[idx].to = v, e[idx].next = head[u], e[idx].w = w, head[u] = idx;
	idx++, e[idx].to = u, e[idx].next = head[v], e[idx].w = 0, head[v] = idx;
}

int S, T;
int n, m;
int q[N], hh, tt;
int d[N];
int ans[N][N];

bool bfs() {
	memset(d, 0, sizeof(d));
	hh = tt = 0;
	q[0] = S;
	d[S] = 1;

	while (hh <= tt) {
		int u = q[hh++];

		for (int i = head[u]; i; i = e[i].next) {
			int to = e[i].to;
			if ((!d[to]) && e[i].w) {
				d[to] = d[u] + 1;
				q[++tt] = to;
			}
		}
	}

	return d[T];
}

int dinic(int u, int limit) {
	if (u == T) return limit;

	int rest = limit;
	for (int i = head[u]; i && rest; i = e[i].next) {
		int to = e[i].to;
		if (d[to] == d[u] + 1 && e[i].w) {
			int k = dinic(to, min(rest, e[i].w));
			if (!k) d[to] = INF;
			rest -= k;
			e[i].w -= k;
			e[i ^ 1].w += k;
		}
	}
	return limit - rest;
}

int maxflow() {
	int ans = 0, flow = 0;
	while (bfs()) while (flow = dinic(S, INF)) ans += flow;
	return ans;
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	cin >> n >> m;
	S = 0, T = n << 1 | 1;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			int x;
			cin >> x;
			add(i, x + n, 1);
		}
	}
	int tmp = idx;
	for (int i = 1; i <= n; i++) add(S, i, 1), add(i + n, T, 1);

	for (int j = 1; j <= m; j++) {
		if (maxflow() != n) {
			cout << "No\n";
			return 0;
		}
		for (int i = 3; i <= tmp; i += 2) if (e[i].w == 1) {
			int u = e[i].to, v = e[i ^ 1].to;
			ans[u][j] = v - n;
			e[i].w = e[i ^ 1].w = 0;
		}
		for (int i = tmp + 2; i <= idx; i += 2) {
			if (e[i].w == 1) {
				e[i ^ 1].w = 1;
				e[i].w = 0;
			}
		}
	}
	cout << "Yes\n";
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			cout << ans[i][j] << ' ';
		}
		cout << '\n';
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc317_g [ABC317G] Rearranging

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2026-08-12 09:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tugkecd4

给个简洁的证明。

先简单讲一下思路。

不难发现每一列并无本质区别，这个时候你可能会想着，随便拎一个 $1$ 出来，然后想着怎么配对，但是这很难做。

看到配对想到建图，这个问题等价于找 $m$ 次完美匹配。

不难发现这个配对是行的编号跟值配对，因此是二分图。

处理出潜在可以配对的二元组，对于每个 $a_{i,j}$，连边 $(\operatorname{id}(a_{i,j}),i)$（$\operatorname{id}(x)$ 是 $x$ 的代表点的编号），得到的图中两边的点度数都是 $m$，也就是 $m$ 正则二分图。

:::info[Lemma]{open}
$k$ 正则二分图可以划分为 $k$ 组完美匹配。
:::

:::info[Proof]{open}
使用数学归纳法，显然 $1$ 正则二分图有完美匹配。

已知 $k-1$ 正则二分图有 $k-1$ 组完美匹配，往证 $k$ 则二分图有 $k$ 组完美匹配。

由 Hall 定理，显然 $k$ 正则二分图存在一组完美匹配，删去这组完美匹配中的边，不难发现图变为 $k-1$ 正则二分图，存在 $k-1$ 组完美匹配。

则原图存在 $k$ 组完美匹配，引理得证。
:::

所以原命题有解，由证明方式，显然你每次删掉一组完美匹配是正确的。

用匈牙利算法求完美匹配即可，$|E| = nm$，$|V|=2n$，复杂度为 $O(|E| |V| m) = O(n^2 m^2)$，可以通过。

:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
using un = unsigned;
using ll = long long;
using ull = unsigned long long;
using db = double;
using ldb = long double;
using lll = __int128;
using ulll = unsigned __int128;

const int N = 105, M = 205;
int n, m, a[N][N], e[M][M], col[M], ans[N][N];
bitset<M> vis;

void add(int u, int v) {
	++e[u][v], ++e[v][u];
}

bool dfs(int u) {
	vis[u] = 1;
	for (int v = 1; v <= n + n; ++v)
		if (e[u][v])
			if (!col[v]) {
				col[v] = u;
				col[u] = v;
				return 1;
			} else if (!vis[col[v]] && dfs(col[v])) {
				col[v] = u;
				col[u] = v;
				return 1;
			}
	return 0;
}

int main() {
	ios::sync_with_stdio(0), cin.tie(0);
	cout << "Yes\n";
	cin >> n >> m;
	for (int i = 1; i <= n; ++i)
		for (int j = 1; j <= m; ++j) {
			cin >> a[i][j];
			add(a[i][j] + n, i);
		}
	for (int i = 1; i <= m; ++i) {
		for (int j = 1; j <= n; ++j) {
			vis = 0;
			dfs(j);
		}
		for (int j = 1; j <= n; ++j) {
			ans[j][i] = col[j] - n;
			--e[j][col[j]], --e[col[j]][j];
		}
		fill(col, col + n + n + 1, 0);
	}
	for (int i = 1; i <= n; ++i)
		for (int j = 1; j <= m; ++j)
			cout << ans[i][j] << " \n"[j == m];
	return 0;
}
```
:::

---

### 题解 8：题解：AT_abc317_g [ABC317G] Rearranging

- 作者：dvsfanjo（UID 1198462）
- 发布时间：2026-08-03 14:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hyn0dgvj

## 思路

很容易想到贪心地填颜色，建一个二分图，将行作为一半，颜色作为另一半，由 $i$ 到 $a_{i,j}$ 连边，随后先跑一次二分图匹配，将每一行都匹配到一种颜色，随后将这些元素从二分图中删去，随后下一列继续这样做，做 $m$ 次，若其中有一列匹配的边数小于 $n$ 则不合法，退出。

## 证明

这个贪心是对的，一开始二分图中每一个点的度数都是 $m$，删除一次边会让所有点度数减一，即二分图任意时刻左侧度数等于右侧度数，此时是一个左右节点度数相等的正则二分图，此时任意一个点集 $S$ 的邻域 $N(S)$ 的大小都是一致的。

根据 Hall 定理在 $|N(S)|\le|S|$ 时存在完美匹配，而这个二分图显然符合。

## 实现

这里使用了网络流跑二分图匹配，每次删边要把正反边的流量清零，否则下次统计答案时不要因为正边流量为 $0$ 就当作答案，因为这会统计到之前的答案。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 10005;
int n, m, a[105][105], mp[105][105];
int s, t, idx, dis[maxn], cur[maxn], vis[maxn << 1], tag[maxn << 2];
struct edge {
    int u, v, r;
} e[maxn << 2]; 
vector <int> G[maxn];
inline void add_edge(int u, int v, int c) {
    G[u].push_back(idx);
    e[idx++] = edge{u, v, c};
    G[v].push_back(idx);
    e[idx++] = edge{v, u, 0};
    return;
} 
bool spfa() {
    list <int> que;
    memset(dis, 0x3f, sizeof dis);
    dis[s] = 0; que.push_back(s);
    while (que.size()) {
        int u = que.front();
        que.pop_front();
        if (u == t) return true;
        for (auto g : G[u]) {
            if (!e[g].r) continue;
            int v = e[g].v;
            if (dis[v] > dis[u] + 1) {
                dis[v] = dis[u] + 1;
                que.push_back(v);
            }
        }
    } 
	return false;
}
int dfs(int u, int lim) {
    if (u == t || !lim) return lim;
    int flow = 0;
    for (int &j = cur[u]; j < G[u].size(); j++) {
        int g = G[u][j], v = e[g].v, r = e[g].r;
        if (dis[u] + 1 != dis[v]) continue;
        int dlt = dfs(v, min(lim - flow, r));
        flow += dlt, e[g].r -= dlt, e[g ^ 1].r += dlt;
        if (flow == lim) break;
    } 
	return flow;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    cin >> n >> m, s = 0, t = n << 1 | 1;
    for (int i = 1; i <= n; i++) {
    	for (int j = 1; j <= m; j++) {
    		cin >> a[i][j];
    		add_edge(i, a[i][j] + n, 1);
		}
	}
	for (int i = 1; i <= n; i++) {
		add_edge(s, i, 1);
		add_edge(i + n, t, 1);
	}
	for (int j = 1; j <= m; j++) {
		int flow = 0;
		memset(dis, 0, sizeof dis);
		memset(vis, 0, sizeof vis);
		while (spfa()) {
			memset(cur, 0, sizeof cur);
			flow += dfs(s, 1e18);
		}
		if (flow != n) {
			cout << "No\n";
			return 0;
		}
		for (int i = 0; i < n * m * 2; i += 2) {
			if (tag[i]) continue;
			if (!e[i].r) {
				mp[e[i].u][j] = e[i].v - n, tag[i] = true;
				e[i].r = e[i ^ 1].r = 0;
			} else e[i].r = 1, e[i ^ 1].r = 0;
		}
		for (int i = n * m * 2; i < idx; i += 2) {
			e[i].r = 1, e[i ^ 1].r = 0;
		}
	}
	cout << "Yes\n";
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			cout << mp[i][j] << ' ';
		}
		cout << '\n';
	}
    return 0;
}
```

---

