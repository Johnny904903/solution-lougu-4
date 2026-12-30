# AT_codequeen2023_final_e Good Partition

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 贪心, 线性 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_codequeen2023_final_e

## 题目描述

给定一个长度为 $N$ 的数列 $A = (a_1, a_2, \ldots, a_N)$。

现在考虑将该数列分割为若干个连续且非空的子序列 $B_1, B_2, \ldots, B_K$。例如，当 $A = (5, -3, 6, 2, 4)$ 时，$A$ 的一些分割方式如下：

- $B_1 = (5),\ B_2 = (-3, 6, 2),\ B_3 = (4)$
- $B_1 = (5, -3),\ B_2 = (6, 2, 4)$
- $B_1 = (5, -3, 6, 2, 4)$

对于每个子序列 $B_i$，定义其**得分** $S(B_i)$ 为其中最大值与最小值之差，即 $S(B_i) = \max B_i - \min B_i$。

请你求出，将 $A$ 最优分割后，所有子序列的得分和 $\sum_i S(B_i)$ 的最大可能值。

## 输入格式

输入以如下形式从标准输入给出。

> $N\ a_1\ a_2\ \ldots\ a_N$

## 输出格式

输出子序列得分和的最大值。

## 样例

### 样例输入 #1

```text
9
1 2 2 4 5 2 3 4 1
```

### 样例输出 #1

```text
9
```

### 样例输入 #2

```text
12
3 -1 4 1 5 -9 2 6 5 -3 5 9
```

### 样例输出 #2

```text
37
```

## 提示

## 样例解释 1

$B_1 = (1, 2, 2, 4),\ B_2 = (5, 2, 3),\ B_3 = (4, 1)$ 是一种最优分割方式。

- $S(B_1) = 4 - 1 = 3$
- $S(B_2) = 5 - 2 = 3$
- $S(B_3) = 4 - 1 = 3$

因此，得分和为 $9$，这是答案。

## 数据范围

- 所有输入均为整数
- $1 \leq N \leq 200{,}000$
- $|a_i| \leq 10^9\ (1 \leq i \leq N)$

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：[CodeQUEEN2023 Final E] Good Partition 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2023-08-08 17:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/t4kd44yc

## 关于比赛

比赛链接：[CodeQUEEN2023 决赛](https://atcoder.jp/contests/codequeen2023-final-open)。

日本的一个非官方女生竞赛。

两个有趣的事实：

- 虽然这是女生竞赛，但是规则上写着——只要心理性别是女就可以参加决赛（
- 上次莆田市 CSP-S 集训 Day 2，@[_RSY_](https://www.luogu.com.cn/user/46197) 出的题，结果 T2 有歧义，导致一堆人（包括我）读错题意该题爆零（白送一个 Rank 1）。结果我们读错的题意居然就是这个 E……

## 题目解法

参考了 [$\color{Orange}\mathrm{MMNMM}$](https://atcoder.jp/users/MMNMM) 的[日语题解](https://atcoder.jp/contests/codequeen2023-final-open/editorial/6938)。

首先，我们可得任意一组 $\sum S(B_i)$ 都能写为 $\sum x_iA_i$ 的形式，其中 $x_1,x_2,\ldots,x_N$ 满足以下条件：

1. $x_i\in\{-1,0,1\}$；
2. $-1\le\sum\limits_{i=1}^kx_i\le 1(1\le k<N)$；
3. $\sum\limits_{i=1}^N x_i=0$。

考虑为什么要这么定义。显然对于一段 $B_i$ 我们只会取它其中的两个数作为产生其极差的最大值和最小值（事实上其中一种最优的构造方案就是对于每个 $B_i$ 取它的左右两端点作为极差，证明显然），因此第二点很好证明——$A_i$ 的贡献形如 $\cdots,0,-A_i,0,\cdots,0,A_j,0,\cdots$（中间那个段极差就是 $A_j-A_i$）或者 $\cdots,0,A_i,0,\cdots,0,-A_j,0,\cdots$。至于第三点，显然每个 $1$ 都能跟一个 $-1$ 匹配，总和为 $0$。

观察到还有一个很重要的点，就是对于任意满足上面条件的 $x$，都可以构造 $B$ 使得 $\sum x_iA_i\le\sum S(B_i)$。证明平凡，有需要可以参考官方题解。大体就是对于每一个 $B_i$ 分开考虑即可。

这样显然 $\max\{\sum x_iA_i\}=\max\{\sum S(B_i)\}$。可以用反证法证明。

至于怎么求最大值，滚动数组优化 DP 即可。时间复杂度 $O(N)$，空间复杂度 $O(1)$。

放代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
main(){
  ios::sync_with_stdio(false);
  int n,x=0,y=-1e18,z=y; cin>>n;
  while(n--){
    int a; cin>>a;
    int m=max({x,y+a,z-a});
    y=max(y,x-a),z=max(z,x+a),x=m;
  }
  cout<<x<<endl;
  return 0;
}
```

---

