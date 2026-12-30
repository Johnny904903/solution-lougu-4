# AT_abc073_d [ABC073D] joisino&#39;s travel

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc073_d

## 题目描述

Atcoder 国有 $N$ 个城镇，通过 $M$ 条双向道路相连。

第 $i$ 条道路连接城镇 $A_i$ 和城镇 $B_i$，距离为 $C_i$。

joisino 姐姐计划访问该国的 $R$ 个城镇 $r_1, r_2, \ldots, r_R$。

前往第一个要访问的城镇以及离开最后一个访问的城镇时可以乘坐飞机，但在访问这些城镇的过程中，必须使用道路进行移动。

请你计算，在合理安排访问这些城镇的顺序，使得通过道路移动的总距离最小的情况下，这个最小的移动距离是多少。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $M$ $R$  
> $r_1$ $r_2$ $\ldots$ $r_R$  
> $A_1$ $B_1$ $C_1$  
> $\vdots$  
> $A_M$ $B_M$ $C_M$

## 输出格式

请输出合理安排访问顺序后，通过道路移动的最小总距离。

## 样例

### 样例输入 #1

```text
3 3 3
1 2 3
1 2 1
2 3 1
3 1 4
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3 3 2
1 3
2 3 2
1 3 6
1 2 2
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
4 6 3
2 3 4
1 2 4
2 3 3
4 3 1
1 4 1
4 2 2
3 1 6
```

### 样例输出 #3

```text
3
```

## 提示

## 限制条件

- $2 \leq N \leq 200$
- $1 \leq M \leq N \times (N-1)/2$
- $2 \leq R \leq \min(8, N)$（$\min(8, N)$ 表示 $8$ 和 $N$ 中较小的那个）
- $r_i \neq r_j\ (i \neq j)$
- $1 \leq A_i, B_i \leq N,\ A_i \neq B_i$
- $(A_i, B_i) \neq (A_j, B_j),\ (A_i, B_i) \neq (B_j, A_j)\ (i \neq j)$
- $1 \leq C_i \leq 100000$
- 任意两个城镇之间都可以仅通过道路互相到达。
- 所有输入均为整数。

## 样例解释 1

例如，按照城镇 $1$、城镇 $2$、城镇 $3$ 的顺序访问时，总移动距离为 $2$，这是最小值。

## 样例解释 2

无论是先访问城镇 $1$ 再访问城镇 $3$，还是先访问城镇 $3$ 再访问城镇 $1$，城镇 $1$ 和城镇 $3$ 之间的最短距离都是 $4$，因此无论选择哪种顺序，答案都是 $4$。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT3531 【joisino&#039;s travel】

- 作者：fly20040720（UID 27950）
- 发布时间：2019-05-26 10:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u00xjpgv

题意：给一张无向图，给定一些点，求走过全部给定的点的最小代价。

n<=8，直接全排列然后比大小就行了，floyd n^3的复杂度在n!面前显得微不足道。

```cpp
#include<iostream>
#include<cstring>
#include<algorithm>
using namespace std;

int n,m,R,dist[300][300],r[10];

int main()
{
    memset(dist,0x3f,sizeof dist);
    int Min,ans;
    cin>>n>>m>>R;
    for(int i=0;i<R;i++)
        cin>>r[i];
    for(int i=0;i<m;i++)
    {
        int x,y,z;
        cin>>x>>y>>z;
        dist[x][y]=dist[y][x]=z;
    }
    for(int k=1;k<=n;k++)
        for(int i=1;i<=n;i++)
            for(int j=1;j<=n;j++)
                if(dist[i][k]+dist[k][j]<dist[i][j])
                    dist[i][j]=dist[i][k]+dist[k][j];
    sort(r,r+R);
    ans=0x3f3f3f3f;
    do
    {
        Min=0;
        for(int i=0;i<R-1;i++)
            Min+=dist[r[i]][r[i+1]];
        ans=min(Min,ans);
    }while(next_permutation(r,r+R));
    cout<<ans;
}
```

---

