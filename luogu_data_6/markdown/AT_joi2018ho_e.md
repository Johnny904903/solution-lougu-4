# AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 难度：省选/NOI−（difficulty=6）
- 标签：数学, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2018ho_e

## 题目描述

在 JOI 研究所里饲养着 $2^L$ 条毒蛇，每条毒蛇编号为 $0, 1, \ldots, 2^L - 1$。每条毒蛇的身体从头部开始被分为 $L$ 个部分，每个部分要么是蓝色，要么是红色。对于毒蛇 $i$，将 $i$ 用二进制表示为 $i = \sum_{k=1}^{L} c_k 2^{L-k}$（$0 \leq c_k \leq 1$）时：

- 若 $c_k = 0$，则毒蛇 $i$ 从头部数第 $k$ 个部分为蓝色；
- 若 $c_k = 1$，则毒蛇 $i$ 从头部数第 $k$ 个部分为红色。

每条毒蛇都有一个称为“毒性”的整数值，范围在 $0$ 到 $9$ 之间。给定一个由 `0` 到 `9` 组成、长度为 $2^L$ 的字符串 $S$，第 $i$ 个字符（$1 \leq i \leq 2^L$）表示毒蛇 $i-1$ 的毒性。

毒蛇们行动迅速，经常会从 JOI 研究所逃脱。每当有毒蛇逃脱时，周边居民会向研究所投诉。

你将得到 $Q$ 天的投诉信息。第 $d$ 天（$1 \leq d \leq Q$）的投诉信息用一个由 `0`、`1`、`?` 组成、长度为 $L$ 的字符串 $T_d$ 表示：

- $T_d$ 的第 $j$ 个字符（$1 \leq j \leq L$）为 `0` 时，表示第 $d$ 天逃脱的所有毒蛇从头部数第 $j$ 个部分为蓝色；
- $T_d$ 的第 $j$ 个字符为 `1` 时，表示第 $d$ 天逃脱的所有毒蛇从头部数第 $j$ 个部分为红色；
- $T_d$ 的第 $j$ 个字符为 `?` 时，表示居民未能提供该部分的信息。

所有投诉信息都是准确的。当天逃脱的毒蛇会被研究所工作人员当天抓回，之后不会再次逃脱。

为了评估毒蛇逃脱带来的风险，JOI 研究所的 K 理事长希望知道每天可能逃脱的毒蛇的毒性总和。你的任务是，根据 $Q$ 天的投诉信息，编写程序计算每天可能逃脱的毒蛇的毒性总和。

## 输入格式

从标准输入读取以下内容。

- 第 $1$ 行包含两个整数 $L, Q$，用空格分隔，分别表示毒蛇身体部分的数量和投诉天数。
- 第 $2$ 行包含一个长度为 $2^L$ 的字符串 $S$，表示每条毒蛇的毒性。
- 接下来的 $Q$ 行，第 $d$ 行（$1 \leq d \leq Q$）包含一个长度为 $L$ 的字符串 $T_d$，表示第 $d$ 天的投诉信息。

## 输出格式

输出 $Q$ 行。第 $d$ 行输出第 $d$ 天可能逃脱的毒蛇的毒性总和。

## 样例

### 样例输入 #1

```text
3 5
12345678
000
0??
1?0
?11
???
```

### 样例输出 #1

```text
1
10
12
12
36
```

### 样例输入 #2

```text
4 8
3141592653589793
0101
?01?
??1?
?0??
1?00
01?1
??10
????
```

### 样例输出 #2

```text
9
18
38
30
14
15
20
80
```

## 提示

## 任务

给定毒蛇毒性字符串 $S$ 和 $Q$ 天的投诉信息，计算每天可能逃脱的毒蛇的毒性总和。

注意内存限制较小。

## 限制

所有输入数据满足以下条件：

- $1 \leq L \leq 20$。
- $1 \leq Q \leq 1\,000\,000$。
- $S$ 是长度为 $2^L$ 的字符串。
- $S$ 仅包含 `0` 到 `9` 的字符。
- $T_d$ 是长度为 $L$ 的字符串（$1 \leq d \leq Q$）。
- $T_d$ 仅包含 `0`、`1`、`?` 字符（$1 \leq d \leq Q$）。

## 子任务

### 子任务 1 [5 分]

满足以下条件：

- $L \leq 10$。
- $Q \leq 1\,000$。

### 子任务 2 [7 分]

- 满足 $L \leq 10$。

### 子任务 3 [10 分]

- 满足 $L \leq 13$。

### 子任务 4 [53 分]

- 满足 $Q \leq 50\,000$。

### 子任务 5 [25 分]

- 无额外限制。

## 样例解释 1

在此输入样例中，$L = 3$。毒蛇被分为 $3$ 个部分，共有 $2^3 = 8$ 条毒蛇。投诉持续 $5$ 天。

- 第 $1$ 天可能逃脱的毒蛇只有毒蛇 $0$，毒性总和为 $1$。
- 第 $2$ 天可能逃脱的毒蛇为毒蛇 $0, 1, 2, 3$，毒性总和为 $10$。
- 第 $3$ 天可能逃脱的毒蛇为毒蛇 $4, 6$，毒性总和为 $12$。
- 第 $4$ 天可能逃脱的毒蛇为毒蛇 $3, 7$，毒性总和为 $12$。
- 第 $5$ 天可能逃脱的毒蛇为毒蛇 $0, 1, 2, 3, 4, 5, 6, 7$，毒性总和为 $36$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：毒蛇の脱走 (Snake Escaping) 题解

- 作者：童年的小翼龙（UID 522885）
- 发布时间：2023-09-26 10:14
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/cnf6iggh

### 题意

给你 $2^L$ 个长为 $L$ 的 $0/1$ 串，第 $i$ 个串为 $i$ 的二进制表达，每个串有权值 $a_i$。$q$ 次询问，每次给你一个长为 $L$ 的串，其由 $0/1/?$ 构成。求将 $?$ 换成任意的 $0/1$ 之后，所有 可能与给定的询问串相同的串 的权值之和。 

### 题解

本文中的 $\&,|$ 分别表示二进制与运算，二进制或运算。

考虑一个给定的询问串。

记 $cnt_0,cnt_1,cnt_2$ 分别表示 $0,1,?$ 在询问串的个数，$all_0,all_1,all_2$ 表示询问串中 $0,1,?$ 的位置，如 $L=3$，询问串为 $01?$，则 $all_0=100,all_1=010,all_2=001$。由于 $cnt_0+cnt_1+cnt_2\le 20$，所以 $\min\{cnt_0 , cnt_1 , cnt_2\} \le 6$，对这三种情况分类讨论。

- 若 $cnt_2\le 6$

  直接暴力枚举每一个 $?$ 填什么，给总答案加上对应的 $0/1$ 串的权值。时间复杂度 $O(2^{cnt_2})$。

- 若 $cnt_0\le 6$

  记 $f1_i=\sum_{i|j=j}a_j$。此时：

  - 若 $cnt_0=0$，则答案为 $f1_{all_1}$。
  - 若 $cnt_0=1$，则答案为 $f1_{all_1}-f1_{all_1|all_0}$，即用钦定 $all_1$ 的所有位置填 $1$ 的方案数减去本来是 $0$ 的位置填了 $1$ 的方案数。

  这启示我们考虑容斥，用钦定 $all_1$ 的位置填 $1$ 的方案数，减去 $all_0$ 的位置填了 $1$ 的方案数。因为 $cnt_0\le 6$ 所以直接枚举哪些本来是 $0$ 的位置填了 $1$ 即可，即枚举 $all_0$  的子集。即答案为：
  $$
  \sum_{i|all_0=all_0,popcount(i)\&1=0} f1_{all_1|i}-\sum_{i|all_0=all_0,popcount(i)\&1=1}f1_{all_1|i}
  $$
  时间复杂度 $O(2^{cnt_0})$。

- 若 $cnt_1\le 6$

  同 $cnt_0\le 6$，记 $f0_i\sum_{j|i=i}a_j$ ，即 $f0_i$ 表示所有串 $j$ 满足其所有 $0$ 的位置构成的集合是 $i$ 中 $0$ 的位置构成的集合的超集的串 $j$ 的权值和，则答案为：
  $$
  \sum_{i|all_1=all_1,popcount(i)\&1=0} f0_{all_0|i}-\sum_{i|all_1=all_1,popcount(i)\&1=1}f0_{all_0|i}
  $$
  时间复杂度 $O(2^{cnt_1})$。

综上所述，单次询问的时间复杂度为 $O(2^{\lfloor\frac{L}{3}\rfloor})$，考虑上述的 $f0,f1$ 实际上就是一个高维前缀和，预处理的时间复杂度为 $O(2^LL)$，所以总时间复杂度为 $O(2^LL+q2^{\lfloor\frac{L}{3}\rfloor})$，可以通过。

[AC 记录及 Code](https://atcoder.jp/contests/joi2018ho/submissions/45954278)。

---

### 题解 2：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：2huk（UID 748509）
- 发布时间：2025-10-10 17:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lt0m5ooz

如果 $T_d$ 中没有 $1$，那它要求的是子集和。高维前缀和即可。这相当于我们强制一些位 $\le 0$，剩下的位 $\le 1$。

否则，我们既需要强制一些位 $\le 0$，又需要强制另一些位 $\ge 1$，剩下位 $\le 1$。显然无法描述成前缀和的形式。

于是考虑容斥。令 $S=\{i_1,i_2,\dots,i_k\}$ 这些位是 $1$。枚举它的一个子集，强制这些位不合法，即：

$$
\sum_{T \in S} (-1)^{|S|-|T|} f(T)
$$

其中 $f(T)$ 表示把 $T$ 中位置的 $1$ 改成 $0$ 后，上面做法的答案。

这样的复杂度是 $2^{k}$，与 $1$ 的个数有关。如果 $1$ 很多就炸了……吗？

注意到 $0,1,?$ 中一定有一种字符出现次数 $\le 6$。因为 $3\times 6 < 20$。所以做法就有了：

- 如果 $?$ 的个数 $\le 6$：暴力。
- 否则如果 $1$ 的个数 $\le 6$：我们已经会了。
- 否则如果 $0$ 的个数 $\le 6$：和上面做法类似，子集和变为超集和，高维前缀和变为高维后缀和。

时间复杂度 $\mathcal O(L2^L + q \times 2^{\lfloor L / 3 \rfloor})$，其中 $L \le  20$。时间复杂度 $\mathcal O(2^L)$。

---

### 题解 3：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：NOI_Winner（UID 747900）
- 发布时间：2024-12-27 07:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4ay73xpp

双倍经验：[P7670 [JOI2018] Snake Escaping](https://www.luogu.com.cn/problem/P7670)。

先考虑暴力做法，我们枚举询问字符串所有可能的情况，直接统计答案。这种做法的时间复杂度为 $O(Q\cdot2^L)$ 。

考虑如何优化，注意到 $\texttt{0,1,?}$ 三种字符出现次数最少的最多只有 $\frac{n}{3}$ 个，因此我们可以对三种可能的最少的字符分别用不同方式处理。

1. 最少的字符为 $\texttt{?}$ ，直接用暴力方法即可。

2. 最少的字符为 $\texttt{1}$ ，我们将编号的每一位作为一个维度，预处理高维前缀和。查询时将 $\texttt{?}$ 的位置改为 $\texttt{1}$ ，并对 $\texttt{1}$ 的位置应用容斥原理即可。

3. 最少的字符为 $\texttt{0}$ ，同理，我们预处理高维后缀和，同样处理就行了。

时间复杂度降为 $O(Q\cdot2^\frac{n}{3})$ 。

具体实现方式请见代码：

```cpp
#include <iostream>

using namespace std;

const int maxl = 20, maxn = 1 << maxl;
int val[maxn + 5], s1[maxn + 5], s2[maxn + 5];
char str[maxn + 5];

void fwt1(int* a, int k)           //  预处理高维前缀和 
{
	if (!k)
		return;
	
	fwt1(a, k - 1); fwt1(a + (1 << (k - 1)), k - 1);
	for (int i = 0; i < 1 << (k - 1); ++i)
		a[i + (1 << (k - 1))] += a[i];
}

void fwt2(int* a, int k)           //  预处理高维后缀和 
{
	if (!k)
		return;
	
	fwt2(a, k - 1); fwt2(a + (1 << (k - 1)), k - 1);
	for (int i = 0; i < 1 << (k - 1); ++i)
		a[i] += a[i + (1 << (k - 1))];
}

inline int f(int x)
{
	return (x & 1) ? -1 : 1;
}

int main()
{
	ios_base::sync_with_stdio(false);
	cin.tie(nullptr);
	
	int k, q; cin >> k >> q;
	for (int i = 0; i < 1 << k; ++i)
	{
		char ch; cin >> ch;
		val[i] = ch - '0';
	}
	for (int i = 0; i < 1 << k; ++i)
		s1[i] = s2[i] = val[i];
	fwt1(s1, k); fwt2(s2, k);           //  预处理 
	
	while (q--)
	{
		cin >> str;
		int cnt0 = 0, cnt1 = 0;
		for (int i = 0; i < k; ++i)
			if ('0' == str[i])
				++cnt0;
			else if ('1' == str[i])
				++cnt1;
		if (k - cnt0 - cnt1 <= cnt0 && k - cnt0 - cnt1 <= cnt1)
		{
			int v1 = 0, v2 = 0;        //  最少的是 ? 
			for (int i = 0; i < k; ++i)
			{
				v1 <<= 1; v2 <<= 1;
				if ('?' == str[i])
					v2 |= 1;
				else if ('1' == str[i])
					v1 |= 1;
			}
			int ans = val[v1];
			for (int s = v2; s; s = (s - 1) & v2)
				ans += val[s | v1];    //  直接统计 
			cout << ans << endl;
		}
		else if (cnt1 <= cnt0)
		{
			int v1 = 0, v2 = 0;      //  最少的是 1 
			for (int i = 0; i < k; ++i)
			{
				v1 <<= 1; v2 <<= 1;
				if ('?' == str[i])
					v1 |= 1;
				else if ('1' == str[i]) 
					v2 |= 1;
			}
			int c = __builtin_popcount(v2), ans = s1[v1] * f(c);
			for (int s = v2; s; s = (s - 1) & v2)
				ans += s1[s | v1] * f(c - __builtin_popcount(s));  // 容斥原理
			cout << ans << endl;
		}
		else
		{
			int v1 = 0, v2 = 0;     // 最少的是 0 
			for (int i = 0; i < k; ++i)
			{
				v1 <<= 1; v2 <<= 1;
				if ('0' == str[i])
					v2 |= 1;
				else if ('1' == str[i])
					v1 |= 1;
			}
			int ans = s2[v1];
			for (int s = v2; s; s = (s - 1) & v2)
				ans += s2[s | v1] * f(__builtin_popcount(s));  //  容斥原理 
			cout << ans << endl;
		}
	}
	
	return 0;
}
```

---

### 题解 4：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：ZHR100102（UID 947153）
- 发布时间：2026-05-01 21:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tip1952a

[Blog](https://www.cnblogs.com/zhr0102/p/19963281)

被诈骗了。

省流版：根据鸽笼原理，注意到三种字符最小的重数 $\le 6$，所以对重数最少的字符 $2^k$ 枚举子集即可。时间复杂度 $O(n2^n + q2^k)$，其中 $k = 6$。

下面详细解释一下做法：
- 当 $\texttt{?}$ 的出现次数最少时，直接枚举每个问号具体取什么值，累加答案即可。
- 当 $\texttt{1}$ 的出现次数最少时，我们先把 $\texttt{?}$ 替换为 $\texttt{1}$，求得子集和后，发现有一部分 $\texttt{1}$ 变成了 $\texttt{0}$，而我们需要将这些“至少有一个 $\texttt{1}$ 被替换为 $\texttt{0}$”的方案权值去掉。这是求并集大小的形式，所以可以直接容斥，枚举哪些 $\texttt{1}$ 被替换为了 $\texttt{0}$，然后对替换完之后的二进制串求子集。求子集和可以使用 SOSDP 求。
- 当 $\texttt{0}$ 的出现次数最少时同理，子集和变为了超集和，替换的东西也相反，此处不再赘述。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef unsigned int uint;
typedef long double ldb;
using pi = pair<int, int>;
const int N = 20, V = (1 << 20);
int n, q, sm, a[V], sub[V], sup[V];
char c[N];
int pos[N], Scur, ans, S;

void dfs_Q(int step) {
	if(step == Scur) {
		ans += a[S];
		return;
	}
	dfs_Q(step + 1);
	S += (1 << pos[step]);
	dfs_Q(step + 1);
	S -= (1 << pos[step]);
}

void Brute_Q(int cntq) {
	Scur = ans = S = 0;
	for(int i = 0; i < n; i++) {
		if(c[i] == '1') S += (1 << i);
		else if(c[i] == '?') pos[Scur++] = i;
	}	
	dfs_Q(0);
	cout << ans << "\n";
}

void dfs_0(int step, int popc) {
	if(step == Scur) {
		if(popc) ans -= sup[S];
		else ans += sup[S];
		return;
	}
	dfs_0(step + 1, popc);
	S += (1 << pos[step]);
	dfs_0(step + 1, popc ^ 1);
	S -= (1 << pos[step]);
}

void Brute_0(int cnt0) {
	Scur = ans = S = 0;
	for(int i = 0; i < n; i++) {
		if(c[i] == '1') S += (1 << i);
		else if(c[i] == '0') pos[Scur++] = i;
	}	
	dfs_0(0, 0);
	cout << ans << "\n";
}

void dfs_1(int step, int popc) {
	if(step == Scur) {
		if(popc) ans -= sub[S];
		else ans += sub[S];
		return;
	}
	dfs_1(step + 1, popc ^ 1);
	S += (1 << pos[step]);
	dfs_1(step + 1, popc);
	S -= (1 << pos[step]);
}

void Brute_1(int cnt1) {
	Scur = ans = S = 0;
	for(int i = 0; i < n; i++) {
		if(c[i] == '?') S += (1 << i);
		else if(c[i] == '1') pos[Scur++] = i;
	}	
	dfs_1(0, 0);
	cout << ans << "\n";	
}

int main()
{
//	freopen("P7670.in", "r", stdin);
//	freopen("P7670.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    
    // Input
    cin >> n >> q;
    for(int i = 0; i < (1 << n); i++) {
    	char cx;
    	cin >> cx;
    	a[i] = cx - '0';
    	sub[i] = cx - '0';
    	sup[i] = cx - '0';
    	sm += cx - '0';
    }
    
    // Subset
    for(int i = 0; i < n; i++) {
    	for(int j = 0; j < (1 << n); j++) {
    		if((j >> i) & 1) {
    			sub[j] += sub[j ^ (1 << i)];
    		}
    	}
    }
    
    // Superset
    for(int i = 0; i < n; i++) {
    	for(int j = (1 << n) - 1; j >= 0; j--) {
    		if(((j >> i) & 1) == 0) {
    			sup[j] += sup[j ^ (1 << i)];
    		}
    	}
    }    
    
    // Query
    while(q--) {
    	int cnt0 = 0, cnt1 = 0, cntq = 0;
    	for(int i = n - 1; i >= 0; i--) {
    		cin >> c[i];
    		if(c[i] == '?') cntq++;
    		else if(c[i] == '0') cnt0++;
    		else cnt1++;
    	}
    	if(cntq <= 6) Brute_Q(cntq);
    	else if(cnt0 <= 6) Brute_0(cnt0);
    	else Brute_1(cnt1);
    }
    return 0;
}
```

---

### 题解 5：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-10-16 15:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lbu2qrhv

如果询问的 $\texttt{?}$ 很少，我们可以暴力枚举问号的取值计算。单次询问复杂度 $\mathcal O(2^{c_{\texttt{?}}}c_{\texttt{?}})$。

如果询问的 $\texttt{0}$ 很少，我们可以容斥。就是先把 $\texttt{0}$ 看成 $\texttt{?}$，计算所有可能的方案数，然后再看成 $\texttt{1}$，减掉看成 $\texttt{1}$ 的方案数。复杂度 $\mathcal O(2^{c_{\texttt{0}}}c_{\texttt{0}})$。预处理这个的方案数，做一下高维前缀和就好了。

如果询问的 $\texttt{1}$ 很少，也是同理的容斥。复杂度 $\mathcal O(2^{c_{\texttt{1}}}c_{\texttt{1}})$。

这些办法单写都过不去，但是由于 $L\leq 20$，所以 $\min\{c_{\texttt{0}},c_{\texttt{1}},c_{\texttt{?}}\}\leq 6$，那么我们就单次询问可以 $\mathcal O(2^{\min c}\min c)$ 回答了。这个复杂度是可以接受的。

---

### 题解 6：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：lucky_baizq（UID 755633）
- 发布时间：2025-10-11 07:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tdq611jv

- **E.[P7670 [JOI 2018 Final] 毒蛇越狱 / Snake Escaping - 洛谷](https://www.luogu.com.cn/problem/P7670)**

题意：有 $2^n$ 条蛇，每条蛇有一个毒性，有多次询问，每次询问一个长度为 $n$ 的串 $s$，字符串由 `0`、`1`、`?` 组成，你需要把 `?` 任意改为 `0` 或 `1`，求所有可以修改得到的串对应的蛇毒性的和是多少。

挺搞人的题目，据说当年 AT 机子上会被卡常。。。

考虑类似于根号分治一样的做法，设 `0` 的个数，`1` 的个数，`?` 的个数分别为 $a,b,c$，那么我们可以知道 $\min(a,b,c) \leq 6$，那么大力分讨：
- $c\leq 6$ 暴力枚举即可；
- $b\leq 6$ 考虑容斥，在 `1` 上巧算，先把所有 `1` 换成 `?`，这样清单就会成为一个仅由 `0` 和 `?` 构成的字符串 钦定 `1` 位置上 `1` 的个数，并且用类似于 FWT/FMT 的方式求出子集和，$ans(1) = ans(?) -ans(0)$ 容斥即可；
- $a\leq 6$ 同理。

复杂度 $O(q\times2^{\lfloor\frac{n}{3}\rfloor}+n\times 2^n)$。

Code：wyq是一个大佬，面向星琼，拜谢大佬！

```
#include<bits/stdc++.h>
using namespace std;
namespace IO {
    static const string name = "disinfect", suf_in = "in", suf_out = "out";
    static constexpr int S = (1 << 21), dgt = 2, ir = 1; char b[S], *p1 = b, *p2 = b, pb[S], *p = pb; void Fl() { fwrite(pb, 1, p - pb, stdout), p = pb; }
#define _r return *this
    struct Fr { bool _b(char c) { return c == ' ' || c == '\n' || c == '\r' || c == '\t'; } char gc() { if (p1 == p2) p2 = (p1 = b) + fread(b, 1, S, stdin); return p1 == p2 ? ' ' : *p1++; } template <class T> Fr &operator>>(T &x) { char c = gc(); T f = 1; for (x = 0; !isdigit(c);) { if(c == '-') f = -1; c = gc(); } while (isdigit(c)) x = (x * 10) + (c ^ 48), c = gc(); x *= f; _r; } Fr &operator>>(char *s) { int l = 0; char c; operator>>(c); for (; !_b(c); s[l++] = c, c = gc()) ; s[l] = '\0'; _r; } Fr &operator>>(string &s) { s = ""; char c = gc(); while(_b(c)) c = gc(); while(!_b(c)) s += c, c = gc(); _r; } Fr &operator>>(double &x) { double t = 1, s = 0; char c = gc(); for (x = 0; !isdigit(c); c = gc()) s = (c == '-'); for (; isdigit(c); c = gc()) x = x * 10 + (c - 48); if (c == '.') for (c = gc(); isdigit(c); c = gc()) x += (t /= 10.0) * (c - 48), s && (x = -x); _r; } Fr &operator>>(char &c) { do c = gc(); while (_b(c)); _r; } } cin;
    struct Fw { void pt(char c) { *p++ = c; if (p - pb == S) Fl(); } template <class T> Fw &operator<<(T x) { if (!x) { pt(48); _r; } x < 0 && (pt('-'), x = -x); int s[64], t = 0; while (x) s[++t] = x % 10, x /= 10; while (t) pt(s[t--] + 48); _r; } Fw &operator<<(char c) { pt(c); _r; } Fw &operator<<(const char *s) { operator<<((char *)s); _r; } Fw &operator<<(char *s) { int c = 0; while (s[c]) pt(s[c++]); _r; } Fw &operator<<(double x) { int k = 0; x < 0 && (pt('-'), x = -x), ir && (x += 5 * pow(10, -dgt - 1)), operator<<(int(x)), pt('.'), x -= int(x); while (k++ < dgt) pt(int(x *= 10) + 48), x -= int(x); _r; } Fw &operator<<(string s) { for(int i = 0; s[i] != '\0'; ++i) pt(s[i]); _r; } ~Fw() { Fl(); } } cout;
    struct fileIO { fileIO() { freopen((name + "." + suf_in).c_str(), "r", stdin), freopen((name + "." + suf_out).c_str(), "w", stdout); } } ;
};
#define cin IO::cin
#define cout IO::cout
const int N=21;

int f[1<<N],g[1<<N]; 

int p[1<<N];

int n,q,ans;

string s;

char c;

void fwt(int f[],int n){
	for(int i=1;i<=n;i*=2){
		for(int j=0;j<n;j+=i*2){
			for(int k=j;k<j+i;k++)
			f[k+i]+=f[k];
		}
	}
}

void fwt1(int f[],int n){
	for(int i=1;i<=n;i*=2){
		for(int j=0;j<n;j+=i*2){
			for(int k=j;k<j+i;k++)
			f[k]+=f[k+i];
		}
	}
}

void dfs2(int u,int k){
	if(u==n){
		ans+=p[k];return ;
	}
	if(s[u]=='?'){
		dfs2(u+1,k);
		dfs2(u+1,k+(1<<u));
	}
	if(s[u]=='1')dfs2(u+1,k+(1<<u));
	if(s[u]=='0')dfs2(u+1,k);
}

void dfs0(int u,int k,int o){
	if(u==n){
		ans+=g[k]*o;return ;
	}
	if(s[u]=='0'){
		dfs0(u+1,k,o);
		dfs0(u+1,k+(1<<u),-1*o);
	}
	if(s[u]=='1')dfs0(u+1,k+(1<<u),o);
	if(s[u]=='?')dfs0(u+1,k,o);
}

void dfs1(int u,int k,int o){
	if(u==n){
		ans+=f[k]*o;return ;
	}
	if(s[u]=='1'){
		dfs1(u+1,k,-1*o);
		dfs1(u+1,k+(1<<u),o);
	}
	if(s[u]=='0')dfs1(u+1,k,o);
	if(s[u]=='?')dfs1(u+1,k+(1<<u),o);
}

signed main() {
	cin>>n>>q;
	for(int i=0;i<(1<<n);i++){
		cin>>c; 
		p[i]=c-'0';f[i]=p[i];g[i]=p[i];
	}
	fwt(f,1<<n);fwt1(g,1<<n);
	while(q--){
		cin>>s;ans=0;
		reverse(s.begin(),s.end()); 
		int a=0,b=0,c=0;
		for(char c1:s){
			if(c1=='0')a++;
			else if(c1=='1')b++;
			else c++;
		}int mn=min({a,b,c});
		if(mn==c)dfs2(0,0);
		else if(mn==a)dfs0(0,0,1);
		else if(mn==b)dfs1(0,0,1);
		cout<<ans<<"\n";
	}
	return 0;
}
```

---

### 题解 7：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：Aurie（UID 999244）
- 发布时间：2025-07-21 15:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t5zasmj7

显然有一种方法，可以暴力枚举“?”是“$1$”还是“$0$”，然后统计上每一种结果，复杂度：$O(q2^{\operatorname{number\_of“?”}(S)})=O(q2^l)$。

但还有一种方法，预处理高位前缀和。对于一次只有“$0$”和“?”的询问，将“?”改为“$1$”，查询该位置的前缀和即可。如果同时有“$0$”、“$1$”、“?”可以把“$1$”当作“?”统计结果，此时多统计了很多为“$0$”的情况，通过容斥原理把“$0$”的情况都减去即可，复杂度：$O(l2^l+q2^{\operatorname{builtin\_popcount}(S)})=O(l2^l+q2^l)$。

以此类推还有一种方法，预处理高维后缀和。把“$0$”当作“$?$”……第二种方法反过来即可，复杂度：$O(l2^l+q2^{\operatorname{builtin\_popcount}(\overline{S})})=O(l2^l+q2^l)$。

可以发现上面三种做法都通过不了这道题，怎么办呢？平衡一下它们。

显然有：

$$\min\{\operatorname{number\_of“?”}(S),\operatorname{builtin\_popcount}(S),\operatorname{builtin\_popcount}(\overline{S})\} \le \lfloor\dfrac{l}{3}\rfloor=6$$

哪个方法最小用哪种方法，复杂度：$O(l2^l+q2^{\lfloor\dfrac{l}{3}\rfloor})$。

代码（粘一个火车头跑飞快）：

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace __FastIO
{
    static constexpr size_t BUFFER_SIZE = 1 << 18;
    struct InputHelper
    {
        char buf[BUFFER_SIZE];
        char *end, *cursor;
        bool ok;
        explicit InputHelper() : end(buf + BUFFER_SIZE), cursor(buf + BUFFER_SIZE), ok(true) {}
        static bool is_blank(char c) { return c == ' ' || c == '\t' || c == '\n' || c == '\r'; }
        static bool is_endline(char c) { return c == '\n' || c == EOF; }
        static InputHelper &get_instance()
        {
            static InputHelper in;
            return in;
        }
        void next() { cursor++; }
        InputHelper &set_bad() { return ok = false, *this; }
        template <class T, typename BinaryOperation>
        InputHelper &fill_integer(T &res, BinaryOperation op)
        {
            if (!isdigit(*cursor))
                return set_bad();
            res = op(T(0), *cursor - '0');
            size_t len = 1;
            while (isdigit(*(cursor + len)))
                res = op(res * 10, *(cursor + len++) - '0');
            cursor += len;
            return *this;
        }
        template <size_t BlockSize>
        void reserve()
        {
            size_t a = end - cursor;
            if (a >= BlockSize)
                return;
            if (a > 0)
                memmove(buf, cursor, a);
            cursor = buf;
            size_t b = a + fread(buf + a, 1, BUFFER_SIZE - a, stdin);
            if (b < BUFFER_SIZE)
            {
                end = buf + b;
                *end = EOF;
            }
        }
        const char &getchar_checked() { return reserve<1>(), *cursor; }
        const char &getchar_unchecked() const { return *cursor; }
        template <class T, typename enable_if<is_same<T, __int128_t>::value | (is_signed<T>::value & is_integral<T>::value)>::type * = nullptr>
        InputHelper &operator>>(T &num)
        {
            while (is_blank(getchar_checked()))
                next();
            reserve<40>();
            if (getchar_unchecked() != '-')
                return fill_integer(num, plus<T>());
            next();
            return fill_integer(num, minus<T>());
        }
        template <class T, typename enable_if<is_same<T, __uint128_t>::value | (is_unsigned<T>::value & is_integral<T>::value)>::type * = nullptr>
        InputHelper &operator>>(T &num)
        {
            while (is_blank(getchar_checked()))
                next();
            reserve<40>();
            return fill_integer(num, plus<T>());
        }
        template <class T, typename enable_if<is_same<T, __float128>::value | is_floating_point<T>::value>::type * = nullptr>
        InputHelper &operator>>(T &num)
        {
            bool neg = false, integer = false, decimal = false;
            while (is_blank(getchar_checked()))
                next();
            reserve<50>();
            if (getchar_unchecked() == '-')
            {
                neg = true;
                next();
            }
            if (!isdigit(getchar_unchecked()) && getchar_unchecked() != '.')
                return set_bad();
            if (isdigit(getchar_unchecked()))
            {
                integer = true;
                num = getchar_unchecked() - '0';
                while (next(), isdigit(getchar_unchecked()))
                    num = num * 10 + (getchar_unchecked() - '0');
            }
            if (getchar_unchecked() == '.')
            {
                if (next(), isdigit(getchar_unchecked()))
                {
                    if (!integer)
                        num = 0;
                    decimal = true;
                    T unit = 0.1;
                    num += unit * (getchar_unchecked() - '0');
                    while (next(), isdigit(getchar_unchecked()))
                        num += (unit *= 0.1) * (getchar_unchecked() - '0');
                }
            }
            if (!integer && !decimal)
                return set_bad();
            if (neg)
                num = -num;
            return *this;
        }
        InputHelper &operator>>(char &c)
        {
            while (is_blank(getchar_checked()))
                next();
            if (getchar_checked() == EOF)
                return set_bad();
            c = getchar_checked(), next();
            return *this;
        }
        InputHelper &operator>>(string &s)
        {
            while (is_blank(getchar_checked()))
                next();
            if (getchar_checked() == EOF)
                return set_bad();
            s.clear();
            do
            {
                s += getchar_checked();
                next();
            } while (!is_blank(getchar_checked()) && getchar_checked() != EOF);
            return *this;
        }
        explicit operator bool() { return ok; }
    };
    struct OutputHelper
    {
        char buf[BUFFER_SIZE], temp_buf[50];
        char *end, *cursor, *temp_dot, *temp_cursor;
        uint64_t float_reserve, float_ratio;
        explicit OutputHelper() : end(buf + BUFFER_SIZE), cursor(buf), temp_cursor(temp_buf)
        {
            set_precision(6);
        }
        ~OutputHelper() { flush(); }
        OutputHelper &flush() { return write(), fflush(stdout), *this; }
        static OutputHelper &get_instance()
        {
            static OutputHelper out;
            return out;
        }
        void set_precision(size_t prec)
        {
            float_reserve = prec;
            float_ratio = uint64_t(pow(10, prec));
            temp_dot = temp_buf + prec;
        }
        void putchar(const char &c)
        {
            if (cursor == end)
                write();
            *cursor++ = c;
        }
        void write() { fwrite(buf, 1, cursor - buf, stdout), cursor = buf; }
        template <size_t BlockSize>
        void reserve()
        {
            size_t a = end - cursor;
            if (a >= BlockSize)
                return;
            write();
        }
        template <class T, typename enable_if<is_same<T, __int128_t>::value | (is_signed<T>::value & is_integral<T>::value)>::type * = nullptr>
        OutputHelper &operator<<(T res)
        {
            reserve<40>();
            size_t len = 0;
            if (res >= 0)
            {
                do
                {
                    *(cursor + len++) = '0' + res % 10;
                    res /= 10;
                } while (res);
            }
            else
            {
                putchar('-');
                do
                {
                    *(cursor + len++) = '0' - res % 10;
                    res /= 10;
                } while (res);
            }
            for (int i = 0, j = len - 1; i < j;)
            {
                swap(*(cursor + i++), *(cursor + j--));
            }
            cursor += len;
            return *this;
        }
        template <class T, typename enable_if<is_same<T, __uint128_t>::value | (is_unsigned<T>::value & is_integral<T>::value)>::type * = nullptr>
        OutputHelper &operator<<(T res)
        {
            reserve<40>();
            size_t len = 0;
            do
            {
                *(cursor + len++) = '0' + res % 10;
                res /= 10;
            } while (res);
            for (int i = 0, j = len - 1; i < j;)
            {
                swap(*(cursor + i++), *(cursor + j--));
            }
            cursor += len;
            return *this;
        }
        template <class T, typename enable_if<is_same<T, __float128>::value | is_floating_point<T>::value>::type * = nullptr>
        OutputHelper &operator<<(T res)
        {
            if (res < 0)
            {
                putchar('-');
                return *this << -res;
            }
            res *= float_ratio;
            uint64_t integer = res;
            if (res - integer >= 0.5 - 1e-10)
                integer++;
            do
            {
                *temp_cursor++ = '0' + integer % 10;
                integer /= 10;
            } while (integer);
            if (temp_cursor > temp_dot)
            {
                do
                {
                    putchar(*--temp_cursor);
                } while (temp_cursor > temp_dot);
                putchar('.');
            }
            else
            {
                putchar('0');
                putchar('.');
                for (int i = temp_dot - temp_cursor; i--;)
                {
                    putchar('0');
                }
            }
            do
            {
                putchar(*--temp_cursor);
            } while (temp_cursor > temp_buf);
            return *this;
        }
        OutputHelper &operator<<(const char &res)
        {
            putchar(res);
            return *this;
        }
        OutputHelper &operator<<(const char *res)
        {
            while (res && *res)
                putchar(*res++);
            return *this;
        }
        OutputHelper &operator<<(const string &res) { return *this << res.data(); }
    };
}
template <typename T>
inline void _db(T x) { cerr << " [" << x << "]"; }
template <typename T, typename... Args>
inline void _db(T x, Args... temps) { _db(x), _db(temps...); }
#define de(...) cerr << " " << __FUNCTION__ << "(): line " << __LINE__ << " >  " << #__VA_ARGS__ << " =", _db(__VA_ARGS__), cerr << endl
// #define ONLINE_JUDGE
#ifdef ONLINE_JUDGE
#define cin __FastIO::InputHelper::get_instance()
#define cout __FastIO::OutputHelper::get_instance()
#define endl '\n'
#endif
#include <bits/stdc++.h>
using namespace std;
const int N = 2e6;
int n, q, a[N], top, sum[N], fsum[N];
string s;

int main() {
    cin >> top >> q;
    n  = 1 << top;
    cin >> s;
    
    for (int i = 0; i < n; i++) fsum[i] = sum[i] = a[i] = s[i] - '0';
    for (int i = 0; i < top; i++) {
        for (int S = 0; S < n; S++) {
            if ((S >> i) & 1) sum[S] += sum[S ^ (1 << i)];
        }
    }
    for (int i = 0; i < top; i++) {
        for (int S = n - 1; S >= 0; S--) {
            if (!((S >> i) & 1)) fsum[S] += fsum[S ^ (1 << i)];
        }
    }
    while (q--) {
        cin >> s;
        int cnt = 0, cnt1 = 0, cnt0 = 0;
        for (int i = 0; i < top; i++) {
            cnt <<= 1; cnt1 <<= 1; cnt0 <<= 1;
            if (s[i] == '?') cnt |= 1;
            else if (s[i] == '0') cnt0 |= 1;
            else cnt1 |= 1;
        }
        int ans = 0, x = __builtin_popcount(cnt), y = __builtin_popcount(cnt1), z = __builtin_popcount(cnt0);
        if (x <= y && x <= z) {
            for (int S = cnt; ; S = (S - 1) & cnt) {
                ans += a[S | cnt1];
                if (S == 0) break;
            }
        } else if (y < x && y < z) {
            ans = sum[cnt |= cnt1];
            for (int S = cnt1; S; S = (S - 1) & cnt1) {
                ans += (__builtin_popcount(S) & 1 ? -1 : 1) * sum[~S & cnt];
            }
        } else {
            ans = fsum[cnt1];
            for (int S = cnt0; S; S = (S - 1) & cnt0) {
                ans += (__builtin_popcount(S) & 1 ? -1 : 1) * fsum[S |  cnt1];
            }
        }
        cout << ans << endl;
    }
    return 0;
}
```

---

### 题解 8：这是蛇居然

- 作者：DateAL1we（UID 1059849）
- 发布时间：2026-09-26 22:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/16rs26as

看到这个串子就有高维前缀和的预感。

最笨的暴力大家应该都会，枚举每个 `?` 填 `0` 或 `1`，复杂度是 $O(2^L)$ 的。

接下来朝着高维前缀和去想，发现如果串中只有 `0` 和 `?` 是可以高维前缀和直接算的。（只有 `1` 和 `?` 同理）

于是我们想到，对于一个串，可以枚举每个 `1` 变为 `?` 或 `0`，就变成了上述的情况。然后算高维前缀和，并进行容斥。但是它也是 $O(2^L)$ 的。

这个做法对于 `0` 是同理的，因为串长只有 $20$，所以我们可以按 `0`，`1`，`?` 个数最少的字符的对应做法来做，复杂度就降到了 $O(Q2^6+L2^L)$。

这里贴下代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1<<20,Q=1e6+5;
int n,q,a[N],b[N],c[N],A,B,C;
string s,t;
int dfsc(int x,int mask){
	if(x==n){
		return a[mask];
	}
	if(t[x]!='?') return dfsc(x+1,(mask<<1)+t[x]-'0');
	return dfsc(x+1,mask<<1)+dfsc(x+1,mask<<1|1);
}
int dfsa(int x,int mask,int cnt){
	if(x==n) return c[mask]*(cnt&1?-1:1);
	if(t[x]=='?') return dfsa(x+1,mask<<1,cnt);
	if(t[x]=='1') return dfsa(x+1,mask<<1|1,cnt);
	return dfsa(x+1,mask<<1,cnt)+dfsa(x+1,mask<<1|1,cnt+1);
}
int dfsb(int x,int mask,int cnt){
	if(x==n) return b[mask]*(cnt&1?-1:1);
	if(t[x]=='?') return dfsb(x+1,mask<<1|1,cnt);
	if(t[x]=='0') return dfsb(x+1,mask<<1,cnt);
	return dfsb(x+1,mask<<1,cnt+1)+dfsb(x+1,mask<<1|1,cnt);
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q>>s;
	for(int i=0;i<(1<<n);i++) a[i]=b[i]=c[i]=s[i]-'0';
	for(int i=0;i<n;i++)
		for(int j=0;j<(1<<n);j++){
			if((j>>i)&1) b[j]+=b[j^(1<<i)];
			else c[j]+=c[j^(1<<i)];
		}
	while(q--){
		cin>>t;A=B=C=0;
		for(int i=0;i<n;i++){
			if(t[i]=='0') ++A;
			if(t[i]=='1') ++B;
			if(t[i]=='?') ++C;
		}
		int minn=min({A,B,C});
		if(C==minn) cout<<dfsc(0,0)<<'\n';
		else if(A==minn) cout<<dfsa(0,0,0)<<'\n';
		else cout<<dfsb(0,0,0)<<'\n';
	}
	return 0;
}
```

好了题解结束，谢谢观看。

---

### 题解 9：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：CuteSheep128（UID 553501）
- 发布时间：2026-07-07 20:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qwtogn1g

比较 Ad-hoc 的题。


记单次询问中 `?` 的个数为 $cnt_?$，`1` 的个数为 $cnt_1$，`0` 的个数为 $cnt_0$，记 $S_?,S_0,S_1$，为 `?01` 三类字符所在的位的集合。

你发现如果 $cnt_?$ 很小，那么可以枚举所有 `?` 的位置。但是炸在 $cnt_?$ 有点大。

考虑一些别的做法，如果没有 `1`，那么可以考虑做一个子集和，$f_{S}=\sum_{T\subseteq S}a_T$。

那么 $f_{S_?}$ 就是答案，如果有呢？你会发现 `1` 的位可能变成 `0` 就错啦，考虑减掉，我们得到答案为：

$$\sum_{T\subseteq S_1}(-1)^{cnt_1-\lvert  T\rvert}f_{T\cup S_?}$$

哎呀呀，怎么是 $2^{cnt_1}$ 的枚举量，还是会炸。

不过是不是可以同时记 $g_S=\sum_{T\supseteq S}a_T$。

同上面的容斥得到答案还为：

$$\sum_{T\subseteq S_0}(-1)^{\lvert T\rvert}g_{T\cup S_1}$$

所以我们得到了答案为：

$$\sum_{T\subseteq S_0}(-1)^{\lvert T\rvert}g_{T\cup S_1}=\sum_{T\subseteq S_1}(-1)^{cnt_1-\lvert  T\rvert}f_{T\cup S_?}=\sum_{T\subseteq S_?}a_{T\cup S_1}$$

酷毙了，单次可以做到 $2^{\min(cnt_0,cnt_1,cnt_?)}$，那么考虑到 $cnt_0+cnt_1+cnt_?\le 20$ 那么最大只有 $6$ 做完了。

::::info[一些神秘东西？]

模拟赛有人写出了 Meet-In-The-Middle 做法。

差不多就是先枚举 $B$ 位然后对着后面的做预处理。

但是 64MB 如何过的呢？

::::

---

### 题解 10：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2024-10-03 14:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r7xk3sm4

黑色的双倍经验！[P7670](https://www.luogu.com.cn/problem/P7670) 

前置定义：$k_0$ 表示 $0$ 的数量，$k_1$ 表示 $1$ 的数量，$k_?$ 表示 $?$ 的数量。

前置知识：数据点分治，快速沃尔什变换（FWT）。

首先考虑一个非常 trival 的暴力，对于每一个 `?` 字符，将其暴力替换为 `0` 和 `1` 然后判断答案。因此获得了一个 $O(Q2^{k_?})$ 的暴力。

然后考虑其的一个子问题：若字符串中只含有 `0` 字符和 `?` 字符，那怎么做？考虑将该状态用二进制数表示，`0` 字符所对应的位置固定，`?` 字符可以对应 $0/1$。因此问题转化为给定固定集合求其子集的和，这个东西可以使用 FWT 来解决。`1` 和 `?` 也同理。

如果字符串中同时含有 `0`，`1`，`?` 呢？考虑容斥，将所有的 `1` 转化为 `?`，然后问题转化为 `0` 和 `?` 的部分，可以用 FWT 解决。但是这样显然算多了，`1` 的部分已经固定，不能用 $0$ 来代替。因此暴力容斥掉 $0$ 的部分即可，获得了一个 $O(Q2^{k_1})$ 的暴力。

同样的，考虑将 `0` 转化为 `?`，然后 FWT 套容斥，此时获得了一个 $O(Q2^{k_0})$ 的暴力。

但是问题是这三个暴力都可以被卡掉！因此考虑将她们数据点分，每一次找到其中期望跑的最快的一个跑，即比较 $k_0,k_1,k_?$ 中最小的元素然后跑暴力。这样就可以在 $O(n2^n+Q2^{\min(k_0,k_1,k_?)})$ 的时间复杂度内十分暴力的过题啦。代码很好写就不放了。

---

### 题解 11：题解：AT_joi2018ho_e 毒蛇の脱走 (Snake Escaping)

- 作者：chenhouyuan（UID 671756）
- 发布时间：2025-07-21 20:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0e8ox63x

注意到 $L\le20$。

~~直接暴力。~~

直接暴力的时间复杂度是 $O(3^L)$ 的，显然不可接受，考虑如何优化。假如询问串的 $\texttt{0}$ 个数非常少，实际可以存储所有只由 $\texttt{1,?}$ 构成的串的答案 $f_s$，其中 $s$ 状压记录 $\texttt{1}$ 的位置。然后对 $\texttt{0}$ 进行容斥，具体的，先将询问串中的 $\texttt{0}$ 全部改为 $\texttt{?}$ 并记为 $s$，再枚举原串 $\texttt{0}$ 的位置，是 $\texttt{1}$ 则这位为 $1$，否则为 $0$，记为 $t$。记 $\left|t\right|$ 为 $t$ 中 $1$ 的个数，然后贡献为 $(-1)^{\left|t\right|}f_{s-t}$。这样就可以用高维前缀和做了。

同理，如果 $\texttt{1}$ 数量特别少，也可以类似做。如果 $\texttt{?}$ 数量特别少，直接暴力即可。综合三种算法，复杂度为 $O(Q2^\frac{L}{3}+L2^L)$。
##### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=21;
int L,Q,c0,c1,c2,ans,a[1<<N],b[1<<N],bj0[N],bj1[N],bj2[N],x1,x2;
char s[1050000],t[1050000];
void dfs(int x,int k){
	if(k==c2){
		ans+=s[x]-'0';
		return;
	}
	dfs(x,k+1);
	dfs(x|(1<<bj2[k]),k+1);
}
void dfs1(int x,int k,int f){
	if(k==c1){
		ans+=a[x]*f;
		return;
	}
	dfs1(x,k+1,-f);
	dfs1(x|(1<<bj1[k]),k+1,f);
}
void dfs0(int x,int k,int f){
	if(k==c0){
		ans+=b[x]*f;
		return;
	}
	dfs0(x,k+1,f);
	dfs0(x|(1<<bj0[k]),k+1,-f);
}
int main(){
	scanf("%d%d",&L,&Q);
	scanf("%s",s);
	for(int i=0;i<(1<<L);i++)a[i]=s[i]-'0';
	for(int i=0;i<L;i++){
		for(int j=0;j<(1<<L);j++){
			if((j>>i)&1)a[j]+=a[j^(1<<i)];
		}
	}
	for(int i=0;i<(1<<L);i++)b[i]=s[i]-'0';
	for(int i=0;i<L;i++){
		for(int j=0;j<(1<<L);j++){
			if(!((j>>i)&1))b[j]+=b[j^(1<<i)];
		}
	}
	while(Q--){
		scanf("%s",t);
		c0=0;
		c1=0;
		c2=0;
		x1=0;
		x2=0;
		for(int i=0;i<L;i++){
			if(t[i]=='0')bj0[c0++]=L-i-1;
			if(t[i]=='1'){
				bj1[c1++]=L-i-1;
				x1|=(1<<(L-i-1));
			}
			if(t[i]=='?'){
				bj2[c2++]=L-i-1;
				x2|=(1<<(L-i-1));
			}
		}
		ans=0;
		if(c0<7){
			dfs0(x1,0,1);
		}
		else if(c2<7){
			dfs(x1,0);
		}
		else{
			dfs1(x2,0,1);
		}
		printf("%d\n",ans);
	}
	return 0;
}
```

---

