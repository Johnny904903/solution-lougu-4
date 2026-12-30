# AT_arc054_c [ARC054C] 鯛焼き

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc054_c

## 题目描述

高桥君家里有 $N$ 个轮胎和 $N$ 根木头。高桥君打算将它们一一配对，制作 $N$ 个鲷鱼烧。

每一对轮胎和木头之间都有相性，只有相性好的轮胎和木头组合才能做出美味的鲷鱼烧。高桥君只吃美味的鲷鱼烧，因此制作的 $N$ 个鲷鱼烧必须全部由相性好的轮胎和木头组合而成。

高桥君想知道，有多少种满足这个条件的制作方法，但他很快意识到这个数量难以计算。

于是高桥君决定只求出这些方法数的奇偶性。

高桥君有一张表 $ (S_{ij}) $，表示每一对轮胎和木头的相性。这张表有 $N$ 行 $N$ 列，第 $i$ 行第 $j$ 列的元素为 $1$ 时，表示第 $i$ 个轮胎和第 $j$ 根木头相性好，为 $0$ 时表示相性不好。请你帮高桥君求出，使所有鲷鱼烧都美味的组合方式的个数的奇偶性。若两种组合方式不同，指的是存在某个轮胎，其被分配到了不同的木头。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $S_{11}S_{12}\ldots S_{1N}$ $:$ $S_{N1}S_{N2}\ldots S_{NN}$

## 输出格式

如果所有鲷鱼烧都美味的组合方式的个数为偶数，则输出 "Even"；为奇数则输出 "Odd"。

输出末尾请不要忘记换行。

## 样例

### 样例输入 #1

```text
3
110
101
011
```

### 样例输出 #1

```text
Even
```

### 样例输入 #2

```text
3
110
111
011
```

### 样例输出 #2

```text
Odd
```

### 样例输入 #3

```text
2
00
00
```

### 样例输出 #3

```text
Even
```

### 样例输入 #4

```text
12
000000100000
011111111111
000000100000
000111111100
100100000100
100111111100
100100000100
100111111100
100100000100
100111111100
100000000000
111111111111
```

### 样例输出 #4

```text
Even
```

## 提示

## 限制

- $1 \leq N \leq 200$
- $S_{ij}=0$ 或 $S_{ij}=1$（$1 \leq i,j \leq N$）

## 样例解释 1

有 $2$ 种组合方式。

## 样例解释 2

有 $3$ 种组合方式。

## 样例解释 3

有 $0$ 种组合方式。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 [ARC054C] 鯛焼き

- 作者：isuki（UID 441693）
- 发布时间：2023-08-16 18:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ec38h3fp

观察到本题实质是在求

$$\sum\limits_{j_1j_2\cdots j_n}S_{1j_1}S_{2j_2}\cdots S_{nj_n}\bmod 2$$

的值。

注意到这个式子与矩阵行列式

$$\sum\limits_{j_1j_2\cdots j_n}\left(-1\right)^{\pi\left(j_1j_2\cdots j_n\right)}S_{1j_1}S_{2j_2}\cdots S_{nj_n}$$

十分相似，又有

$$-1\equiv 1\pmod 2$$

所以

$$
\begin{aligned}
\sum\limits_{j_1j_2\cdots j_n}S_{1j_1}S_{2j_2}\cdots S_{nj_n}
&\equiv\sum\limits_{j_1j_2\cdots j_n}\left(-1\right)^{\pi\left(j_1j_2\cdots j_n\right)}S_{1j_1}S_{2j_2}\cdots S_{nj_n}&\pmod 2\\
&\equiv \det S&\pmod 2
\end{aligned}
$$

高斯消元求解行列式即可，使用 bitset 优化可以做到 $O\left(\frac{n^3}{w}\right)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int maxn = 205;

int n;

char s[maxn];

bitset<maxn> m[maxn];

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; ++i)
	{
		scanf("%s", s + 1);
		for (int j = 1; j <= n; ++j)
			m[i][j] = s[j] & 1;
	}
	for (int i = 1; i <= n; ++i)
	{
		if (!m[i][i])
		{
			for (int j = i + 1; j <= n; ++j)
			{
				if (m[j][i])
				{
					swap(m[i], m[j]);
					break;
				}
			}
		}
		if (!m[i][i])
		{	
			puts("Even");
			return 0;
		}
		for (int j = i + 1; j <= n; ++j)
		{
			if (m[j][i])
				m[j] ^= m[i];
		}
	}
	puts("Odd");
	return 0;
}
```

---

