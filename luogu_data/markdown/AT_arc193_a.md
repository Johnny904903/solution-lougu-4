# AT_arc193_a [ARC193A] Complement Interval Graph

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc193_a

## 题目描述

对于整数 $l, r$，用 $[l, r]$ 表示由 $l$ 以上 $r$ 以下的整数全体构成的集合。即 $[l, r] = \lbrace l, l+1, l+2, \ldots, r-1, r \rbrace$。

给定 $N$ 组整数对 $(L_1, R_1), (L_2, R_2), \ldots, (L_N, R_N)$。基于此，我们定义无向图 $G$ 如下：

- 图包含编号为 $1, 2, \ldots, N$ 的 $N$ 个顶点。
- 对于所有 $i, j \in [1, N]$，当且仅当区间 $[L_i, R_i]$ 与 $[L_j, R_j]$ 的交集为空时，顶点 $i$ 与顶点 $j$ 之间存在一条无向边。

此外，对于 $i = 1, 2, \ldots, N$，定义顶点 $i$ 的权重为 $W_i$。

给定与图 $G$ 相关的 $Q$ 个查询，请按顺序处理这些查询。对于第 $i = 1, 2, \ldots, Q$ 个查询，其形式如下：

> 给定满足 $s_i \neq t_i$ 的整数 $s_i, t_i$（$1 \leq s_i, t_i \leq N$）。判断在图 $G$ 中是否存在从顶点 $s_i$ 到顶点 $t_i$ 的路径。若存在，则输出该路径的**权重**的最小值。

此处，从顶点 $s$ 到顶点 $t$ 的路径权重定义为该路径上所有顶点（包括端点 $s$ 和 $t$）的权重之和。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $W_1$ $W_2$ $\cdots$ $W_N$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_N$ $R_N$  
> $Q$  
> $s_1$ $t_1$  
> $s_2$ $t_2$  
> $\vdots$  
> $s_Q$ $t_Q$

## 输出格式

输出 $Q$ 行。对于第 $i = 1, 2, \ldots, Q$ 行，若顶点 $s_i$ 到顶点 $t_i$ 的路径存在，则输出其最小权重；否则输出 `-1`。

## 样例

### 样例输入 #1

```text
5
5 1 4 2 2
2 4
1 2
7 8
4 5
2 7
3
1 4
4 3
5 2
```

### 样例输出 #1

```text
11
6
-1
```

### 样例输入 #2

```text
8
44 75 49 4 78 79 12 32
5 13
10 16
6 8
6 15
12 15
5 7
1 15
1 2
5
5 6
3 2
7 5
4 5
5 4
```

### 样例输出 #2

```text
157
124
-1
114
114
```

## 提示

### 约束条件

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq W_i \leq 10^9$
- $1 \leq L_i \leq R_i \leq 2N$
- $1 \leq s_i, t_i \leq N$
- $s_i \neq t_i$
- 输入中的所有值均为整数

### 样例解释 1

图 $G$ 包含以下 4 条无向边：$\lbrace 1, 3 \rbrace$、$\lbrace 2, 3 \rbrace$、$\lbrace 2, 4 \rbrace$、$\lbrace 3, 4 \rbrace$。  
- 对于第 1 个查询，存在路径 $1 \to 3 \to 4$，其权重为 $W_1 + W_3 + W_4 = 5 + 4 + 2 = 11$，为最小可能值。  
- 对于第 2 个查询，存在路径 $4 \to 3$，其权重为 $W_4 + W_3 = 2 + 4 = 6$，为最小可能值。  
- 对于第 3 个查询，顶点 5 到顶点 2 之间不存在路径，因此输出 `-1`。

翻译由 DeepSeek R1 完成

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：biyi_mouse（UID 574849）
- 发布时间：2025-03-12 21:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ho2599gt

一个分类讨论题。

题目求从区间 $S$ 走到 $T$ 的最小点权。

考虑从 $S$ 走到 $T$ 的最小点权有三种情况：

1. 如果 $S$ 和 $T$ 没有交集，那么可以直接从 $S$ 走到 $T$ 一定最小，否则考虑 $2$ 和 $3$
2. 从 $S$ 走到不被 $S$ 和 $T$ 包含的区间 $P$，再从 $P$ 走到 $T$
3. 从 $S$ 走到不交 $S$ 的区间 $P_1$，再从 $P_1$ 走到不交 $T$ 的区间 $P_2$，再走到 $T$

首先第一种方式如果符合条件肯定就是最小值。接着考虑，如果除开 $S$ 和 $T$ 后点权最小的点为 $P$，且 $P$ 和 $S、T$ 没有交集，肯定选 $P$ 即情况二。否则我们就得退而求其次，考虑不交 $S$ 的最小点 $P_1$，如果 $P_1$ 不交 $T$ 那么就相当于情况二；如果交的话再找一个不与 $T$ 交的最小区间 $P_2$，此时 $S\to P_1\to P_2 \to T$ 一定是一条合法的路径。因为如果 $P_1$ 与 $P_2$ 相交的话一定存在情况二的做法。

考虑 $S$ 和 $T$ 有交集那么 $L_S \leq L_T \leq R_S \leq R_T$，然后由于 $S$ 和 $P_1$，$T$ 和 $P_2$ 都不交，而两个区间 $Line_1$ 和 $Line_2$ 不交有两种情况，一种是 $R_1 < L_2$ 一种是 $R_2 < L_1$，所以回到我们一共有四种情况。假设 $R_S < L_{P_1}, R_T < L_{P_2}$，那么一定有 $R_S < L_{P_2}$，即 $S$ 和 $P_2$ 不交，就可以使用情况二的做法了，一定比情况三的更优，因为少走了一个 $P_1$。其它三种情况也是同理，这里就不过多赘述了。

我们可以将所有区间按照 $L$ 排序维护点权后缀最小值，再按照 $R$ 排序维护一个点权前缀最大值，然后对于每个询问对以上情况取最小值即可。

注意到我们其实并不需要 sort 两遍，因为题目保证区间的 $L, R \leq 2N$。

贪心题的证明总是很复杂，累死了喵。

```cpp
const int N = 200010;
int n, q;
int l[N], r[N];
LL w[N], pre[N << 1], suf[N << 1];

int main() {
    n = read();
    rep(i, 1, n) w[i] = read();
    rep(i, 1, n) l[i] = read(), r[i] = read();

    rep(i, 0, n * 2 + 1) suf[i] = pre[i] = 1e18; 
    rep(i, 1, n) {
        pre[r[i]] = min(pre[r[i]], w[i]); 
        suf[l[i]] = min(suf[l[i]], w[i]);
    }
    rep(i, 1, n << 1) pre[i] = min(pre[i], pre[i - 1]); 
    fro(i, n << 1, 1) suf[i] = min(suf[i], suf[i + 1]);

    q = read(); 
    while (q --) {
        int s = read(), t = read();
        if (r[s] > r[t]) swap(s, t);
        if (r[s] < l[t]) printf("%lld\n", w[s] + w[t]);
        else {
            LL res = min(suf[r[t] + 1], pre[min(l[s], l[t]) - 1]);
            res = min(res, suf[r[s] + 1] + pre[l[t] - 1]);
            if (res == 1e18) puts("-1");
            else printf("%lld\n", res + w[s] + w[t]);
        }  
    }
    return 0; 
}
```

---

### 题解 2：[Solution] ARC193A Complement Interval Graph

- 作者：cherry2010（UID 794871）
- 发布时间：2025-02-24 17:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/r8ixp3xu

[ARC193A Complement Interval Graph](https://www.luogu.com.cn/problem/AT_arc193_a)

贪心、分类讨论。

因为只有区间不相交的两个点之间有连边，所以贪心选择，从点 $s$ 跳跃到点 $t$ 的最短路径只有 2 种情况、3 种方式转移。

- 情况一：两个区间不相交。此时最短路径显然为直接从 $s$ 转移到 $t$，长度为 $W_s+W_t$。
- 情况二：两个区间相交。此时需要中转点来转移，可以细分为两种转移方式，两者取较小值即可。
  - 转移方式一：利用一个不与 $s$ 和 $t$ 相交的区间作为中转点转移。贪心选择满足条件的 $W$ 最小的节点，记为 $W_{min}$。此时最短路径长为 $W_s+W_{min}+W_t$。
  - 转移方式二：利用两个区间作为中转点。具体地，先跳跃至一个不与 $s$ 相交的区间，贪心选择最优的为 $W_{min1}$，再跳到一个不与 $t$ 相交的区间，贪心选择最优的为 $W_{min2}$，最后跳到 $t$。此时最短路径长为 $W_s+W_{min1}+W_{min2}+W_t$。

具体如下图。注意这里只画出了最最普通的情况，只是作为示例。

![图示](https://pic1.imgdb.cn/item/67bc81fbd0e0a243d403b4dd.png)

这样的贪心为什么是正确的呢？情况一显然没有更优的转移了。情况二中，如果除开 $s$ 和 $t$ 后 $W$ 最小的点，记为 $W_{min}$，不与 $s$ 或 $t$ 相交，那么最优决策显然一定为以且仅以 $W_{min}$ 为中转点来转移，就是转移方式一。反之，$W_{min}$ 与 $s$ 或 $t$ 相交，我们就需要调整方案，取较劣解以转移。那么如果想要跳出 $s$，最优的一定为找到不和 $s$ 相交的、$W$ 最小的节点，记为 $W_{min1}$。而此时若 $W_{min1}$ 不与 $t$ 相交，就可以直接转移到 $t$，其实就等于转移方式一。但如果 $W_{min1}$ 和 $t$ 相交，就需要再找到一个中转点，使得其不与 $t$ 相交，记最优的为 $W_{min2}$，就是转移方式二。但是如果 $W_{min1}$ 和 $W_{min2}$ 相交呢？构造几组样例其实就能发现，此时一定有转移方式一优于转移方式二，所以二者取较小值，不需要多加判断。

写得有一点绕，其实感性理解挺显然，建议画一下图，会比较直观。

那么计算 $W_{min}$ 就简单了。因为不和指定区间 $i$ 相交的区间只有两种可能，即右端点小于 $L_i$ 和 左端点大于 $R_i$。所以分别将所有区间按照左、右端点排序，处理出右端点排序后前缀最小值和左端点排序后后缀最小值。查询时分别在两个序列中二分找到对应位置得到最小值。

[Code](https://atcoder.jp/contests/arc193/submissions/63131521)

---

### 题解 3：社论：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：Jordan_Pan（UID 1002571）
- 发布时间：2025-10-22 18:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/53ip6uzw

## 0

直观的图解证明。

## 1

可以猜测最短路的长度不会很长。记第一个、第二个、第三个中转点分别为 $A,B,C$，等等，起点和终点分别为 $S,T$。

首先我们不会向右走两次或者向左走两次，否则中间那一步完全没有必要。

不难构造出一种必须走两个中转点的方案（下面的路径为 $S\to A\to B\to T$）：

``````
--S------  --A--
--B--  ------T--
``````

发现要让一条路径可能成为答案，一个必要条件是其中不存在累赘的中转点。

进一步地，这相当于每个中转点除了和他前后的两个点必须无交，与其它点必须全部有交。

比如对于中转点 $B$，要求它代表的区间必须和 $A,C$ 无交，才能转移；同时必须和 $S,D,\cdots,T$ 有交，否则可以跳过中间的一堆点直接转移。

有了这个条件后，考虑如果路径中有三个中转点，尝试画一下（这张图是不优秀的，假设第一步向右走）：

``````
--S---------  --A--
--B-----  ------C--
--T-----
``````

我们考察中转点 $A$ 和 $C$。

对于 $S$，它必须和 $A$ 无交，和 $C$ 有交，这说明 $S$ 的右端点夹在它们的左端点中间，即 $A$ 的左端点必须在 $C$ 的左端点右边。

对于 $T$，它必须和 $A$ 有交，和 $C$ 无交，这说明 $T$ 的右端点夹在它们的左端点中间，即 $A$ 的左端点必须在 $C$ 的左端点左边。

于是矛盾，因此路径中不可能有三个中转点（如上图中，显然可以直接从 $A$ 跳到 $T$）。同理，也不会有超过三个中转点，把 $T$ 替换为 $D$（可能的第四个中转点）即可。

因此路径最多中转两次。

## 2

有了这个结论之后，就可以直接做了。

具体地，如果 $S$ 和 $T$ 无交，不需要中转；否则枚举左右、右左、左右左、右左右这几种走法，对区间维护前缀和后缀权值最小值即可单次询问 $O(1)$。

## 3

:::info[代码]
```cpp
#include<bits/stdc++.h>
constexpr int rSiz=1<<21;
char rBuf[rSiz],*p1=rBuf,*p2=rBuf;
#define gc() (p1==p2&&(p2=(p1=rBuf)+fread(rBuf,1,rSiz,stdin),p1==p2)?EOF:*p1++)
template<class T>void rd(T&x){
    char ch=gc();
    for(;ch<'0'||ch>'9';ch=gc());
    for(x=0;ch>='0'&&ch<='9';ch=gc())
        x=(x<<1)+(x<<3)+(ch^48);
}
constexpr int _=4e5+5;
constexpr long long inf=1e15;
int n,q,a[_];
struct node{int l,r;}b[_];
std::vector<long long>c[_],d[_];
long long f[_],g[_];
int main(){
    rd(n);
    for(int i=1;i<=n;++i)rd(a[i]);
    for(int i=1;i<=n;++i){
        rd(b[i].l),rd(b[i].r);
        c[b[i].l].push_back(a[i]);
        d[b[i].r].push_back(a[i]);
    }
    f[0]=g[n+n+1]=inf;
    for(int i=1;i<=n+n;++i){
        f[i]=f[i-1];
        for(long long j:d[i])f[i]=std::min(f[i],j);
    }
    for(int i=n+n;i;--i){
        g[i]=g[i+1];
        for(long long j:c[i])g[i]=std::min(g[i],j);
    }
    rd(q);
    for(int x,y;q;--q){
        rd(x),rd(y);
        if(b[x].l>b[y].l)std::swap(x,y);
        if(b[x].r<b[y].l){printf("%d\n",a[x]+a[y]);continue;}
        int L=b[x].l,R=std::max(b[x].r,b[y].r);
        long long val=std::min(std::min(f[L-1],g[R+1]),std::min(g[b[x].r+1]+f[b[y].l-1],f[b[x].l-1]+g[b[x].r+1]));
        if(val>=inf)printf("-1\n");
        else printf("%lld\n",val+a[x]+a[y]);
    }
}
```
:::

---

### 题解 4：题解：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：lkjzyd20（UID 661638）
- 发布时间：2025-02-23 20:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ahxd5ctm

### 简要题意
给定 $N$ 个区间 $[L_i, R_i]$ 以及每个顶点对应的权值 $W_i$，构造的无向图满足对于任意两个顶点 $i, j$（对应区间 $[L_i, R_i]$ 和 $[L_j, R_j]$），若两区间没有交集则二者之间存在一条边。  给 $Q$ 个查询，求从 $s$ 到 $t$ 的路径的最短路，无解输出 $-1$。

### 思路
#### 二跳情况  
如果两个顶点 $s$ 和 $t$ 对应的区间互不相交，答案直接为 $W_s + W_t$。

#### 三跳情况
当 $s$ 与 $t$ 的区间有交集时，如果存在一个中间 $u$，使得 $u$ 与 $s$ 和 $t$ 均能连边，则有：
- 若 $u$ 的区间位于 $s$ 和 $t$ 的左侧，则要求 $R_u < \min(LS_s, LS_t)$
- 若 $u$ 的区间位于 $s$ 和 $t$ 的右侧，则要求 $LS[u] > \max(RS_s, RS_t)$

此时路径为 $s \to u \to t$，总权值为 $W_s + W_u + W_t$。

（写得时候没想到四跳，wa 了两发）

#### 四跳情况
还可能存在两步中间跳的方案。

考虑两种对称情况：
- $u$ 满足 $LS_u > RS_s$（即 $u$ 在 $s$ 的右侧）和 $v$ 满足 $R_v < LS_t$（即 $v$ 在 $t$ 的左侧），构成路径 $s \to u \to v \to t$
- $u$ 满足 $R_u < LS_s$（即 $u$ 在 $s$ 的左侧）和 $v$ 满足 $LS_v > RS_t$（即 $v$ 在 $t$ 的右侧），构成路径 $s \to u \to v \to t$
此时总权值为 $W_s + W_u + W_v + W_t$。

由于区间左右端点满足 $1 \le L_i \le R_i \le 2N$，我们可以将所有可能的端点归一化到区间 $[1, 2N]$。 

我们构造两棵线段树，对于每个查询 $(s,t)$：

+ 二跳情况
判断 $s$ 与 $t$ 的区间是否互不相交
+ 三跳情况
分别查询：
- 在区间 $[1, X-1]$ 内（候选左侧）最小的 $W_u$；
- 在区间 $[Y+1, 2N]$ 内（候选右侧）最小的 $W_u$；  
两者较小者记为候选方案，路径总权值为 $W_s + W_t + W_u$。
+ 四跳情况
考虑两种对称方案：
- 方案 $1$：  
在区间 $[RS_s+1, 2N]$ 内查询满足 $LS_u > RS_s$ 的最小 $W_u$；  
在区间 $[1, LS_t-1]$ 内查询满足 $R_v < LS_t$ 的最小 $W_v$；  
候选权值为 $W_u + W_v$。  
- 方案 $2$：  
在区间 $[1, LS_s-1]$ 内查询满足 $R_u < LS_s$ 的最小 $W_u$；  
在区间 $[RS_t+1, 2N]$ 内查询满足 $LS_v > RS_t$ 的最小 $W_v$；  
候选权值为 $W_u + W_v$。  
最终取两种方案中较小者，再加上 $W_s + W_t$。

在三跳与四跳候选方案中取较小值。如果均不存在输出 $-1$。

```cpp
#include <bits/stdc++.h>
#define rep(i, l, r) for(int i = l; i <= r; ++ i)
#define per(i, r, l) for(int i = r; i >= l; -- i)
using namespace std;
const long long INF = 1000000000000000000LL;
const int MXN = 200005;
const int MXM = 400005;
int N, Q;
long long W[MXN];
int LS[MXN], RS[MXN];
int M;
long long arrR[MXM], arrL[MXM];
long long segR[4 * MXM], segL[4 * MXM];
void bdR(int id, int l, int r)
{
    if(l == r)
    {
        segR[id] = arrR[l];
    }
    else
    {
        int mid = (l + r) / 2;
        bdR(id * 2, l, mid);
        bdR(id * 2 + 1, mid + 1, r);
        segR[id] = min(segR[id * 2], segR[id * 2 + 1]);
    }
}
long long qrR(int id, int l, int r, int ql, int qr)
{
    if(ql > r || qr < l)return INF;
    if(ql <= l && r <= qr)return segR[id];
    int mid = (l + r) / 2;
    long long a = qrR(id * 2, l, mid, ql, qr), b = qrR(id * 2 + 1, mid + 1, r, ql, qr);
    return min(a, b);
}
void bdL(int id, int l, int r)
{
    if(l == r)
    {
        segL[id] = arrL[l];
    }
    else
    {
        int mid = (l + r) / 2;
        bdL(id * 2, l, mid);
        bdL(id * 2 + 1, mid + 1, r);
        segL[id] = min(segL[id * 2], segL[id * 2 + 1]);
    }
}
long long qrL(int id, int l, int r, int ql, int qr)
{
    if(ql > r || qr < l)return INF;
    if(ql <= l && r <= qr)return segL[id];
    int mid = (l + r) / 2;
    long long a = qrL(id * 2, l, mid, ql, qr), b = qrL(id * 2 + 1, mid + 1, r, ql, qr);
    return min(a, b);
}
int main()
{
    scanf("%d", &N);
    rep(i, 1, N)scanf("%lld", &W[i]);
    rep(i, 1, N)scanf("%d%d", &LS[i], &RS[i]);
    M = 2 * N;
    rep(i, 1, M) {arrR[i] = INF; arrL[i] = INF;}
    rep(i, 1, N)
    {
        int l = LS[i], r = RS[i];
        if(W[i] < arrR[r])arrR[r] = W[i];
        if(W[i] < arrL[l])arrL[l] = W[i];
    }
    bdR(1, 1, M);
    bdL(1, 1, M);
    scanf("%d", &Q);
    rep(i, 1, Q)
    {
        int s, t;
        scanf("%d%d", &s, &t);
        if(RS[s] < LS[t] || RS[t] < LS[s])
        {
            long long ans = W[s] + W[t];
            printf("%lld\n", ans);
        }
        else
        {
            long long cand3 = INF;
            int X = min(LS[s], LS[t]), Y = max(RS[s], RS[t]);
            if(X > 1)cand3 = min(cand3, qrR(1, 1, M, 1, X - 1));
            if(Y < M)cand3 = min(cand3, qrL(1, 1, M, Y + 1, M));
            long long cand4 = INF, a = INF, b = INF;
            if(RS[s] < M)a = qrL(1, 1, M, RS[s] + 1, M);
            if(LS[t] > 1)b = qrR(1, 1, M, 1, LS[t] - 1);
            if(a < INF && b < INF)cand4 = min(cand4, a + b);
            a = INF, b = INF;
            if(LS[s] > 1)a = qrR(1, 1, M, 1, LS[s] - 1);
            if(RS[t] < M)b = qrL(1, 1, M, RS[t] + 1, M);
            if(a < INF && b < INF)cand4 = min(cand4, a + b);
            long long cand = min(cand3, cand4);
            if(cand == INF)printf("-1\n");
            else { long long ans = W[s] + W[t] + cand; printf("%lld\n", ans); }
        }
    }
    return 0;
}

```

---

### 题解 5：题解：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：Neil_Qian（UID 367359）
- 发布时间：2025-02-26 21:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r1sz4617

# AT_arc193_a [ARC193A] Complement Interval Graph 题解

赛时比较唐，被 corner case 卡了半个小时。纪念一下。

对于一组询问，令依次经过的区间编号为 $p_1,p_2,\dots,p_k$，其中 $p_1=x,p_k=y$。

观察样例，发现至多经过 $1$ 个区间进行转移。可惜，这是错的。但这是有启发性的。

考虑一些对区间的约束。先考虑 $x,y$ 两区间不交和经过一个区间进行转移的情况，这些是简单的。

因为两个区间相交，不妨设 $L_y\le L_x\le R_y\le R_x$。对于区间 $p_1$，有两种情况：

- $R_{x}<L_{p_1}$：发现这样同时会满足 $R_y<L_{p_1}$，直接一步转移显然不劣。

- $R_{p_1}<L_x$：同理对于 $y$ 来说只用考虑 $R_y<L_{p_k}$ 的情况，而综合两个条件会发现有 $R_{p_1}<L_{p_k}$，即两个区间不交。

综上只考虑 $k\le 2$ 的情况显然不劣。

**注意特判区间是包含关系的情况。**

---

### 题解 6：题解：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：nnn233（UID 993065）
- 发布时间：2025-02-24 08:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cmoi5km2

# 题解：AT\_arc193\_a \[ARC193A] Complement Interval Graph

### 简要题意

有 $N$ 个点，点 $i$ 有点权 $W_i$。\
每个点 $i$ 有一个区间 $[L_i,R_i]$，两个区间不交的点之间有一条无向边。\
有 $Q$ 个询问，每个询问给定 $s_i$ 和 $t_i$，求一条从 $s_i$ 到 $t_i$ 路径的最小权值，不存在输出 `-1`。（此处路径的权值定义为路径上所有点权之和，包括起点和终点）\
约束条件\
$2 \le N \le 2 \times 10^5$\
$1 \le Q \le 2 \times 10^5$\
$1 \le W_i \le 10^9$\
$1 \le L_i \le R_i \le 2N$\
$1 \le s_i,t_i \le N$\
$s_i \neq t_i$

所有输入均为整数。

### 思路

首先建图是不可能建图的，建图不管是时间还是空间都承受不起。

考虑 $s$ 和 $t$ 区间不交，此时路径最小权值为 $W_s+W_t$。

考虑 $s$ 和 $t$ 区间相交，我们需要走过一些中转点，由题意得，与 $s$ 相连的点一定与 $s$ 区间不交，与 $t$ 相连的点一定与 $t$ 区间不交。\
根据这两种情况分类讨论，路径有两种情况。

- 设中转点为 $k_0$，$k_0$ 与 $s$ 区间不交，同时与 $t$ 区间不交，路径为 $s \to k_0 \to t$。

- 设中转点位 $k_1,k_2$，\
  $k_1$ 与 $s$ 区间不交，同时与 $t$ 区间相交，\
  $k_2$ 与 $t$ 区间不交，同时与 $s$ 区间相交，\
  路径为 $s \to k_1 \to k_2 \to t$。

我们预处理前缀后缀最小值，询问时 $O(1)$ 查询出满足条件最小的 $k,k_1,k_2$, 然后答案在上述两种情况取最小值。

### CODE

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+50;
int n,m,q,res,sum;
int a[N],L[N],R[N];
ll w[N],minL[N<<1],minR[N<<1],ans;
int main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>w[i];
    for(int i=0;i<=2*n+1;i++)minL[i]=minR[i]=INT_MAX;//注意边界
    for(int i=1;i<=n;i++){
        cin>>L[i]>>R[i];
        minL[R[i]]=min(minL[R[i]],w[i]);
        minR[L[i]]=min(minR[L[i]],w[i]);
    }
    //预处理前缀后缀最小值
    for(int i=2;i<=2*n;i++)minL[i]=min(minL[i-1],minL[i]);
    for(int i=n*2-1;i>=1;i--)minR[i]=min(minR[i+1],minR[i]);
    
    cin>>q;
    while(q--){
        int s,t;
        ans=INT_MAX;
        cin>>s>>t;
        if(R[s]>R[t])swap(s,t);
        if(R[s]<L[t]){//s与t区间不交
            cout<<w[s]+w[t]<<"\n";
            continue;
        }
        if(R[s]>=L[t]){//s与t区间相交
            if(L[s]>=L[t])ans=min(minR[R[t]+1],minL[L[t]-1]);//特判一下s与t区间包含的情况
            else{
                ans=min(minR[R[t]+1],minL[L[s]-1]);    //k0
                ans=min(ans,minL[L[t]-1]+minR[R[s]+1]);//k1+k2
            }
            if(ans==INT_MAX)cout<<"-1\n";
            else cout<<w[s]+w[t]+ans<<"\n";
        }
    }
    return 0;
}
/*
 
*/
 
/*
文件名: a.cpp
创建时间: 2025-02-23 19:45:48
作者: nnn233
*/
```

---

### 题解 7：【题解】[ARC193A] Complement Interval Graph

- 作者：OneLeft（UID 574215）
- 发布时间：2025-02-24 07:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uvze4q49

## 题意
给你 $n$ 段区间 $[l_i,r_i]$，当且仅当 $[l_i,r_i]$ 与 $[l_j,r_j]$ 没有焦点时，$i$ 和 $j$ 之间有一条无向边。每个点 $i$ 有点权 $a_i$，定义一条路径的权值为这条路径上的点权之和，给出若干询问，求出 $u$ 和 $v$ 之间路径权值可能的最小值，若不存在路径，输出 $-1$。
## 思路
设询问的两个点为 $x$ 和 $y$，分类讨论一下询问中两个区间的情况：
- 不相交：$x$ 和 $y$ 之间肯定有一条边，最小可能边权即为 $a_x+a_y$。
- 包含：我们可以认为是从更大的区间走到另一个区间，假设 $[l_x,r_x]$ 是更大的区间，手玩一下可以发现可能的路径必然先跳到不与 $[l_x,r_x]$ 相交的区间，再跳到 $[l_y,r_y]$。因为 $x$ 包含了 $y$，所以这种路径一定可行，现在我们需要找出与 $[l_x,r_x]$ 不相交的区间中权值最小的那个，也就是说右端点小于 $l_x$ 或者左端点大于 $r_x$ 的区间中权值最小的那个，维护前缀最小和后缀最小即可。
- 相交，不包含：假设有一个区间 $[l_z,r_z]$，其中 $l_z=\min(l_x,l_y)$，$r_z=\max(r_x,r_y)$，则可以转化为上一种情况。但是在这种情况下还存在另一条可能的路径：从 $x$ 开始，先跳到不与 $x$ 相交且与 $y$ 相交的区间，再跳到与 $x$ 相交且与 $y$ 不相交的区间，最终跳到区间 $y$。这条路径可能的最小权值为 $a_x+a_y$ 再加上右端点在 $\max(l_x,l_y)$ 左边的区间的权值与左端点在 $\min(r_x,r_y)$ 右边的区间的权值（右端点在 $\max(l_x,l_y)$ 左边的区间必然不与 $x$ 和 $y$ 中的某一个区间相交，端点在 $\min(r_x,r_y)$ 右边的区间必然不与另一个区间相交）。维护前缀最小和后缀最小即可。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+5,inf=(int)1e18+5;
int a[N],l[N],r[N],minl[N<<1],minr[N<<1];
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=0;i<=n*2+1;i++)minl[i]=minr[i]=inf;
    for(int i=1;i<=n;i++)
    {
        cin>>l[i]>>r[i];
        minl[r[i]]=min(minl[r[i]],a[i]);
        minr[l[i]]=min(minr[l[i]],a[i]);
    }
    for(int i=1;i<=n*2;i++)minl[i]=min(minl[i-1],minl[i]);
    for(int i=n*2;i>=1;i--)minr[i]=min(minr[i+1],minr[i]);
    int q;
    cin>>q;
    for(int x,y;q>=1;q--)
    {
        cin>>x>>y;
        int ans=a[x]+a[y];
        if(r[x]>=l[y]&&r[y]>=l[x])
        {
            int l1=min(l[x],l[y]),r1=max(r[x],r[y]);
            int tmp=min(minl[l1-1],minr[r1+1]);
            if(l[x]<=l[y]&&r[x]<=r[y]||l[y]<=l[x]&&r[y]<=r[x])
            {
                int l2=max(l[x],l[y]),r2=min(r[x],r[y]);
                tmp=min(tmp,minr[r2+1]+minl[l2-1]);
            }
            if(tmp==inf)ans=-1;
            else ans+=tmp;
        }
        cout<<ans<<'\n';
    }
    return 0;
}
```

---

### 题解 8：题解：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2025-02-24 22:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7hrk7ruv

有一个很粤台晋的做法就是说直接暴力 $O(n^2)$ 建图，然后 $O(n^3)$ 跑 Floyd 求答案。看得出来没有什么前途。

考虑更聪明一些的做法。发现图十分特殊，$i,j$ 两个点有边当且仅当 $[l_i,r_i]\cap[l_j,r_j]=\emptyset$。因此大力猜测若两点连通，则最短路径经过的点数一定很少。

对于 $Q$ 次询问中的每一个 $(s,t)$，若：

+ $[l_s,r_s]\cap[l_t,r_t]=\emptyset$，则显然直接从 $s$ 走到 $t$ 必为最优解，花费的代价为 $W_s+W_t$。
+ 否则，若存在一个 $o$，使得 $[l_s,r_s]\cap[l_o,r_o]=\emptyset$ 且 $[l_o,r_o]\cap[l_t,r_t]=\emptyset$，则该花费为 $W_s+W_t+W_o$。枚举所有的 $o$ 求最小值即可。
+ 若存在两个 $o_1,o_2$ 使得 $[l_s,r_s]\cap[l_{o_1},r_{o_1}]=\emptyset$，$[l_{o_1},r_{o_1}]\cap[l_{o_2},r_{o_2}]=\emptyset$ 且 $[l_{o_2},r_{o_2}]=\emptyset$，则该花费为 $W_s+W_t+(W_{o_1}+W_{o_2})$，枚举所有的 $o_1,o_2$ 取最小值即可。

然后可以证明，只存在下面两种合法的情况：

+ 最优解存在于上面三种情况中。
+ $s$ 根本走不到 $t$。

下面给出结论的证明：（在存在一条路径的前提下）考虑反证。则即为证下面条件恒不成立：

+ 对于给定的 $s,t$，同时满足下面三个条件：
  + $[l_s,r_s]\cap[l_t,r_t]\neq\emptyset$。
  + $\forall o,[l_s,r_s]\cap[l_o,r_o]\neq\emptyset$ 或 $[l_o,r_o]\cap[l_t,r_t]\neq\emptyset$。
  + $\forall o_1,o_2,[l_s,r_s]\cap[l_{o_1}, r_{o_1}]\neq\emptyset$ 或 $[l_{o_1},r_{o_1}]\cap[l_{o_2},r_{o_2}]\neq\emptyset$ 或 $[l_{o_2},r_{o_2}]\cap[l_t,r_t]\neq\emptyset$。

这里钦定 $l_s<l_t$。若 $l_s>l_t$ 则交换 $s,t$ 可以得到和上面一样的结果。

+ 对于上述的条件 $1$，若 $[l_t,r_t]\subseteq[l_s,r_s]$，则此时所有和 $[l_s,r_s]$ 无交的区间，其必然都和 $[l_t,r_t]$ 区间无交。那么其必然能满足上述的条件 $2$。因此想要让上述条件成立，当且仅当 $r_s<r_t$。此时四个点由 $l_s,l_t,r_s,r_t$ 的形式排列。
+ 然后来考虑条件 $2$。若要满足之，则必须对于所有和 $[l_s,r_s]$ 无交的区间 $[l_o,r_o]$，都有 $[l_t,r_t]$ 和 $[l_o,r_o]$ 有交。因此可以推断出 $\forall o,l_o>r_s$。同理，对于所有和 $[l_t,r_t]$ 无交的区间 $[l_o,r_o]$，都有 $[l_s,r_s]$ 和 $[l_o,r_o]$ 有交。因此可以推断出 $\forall o,r_o<l_t$。
+ 考虑令 $u$ 为上述第一个 $o$，$v$ 为上述第二个 $o$。则此时必有逻辑关系 $l_v\le r_v<l_t\le r_s<l_u\le l_v$ 成立。很容易推断出 $[l_v,r_v]$ 和 $[l_u,r_u]$ 无交，$[l_u,r_u]$ 和 $[l_s,r_s]$ 无交，$[l_v,r_v]$ 和 $[l_t,r_t]$ 无交。因此此时条件 $3$ 不成立，和假设矛盾。因此该结论得证。

---

此时考虑对 $Q$ 次询问 $s,t$，每一次都暴力枚举三种情况的答案。对于每一组询问，三类问题的时间复杂度分别为 $O(1)$，$O(n)$ 和 $O(n^2)$，加上 $Q$ 组数据后最劣时间复杂度为 $O(Qn^2)$，显然无法通过问题（甚至和一开始没有分析的时候时间复杂度相同）。因此考虑优化问题，分别处理三种情况的答案。

对于第一种情况，本身时间复杂度就是 $O(1)$ 的了，无需进行进一步的优化。

对于第二种情况，单次询问时间复杂度为 $O(n)$，需要优化：考虑到寻找的区间 $[l_o,r_o]$ 需要同时和 $[l_s,r_s]$ 以及 $[l_t,r_t]$ 无交，但是此时必然有 $[l_s,r_s]$ 和 $[l_t,r_t]$ 有交（否则第一种情况一定为最优解），因此只需要考虑两种情况，即 $r_o<l_s$ 和 $r_t<l_o$ 即可。可以对点离线排序然后线性对 $r$ 维护前缀 $w$ 权最小值和 $l$ 维护后缀 $w$ 权最小值，对上述两个值取 $\min$ 即可，预处理时间复杂度为 $O(n\log n)$，单次查询时间复杂度为 $O(1)$。

对于第三种情况，单次询问时间复杂度为 $O(n^2)$，需要优化：考虑到需要寻找两个区间 $[l_{o_1},r_{o_1}]$ 和 $[l_{o_2},r_{o_2}]$，且需要满足 $[l_s,r_s]$ 和 $[l_{o_1},r_{o_1}]$ 无交，$[l_{o_1},r_{o_1}]$ 和 $[l_{o_2},r_{o_2}]$ 无交，$[l_{o_2},r_{o_2}]$ 和 $[l_t,r_t]$ 无交。但是此时必然有 $[l_s,r_s]$ 和 $[l_t,r_t]$ 有交，因此此时 $[l_{o_1},r_{o_1}]$ 必然在 $[l_t,r_t]$ 区间的右侧，即 $l_{o_1}>r_t$，且 $[l_{o_2},r_{o_2}]$ 必然在 $[l_s,r_s]$ 区间的左侧，即 $r_{o_2}<l_s$。发现这两个东西互相独立，因此可以根据上一种情况处理的前后缀 $w$ 权最小值，分别在 $[1,l_s)$ 中取前缀 $w$ 权 $\min$ 值，$(r_t,n]$ 中取后缀 $w$ 权 $\min$ 值，对这两个值求和就是最小的答案。（注：该情况计算的时候，务必保证 $[l_s,r_s]$ 和 $[l_t,r_t]$ 两个区间之间不存在任何包含关系，否则后果自负）。

若上述三种情况均未找到合法的解，则根据上面的结论可知，此时 $s$ 到 $t$ 必然不存在通路，输出 $-1$ 即可。

此时总时间复杂度为 $O(n\log n+Q)$，可不可以优化掉 $n$ 上的 $\log$？显然是可以的，其实不需要对所有点对应区间排序，直接在对应数组中取 $\min$，然后分别做前后缀 $\min$ 即可。此时总时间复杂度为 $O(n+Q)$ 即线性，可以随便通过。

代码，理解了上面的步骤（或者猜出结论）之后还是很简单的。

```cpp
#pragma GCC optimize(3, "Ofast", "inline")
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 1000010;
int w[N], l[N], r[N], pre[N], suf[N];
signed main() {
    cout << fixed << setprecision(15);
    cin.tie(0)->sync_with_stdio(false);
    int n, q;
    cin >> n;
    for (int i = 1; i <= n; ++i) cin >> w[i];
    for (int i = 1; i <= n; ++i) cin >> l[i] >> r[i];
    memset(pre, 0x3f, sizeof pre);
    memset(suf, 0x3f, sizeof suf);
    for (int i = 1; i <= n; ++i) {
        pre[r[i]] = min(pre[r[i]], w[i]);
        suf[l[i]] = min(suf[l[i]], w[i]);
    }
    for (int i = 1; i <= n + n; ++i) pre[i] = min(pre[i], pre[i - 1]);
    for (int i = n + n; i; --i) suf[i] = min(suf[i], suf[i + 1]);
    cin >> q;
    while (q--) {
        int s, t;
        cin >> s >> t;
        if (r[s] < l[t] || r[t] < l[s]) cout << w[s] + w[t] << '\n';
        else {
            int res = min(pre[min(l[s], l[t]) - 1], suf[max(r[s], r[t]) + 1]);
            if (r[s] <= r[t] && l[s] <= l[t]) res = min(res, pre[max(l[s], l[t]) - 1] + suf[min(r[s], r[t]) + 1]);
            else if (r[s] > r[t] && l[s] > l[t]) res = min(res, pre[max(l[s], l[t]) - 1] + suf[min(r[s], r[t]) + 1]);
            if (res > 1e18) res = -1;
            else res += w[s] + w[t];
            cout << res << '\n';
        }
    }
    return 0;
}
```

---

### 题解 9：题解：AT_arc193_a [ARC193A] Complement Interval Graph

- 作者：WuMin4（UID 766913）
- 发布时间：2025-02-24 19:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pweuuebs

## [\[ARC193A\] Complement Interval Graph](https://atcoder.jp/contests/arc193/tasks/arc193_a)

## 题意

给出 $n$ 个数字区间 $[l_i,r_i]$（表示从 $l_i$ 到 $r_i$ 的所有整数）以及每个区间的权值 $w_i$，两个区间可以互相到达仅当两个区间没有交集。有 $q$ 组询问，每次询问给出 $x,y$，问从第 $x$ 个区间到第 $y$ 个区间所经过的所有区间（包括 $x,y$）的最小权值和。

## 思路

考虑分类讨论。

1. 两个区间没有交集。

这时 $x$ 可以直接到达 $y$，答案即为 $w_x+w_y$。

2. 两个区间有交集，考虑以下两种情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/d5mkcxpp.png)

这时可以找到一个不跟 $x,y$ 之中任意一个区间相交的最小权值区间 $k$，答案即为 $w_x+w_k+w_y$。

![](https://cdn.luogu.com.cn/upload/image_hosting/7j7eolf5.png)

可以发现当两个区间不存在包含关系时，还可以选择在右端点最小的区间右边找到一个不相交的最小权值区间 $k_1$，在左端点最大的区间左边找到一个不相交的最小权值区间 $k_2$，此时答案即为 $w_x+w_{k_1}+w_{k_2}+w_y$。

可以证明，不存在除了以上两种情况以外更优的走法，因为对于任意一种合法走法总是可以优化为中间经过不超过两个区间的走法。

快速找到不跟某个区间相交的最小区间很简单。对于两区间 $[l_1,r_1]$ 与 $[l_2,r_2]$ 仅当 $r_1<l_2$ 或 $r_2<l_1$ 时不相交，于是对区间的 $l$ 和 $r$ 分别排序，并对每个 $i$ 预处理出 $r$ 不大于 $i$ 与 $l$ 不小于 $i$ 的区间的权值最小值即可。

## 代码

（赛时写蠢了，没看到 $1\le L,R\le 2N$，参考价值不大）

[code](https://atcoder.jp/contests/arc193/submissions/63099052)

---

