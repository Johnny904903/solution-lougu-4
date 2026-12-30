# AT_tenka1_2013_qualA_c 天下一二三パズル

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tenka1_2013_qualA_c

## 题目描述

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_tenka1_2013_qualA_c/7e406069f12e803b96ea491d6c13225894258dcf.png) 图 $2$

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_tenka1_2013_qualA_c/40b9f7d20950b80c3e734ad236cabd4619d6ee60.png) 图 $3$

如果要放置 $2$，则必须至少空出 $2$ 个格子。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_tenka1_2013_qualA_c/98e7f7f0b2f0c64325eea43fd27eeee89b778034.png) 图 $4$

输入通过标准输入按以下格式给出。

> $M$ $N$

- 横向格子的数量 $M$ 和纵向格子的数量 $N$（$1 \leq M, N \leq 10^6$），以空格分隔的一行给出。
- 若 $M, N \leq 4$，则在总分 $120$ 分中可获得 $40$ 分的部分分。
- 若 $M, N \leq 100$，则在总分 $120$ 分中可获得额外 $20$ 分的部分分。

请输出数字的所有可能的放置方式的总数，输出到标准输出，每行一个结果。
注意，行末需要换行。

```
1 1
```

```
3
```

```
3 1
```

```
8
```

## 输入格式

一行，包含两个用空格分隔的整数 $M$ 和 $N$，分别表示横向和纵向的格子数。

## 输出格式

一行，输出所有数字的放置方式的总数。

## 提示

无。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：AT_tenka1_2013_qualA_c

- 作者：cosf（UID 516725）
- 发布时间：2024-07-18 23:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/56q75ty6

看样子这题要么是恶心 dp 要么是打表。

首先先写一个 $O(3^{NM}NM)$ 的打表程序，拿到了 $N, M$ 较小的解：

```
3  6  8  8  8  8  9  10 9  8  9  10 
6  18 20 16 16 18 20 18 16 
8  20 28 16 18 20 
8  16 16 18 20 
8  16 18 20   
8  18 20   
9  20 
10
```

显然，表关于 $N, M$ 对称。下面令 $N \le M$。

令答案为 $A$，则可以观察出以下性质（用英文句号以免与 $0$ 混淆）：

- $N = M = 1 \implies A = 3$.
- $N = 1, M = 2 \implies A = 6$.
- $N = 1, 3 \le M \le 5 \implies A = 8$.
- 令 $x = \{10, 9, 8, 9\}$，则 $N = 1, 6 \le M \implies A = x_{M \bmod 4}$.
- $N = 2, M = 4 \implies A = 16$.
- $N = M = 3 \implies A = 28$.
- 其他情况令 $y = \{18, 20, 18, 16\}$，则 $A = y_{(n + m) \bmod 4}$.

然后可以发现观察出来的结果是对的。

远古题，也懒得废心思证了。

```cpp
#include <iostream>
using namespace std;

int solve(int n, int m)
{
    if (n == 1)
    {
        if (m == 1)
        {
            return 3;
        }
        if (m == 2)
        {
            return 6;
        }
        if (m < 7)
        {
            return 8;
        }
        int x[4] = {10, 9, 8, 9};
        return x[m % 4];
    }
    if (n == 3 && m == 3)
    {
        return 28;
    }
    if (n == 2 && m == 4)
    {
        return 16;
    }
    int y[4] = {18, 20, 18, 16};
    return y[(n + m) % 4];
}

int main()
{
    int n, m;
    cin >> n >> m;
    if (n > m)
    {
        swap(n, m);
    }
    cout << solve(n, m) << endl;
    return 0;
}
```

---

