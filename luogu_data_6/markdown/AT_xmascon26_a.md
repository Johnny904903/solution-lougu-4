# AT_xmascon26_a Additive Folding

- 难度：省选/NOI−（difficulty=6）
- 标签：贪心, 计算几何, 向量, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：2097152 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_xmascon26_a

## 题目描述

$ 1 $  個の入力ファイルにつき  $ T $  個のテストケースが与えられる．各ケースで以下の問に答えよ．

実数成分  $ D $  次元ベクトル  $ x = (x_1, x_2, \ldots, x_D) $  に対し， $ \lvert x \rvert = \sqrt{\sum_{j=1}^D {x_j}^2} $  と定める．

 $ N $  本の  $ D $  次元ベクトル  $ \mathbf{A} _ 1, \mathbf{A} _ 2, \ldots, \mathbf{A} _ N $  が与えられる．ここで，各  $ i = 1, 2, \ldots, N $  に対し，成分は  $ \mathbf{A} _ i = (A_{i,1}, A_{i,2}, \ldots, A_{i,D}) $  であり， $ A_{i,1}, A_{i,2}, \ldots, A_{i,D} $  は整数である．また，正整数  $ L $  が与えられて，どの  $ i = 1, 2, \ldots, N $  に対しても  $ \lvert \mathbf{A} _ i \rvert = \sqrt{L} $  である．

符号  $ s_1, s_2, \ldots, s_N \in \{+1, -1\} $  を選んで， $ \left\lvert \sum_{i=1}^N s_i \mathbf{A} _ i \right\rvert < \sqrt{NL} $  とすることは可能か？ 可能ならそのような  $ s_1, s_2, \ldots, s_N $  を  $ 1 $  組構成し，不可能ならそのことを報告せよ．

## 输入格式

標準入力の  $ 1 $  行目にテストケースの個数  $ T $  が与えられる．その後， $ T $  個のテストケースがそれぞれ以下の形式で与えられる．

> $ N $   $ D $   $ L $  $ A_{1,1} $   $ A_{1,2} $   $ \cdots $   $ A_{1,D} $  $ A_{2,1} $   $ A_{2,2} $   $ \cdots $   $ A_{2,D} $  $ \vdots $  $ A_{N,1} $   $ A_{N,2} $   $ \cdots $   $ A_{N,D} $

## 输出格式

各テストケースについて順番に  $ 1 $  行ずつ，以下のように出力せよ．

- 可能な場合，条件を満たす  $ s_1, s_2, \ldots, s_N $  を  $ 1 $  組， $ N $  文字の文字列として出力する． $ i $  文字目 ( $ 1 \le i \le N $ ) は  $ s_i = +1 $  のとき `+`， $ s_i = -1 $  のとき `-` とする．
- 不可能な場合，文字列 `NO` を出力する．

## 样例

### 样例输入 #1

```text
3
3 2 25
5 0
3 4
0 5
1 4 1796
20 26 12 24
11 1 1
1
1
1
1
1
1
1
1
1
1
1
```

### 样例输出 #1

```text
-+-
NO
-++-++-+-++
```

## 提示

### Sample Explanation 1

$ 1 $  個目のテストケースにおいては，例えば  $ (s_1, s_2, s_3) = (-1, +1, -1) $  とすると， $ \left\lvert \sum_{i=1}^N s_i \mathbf{A} _ i \right\rvert = \lvert - \mathbf{A} _ 1 + \mathbf{A} _ 2 - \mathbf{A} _ 3 \rvert = \lvert (-2, -1) \rvert = \sqrt{5} < \sqrt{3 \cdot 25} = \sqrt{NL} $  となり条件を満たす．

### Constraints

- $ 1 \le T $ ．
- $ 1 \le N $ ．
- $ 1 \le D $ ．
- $ 1 $  個の入力ファイルにおける  $ ND $  の総和は  $ \le 250\,000 $ ．
- $ 1 \le L $ ．
- $ -1\,000 \le A_{i,j} \le 1\,000 $  ( $ 1 \le i \le N $ ， $ 1 \le j \le D $ )．
- $ \sum_{j=1}^D {A_{i,j}}^2 = L $  ( $ 1 \le i \le N $ )．

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_xmascon26_a Additive Folding

- 作者：xcb__fhuHGFgf56454（UID 1971739）
- 发布时间：2026-12-25 13:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gk041o1i

题目传送门：[Atcoder](https://atcoder.jp/contests/xmascon26/tasks/xmascon26_a?lang=ja) & [luogu](https://www.luogu.com.cn/problem/AT_xmascon26_a)

---

### 题目大意
给定 $N$ 个模长为 $\sqrt{L}$ 的 $D$ 维向量 $\mathbf A_1,\mathbf A_2,\dots,\mathbf A_n$，能否找到一个长度为 $N$ 的序列 $s_1,s_2,\dots,s_n\in\{-1,1\}$，使得 $\left|\sum_{i=1}^Ns_i\mathbf A_i\right|<\sqrt{NL}$。

数据范围：

$$
ND\le250\ 000
$$

### 结论
若这 $N$ 个向量两两正交（点积为 $0$），则直接无解。

否则，可以按照贪心策略依次加入向量。

### 证明
对于 $N$ 个两两正交的向量，对于任意符号 $s_i\in\{-1,1\}$，

$$
\begin{aligned}
&\left|\sum_{i=0}^Ns_i\mathbf A_i\right|^2\\
=&\sum_{i=0}^Ns_i^2\left|\mathbf A_i\right|^2+2\sum_{1\le i<j\le N}s_is_j(\mathbf A_i\cdot\mathbf A_j)\\
=&NL
\end{aligned}
$$

因此一定无解。

若存在一对不正交向量 $\mathbf A_p,\mathbf A_q$，此时，先给 $p,q$ 选取符号，令 $s_p=1$，然后令

$$
s_q=\begin{cases}
-1,&\mathbf A_p\cdot\mathbf A_q>0\\
+1,&\mathbf A_p\cdot\mathbf A_q<0
\end{cases}
$$

此时，一定满足：

$$
\begin{aligned}
&|s_p\mathbf A_p+s_q\mathbf A_q|^2\\
=&|\mathbf A_p|^2+|\mathbf A_q|^2+2s_ps_q(\mathbf A_p\cdot\mathbf A_q)\\
=&2L-2|\mathbf A_p\cdot\mathbf A_q|\\
<&2L
\end{aligned}
$$

接着逐个加入其他向量，设现在的向量和为 $\mathbf S$，处理 $\mathbf A_i$ 时，选择：

$$
s_i=\begin{cases}
-1,&\mathbf A_p\cdot\mathbf A_q>0\\
+1,&\mathbf A_p\cdot\mathbf A_q\le0
\end{cases}
$$

这样有：

$$
\begin{aligned}
&|\mathbf S+s_i\mathbf A_i|^2\\
=&|\mathbf S|^2+|\mathbf A_i|^2+2s_i(\mathbf S\cdot\mathbf A_i)\\
\le&|\mathbf S|^2+L
\end{aligned}
$$

也就是说，每次加入一个向量，模长平方最多增加 $L$，因此最终：

$$
\left|\sum_{i=1}^Ns_i\mathbf A_i\right|^2<2L+(n-2)L=NL
$$

因此构造出的序列便是答案。

### 实现细节
在判断两两正交无解的时候，如果直接做是 $O(N^2D^2)$，但是有一个结论：**$D$ 维空间最多有 $D$ 个向量两两正交**，因此我们可以令 $K=\min(n,D+1)$，只需枚举前 $K$ 个向量，若 $K=D+1$，一定可以找到一对不正交向量；否则，若 $K=N$，则直接枚举所有向量对即可。

### 时间复杂度
单次询问复杂度为 $O(ND+K^2D)$，其中 $K=\min(n,D+1)$。

### 代码
代码见 [提交记录](https://atcoder.jp/contests/xmascon26/submissions/81646786)。

---

