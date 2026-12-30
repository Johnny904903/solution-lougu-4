# AT_abc156_f [ABC156F] Modularness

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc156_f

## 题目描述

有一个长度为 $k$ 的数列 $d_0, d_1, \ldots, d_{k-1}$。

请依次处理以下 $q$ 个查询。

- 第 $i$ 个查询包含三个整数 $n_i, x_i, m_i$。定义长度为 $n_i$ 的数列 $a_0, a_1, \ldots, a_{n_i-1}$，其递推关系如下：
  
$$
\begin{aligned}
a_j = \begin{cases}
x_i & (j = 0) \\
a_{j-1} + d_{(j-1)\bmod k} & (0 < j \leq n_i - 1)
\end{cases}
\end{aligned}
$$

请输出满足 $(a_j \bmod m_i) < (a_{j+1} \bmod m_i)$ 的 $j$ 的个数，其中 $0 \leq j < n_i - 1$。

这里，对于两个整数 $y, z\ (z > 0)$，$(y \bmod z)$ 表示 $y$ 除以 $z$ 的余数。

## 输入格式

输入按以下格式从标准输入读入。

> $k$ $q$ $d_0$ $d_1$ $\ldots$ $d_{k-1}$ $n_1$ $x_1$ $m_1$ $n_2$ $x_2$ $m_2$ $\ldots$ $n_q$ $x_q$ $m_q$

## 输出格式

输出 $q$ 行。

第 $i$ 行输出第 $i$ 个查询的答案。

## 样例

### 样例输入 #1

```text
3 1
3 1 4
5 3 2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
7 3
27 18 28 18 28 46 1000000000
1000000000 1 7
1000000000 2 10
1000000000 3 12
```

### 样例输出 #2

```text
224489796
214285714
559523809
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \leq k, q \leq 5000$
- $0 \leq d_i \leq 10^9$
- $2 \leq n_i \leq 10^9$
- $0 \leq x_i \leq 10^9$
- $2 \leq m_i \leq 10^9$

### 样例解释 1

对于第 $1$ 个查询，按照题意构造的数列 $\{a_j\}$ 为 $3, 6, 7, 11, 14$。

- $(a_0 \bmod 2) > (a_1 \bmod 2)$
- $(a_1 \bmod 2) < (a_2 \bmod 2)$
- $(a_2 \bmod 2) = (a_3 \bmod 2)$
- $(a_3 \bmod 2) > (a_4 \bmod 2)$

因此，该查询的答案为 $1$。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT5334 【[ABC156F] Modularness】

- 作者：StudyingFather（UID 22030）
- 发布时间：2020-03-26 00:53
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/0ml04mz2

正着做似乎不太好办，我们考虑反面情况：即统计 $a_i \bmod m = a_{i+1} \bmod m$ 和 $a_i \bmod m \gt a_{i+1} \bmod m$ 这两种情况的数量。

首先我们做个预处理：将所有的 $d$ 都对 $m$ 取模，容易发现这个操作对结果没有影响。

接下来我们开始统计。

- $a_i \bmod m=a_{i+1} \bmod m$

容易发现只有 $d_{i \bmod k}=0$ 时满足条件。

- $a_i \bmod m \gt a_{i+1} \bmod m$

因为我们将所有 $d$ 都取模了，相当于我们现在进行的是 $m$ 进制运算。

这种情况下可以理解为在 $m$ 进制下发生了进位操作。

一次进位只可能使前一位的值恰好增加 $1$，因此我们只需要统计发生了多少次进位即可。

上面两个操作利用本题的周期性都可以在 $O(k)$ 时间内解决。从而总时间复杂度为 $O(qk)$。

```cpp
// Problem : F - Modularness
// Contest : AtCoder Beginner Contest 156
// URL : https://atcoder.jp/contests/abc156/tasks/abc156_f
// Author : StudyingFather
// Site : https://studyingfather.com
// Memory Limit : 1024 MB
// Time Limit : 2000 ms
// Powered by CP Editor (https://github.com/cpeditor/cpeditor)

#include <iostream>
using namespace std;
int d[5005],nd[5005];
long long ds[5005];
int main()
{
 int k,q;
 cin>>k>>q;
 for(int i=1;i<=k;i++)
  cin>>d[i];
 while(q--)
 {
  int n,x,m,cnt=0,ans;
  long long sum;
  cin>>n>>x>>m;
  n--;
  ans=n;
  for(int i=1;i<=k;i++)
  {
   nd[i]=d[i]%m;
   ds[i]=ds[i-1]+nd[i];
   cnt+=(nd[i]==0);
  }
  ans-=n/k*cnt;
  sum=x+n/k*ds[k]+ds[n%k];
  for(int i=1;i<=n%k;i++)
   ans-=(nd[i]==0);
  ans-=sum/m-x/m;
  cout<<ans<<endl;
 }
 return 0;
}
```

---

