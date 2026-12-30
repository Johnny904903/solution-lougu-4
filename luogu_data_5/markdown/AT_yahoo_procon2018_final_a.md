# AT_yahoo_procon2018_final_a Uncommon

- 难度：提高+/省选−（difficulty=5）
- 标签：莫比乌斯反演, 容斥原理, 调和级数, 线性筛法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_yahoo_procon2018_final_a

## 题目描述

给定 $N$ 个互不相同的整数 $a_1,\ a_2,\ ...,\ a_N$ 和一个整数 $M$。

对于每个 $1$ 到 $M$ 之间的整数 $i$，请你求出在 $a_1,\ a_2,\ ...,\ a_N$ 中与 $i$ 互质的数的个数。

## 输入格式

输入以以下格式从标准输入读入。

> $N$ $M$ $a_1$ $a_2$ $\ldots$ $a_N$

## 输出格式

输出 $M$ 行。第 $i$ 行（$1 \leq i \leq M$）输出在 $a_1,\ a_2,\ ...,\ a_N$ 中与 $i$ 互质的数的个数。

## 样例

### 样例输入 #1

```text
4 3
6
7
8
9
```

### 样例输出 #1

```text
4
2
2
```

### 样例输入 #2

```text
1 5
100000
```

### 样例输出 #2

```text
1
0
1
0
0
```

### 样例输入 #3

```text
5 7
14142
17320
22360
24494
26457
```

### 样例输出 #3

```text
5
1
3
1
3
0
5
```

## 提示

### 注释

两个整数 $a$ 和 $b$ 互质，意味着除了 $1$ 以外，没有其他正整数能同时整除 $a$ 和 $b$。

例如，$6$ 和 $7$ 互质，但 $6$ 和 $8$ 都能被 $2$ 整除，因此不互质。

### 约束条件

- $1 \leq N,\ M \leq 10^5$
- $1 \leq a_i \leq 10^5$
- $a_i$ 互不相同。
- 所有输入值均为整数。

### 样例解释 1

在 $6,\ 7,\ 8,\ 9$ 中，
- 与 $1$ 互质的有 $6,\ 7,\ 8,\ 9$ 共 $4$ 个；
- 与 $2$ 互质的有 $7,\ 9$ 共 $2$ 个；
- 与 $3$ 互质的有 $7,\ 8$ 共 $2$ 个。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：AT3898 Uncommon 题解

- 作者：Xu__（UID 308107）
- 发布时间：2022-04-02 19:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3h7a4w3w

## 题目描述
给出一个长度为 $n$ 的正整数序列 $A$，再给出一个正整数 $m$,保证 $1\le n,m\le 10^5$。求 $\forall i(1\le i\le m)$ 在序列 $A$ 中有多少数和它互质。

## 题目分析
设当前正在处理 $x$ 的情况，则答案为
$$
\sum_{i=1}^n[gcd(A_i, x)=1]=\sum_{i=1}^n\varepsilon[gcd(A_i, x)]
$$
根据莫比乌斯反演的结论
$$
\mu*I=\varepsilon
$$
可以把式子变成
$$
\sum_{i=1}^n\sum_{e|gcd(A_i, x)}\mu(e)
$$
交换枚举顺序
$$
\sum_{e|x}\mu(e)\sum_{i=1}^n[e|A_i]
$$
设 $Cnt(e)$ 表示在 $A$ 中有多少数是 $e$ 的倍数，上式可以变成
$$
\sum_{e|x}\mu(e)Cnt(e)
$$
设值域为 $V$，$O(n\sqrt{V})$ 的预处理 $Cnt$，再用线性筛求出莫比乌斯函数，然后 $m\sqrt{V}$ 的处理答案即可。

## 代码实现
```cpp
#include <bits/stdc++.h>
#define int long long
#define FL(a, b, c) memset(a, b, c)
#define RE() cout << "What Happened?" << endl
#define TE() cerr << "Time : " << clock() << "(ms)" << endl
#define DG(x) cout << "Debug : " << #x << " = " << x << endl
#define IR(a, b, c, ...) for (int a(b), ##__VA_ARGS__; a <= c; ++a)
#define OR(a, b, c, ...) for (int a(b), ##__VA_ARGS__; a >= c; --a)
#define ER(a, b, c, ...) for (int a(head[b]), c(ver[a]), ##__VA_ARGS__; a; a = next[a], c = ver[a])
using namespace std;
struct FastIN {
	template < class T > inline FastIN& operator >> (T& x) {
		x = 0; bool sd(false);
		char ch(getchar());
		while (!isdigit(ch) and (ch != '-')) ch = getchar();
		if (ch == '-') sd = true, ch = getchar();
		while (ch >= '0' and ch <= '9') x = (x << 3) + (x << 1) + ch - '0', ch = getchar();
		if (sd == true) x = -x;
		return *this;
	}
} IN;
const int INF(~0u >> 1);
using PII = pair < int, int >;
template < class T > inline void CL(T& x_) { FL(x_, 0, sizeof x_); }
template < class T, class... Args > inline void CL(T &x_, Args& ...others) { FL(x_, 0, sizeof x_), CL(others...); }

const int kN(1e5 + 10);
int N, M, Cnt[kN];
bool Prime[kN]; int Mu[kN]; vector < int > List;
inline void Ols(int lim) {
	Mu[1] = Prime[1] = 1;
	IR(i, 2, lim) {
		if (!Prime[i]) List.push_back(i), Mu[i] = -1;
		IR(j, 0, (int) (List.size()) - 1 and i * List[j] <= lim) {
			Prime[i * List[j]] = true;
			if (!(i % List[j])) {
				Mu[i * List[j]] = 0; break;
			} else Mu[i * List[j]] = Mu[i] * Mu[List[j]];
		}
	}
}

signed main() {
#ifdef FIO
	freopen("I:/Code/Data/In.in", "r", stdin);
//	freopen("I:/Code/Data/Out.out", "w", stdout);
#endif
	IN >> N >> M;
	Ols(kN - 1);
	IR(i, 1, N, x) {
		IN >> x; int lim(sqrt(x));
		IR(e, 1, lim) if (x % e == 0) {
			++Cnt[e];
			if (e != x / e) ++Cnt[x / e];
		}
	} IR(x, 1, M) {
		int lim(sqrt(x)), ans(0);
		IR(e, 1, lim) if (x % e == 0) {
			ans += Mu[e] * Cnt[e];
			if (e != x / e) ans += Mu[x / e] * Cnt[x / e];
		}
		cout << ans << "\n";
	}
}
```

---

