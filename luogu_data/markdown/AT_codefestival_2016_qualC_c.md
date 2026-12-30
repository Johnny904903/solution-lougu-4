# AT_codefestival_2016_qualC_c 二人のアルピニスト

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_codefestival_2016_qualC_c

## 题目描述

登山者高桥君和青木君最近征服了一条著名的山脉。这条山脉由 $N$ 座山组成，从西向东依次排列为第 $1$ 座山、第 $2$ 座山，……，第 $N$ 座山。高桥君从西向东攀登，青木君则从东向西攀登。

第 $i$ 座山的高度为 $h_i$，但两人都忘记了各个 $h_i$ 的具体数值。取而代之的是，对于每个 $i\ (1\leq i\leq N)$，他们分别记录了到达第 $i$ 座山顶时，至今为止（包括当前山）所攀登过的最高山峰的高度。高桥君的记录为 $T_i$，青木君的记录为 $A_i$。

已知每座山的高度 $h_i$ 都是正整数。请你计算，作为山脉高度序列可能的方案数是多少，并对 $10^9+7$ 取模。

如果记录存在矛盾，导致不存在可能的山脉高度序列，请输出 $0$。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $T_1$ $T_2$ $\ldots$ $T_N$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

请输出作为山脉高度序列可能的方案数，对 $10^9+7$ 取模。

## 样例

### 样例输入 #1

```text
5
1 3 3 3 3
3 3 2 2 2
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5
1 1 1 2 2
3 2 1 1 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10
1 3776 3776 8848 8848 8848 8848 8848 8848 8848
8848 8848 8848 8848 8848 8848 8848 8848 3776 5
```

### 样例输出 #3

```text
884111967
```

### 样例输入 #4

```text
1
17
17
```

### 样例输出 #4

```text
1
```

## 提示

## 限制条件

- $1\leq N\leq 10^5$
- $1\leq T_i\leq 10^9$
- $1\leq A_i\leq 10^9$
- $T_i\leq T_{i+1}\ (1\leq i\leq N-1)$
- $A_i\geq A_{i+1}\ (1\leq i\leq N-1)$

## 样例解释 1

作为山脉高度序列，可能的方案有：

- $1,3,2,2,2$
- $1,3,2,1,2$
- $1,3,1,2,2$
- $1,3,1,1,2$

共 $4$ 种可能。

## 样例解释 2

根据高桥君的记录，所有山峰的最大高度为 $2$，而青木君的记录为 $3$，因此记录存在矛盾。

## 样例解释 3

不要忘记对 $10^9+7$ 取模。

## 样例解释 4

也有可能山脉只有一座山。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT2086 【二人のアルピニスト / Two Alpinists】

- 作者：lky1433223（UID 143186）
- 发布时间：2019-10-31 10:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uxpxalqm

没想到C题完全没有题解了2333
# [推销博客](https://www.cnblogs.com/Shiina-Rikka/p/11769551.html)

这题主要是发现一个特性就可以，难度并不大
很显然我们可以发现一个性质，如果$T_i$与$T_{i+1}$不同，第$i + 1$个山的高度是已知的（$A$同理）。于是我们可以推断出所有已知的山高，而其余未知的地方，山的高度$h_i$可能是$\forall h_i \in [1, \min(T_i,A_i)]$,答案直接乘上就可以了。
```cpp
const int MAXN = 1e5 + 10;
const int MOD = 1e9 + 7;
int n;
int T[MAXN], A[MAXN];
int  h[MAXN];
signed main()
{
	poread(n);
	for(register int i = 1; i <= n; ++i)
		poread(T[i]);
	for(register int i = 1; i <= n; ++i)
		poread(A[i]);
	for(register int i = 1; i <= n; ++i)
		if(T[i] != T[i - 1])
			h[i] = T[i];
	for(register int i = n; i >= 1; --i)
		if(A[i] != A[i + 1])
			h[i] = A[i];
	for(register int i = 1, mx = 0; i <= n; ++i)
	{
		mx = max(h[i], mx);
		if(mx != T[i])
		{
			puts("0");
			return 0;
		}
	}
	for(register int i = n, mx = 0; i >= 1; --i)
	{
		mx = max(h[i], mx);
		if(mx != A[i])
		{
			puts("0");
			return 0;
		}
	}
	int ans = 1;
	for(register int i = 1; i <= n; ++i)
	{
		if(!h[i])
		{
			ans = (long long) ans * min(A[i],T[i]) % MOD;
		}
	}
	cerr << ans << endl;
	cout << ans << endl;
}
```

---

