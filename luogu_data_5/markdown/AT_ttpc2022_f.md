# AT_ttpc2022_f Make Convex Sequence

- 难度：提高+/省选−（difficulty=5）
- 标签：凸包
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ttpc2022_f

## 题目描述

给定整数序列 $ L = (L_1, L_2, \dots, L_N) $ 和 $ R = (R_1, R_2, \dots, R_N) $。请判断是否存在一个**实数**序列 $ A = (A_1, A_2, \dots, A_N) $ 满足以下条件：

- 对于任意的 $ 1 \leq i \leq N $，都有 $ L_i \leq A_i \leq R_i $。
- 对于任意的 $ 2 \leq i \leq N-1 $，都有 $ A_{i-1} + A_{i+1} \geq 2A_i $。

## 输入格式

输入以如下格式由标准输入给出。

> $ N $   $ L_1 $   $ L_2 $   $ \cdots $   $ L_N $   $ R_1 $   $ R_2 $   $ \cdots $   $ R_N $

## 输出格式

如果存在满足条件的 $ A $，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
4
2 1 2 5
4 6 5 8
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
3
1 4 2
3 7 4
```

### 样例输出 #2

```text
No
```

## 提示

## 样例解释 1

例如 $ A = (4, 1.5, 3, 7) $ 满足所有条件。

## 样例解释 2

不存在满足条件的 $ A $。

## 数据范围

- 所有输入都是整数。
- $ 3 \leq N \leq 3 \times 10^5 $
- $ 1 \leq L_i \leq R_i \leq 10^9 $（$ 1 \leq i \leq N $）

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：[AT_ttpc2022_f] Make Convex Sequence 题解

- 作者：Exp10re（UID 403069）
- 发布时间：2026-08-05 09:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kxhigq6i

## 前言

集训期间一个高手讲的做法，转载一下。

以下的 $p_i$ 与题面中的 $A_i$ 等价。集训给的题面是 $p_i$，很搞。

## 解题思路

在平面直角坐标系上表示出这个序列，$p_i$ 对应的点是 $(i,p_i)$，根据题意，构成答案的点必定均属于同一个下凸壳。

考虑对每个位置的上界所在的点，即 $(i,r_i)$，构建下凸壳，记 $q_i$ 为该凸壳与直线 $x=i$ 的交点的纵坐标，不难发现其具有以下优秀性质：

- 所有点 $(i,r_i)$ 必定在该下凸壳的上侧，即 $r_i\geq q_i$。
- 任何构成答案的点一定不会在该下凸壳的上侧，即 $p_i\leq q_i$，否则该点一定不属于答案构成的下凸壳。

故我们可知 $r_i\geq q_i \geq p_i$，故若存在 $i$ 满足 $l_i\gt q_i$ 则无解，否则由 $(i,q_i)$ 构成的下凸壳一定是一个解。

单调栈维护凸壳，时间复杂度 $O(n)$。

[Submission.](https://atcoder.jp/contests/ttpc2022/submissions/78124512)

---

