# AT_fps_24_d 数列 2

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学, 容斥原理, 生成函数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_fps_24_d

## 题目描述

求长度为 $N$，每个数都是 $0$ 到 $M$ 范围内的整数，且满足以下条件序列的个数，答案模 $998244353$。

- 将序列里的数从小到大排序后相邻两个数的**奇偶性**不同。

## 输入格式

一行两个整数 $N$ 和 $M$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 3
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
12345 67890
```

### 样例输出 #2

```text
761484871
```

## 提示

### 样例解释 1：

有 $8$ 个序列满足条件：

- $(0,1)$
- $(0,3)$
- $(1,0)$
- $(1,2)$
- $(2,1)$
- $(2,3)$
- $(3,0)$
- $(3,2)$

### 数据范围：

$1\le N\le2\times10^5$

$1\le M\le2\times10^5$

$N,M$ 均为整数。

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：Solution：AT_fps_24_d 数列 2

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-11-19 12:41
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5eu6n0tk

与原题记号相同，令 $A$ 为原数组，$B$ 为排序后的数组。根据题目中的条件，显然 $A$ 中的数必定两两不同，于是我们可以直接算 $B$ 的方案数，最后乘上 $N!$ 即可。

对于 $B$ 的方案数，显然可以枚举差分数组 $B'$，这样限制就变成了 $B_1'$ 任取，$B_i'(i>1)$ 必须是奇数，且 $B_i$ 的和不超过 $M$。于是答案就是

$$[x^M]\frac{1}{(1-x)^2}\left(\frac{x}{1-x^2}\right)^{N-1}$$

容易推式子或容斥做到 $\Theta(n)$。

---

### 题解 2：题解：AT_fps_24_d 数列 2

- 作者：liruixiong0101（UID 705526）
- 发布时间：2025-11-22 10:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r7zd5pve

首先把有序计数转化为无序计数，将结果乘以 $N!$ 就行了。

设原序列为 $a$，$b_1=a_1,b_i=a_i-a_{i-1}(2\le i\le N),b_{N+1}=m-a_N$。

那么题目就转换成了求有多少个正整数序列 $b$，使得 $b_i(2\le i\le N)$ 必须是奇数，$\sum_{i=1}^{N+1}b_i=M$。

$b_1,b_{N+1}$ 的生成函数为 $\dfrac 1{1-x}$，$b_i(2\le i\le N)$ 的生成函数为 $\dfrac 1{1-x^2}$。

那么答案就是 $N![x^M]\dfrac 1{(1-x)^2}\dfrac {x^{N-1}}{(1-x^2)^{n-1}}=N![x^{M-N+1}](1-x)^{-2}(1-x^2)^{1-N}$。

$(1-x)^{-2}$ 的第 $i$ 项系数为 $i+1$，$(1-x^2)^{1-N}$ 的第 $2i$ 项系数为 ${i+N-2\choose i}$。

直接线性暴力卷积就可以了。

线性预处理组合数就可以做到 $O(M)$。

---

另一种组合意义推导的方法。

我们考虑插板法，在这 $N$ 个元素中每插一个板，表示两个数相差板的个数 $+1$，那么两个元素之间插的板的数量必须是偶数。同样的你也可以在第一个元素之前和最后一个元素之后插板。

枚举一共有 $2i$ 个板插在了中间的元素中，插在这些地方的方案数为 ${n+i-2\choose i}$，插在第一个元素前和最后一个元素后的方案数为 $m-n-2i+2$，乘起来再求和就可以了

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kMaxN = 2e5 + 5, kM = 998244353;

int n, m, inv[kMaxN], ifac[kMaxN], fac[kMaxN], binom[kMaxN], ans;

int Binom(int m, int n) {
    if (n == 0) return 1;
    if (m < n || m < 0 || n < 0) return 0;
    return 1LL * fac[m] * ifac[n] % kM * ifac[m - n] % kM;
}

int main() {
    cin >> n >> m;
    if (n > m + 1) {
        cout << 0;
        return 0;
    }
    inv[1] = ifac[0] = ifac[1] = fac[0] = fac[1] = 1;
    for (int i = 2; i < kMaxN; i++) {
        inv[i] = 1LL * (kM - kM / i) * inv[kM % i] % kM;
        fac[i] = 1LL * fac[i - 1] * i % kM;
        ifac[i] = 1LL * ifac[i - 1] * inv[i] % kM;
    }
    m -= n - 1;
    for (int i = 0, j; 2 * i <= m; i++) {
        j = m - 2 * i;
        ans = (ans + 1LL * (j + 1) * Binom(n + i - 2, i)) % kM;
    }
    cout << 1LL * ans * fac[n] % kM;
    return 0;
}
```

---

### 题解 3：题解：AT_fps_24_d 数列 2

- 作者：EricWan（UID 377873）
- 发布时间：2026-09-23 20:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ythqvrcd

求 $b$ 的差分获得 $c$，则 $c$ 每个数是奇数，$c$ 的长度是 $n-1$。$c$ 的和小于等于 $m$，有 $m-k+1$ 的贡献（需要 $b_1+\sum c=b_n\le m$，所以有这么多种 $b_1$）。我们只需算出每一种 $k=\sum c$ 对应的 $c$ 的数量即可。

首先 $k\le m$ 而且 $k$ 与 $n-1$ 模 $2$ 同余，因此枚举 $k$ 即可，需要把 $t=\frac{k-n+1}2$ 个 $2$ 塞进 $n-1$ 个 $c$ 里面，没有任何限制。根据插板法，方案数是 $\binom{n+t-2}{n-2}$。

因此代码是好写的，难点在于上面的东西不要推式子的时候算错。

代码：<https://atcoder.jp/contests/fps-24/submissions/79456496>。

---

### 题解 4：题解：AT_fps_24_d 数列 2

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-25 08:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fdkdvoc1

求长度为 $n$，值域为 $\{0,1,2,\cdots,m\}$，排序后相邻元素奇偶性不同的序列数目。

记原序列为 $a_i$，排序后序列为 $b_i$，显然只需对 $b_i$ 计数，答案乘 $n!$ 即可。

定义 $d_i=b_i-b_{i-1}$。特别地，令 $b_1=a_1, b_{n+1}=m-a_n$，则合法的 $d_i$ 满足以下条件：

- $\sum \limits_{i=1}^{n+1} d_i=m$；
- $\forall 1 \le i \le n+1, d_i \ge 0$；
- $d_1,d_{n+1} \in \{0,1,2,\cdots,m\}$；
- $\forall 2 \le i \le n, d_i$ 为奇数。

用 OGF 刻画：

- $d_1$ 和 $d_{n+1}$ 的 OGF 为 $\sum \limits_{i \ge 0} x^i=\frac{1}{1-x}$；
- $d_2 \sim d_n$ 的 OGF 为 $\sum \limits_{i \ge 1} x^{2i-1}=\frac{1}{1-x^2}$。

$n+1$ 个 OGF 的卷积取 $x^m$ 项系数为答案：

$$
\begin{aligned}
[x^m] \frac{1}{(1-x)^2} \times \frac{x^{n-1}}{(1-x^2)^{n-1}} &= [x^{m-n+1}] (1-x)^{-2}(1-x^2)^{1-n}\\
(1-x)^{-2} &=  \sum_{i \ge 0}(i+1) x^i\\
(1-x^2)^{1-n} &=  \sum_{j \ge 0}(-1)^{j} \binom{1-n}{j}  x^{2j}\\
[x^{m-n+1}] (1-x)^{-2}(1-x^2)^{1-n} &= \sum_{i,j} (i+1) \binom{j+n-2}{n-2}
\end{aligned}
$$

最后一个 $\sum$ 的要求为 $0 \le i \land 0 \le j \land i+2j=m-n+1$。记得乘上 $n!$。

[submission](https://atcoder.jp/contests/fps-24/submissions/75207777)。

---

