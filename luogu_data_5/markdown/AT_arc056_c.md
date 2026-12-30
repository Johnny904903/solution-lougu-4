# AT_arc056_c [ARC056C] 部門分け

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc056_c

## 题目描述

高桥君所在的公司有 $N$ 名员工。员工 $i$ 和员工 $j$ 之间有一个信任度 $w_{i,j}$。由于公司业务蒸蒸日上，现在需要将 $N$ 名员工分成若干个部门。这里，部门划分的得分定义为（部门数）$\times K$ 减去（属于不同部门的两人之间的信任度总和）。请编写程序，求得分的最大值。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $K$ $w_{1,1}$ ... $w_{1,N}$ : $w_{N,1}$ ... $w_{N,N}$

## 输出格式

输出第 $1$ 行，给出最大得分。

## 样例

### 样例输入 #1

```text
3 3
0 1 5
1 0 1
5 1 0
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
4 8
0 2 3 5
2 0 1 2
3 1 0 8
5 2 8 0
```

### 样例输出 #2

```text
11
```

### 样例输入 #3

```text
5 10
0 10 1 2 1
10 0 1 2 1
1 1 0 6 7
2 2 6 0 8
1 1 7 8 0
```

### 样例输出 #3

```text
12
```

## 提示

## 限制条件

- $1 \leq N \leq 17$
- 当 $i \neq j$ 时，$1 \leq w_{i,j} \leq 10^6$
- $w_{i,i} = 0$
- $w_{i,j} = w_{j,i}$
- $1 \leq K \leq 10^6$
- 所有输入均为整数

## 部分得分

- 若能正确解决所有 $N \leq 9$ 的测试用例，可获得 $40$ 分。
- 若能正确解决所有 $N \leq 15$ 的测试用例，可额外获得 $40$ 分。

## 样例解释 1

如果将员工 $1$ 和 $3$ 分为一个部门，员工 $2$ 单独为一个部门，则部门数为 $2$，不同部门之间的信任度总和为 $2$，因此得分为 $2 \times 3 - 2 = 4$。没有比得分 $4$ 更高的划分方法。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT1919 【部門分け】

- 作者：lky1433223（UID 143186）
- 发布时间：2019-09-23 21:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hjpwco5m

# AT1919部門分け
## 推销我的博客
[四叶草&#127808;koala](https://www.cnblogs.com/Shiina-Rikka/p/11574974.html)


#### 异世界传送门：
[洛谷AT1919](https://www.luogu.org/problem/AT1919)

[ATcoder056C](https://arc056.contest.atcoder.jp/tasks/arc056_c)

[官方题解](http://arc056.contest.atcoder.jp/data/arc/056/editorial.pdf)

[本题解来自](http://mayokoex.hatenablog.com/entry/2016/06/26/004935)


## 题面

高橋くんのいる会社は $N$ 人の社員からなる。社員 $i$ と社員 $j$ の間には、信頼度 $w_{i, j}$ 
​が定まっている。 おかげ様で会社はぐんぐん成長したため、 $N$ 人をいくつかの部門に分けることになった。ここで、部門分けのスコアを、(部門の数)* $K$ - (異なる部門に属する 2 人の間の信頼度の総和)と定める。 スコアの最大値を求めるプログラムを書いてください。
$(n \leq 17)$

##### 一句话题意

$n$个人分组，不同组的人之间会产生代价，使 **$组数 * K - 总代价$** 最大化。

## 这题咋做

考虑到这个题人数很少，我们可以进行状压。
状态$f[S]$表示选择了 $S$集合时 的状态最大值，从它的子集进行转移，则

$ f[S] = max(f[S], K + f[S'] + $ 新加入的人与子集中的人产生的代价$)$

但是如果每次转移的时候$n^2$计算新加入的人与子集中的人产生的代价，复杂度是不允许的。

但是我们可以计算该集合内部每个人互相的代价，而他与另一个集合人产生的代价即为两个集合并集的代价减去两个集合内部的代价。

> 设集合$A, B, C = A \cup B $ 

>$ f[A, B$之间$] = f[C] - f[A] - f[B] $

这样我们可以通过$O(2^n)$预处理各子集内部代价，转移时O(1)计算。由于枚举子集$O(3^n)$, 故整体复杂度$O(3^n)$, $3^{17} = 129, 140, 163$, 可以通过此题。

## 放代码

``` cpp
#include <bits/stdc++.h>
namespace fdata
{
inline char nextchar()
{
    static const int BS = 1 << 21;
    static char buf[BS], *st, *ed;
    if (st == ed)
        ed = buf + fread(st = buf, 1, BS, stdin);
    return st == ed ? -1 : *st++;
}
#ifdef lky233
#define nextchar getchar
#endif
template <typename T>
inline T poread()
{
    T ret = 0;
    char ch;
    while (!isdigit(ch = nextchar()))
        ;

    do
        ret = ret * 10 + ch - '0';
    while (isdigit(ch = nextchar()));
    return ret;
}
template <typename Y>
inline void poread(Y &ret)
{
    ret = 0;
    char ch;
    while (!isdigit(ch = nextchar()))
        ;

    do
        ret = ret * 10 + ch - '0';
    while (isdigit(ch = nextchar()));
}
#undef nextcar
} // namespace fdata
using fdata::poread;
using namespace std;
const int MAXN = 18;
const long long INF = 1ll << 55;
long long w[MAXN][MAXN];
long long memo[1 << MAXN];
long long f[1 << MAXN];
int n;
long long k;
int main()
{
#ifdef lky233
    freopen("testdata.in", "r", stdin);
    freopen("testdata.out", "w", stdout);
#endif
    poread(n);
    poread(k);
    for (register int i = 0; i < n; ++i)
        for (register int j = 0; j < n; ++j)
            poread(w[i][j]);
    for (register int s = 0; s < (1 << n); ++s)
    {
        for (register int i = 0; i < n; ++i)
        {
            for (register int j = i + 1; j < n; ++j)
            {
                register int si = ((s >> i) & 1);
                register int sj = ((s >> j) & 1);
                if (si & sj)
                    memo[s] += w[i][j];
            }
        }
    }
    for (register int i = 0; i <= (1 << n); ++i)
    {
        for (register int j = i; j; j = (j - 1) & i)
        {
            f[i] = max(f[i], k + f[i ^ j] - memo[i] + memo[j] + memo[i ^ j]);
        }
    }
    cout << f[(1 << n) - 1] << endl;
}
```

#### 还有一个小插曲

原题解枚举子集是这么写的

``` cpp
for (register int i = 0; i <= (1 << n); ++i)
    {
        register int j = i;
        do
        {
        } while (j != i);
    }
```


至于$j$ $!=$ $i$ 为啥能够成功结束循环，当$i = -1 $时，它的~~二次元~~二进制表示是$11111111...$，$j$&$i$ 恰好为 $j$, 因此成功结束循环。


###### 本篇题解到此结束，ありがとうございます。

---

