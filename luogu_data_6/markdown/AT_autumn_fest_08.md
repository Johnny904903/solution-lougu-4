# AT_autumn_fest_08 U・N・C・O

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：131072 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_autumn_fest_08

## 题目描述

[problemUrl]: https://atcoder.jp/contests/autumn_fest/tasks/autumn_fest_08

（本题暂无题目描述。）

## 输入格式

（本题暂无输入格式说明。）

## 输出格式

（本题暂无输出格式说明。）

## 提示

（本题暂无提示。）

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_autumn_fest_08 U・N・C・O

- 作者：Su777（UID 785752）
- 发布时间：2026-08-03 20:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/npxul4be

> 给定 $n$ 个区间，要从中选出 $D$ 个，将它们按任意顺序排成一个序列，满足每一个区间都被它的前一个区间包含，求方案数。

::::info[做法]{open}

考虑朴素的 DP。设 $dp(i,j)$ 表示序列末尾为区间 $i$，序列长度为 $j$ 的方案数。转移方程：
$$
dp(i,j)=\sum\limits_{l_k<l_i,r_i<r_k}dp(k,j-1)
$$
朴素 DP 的复杂度为 $O(n^2)$。考虑区间的转移顺序无影响，因此可以把所有区间按照 $l$ 从小到大排序。此时对于排序后的第 $i$ 个区间，包含它的所有区间就是前 $i-1$ 个区间中右端点大于 $r_i$ 的所有区间，其实就是一个二维数点问题。所有端点互不相同，无需讨论端点不同的情况。
::::

DP 时先从小到大遍历区间编号 $i$，然后对于每一个 $j\in [1,D]$ 去计算 DP 值。当 $j=1$ 时 DP 值就是初始值 $1$；当 $j>1$ 时前面 $i-1$ 个区间在前面遍历时，对应的答案信息已经加好了，因此在树状数组上求出右端点 $>r_i$ 的答案之和。求完 $i$ 的所有 DP 值后，如果 $dp(i,j)=x$，就把 $x$ 这个值插入到第 $j$ 个树状数组的第 $r_i$ 个位置上。值域过大，需要进行离散化。

标程：<https://atcoder.jp/contests/autumn_fest/submissions/78092661>

---

### 题解 2：题解 AT325 【U・N・C・O】

- 作者：Porsche（UID 93488）
- 发布时间：2018-09-11 16:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8zn67i6o

好像还没有人来发题解，我给大家发一篇。
还有，大家可能没有看到题，链接：[H - U・N・C・O](https://autumn_fest.contest.atcoder.jp/tasks/autumn_fest_08)

```cpp
#include<bits/stdc++.h>
using namespace std;
pair<int,int>p[100001];
int bit[16][1<<17+1];
void add(int x,int y,int z)
{
    while(y<=1<<17)
    {
        bit[x][y]=(bit[x][y]+z)%314159265;
        y+=y&-y;
    }
}
int sum(int x,int y)
{
    int num=0;
    while(y)
    {
        num=(num+bit[x][y])%314159265;
        y-=y&-y;
    }
    return num;
}
int main()
{
    int n,d,x;
    scanf("%d%d",&n,&d);
    for(int i=0;i<n;i++)
        scanf("%d%d",&p[i].first,&p[i].second);
    sort(p,p+n);
    for(int i=0;i<n;i++)
    {
        p[i].first=p[i].second;
        p[i].second=n-i;
    }
    sort(p,p+n);
    add(0,1,1);
    for(int i=0;i<n;i++)
    {
        x=p[i].second;
        for(int j=d-1;j>=0;j--)
            add(j+1,x,sum(j,x));
    }
    cout<<bit[d][1<<17]<<endl;
    return 0;
}
```

---

