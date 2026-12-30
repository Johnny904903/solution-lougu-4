# AT_arc030_3 [ARC030C] 有向グラフ

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc030_3

## 题目描述

有一个由 $n$ 个顶点和 $m$ 条边组成的有向图。$n$ 个顶点分别用 $1$ 到 $n$ 的不同整数编号。每个顶点上都写有一个从 `a` 到 `z` 的小写字母。

你可以从图中的任意一个顶点开始，并以任意顺序访问各个顶点，目的是恰好收集 $k$ 个字母。每个顶点可以被多次访问，如果该顶点上还有字母，可以在任意一次访问时收集该字母，但每个字母只能被收集一次。如果不需要，也可以选择不收集某些字母。

你觉得单纯收集字母太无聊了，所以想让收集到的 $k$ 个字母按收集顺序排列后，字典序最小。

请输出在满足上述条件下，按收集顺序排列的 $k$ 个字母的字典序最小的字符串。如果无法收集到恰好 $k$ 个字母，则输出 `-1`。

## 输入格式

输入通过标准输入给出，格式如下：

> $n$ $m$ $k$  
> $c_1$ $c_2$ … $c_n$  
> $a_1$ $b_1$  
> $a_2$ $b_2$  
> …  
> $a_m$ $b_m$

- 第 $1$ 行包含三个整数，分别表示图的顶点数 $n\ (1\leq n\leq 300)$、边数 $m\ (0\leq m\leq 1000)$ 和需要收集的字母数 $k\ (1\leq k\leq n)$。
- 第 $2$ 行包含 $n$ 个小写字母 $c_i$，第 $i$ 个字母表示顶点 $i$ 上写的字母，字母之间用空格分隔。
- 第 $3$ 行到第 $m+2$ 行，每行包含两个整数 $a_i$ 和 $b_i\ (1\leq a_i,b_i\leq n)$，表示第 $i$ 条有向边从 $a_i$ 指向 $b_i$。
- 图中不存在自环和重边，但可能存在反向边。图不一定连通。

## 输出格式

输出一行，表示按字典序最小收集顺序得到的 $k$ 个字母组成的字符串。如果无法收集到恰好 $k$ 个字母，则输出 `-1`。最后请输出换行符。

## 样例

### 样例输入 #1

```text
4 4 3
a b b a
1 2
2 3
3 1
4 3
```

### 样例输出 #1

```text
aab
```

### 样例输入 #2

```text
5 4 4
d a b c a
1 2
2 3
3 4
2 5
```

### 样例输出 #2

```text
dabc
```

### 样例输入 #3

```text
5 4 3
d a b c a
1 2
2 3
3 4
2 5
```

### 样例输出 #3

```text
abc
```

### 样例输入 #4

```text
3 0 2
a b c
```

### 样例输出 #4

```text
-1
```

## 提示

### 样例解释 1

下图展示了该输入输出样例的情况。可以依次经过顶点 $4 \to 3 \to 1 \to 2$，在顶点 $4$ 收集 `a`，在顶点 $1$ 收集 `a`，在顶点 $2$ 收集 `b`，这样收集到的字母按顺序排列字典序最小。  
![](/img/arc/030/Csample1.png)

### 样例解释 4

三个顶点都是孤立的，无论从哪个顶点开始，都无法恰好收集到 $2$ 个字母。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_arc030_3 [ARC030C] 有向グラフ

- 作者：Conan15（UID 565040）
- 发布时间：2025-02-17 16:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1x9h0eyh

题目看错被硬控 $5$ 分钟，注意每次到一个点可以不选择这个点上的字母。\
洛谷上怎么没有题解？~~太邪恶了。~~

首先显然，在同一个 SCC 内的点可以以任意顺序选择，且一定是**从小到大**选择，因此先对这张有向图跑 tarjan 求出**缩点**后的图，后文将其称为“新图”。\
容易求出 $s_i$ 表示新图中 $i$ 号点包含的字母集合。由于从小到大选择，直接存储字母集合排序后的字符串即可。\
设 $t_{i,j}$ 表示新图中 $i$ 号点选了前 $j$ 个字母的字符串，这也是好处理的。

观察到新图是一张 DAG，容易想到**拓扑排序 DP**。\
设 $dp_{i,j}$ 表示新图到 $i$ 号点，选了 $j$ 个字符的字典序最小的字符串。\
在新图 DAG 上跑拓扑排序，然后每次枚举下一个点选择几个字符放入答案即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 315, M = 2015;
int n, m, k;
char a[N];
int h[N], e[M], ne[M], idx = 0;
void add(int a, int b) { e[idx] = b, ne[idx] = h[a], h[a] = idx++; }

int dfn[N], low[N], tot = 0;
int stk[N], top = 0;
bool in_stk[N];

int scc[N], cnt = 0;
void tarjan(int u) {
    dfn[u] = low[u] = ++tot;
    stk[++top] = u, in_stk[u] = 1;
    for (int i = h[u]; ~i; i = ne[i]) {
        int v = e[i];
        if (!dfn[v]) {
            tarjan(v);
            low[u] = min(low[u], low[v]);
        } else if (in_stk[v]) {
            low[u] = min(low[u], dfn[v]);
        }
    }
    if (dfn[u] == low[u]) {
        ++cnt;
        while (stk[top] != u) {
            int t = stk[top]; top--;
            scc[t] = cnt, in_stk[t] = 0;
        }
        int t = stk[top]; top--;
        scc[t] = cnt, in_stk[t] = 0;
    }
}

bool used[N][N];
vector<int> edge[N];
int in[N], sz[N];

string s[N], t[N][N];    // SCC 内有的字符集、SCC[i] 中前 j 小的字符集
string dp[N][N];    //到达 SCC[i]，有 j 个字符
bool vis[N];

queue<int> q;
void topsort() {
    for (int i = 1; i <= cnt; i++)
        if (!in[i]) q.push(i);
    while (q.size()) {
        int u = q.front(); q.pop();
        for (int v : edge[u]) {
            for (int i = 0; i <= k; i++) {
                if (dp[u][i].size() == 0) continue;
                if (dp[v][i].size() == 0) dp[v][i] = dp[u][i];  // 注意可以在一个 scc 内不选
                else dp[v][i] = min(dp[v][i], dp[u][i]);
                for (int j = 1; i + j <= k && j <= sz[v]; j++) {  //考虑在 scc[v] 加入 j 个字符
                    if (dp[v][i + j].size() == 0) dp[v][i + j] = dp[u][i] + t[v][j];
                    else dp[v][i + j] = min(dp[v][i + j], dp[u][i] + t[v][j]);
                }
            }
            if (!(--in[v])) q.push(v);
        }
    }
}

string ans;

int main() {
    scanf("%d%d%d", &n, &m, &k);
    for (int i = 1; i <= k + 5; i++) ans += 'z';    //ans = Max
    for (int i = 1; i <= n; i++) scanf(" %c", &a[i]), h[i] = -1;
    for (int i = 1, u, v; i <= m; i++) {
        scanf(" %d%d", &u, &v);
        add(u, v);
    }
    for (int i = 1; i <= n; i++)
        if (!dfn[i]) tarjan(i);

    for (int u = 1; u <= n; u++) {
        for (int i = h[u]; ~i; i = ne[i]) {
            int v = e[i];
            if (scc[v] == scc[u]) continue;
            if (used[scc[u]][scc[v]]) continue;
            used[scc[u]][scc[v]] = 1;
            edge[scc[u]].push_back(scc[v]), in[scc[v]]++;
        }
    }
    for (int i = 1; i <= n; i++) s[scc[i]] += a[i], sz[scc[i]]++;
    for (int i = 1; i <= cnt; i++) sort(s[i].begin(), s[i].end());
    for (int i = 1; i <= cnt; i++)
        for (int j = 1; j <= sz[i]; j++) dp[i][j] = t[i][j] = t[i][j - 1] + s[i][j - 1];    //初始化，即从本身 scc 出发
    topsort();
    for (int i = 1; i <= cnt; i++)
        if (dp[i][k].size() == k) ans = min(ans, dp[i][k]);
    if (ans.size() != k) puts("-1");
    else cout << ans << endl;
    return 0;
}
```

---

