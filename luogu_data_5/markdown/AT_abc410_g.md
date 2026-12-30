# AT_abc410_g [ABC410G] Longest Chord Chain

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 线段树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc410_g

## 题目描述

在一个圆上排列着 $2N$ 个点，从点 $1$ 到点 $2N$ 顺时针排列。

给你 $N$ 条弦，第 $i$ 条弦连同点 $A_i,B_i$。保证 $A_1,A_2,\cdots,A_N,B_1,B_2,\cdots,B_N$ 中没有相同的点。

你要执行如下操作：
- 选择一个弦的集合保留，删除不在此集合中的所有弦，集合需要满足其中的任意两条弦不存在交点。
- 没有额外限制地在圆上添加一条弦。

求上面两个操作被依次执行后，剩余的所有弦之间最多有多少个交点。

## 输入格式

第一行一个整数 $N(1\le N\le 2\times 10^5)$。\
接下来 $N$ 行，每行两个整数 $A_i,B_i$。

## 输出格式

一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
3
1 5
6 3
4 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4
1 8
2 7
3 6
4 5
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
3
1 2
3 4
5 6
```

### 样例输出 #3

```text
2
```

## 提示

**样例 1 解释**

如图，初始时，圆上有 $3$ 条弦。\
操作时我们选择删除弦 $(3,6)$ 并加上一条弦，弦之间的交点数为 $2$。

![](https://img.atcoder.jp/abc410/be5d090022ebeba5ad0aeea63ef1c38b.png)

操作后的交点数不可能达到 $3$ 或更多，故答案为 $2$。

并不要求新加的弦的端点在已有的 $2N$ 个点之中。

By @[chenxi2009](/user/1020063)

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：ljy05（UID 629740）
- 发布时间：2025-06-14 21:41
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/6e73esyr

题意：给定圆上的 $N$ 根弦，第 $i$ 根弦连接着圆上第 $A_i$ 和 $B_i$ 个点，保留一些互不相交的弦，并任意加入一条新的弦，求最后交点个数的最大值

如果把圆展平为线段，答案一定长这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/107bamwh.png)

（蓝色，绿色为保留的线段，红色为新增的线段）

考虑 dp 出图中绿色和蓝色的嵌套层数。设 $dp_i$ 为第 $i$ 条线段的最大层数，则 $dp_i=\max\limits_{A_i<A_j<B_j<B_i}dp_j+1$。考虑将询问按照 $B$ 升序排序，则 $dp_i=\max\limits_{j<i,A_i<A_j} dp_j+1$。用一个树状数组记录每一个 $A$ 能取到的最大 $dp$ 值。

现在要把计算出的绿色和蓝色拼在一起。因为蓝色和绿色不能相交，所以 $ans=\max\limits_{j<i,B_j<A_i}dp_j+dp_i$（询问仍然按 $B$ 升序排序）。枚举 $i$，递推 $\max\limits_{1\sim i}dp_i$，然后二分最后一个满足 $B_j<A_i$ 的 $j$，直接更新答案即可。

时间复杂度 $O(n\log n)$

AC 记录： https://atcoder.jp/contests/abc410/submissions/66756097

---

### 题解 2：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：Union_Find（UID 958944）
- 发布时间：2025-06-15 08:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wmcikjr2

# 题意

给定圆上 $n$ 条弦，你可以从中选择任意多条互不相交的弦，然后选择一条直线，求这条直线经过的弦的个数的最大值。

$1 \le n \le 2\times10^5$。

# 分析

首先我们不难发现，可以让题目变成**从中选择若干条互不相交，且可以被一条直线穿过的弦，求弦的数量的最大值**。

但是问题是在圆上的，我们不好做，考虑破环为链。考虑一个一般情况，我们随便从中间一个位置破开，应该长成下面的样子。

![](https://cdn.luogu.com.cn/upload/image_hosting/ms9f0teo.png)

这实际上就是说我们会划分成两部分，每一部分都要是嵌套的关系。

我们考虑如果只有一部分怎么求？不难发现按照 $l$ 排序之后，求的就是 $r$ 的最长下降子序列。只不过这里的范围收到区间限制，所以要用线段树。~~不知道二分是否可以。~~

但是如果按 $l$ 排序，我们不好处理后半段的位置关系，所以干脆按 $r$ 排序，求 $l$ 的最长下降子序列。

然后我们枚举分界点。这里可以重复利用这颗线段树，因为我们已经按照 $l$ 把所有 dp 值丢进去了，所以可以直接查询 $[r,2n]$ 的最大值。

时间复杂度 $O(n\log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define il inline
#define N 400005
il int rd(){
	int s = 0, w = 1;
	char ch = getchar();
	for (;ch < '0' || ch > '9'; ch = getchar()) if (ch == '-') w = -1;
	for (;ch >= '0' && ch <= '9'; ch = getchar()) s = ((s << 1) + (s << 3) + ch - '0');
	return s * w;
}
int n, f[N], ans;
struct Line{
	int l, r;
	bool operator <(const Line &a) const{return r < a.r;}
}p[N];
int tr[N << 2];
void add(int p, int l, int r, int x, int k){
	if (l == r) return tr[p] = max(tr[p], k), void(0);
	int mid = (l + r) >> 1;
	x <= mid ? add(p << 1, l, mid, x, k) : add(p << 1 | 1, mid + 1, r, x, k);
	tr[p] = max(tr[p << 1], tr[p << 1 | 1]); 
}
int ask(int p, int l, int r, int nl, int nr){
	if (nl <= l && r <= nr) return tr[p];
	int mid = (l + r) >> 1, ans = 0;
	if (nl <= mid) ans = max(ans, ask(p << 1, l, mid, nl, nr));
	if (nr > mid) ans = max(ans, ask(p << 1 | 1, mid + 1, r, nl, nr));
	return ans; 
}
signed main(){
	n = rd();
	for (int i = 1; i <= n; i++){
		p[i] = Line{rd(), rd()};
		if (p[i].l > p[i].r) swap(p[i].l, p[i].r);
	}
	sort (p + 1, p + n + 1);
	for (int i = 1; i <= n; i++) f[i] = ask(1, 1, n + n, p[i].l, p[i].r) + 1, add(1, 1, n + n, p[i].l, f[i]);
	for (int i = 1; i <= n; i++) ans = max(ans, f[i] + ask(1, 1, n + n, p[i].r, n + n));
	printf ("%d\n", ans);
	return 0;
}

```

---

### 题解 3：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：折雾赴海（UID 1690315）
- 发布时间：2025-06-15 13:08
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/t0crlcxv

~~赛后补题，思考了一整个上午后，终于战胜 G。~~

### 做法

观察到：

- 两条弦在圆内相交当且仅当它们的四个端点是交替的。例如，弦 $(a,b)$ 和 $(c,d)$ 相交当且仅当 $a<c<b<d$ 或 $c<a<d<b$。
新弦可以与所有保留弦相交，因此最大交点数等于保留弦的数量 $k$。

我们考虑将圆周上的问题转换成线性的问题，我们将它破坏成链。由于圆周是循环的，我们需要将弦复制并平移 $2N$ 和 $4N$ 的长度，确保所有可能的跨起点相交情况都能被覆盖。

原始弦$(a,b)$会被扩展成：

1. $(a,b)$
1. $(b,a+2N)$
1. $(a+2N,b+2N)$
1. $(b+2N,a+4N)$

为啥要这样扩展？

一共三种情况：

1. **两弦均不跨起点**  
   - 原始 $(a,b)$ 和 $(c,d)$ 已满足 $a < c < b < d$。
   - 这种情况已经被原始弦和平移后的弦覆盖。

2. **一条弦跨起点**  
   - 设 $(a,b)$ 跨起点（即 $a>b$），我们可以用平移后的弦 $(b,a+2N)$ 表示。
   - 另一条弦 $(c,d)$ 可能与它相交：
       - 如果 $c<b$ 且 $d>a$，则 $(b,a+2N)$ 和 $(c,d)$ 会在直线上交替。
      - 这样，原本圆周上的相交被转化为直线上的相交。
3. **两条弦均跨起点**  
   - 两条弦 $(a,b)$ 和 $(c,d)$ 都跨起点，可以用平移后的弦 $(b,a+2N)$ 和 $(d,c+2N)$ 表示。
   - 相它们的相交条件在直线上仍然成立。

然后呢，将所有 $4N$ 条弦按照左端点从小到大排序。这样处理后，我们就能按照顺序处理这些弦，确保每次处理时前面的弦都已经考虑过了。

维护一个数组 $d$，其中 $d_i$ 表示长度为 $i$ 的不相交弦集合的最小右端点。

对于每条弦，用二分查找找到可以接上的最长链，并更新 $d$ 数组。

最大的 $k$ 就是可以保留的最长不相交弦集合的长度。添加一条弦可以与所有 $k$ 条保留弦相交，因此最大交点数为 $k$。

就做完了。

### CODE

```cpp
#include<bits/stdc++.h>
using namespace std;
using pii=pair<int,int>;
const int inf=1e9;
int n,ans,c[800010],d[800010],f[800010];
pii p[800010];
int main()
{
    int i,id;
    scanf("%d",&n);
    for(i=1;i<=n;++i)
    {
        scanf("%d %d",&p[i].first,&p[i].second);
        if(p[i].first>p[i].second)
            swap(p[i].first,p[i].second);
        p[n+i].first=p[i].second,p[n+i].second=p[i].first+n*2;
        p[n*2+i].first=p[i].first+n*2,p[n*2+i].second=p[i].second+n*2;
        p[n*3+i].first=p[i].second+n*2,p[n*3+i].second=p[i].first+n*4;
    }
    sort(p+1,p+n*4+1);
    for(i=1;i<=n*4;++i)
        c[i]=p[i].second;
    for(i=1;i<=n*4;++i)
        d[i]=inf;
    for(i=n*4;i>=1;--i)
    {
        id=lower_bound(d+1,d+n*4+1,c[i])-d;
        f[i]=id;
        d[f[i]]=min(d[f[i]],c[i]);
        ans=max(ans,f[i]);
    }
    printf("%d",ans);
    return 0;
}
```

好题好题。

---

### 题解 4：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：xuanfeng101（UID 1390034）
- 发布时间：2025-06-17 11:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y9viuv39

## 前言
一道伪装的最长上升子序列，~~然后就成为最近最水 G 题~~
## 题解
首先看到环，肌肉记忆是**破环成链**，把我们不熟悉的圆转化为我们熟悉的环，然后再来分析，所以我们将圈从原点断开。题目的第二个条件完全就是烟雾弹，其实本质上就是求第一问操作中**最多**有多少个不相交线段，那么我们可以画图看看合法情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/mv6be4px.png)

不难得出所有区间一定形如左图或右图，先考虑左图，我们发现所有合法的区间都满足 $l_i < l_{i + 1} <  \dots < l_k$ 并且 $r_i > r_{i + 1} > \dots > r_{i + k}$， 因此我们可以将**右端点排序**，满足情况的左端点一定是一个**最长上升子序列**，那么就是很套路的思路了，我们设 $f_i$ 表示**含**以 $i$ 结尾的区间（或者说线段 ）的最大线段数，有
$$
f_i = \max_{l_i < l_j, j < i} f_j + 1
$$
那么这个优化就很明显了，可以用**线段树**来维护之前满足要求的值，只需要支持**单点修改**和**区间查询最大值**即可。

然后我们再来看第二种情况，其实就是第一种情况的延伸，我们可以枚举这个**分界点**枚举 $i$ 表示**小于等于**第 $i$ 个区间的**右端点**的区间中**最大值**与以不小于第 $i$ 个区间为**左端点**的区间中的**最大值**，有
$$
f_i = f_i+ \max_{r_i < l_j}f_j
$$
在第一次基础上再扫一遍，此时只需要查询即可。
## 时间复杂度
$O(n \log n)$
## Code

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 4e5 + 10;
int n, f[N], mx;
struct Q
{
    int l, r;
    bool operator< (const Q &w) const 
    {
        return r < w.r;
    }
}a[N];
struct Node
{
    int l, r, v;
}tr[N * 4];

void build(int u, int l, int r)
{
    tr[u] = {l, r};
    if (l == r) return;
    int mid = l + r >> 1;
    build(u << 1, l, mid), build(u << 1 | 1, mid + 1, r);
}

void pushup(int u)
{
    tr[u].v = max(tr[u << 1].v, tr[u << 1 | 1].v);
}

void modify(int u, int x, int v)
{
    if (tr[u].l == x && tr[u].r == x) tr[u].v = max(tr[u].v, v);
    else 
    {
        int mid = tr[u].l + tr[u].r >> 1;
        if (x <= mid) modify(u << 1, x, v);
        else modify(u << 1 | 1, x, v);
        pushup(u);
    }
}

int query(int u, int l, int r)
{
    if (tr[u].l >= l && tr[u].r <= r) return tr[u].v;
    int mx = 0;
    int mid = tr[u].l + tr[u].r >> 1;
    if (l <= mid) mx = query(u << 1, l, r);
    if (r > mid) mx = max(mx, query(u << 1 | 1, l, r));
    return mx;
}


int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n;
    build(1, 1, 2 * n);
    for (int i = 1; i <= n; i ++ )
    {
        int x, y;
        cin >> x >> y;
        if (x > y) swap(x, y);
        a[i] = {x, y};
    }
    sort(a + 1, a + 1 + n);
    for (int i = 1; i <= n; i ++ )
    {
        int l = a[i].l;
        f[i] = query(1, l, 2 * n) + 1;
        modify(1, l, f[i]);
    }
    for (int i = 1; i <= n; i ++ )
    {
        f[i] += query(1, a[i].r, 2 * n);
        mx = max(f[i], mx);
    }
    cout << mx;
    return 0;
}
```

---

### 题解 5：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：ZHR100102（UID 947153）
- 发布时间：2025-06-16 00:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fv7iop1y

[Blog](https://www.cnblogs.com/zhr0102/p/18930426)

又简单又典的题。

首先**断环为链**，把所有弦放在一根直线上考虑，这是显然的。

那么两条弦相交，当且仅当他们在直线上**不是相互独立或者相互包含的关系**。

接下来考虑转化选择的限制：
- 所有弦不能相交 $\to$ 直线上的关系只能是相互独立或者相互包含。
- 选择一根线穿过选择的弦 $\to$ 一条弦不能同时穿过相互独立的另外两条弦，所以相当于只能穿过**相互包含的**弦。

因此，问题被转化为直线上最多有多少条弦是相互嵌套、包含的关系。

于是设计线性 DP：$dp_i$ 表示以 $i$ 为最外侧右端点的答案。因为所有弦的端点互不相同，所以每个点都只用转移一次。假设前驱端点为 $pre$，那么只要查询**最外层左端点在 $[pre+1,i-1]$ 之间的最大值**就可以转移了。这是个**二维偏序**问题，而又因为我们的 $i$ 是从小到大枚举的，上界限制显然满足，所以直接查询最外层左端点大于 $pre$ 的最大值即可。采用**线段树或树状数组**实现，时间复杂度 $O(n\log n)$。

或者还可以把它转化为 **LIS** 问题：将相互包含的弦按左端点排序，右端点的 LIS 即为答案。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc (p<<1)
#define rc ((p<<1)|1)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
using pi=pair<int,int>;
const int N=800005;
int n,pre[N],dp[N],ans;
struct Node{
    int l,r,v;
};
struct Segtree{
    Node tr[4*N];
    void pushup(int p)
    {
        tr[p].v=max(tr[lc].v,tr[rc].v);
    }
    void build(int p,int ln,int rn)
    {
        tr[p]={ln,rn,0};
        if(ln==rn)return;
        int mid=(ln+rn)>>1;
        build(lc,ln,mid);
        build(rc,mid+1,rn);
        pushup(p);
    }
    void update(int p,int x,int v)
    {
        if(tr[p].l==x&&tr[p].r==x)
        {
            tr[p].v=v;
            return;
        }
        int mid=(tr[p].l+tr[p].r)>>1;
        if(x<=mid)update(lc,x,v);
        else update(rc,x,v);
        pushup(p);
    }
    int query(int p,int ln,int rn)
    {
        if(ln<=tr[p].l&&tr[p].r<=rn)return tr[p].v;
        int mid=(tr[p].l+tr[p].r)>>1;
        if(rn<=mid)return query(lc,ln,rn);
        if(ln>=mid+1)return query(rc,ln,rn);
        return max(query(lc,ln,rn),query(rc,ln,rn));
    }
}tr1;
int main()
{
    //freopen("sample.in","r",stdin);
    //freopen("sample.out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        int a,b;
        cin>>a>>b;
        if(a>b)swap(a,b);
        pre[b]=a;
        pre[b+2*n]=a+2*n;
        pre[a+2*n]=b;
    }
    tr1.build(1,1,4*n);
    for(int i=1;i<=4*n;i++)
    {
        if(pre[i]==0)continue;
        dp[i]=tr1.query(1,pre[i]+1,i)+1;
        tr1.update(1,pre[i],dp[i]);
        ans=max(ans,dp[i]);
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 6：【copied】ok 好题 ABC410G

- 作者：Ivan422（UID 662425）
- 发布时间：2025-06-14 22:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tcdiippv

给你环上 $2n$ 个点，连成 $n$ 条弦。选择一些**不相交**的弦，并把其他弦删掉。然后加上一条弦，问最多有多少个交点。

首先我们考虑把环放到直线上，就会出现 $2$ 组**互相嵌套**的区间。那么我们就可以把原问题转换成：有 $n$ 组区间，选择其中的 $k$ 组，并让它们组成 $2$ 组**互相嵌套**的区间。我们发现只要我们找到了这么一些区间，**一定可以找到能串起全部 $k$ 个所选区间的区间**，即左端点放在左边的嵌套区间，右端点放在右边的嵌套区间。

好的说了半天就是找到两组嵌套区间，并**最大化区间数量**。我们思考如何做这个问题。设 $f_i$ 为 $i$ 号区间内部嵌套多少层，当我们把所有的区间按照右端点排序之后，那么对应左端点要**单调递增**才可以符合一组。我们发现这个东西就是一个非常典的**最长上升子序列**。最后我们还得搞 $2$ 组嵌套区间，我们可以枚举一下端点，维护一下后面的最长子序列长度，就结束了。这里用的是线段树维护最大值，区间查询单点修改就结束了，还是相当简单的。

[代码](https://atcoder.jp/contests/abc410/submissions/66805980)。

---

### 题解 7：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：HeartlessWind（UID 461174）
- 发布时间：2025-06-15 11:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/41s3bb21

# [AT_abc410_g [ABC410G] Longest Chord Chain](https://www.luogu.com.cn/problem/AT_abc410_g)

## 题目描述

在一个圆上有均匀分布的 $2n$ 个点，另有 $n$ 条弦，第 $i$ 条弦连接了 $a_i, b_i$ 两个点，保证所有点出现且仅出现一次。你可以选取一些互相没有交点的弦，删去其它弦后再任意加入一条弦，求这些弦最多有几个交点。

## 解法说明

先考虑选取的弦的性质。

仿照[某些弦图题目](https://www.luogu.com.cn/problem/P3209)的处理方式，先将圆在第 $2n$ 个点处断开，则两条弦 $[l_1, r_1], [l_2, r_2](l_1 \leq l_2)$ 相交当且仅当 $l_1 \leq l_2 \leq r_1 \leq r_2$，也就是他们代表的区间相交且不成包含关系。这说明选出的弦应当是若干个不交的区间，以及它们的子区间。

再考虑加入的新弦，剔除不对答案产生贡献的弦。

可以发现，若选取出的区间 $[l_0, r_0]$ 有两个不交的子区间 $[l_1, r_1], [l_2, r_2](l_1 \leq l_2)$，则这个选法一定不优。这是因为，若这三个区间都有贡献，则需新弦代表的区间 $[p, q]$ 满足 $[l_0, r_0] \not\subset [p, q] \land [p, q] \cap [l_i, r_i] \neq \varnothing \land [p, q] \not\subset [l_i, r_i](0 \leq i \leq 2)$，显然这不可能做到。  
因此，选出的弦必然表现为若干组区间嵌套。运用同样的方法，容易发现不被包含的区间最多只有两个。反映到原本的圆中，这意味着选出的弦的两个端点，其中一组是顺时针，另一组相反。  

我们断环为链，将区间 $[a, b]$ 变为 $\{[a, b], [b, a+2n]\}$，鉴于这两个区间相交且不成包含关系，原区间在答案中是不会被计入多次的。这时答案就可以被表示为一组区间嵌套。将所有区间按左端点升序，若左端点相同则右端点降序的顺序排序，对右端点求最长不升子序列即可。  

时间复杂度 $\Theta(n \log n)$，可以通过本题。

## [代码实现](https://atcoder.jp/contests/abc410/submissions/66794892)

注意以下代码为实现方便，所有右端点都取反。

```cpp
#include <algorithm>
#include <cstdio>
#include <utility>
#include <vector>

int n;
std::vector<std::pair<int, int>> vec;
std::vector<int> lis;

int main() {
  scanf("%d", &n);
  for (int i = 1; i <= n; ++i) {
    int l, r;
    scanf("%d %d", &l, &r);
    if (l > r) std::swap(l, r);
    vec.emplace_back(l, -r);
    vec.emplace_back(r, -l - n * 2);
  }
  std::sort(vec.begin(), vec.end());
  for (auto&& ve : vec) {
    auto& v = ve.second;
    auto it = std::lower_bound(lis.begin(), lis.end(), v);
    if (it == lis.end())
      lis.push_back(v);
    else
      *it = v;
  }
  printf("%zu", lis.size());
}
```

---

### 题解 8：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：CloverTree（UID 1399262）
- 发布时间：2026-08-20 22:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ckpen0oo

### 破圆为线

将圆转化为线，新弦与一条保留弦相交，等价于新弦的两个端点分别落在这条弦分出的两段弧上。

由于圆是一个环，跨环的弧也需在线段上表示，将长度扩大 $2$ 倍。

---

### 弦不相交

**性质：两条不相交弦对应的短弧、长弧之间，只会出现包含或相离，不会出现部分重叠。**

对于两条弧独立的情况，实际上可以转化为一条被另一条包含的情况，因为我们同时表示了两条弧。

---

### 添加一条弦

新弦要同时穿过 $k$ 条保留弦，这些弦必须形成一条嵌套链，也就是在展开后的直线上，左端点递增，右端点递减。

**因此问题转化为直线上最多有多少层嵌套的弧。**

设有 $k$ 层嵌套的弧，第 $i$ 层弧的左端点为 $l_i$ ，右端点为 $r_i$。

则需满足 $l_1<l_2<\cdots<l_k$ 且 $r_k>r_{k-1}>\cdots>r_1$。

保证 $l$ 有序，开一个桶将 $l$ 对应的 $r$ 存起来，从小到大加入 $l$，在加入 $l$ 时加入对应的 $r$。

$r$ 按照加入的顺序求最长递减子序列即可。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=2e5+10;
int n,p[2*N+10];
int d,f[N];

int main()
{
	cin>>n;
	for(int i=1,l,r;i<=n;i++)
	{
		cin>>l>>r;
		if(l>r) swap(l,r);
		p[l]=r,p[r]=l+2*n;
	}
	for(int l=1;l<=2*n;l++)
	{
		int r=p[l];
		int pos=lower_bound(f+1,f+1+d,-r)-f;
		pos>d?f[++d]=-r:f[pos]=-r;
	}
	cout<<d;
	return 0;
}
```

[AC记录](https://atcoder.jp/contests/abc410/submissions/78747619)

---

### 题解 9：题解：[ABC410G] Longest Chord Chain

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-15 17:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uahqcb1p

简单 G，这场 ABC 太套路了。

不管什么解法，看到环肯定先想能不能拆开。

然后发现断环成链后，原先不交的弦现在会变成一个套一个的情况，形式化的说，这组弦左端点从小到大排序后，右端点正好从大到小。

但是多玩几个样例会发现不一定只有一组，可能两组弦分别呈现上述情形。

这是因为断环成链的过程中，可能改变了左右端点编号的大小关系。

这里官解采用的方式是枚举断点，线段树维护，~~看不懂。~~

其实我们只需要把链复制两份，前一条的右端点连后一条的左端点就能避免这种情况（其实就是在一条倍长的链上同时练了两种情况，因为两种情况之间不符合条件所以答案不会统计多。）。

然后就是排序，然后打[单调不增序列的板子](https://oi.wiki/dp/basic/#%E7%AE%97%E6%B3%95%E4%BA%8C)了，不说了。

[代码和评测记录。](https://atcoder.jp/contests/abc410/submissions/66803342)

---

### 题解 10：题解：AT_abc410_g [ABC410G] Longest Chord Chain

- 作者：Eternatis（UID 281499）
- 发布时间：2025-06-15 11:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x0nbhrta

假如我们已经确定了最后选择的弦，考虑在其中一个端点处断环成链，则与选定的弦相交的弦一定**两两成包含关系**。

所以我们直接断环成链并倍长整个序列，同时加入原有的一条弦对应的所有区间，例如 $n=4$ 时，弦 $(2,5)$ 对应的区间为 $[2,5],[5,10],[10,13]$。由于一条弦对应的区间两两相离，所以不会对答案产生影响，现在问题只剩下如何求出两两成包含关系的最大区间数。

注意到这是二维偏序板子，我们将左端点排序后树状数组维护右端点处的答案即可。

code ：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define N    2000010
#define int  long long
#define pii  pair<int,int>
#define st   first
#define ed   second
#define pb   push_back
#define il   inline
#define lowbit(x) ((x)&(-(x)))
il int read(){
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){
		if(ch=='-')f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return x*f;
}
int T=1,n,m,q,k;
pii s[N];
int t[N];
il void upd(int x,int w){
	for( ;x<=k;x+=lowbit(x))
		t[x]=max(t[x],w);	
}
il int que(int x){
	int ans=0;
	for( ;x>=1;x-=lowbit(x))
		ans=max(ans,t[x]);
	return ans;
}
signed main(){
	n=read();m=n<<1;
	for(int i=1;i<=n;i++){
		s[i].st=read(),s[i].ed=read();
		if(s[i].st>s[i].ed)swap(s[i].st,s[i].ed);
	}
	k=m*4;
	for(int o=1;o<=3;o++){
		for(int i=1;i<=n;i++){
			s[o*n+i]=s[(o-1)*n+i];
			swap(s[o*n+i].st,s[o*n+i].ed);
			s[o*n+i].ed+=m;
		}
	}
	sort(s+1,s+1+n*4);
	int ans=0;
	for(int i=1;i<=n*4;i++){
		int w=que(k-s[i].ed+1);
		ans=max(ans,w+1);
		upd(k-s[i].ed+1,w+1);
	}
	printf("%lld",ans);
	return 0;
}




```

---

