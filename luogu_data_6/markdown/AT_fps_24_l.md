# AT_fps_24_l 順列 2

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 前缀和, 生成函数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_fps_24_l

## 题目描述

给定一个整数 $N$。

考虑 $ (1, 2, \dots, N) $ 的排列 $ p = (p_1, p_2, \dots, p_N) $。

请计算有多少个排列 $p$ 满足下述条件，并输出结果对 $998244353$ 取模。

- 对于所有满足 $1 \leq i \leq N$ 的整数 $i$，都要有 $p_{p_i} \neq i$。

## 输入格式

输入的格式如下：

> $N$

## 输出格式

输出满足条件的排列数，结果对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
123456
```

### 样例输出 #2

```text
916370671
```

## 提示

### 样例解释 1

满足条件的排列 $p$ 有以下 $2$ 个：

- $(2,3,1)$
- $(3,1,2)$

### 数据范围

- $1 \leq N \leq 2.5 \times 10^5$
- $N$ 是一个整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_fps_24_l 順列 2

- 作者：liruixiong0101（UID 705526）
- 发布时间：2025-12-28 11:30
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/u1prv5cb

考虑将排列理解成若干个置换环，那么题目就变成了求有多少个长度为 $n$ 的排列没有长度为 $1,2$ 的置换环。

根据 exp 的组合意义，答案的 EGF 就是置换环方案数的 EGF 的 exp。

固定置换环的起点，那么置换环的方案数就是 $(i-1)!$。

由于不能有长度为 $1,2$ 的置换环，那么其 EGF 就是：
$$
F(x)=\sum_{k\ge 3}\frac{(k-1)!}{k!}x^k=-\ln(1-x)-x-\frac{x^2}2
$$

将其 exp 就得到答案的 EGF：
$$
G(x)=\frac{\exp(-x-\frac{x^2}2)}{1-x}
$$

直接使用多项式 exp 就可以做到 $O(n\log n)$ 求第 $n$ 项系数。

---

但是由于 $G(x)$ 表达式的简短，可以直接运用求导的技巧。

$$
\begin{aligned}
G'(x)&=\frac{(-1-x)(1-x)\exp(-x-\frac{x^2}2)+\exp(-x-\frac{x^2}2)}{(1-x)^2} \\
&=\frac{x^2\exp(-x-\frac{x^2}2)}{(1-x)^2} \\
&=\frac{x^2}{1-x}G(x)
\end{aligned}
$$

那么：
$$
G'(x)=xG'(x)+x^2G(x)
$$

提取 $x^{i-1}$ 系数：
$$
ig_i=(i-1)g_{i-1}+g_{i-3}
$$

设答案为 $h_n=n!g_n$，那么可以求出 $h_n$ 的递推式：
$$
\begin{aligned}
i\frac{h_i}{i!}&=(i-1)\frac{h_{i-1}}{(i-1)!}+\frac{h_{i-3}}{(i-3)!} \\
h_i&=(i-1)h_{i-1}+(i-2)(i-1)h_{i-3}
\end{aligned}
$$

可以直接 $O(n)$ 递推求出答案。

---

### 题解 2：Solution：AT_fps_24_l 順列 2

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-11-19 19:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3qqze2bz

显然题面就是说，排列中不能含有长度不超过 $2$ 的置换环。根据 [$\exp$ 的组合意义](https://www.luogu.com.cn/article/8n4wwd7y)，我们设单个置换环的 EGF 为 $F(x)=\sum_{i\geq 3}\frac{(i-1)!x^i}{i!}$，答案即为 $\left[\frac{x^N}{N!}\right]\exp F$。

注意到 $F(x)=-\ln(1-x)-x-\frac{x^2}{2}$，$\exp(-x-\frac{x^2}{2})$ 显然是整式递推的，于是容易做到线性。

---

$\exp$ 的组合意义：

> 令 $F=\sum_{i\geq 1}\frac{f_ix^i}{i!}$。现在有 $n$ 个有标号的球，你可以将这 $n$ 个球分组，组数不限，但是不能有空的组，组与组之间没有顺序。最后如果一个组里有 $i$ 个球那么组内会有 $f_i$ 种方案，总方案数即为 $\left[\frac{x^N}{N!}\right]\exp F$。

容易发现枚举组数即可得到 $\exp F$ 的定义式 $\sum_i\frac{F^i}{i!}$。

---

### 题解 3：题解：AT_fps_24_l 順列 2

- 作者：program_xwl（UID 1202682）
- 发布时间：2026-09-11 11:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lpfz3rtu

### 思路

观察限制，发现

- 如果存在 $p_i=i$，则 $p_{p_i}=i$，非法
- 如果存在 $p_i=j,p_j=i$，则 $p_{p_i}=i$，非法
- 在长度超过 $2$ 的环上走两步无法回到起点，一定合法

所以问题最终转化为：有多少个 $n$ 的排列所有映射环长度超过 $2$。

对于长度为 $k$ 的循环，$k$ 个元素的轮换的排列数为 $(k-1)!$，$k$ 要求超过 $2$，因此其 EGF 为
$$
F(x)=\sum_{k=3}^{\infty}\frac{(k-1)!x^k}{k!}=\sum_{k=3}^{\infty}\frac{x^k}{k}
$$
根据集合构造公式，合法排列的 EGF 为
$$
G(x)=e^{F(x)}
$$
考虑把 $F(x)$ 转化为封闭形式，可以考虑自然对数的泰勒展开，减掉 $k=1,2$ 的情况，即
$$
F(x)=-\ln(1-x)-x-\frac{x^2}{2}
$$
代入 $G(x)$ 有
$$
G(x)=e^{-\ln(1-x)-x-\frac{x^2}{2}}
$$
用幂运算的性质拆开，得
$$
G(x)=e^{-x-\frac{x^2}{2}}\cdot e^{-\ln(1-x)}
$$
指数上的负号变成分母，自然指数和自然对数抵消，有
$$
G(x)=\frac{e^{-x-\frac{x^2}{2}}}{1-x}
$$
设 $H(x)=e^{-x-\frac{x^2}{2}}$，其普通幂级数展开为
$$
H(x)=\sum_{n=0}^{\infty}c_nx^n
$$
等式两边同时求导，有
$$
H'(x)=(-x-x)\cdot H(x)
$$
左边导数：
$$
H'(x)=\sum_{n=1}^{\infty}nc_nx^{n-1}=\sum_{n=0}^{\infty}(n+1)c_{n+1}x^n
$$
右边乘积：
$$
-(1+x)H(x)=-\sum_{n=0}^{\infty}c_nx^n-\sum_{n=0}^{\infty}c_nx^{n+1}=-c_0-sum_{n=0}^{\infty}(c_n+c_{n-1})x^n
$$
令 $i=n+1$，可以改写为
$$
c_i=\frac{-c_{i-1}-c_{i-2}}{i}
$$
$G(x)=\frac{H(x)}{1-x}$，而 $\frac{1}{1-x}=\sum_{k=0}^{\infty}x^k$，所有系数都是 $1$，两个幂级数相乘时，$x^n$
$$
g_n=\sum_{k=0}^nc_k
$$
因为 $G(x)=\sum_{n=0}^{\infty}\frac{\text{ans}_n}{n!}x^n$，所以答案为 $g_n\cdot n!$。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
const int N = 2.5e5+5,mod = 998244353;
int n,fact[N],c[N],ans = 0;

int power(int a,int b)
{
	int the_ans = 1;
	while(b)
	{
		if(b&1) the_ans = the_ans*a%mod;
		a = a*a%mod;
		b >>= 1;
	}
	return the_ans;
}

signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	fact[0] = 1;
	for(int i = 1;i <= n;i++) fact[i] = fact[i-1]*i%mod;
	c[0] = 1;
	c[1] = mod-1;
	for(int i = 2;i <= n;i++) c[i] = (2*mod-c[i-1]-c[i-2])*power(i,mod-2)%mod;
	for(int i = 0;i <= n;i++) ans = (ans+c[i])%mod;
	for(int i = 1;i <= n;i++) ans = ans*i%mod;
	cout << ans;
	return 0;
}
```

---

### 题解 4：题解：AT_fps_24_l 順列 2

- 作者：Bc2_Ch1ckenPr1nce（UID 814343）
- 发布时间：2026-08-10 21:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7fgl2wqi

首先考虑将题目转化。

我们发现，$p_{p_i} \neq i$ 等价于把排列分解成环，不存在自环和二元环。

所以，$i$ 只能在长度 $\ge 3$ 的循环中。

根据**第一类斯特林数**，$k$ 个长度的循环排列数是 $(k - 1)!$，所以，长度为 $k$ 的循环的生成函数为：

$$\hat f(x) = \frac{(k - 1)!}{k!} x^k = \frac{x^k}{k}$$

所以，一个合法排列（即循环）的生成函数为：

$$\hat F(x) = \sum_{k = 3}^{\infty} \hat f(x) = \sum_{k = 3}^{\infty} \frac{x^k}{k}$$

现在，我们需要找到一个性质：排列本质是若干个循环的无序集合，可以拆分为多个互不相交且无序的连通分量，那么就有 $\hat G(x) = \exp(\hat F(x))$。

根据**泰勒展开**，有：

$$- \ln(1 - x) = \sum_{n = 1}^{\infty} \frac{x^n}{n}$$

所以：

$$\hat F(x) = \sum_{k = 1}^{\infty} \frac{x^k}{k} - \sum_{k = 1}^{2} \frac{x^k}{k} = -\ln(1 - x) - x - \frac{1}{2}x^2$$

那么：

$$\hat G(x) = \exp\left(-\ln(1 - x) - x - \frac{1}{2}x^2\right) \newline = \exp\left(-\ln(1 - x)\right) \exp\left(- x - \frac{1}{2}x^2\right) \newline = \frac{\exp\left(- x - \frac{1}{2}x^2\right)}{1 - x}$$

其中，最后一步由 $\exp(x) = e^x$，$a^{\log_a b} = b$ 推导而成。

考虑，令：

$$\hat H(x) = \exp\left(- x - \frac{1}{2}x^2\right)$$

考虑求出它的系数形式，即求出 $h_1, h_2, \cdots$。

对 $\hat H(x)$ 求导得：

$$\hat H'(x) = H(x)(-1 - x)$$

展开：

$$\sum_{n = 1}^{\infty} nh_nx^{n - 1} = - \sum_{n = 0}^{\infty} h_nx^n - \sum_{n = 0}^{\infty} h_nx^{n + 1}$$

即：

$$\sum_{n = 0}^{\infty} (n + 1)h_{n + 1}x^n = -h_0 - \sum_{n = 1}^{\infty} (h_n + h_{n - 1})x^n$$

对比两边系数，得：

$$(n + 1)h_{n + 1} = (h_n + h_{n - 1})$$

那么：

$$h_i \equiv \frac{-h_{i - 1} - h_{i - 2}}{i} \pmod{998244353}$$

初始条件为 $h_0 = e^0 = 0$。

接下来，由于 $\hat G(x) = \cfrac{\hat H(x)}{1 - x}$，又：

$$\frac{1}{1 - x} = \sum_{k = 0}^{\infty} \mathbf{1} \cdot x^k$$

得到系数：

$$g_n = \sum_{k = 0}^n h_k$$

最终，答案即为 $g_n$ 乘上 $n!$（**还原方案数**）。

$\mathcal{O}(n)$ 递推做完。

---

