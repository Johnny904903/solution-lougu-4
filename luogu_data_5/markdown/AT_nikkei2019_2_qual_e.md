# AT_nikkei2019_2_qual_e Non-triangular Triplets

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_nikkei2019_2_qual_e

## 题目描述

给定正整数 $N$ 和 $K$。

请判断是否可以将 $3N$ 个整数 $K,K+1,\ldots,K+3N-1$ 分成 $N$ 个三元组 $(a_1,b_1,c_1),\ldots,(a_N,b_N,c_N)$，使得满足以下条件：

- 对于 $K,K+1,\ldots,K+3N-1$ 中的每个整数，必须且只能出现在 $N$ 个三元组中的一个中。
- 对于所有 $1 \leq i \leq N$，都有 $a_i + b_i \leq c_i$。

如果可以，请构造出一种满足条件的分组方式。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $K$

## 输出格式

如果无法满足条件，将 `-1` 输出。

如果可以，将 $N$ 个三元组按如下格式输出：

> $a_1$ $b_1$ $c_1$  
> $a_2$ $b_2$ $c_2$  
> $\vdots$  
> $a_N$ $b_N$ $c_N$

## 样例

### 样例输入 #1

```text
1 1
```

### 样例输出 #1

```text
1 2 3
```

### 样例输入 #2

```text
3 3
```

### 样例输出 #2

```text
-1
```

## 提示

### 限制条件

- $1 \leq N \leq 10^5$
- $1 \leq K \leq 10^9$

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_nikkei2019_2_qual_e Non-triangular Triplets

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-13 06:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lkz0yyiq

首先容易想到 $c$ 一定是后面 $n$ 个数，而 $a, b$ 则分别取前面 $2n$ 个数。

为啥？因为如果把后 $n$ 个数放在不等号前面，而把前 $2n$ 个数放在不等号后面，则我们把它们交换一下一定仍然成立。

接下来考虑如何构造一组解。

首先，我们肯定希望相等的式子越多越好。

我们先选上第 $2n$ 个数和第 $3n$ 个数分别放在不等式左右，然后找一找等于 $n$ 的位置。

令等于 $n$ 的位置为 $x$，则我们从 $x$ 往右走，这样构成三元组：

$(x, 2n, 3n)$

$(x + 1, 2n - 2, 3n - 1)$

$(x + 2, 2n - 4, 3n - 2)$

$(x + 3, 2n - 6, 3n - 3)$

以此类推。

令这样的三元组有 $k + 1$ 个，则最后一个是：

$(x + k, 2n - 2k, 3n - k)$

然后我们从 $2n - 1$ 开始，有：

$(?, 2n - 1, 3n - k - 1)$

每次选一个当前可选的最大的数即可。

[code](https://atcoder.jp/contests/nikkei2019-2-qual/submissions/59720874)

---

### 题解 2：【题解】AT5636 Non-triangular Triplets

- 作者：dd_d（UID 167999）
- 发布时间：2022-05-13 21:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5keq2keu

[更好的阅读体验](https://www.cnblogs.com/dd-d/p/16268231.html)  
### Sol  
首先我们钦定 $c_i=2 \times n -1 + i + k$。  
然后考虑下面一种构造方案。  
然后对于 $i \leq \left \lfloor \frac{n}{2} \right \rfloor$，$a_i=k-1+2 \times i$，$b_i=k+n+ (n \ and \ 1)-i+1$。  
对于 $i > \left \lfloor \frac{n}{2} \right \rfloor$，记 $x=i - \left \lfloor \frac{n}{2} \right \rfloor$，$a_i=k + 2 \times (x-1)$，$b_i=k + 2 \times n  - x$。  
对于这样的构造方式，实质上是 $a_i=a_{i-1}+ 2$，$b_i=b_{i-1}-1$，所以只要第一组成立那么便有解。  
把第一组的式子拆出来就是 $k \leq \left \lceil \frac{n}{2} \right \rceil$。可以证明当不满足这一条件时原题无解。  
然后假设原问题有解，那么  
$$ a_i+b_i \leq c_i$$
$$ \sum a_i+b_i \leq \sum c_i$$
$$ \sum a_i+b_i + c_i \leq \sum 2 \times c_i$$
$$ \frac{3 \times n \times (3 \times n-1)}{2} + 3 \times n \times k \leq \sum 2 \times c_i$$  
又有  
$$\sum c_i \leq \sum_{i=2n}^{3n-1} i+k$$  
拆一下式子  
$$\sum c_i \leq \frac{n \times (5 \times n-1)}{2} +n \times k$$  
综上  
$$ \frac{3 \times n \times (3 \times n-1)}{2} +3 \times n \times (3 \times n-1) + 2 \times n \times k $$  
然后拆出来就是  
$$ 2 \times k \leq n+1$$

---

