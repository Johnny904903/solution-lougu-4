# AT_arc190_b [ARC190B] L Partition

- 难度：省选/NOI−（difficulty=6）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc190_b

## 题目描述

有一个 $N \times N$ 的网格。从上往下第 $i$ 行、从左往右第 $j$ 列的格子记作 $(i,j)$。

对于 $K=1,2,\ldots,N$，级别 $K$ 的 **L 型** 是指由 $2K-1$ 个格子组成的集合，且满足以下四个条件中的至少一个：

- 从某个格子 $(i,j)$ 出发，向下或向右移动 $0$ 格以上、$K-1$ 格以下所到达的所有格子（其中 $1 \leq i \leq N-K+1$，$1 \leq j \leq N-K+1$）。
- 从某个格子 $(i,j)$ 出发，向下或向左移动 $0$ 格以上、$K-1$ 格以下所到达的所有格子（其中 $1 \leq i \leq N-K+1$，$K \leq j \leq N$）。
- 从某个格子 $(i,j)$ 出发，向上或向右移动 $0$ 格以上、$K-1$ 格以下所到达的所有格子（其中 $K \leq i \leq N$，$1 \leq j \leq N-K+1$）。
- 从某个格子 $(i,j)$ 出发，向上或向左移动 $0$ 格以上、$K-1$ 格以下所到达的所有格子（其中 $K \leq i \leq N$，$K \leq j \leq N$）。

给定格子 $(a,b)$ 以及 $Q$ 个查询 $k_1, \ldots, k_Q$。

对于每个 $i$，请计算将整个网格划分为级别 $1, \ldots, N$ 的 L 型各一个的方法数（要求格子 $(a,b)$ 包含在级别 $k_i$ 的 L 型中），结果对 $998244353$ 取模后输出。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $a$ $b$
> $Q$
> $k_1$ $\cdots$ $k_Q$

## 输出格式

输出 $Q$ 行。

第 $i$ 行应输出满足条件的划分方法数对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
3 1 2
1
2
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
5 2 5
3
1 3 5
```

### 样例输出 #2

```text
4
32
128
```

### 样例输入 #3

```text
100 50 50
4
1 10 50 100
```

### 样例输出 #3

```text
934228871
758172260
444239843
0
```

## 提示

### 约束条件

- $1 \leq N \leq 10^7$
- $1 \leq a \leq N$
- $1 \leq b \leq N$
- $1 \leq Q \leq \min\{ N, 200000 \}$
- $1 \leq k_1 < \cdots < k_Q \leq N$
- 输入中的所有值均为整数

### 样例解释 1

存在如下图所示的 $6$ 种满足条件的方法。图中格子上的整数 $k$ 表示该格子属于级别 $k$ 的 L 型。 

![](https://img.atcoder.jp/arc190/d853bd693f0d3848c725803512dc382a.png)

翻译由 DeepSeek R1 完成

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：AT_arc190_b [ARC190B] L Partition Solution

- 作者：冷却心（UID 431658）
- 发布时间：2025-01-13 10:46
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/wm06kqtk

update on 1.23, 2025：简单更新了一处勘误。

从长度为 $1$ 的开始填不好做，我们考虑从长度为 $n$ 的开始倒着填，我们对于 $n\times n$ 的方格，长度 $n$ 只有四种填法。进一步地，我们发现，填入该图形就相当于每次选取边缘的一行和一列删除，而题目所求的即为：正好在第 $n-k+1$ 次删除到给定方格的方案数。注意到，行和列是独立的，我们可以考虑行和列的方案数然后相乘。

观察到：能在正好第 $k$ 次删除到第 $A$ 行第 $B$ 列的充要条件是：**正好**在第 $k$ 次删除了第 $A$ 行**或**第 $B$ 列，并且之前**从未删除**第 $A$ 行和第 $B$ 列。

因为行列独立，我们先考虑行，列同理。给定 $n$ 个格子排成一行，每次可以删除首或尾，我们记 $f_{0,k}$ 删除 $k$ 次，并且正好最后一次删除到第 $A$ 个的方案数，并且记 $g_{0,k}$ 表示删除了 $k$ 次，并且还未删除到 $A$ 的方案数，$f_{1,k},g_{1,k}$ 则分别表示列对应的状态。

考虑先求解 $f$ 数组，同样以行为例。如果删除到了 $A$，显然要么从左往右 $A$ 个都删完了，要么从右往左 $n-A+1$ 个都删完了，那么：

- 如果 $k \geq A$，那么可以从左往右删完 $A$ 个，剩下 $k-A$ 个从右往左删，其中第 $k$ 个一定删 $A$，剩下 $k-1$ 个删除的方案数为 $\binom{k-1}{A-1}$。
- 如果 $k \geq n-A+1$，那么可以从右往左删完，剩下 $k-n+A-1$ 个从左往右删，方案数同理为 $\binom{k-1}{n-A}$。

**注意到如果 $k=n$ 的时候，这两种方案是等价的，只需要算一种。**

然后我们考虑求 $g$ 数组，同样以行为例。使用递推，平凡的，我们有（列同理）：

$$g_{0,i}=\left\{\begin{aligned}&1,&i=0,\\&0，&i=n,&\\&g_{0,i-1}\times 2-f_{0,i},&\text{otherwise}.\end{aligned}\right.$$

事实上，你通过递推也可以得到 $g_n=0$，但是递推的系数非 $2$ 而是乘以 $1$。

然后我们可以求答案了，针对一个输入的 $k$，我们考虑从大往小删除，删除 $k'=n-k+1$ 次，然后根据我们得到的充要条件得到方案数为：

$$\text{Answer}=(f_{0,k'}\times g_{1,k'}+f_{1,k'}\times g_{0,k'}+f_{0,k'}\times f_{1,k'})\times 4^{n-k'-1}.$$

之所以要乘以 $4^{n-k'-1}$ 次方是因为我们只考虑了做 $k'$ 次的方案，剩下还有 $n-k'-1$ 次可以任意删除（最后一次删除的是固定的），行和列各有 $2^{n-k'-1}$ 次方案，相乘即为 $4^{n-k'-1}$ 次。其中根据上文需要特判当 $k'=n$ 的方案。

[Submission](https://atcoder.jp/contests/arc190/submissions/61641726).

总时间复杂度 $O(n+\log P+Q\log n)$，其中预处理阶乘及其逆元是 $O(n+\log P)$ 的，以及预处理 $f,g$ 数组是 $O(n)$ 的，然后询问因为要快速幂所以是 $O(Q\log n)$，但是可以通过预处理 $2$ 的幂优化成 $O(n+\log P+Q)$。

---

### 题解 2：AT_arc190_b L Partition 题解

- 作者：xieziheng（UID 401215）
- 发布时间：2025-01-13 09:53
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/6n5r26po

优雅而美好的题目。

考虑没有限制，显然可以从大到小填，方案就是 $4^{n-1}$。

加上限制之后，可以发现 $(a,b)$ 一定在一个 $k\times k$ 的正方形的边界上。

先看正方形内的方案：

- $k=1$ ： 就是 $1$。

- $(a,b)$ 在角上：$3\times 4^{k-2}$。

- $(a,b)$ 在边上：$2\times 4^{k-2}$。

然后看外面的，设正方形左上角为 $(x,y)$，可以打表找规律发现方案数为 $\binom{n-k}{x-1}\binom{n-k}{y-1}$。

角上的方案可以 $\mathcal{O}(1)$ 算，主要看边上的怎么算。

由对称性，不妨只考虑 $(a,b)$ 在正方形上面的那条边，发现 $x=a,y\in[b+2-k,b-1]$，那么方案为 $\binom{n-k}{a-1}\sum_{i=b+1-k}^{b-2} \binom{n-k}{i}$，记 $f_k$ 为后面那一项，注意到只有 $k$ 是变量且上边界不变，展开即有 $f_k=2f_{k+1}-\binom{n-k-1}{b-2}-\binom{n-k-1}{b-k}$。

于是对于一组询问可以 $\mathcal{O}(1)$ 算，复杂度 $\mathcal{O}(n+q)$。

---

### 题解 3：题解：AT_arc190_b [ARC190B] L Partition

- 作者：2008verser（UID 373254）
- 发布时间：2025-01-13 09:44
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/4bt1urq2

~~前置知识：都是被这场 A 题害得。~~

先想想怎么数 $N\times N$ 的网格有多少种 L 的放法，设为 $F(n)$。

如果我们将 L 从大到小考虑，填完最大的以后，剩下的内容就是独立的了，于是我们有 $F(n)=4F(n-1)$。并且 $F(1)=1$。

这表明，从大到小放置的过程中，每一个时刻留空的区域都是一个正方形。

比如 $(a,b)$，若它在 $k$ 级 L 里，就是说当留空的区域是 $k\times k$ 时，新选的 L 型覆盖到它了。

我们画出一个 $k\times k$ 的正方形，它可以在 $N\times N$ 的网格里随意移动但是 $(a,b)$ 必须要在它内部的边缘。 

当 $(a,b)$ 不在它角落上时，下一步的 L 有两种选法，否则有三种。

对于第一种情况，枚举 $k\times k$ 的位置以后，我们用 $2$ 乘以【从 $N\times N$ 搞到 $k\times k$ 的方案数】乘以 $F(k-1)$，求和。第二种情况是类似的。

那怎么求【从 $N\times N$ 搞到 $k\times k$ 的方案数】呢？

设 $k\times k$ 的矩形上面、左边分别还有 $x,y$ 的空间，则这个矩形的位置就被刻画出来了。

仍然考虑从大到小填 L，每一步相当于将竖着和横着的剩余空间分别选一个，一起减一。

我的方法是用 $n-k$ 个二元组，因为只需要计数，所以 ${n-k\choose x}{n-k\choose y}$ 就是对的。

接下来的工作就是机械地将上面对 $k\times k$ 的矩阵的枚举写成数学式子，没什么难度而且很不好讲，跳过。

总之到最后我们对每个 $1\leq k\leq n$ 求出答案，每次都要计算组合数在 $n-k$ 这一行其中一段的和。

而两行之间要求的部分相差 $O(1)$，经典地将一行的答案乘以 $2$，调整一下边界就可以搞成下一行。

所以最后时间复杂度是 $O(n+q)$。

[AC 链接](https://atcoder.jp/contests/arc190/submissions/61648992)

---

### 题解 4：[ARC190B] L Partition solution

- 作者：Optimistic2（UID 768287）
- 发布时间：2025-01-14 12:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/savhlmad

# [ARC190B] L Partition solution

一道挺好的计数题，主要考察推式子的能力以及对排列组合的理解。

题目大意：
给你一个 $n\times n$ 的矩形，以及矩形上的一个定点 $(x,y)$，求出用 $1 \sim n$ 的 L 型将矩形进行填充，并且第 $k$ 种 L 形必须覆盖这个点的方案数。

多个 $k$。

## 分析

首先考虑从大到小铺，铺 $n-k$ 次就会得到一个 $k\times k$ 的矩形，此时分类讨论定点在角上和在边上的情况，所以将内部和外部的答案乘起来即可。

### 定点在 $k\times k$ 矩形的角上

这种情况比较简单，内部有 $3\times 4^{k-2}$ 种情况，外部考虑有 $\binom{n-k}{x-1}\times \binom{n-k}{y-1}$ 种情况，所以答案为 $3\times 4^{k-2}\times \binom{n-k}{x-1}\times \binom{n-k}{y-1}$。

为什么是 $\binom{n-k}{x-1}\times \binom{n-k}{y-1}$ 呢？

因为考虑每一次铺 L 形的过程，每一次即让上下左右的两边减去 $1$，并且上下不能同时减去，左右不能同时减去，上下和左右的出现次数的和均为 $n-k$，所以可以分两维考虑，即考虑 $x$ 和 $y$ 的匹配，两者相乘即是答案。

注意特判 $k=1$ 的情况，此时答案为 $\binom{n-k}{x-1}\times \binom{n-k}{y-1}$。

### 定点在 $k\times k$ 矩形的边上

内部的计算是类似的，式子是 $2\times 4^{k-2}$，因为只有两种 L 形的铺法了。

外部这种情况比较复杂，考虑矩形的上面一条边（其他的是一样的），发现它的答案是形如 $\sum\limits_{i=B-k+1}^{B-2} \binom{n-k}{i}$ 的和乘上 $\binom{n-k}{A-1}$，发现可以将 $k$ 离线，然后递推来求解，每次从 $k$ 到 $k+1$ 相当于加上两边的组合数并除以 $2$，这个最好自己思考一下，递推证明即可。


总结：一道很好的计数题，主要考察推式子的能力以及对排列组合的理解。

~~可能分讨有点多。~~

code:

https://atcoder.jp/contests/arc190/submissions/61670001

---

### 题解 5：[ARC190B] L Partition

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-10-27 10:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3vhnn46w

小诈骗题？

来个简洁的做法。

### 思路：

考虑从大到小填入 L 形，容易发现每次填完之后会 $n \to n - 1$；我们要算 $(a, b) \in T_k$ 且 $(a, b) \not\in T_{k - 1}$ 的方案数（恰好在边界上），显然可以差分啊，用 $\in T_k$ 的减去 $\in T_{k - 1}$ 的方案数。

考虑怎么算 $(a, b)$ 在 $T_k$ 里面的方案数？你发现两维坐标是**独立**的，对于 $a$ 来说，可以看作初始 $[1, n]$，每次操作可以选择一个端点向里面收缩，要求 $a \in T_k$，考虑容斥一下，用 $a \in T_{k + 1}$ 的减去下一步把 $a$ 删掉的方案数（即 $a$ 刚好是 $T_{k + 1}$ 的端点时）。

具体的，定义 $f_k$ 表示 $a \in T_k$ 的方案数，从 $k + 1$ 转移过来，操作了 $n - k - 1$ 次，因为 $a$ 要是端点，所以要么收缩左端点恰好 $a - 1$ 次，要么收缩右端点恰好 $n - a$ 次，所以组合数一下：

$$f_k = 2f_{k + 1} - \left(\binom{n - k - 1}{a - 1} + \binom{n - k - 1}{n - a} \right)$$

对于 $b$ 同理算 $g$；最后 $f_i, g_i$ 全部乘上 $2^{i - 1}$ 表示剩下操作随便进行就可以。

所以答案是 $(f_k g_k - f_{k - 1} g_{k - 1})$，时间复杂度为 $O(n + q)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define popcnt(x) __builtin_popcountll(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 1e7 + 10, mod = 998244353;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
inline void getadd(int &x, int y){
    x = (x + y >= mod) ? (x + y - mod) : (x + y);
}
inline int add(int x, int y){
    return (x + y >= mod) ? (x + y - mod) : (x + y); 
}
inline void getdec(int &x, int y){
    x = (x < y) ? (x - y + mod) : (x - y);
}
inline int dec(int x, int y){
    return (x < y) ? (x - y + mod) : (x - y);
}
inline int qpow(int a, int b){
    int ans = 1;
    while(b){
        if(b & 1)
          ans = 1ll * ans * a % mod;
        a = 1ll * a * a % mod;
        b >>= 1;
    }
    return ans;
}
int n, a, b, q, k;
int fac[N], ifac[N], f[N], g[N], p2[N];
inline void init(){
    fac[0] = p2[0] = 1;
    for(int i = 1; i < N; ++i){
        fac[i] = 1ll * i * fac[i - 1] % mod;
        p2[i] = 2ll * p2[i - 1] % mod;
    }
    ifac[N - 1] = qpow(fac[N - 1], mod - 2);
    for(int i = N - 2; i >= 0; --i)
      ifac[i] = 1ll * (i + 1) * ifac[i + 1] % mod;
}
inline int binom(int n, int m){
    if(n < m)
      return 0;
    return 1ll * fac[n] * ifac[m] % mod * ifac[n - m] % mod;
}
int main(){
    init();
    n = read(), a = read(), b = read();
    f[n] = g[n] = 1;
    for(int i = n - 1; i >= 1; --i){
        f[i] = dec(2ll * f[i + 1] % mod, add(binom(n - i - 1, a - 1), binom(n - i - 1, n - a)));
        g[i] = dec(2ll * g[i + 1] % mod, add(binom(n - i - 1, b - 1), binom(n - i - 1, n - b)));
        // cerr << i << ' ' << g[i] << '\n';
    }
    for(int i = 1; i <= n; ++i){
        f[i] = 1ll * f[i] * p2[i - 1] % mod, g[i] = 1ll * g[i] * p2[i - 1] % mod;
        // cerr << i << ' ' << f[i] << ' ' << g[i] << '\n';
    }
    q = read();
    while(q--){
        k = read();
        write(dec(1ll * f[k] * g[k] % mod, 1ll * f[k - 1] * g[k - 1] % mod) % mod);
        putchar('\n');
    }
	return 0;
}
```

---

### 题解 6：题解：AT_arc190_b [ARC190B] L Partition

- 作者：louisliang（UID 484796）
- 发布时间：2025-01-13 12:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i9a93tv7

[题目传送门](https://www.luogu.com.cn/problem/AT_arc190_b)

很显然每次填完 L 之后所覆盖的图形为正方形，不然最最后无法填出正方形。现在假设我们已经确定了一个 $k$ 阶的 L，要求它的方案数。

对于 $[1,k-1]$ 阶 L 的放法，每阶的 $4$ 种方向都对应着一种方案，但 $1$ 阶 $4$ 种都是一样的，所以总方案数为 $4^{k-2}$ 种。

对于 $[k+1,n]$ 阶 L 的放法，设其 $k$ 阶 L 离上、下、左、右边界的距离分别为 $a,b,c,d$，那么从中选出那些是覆盖上面的，那些是覆盖左边的，即可唯一确定一种放法，方案数 $\binom{a+b}{a}\binom{c+d}{c}$。

枚举 $(a,b)$ 是在 L 的四个角上或四个方向的边上，角的情况下 L 是确定的，直接算就行了。边上的情况中 L 是可以上下或左右平移的，其式子就是组合数的前缀和。记 $f(n,k)=\sum\limits_{i=0}^k\binom{n}{k}$。显然可以从 $f(n,k)$ 转移到 $f(n,k-1)$ 和 $f(n,k+1)$。又有 
$$\binom{n}{k}=\binom{n-1}{k-1}+\binom{n-1}{k}$$
所以
$$f(n,k)=f(n-1,k-1)+f(n-1,k)$$
$$f(n-1,k)=\frac{f(n,k)+\binom{n-1}{k}}{2}$$
这样我们就能从 $f(n,k)$ 转移到 $f(n-1,k)$ 了。可以观察到总移动次数是 $O(n)$ 的，直接转移即可。

一些注意的点：
- 角的方案要 $\times 3$，边的方案要 $\times 2$。
- 转移的过程中可能会转移到 $f(n,k)$ 中 $k>n$ 的情况，这时候要从 $f(n,n)=2^n$ 去转移。

Code：
```cpp
const int N = 2e7 + 10, MOD = 998244353;
int n, a, b, q;
long long jc[N], jny[N], ny[N], pw2[N];
vector < pair <int, int> > vt, pt;
long long C(int x, int y){
	return jc[y] * jny[x] % MOD * jny[y - x] % MOD; 
}
long long gt(int x, int k){
	if(x < 0)
		return 0;
	auto t = (x < k / 2)? make_pair(0, 1ll) : make_pair(k, pw2[k]);
	for(auto i : vt)
		if(i.first <= k && abs(t.first - x) > abs(i.first - x))
			t = i;
	while(t.first < x)
		t.first++, t.second = (t.second + C(t.first, k)) % MOD;
	while(t.first > x)
		t.second = (t.second - C(t.first, k) + MOD) % MOD, t.first--;
	pt.push_back(t);
	return t.second;
}
long long calc(int a, int b, int c, int d){
	if(a <= 0 || b <= 0 || c > n || d > n)
		return 0;
	return C(a - 1, a - 1 + n - c) * C(b - 1, b - 1 + n - d) % MOD;
}
long long calc(int x, int y, int k){
	int l = max(1, y - k + 2), r = min(n - k + 1, y - 1);
	if(l > r)
		return 0;
	long long t = (gt(r - 1, n - k) - gt(l - 2, n - k) + MOD) % MOD, sum = 0;
	if(x + k - 1 <= n)
		sum = (sum + t * C(x - 1, n - k)) % MOD;
	if(x - k + 1 > 0)
		sum = (sum + t * C(n - x, n - k)) % MOD;
	return sum;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n >> a >> b >> q;
	jc[0] = jc[1] = ny[0] = ny[1] = jny[0] = jny[1] = pw2[0] = 1, pw2[1] = 2;
	for(int i = 2; i <= 2 * n; i++)
		ny[i] = (MOD - MOD / i) * ny[MOD % i] % MOD, jc[i] = jc[i - 1] * i % MOD, jny[i] = jny[i - 1] * ny[i] % MOD, pw2[i] = pw2[i - 1] * 2 % MOD;
	int la = n;
	while(q--){
		int k;
		cin >> k;
		while(la > n - k){
			la--;
			for(auto &i : vt)
				i.second = (i.second + C(i.first, la)) % MOD * ny[2] % MOD;
		}
		pt.clear();
		long long sum = (calc(a, b, k) + calc(b, a, k)) * 2 % MOD;
		if(k > 1)
			sum = (sum +(calc(a - k + 1, b - k + 1, a, b) + calc(a - k + 1, b, a, b + k - 1) + calc(a, b - k + 1, a + k - 1, b) + calc(a, b, a + k - 1, b + k - 1)) * 3) % MOD;
		else
			sum = (sum + calc(a, b, a, b)) % MOD;
		swap(pt, vt);
		sort(vt.begin(), vt.end());
		vt.erase(unique(vt.begin(), vt.end()), vt.end());
		cout << sum * pw2[max(0, k - 2) * 2] % MOD << "\n";
	}
}
```

---

### 题解 7：题解：AT_arc190_b [ARC190B] L Partition

- 作者：Coffins（UID 615965）
- 发布时间：2025-01-13 17:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3uafdv0g

套路题。

首先考虑把条件刻画的有个人样。我们考虑从大到小放 L 型，这样每次操作都是在一个正方形中仍取一个角作为 L 的中间。我们不妨考虑 $(a,b)$ 这个点在每次操作的时候在方形内部的位置，这样每次操作都是移动向 $(a,b),(a-1,b),(a,b-1),(a-1,b-1)$ 四个点之一，如果在 $n-k$ 次操作后恰好在以 $(1,1),(k,k)$ 为两个顶点的正方形的边上就会有一个 2 的贡献，特别的，在角上会有一个 3 的贡献，最后再乘上 $4^{k-2}$ 即可。

于是就转化成了一个方格走点问题。

我们设在 $(a,b)$ 通过 $c$ 步走到 $(a-i,b-j)$ 的方案数为 $f(c,i,j)$（因为显然与 $a,b$ 的值无关），然后打个表发现 $f(c,i,j)=\dbinom{c}{i}\dbinom{c}{i}$。原因其实也显然，因为两维可以拆开考虑，每维都是显然的组合数。

然后就可以做到每次查询 $O(n)$ 了。

然后如果你把 $O(n)$ 写出来就会发现你需要对于每一个 $k$ 快速计算 $\sum\limits_{i=a-k+1}^{a-2}\dbinom{n-k}{i}$（$b$ 类似），这个东西显然可以递推过去，然后就完事了，复杂度 $O(n+q\log p)$（其实 log 也可以不要）。

~~你怎么知道我系数写错了调了 40min~~

https://atcoder.jp/contests/arc190/submissions/61642315

---

### 题解 8：题解：AT_arc190_b [ARC190B] L Partition

- 作者：int_R（UID 469312）
- 发布时间：2025-01-13 14:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gly24kwt

感觉赛时最大的问题是没有想到把两维独立开。

----

考虑按从大到小的顺序填入 $k$ 级 L-shape，那么每次会把一个 $k$ 级正方形占掉两条邻边，变成一个$k-1$ 级正方形。

要求 $(a,b)$ 在 $k$ 级 L-shape 中，就相当于要求 $(a,b)$ 属于 $k$ 级正方形，而不属于 $k-1$ 级正方形，于是可以差分。

仅考虑使横坐标满足限制，即现在有若干条长度为 $k,k+1,\cdots,n$ 的区间，要求 $a\in I_k\subsetneq I_{k+1}\subsetneq\cdots\subsetneq I_n = [1,n]$，发现这样两维就独立开了。

----

$a\in I_k$ 时 $a\in I_{k+1}$，一个长度为 $k+1$ 的区间是“丢掉”了一个端点来得到一个长度为 $k$ 的区间的，当“丢掉”了 $a$ 后就不合法了，也就是我们要减去这样的区间的个数。

到 $k+1$ 级区间时相当于做了 $n-k-1$ 次操作，要求一个端点为 $a$ 就是在 $a$ 前面做了 $a-1$ 次操作，或者在 $a$ 后面做了 $n-a$ 次操作，于是 $f_k=2f_{k+1}-(\binom{n-k-1}{a-1}+\binom{n-k-1}{n-a})$。

---

### 题解 9：题解：AT_arc190_b [ARC190B] L Partition

- 作者：Daniope1266（UID 1024631）
- 发布时间：2026-09-24 13:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iu6m4t4c

![](https://cdn.luogu.com.cn/upload/image_hosting/o1uq11w7.webp)

先扔个图。

不妨钦定所有 L 都在左上。

你考虑你当前在 $1$ 的位置。

对于最外层黄色的 L，考虑 $4$ 种情况，然后你相对于白色（最内侧的 L），是（不动/左/上/左上）。

![](https://cdn.luogu.com.cn/upload/image_hosting/cprm90eq.webp)

然后你考虑最后一层，如果你最终走到的路径，角上有 $3$ 种情况（除了对向的 L 都可以），否则有 $2$ 种情况。

然后你最后一层走好后，里面的若干个 L 可以任意放置，是 $4^{k-2}$。

然后行和列是独立的，然后就组合数算即可。


对于询问 $k$，你需要走 $n-k$ 步，
到达位置 $(a-i,\,b-j)$ 的方案数为 $\binom{n-k}{i}\binom{n-k}{j}$。

你考虑第 $k$ 层的贡献。

设：
$$
F(k)=\sum_{i=a-k}^{a-1}\binom{n-k}{i},G(k)=\sum_{j=b-k}^{b-1}\binom{n-k}{j}
$$
$F(k)$ 为行方向合法方案数，$G(k)$ 为列方向合法方案数。

初始：
$$
F(1)=\binom{n-1}{a-1},G(1)=\binom{n-1}{b-1}
$$

推 $F$ 的式子：
$$
F(k+1)=\sum_{i=a-k-1}^{a-1}\binom{n-k-1}{i}
$$
帕斯卡恒等式：
$$
\binom{n-k}{i}=\binom{n-k-1}{i}+\binom{n-k-1}{i-1}
$$
$$
F(k)=\sum_{i=a-k}^{a-1}\binom{n-k-1}{i}+\sum_{i=a-k}^{a-1}\binom{n-k-1}{i-1}
$$
$$
F(k)=2\sum_{i=a-k}^{a-2}\binom{n-k-1}{i}+\binom{n-k-1}{a-k-1}+\binom{n-k-1}{a-1}
$$
然后我们惊讶的发现：
$$
F(k+1)=\sum_{i=a-k}^{a-2}\binom{n-k-1}{i}+\binom{n-k-1}{a-k-1}+\binom{n-k-1}{a-1}
$$
$$
F(k+1)=\frac{F(k)+\binom{n-k-1}{a-k-1}+\binom{n-k-1}{a-1}}{2}
$$
$G$ 同理。



若在边界行，列有 $G(k)$ 种，朝向有 $2$ 种，贡献
$$
2\left(\binom{n-k}{a-1}+\binom{n-k}{a-k}\right)G(k)
$$
若在边界列，行有 $F(k)$ 种，朝向有 $2$ 种，贡献
$$
2\left(\binom{n-k}{b-1}+\binom{n-k}{b-k}\right)F(k)
$$
角被重复计算，减去（$2+2-3$）：
$$
\binom{n-k}{a-1}\binom{n-k}{b-1}+\binom{n-k}{a-1}\binom{n-k}{b-k}+\binom{n-k}{a-k}\binom{n-k}{b-1}+\binom{n-k}{a-k}\binom{n-k}{b-k}
$$
所以可以求了，整个的式子建议看代码。

$O(n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define endl "\n"
#define FOR(n) for(int i=1;i<=n;i++)
#define V vector
#define pb push_back
const int _ = 10000005, mod = 998244353, INF = 922337203685775807ll;
const int iv=(mod+1)/2;
const string FLNM="";
int n,q,a,b;
int F[_],IF[_],ans[_];
int qpow(int a,int b=mod-2){
    int ans=1,res=a;
    while(b){
        if(b&1)ans=ans*res%mod;
        res=res*res%mod;
        b>>=1;
    }
    return ans;
}
int C(int n,int m){
    if(m<0||m>n)return 0;
    return F[n]*IF[m]%mod*IF[n-m]%mod;
}
signed main() {
    if(FLNM!="")freopen((FLNM+".in").c_str(),"r",stdin),freopen((FLNM+".out").c_str(),"w",stdout);
    ios::sync_with_stdio(0),cin.tie(0);
    cin>>n>>a>>b;
    F[0]=1;
    FOR(_-1)F[i]=F[i-1]*i%mod;
    IF[_-1]=qpow(F[_-1]);
    for(int i=_-2;i;i--)IF[i]=IF[i+1]*(i+1)%mod;
    IF[0]=1;
    int A=C(n-1,a-1),B=C(n-1,b-1),P=1;
    for(int k=1;k<=n;k++){
        if(k>=3)P=P*4%mod;
        if(k==1)ans[k]=A*B%mod;
        else{
            ans[k]=P*
            ((
                (C(n-k,a-1)+C(n-k,a-k))%mod*B*2%mod+
                (C(n-k,b-1)+C(n-k,b-k))%mod*A*2%mod+
                -C(n-k,a-1)*C(n-k,b-1)%mod
                -C(n-k,a-1)*C(n-k,b-k)%mod
                -C(n-k,a-k)*C(n-k,b-1)%mod
                -C(n-k,a-k)*C(n-k,b-k)%mod

            )%mod+mod)%mod;
        }
        A=(A+C(n-k-1,a-1)+C(n-k-1,a-k-1))%mod*iv%mod;
        B=(B+C(n-k-1,b-1)+C(n-k-1,b-k-1))%mod*iv%mod;
    }
    int q,p;
    cin>>q;
    while(q--){
        cin>>p;
        cout<<ans[p]<<endl;
    }
}
```

---

### 题解 10：题解：AT_arc190_b [ARC190B] L Partition

- 作者：AC_Lover（UID 696279）
- 发布时间：2026-02-27 20:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/juo1nnp0

脑残暴力计算题。

将这个 $\texttt{L}$ 型删除看作每次选择上/下边界、左/右边界同时缩短 $1$ 单位。考虑怎么刻画 $(a,b)$ 在 $K-\texttt{L}$ 被恰好删掉，那么就是在 $N-K$ 次收缩后会剩下一个 $K\times K$ 的区域，而 $(a,b)$ 恰好在这个矩形的外边界上，分类讨论一下：

- $(a,b)$ 在这个矩形的角上。

  那么之后的那次收缩就有 $3$ 种方法覆盖这个点，而再之后的 $K-1$ 次收缩除了最后一次都有 $4$ 种方法，因此内部的方案数就是 $3\times 4^{K-2}$。而对于外部，我们考虑先令这个矩形的左上角为 $(A,B)$，那么四个角可以平移四次做到。那么上边界就有 $(A-1)$ 个单位可以减去，左边界就有 $(B-1)$ 个单位可以减去。我的想法是将这些收缩看作两个独立的上/下边界收缩和左/右边界收缩，那么对于上下边界，就是总共 $N-K$ 次操作选出来 $(A-1)$ 个用来收缩上边界，方案数就是 $\binom{N-K}{A-1}$，左右边界就是 $\binom{N-K}{B-1}$，总方案数就是 $\binom{N-K}{A-1}\binom{N-K}{B-1}$。于是这部分可以直接 $O(1)$ 算。

- $(a,b)$ 在这个矩形的边（不包括角）上。

  那么同理可以分析出内部的方案数是 $2\times 4^{K-2}$。对于外部，我们还是先令 $(A,B)$ 位于这个矩形的上边界，于是根据上面的分析，这个的方案数就是：

  $$
  \sum_{i=1}^{K-2}\binom{N-K}{A-i-1}\times \binom{N-K}{B-1} \\

  =\sum_{i=A-K+1}^{A-2}\binom{N-K}{i}\times \binom{N-K}{B-1} 
  $$

  令 $f(K)=\sum\limits_{i=A-K+1}^{A-2}\binom{N-K}{i}$，考虑如何求 $f(K)$，直接求时间复杂度 $O(K)$，无法通过，不过由于我们是多组询问，考虑是否可以**通过递推求出所有 $f(K)$**。来推导一下：

  $$

  \begin{aligned}
  f(K) &=\sum_{i=A-K+1}^{A-2}\binom{N-K}{i} \\

       &=\sum_{i=A-K+1}^{A-2}\binom{N-K-1}{i}+\sum_{i=A-K+1}^{A-2}\binom{N-K-1}{i-1} \\

       &=\sum_{i=A-K}^{A-2}\binom{N-K-1}{i}-\binom{N-K-1}{A-K}+\sum_{i=A-K}^{A-3}\binom{N-K-1}{i} \\

       &=f(K+1)-\binom{N-K-1}{A-K}+\sum_{i=A-K}^{A-2}\binom{N-K-1}{i}-\binom{N-K-1}{A-2} \\

       &=2f(K+1)-\binom{N-K-1}{A-K}-\binom{N-K-1}{A-2} \\

  \end{aligned}

  $$

  于是递推式：$f(K+1)=\dfrac{f(K)+\binom{N-K-1}{A-K}+\binom{N-K-1}{A-1}}{2}$。

  解决了！我们于是可以 $O(N)$ 递推出所有 $f$，然后这种情况也得到解决。

总时间复杂度 $O(N+Q)$。

[Submission](https://atcoder.jp/contests/arc190/submissions/73654435)

---

### 题解 11：题解：AT_arc190_b [ARC190B] L Partition

- 作者：zhengpie（UID 677078）
- 发布时间：2026-01-06 22:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b0zjtwx2

### 1.思路

看到这种填充的题目，显然考虑从大往小去填，因为大的方块一般要求更多。

于是我们从级别为 $n$ 的 L-shape 开始填，由 L-shape 的定义可知每次填完后留下的空白部分一定是**正方形**。

考虑用 $f_i$ 记录格子 $(a,b)$ 在级别为 $i$ 的 L-shape 上的方案总数，那么我们可以把 $(a,b)$ 在某个正方形上的“相对位置”进行讨论，即这个格子在正方形的角上或是边上。

#### 格子 $(a,b)$ 在 $l\times l$ 的正方形的角上的情形

此时我们分两步进行分析。

::::info[正方形内部的情况数]
考虑这个正方形除掉刚填上的 L-shape 的情况总数，即内部的情况数，不难发现有 $4^{l-2}$ 种，又因为此时的 L-shape 有 $3$ 种填法，所以一共是 $3\times 4^{l-2}$ 种情况。
::::

::::info[正方形外部的情况数]
考虑外部除掉这个 $l\times l$ 的正方形后外部的情况总数。此时你会发现两个维度是独立的，于是容易推出该部分的式子：$\begin{pmatrix}{n-l}\\{a-1}\end{pmatrix} \times \begin{pmatrix}{n-l}\\{b-1}\end{pmatrix}$。
::::

接着，根据我们小学就学过的乘法原理，把这两个部分的结果相乘就好了。

#### 格子 $(a,b)$ 在 $l\times l$ 的正方形的边上的情形

同样的，分两步分析。

::::info[正方形内部的情况数]
跟在角上的情况基本一样，但是此时的 L-shape 只有 $2$ 种填法，所以一共是 $2\times 4^{l-2}$ 种情况。
::::

::::info[正方形外部的情况数]
除掉 $l\times l$ 的正方形，考虑外部的情形。这里情况比较复杂，跟角上的情况不太一样。由对称性，不妨只考虑左边这条边，发现它的答案是

$$\begin{pmatrix}{n-l}\\{y-1}\end{pmatrix} \times \sum_{i=x-l+1}^{x-2}\begin{pmatrix}{n-l}\\{i}\end{pmatrix}$$

这个式子显然是可以递推的，然后再对其他边做类似的处理就可以了。
::::

同样的将两部分结果相乘即可。

最后，再将分类讨论的两种类型答案相加就做完了，时间复杂度 $O(n+q)$。

### 2.细节

格子 $(a,b)$ 在 $l*l$ 的正方形的角上的时候，记得特判，此时答案为 $\begin{pmatrix}{n-l}\\{a-1}\end{pmatrix} \times \begin{pmatrix}{n-l}\\{b-1}\end{pmatrix}$。

### 3.代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
const int mod = 998244353;
int n,A,B,q,fac[20000005],inv[20000005],ans[20000005],fr[20000005],fc[20000005],pow4[20000005],isr,isc;
int qpow(int a,int b)
{
	int t = 1;
	while(b > 0)
	{
		if(b & 1) t = t * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return t;
}
void init()
{
    pow4[0] = fac[0] = inv[0]= 1;
    for(int i = 1;i <= n;i++)
    {
        fac[i] = fac[i - 1] * i % mod;
        inv[i] = qpow(fac[i],mod - 2);
        pow4[i] = pow4[i - 1] * 4ll % mod;
    }
    return;
}
int C(int a,int b)
{
    if(a < 0 || b < 0 || a < b) return 0;
    return fac[a] % mod * inv[b] % mod * inv[a - b] % mod;
}
signed main()
{
    ioimprove();
    cin>>n>>A>>B>>q;init();
    for(int k = 1;k <= n;k++)
    {
        //预处理边上的式子
        if(!isr && B - k + 1 <= B - 2)
        {
            for(int i = B - k + 1;i <= B - 2;i++) fr[k] = (fr[k] + C(n - k,i)) % mod;
            isr = 1;
        }
        else if(isr) fr[k] = (fr[k - 1] % mod + C(n - k,B - k + 1) + C(n - k,B - 2)) * ((mod + 1) >> 1ll) % mod;
        if(!isc && A - k + 1 <= A - 2)
        {
            for(int i = A - k + 1;i <= A - 2;i++) fc[k] = (fc[k] + C(n - k,i)) % mod;
            isc = 1;
        }
        else if(isc) fc[k] = (fc[k - 1] % mod + C(n - k,A - k + 1) + C(n - k,A - 2)) * ((mod + 1) >> 1ll) % mod;
        if(k == 1) ans[k] = C(n - k,A - 1) * C(n - k,B - 1) % mod;//k = 1时记得特判
        else
        {
            //角上的情形
            if(A >= 1ll && A <= n && B >= 1ll && B <= n) ans[k] = (ans[k] + (C(n - k,A - 1) * C(n - k,B - 1) % mod * 3ll * pow4[k - 2] % mod)) % mod;
            if((A - k + 1) >= 1ll && (A - k + 1) <= n && B >= 1ll && B <= n) ans[k] = (ans[k] + (C(n - k,(A - k + 1) - 1) * C(n - k,B - 1) % mod * 3ll * pow4[k - 2] % mod)) % mod;
            if(A >= 1ll && A <= n && (B - k + 1) >= 1ll && (B - k + 1) <= n) ans[k] = (ans[k] + (C(n - k,A - 1) * C(n - k,(B - k + 1) - 1) % mod * 3ll * pow4[k - 2] % mod)) % mod;
            if((A - k + 1) >= 1ll && (A - k + 1) <= n && (B - k + 1) >= 1ll && (B - k + 1) <= n) ans[k] = (ans[k] + (C(n - k,(A - k + 1) - 1) * C(n - k,(B - k + 1) - 1) % mod * 3ll * pow4[k - 2] % mod)) % mod;
            //边上的情形
            ans[k] = (ans[k] + C(n - k,A - 1) * fr[k] % mod * 2ll * pow4[k - 2] % mod) % mod;
            ans[k] = (ans[k] + C(n - k,A - k) * fr[k] % mod * 2ll * pow4[k - 2] % mod) % mod;
            ans[k] = (ans[k] + C(n - k,B - 1) * fc[k] % mod * 2ll * pow4[k - 2] % mod) % mod;
            ans[k] = (ans[k] + C(n - k,B - k) * fc[k] % mod * 2ll * pow4[k - 2] % mod) % mod;
        }
    }
    while(q--)
    {
        int k;
        cin>>k;
        cout<<ans[k]<<"\n";
    }
	return 0;
}
```

---

### 题解 12：题解：AT_arc190_b [ARC190B] L Partition

- 作者：WaterM（UID 943083）
- 发布时间：2025-01-24 15:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z5lmiad2

我们把题意转化一下：（从 $n$ 级 L-shape 开始倒着填）每次操作就是删去首或尾行、首或尾列，在第 $n-k$ 次操作后（填 $k+1$ 级 L-shape 后），$(a,b)$ 刚好在剩下正方形的边缘上。  
也就是说，我们剩下的一定是个 $k \times k$ 的正方形。

有一个思路：确定剩余的 $k \times k$ 正方形（左上角）的位置 $(x,y)$，计算其【外部贡献】和【内部贡献】。  
若 $(x, y)$ 确定，发现行列独立，用删行删列的方式理解，【外部贡献】就有 $\binom{n-k}{x-1} \binom{n-k}{y-1}$ 种方案。

我们将 $(a, b)$ 分为在剩余正方形的顶点处和边上：

- 顶点处：$k$ 级 L-shape 有 $3$ 种填法，【内部贡献】为 $3 \times 4^{k-2}$。此时 $(x, y)$ 是可以直接算出来的，故【外部贡献】可以 $O(1)$ 计算。
- 边上（不在顶点上）：$k$ 级 L-shape 有 $2$ 种填法，【内部贡献】为 $2 \times 4^{k-2}$。我们不妨令正方形的上边贴着 $(a, b)$，则 $x=a,y \in [b-k+2,b-1]$，即 $i = y-1 \in [b-k+1,b-2]$，其他情况对称处理。故一部分【外部贡献】为：
  $$
  \binom{n-k}{a-1} \sum_{i=b-k+1}^{b-2}\binom{n-k}{i}
  $$
  记 $f_k = \sum_{i=b-k+1}^{b-2}\binom{n-k}{i}$，于是：
  $$
  \begin{aligned}
  f_k &= \sum_{i=b-k+1}^{b-2} \left [ \binom{n-k-1}{i} + \binom{n-k-1}{i-1} \right] \\
  &= \sum_{i=b-(k+1)+2}^{b-2} \binom{n-(k+1)}{i} + \sum_{i=b-(k+1)}^{b-3}\binom{n-(k+1)}{i} \\
  &= \left [ \sum_{i=b-(k+1)+1}^{b-2} \binom{n-(k+1)}{i} \right ] - \binom{n-k-1}{b-k} + \left  [\sum_{i=b-(k+1)+1}^{b-2} \binom{n-(k+1)}{i} \right ] - \binom{n-k-1}{b-2}\\
  &= f_{k+1} - \binom{n-k-1}{i} + f_{k+1} - \binom{n-k-1}{b-2} \\
  &= 2f_{k+1} - \binom{n-k-1}{i} - \binom{n-k-1}{b-2}
  \end{aligned}
  $$
  就可以 $O(n)$ 预处理出 $f$ 数组，$O(1)$ 询问了。

有一个小技巧，在对称处理的时候，只需要把 $(a, b)$【转】几下，每【转】一下算一次贡献，具体见代码。

时间复杂度 $O(n+q)$。

```cpp
#include <bits/stdc++.h>
#define inf 0x3f3f3f3f
#define Linf 0x3f3f3f3f3f3f3f3f
#define pii pair<int, int> 
#define all(v) v.begin(), v.end()
#define int long long
using namespace std;

//#define filename "xxx" 
#define FileOperations() freopen(filename".in", "r", stdin), freopen(filename".out", "w", stdout)
//#define multi_cases 1

namespace Traveller {
	const int N = 1e7+2, P = 998244353;
	void vadd(int &a, int b) { a = (a + b) % P; }
	const int dir[4][2] = {{0, 0}, {0, -1}, {-1, 0}, {-1, -1}};
	
	int n, a[4], b[4], q;
	
	int frac[N], inv[N], frac_inv[N];
	int pow4[N];
	void init() {
		inv[1] = 1;
		for(int i = 2; i <= n; ++i) inv[i] = (P - P/i) * inv[P % i] % P;
		frac[0] = frac_inv[0] = pow4[0] = 1;
		for(int i = 1; i <= n; ++i)
			frac[i] = frac[i-1] * i % P, 
			frac_inv[i] = frac_inv[i-1] * inv[i] % P,
			pow4[i] = pow4[i-1] * 4 % P;
	}
	int C(int n, int m) {
		if(n < 0 || m < 0 || n < m) return 0;
		return frac[n] * frac_inv[m] % P * frac_inv[n-m] % P; 
	}
	
	int f[4][N];
	void update(int *f, int a, int b) {
		for(int y = b-n+1; y <= b-2; ++y) vadd(f[n], C(0, y));
		for(int k = n-1; k >= 3; --k)
			f[k] = (2 * f[k+1] - C(n-k-1, b-k) - C(n-k-1, b-2) + 2*P) % P;
	}
	int query(int k) {
		if(k == 1) return C(n-1, a[0]-1) * C(n-1, b[0]-1) % P;
		int res = 0;
		for(int o = 0; o < 4; ++o)
			vadd(res, C(n-k, a[o]-1) * f[o][k] % P * 2 * pow4[k-2] % P);
		for(int o = 0; o < 4; ++o) {
			int x = a[0] + dir[o][0] * (k-1), y = b[0] + dir[o][1] * (k-1);
			vadd(res, C(n-k, x-1) * C(n-k, y-1) % P * 3 * pow4[k-2] % P);
		}
		return res;
	}
	
	void main() {
		cin >> n >> a[0] >> b[0] >> q;
		
		init();
		for(int o = 1; o < 4; ++o) a[o] = b[o-1], b[o] = n - a[o-1] + 1;
		for(int o = 0; o < 4; ++o) update(f[o], a[o], b[o]);
		
		for(int i = 1, k; i <= q; ++i) {
			scanf("%lld", &k);
			printf("%lld\n", query(k));
		}
	}
}

signed main() {
#ifdef filename
	FileOperations();
#endif
	
	signed _ = 1;
#ifdef multi_cases
	scanf("%d", &_);
#endif
	while(_--) Traveller::main();
	return 0;
}
```

---

### 题解 13：题解：AT_arc190_b [ARC190B] L Partition

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-11-13 18:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dz4kjsr6

$O(n^2)$ 做法是简单的，难点在于优化。

设 $f_k=\sum_{i=a-k}^{a-1} \binom{n-k}{i}$，由于想要凑出递推式，我们：

$$

\begin{align*} 2 f_{k+1} &=2 \sum_{i=a-k-1}^{a-1} \binom{n-k-1}{i} \\
  & =\sum_{i=a-k}^{a-1} \binom{n-k-1}{i} + \sum_{i=a-k}^{a-1} \binom{n-k-1}{i-1} + \binom{n-k-1}{a-k-1} +\binom{n-k-1}{a-1} \\
  &=\sum_{i=a-k}^{a-1} \binom{n-k}{i} + \binom{n-k-1}{a-k-1} +\binom{n-k-1}{a-1} \\

  &= f_{k} + \binom{n-k-1}{a-k-1} +\binom{n-k-1}{a-1}

\end{align*}
$$
于是我们能线性预处理出 $f$ 数组，对于 $b$ 同理。详见代码。

```cpp
/*

		2025.11.8

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
typedef unordered_map<int,int>ump;
const int MAXN=10000005,mod=998244353,inf=0x3f3f3f3f;
int A[MAXN],B[MAXN],T[MAXN],S[MAXN];
int n,m,a,b,k,inv2;
int fa[MAXN],fb[MAXN];
inline int gt(int x){return (x%mod+mod)%mod;}
int C(int x,int y){
	if(x<0||x>y)return 0;
	return A[y]*B[x]%mod*B[y-x]%mod;
}
void solve(){
	cin>>k;
	if(k==1){cout<<C(a-1,n-1)*C(b-1,n-1)%mod<<'\n';return ;}
	int ans=0;
	if(b+k-1<=n)ans=(ans+C(b-1,n-k)*fa[k])%mod;
	if(a+k-1<=n)ans=(ans+C(a-1,n-k)*fb[k])%mod;
	if(a+k-1<=n&&b+k-1<=n)ans=(ans-C(a-1,n-k)*C(b-1,n-k))%mod;
	if(b+k-1<=n)ans=(ans+C(b-1,n-k)*fa[k])%mod;
	if(a-k+1>=1)ans=(ans+C(a-k,n-k)*fb[k])%mod;
	if(a-k+1>=1&&b+k-1<=n)ans=(ans-C(a-k,n-k)*C(b-1,n-k))%mod;
	if(b-k+1>=1)ans=(ans+C(b-k,n-k)*fa[k])%mod;
	if(a-k+1>=1)ans=(ans+C(a-k,n-k)*fb[k])%mod;
	if(a-k+1>=1&&b-k+1>=1)ans=(ans-C(a-k,n-k)*C(b-k,n-k))%mod;
	if(b-k+1>=1)ans=(ans+C(b-k,n-k)*fa[k])%mod;
	if(a+k-1<=n)ans=(ans+C(a-1,n-k)*fb[k])%mod;
	if(a+k-1<=n&&b-k+1>=1)ans=(ans-C(a-1,n-k)*C(b-k,n-k))%mod;
	cout<<gt(ans*S[k-1])<<"\n";
}
int pw(int base,int t){
	int ans=1;
	while(t){
		if(t&1)ans=ans*base%mod;
		base=base*base%mod,t>>=1;
	}
	return ans;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	A[0]=B[0]=S[0]=1,S[1]=1;inv2=pw(2,mod-2);
	for(int i=1;i<MAXN-1;i++)A[i]=A[i-1]*i%mod,S[i+1]=S[i]*4%mod;
	for(int i=MAXN-2,t=pw(A[MAXN-2],mod-2);i>=1;i--)B[i]=t,t=t*i%mod;
	cin>>n>>a>>b>>m;
	fa[1]=C(a-1,n-1);fb[1]=C(b-1,n-1);
	for(int i=2;i<=n;i++){
		fa[i]=(fa[i-1]+C(a-i,n-i)+C(a-1,n-i))%mod*inv2%mod;
		fb[i]=(fb[i-1]+C(b-i,n-i)+C(b-1,n-i))%mod*inv2%mod;
	}
	while(m--)solve();
	return 0;
}
```

---

### 题解 14：题解：AT_arc190_b [ARC190B] L Partition

- 作者：wwwwwza（UID 559526）
- 发布时间：2025-11-03 16:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uenjr3em

考虑经过 $n-k$ 次放置后 $(a,b)$ 在空的 $k\times k$ 网格中的位置，发现每进行一次放置，$a$ 都能选择是否进行一次 $-1$ 操作，$b$ 同理。

在放置级别为 $k$ 的 L 型时，$(a,b)$ 必须要在网格的边缘，即 $a=1$ 或 $a=k$ 或 $b=1$ 或 $b=k$。

除了 $k=1$ 的情况答案为 $\binom{n-1}{a-1}\times\binom{n-1}{b-1}$，其他情况当放置级别为 $k$ 的 L 型有 $4$ 种情况，所以覆盖 $(a,b)$ 的情况不只有一种。

设 $f_{x,y}=\binom{n-k}{a-x}\times \binom{n-k}{b-y}$，表示放置了 $n-k$ 次后原 $(a,b)$ 现在在 $(x,y)$ 的放置方案数。

所以答案为 $(\sum\limits_{i=1}^k f_{1,i}+f_{k,i}+f_{i,1}+f_{i,k})\times 2-f_{1,1}-f_{1,k}-f_{k,1}-f_{k,k}$。

组合数自行推导，时间复杂度 $O(n)$。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e7+5,mod=998244353,inv2=(mod+1)/2;
int n,q,a,b,fac[N],inv[N];
bool vis[N];
int ksm(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=res*a%mod;
		a=a*a%mod,b>>=1;
	}
	return res;
}
int c(int n,int m){
	if(n<0||m<0||n<m)return 0;
	return fac[n]*(inv[m]*inv[n-m]%mod)%mod;
}
int calc(int x,int y,int k){
	return c(n-k,a-x)*c(n-k,b-y)%mod;
}
void init(int n){
	fac[0]=1;
	for(int i=1;i<=n;i++)fac[i]=fac[i-1]*i%mod;
	inv[n]=ksm(fac[n],mod-2);
	for(int i=n-1;i>=0;i--)inv[i]=inv[i+1]*(i+1)%mod;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	init(10000000);
	cin >>n>>a>>b>>q;
	for(int i=1,k;i<=q;i++)cin >>k,vis[k]=1;
	for(int i=1,pw=1,A=c(n-1,a-1),B=c(n-1,b-1);i<=n;i++){
		if(i>=3)pw=pw*4%mod;
		if(vis[i]){
			if(i==1)cout <<A*B%mod<<"\n";
			else{
				int ans=(c(n-i,a-1)+c(n-i,a-i))*B%mod+(c(n-i,b-1)+c(n-i,b-i))*A%mod;
				ans=(2*ans-calc(1,1,i)-calc(1,i,i)-calc(i,1,i)-calc(i,i,i)+mod*4)%mod; 
				ans=ans*pw%mod;
				cout <<ans<<"\n";
			}
		}
		A=(A+c(n-i-1,a-1)+c(n-i-1,a-i-1))*inv2%mod;
		B=(B+c(n-i-1,b-1)+c(n-i-1,b-i-1))*inv2%mod;
	}
	return 0;
}

```

---

### 题解 15：题解：AT_arc190_b [ARC190B] L Partition

- 作者：Claire0918（UID 660816）
- 发布时间：2025-02-17 21:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lwmwybib

我们首先重新定义组合数
$$
{n \choose m} = 
\begin{cases}
n^{\underline{m}} & m \geq 0, n \geq m\\
0 & \text{otherwise}\\
\end{cases}
$$
此时无论如何都有 $\displaystyle {n \choose m} = {n - 1 \choose m} + {n - 1 \choose m - 1}$。

我们有一个定理：填入 $n$ 个 L 形的方案数 $f(n) = 4^{n - 1}$。这是因为显然有 $f(1) = 1$。在填完 $n - 1$ 个后，第 $n$ 个有 $4$ 种填的方案，所以 $f(n) = 4f(n - 1)$。归纳证得 $f(n) = 4^{n - 1}$。

---

从小往大填入是难以计算的，我们考虑从大到小填入。不难发现填入一个 L 形等价于在上方或下方删除一行，左侧或右侧删除一列，且行和列的删除互相独立。

换而言之，原本的 $(a, b)$ 在填入一个后可以变成 $(x, y)$，其中 $x \in \{a, a - 1\}, y \in \{b, b - 1\}$。

我们来考量填入 $n - k$ 个比第 $k$ 个大的 L 形之后 $(a, b)$ 需要变成什么样的 $(x, y)$ 才能被第 $k$ 大的 L 形覆盖。

---

$(x, y)$ 在角上，即 $x \in \{1, k\}$ 且 $y \in \{1, k\}$。在 $n - k$ 次操作中将 $a$ 变化成 $1$ 的方案数为 $\displaystyle {n - k \choose a - 1}$，同理得到总操作方式 $\displaystyle ({n - k \choose a - 1} + {n - k \choose a - k})({n - k \choose b - 1} + {n - k \choose b - k})$。每一个 $(x, y)$ 可以被 $3$ 种 L 形覆盖，并且我们还要考虑剩余 $k - 1$ 个 L 形的方案数，所以答案还要乘上 $3 \times 4^{k - 2}$。

---

$(x, y)$ 在边上且不在角上，即 $x \in [2, k - 1]$ 且 $y \in \{1, k\}$ 或 $x \in \{1, k\}$ 且 $y \in [2, k - 1]$。我们仅考量 $x \in [2, k - 1]$ 的情况。如果我们在 $n - k$ 次操作中选取了 $p$ 次操作使得 $x \gets x - 1$，因为 $x \in [2, k - 1]$，所以 $a - p \in [2, k - 1]$，解得 $p \in [a - k + 1, a - 2]$，所以方案数为 $\displaystyle f_k = \sum_{i = a - k + 1}^{a - 2} {n - k \choose i}$。

直接计算单次复杂度是 $\mathcal{O}(n)$ 的，考虑预处理。我们有
$$
\begin{aligned}
&2f_{k + 1}\\
&= 2\sum_{i = a - k}^{a - 2} {n - k - 1 \choose i}\\
&= \sum_{i = a - k + 1}^{a - 2} {n - k - 1 \choose i} + \sum_{i = a - k + 1}^{a - 2} {n - k - 1 \choose i - 1} + {n - k - 1 \choose a - k} + {n - k - 1 \choose a - 2}\\
&= \sum_{i = a - k + 1}^{a - 2} ({n - k - 1 \choose i} + {n - k - 1 \choose i - 1}) + {n - k - 1 \choose a - k} + {n - k - 1 \choose a - 2}\\
&= \sum_{i = a - k + 1}^{a - 2} {n - k \choose i} + {n - k - 1 \choose a - k} + {n - k - 1 \choose a - 2}\\
&= f_k + {n - k - 1 \choose a - k} + {n - k - 1 \choose a - 2}\\
\end{aligned}
$$
所以 $\displaystyle f_{k + 1} = \frac{f_k + {n - k - 1 \choose a - k} + {n - k - 1 \choose a - 2}}{2}$。又有初始化 $f_3 = {n - k \choose a - 2}$，直接 $\mathcal{O}(n)$ 转移即可。

类似地，我们设 $\displaystyle g_k = \sum_{i = b - k + 1}^{b - 2} {n - k \choose i}$，类似 $f_k$ 进行转移，那么总操作方案数为
$$
f_k \times ({n - k \choose b - 1} + {n - k \choose b - k}) + g_k \times ({n - k \choose a - 1} + {n - k \choose a - k})
$$
每一个 $(x, y)$ 可以被 $2$ 种 L 形覆盖，同时我们还要考虑剩余 $k - 1$ 个的方案数，所以答案乘上 $2 \times 4^{k - 2}$。

---

注意在 $k = 1$ 时上述方法显然不适用，特判即可。

时间复杂度 $\mathcal{O}(n + q\log n)$。

Code：
```cpp
#include<bits/stdc++.h>
#define mem(a, v) memset(a, v, sizeof(a))

using namespace std;

const int maxn = 1e7 + 10, mod = 998244353, inv2 = 499122177;

int n, a, b, q;
int fac[maxn], ifac[maxn], f[maxn], g[maxn];

inline long long ksm(long long a, long long b){
    long long res = 1;
    while (b){
        if (b & 1){
            res = res * a % mod;
        }
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

inline long long inv(long long x){
    return ksm(x, mod - 2);
}

inline long long c(int n, int m){
    if (m < 0 || n < m){
        return 0;
    }
    return (long long)fac[n] * ifac[m] % mod * ifac[n - m] % mod;
}

template<typename Tp_x, typename Tp_y>
inline int mod_add(Tp_x x, Tp_y y){
    x += y;
    return x >= mod ? x -= mod : x;
}

int main(){
    scanf("%d %d %d %d", &n, &a, &b, &q);
    fac[0] = 1;
    for (int i = 1; i <= n; i++){
        fac[i] = (long long)fac[i - 1] * i % mod;
    }
    ifac[n] = inv(fac[n]);
    for (int i = n - 1; ~i; i--){
        ifac[i] = (long long)ifac[i + 1] * (i + 1) % mod;
    }
    f[3] = c(n - 3, a - 2);
    for (int i = 4; i <= n; i++){
        f[i] = (f[i - 1] + c(n - i, a - i + 1) + c(n - i, a - 2)) % mod * inv2 % mod;
    }
    g[3] = c(n - 3, b - 2);
    for (int i = 4; i <= n; i++){
        g[i] = (g[i - 1] + c(n - i, b - i + 1) + c(n - i, b - 2)) % mod * inv2 % mod;
    }
    while (q--){
        int k;
        scanf("%d", &k);
        if (k == 1){
            printf("%lld\n", c(n - k, a - 1) * c(n - k, b - 1) % mod);
            continue;
        }
        const long long t1 = mod_add(c(n - k, a - 1), c(n - k, a - k)), t2 = mod_add(c(n - k, b - 1), c(n - k, b - k));
        const long long r1 = t1 * t2 % mod, r2 = mod_add(t2 * f[k] % mod, t1 * g[k] % mod);
        printf("%lld\n", mod_add(r1 * 3 % mod, (r2 << 1) % mod) * ksm(4, k - 2) % mod);
    }

return 0;
}
```

---

