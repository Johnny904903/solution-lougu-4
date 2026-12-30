# AT_abc030_d [ABC030D] へんてこ辞書

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc030_d

## 题目描述

ミカミ君正在使用一本可疑的英语单词本。这本单词本中包含了 $N$ 个单词的释义，对于第 $i$ 个单词的解释，仅仅写着“与单词 $b_i$ 意思相同”。这里，我们将第 $i$ 个单词称为单词 $i$。

由于ミカミ君还一个英语单词都不认识，所以当他想要查找单词 $i$ 的意思时，他会去查找单词 $b_i$ 的意思。ミカミ君很认真，即使之前已经查过的单词，他也会继续按照同样的方法查找。

然而遗憾的是，这本单词本中并没有写明任何单词的实际含义，因此他始终无法得知单词的真正意思。

每当ミカミ君尝试查找某个单词 $i$，并根据单词本去查找单词 $b_i$ 时，记为一步操作。

请问，当ミカミ君从单词 $a$ 开始查找，经过 $k$ 步操作后，他正在查找的是哪一个单词？

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $a$
>
> $k$
>
> $b_1$ $b_2$ … $b_N$

- 第 $1$ 行包含两个用空格分隔的整数，分别表示单词的数量 $N\ (2 \leq N \leq 10^5)$ 和ミカミ君最初要查找的单词编号 $a\ (1 \leq a \leq N)$。
- 第 $2$ 行包含一个整数 $k\ (1 \leq k \leq 10^{100000})$，表示查找的步数。
- 第 $3$ 行包含 $N$ 个用空格分隔的整数 $b_1, b_2, \ldots, b_N$，表示每个单词的解释。
- 保证 $1 \leq b_i \leq N$ 且 $b_i \neq i\ (1 \leq i \leq N)$。

## 输出格式

输出ミカミ君从单词 $a$ 开始查找，经过 $k$ 步操作后，正在查找的单词编号。输出应为一行，并以换行符结尾。

## 样例

### 样例输入 #1

```text
6 4
5
2 3 1 2 6 5
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
4 1
100000000000000000000
2 3 4 1
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
8 1
1
2 3 4 5 3 2 4 5
```

### 样例输出 #3

```text
2
```

## 提示

## 部分分

本题设置了部分分。

- 若能正确解决 $k \leq 10^{18}$ 的数据集，则可获得 $50$ 分。

## 样例解释 1

ミカミ君在每一步的查找过程如下：

第 $1$ 步，为了查找单词 $4$ 的意思，去查找单词 $2$。

第 $2$ 步，为了查找单词 $2$ 的意思，去查找单词 $3$。

第 $3$ 步，为了查找单词 $3$ 的意思，去查找单词 $1$。

第 $4$ 步，为了查找单词 $1$ 的意思，去查找单词 $2$。

第 $5$ 步，为了查找单词 $2$ 的意思，去查找单词 $3$。

因此，经过 $5$ 步后，ミカミ君正在查找单词 $3$。

## 样例解释 2

$k$ 可能会非常大。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_abc030_d [ABC030D] へんてこ辞書

- 作者：mumu410（UID 1947419）
- 发布时间：2026-09-15 17:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uev45tjq

# [ABC030D] へんてこ辞書 题解

## 题目大意

有一本「奇怪的字典」，里面有 $N$ 个单词，编号 $1 \sim N$。
每个单词 $i$ 都有一个「下一个单词」 $b_i$（即 $i \to b_i$ 有一条有向边）。

你从单词 $a$ 开始，按照字典的指向连续查 $k$ 次（每次查当前单词指向的下一个单词），问第 $k$ 次后你停在了哪个单词上。

- $1 \le N \le 10^5$
- $k$ 是一个长度不超过 $10^5$ 的十进制非负整数（非常大！）

---

## 思路分析

### 1. 观察图的结构

每个点**只有一条出边**，这种图叫做**功能图**。
从任意点出发，路径一定是这样的：

```
起点 → 点 → 点 → …… → 环入口 → 在环里无限绕圈
```

也就是说，路径分为两段：

| 部分 | 说明 |
|------|------|
| **尾巴** | 从起点到第一次进入环，长度为 `pre_len` |
| **环** | 进入后永远在环里转，长度为 `cycle_len` |

举个例子：

```
1 → 2 → 3 → 4 → 5
         ↑       |
         ← ← ← ←
```

从 1 出发：1→2→3→4→5→4→5→4→5……
- 尾巴：1→2→3（3 步，pre_len = 3）
- 环：4↔5（长度 2，cycle_len = 2）

### 2. 大步数怎么办？

$k$ 可以大到 $10^{100000}$，显然不能一步一步走。

分两种情况讨论：

- **$k \le \text{pre\_len}$**：还没进环就到了，直接模拟走 $k$ 步
- **$k > \text{pre\_len}$**：先走 `pre_len` 步进入环，剩下的步数在环里绕

绕环的部分：每 `cycle_len` 步回到原点，所以只需要走

$$ (k - \text{pre\_len}) \bmod \text{cycle\_len} $$

步。

### 3. 怎么找 `pre_len` 和 `cycle_len`？

从起点 $a$ 出发 DFS（或 while 循环），用一个数组 `dist[i]` 记录从起点到 $i$ 的步数。

- 如果走到一个**之前没访问过**的点，记录步数，继续走
- 如果走到一个**已经访问过**的点 `pos`：
  - 说明第一次遇到环
  - `pre_len = dist[pos]`（从起点到环入口的步数）
  - `cycle_len = 当前步数 - dist[pos]`（环的长度）

### 4. 大整数 $k$ 怎么取模？

$k$ 是字符串，长度可达 $10^5$。

计算 $k \bmod \text{cycle\_len}$ 时，利用模运算性质逐位处理：

```cpp
r = 0;
for (char c : k_str)
    r = (r * 10 + (c - '0')) % cycle_len;
```

然后算剩余步数：

```cpp
r = (r - pre_len % cycle_len + cycle_len) % cycle_len;
```

### 5. 边界情况

| 情况 | 处理 |
|------|------|
| 自环（$i \to i$） | `cycle_len` 可能为 0，要设为 1 |
| $k$ 比较小 | 长度 ≤ 18 时可以直接 `stoll` 转成 `long long` 比较 |
| 起点就在环上 | `pre_len = 0`，公式依然成立 |

---

## AC 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 100000 + 5;

int b[N];
int dist[N];
int pre_len, cycle_len;

void dfs(int pos, int step) {
    if (dist[pos] != -1) {
        pre_len = dist[pos];
        cycle_len = step - dist[pos];
        return;
    }
    dist[pos] = step;
    dfs(b[pos], step + 1);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, a;
    string k_str;
    cin >> n >> a >> k_str;

    for (int i = 1; i <= n; i++) {
        cin >> b[i];
        dist[i] = -1;
    }

    dfs(a, 0);

    if (cycle_len == 0) cycle_len = 1;

    // 判断 k 是否小于 pre_len（k 较小的情况）
    bool small = false;
    long long k_val = 0;
    if (k_str.size() <= 18) {
        k_val = stoll(k_str);
        if (k_val < pre_len) small = true;
    }

    if (small) {
        // 直接模拟
        int cur = a;
        for (long long i = 0; i < k_val; i++) {
            cur = b[cur];
        }
        cout << cur << '\n';
    } else {
        // 先走到环入口
        long long r = 0;
        for (char c : k_str) {
            r = (r * 10 + (c - '0')) % cycle_len;
        }
        r = (r - pre_len % cycle_len + cycle_len) % cycle_len;

        int cur = a;
        for (int i = 0; i < pre_len; i++) {
            cur = b[cur];
        }
        for (int i = 0; i < r; i++) {
            cur = b[cur];
        }
        cout << cur << '\n';
    }

    return 0;
}
```

---

## 复杂度分析

| 项目 | 复杂度 |
|------|--------|
| 时间 | $O(N + |k|)$，$|k|$ 是 $k$ 的字符串长度 |
| 空间 | $O(N)$ |

---

## 总结

这道题是**功能图 + 大步数取模**的经典模型：

1. 每个点出度为 1 → 路径一定是「尾巴 + 环」
2. 大步数 → 进环后取模
3. 超大 $k$ → 字符串逐位取模

掌握这个套路后，类似题目（比如求第 $k$ 次操作后状态）都可以用同样的方法解决。

---

*本蒟蒻第一篇题解，多多关照~*

---

### 题解 2：题解：AT_abc030_d [ABC030D] へんてこ辞書

- 作者：_ckx_（UID 1078491）
- 发布时间：2024-06-24 11:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3srnk669

## 题目大意

给定一张有向图，求从 $a$ 点遍历 $k$ 次所到达的点。

每个点有且仅有有一条出边，无自环。

## 分析

因为每个点都有一条出边，所以这张图中必定存在至少一个环。

所以我们只需要 DFS 找到距离 $a$ 最近的一个环，通过取模就可以大大减少遍历次数。

### 一些细节

将所有下标 $-1$ 可以方便取模。

由于 $k$ 很大，我们可以先用 `string` 来存，计算出环长后，转化成整数的过程中不断模环长就行了。

当 $k$ 比较小时，可以直接暴力走，比如当 $k \le 10^5$ 时，不会超时，还能省略掉走 $k$ 步还到不了环的情况（因为 $n \le 10^5$）。

`int stoi(str)`：将 `string` 类型转化成 `int` 类型。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int N = 1e5 + 10;
int b[N] ,dis[N];

int dfs(int u)
{
	if (dis[b[u]] != -1)
	{
		return u; //搜过了就返回最后的节点 
	}
	dis[b[u]] = dis[u] + 1;
	return dfs(b[u]);
}

int main()
{
	int n ,a;
	string s;
	cin >> n >> a >> s;
	a--; //方便取模 
	int len = s.size();
	
	for (int i = 0;i < n;i++)
	{
		scanf("%d",&b[i]);
		b[i]--; //同上 
	}
	
	//如果小于等于1e5就直接暴力 
	if (len <= 5)
	{
		int ans = a;
		int k = stoi(s);
		while (k--)
		{
			ans = b[ans];
		}
		printf("%d\n",ans + 1); //别忘了+1 
		return 0;
	}
	
	memset(dis ,-1 ,sizeof(dis));
	dis[a] = 0;
	int pos = dfs(a);
	
	int rlen = dis[pos] - dis[b[pos]] + 1; //计算环的长度 
	
	int k = 0;
	for (int i = 0;i < len;i++)
	{
		k = (k * 10 + s[i] - '0') % rlen; //边转边模 
	}
	
	k = ((k - dis[b[pos]]) % rlen + rlen) % rlen; //减去a到入环点的距离，取非负整数 
	
	int ans = b[pos];
	for (int i = 0;i < k;i++) //暴力找最终答案 
	{
		ans = b[ans];
	}
	printf("%d\n",ans + 1); //别忘了+1 
	
	return 0;
}
```

---

### 题解 3：题解：AT_abc030_d [ABC030D] へんてこ辞書

- 作者：残阳如血（UID 726139）
- 发布时间：2025-02-07 20:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pdsluhr5

### $\textbf{Description}$
给定一张每个点出度为 $1$ 的简单图，点数为 $n$。

求从点 $s$ 出发，经过 $k$ 条边后到达的点的编号。

$2\le n \le 10^5$，$1\le s\le n$，$1\le k\le10^{10^{5}}$。
### $\textbf{Solution}$
$k$ 如此大，一步一步枚举肯定是不现实的。

发现 $n\le10^5$，则图中**极有可能**存在一个可以由 $s$ 到达的环，如此大的 $k$ 只是在环里绕来绕去。

当然，如果 $k$ 非常小，则可能不存在环，但是此时直接模拟即可（详见代码）。

---

下面讨论图中存在环的情况。

如何找到一个环呢？考虑使用 DFS。

具体地，从 $s$ 开始 DFS，同时标记下每个点是否被访问。当第二次遍历到一个点 $u$ 时，这个点就是环上的点。

同时记录下遍历到点的顺序，从最后倒着回到第一次访问到 $u$ 时，这段区间就是环。

```cpp
// nodes 记录遍历到的点的顺序
// dis 记录 s->u 的距离（下面要用），开始赋特殊值，可用于判重
// ed 记录上文提到的访问两次的点
// cnt 记录当前访问了几个点
void dfs(int u, int f) {
	nodes[++cnt] = u;
	dis[u] = dis[f] + 1;
	for (auto v : g[u]) {
		if (flag) return ;
		if (dis[v] != INF) { // 环
			ed = v;
			flag = true; // 标记，直接一路返回主函数
			return ;
		}
		dfs(v, u);
	}
	if (flag) return ;
	--cnt; // 回溯
}
```

以样例 1 为例，图如下：

![](https://cdn.luogu.com.cn/upload/image_hosting/sgk2nk07.png)

> P.S. $5,6$ 两点处于另外一个连通分量，故不考虑。

当遍历到点 $1$ 时，
$$
\begin{aligned}
\text{dis}&\gets\{4,2,3,1\}\\
\text{nodes}&\gets\{4,2,3,1\}\\
\text{cnt}&\gets4
\end{aligned}
$$

发现 $1$ 的后继为 $2$，而 $\text{dis}_2$ 已经有值了，故 $\text{ed}\gets2$。

在 $\text{nodes}$ 中找到 $2$，则
$$
\{4,\underlinesegment{2,3,1}\}
$$
下划线划起的一段就是循环节，长度 $l=3$。

```cpp
int id = -1; // nodes 中 ed 的位置
for (int i = 1; i <= cnt; ++i) // 遍历寻找
  if (nodes[i] == ed) {
    id = i;
    break;
  }

int len = cnt - id + 1; // 循环节长度
```

接下来直接求 $k\bmod l$ 吗？

不对。在进入环之前，我们会先经过一段不会重复的路径。

首先，进入 $\text{ed}$ 之前，我们会经过 $\text{dis}_\text{ed}-1$ 条边。

那么令 $k'=k-\text{dis}_\text{ed}+1$ 吗？

不对。假设 $k=3$，在上图中 $k'=0$。

在小学奥数中我们都学过，要让循环节第一位为 $1$，第二位为 $2$，……，最后一位为 $0$。

故可以发现令 $k'=k-\text{dis}_\text{ed}+2$ 即可。

（上面听起来很复杂，其实画个图找规律一下就可以发现了）

然后我们要求 $k'\bmod l=r$。

因为 $k$ 为高精度整数，其他部分都是单精度，那么可以将 $k'$ 拆分为 $k$ 和 $\text{dis}_\text{ed}-2$。

因为
$$
(a-b)\bmod m=(a\bmod m-b\bmod m)\bmod m
$$

所以 $k$ 可以按位拆分，不断迭代。

```cpp
lint mod(std::string a, lint b) { // 高精%单精
	lint res = 0;
	for (auto ch : a) res = (res * 10 + ch - '0') % b;
	return res;
}
```

最后输出 $\text{nodes}_{\text{id}+r-1}$（$\text{id}$ 意义见前文）。

当 $r=0$ 时，令 $r=l$ 即可。

> Q：为什么令 $r=l$？
> 
> A：在代码中，$l=\text{cnt}-\text{id}+1$，输出下标为 $\text{id}+r-1$，代入可得
> $$
> \begin{aligned}
> \text{id}+r-1&=\text{id}+l-1\\
> &=\text{id}+\text{cnt}-\text{id}+1-1\\
> &=\text{cnt}
> \end{aligned}
> $$
>
> 就是循环节最后一位的下标。

### $\textbf{Code}$

[record](https://atcoder.jp/contests/abc030/submissions/62480724)。

```cpp
#include <bits/stdc++.h>
using lint = long long;
const int N = 1e6 + 10;
const int INF = 0x3f3f3f3f;

std::string k;
std::vector<int> g[N];
int n, s;

bool flag;
int cnt, ed = -1, dis[N], nodes[N];
// dfn 记录遍历到的点

void dfs(int u, int f) {
	nodes[++cnt] = u;
	dis[u] = dis[f] + 1;
	for (auto v : g[u]) {
		if (flag) return ;
		if (dis[v] != INF) { // 环
			ed = v;
			flag = true;
			return ;
		}
		dfs(v, u);
	}
	if (flag) return ;
	--cnt;
}

lint mod(std::string a, lint b) {
	lint res = 0;
	for (auto ch : a) res = (res * 10 + ch - '0') % b;
	return res;
}

bool cmp(const std::string &a, const std::string &b) { // 返回 a<b 是否成立
	if (a.size() != b.size()) return a.size() < b.size();
	for (size_t i = 0; i < a.size(); ++i) {
		if (a[i] < b[i]) return true;
	}
	return false;
}

int main() {
	std::cin.tie(0)->sync_with_stdio(0);
	std::cin >> n >> s >> k;
	for (int u = 1, v; u <= n; ++u) {
		std::cin >> v;
		g[u].push_back(v);
	}
	memset(dis, 0x3f, sizeof(dis));
	dis[0] = 0;
	
	dfs(s, 0);
	
	//	 从 a 出发没有环，则 k 不可能很大，直接 DFS/ans 直接可以求出
	if (ed == -1 || (k.size() <= 10 && cmp(k, std::to_string(cnt))))
		return std::cout << nodes[stoi(k) + 1] << std::endl, 0;
	
	// 存在环, ed 就是环的起点，在 nodes 中找到 ed 就可确定长度
	int id = -1;
	for (int i = 1; i <= cnt; ++i)
		if (nodes[i] == ed) {
			id = i;
			break;
		}
	
	int len = cnt - id + 1;
	
	int r = (mod(k, len) - (dis[ed] - 2) % len + len) % len;
	
	if (r == 0) r = len; // r = 0 就取循环节中的最后一个
	
	std::cout << nodes[id + r - 1] << std::endl;
	
	return 0;
}
```

---

### 题解 4：题解：AT_abc030_d [ABC030D] へんてこ辞書

- 作者：ln001（UID 644963）
- 发布时间：2024-09-22 16:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5x5nyf5k

大水题，评不到绿。

对 $i$ 向 $b_i$ 连边，只需要从 $a$ 点开始走 $k$ 条边即可。其中考虑对环的部分进行优化，实现是典的。

要注意的是对于 $k$ 小于 $n$ 的情况，因为可能出现来不及进入环的情况，所以直接暴力搜索即可。

[Link](https://atcoder.jp/contests/abc030/submissions/58017671)

---

