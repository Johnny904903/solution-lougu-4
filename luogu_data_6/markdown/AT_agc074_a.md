# AT_agc074_a [AGC074A] Communicate Topological Order

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 贪心, 拓扑排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc074_a

## 题目描述

给定一个简单的有向无环图 $G$，有 $N$ 个顶点，编号为 $1$ 到 $N$。$G$ 有 $M$ 条边，第 $i$ 条边从顶点 $x_i$ 指向顶点 $y_i$。

一个排列 $P=(P_1,P_2,\ldots,P_N)$，如果满足以下条件，则称为**特殊排列**：

- 对于所有 $i=1,2,\cdots,M$，都有 $P_{x_i} < P_{y_i}$。

现在给定一个特殊排列 $P$。高桥和青木将用这个排列玩一个游戏。高桥知道排列 $P$ 的每一项的值，而青木只知道 $P$ 是特殊排列。且他们都知道图 $G$。高桥会选择 $P$ 中的一些项，并将这些项的位置和值告诉青木。请你计算，为了使青木能够确定 $P$ 的全部项，最少需要透露多少项的信息。

请解答 $T$ 组测试数据。

## 输入格式

输入从标准输入读入，格式如下：

> $T$   $case_1$   $case_2$   $\vdots$   $case_T$

每组测试数据格式如下：

> $N$   $M$  
> $x_1$   $y_1$  
> $x_2$   $y_2$  
> $\vdots$  
> $x_M$   $y_M$  
> $P_1$   $P_2$   \ldots   $P_N$

## 输出格式

输出共 $T$ 行，第 $t$ 行输出第 $t$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
3
5 4
3 4
4 1
3 1
5 2
5 4 1 2 3
4 0
4 2 1 3
10 15
6 2
8 5
4 9
7 10
3 7
5 6
8 9
3 5
5 2
8 2
3 9
5 9
10 2
3 2
7 4
8 9 2 6 4 5 3 1 10 7
```

### 样例输出 #1

```text
2
3
6
```

## 提示

### 样例解释 1

在第一组样例中，如果高桥告诉青木 $P_1=5, \; P_4=2$，那么青木就能确定全部的 $P$。并且，如果只告诉一项 $P$ 的信息，青木无法确定全部的 $P$。

### 约束条件

- $1 \leq T \leq 10^4$
- $1 \leq N \leq 2 \times 10^5$
- $0 \leq M \leq 2 \times 10^5$
- $1 \leq x_i, y_i \leq N$
- 给定的图 $G$ 是一个简单有向无环图
- $1 \leq P_i \leq N$
- $P_1, P_2, \ldots, P_N$ 互不相同
- $P_{x_i} < P_{y_i}$
- 所有测试数据中 $N$ 的总和不超过 $2 \times 10^5$
- 所有测试数据中 $M$ 的总和不超过 $2 \times 10^5$
- 输入数据均为整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：Solution：AT_agc074_a [AGC074A] Communicate Topological Order

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-11-11 15:38
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/wakqz4zm

如果 Takahashi 告诉 Aoki $P_a=b$，那么我们称点 $a$ 是**确定的**。题目中给出的 $P$ 相当于 $G$ 的一个拓扑序的逆排列。

考虑 Aoki 什么时候能唯一的确定 $P$。可以证明，一定存在一种最优解，满足在任意时刻都不存在两个还没有删掉的入度为 $0$ 且没有确定的点，显然这样的解一定是合法的。证明大概可以考虑做调整，如果存在这样的两个点 $u_1,u_2$，一定有一个点 $u_1$ 被后面的某个点 $v$ 限制现在必须取 $u_1$ 否则就来不及取 $v$，此时把确定 $v$ 改为确定 $u_2$ 不会更劣。

接下来考虑求答案，容易发现，一个点入度为 $0$ 的时刻一定形成一段区间，从入度变为 $0$ 开始，到这个点被删掉结束。那么上面的限制相当于区间两两不交，确定一个点相当于删掉这个点对应的区间，要求最大化保留的区间数，于是每次直接贪心选右端点最小的可选区间即可。

[Code.](https://atcoder.jp/contests/agc074/submissions/70484468)

---

### 题解 2：题解：AT_agc074_a [AGC074A] Communicate Topological Order

- 作者：Register_int（UID 406941）
- 发布时间：2025-11-13 17:20
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/r9hhjtsu

先把排列拍到 dag 上，那么所有边都是小连大。

设 $dp_i$ 表示：只考虑前 $i$ 个点，至多擦掉几个点的编号，还能全部还原。

对于点 $i$，我们有两种决策：

1. 直接开摆告诉你，答案是 $dp_{i-1}$。
2. 尝试不告诉你 $i$。如果 $i$ 有前驱，找到离他最近的这个前驱 $j$。那么 $j+1\sim i-1$ 没有关于 $i$ 的任何信息。所以除非告诉你这一段的所有点，排布方式始终是不确定的。所以只能全告诉你，答案是 $dp_j+1$。

直接做即可，答案为 $n-dp_n$。时间复杂度 $\mathcal{O}(n+m)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e5 + 10;

int T, n, m, U[MAXN], V[MAXN], p[MAXN];

int pre[MAXN], dp[MAXN];

int main() {
	for (scanf("%d", &T); T--; ) {
		scanf("%d%d", &n, &m);
		for (int i = 1; i <= m; i++) scanf("%d%d", &U[i], &V[i]);
		for (int i = 1; i <= n; i++) scanf("%d", &p[i]);
		for (int i = 1; i <= n; i++) pre[i] = 0;
		for (int i = 1; i <= m; i++) pre[p[V[i]]] = max(pre[p[V[i]]], p[U[i]]);
		for (int u = 1; u <= n; u++) dp[u] = max(dp[u - 1], dp[pre[u]] + 1);
		printf("%d\n", n - dp[n]);
	}
}
```

---

### 题解 3：题解：AT_agc074_a [AGC074A] Communicate Topological Order

- 作者：HermesShine（UID 1637425）
- 发布时间：2026-08-04 16:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/94jgfrnz

因为题目要求最小的提示数量，发现正向不好处理。

那么，考虑反向变形：求最大不提示数量设为 $cnt$ ，答案为 $n-cnt$。

所以，对于每一个节点 $i$，有二种情况：

1. 直接告诉你答案，继承 $i-1$ 的状态。
2. 不告诉你答案，那么如果它的前继 $j$，要使 $j$ 到达 $i$，那么就要告诉你 $j+1$ 到 $i-1$ 之间的所有数，所以 $dp_i=dp_j+1$。
## code
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 7;
int p[N], dp[N], u[N], v[N], maxi[N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    int T; cin >> T;
    while (T--) {
        int n, m;
        cin >> n >> m;
        memset(maxi, 0, sizeof maxi);
        for (int i = 1, x, y; i <= m; ++i) cin >> u[i] >> v[i];
        for (int i = 1; i <= n; ++i) cin >> p[i];
        for (int i = 1; i <= m; ++i) 
            maxi[p[v[i]]] = max(maxi[p[v[i]]], p[u[i]]);
        for (int i = 1; i <= n; ++i) 
            dp[i] = max(dp[i - 1], dp[maxi[i]] + 1);
        cout << n - dp[n] << '\n';
    }
    return 0;
}
```

---

### 题解 4：题解：AT_agc074_a [AGC074A] Communicate Topological Order

- 作者：paulpao（UID 717437）
- 发布时间：2026-05-27 17:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qp1w8q5s

:::info[Hint]
从每个数的角度入手，依次插入 $1,2,\dots,n$ 考虑 DP。
:::

:::success[Solution]
我们从排列中每个数的角度入手，把每个数对应的点依次插入 DAG 中，对于满足 $p_x=i$ 所的点，我们令 $q_i=x$。接下来，我们考虑标号是 $p_i$ 的图而非标号是 $i$ 的图。

定义 $dp_i$ 表示插入前 $i$ 个点后，最多可以不告诉青木几个点，使她仍然能确定目前整张图上所有数。考虑转移，分成两种情况。

- 直接告诉，这种情况答案就是 $dp_{i-1}$。
- 不告诉，那么青木就要自己推，那么我们考虑另一个点 $j$，使得 $j$ 可以到达 $i$。那么显然 $j<i$。这种情况下，我们就一定需要确认 $i-1$ 到 $j+1$ 之间的所有数。那么 $dp_{i}=dp_j+1$，因为中间的所有数都必须告诉，只能省一个 $i$。

考虑一下为什么，我们不用管乱七八糟的图结构。一方面，如果确定了 $i-1$ 到 $j+1$ 之间的所有数，那么由于我们是从 $j$ 转移过来的，所以 $[1,i-1]$ 中的数都确认了，那么最后一个点自然就是 $i$ 了。

另一方面，如果有一个点 $k\in [j+1,i-1]$ 没有确认，那么 $i$ 那个位置也可以是 $k$，无法唯一确定！所以要确认这些数。

最后，我们显然希望 $j$ 尽可能大，这样有更少的数会进入一定要被确定的区间，所以预处理每个 $i$ 对应的 $j$ 的时候要取 $\max$。

[Code](https://atcoder.jp/contests/agc074/submissions/76165389)
:::

---

