# AT_abc201_f [ABC201F] Insertion Sort

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc201_f

## 题目描述

有 $N$ 个人，编号为 $1$ 到 $N$，他们从左到右排成一列。最初，从左起第 $i$ 个人的编号为 $P_i$。

你的目标是通过重复以下三种操作，使得所有人从左到右按编号升序排列。这些操作可以以任意顺序进行任意多次（也可以不进行）。

- 选择一个整数 $i\ (1 \leq i \leq N)$，支付代价 $A_i$，将编号为 $i$ 的人移动到任意位置。
- 选择一个整数 $i\ (1 \leq i \leq N)$，支付代价 $B_i$，将编号为 $i$ 的人移动到最左端。
- 选择一个整数 $i\ (1 \leq i \leq N)$，支付代价 $C_i$，将编号为 $i$ 的人移动到最右端。

请最小化达到目标所需支付的总代价。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $P_1$ $P_2$ $\ldots$ $P_N$  
> $A_1$ $B_1$ $C_1$  
> $A_2$ $B_2$ $C_2$  
> $\vdots$  
> $A_N$ $B_N$ $C_N$

## 输出格式

输出达到目标所需支付的总代价的最小值。

## 样例

### 样例输入 #1

```text
3
3 1 2
9 3 5
8 6 4
9 4 6
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
6
2 6 5 3 4 1
10 8 16
30 2 10
10 17 8
11 27 22
8 6 5
15 29 2
```

### 样例输出 #2

```text
15
```

### 样例输入 #3

```text
9
3 8 4 7 6 9 1 5 2
7976 3696 9706
768 8807 8521
1133 8683 7120
1189 3331 2259
900 7451 1159
6126 2639 7107
5540 8253 2891
8417 4220 9091
8732 1417 1540
```

### 样例输出 #3

```text
15865
```

### 样例输入 #4

```text
12
11 9 1 12 2 7 3 5 10 4 6 8
3960 3158 9029
6521 6597 7581
5688 2299 2123
4946 4298 9122
394 4350 9142
3098 7151 2039
8525 3758 6155
6970 3658 9353
9780 1778 3608
6065 5562 923
9701 5524 6482
9395 6016 705
```

### 样例输出 #4

```text
20637
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq P_i \leq N$
- $1 \leq A_i, B_i, C_i \leq 10^9$
- $P_i \neq P_j\ (i \neq j)$
- 所有输入均为整数

## 样例解释 1

只需支付代价 $C_3=6$，将第 $3$ 个人移动到最右端，即可使所有人按升序排列。不存在比这更低的总代价，因此答案为 $6$。

## 样例解释 2

按以下顺序操作可以达到最小总代价：
- 支付代价 $B_1=8$，将编号为 $1$ 的人移动到最左端。
- 支付代价 $C_5=5$，将编号为 $5$ 的人移动到最右端。
- 支付代价 $C_6=2$，将编号为 $6$ 的人移动到最右端。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：[ABC201F] Insertion Sort

- 作者：Tx_Lcy（UID 253608）
- 发布时间：2023-06-09 11:00
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/mks2xnw4

[题目传送门](https://www.luogu.com.cn/problem/AT_abc201_f)

难度：$2484$。

好像跟现有题解思考过程不太一样，不过码写出来是一样的。

## 思路

我们先让 $B_i,C_i$ 都与 $A_i$ 取 $\min$，这样往左移，往右移都一定不劣于任意移。

假如我们已经确定了我们要进行哪些操作，顺序是如何的。

我们可以按照如下顺序执行：整体向左移，整体向右移，任意移。

设向左移的数颜色为 $1$，向右移的数颜色为 $2$，任意移或不移的数颜色为 $3$。

则执行完整体向左移和整体向右移后操作原序列会变成：$1...13...32...2$。

简单地贪心一下，其中整体向左移一定是 $p_i$ 大的先向左移，整体向右移一定是 $p_i$ 小的先向右移，因为这样可以保证左边的一段和右边的一段都是有序的。

然后我们发现往左移的数在值域上是一段前缀，往右移的数在值域上是一段后缀。

为啥呢？假设往左移的数是值域上一段前缀扣掉一些点，那么这些点不管是往右移了，还是没有移动，还是要移回来，插入到往左移的数中间。这是一个任意移操作，而由于我们可以另这个数跟着往左移的数一起往左移，且往左移操作一定是不劣与任意移的，所以原命题成立，往右移也是同理的。

这样我们同时也证明了中间那些任意移或不移的数在值域上也是连续的。

我们考虑固定哪些数往左移，哪些数往右移，如何计算中间段的贡献。

不难发现不移动的数一定是一个上升子序列，这样我们就可以直接 $\rm DP$ 了，用树状数组优化这个 $\rm DP$ 可以做到 $\mathcal O(n^2 \log n)$ 的时间复杂度。

写完这个之后，我瞪着这个奇怪的区间带权最长上升子序列瞪了 $20 \min$，发现完全不会优化。

然后，我发现我们可以把前面的：$1...13...3$ 并到一个 $\rm DP$ 状态里算，不需要枚举 $1,3$ 的分割点。

设 $f_i$ 表示前面 $i$ 个点是 $1..13..3$ 的最小代价，然后我们加上 $\sum_{j=i+1}^n C_j$ 之后就是当前的答案。

$f_i$ 的转移也是简单的：$f_i=\min(\sum_{j=1}^i B_j,f_k+\sum_{j=k+1}^{i-1} A_j)$，其中 $k < q_i$（$q_i$ 表示值为 $i$ 的数在原数组里的编号）。

然后可以直接树状数组优化转移，时间复杂度 $\mathcal O(n \log n)$。

## 代码

```cpp
//A tree without skin will surely die.
//A man without face will be alive
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define lowbit(x) (x&-x)
int const N=2e5+10;
int p[N],q[N],f[N],pre[N],suf[N],a[N],b[N],c[N],sum[N];
struct Tree_Array{
    int c[N];
    int query(int x){int res=1e18;while (x) res=min(res,c[x]),x-=lowbit(x);return res;}
    void update(int x,int v){while (x<N) c[x]=min(c[x],v),x+=lowbit(x);}
}T;
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    memset(T.c,0x3f,sizeof(T.c));
    int n;cin>>n;
    for (int i=1;i<=n;++i) cin>>p[i],q[p[i]]=i;
    for (int i=1;i<=n;++i) cin>>a[i]>>b[i]>>c[i],b[i]=min(b[i],a[i]),c[i]=min(c[i],a[i]);
    for (int i=1;i<=n;++i) pre[i]=pre[i-1]+b[i];
    for (int i=n;i>=1;--i) suf[i]=suf[i+1]+c[i];
    for (int i=1;i<=n;++i) sum[i]=sum[i-1]+a[i];
    int ans=1e18,res=0;
    for (int i=1;i<=n;++i){
        f[q[i]]=min(pre[i-1],T.query(q[i]-1)+sum[i-1]);
        ans=min(ans,suf[i+1]+f[q[i]]);
        T.update(q[i],f[q[i]]-sum[i]);
    }
    cout<<ans<<'\n';
    return 0;
}
```

---

### 题解 2：ABC201F 题解

- 作者：songhongyi（UID 122079）
- 发布时间：2023-03-17 11:42
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/1eqvf3iu

官方题解做法。

显然一个人只会移动一次，因为多次反复横跳没有什么意义。

我们考虑那些没有移动的人，显然至少存在一个。证明只需考虑把编号最大的一个向左移动的固定住，显然至少可以减少这一个人的代价。

那我们不难发现，不移动的人相当于把原来的人按照编号划分成了若干个区间。具体地说，在固定的人确定为 $S_1<S_2<\cdots S_k$ 后，你的策略应该是：

* 编号小于 $S_1$ 的从大到小放到左边，代价为 $\min(A_i,B_i)$；
* 编号大于 $S_k$ 的从小到大放到右边，代价为 $\min(A_i,C_i)$；
* 其余的放到对应的位置上，代价为 $A_i$。

问题变成随意安排一个人是否不动，最小化代价和。因为 $S$ 中的数在原序列中也要升序，所i有从小到大考虑的话，前面人的安排不影响后面的人，即问题没有后效性。

因而我们可以进行 dp。设 $dp_i$ 表示考虑到编号不超过 $i$ 的人，且满足 $i\in S$ 的最小代价和。

不难得到转移方程：
$$
dp_i = \min \left (\sum_{j=1}^{i-1} \min (A_j,B_j),\min_{j<i,p'_{j}<p'_{i}}\left(dp_j+\sum_{k=j+1}^{i-1}A_k\right)\right )
$$


其中 $p'$ 是原排列的逆。前半部分表示令 $i$ 为第一个固定住的，后半部分表示枚举前一个固定的人 $j$。

最后的答案应该是：
$$
\min _{1\le i\le n} \left(dp_i+\sum_{j=i+1}^n \min(A_j,C_j)\right)
$$


两个求和都可以通过前缀和解决，但是后半部分因为要枚举 $j$，复杂度为 $O(n^2)$，无法通过。我们试图进行优化。

考虑将常数分离出来。我们设 $sum_i = \sum _{j=1}^i A_j$，则有：
$$
dp_j+\sum_{k=j+1}^{i-1}A_k=dp_j+sum_{i-1}-sum_j
$$
我们将 $dp_j-sum_j$ 视为一个整体，将 $sum_{i-1}$ 移到这个问题等价于在二维偏序中找最小值。我们在一个数据结构中动态地实现这些事情：

* 查询 $p'_i$ 前的前缀最小值；
* 将 $p'_i$ 的值设为 $dp_i-sum_i$。

显然一个线段树可以维护这件事情。复杂度 $O(n \log n)$。

参考代码：

```cpp
//
// Problem: [ABC201F] Insertion Sort
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/AT_abc201_f
// Memory Limit: 1 MB
// Time Limit: 2000 ms

#include <iostream>
#define lson x * 2
#define rson x * 2 + 1
using namespace std;
int p[ 200010 ], pos[ 200010 ];
int a[ 200010 ], b[ 200010 ], c[ 200010 ];
long long int tree[ 800010 ];
void pushup( int x )
{
    tree[ x ] = min( tree[ lson ], tree[ rson ] );
}
void build( int x, int l, int r )
{
    if ( l == r )
    {
        tree[ x ] = 0x3f3f3f3f3f3f3f3f;
    }
    int mid = ( l + r ) / 2;
    build( lson, l, mid );
    build( rson, mid + 1, r );
}
void update( int x, int l, int r, int p, long long int v )
{
    if ( l == r )
    {
        tree[ x ] = min( tree[ x ], v );
        return;
    }
    int mid = ( l + r ) / 2;
    if ( p <= mid )
    {
        update( lson, l, mid, p, v );
    }
    else
    {
        update( rson, mid + 1, r, p, v );
    }
    pushup( x );
}
long long int query( int x, int l, int r, int p )
{
    if ( r <= p )
    {
        return tree[ x ];
    }
    int mid = ( l + r ) / 2;
    if ( p <= mid )
    {
        return query( lson, l, mid, p );
    }
    else
    {
        return min( tree[ lson ], query( rson, mid + 1, r, p ) );
    }
}
void updatet( int x, int l, int r, int p, long long int v )
{
    tree[ p ] = v;
}
long long int queryt( int x, int l, int r, int p )
{
    long long int ans = tree[ p ];
    for ( int i = 1; i < p; i++ )
    {
        ans = min( ans, tree[ i ] );
    }
    return ans;
}
long long int suma[ 200010 ], sumab[ 200010 ], sumac[ 200010 ];
long long int dp[ 200010 ];
int main()
{
    int n;
    cin >> n;
    for ( int i = 1; i <= n; i++ )
    {
        cin >> p[ i ];
        pos[ p[ i ] ] = i;
    }
    for ( int i = 1; i <= n; i++ )
    {
        cin >> a[ i ] >> b[ i ] >> c[ i ];
        suma[ i ] = suma[ i - 1 ] + a[ i ];
        sumab[ i ] = sumab[ i - 1 ] + min( a[ i ], b[ i ] );
        sumac[ i ] = sumac[ i - 1 ] + min( a[ i ], c[ i ] );
    }
    for ( int i = 1; i <= n; i++ )
    {
        dp[ i ] = sumab[ i - 1 ];
        dp[ i ] = min( dp[ i ], query( 1, 1, n, pos[ i ] ) + suma[ i - 1 ] );
        update( 1, 1, n, pos[ i ], dp[ i ] - suma[ i ] );
    }
    long long int ans = 0x3f3f3f3f3f3f3f3f;
    for ( int i = 1; i <= n; i++ )
    {
        ans = min( ans, dp[ i ] + sumac[ n ] - sumac[ i ] );
    }
    cout << ans << endl;
}
```

---

### 题解 3：题解：AT_abc201_f [ABC201F] Insertion Sort

- 作者：IroP（UID 776873）
- 发布时间：2024-06-12 15:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5two5btx

题意清晰，不再赘述。

## 分析

一道看上去就是 dp 或者贪心的题。

先做一个小处理，将 $ b_i $ 和 $ c_i $ 分别对 $ a_i $ 取 $ \min $，方便我们计算单纯往左右移动的最小花费。

我们不会想去动那些“高花费”的人，所以思考：在最小花费的排序中，总有些人是没有动过的，并且这些数一定构成了一个单调上升的子序列。想象一下，值域上被子序列划分成很多段，它们是不可移动的，在第一个断点前面那一段，必须要把数组里的下标移到断点对应的位置之前（左边），这会花费我们 $ \sum b $ 的代价移动；最后一个断点后面的段要花费 $ \sum c $ 的代价；被断点“夹”住的点往左或右是不确定的，需要 $ \sum a $ 的代价。定义状态 $ f_i $ 表示以 $ i $ 做为最后一个“断点”或者说上升子序列的结尾排序的最小花费。记 $ p_i $ 为排序前编号为 $ i $ 的人对应的位置。从上升子序列入手，得到状态转移方程：
$$
f_i = \min( \sum_{k=1}^{i-1} b_k ,\min_{ j \le i \, , \, p_j \le p_i } f_j + \sum_{k=j+1}^{i-1} a_k )
$$
后面那一坨东西是一个明显的二维偏序，用权值树状数组维护一下 $ f_j - sum_j $ 的最小值，让查询结果加上 $ sum_{i-1} $ 就可以了（$ sum $ 为 $ a $ 的前缀和）。别忘了还要把最后一个断点后那一段加上去，最后的答案就是：
$$
\min( f_i + \sum_{j=i+1}^{n} c_j )
$$

## 代码

没有刻意压行。

```cpp
// Liberty/.
#include <iostream>
using namespace std;

typedef long long ll;
const int N=2e5+5; const ll inf=0x3f3f3f3f3f3f3f3f;
int n,p[N]; ll sa[N],sb[N],sc[N],t[N],dp[N],ans=inf;
inline int lb(int x){ return x&-x; }
void upd(int x,ll k){ for(;x<=n;x+=lb(x)) t[x]=min(t[x],k); }
ll ask(int x){ ll ret=inf; for(;x;x-=lb(x)) ret=min(ret,t[x]); return ret; }
int main(){
	scanf("%d",&n);
	for(int i=1,x;i<=n;i++) t[i]=inf,
		scanf("%d",&x),p[x]=i;
	for(int i=1,a,b,c;i<=n;i++)
		scanf("%d%d%d",&a,&b,&c),
		sa[i]=sa[i-1]+a,
		sb[i]=sb[i-1]+min(a,b),
		sc[i]=sc[i-1]+min(a,c);
	for(int i=1;i<=n;i++)
		ans=min(ans,(dp[i]=min(sb[i-1],ask(p[i])+sa[i-1]))+sc[n]-sc[i]),
		upd(p[i],dp[i]-sa[i]);
	return printf("%lld",ans),0;
}
```

---

### 题解 4：题解：AT_abc201_f [ABC201F] Insertion Sort

- 作者：xpigeon（UID 1470997）
- 发布时间：2025-09-24 09:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/st50msnd

我是看了题解才学会这道题的，重新写一篇题解是为了理清思路，所以本篇题解尽量重现思考过程，但可能不够简洁，如果您觉得描述过于冗余，请别喷我。（

[link](https://atcoder.jp/contests/abc201/tasks/abc201_f "link")

题目给出了 $1$ 到 $n$ 的一组排列 $x_1,x_2...x_n$，并对于第 $i$ 个数 $1\le i \le n$ 给出三个操作：
 1. 花费 $A_i$ 的代价，把第 $i$ 个数移动到任意位置。
 2. 花费 $B_i$ 的代价，把第 $i$ 个数移动到最左边。
 3. 花费 $C_i$ 的代价，把第 $i$ 个数移动到最右边。

可以进行无数次操作，求经过若干次操作后把该排列按从小到大排序需要到最小代价是多少？

对于这种给出不同操作不同代价，并最终达成某种目的题目，比较容易想到可能需要通过 $dp$ 来寻找最优解，我们先尝试能否设计出正确的 $dp$ 状态和复杂度能够接受的状态转移。

开始思考之前，我们发现题目中给出的“向左移”和“向右移”操作是一种比较受限制的操作，而“任意移动”相对自由，我们尽可能地希望使用受限制的操作时的代价比自由的操作更小，因此可以考虑将每个 $B_i$ 和 $C_i$ 与 $A_i$ 取 $\min$，这样至少保证受限制的操作的代价不劣。~~否则太亏（~~

现在考虑 $dp$ 的阶段可以用什么来划分，但好像直接去简单地划分并不好做，如第 $i$ 个位置前排好序的最小代价，我们不好得知在局部排好序后的具体形态，也不能从这样的子问题转移到更大的问题，我们还是先来发掘一些性质。

有一个不难理解的结论：在最优的操作方案中必然会有一个数字是没有移动的，否则可以通过固定一个“向左移动的最大数”或者”向右移动的最小数”来减少一个人的消耗，在排好序后，这些人不用动也会处于一个正确的位置。

这一结论是基于值域的，我们可以尝试把 $dp$ 阶段设为规定值为 $x$ 的数字不动，再把整个序列排好序最小代价，显然存在一种方案，可以将小于 $x$ 的数按从大到小的顺序放到最左边，把大于 $x$ 的数字按从小到大的顺序放到最右边，这样的操作方案肯定是合法的，但没有用到“任意移动”的操作，也好像没什么办法去转移。

我们尝试加强结论：最优方案中可能不止是一个数没有移动，还可以是所给排列中的一个上升子序列没有被移动，显然这样的上升子序列的相对位置是正确的，可以将值小于上升子序列中第一个数的都按顺序放最左边，值大于上升子序列中最后一个数的都按顺序放最右边，值处于上升子序列中间的使用“任意移动”的操作排序。

这一结论直接启发我们的状态设计和转移，我们可以与刚才一样以值域作为 $dp$ 的阶段，为了方便转移，状态重新表述为：$dp_x$ 表示把值域在 $[1,x]$ 区间内的数字排好序所需要的最小代价。

状态转移方程为（以下的 $p_x$ 表述为数字 $x$ 在排序前所处的位置）：
$$dp_x= \min \{\sum_{i=1}^{x-1}b_i,\min_{\large y < x,p_y<p_x} (dp_y+\sum_{k=y+1}^{x-1}A_k) \}$$

可以形象化地理解一下这一转移：相当于我们在排序前的数列选择了两个数作为不进行移动的上升子序列的头与尾（要满足上升子序列的条件，故 $y < x,p_y<p_x$），$dp_y$ 中已经把 $[1,y]$ 中的数排好序，再按照原来的方案进行操作就需要将值在 $[y+1,x-1]$ 区间内的数字“任意移动”，同时最优方案也可能只有 $x$ 一个数没有移动，所以也要和最初的移动方案（小于 $x$ 的全“向左移”）取最小值。

转移的后半部分是二维偏序，用线段树可以优化，具体来说就是因为 $y$ 是定值，把 $dp_y-\sum_{i=1}^{y} A_i$ 存入数据结构中，计算时再加上 $ \sum_{i=1}^{x-1} A_i$ 即可，~~前缀和优化应该是大家的被动技能，就不说了~~。

$dp$ 初值全为正无穷，答案为 $\min (dp_x+\sum_{i=x+1}^{n} C_i)$。（因为 $dp$ 状态中没有将后半部分排序）

时间复杂度 $O(n \log n)$。


```
using namespace std;
const int N=2e5+5;
const int inf=0x3f3f3f3f3f3f3f3f;
int n,p[N],suma[N],sumb[N],sumc[N],dp[N],ans=inf;
int t[N*3],P=1;
void update(int pos,int v){
    int x=pos+P;
    t[x]=v;
    for(x>>=1;x;x>>=1) t[x]=min(t[ls(x)],t[rs(x)]);
}
int query(int l,int r){
    int res=inf;
    l+=P-1,r+=P+1;
    while(l^1^r){
        if(~l&1) res=min(res,t[l^1]);
        if(r&1) res=min(res,t[r^1]);
        l>>=1,r>>=1;
    }
    return res;
}
void xpigeon(){
    rd(n);
    memset(t,0x3f,sizeof(t));
    while(P<=n+1) P<<=1;
    for(int i=1,x;i<=n;i++){
        rd(x);
        p[x]=i;
    }
    for(int i=1,a,b,c;i<=n;i++){
        rd(a,b,c);
        suma[i]=suma[i-1]+a;
        sumb[i]=sumb[i-1]+min(a,b);
        sumc[i]=sumc[i-1]+min(a,c);
    }
    for(int i=1;i<=n;i++){
        dp[i]=min(sumb[i-1],query(1,p[i])+suma[i-1]);
        ans=min(ans,dp[i]+sumc[n]-sumc[i]);
        update(p[i],dp[i]-suma[i]);
    }
    cout<<ans<<'\n';
}
signed main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL);
    cout.tie(NULL);
    xpigeon();
    return 0;
}

```

---

### 题解 5：题解：AT_abc201_f [ABC201F] Insertion Sort

- 作者：_Wild_pointer_（UID 1073741）
- 发布时间：2026-05-15 20:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2kco2tlf

[![](https://cdn.luogu.com.cn/upload/image_hosting/1c61xtkg.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/uieq9sy7.png)](https://www.luogu.com.cn/problem/AT_abc201_f)  
~~你发现图可以点了吗？~~

可以看出，这道好题，我跟老师认（各）真（种）探（下）讨（饭）了一个半小时才 AC，我有必要好好讲讲。

**重要声明：本文中“编号”指 $p$ 的元素，“索引”指 $p$ 的下标。即 $p_{\text{索引}}=\text{编号}$。**

~~不那么重要的~~声明：原题里面的大写字母现在换成小写字母。

---
为了方便，我们先设 $q$ 是 $p$ 的逆排列，即 $p_{q_{i}}=i$。

然后呢，我们非常显然的，先让 $b_i$ 和 $c_i$ 对 $a_i$ 取 $\min$，因为如果往左或者往右代价比任意移动还高，那么就可以用任意移动替代。

然后我们设 $f_i$ 为**编号意义上的**前 $i$ 个元素只用向左移和任意移动归位的最小代价，则：
$$ f_i =\min(\sum\limits_{j=1}^{i}b_j,\min\limits_{q_j<q_i}(f_j+\sum\limits_{k=j+1}^{i}a_k))$$
这里解释一下：
- 显然，我们可以让前 $i$ 个从大到小进行“往左移”操作，这样就归位了。
- 另外，我们可以选择一个 $i$ 之前（**索引**意义上）的元素 $j$，然后先让前 $j$ 个元素（**编号**意义上）归位，再让中间的这些元素用任意移。

很多其他题解里面还加了一个 $j<i$ 的限制，我没有加，因为如果 $j>i$ 的话，那么 $f_j$ 会是个极大值，更新不了。

答案就是 $\min\limits_{i=1}^{n} (f_i+\sum\limits_{j=i+1}^{n}c_i)$。

然后这个式子我们直接照着推是 $O(n^3)$ 的，炸的死死的，所以必须优化。

首先我们把 $\sum\limits_{k=j+1}^{i}a_k$、$\sum\limits_{j=1}^{i}b_j$ 还有 $\sum\limits_{j=i+1}^{n}c_i$ 用前缀和淦掉，设 $sa_i=\sum\limits^{i}_{j=1}a_j$、$sb_i=\sum\limits^{i}_{j=1}b_j$、$sc_i=\sum\limits^{i}_{j=1}c_j$，则：
$$ f_i =\min(sb_i,\min\limits_{q_j<q_i}(f_j+sa_i-sa_j))$$
进一步的，我们有：
$$ f_i =\min(sb_i,sa_i+\min\limits_{q_j<q_i}(f_j-sa_j))$$
答案为 $\min\limits_{i=1}^{n} (f_i+sc_n-sc_i)$。

注意到 $\min\limits_{q_j<q_i}(f_j-sa_j)$ 可以用树状数组维护，至此本题做完了，时间复杂度 $O(n\log n)$。

最后一个解疑：有的童鞋要问了，UPUP，树状数组不是不能维护最小值吗？对的，一般情况下不可以，但是这道题我们求的是一个前缀（**索引**意义上），把下标变换一下就可以了。

上代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
using lli=long long;
const int N=200005;
int n;
int p[N],q[N];
lli a[N],b[N],c[N],f[N];
lli sa[N],sb[N],sc[N];
inline int lowbit(int x){
	return x&(-x);
}
lli tr[N];
void add(int x,lli v){
	if(x<1)return;
	while(x<=n){
		tr[x]=min(tr[x],v);
		x+=lowbit(x);
	}
}
lli query(int x){
	if(x<1)return 0;
	lli ans=0x3f3f3f3f3f3f3f3f;
	while(x){
		ans=min(ans,tr[x]);
		x-=lowbit(x);
	}
	return ans;
}
int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>p[i];
        q[p[i]]=i;
    }
    for(int i=1;i<=n;i++){
        cin>>a[i]>>b[i]>>c[i];
        b[i]=min(b[i],a[i]);
        c[i]=min(c[i],a[i]);
        sa[i]=sa[i-1]+a[i];
        sb[i]=sb[i-1]+b[i];
        sc[i]=sc[i-1]+c[i];
    }
    long long ans=sc[n];
    memset(f,0x3f,sizeof(f));
    memset(tr,0x3f,sizeof(tr));
    f[1]=0;
    add(q[1],f[1]-sa[1]);
    ans=min(ans,f[1]+sc[n]-sc[1]);
    for(int i=2;i<=n;i++){
        f[i]=sb[i-1];
        lli t=query(q[i]-1);
        f[i]=min(f[i],sa[i-1]+t);
        add(q[i],f[i]-sa[i]);
        ans=min(ans,f[i]+sc[n]-sc[i]);
    }
    cout<<ans;
    return 0;
}
```
完结撒花。

---

### 题解 6：AT_abc201_f [ABC201F] Insertion Sort 题解

- 作者：Super_Cube（UID 481893）
- 发布时间：2024-10-05 15:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oowbxplj

# Solution

令 $a_{p_i}=i$，那么 $a_i$ 表示 $i$ 号位最终站的人应该为 $a_i$。

使 $B_i\gets\min(B_i,A_i),C_i\gets\min(C_i,A_i)$。

观察到有一些点是不必移动的，所以设 $dp_i$ 表示编号在 $1\sim i$ 且 $a_i$ 不动时排好序的代价。转移为：$dp_i=\displaystyle\min\left(\sum_{j<i}B_j,\sum_{j<i,a_j<a_i}\left(dp_j+\sum_{j<k<i}A_k\right)\right)$。最后答案为 $\displaystyle\min\left(dp_i+\sum_{j>i}C_j\right)$。

对 $A,B$ 做前缀和，转移就可以拆成一个只与 $j$ 有关的部分和只与 $i$ 有关的部分，把 $a$ 当作下标放入权值树状数组中维护前缀最小值就可以了。对 $C$ 做后缀和，统计答案也是容易的。

# Code

```cpp
#include<bits/stdc++.h>
typedef long long ll;
inline int lowbit(int x){
	return x&-x;
}
ll bit[200005];
int n;
inline void upd(int x,ll y){
	for(;x<=n;x+=lowbit(x))bit[x]=std::min(bit[x],y);
}
inline ll ask(int x){
	ll res=4e18;
	for(;x;x^=lowbit(x))res=std::min(res,bit[x]);
	return res;
}
ll dp[200005];
int a[200005],b[200005],c[200005];
int p[200005];
ll ans;
int main(){
	scanf("%d",&n);
	for(int i=1,x;i<=n;++i)
		scanf("%d",&x),p[x]=i;
	for(int i=1;i<=n;++i)
		scanf("%d%d%d",&a[i],&b[i],&c[i]),
		b[i]=std::min(b[i],a[i]),c[i]=std::min(c[i],a[i]);
	memset(bit+1,63,n<<3);
	for(int i=1;i<=n;++i){
		static ll S=0,s=0;
		dp[i]=std::min(S,ask(p[i])+s);
		S+=b[i];s+=a[i];
		upd(p[i],dp[i]-s);
	}
	ans=4e18;
	for(int i=n;i;--i){
		static ll S=0;
		ans=std::min(ans,dp[i]+S);
		S+=c[i];
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 7：[ABC201F] Insertion Sort 题解

- 作者：Reunite（UID 377760）
- 发布时间：2024-03-20 09:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uxwowdia

挺好的典题。

## 一
---

首先，每个人显然只会移动一次，否则可以通过调整证明不优。但还是不好做，联想到序列上操作的题常见的套路：一定有一些值不变/存在新序列中。稍加思考发现是对的，最终情况一定是移动部分点之后，剩下的恰好不再需要移动。有这两个性质就可以 dp 了。

假设我们钦定编号为 $x_1,x_2 \cdots x_k$ 为不动点，$q_i$ 为原排列的逆，则一定有 $\forall i<j,q_{x_i}<q_{x_j}$，因为这些点不能移动，必须保证相对升序。剩下的点必须移动，对于 $i<x_1$ 的 $i$，可以从大到小的选择 $\min(A_i,B_i)$ 进行移动，$i>x_k$ 的同理，其余的只能通过也必须通过 $A_i$ 移动，因此有：

$$f_i=\min(\sum_{j=1}^{i-1}\min(A_j,B_j),\min_{j<i \wedge q_j<q_i}(f_j+\sum_{k=j+1}^{i-1} A_k))$$

预处理前缀和，有：

$$f_i=\min(S_{i-1},\min_{j<i \wedge q_j<q_i}(f_j-s_j)+s_{i-1})$$

左边的好做，右边的话，把括号内的看成一个整体，注意到我们不断在查一段前缀的 $\min$，只需要一个树状数组维护前缀 $\min$ 即可。

最后算答案还要枚举最后一个钦定的点，然后加上一段 $\min(A_i,C_i)$ 的后缀和。

---
## 二
---

时间复杂度 $O(n\log_2n)$，空间线性。

```cpp
#include <cstdio>
#include <cstring>
#include <algorithm>
#define int long long
using namespace std;

int n;
int p[200005];
int q[200005];
int A[200005];
int B[200005];
int C[200005];
int s[200005];
int S[200005];
int f[200005];
int t[200005];

inline void in(int &n){
	n=0;
	char c=getchar();
	while(c<'0' || c>'9') c=getchar();
	while(c>='0'&&c<='9') n=n*10+c-'0',c=getchar();
	return ;
}

inline void add(int x,int k){while(x<=n) t[x]=min(t[x],k),x+=x&-x;return ;}
inline int ask(int x){int s=1e18;while(x) s=min(s,t[x]),x^=x&-x;return s;}

signed main(){
	in(n);
	for(int i=1;i<=n;i++) in(p[i]),q[p[i]]=i;
	for(int i=1;i<=n;i++){
		in(A[i]),in(B[i]),in(C[i]);
		s[i]=s[i-1]+A[i];
		S[i]=S[i-1]+min(A[i],B[i]);
	}
	memset(t,0x3f,sizeof(t));
	for(int i=1;i<=n;i++){
		f[i]=min(S[i-1],ask(q[i])+s[i-1]);
		add(q[i],f[i]-s[i]);
	}
	int ans=1e18;
	for(int i=n;i>=1;i--) S[i]=S[i+1]+min(A[i],C[i]);
	for(int i=1;i<=n;i++) ans=min(ans,f[i]+S[i+1]);
	printf("%lld\n",ans);

	return 0;
}
```

---

### 题解 8：AT_abc201_f

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-11-26 08:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uvuf25yv

果然我还是做不来这种题。

首先，每个数只会被操作最多一次，或者不被操作。那么假设不被操作的人为 $x_1<x_2<\cdots<x_k$，显然被操作的人会这么移动：

- 如果 $x_1<i,p_i<p_{x_1}$，消耗 $\min(A_i,B_i)$ 的代价移动到左端点。
- 如果 $i<x_k,p_i>p_{x_k}$，消耗 $\min(A_i,C_i)$ 的代价移动到右端点。
- 否则，消耗 $A_i$ 的代价移动到它应该的位置。

沿用 AT_agc032_d 的状态，设计 $f_i$ 表示把编号为 $i$ 作为不被操作的人，对于前 $i$ 个已经操作完毕的最小值。转移类似：

$$
f_{p_i'}=\min\{\sum_{j<i}\min(A_j,B_j),\min_{j<i,p_j'<p_i'}(f_{p_j'}+\sum_{j<k<i}a_k)\}
$$

其中 $p'$ 为 $p$ 的逆排列。答案：

$$
\min\{f_i+\sum_{i<j}\min(A_j,C_j)\}
$$

可以用前缀和优化 $\sum_{j<k<i} a_k$，写成 $\sum_{k\le i-1}a_k-\sum_{k\le j}a_k$ 的形式，然后是裸的树状数组优化。时间复杂度 $O(n\log n)$。

:::success[AC code]
```cpp
#include <bits/stdc++.h>
#define ti chrono::system_clock::now().time_since_epoch().count()
#define rep(a,l,r) for(int a=l;a<=r;a++)
#define req(a,r,l) for(int a=r;a>=l;a--)
#define ll long long
#define ull unsigned long long
#define pf(x) push_front(x)
#define pb(x) push_back(x)
#define mkp(x,y) make_pair(x,y)
#define PII pair<int,int>
#define PLL pair<ll,ll>
#define fir first
#define sec second
using namespace std;
const ll INF = 1e18;
mt19937 gen(ti);
uniform_int_distribution<> rnd(1, 1e9);
namespace FastIO {
	template<typename T>inline void read(T &x) {
		x=0;int f=1;char c=getchar();
		for(;!isdigit(c);c=getchar()) if(c=='-')f=-1;
		for(;isdigit(c);c=getchar()) x=(x<<1)+(x<<3)+(c^48);x*=f;
	}
	inline void read(char &c) {
		c=getchar();
		while(isspace(c)) c=getchar();
	}
	inline void read(std::string &s) {
		s.clear();char c=getchar();
		for(;isspace(c);c=getchar());
		for(;!isspace(c)&&c!=EOF;c=getchar()) s+=c;
	}
	template<typename T,typename...Args>
	void read(T &x,Args&...args) {
		read(x);read(args...);
	}
	template<typename T>void print(T x) {
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
	inline void print(char c) {
		putchar(c);
	}
	inline void print(std::string s) {
		rep(i,0,(int)s.size())putchar(s[i]);
	}
	inline void print(const char*s) {
		while(*s)putchar(*s++);
	}
	template<typename T,typename...Args>
	void print(const T &x,const Args&...args) {
		print(x);print(args...);
	}
}
using namespace FastIO;
const int N = 2e5 + 8;
int n;
int p[N], q[N];
int a[N], b[N], c[N];
ll s[N];
ll f[N];
struct BIT {
#define lowbit(x) (x & -x)
	ll c[N];
	BIT() { memset(c, 0x3f3f, sizeof(c)); }
	void upd(int pos, ll v) {
		while(pos <= n) {
			c[pos] = min(c[pos], v);
			pos += lowbit(pos);
		}
	}
	ll qry(int pos) {
		ll res = INF;
		while(pos) {
			res = min(res, c[pos]);
			pos -= lowbit(pos);
		}
		return res;
	}
}fenwick;

int main()
{
	read(n);
	rep(i, 1, n) read(p[i]), q[p[i]] = i;
	rep(i, 1, n) {
		read(a[i]), read(b[i]), read(c[i]);
		s[i] = s[i - 1] + a[i]; 
		b[i] = min(a[i], b[i]); c[i] = min(a[i], c[i]);
	}
	ll ans = INF, sb = 0;
	rep(i, 1, n) {
		f[q[i]] = min(sb, fenwick.qry(q[i] - 1) + s[i - 1]);
		fenwick.upd(q[i], f[q[i]] - s[i]);
		sb += b[i];
	}
	ll sc = 0;
	req(i, n, 1) ans = min(ans, f[q[i]] + sc), sc += c[i];
	print(ans);
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc201_f [ABC201F] Insertion Sort

- 作者：KinoHimari（UID 1280959）
- 发布时间：2026-03-15 13:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i9gi8dee

# [AT_abc201_f ABC201F Insertion Sort - 洛谷](https://www.luogu.com.cn/problem/AT_abc201_f)

## Statement

给出一个 $1\sim n$ 的排列 $p$，对于一个值为 $i$ 的元素，可以花费 $a_i$ 将其移动到任意位置，$b_i$ 移到最前，$c_i$ 移到最后。求将排列变得有序的最小代价。

$1\le n \le 2\times 10^5, 1 \le a_i, b_i, c_i \le 10^9$.

## Analysis

一个比较直观的想法是让一些可能产生的花费较大的元素保持不动，让其它元素依次归位。

显然这些保持不动的元素之间必须满足单调上升关系。那么需要在 $p$ 中求解**最大权上升子序列**。

记这个子序列中最左侧元素为 $l$，最右侧为 $r$。值 $< l$ 的元素需要移动到子序列的前面，花费是 $\min(a, b)$.

类似地，$> r$ 的元素需要花费 $\min(a, c)$ 移到子序列的后面。值在 $[l, r]$ 中需要移动的元素代价为 $a$。

于是思考如何实现。类比 LIS，设 $f[i]$ 表示 $p$ 中以 $i$ 结尾的子序列的最小代价。转移有两种可能的情况：

* $i$ 是子序列的 $l$。此时 $f[i] = \sum\limits_{p_j < p_i} \min(a_j, b_j)$.
* $i$ 不是子序列的 $l$。此时 $f[i] = \min\limits_{j < i \land p_j < p_i} \{f[j] + \sum\limits_{k = j + 1}^{i - 1} a_i\}$.

最后 $f[i]$ 为以上两种情况的 $\min$. 每计算完一个 $f[i]$，就以 $i$ 为子序列的 $r$，统计更新答案。

前缀和优化，记 $s$ 为关于 $a$ 的前缀和，$sf$ 关于 $\min(a, b)$，$sb$ 关于 $\min(a, c)$.

那么 $f[i] = \min(sf_{p_i - 1}, \min\limits_j\{f[j] + s_{p_i - 1} - s_{p_j}\})$.

显然这条式子可以用权值 BIT 优化，在 BIT 中 $p_j$ 位置记录 $f[j] - s_{p_j}$，查询前缀 $\min$ 即可。~~当然你也可以写 sgt.~~

最后答案为 $\min\limits_{1 \le i \le n} \{f[i] + sb_n - sb_{p_i}\}$.

## Std

~~思路应该还是很清晰的，代码十分简短。~~

```cpp
#include<bits/stdc++.h>
#define ll long long
#define QWQ puts("qwq")
#define endl putchar('\n')
#define DEBUG(xxx) fprintf(stderr, "%s = %lld\n", #xxx, xxx)
#define st first
#define nd second
#define pii pair<int, int>
#define pushb push_back
#define emb emplace_back
#define mkpair make_pair
#define Clear(xxx) memset(xxx, 0, sizeof(xxx))
#define Init(xxx) memset(xxx, -1, sizeof(xxx))
#define Enmax(xxx) memset(xxx, 0x3f, sizeof(xxx))
#define Enmin(xxx) memset(xxx, -0x3f, sizeof(xxx))
using namespace std;
ll read(){
	ll x = 0, f = 1;
	char ch = getchar();
	for(ch; ch < '0' || ch > '9'; ch = getchar()) if(ch == '-') f = -1;
	for(ch; ch >= '0' && ch <= '9'; ch = getchar()) x = x * 10 + ch - '0';
	return x * f;
}
void write(ll x){
	if(x < 0) putchar('-'), x = -x;
	if(x >= 10) write(x / 10);
	putchar('0' + x % 10);
}
constexpr int inf = 1e9, N = 2e5 + 5;
constexpr ll INF = 1e18;
int n, p[N], a[N], b[N], c[N];
ll s[N], sf[N], sb[N], ans = INF;
int lowbit(int x){
	return x & (-x);
}
struct BIT{
	ll c[N];
	BIT(){
		Enmax(c);
	}
	void add(int x, ll k){
		for(int i = x; i <= n; i += lowbit(i)) c[i] = min(c[i], k);
	}
	ll ask(int x){
		ll res = INF;
		for(int i = x; i; i -= lowbit(i)) res = min(res, c[i]);
		return res;
	}
};
int main(){
	n = read();
	for(int i = 1; i <= n; i++) p[i] = read();
	for(int i = 1; i <= n; i++){
		a[i] = read(), b[i] = read(), c[i] = read();
		s[i] = s[i - 1] + a[i];
		sf[i] = sf[i - 1] + min(a[i], b[i]);
		sb[i] = sb[i - 1] + min(a[i], c[i]);
	}
	BIT bit;
	for(int i = 1; i <= n; i++){
		ll x = bit.ask(p[i] - 1);
		ll f = min(sf[p[i] - 1], x + s[p[i] - 1]);
		bit.add(p[i], f - s[p[i]]);
		ans = min(ans, f + sb[n] - sb[p[i]]);
	}
	write(ans);
	return 0;
}
```

---

### 题解 10：AT_abc201_f [ABC201F] Insertion Sort

- 作者：Kenopsia（UID 945788）
- 发布时间：2025-11-16 14:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5l1tqpc8

## Problem
[https://www.luogu.com.cn/problem/AT_abc201_f](https://www.luogu.com.cn/problem/AT_abc201_f)
## Analysis
题意提醒：操作是对于编号为 $i$ 的人操作 $a_i,b_i,c_i$。

于是我们不妨将编号与下标对调，问题不变。

由于移动的人不好确定，并且发现一定存在不动的人，于是我们通过不动的人对其他人进行考虑。（确定参考系）

让 $b_i,c_i$ 提前与 $a_i$ 取 min。

设 $s_1,s_2,...,s_k$ 为不动且满足递增性的人的集合。对于其他人：

- $x<s_1$，需要 $b_x$ 的花费。
- $s_i<p_i<s_{i+1}$，需要 $a_x$ 的花费，不能直接移动头尾，会越过不动的人。
- $x>s_k$，需要 $c_x$ 的花费。

此时我们转化为一个划分线段的问题，利用 dp 求解。
### 状态设计
设 $dp[i]$ 为 $i$ 作为最后一个不动人的前缀花费，答案即为 
$$\min_{i=1}^{n}\{dp[i]+\sum_{j=i+1}^{n}{c_j}\}$$
### 状态转移
枚举上一个不动人的位置 $j$ 或令 $i$ 就是第一个不动人，有
$$dp[i]=\min(\sum_{k=1}^{i-1}b_k,\min_{j=1\wedge p_j<i}^{i-1}\{dp[j]+\sum_{k=j+1}^{i-1}a_k\})$$

用树状数组优化即可。
## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+10;
const ll INF=0x3f3f3f3f3f3f3f3f;
int n;
int p[N];
int a[N],b[N],c[N];
ll sa[N],sb[N],sc[N];
ll dp[N];
ll tr[N];
int lowbit(int x){
    return x&-x;
}
void add(int x,ll w){
    for(int i=x;i<=n;i+=lowbit(i)) tr[i]=min(tr[i],w);
}   
ll query(int x){
    ll ans=INF;
    for(int i=x;i;i-=lowbit(i)) ans=min(ans,tr[i]);
    return ans;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n;
    memset(tr,0x3f,sizeof tr);
    for(int i=1;i<=n;i++){
        int x;
        cin>>x;
        p[x]=i;
    }
    for(int i=1;i<=n;i++){
        cin>>a[i]>>b[i]>>c[i];
        sa[i]=sa[i-1]+a[i];
        sb[i]=sb[i-1]+min(a[i],b[i]);
        sc[i]=sc[i-1]+min(a[i],c[i]);
    }
    ll ans=INF;
    for(int i=1;i<=n;i++){
        dp[i]=min(sb[i-1],query(p[i])+sa[i-1]);
        add(p[i],dp[i]-sa[i]);
        ans=min(ans,dp[i]+sc[n]-sc[i]);
    }
    cout<<ans<<'\n';
    return 0;
}
```

---

### 题解 11：题解：AT_abc201_f [ABC201F] Insertion Sort

- 作者：EntranceToTheChord（UID 540363）
- 发布时间：2024-11-20 11:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bcacop8l

显然可以把 $B_i,C_i$ 分别与 $A_i$ 取 $\min$。

不难发现，最优方案一定会有一些点不曾移动，考虑记录 $dp_i$ 表示不动编号 $i$ 的节点将 $[1,i]$ 区间内的编号排序的最小代价。

显然，一种方案将 $[1,i)$ 区间内的编号按从大到小的顺序放在最前面。另一种方案则是选择一个 $t\in[1,i)$ 且 $p_t<p_i$ 的转移点 $t$，但转移时 $(t,i)$ 范围内的编号仍然需要排序，这只能用任意插入位置的方式来做。由此得到转移方程：

$$dp_i=\min(\sum_{j=1}^{i-1}B_j,\min_{t\in[1,i),p_t<p_i}(dp_t+\sum_{j=t+1}^{i-1}A_j))$$

其中，$A,B$ 的区间和显然可以前缀和优化，而选择转移点 $t$ 的部分是二维偏序问题，可以权值树状数组维护。

因为将一个编号放在最后面的操作并没有使用，所以答案取 $dp_n$ 是不合理的。考虑加上这个操作，不难发现答案即为：

$$\min_{i=1}^n(dp_i+\sum_{j=i+1}^nC_i)$$

同样，$C$ 的区间和使用前缀和优化。

[code](/paste/o2e97nef)。

---

### 题解 12：题解：AT_abc201_f [ABC201F] Insertion Sort

- 作者：_32_qwq（UID 556362）
- 发布时间：2024-09-23 20:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1uzoffl2

首先显然可以令 $b_i\gets\min\{a_i,b_i\},c_i\gets\min\{a_i,c_i\}$。

注意到实际上我们关心的是每个编号的位置，所以我们可以得到排列 $q$，满足 $q_{p_i}=i$。

然后你定义 $f_i$ 为钦定编号为 $i$ 的点不动的答案，枚举上一个编号不动的点 $j$ 转移即可，$(i,j)$ 的点都是移动到中间的，所以求 $a$ 的和。

然后还有就是 $i$ 是第一个的情况，这个时候 $[1,i)$ 都会移动到最前面，所以就是 $[1,i)$ 的 $b$ 的和。

求解答案的时候，找到最后一个不动的点 $i$，然后面的点移动到最后面，加上 $(i,n]$ 的 $c$ 的和。

单点赋值区间 `min`，用树状数组优化即可。

---

