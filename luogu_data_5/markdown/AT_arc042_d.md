# AT_arc042_d [ARC042D] あまり

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc042_d

## 题目描述

给定 $4$ 个整数 $X,\ P,\ A,\ B\ (1\leq X,\ P,\ A,\ B)$，其中 $P$ 是素数。请你求出 $X^i\ (A\leq i\leq B)$ 除以 $P$ 的余数中的最小值。

本题的输入（除去样例 $1$）均由[这个 C++ 程序](/img/arc/042/adafrrg/generator.cpp)生成。伪随机数生成器的初始化参数第 $1$ 个参数是 $1$ 到 $10\,000$ 之间的整数。[这个文件](/img/arc/042/adafrrg/input.txt)的第 $i$ 行（$1\leq i\leq 10\,000$）与输入生成程序第 $1$ 个参数为 $i$ 时的输出一致。也就是说，除去样例 $1$，所有测试用例都与该文件中的某一行一致。

## 输入格式

输入为一行，包含 $4$ 个用空格分隔的整数 $X,\ P,\ A,\ B$。其中 $P$ 是素数。

## 输出格式

请输出 $X^i\ (A\leq i\leq B)$ 除以 $P$ 的余数中的最小值。

## 样例

### 样例输入 #1

```text
2 11 3 9
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
15 7159 12 12818
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
1400884 50141599 4 458568
```

### 样例输出 #3

```text
114
```

### 样例输入 #4

```text
1591755 291456379 215 1223
```

### 样例输出 #4

```text
96324
```

## 提示

### 样例解释 1

$X^i\ (A\leq i\leq B)$ 除以 $P$ 的余数分别为 $8,\ 5,\ 10,\ 9,\ 7,\ 3,\ 6$，因此最小值为 $3$。该输入不是用输入生成程序生成的，因此不会影响得分。

### 样例解释 2

该输入是用输入生成程序的第 $1$ 个参数为 $1$ 时生成的。

### 样例解释 3

该输入是用输入生成程序的第 $1$ 个参数为 $3$ 时生成的。

### 样例解释 4

该输入是用输入生成程序的第 $1$ 个参数为 $25$ 时生成的。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_arc042_d [ARC042D] あまり

- 作者：WorldMachine（UID 879904）
- 发布时间：2025-01-20 13:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uowcfxpe

太神秘。

如果 $\left\lfloor\dfrac{r}{p-1}\right\rfloor\not=\left\lfloor\dfrac{l}{p-1}\right\rfloor$ 说明一定包含了一个 $1$，直接特判掉。

这样 $[l,r]$ 在同一段。如果 $[l,r]$ 不是很长可以直接暴力，这部分是 $\mathcal O(\text{len})$ 的。

区间比较长的情况这个做法就死了，但由于 $X^i$ 可以看作是随机分布的，答案不会很大，在 $\mathcal O\left(\dfrac{p}{\text{len}}\right)$ 级别，直接枚举答案用 BSGS 算即可。

时间复杂度为 $\mathcal O\left(\text{len}+\dfrac{p\sqrt p}{\text{len}}\right)$，取 $\text{len}=\mathcal O(p^{0.75})$ 有最优复杂度 $\mathcal O(p^{0.75})$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int x, p, l, r;
int qpow(int a, int b) {
	int c = 1;
	while (b) { if (b & 1) c = c * a % p; a = a * a % p, b >>= 1; }
	return c;
}
int BSGS(int a, int b) {
	unordered_map<int, int> mp;
	b %= p; int t = ceil(sqrt(p));
	for (int i = 1; i <= t; i++) b = b * a % p, mp[b] = i;
	b = qpow(a, t);
	int c = 1;
	for (int i = 1; i <= t; i++) {
		c = c * b % p;
		if (mp[c]) return ((i * t - mp[c]) % p + p) % p;
	}
	return -1;
}
signed main() {
	cin >> x >> p >> l >> r;
	if (r / (p - 1) - l / (p - 1) >= 1) return cout << 1 << '\n', 0;
	l %= p - 1, r %= p - 1;
	if (r - l + 1 <= 1e8) {
		int now = qpow(x, l), ans = now;
		for (int i = l + 1; i <= r; i++) now = now * x % p, ans = min(ans, now);
		cout << ans << '\n';
		return 0;
	}
	for (int i = 1, j; ; i++) {
		j = BSGS(x, i);
		if (l <= j && j <= r) return cout << i << '\n', 0;
	}
}
```

---

