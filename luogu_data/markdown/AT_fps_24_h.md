# AT_fps_24_h ジャンプ

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学, 生成函数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_fps_24_h

## 题目描述

在二维坐标平面上，棋子初始放置在 $ (0, 0) $。

你可以进行以下操作任意次数（包括零次）：

- 选择一对整数 $ (a, b) $，满足 $ 0 \leq a \leq 1 $、$ 0 \leq b $，并且 $ (a, b) \neq (0, 0) $。
- 如果当前棋子的位置是 $ (x, y) $，则将其移动到 $ (x+a, y+b) $。

请计算将棋子最终移动到 $ (N, M) $ 的所有操作序列数，并输出答案对 $ 998244353 $ 取模的结果。

## 输入格式

输入为标准输入，格式如下：

> $ N $   $ M $

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 1
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
12345 67890
```

### 样例输出 #2

```text
824829859
```

## 提示

### 样例解释 1

每一种有效的操作序列，其经过的坐标如下（共 5 种情况）：

- $ (0, 0) \to (0, 1) \to (1, 1) \to (2, 1) $
- $ (0, 0) \to (1, 0) \to (1, 1) \to (2, 1) $
- $ (0, 0) \to (1, 0) \to (2, 0) \to (2, 1) $
- $ (0, 0) \to (1, 0) \to (2, 1) $
- $ (0, 0) \to (1, 1) \to (2, 1) $

### 数据范围

- $ 1 \leq N \leq 2 \times 10^5 $
- $ 1 \leq M \leq 2 \times 10^5 $
- 所有输入数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：Solution 2：AT_fps_24_h ジャンプ

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-11-20 18:02
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/zorefvu6

考虑随便走一条 $(0,0)\to (N,M)$ 的格路，然后把它切割成题目中给的两种段。可以发现我们每向右走一步都可以自由决定是否要把这一步新开一段，唯一的不合法情况是我们我们在开头向右走且决定新开一段，这样第一段就会变成空的，减去即可。所以答案是 $2^M\binom{N+M}{N}-2^{M-1}\binom{N+M-1}{N}$。

---

### 题解 2：Solution：AT_fps_24_h ジャンプ

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-11-19 13:54
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/0occhgjc

FPS24 的第一个小难点。以下我们把 $a=1$ 的操作称为 $\text U$，$a=0$ 称为 $\text R$。

如果你做组合题做傻了去枚举走了几步 $\text U$ 是没啥前途的。正确的做法是，先把最前面若干个 $\text R$ 合并成一步 $\text{R'}$，把一步 $\text U$ 和后面的一段 $\text R$ 合成一大步 $\text{U'}$，也就是说我们钦定操作序列一定形如 $\text{(R')U'U'U'}\cdots$，其中包含恰好 $N$ 个 $\text{U'}$。

对于合并完后的一个 $\text{U'}$，考虑把它拆成 $\text{URRR}\cdots$ 有多少种方案，显然如果这个 $\text{U'}$ 往右走了 $x$ 步，那么拆的方案数是 $2^x$ 种。同理可以把前面的第一个 $\text{R'}$ 拆了，设 $\text{U'}$ 的生成函数为 $U(x)=\sum_{i\geq 0}2^ix^i$，$\text{U'}$ 的生成函数为 $R(x)=1+\sum_{i>0}2^{i-1}x^i$，答案即为

$$[x^M]RU^N=[x^M]\left(1+\frac{x}{1-2x}\right)\left(\frac{1}{1-2x}\right)^N$$

直接多项式快速幂即可，不过我们可以发现，我们实际上只需要考虑计算形如 $[x^n](1-2x)^{-m}$ 的式子，容易得到它的封闭形式。

----

或者，根据 NaCly_Fish 的题解，我们直接不动脑子上二元生成函数：

$$[x^Ny^M]\frac{1}{1-\frac{x+y}{1-y}}=[x^Ny^M]\frac{1-y}{1-x-2y}$$

其中 $(1-x-y)^{-1}=\sum_{i,j}\binom{i+j}ix^iy^j$，同样能得到答案的封闭形式。

---

### 题解 3：题解：AT_fps_24_h ジャンプ

- 作者：liruixiong0101（UID 705526）
- 发布时间：2025-11-22 16:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/31hc6xrv

考虑二元生成函数。

每一步的生成函数为：
$$
(1+x)(1+y+y^2+\cdots)-1=\frac{x+y}{1-y}
$$

那么答案的生成函数就是：
$$
\sum_{i=0}^{+\infty}\left(\frac{x+y}{1-y}\right)^i=\frac{1}{1-\frac{x+y}{1-y}}=\frac{1-y}{1-x-2y}
$$

现在要求的就是 $[x^Ny^M](1-y)(1-x-2y)^{-1}$。

利用多项式定理展开 $(1-x-2y)^{-1}$：
$$
(1-x-2y)^{-1}=\sum_{i,j\ge 0}{-1\choose i,j,-1-i-j}(-1)^{i+j}2^jx^iy^j
$$

所以 $x^Ny^M$ 的系数为：
$$
\begin{aligned}
{-1\choose N,M,-1-N-M}(-1)^{N+M}2^M&={-1\choose N}{-1-N\choose M}(-1)^{N+M}2^M \\
&={M+N\choose M}2^M
\end{aligned}
$$

其中运用了组合数的上指标反转。

所以答案就是 ${M+N\choose M}2^M-{M+N-1\choose M-1}2^{M-1}$。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kMaxN = 4e5 + 5, kM = 998244353;

int n, m, p = 1, inv[kMaxN], ifac[kMaxN], fac[kMaxN];

int Binom(int m, int n) {
	return 1LL * fac[m] * ifac[n] % kM * ifac[m - n] % kM;
}

int main() {
	cin >> n >> m;
	for (int i = 1; i < m; i++) p = 2 * p % kM;
	inv[1] = ifac[0] = ifac[1] = fac[0] = fac[1] = 1;
    for (int i = 2; i <= n + m; i++) {
        inv[i] = 1LL * (kM - kM / i) * inv[kM % i] % kM;
        fac[i] = 1LL * fac[i - 1] * i % kM;
        ifac[i] = 1LL * ifac[i - 1] * inv[i] % kM;
    }
	cout << (2LL * p * Binom(n + m, m) % kM - 1LL * p * Binom(n + m - 1, m - 1) % kM + kM) % kM;
	return 0;
}
```

---

### 题解 4：题解：AT_fps_24_h ジャンプ

- 作者：EricWan（UID 377873）
- 发布时间：2026-09-24 05:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cy1jtjg6

当然如果你非得从 $\frac{1+x}{1-y}-1$ 开始推二元生成函数也行，但是完全等价于组合意义。

考虑走恰好 $k$ 步的方案数，首先需要选择 $n$ 个 $a=1$，其他的步骤 $b\ge1$，先分配一个，剩下的 $m-k+n$ 个 $y$ 坐标的距离任意分配到 $k$ 步中使用插板法。

答案显然是 $\sum\limits_{k=n}^{n+m}\binom kn\binom{m+n-1}{k}$。

代码：<https://atcoder.jp/contests/fps-24/submissions/79461580>。

---

