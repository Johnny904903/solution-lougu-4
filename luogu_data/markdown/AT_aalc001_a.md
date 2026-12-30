# AT_aalc001_a セグメント木

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_a

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1, A_2, \ldots, A_N)$。

需要处理 $Q$ 个查询。每个查询有以下两种类型之一：

- `1 i x`：将 $A_i$ 改为 $x$。
- `2 l r`：输出 $A_l,A_{l+1},\ldots,A_r$ 中的最小值。

## 输入格式

输入采用如下格式的标准输入：

> $N$ $Q$ $A_1$ $A_2$ $\ldots$ $A_N$ $\mathrm{query}_1$ $\mathrm{query}_2$ $\vdots$ $\mathrm{query}_Q$

每个查询的格式为下列之一：

> $1$ $i$ $x$

> $2$ $l$ $r$

## 输出格式

设有 $q$ 个类型为 $2$ 的查询。输出共 $q$ 行，第 $j$ 行输出第 $j$ 个类型为 $2$ 的查询的答案。

## 样例

### 样例输入 #1

```text
5 5
5 3 7 9 1
2 2 4
1 3 2
2 2 4
1 5 8
2 4 5
```

### 样例输出 #1

```text
3
2
8
```

### 样例输入 #2

```text
3 4
0 1000000000 7
2 1 1
2 2 2
1 1 1000000000
2 1 3
```

### 样例输出 #2

```text
0
1000000000
7
```

## 提示

### 样例解释 1

对于查询 1，输出 $3$，即 $A_2,A_3,A_4$ 的最小值。

查询 2 后，$A$ 变为 $(5,3,2,9,1)$。

对于查询 3，输出 $2$，即 $A_2,A_3,A_4$ 的最小值。

### 约束条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 10^9$
- 对于类型 1 的查询，$1 \leq i \leq N$，$0 \leq x \leq 10^9$
- 对于类型 2 的查询，$1 \leq l \leq r \leq N$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AALC001A 题解&浅谈线段树(1)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-12 22:18
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rweka9iu

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

# 关于线段树

## 引入

考虑一个问题：

> 题目一：一个长度为 $n$ 的数组，求 $[l,r]$ 的区间和。

这个题目很简单，只需要循环一次求出来就可以了，复杂度是 $O(n)$ 的。

那如果这个题目变成：

> 题目二：一个长度为 $n$ 的数组，有 $q$ 次询问，第 $i$ 次询问求 $[l_i,r_i]$ 的区间和。

如果用题目一的方法，复杂度就变成了 $O(n \times q)$ 的了，不能过。

但是我维护一个前缀和就可以 $O(1)$ 求区间和了，复杂度是 $O(n+q)$ 的。

但是这个题目不可能永远是静态的，所以题目变成了：

> 题目三：一个长度为 $n$ 的数组 $a$，有 $q$ 次操作，操作有两种：
>
> 1. 求 $a$ 的 $[l,r]$ 的区间和；
>
> 2. 将 $a_x$ 改为 $y$。

如果还是维护前缀和，时间复杂度就是 $O(n \times q)$ 的了，循环也是，这时候就要用线段树了。

## 线段树的出现

我们可以把一个数组分成多个块，每次把多个块加起来就可以了，而且每个块都要在修改后快速的求出，也就是说一个数只影响几十个数。

如果我们要让一个数只影响几十个数，我们不难想到分治，这样一个数就只在 $\log n$ 个块里了。

至此，我们得到了这样一个结构（假设 $n=8$）：

![](https://cdn.luogu.com.cn/upload/image_hosting/1xkwrwcu.webp)

不难发现这个结构很像一棵二叉树，所以按普通二叉树的存储方式（也就是 $x$ 的左儿子是 $2 \times x$，右儿子是 $2 \times x + 1$）存起来，每个节点维护它所代表的区间的和。

## 线段树的实现

### 线段树的存储

虽然我们得到了结构，但是存储它需要一定空间，可以证明它占的空间不超过 $4 \times n$。

:::info[prof.]
显然这棵树的最大深度是 $\lceil \log n \rceil$（$[1,n]$ 的节点深度是 $0$），所以树最大深度不超过 $\lfloor \log n \rfloor + 1$，它的节点数就不超过 $2^{\lfloor \log n \rfloor + 1 + 1} - 1 = 4 \times 2^{\lfloor \log n \rfloor} - 1$ 个，因为 $2^{\lfloor \log n \rfloor} \le n$，所以 $4 \times 2^{\lfloor \log n \rfloor} - 1 \le 4 \times n - 1 < 4 \times n$，线段树的节点数不超过 $4 \times n$。
:::

### 线段树的建立

显然一个节点可以存 $val,l,r$，但是在遍历树的时候就可以得到 $l,r$，所以只需要存 $val$ 就可以了。

:::info[线段树]
```cpp
ll tr[maxn*4];// 线段树节点，存和
```
:::

然后，我们就要把初始的值放到线段树里，只需要遍历一遍整棵树，在叶子节点中放入值。

虽然把值放入了叶子节点，但是我们还要把叶子的值往上推。

还是用分治的做法，不难发现一个节点的两个儿子区间的并集恰好是这个节点的区间而且两个区间还没有交集，所以两个儿子的区间的区间和之和就是这个区间的区间和，这个操作叫做 `pushup`。

:::info[pushup 实现]
```cpp
void pushup(ll u)
{
    tr[u]=tr[u*2]+tr[u*2+1];
}
```
:::

有了 `pushup` 操作，我们就可以建立线段树了。

:::info[建立线段树]
```cpp
void build(ll u,ll l,ll r)
{
	if(l==r) return tr[u]=a[l],void();
	ll mid=(l+r)/2;
  // 因为是分治，所以左儿子区间是 [l,mid]，右儿子区间是 [mid+1,r]
	build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
```
:::

### 单点修改

因为我们只有一个点要修改，所以只有每次只有一个区间可走，每次判断这个点在哪个区间，然后走那个区间直到走到叶子，修改叶子然后一直往上推就可以了，不难发现这个点往下走走到的区间就是它影响的所有区间。

:::info[单点修改（modify）]
```cpp
void modify(ll u,ll l,ll r,ll pos,ll x)
{
	if(l==r) return tr[u]=x,void();
	ll mid=(l+r)/2;
	if(pos<=mid) modify(u*2,l,mid,pos,x);
	else modify(u*2+1,mid+1,r,pos,x);
	pushup(u);
}
```
:::

### 区间查询

显然一个区间不一定每次只递归下去一个区间，所以不能保证复杂度。但是大胆一点，每次涉及到这个区间的都往下搜，如果 $[l_u,r_u] \in [ql,qr]$（$u$ 是节点编号，$[l_u,r_u]$ 是节点区间，$[ql,qr]$ 是询问区间），那么直接返回 $tr_u$，否则直接走它涉及的区间。

:::info[区间查询（query）]
```cpp
ll query(ll u,ll l,ll r,ll ql,ll qr)
{
	if(ql<=l&&r<=qr) return tr[u];
	ll mid=(l+r)/2,ans=0;
	if(ql<=mid) ans+=query(u*2,l,mid,ql,qr);
	if(qr>mid) ans+=query(u*2+1,mid+1,r,ql,qr);
	return ans;
}
```
:::

如果你够大胆把这个交了上去，你会发现你过了。

其实，`query` 复杂度是 $O(\log n)$ 的。

:::info[prof.]
下文用黑色边框表示线段树节点区间，红色填充代表查询区间。

一个需要递归下去的节点有两种（这里的图片同时代表镜像的图片）：第一种是节点的端点和询问的端点不重合，或第二种是节点的端点和询问的端点只有一个重合。

#### 第一种节点

这里节点的端点和询问的端点不重合。

![](https://cdn.luogu.com.cn/upload/image_hosting/jcau4vpl.webp)

这种节点的儿子也有两种。

##### 第一种

![](https://cdn.luogu.com.cn/upload/image_hosting/pna55s4v.webp)

这样，它的两个儿子都是第二种节点，下面会证明第二个节点只有一个节点递归下去，所以只有两个节点递归了下去。

##### 第二种

![](https://cdn.luogu.com.cn/upload/image_hosting/e4o05hse.webp)

这样只有一个节点递归了下去。

#### 第二种节点

这里节点的端点和询问的端点只有一个重合。

![](https://cdn.luogu.com.cn/upload/image_hosting/fnykrqec.webp)

同样地，这种节点的儿子也有两种。

##### 第一种

![](https://cdn.luogu.com.cn/upload/image_hosting/95odu9vb.webp)

显然有一个区间是不会递归下去的，所以只递归下去了一个区间。

##### 第二种

![](https://cdn.luogu.com.cn/upload/image_hosting/8gsqq3dt.webp)

同理，只会有一个区间递归下去。

综上，一层只会有两个节点被访问，而线段树只有 $\lceil \log n \rceil$ 层，所以只有 $2 \times \lceil \log n \rceil$ 个节点被访问，复杂度是 $O(\log n)$ 的。
:::

# 回到题目

[luogu link](/problem/AT_aalc001_a) 

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_a)

## Solution

看完上文的你或许可以发现，线段树不仅适用于查询区间和，任意有结合律的运算 $\otimes$ 都可以用线段树维护；而且单点修改不仅适用于赋值，任意运算的单点修改都可以用线段树。

所以这题直接用线段树模板就可以了。

## Code

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef char ch;
typedef string str;
typedef double db;
typedef __int128 i128;
const ll inf=9e18,maxn=2e5+1;
const i128 Inf=1e35;
ll n,a[maxn],q,tr[maxn*4];
void pushup(ll u)
{
	tr[u]=min(tr[u*2],tr[u*2+1]);
}
void build(ll u,ll l,ll r)
{
	if(l==r) return tr[u]=a[l],void();
	ll mid=(l+r)/2;
	build(u*2,l,mid),build(u*2+1,mid+1,r);
	pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll x)
{
	if(l==r) return tr[u]=x,void();
	ll mid=(l+r)/2;
	if(pos<=mid) modify(u*2,l,mid,pos,x);
	else modify(u*2+1,mid+1,r,pos,x);
	pushup(u);
}
ll query(ll u,ll l,ll r,ll ql,ll qr)
{
	if(ql<=l&&r<=qr) return tr[u];
	ll mid=(l+r)/2,ans=inf;
	if(ql<=mid) ans=min(ans,query(u*2,l,mid,ql,qr));
	if(qr>mid) ans=min(ans,query(u*2+1,mid+1,r,ql,qr));
	return ans;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
  	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i];
	build(1,1,n);
	while(q--)
	{
		ll op;
		cin>>op;
		if(op==1)
		{
			ll i,x;
			cin>>i>>x,modify(1,1,n,i,x);
		}
		else
		{
			ll l,r;
			cin>>l>>r,cout<<query(1,1,n,l,r)<<"\n";
		}
	}
}
```
:::

---

### 题解 2：题解：AT_aalc001_a セグメント木

- 作者：XsIeEiKcEk（UID 1617786）
- 发布时间：2026-10-13 15:01
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/i1kzzrli

线段树模板，记录该区间的 $\min$ 即可。\
甚至还是单点修改。

:::success[Code]{open}
```cpp
#include <iostream>
using namespace std;

constexpr int MAXN = 2e5 + 10;

int tree[MAXN << 2], n, q, a[MAXN];

#define ls u << 1
#define rs u << 1 | 1
#define mid (l + r >> 1)

inline void push_up(int u) {
    tree[u] = min(tree[ls], tree[rs]);
}

inline void build(int u, int l, int r) {
    if (l == r) return tree[u] = a[l], void();
    build(ls, l, mid), build(rs, mid + 1, r), push_up(u);
}

inline void update(int u, int l, int r, int p, int x) {
    if (l == r) return tree[u] = x, void();
    if (p <= mid) update(ls, l, mid, p, x);
    else update(rs, mid + 1, r, p, x);
    push_up(u);
}

inline int query(int u, int l, int r, int L, int R) {
    if (L <= l && r <= R) return tree[u];
    int res = 1e9;
    if (L <= mid) res = min(res, query(ls, l, mid, L, R));
    if (R > mid) res = min(res, query(rs, mid + 1, r, L, R));
    return res;
}

int main() {
    ios :: sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> q;
    for (register int i = 1; i <= n; ++i) cin >> a[i];
    build(1, 1, n);
    
    while (q--) {
        int op, l, r;
        cin >> op >> l >> r;
        if (op == 1) update(1, 1, n, l, r);
        else cout << query(1, 1, n, l, r) << '\n';
    }

    return 0;
}
```
:::

---

### 题解 3：题解：AT_aalc001_a セグメント木

- 作者：Milk_Dragon（UID 964579）
- 发布时间：2026-10-13 15:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wsaw8513

## 题意
长度为 $N$ 的数组 $A$，支持：
1. `1 i x`：把 $A_i$ 改成 $x$
2. `2 l r`：输出 $\min(A_l,\dots,A_r)$
## 思路
线段树维护区间 min。单点修改、区间查询都是 $O(\log N)$。
- `build`：递归到叶子读入 $A_l$，回溯合并 min。
- `update`：递归到叶子改值，回溯更新 min。
- `query`：区间不相交返回 `INF`，完全包含返回结点值，否则两边递归取 min。
## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const long long INF=1e18;
const int MAXN=200005;
int n,q;
long long t[4*MAXN];
void build(int p,int l,int r){
    if(l==r){
        cin>>t[p];
        return;
    }
    int m=(l+r)>>1;
    build(p*2,l,m);
    build(p*2+1,m+1,r);
    t[p]=min(t[p*2],t[p*2+1]);
}
void update(int p,int l,int r,int pos,long long v){
    if(l==r){
        t[p]=v;
        return;
    }
    int m=(l+r)>>1;
    if(pos<=m)update(p*2,l,m,pos,v);
    else update(p*2+1,m+1,r,pos,v);
    t[p]=min(t[p*2],t[p*2+1]);
}
long long query(int p,int l,int r,int ql,int qr){
    if(qr<l||r<ql)return INF;
    if(ql<=l&&r<=qr)return t[p];
    int m=(l+r)>>1;
    return min(query(p*2,l,m,ql,qr),query(p*2+1,m+1,r,ql,qr));
}
int main(){
    cin>>n>>q;
    build(1,1,n);
    while(q--){
        int op;
        cin>>op;
        if(op==1){
            int i;
            long long x;
            cin>>i>>x;
            update(1,1,n,i,x);
        }else{
            int l,r;
            cin>>l>>r;
            cout<<query(1,1,n,l,r)<<'\n';
        }
    }
    return 0;
}
```
## 复杂度

- 建树 $O(N)$
- 每次操作 $O(\log N)$
- 总 $O((N+Q)\log N)$
- 空间 $O(4N)$

---

### 题解 4：题解：AT_aalc001_a セグメント木

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 21:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/05z9a267

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

线段树是一棵二叉树，它的结构如下：（第一行为区间下标，其他是线段树下标，表格合并表示当前结点的管辖范围）

| $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $1$ | < | < | < | < | < | < | < | < | < | < | < | < | < | < | < |
| $2$ | < | < | < | < | < | < | < | $3$ | < | < | < | < | < | < | < |
| $4$ | < | < | < | $5$ | < | < | < | $6$ | < | < | < | $7$ | < | < | < |
| $8$ | < | $9$ | < | $10$ | < | $11$ | < | $12$ | < | $13$ | < | $14$ | < | $15$ | < |
| $16$ | $17$ | $18$ | $19$ | $20$ | $21$ | $22$ | $23$ | $24$ | $25$ | $26$ | $27$ | $28$ | $29$ | $30$ | $31$ |

经过观察，线段树第 $i$ 个结点的左右两个儿子编号分别为 $2i, 2i + 1$。  
并且为保证树高，常选取 `int mid = l + r >> 1;` 来选取它的两个子结点的管辖范围 $[l, mid], [mid + 1, r]$。

如果像上述这种方法写的话，节点数需要开序列长度的 $4$ 倍。

---

那么对一颗线段树，需要维护一些信息，支持一些操作：

### 维护信息

线段树维护的信息要有一种特征，具有可合并性。

对于一个根结点的两个子节点，根结点的信息要全部从这两个子节点得到，并且维护的信息要和子节点一样，不然无法继续上传。

以 [AALC001A](https://atcoder.jp/contests/aalc001/tasks/aalc001_a) 为例，这题需要维护区间最小值，那么它的想要得到节点的最小值，只需要知道它的两个子节点的最小值即可。

因此，对于这道题，我们需要维护的信息有维护区间的左右端点，和当前区间的最小值。

```cpp
#define ls ((u) << 1)
#define rs ((u) << 1 | 1)

struct Sgt { int l, r, w; } sgt[4 * N];
inline void push_up (const int &u) { sgt[u].w = min(sgt[ls].w, sgt[rs].w); }
```

### 支持操作

#### 递归建树

就是用递归的方式建立一棵和上面差不多的树。

这个代码就不难写了：

```cpp
inline void build (const int &u, const int &l, const int &r)
{
	sgt[u] = (Sgt) { l, r, a[l] }; // 这么写是为了方便，通常情况下 维护的值应该在叶节点更新 
	if (l == r) return ;
	int mid = l + r >> 1;
	build(ls, l, mid); build(rs, mid + 1, r);
	push_up(u);
}
```

#### 单点更新

暴力递归即可。

```cpp
inline void update (const int &u, const int &x, const int &k)
{
	if (sgt[u].l == sgt[u].r) { sgt[u].w = k; return ; }
	int mid = sgt[u].l + sgt[u].r >> 1;
	if (x <= mid) update(ls, x, k);
	if (x > mid)  update(rs, x, k);
	push_up(u);
}
```

一共会访问深度个数的节点，即 $\mathrm O(\log n)$。

单点查同理，虽然单点查一般都用区间查代替了。

#### 区间查询

如果你要询问 $[l, r]$ 的最小值，并且当前所在节点的区间为 $[ql, qr]$。

那么有三种情况。

- $[ql, qr] \subset [l, r]$ 直接查这个节点。
- $[ql, qr] \cap [l, r] = \varnothing$ 这种情况可以递归过程中判掉。
- 其他情况暴力递归。


```cpp
inline int query (const int &u, const int &l, const int &r)
{
	if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
	int mid = sgt[u].l + sgt[u].r >> 1, Ans = 1e10;
	if (l <= mid) Ans = min(Ans, query(ls, l, r));
	if (r > mid)  Ans = min(Ans, query(rs, l, r));
	return Ans;
}

这两种写法，个人倾向于下者，因为如果标记不好合并的话下面这个可以和 push_up 共用一个函数。

inline int query (const int &u, const int &l, const int &r)
{
	if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
	int mid = sgt[u].l + sgt[u].r >> 1;
	if (r <= mid) return query(ls, l, r);
	if (l > mid)  return query(rs, l, r);
	return min(query(ls, l, r), query(rs, l, r));
}
```

可以发现，如果把这些查询到的极大区间排列到一起，那么这些区间肯定是：
- 层数是先上升后下降
- 最多涉及层数 $\log n$ 的区间
- 且不存在相邻三个区间层数相同

那么所以最多涉及的区间是 $4 \log n$，当然实际肯定无法达到这个上界，因此区间查复杂度为 $\mathrm O(\log n)$。

那么这样就过掉了线段树板子 [AALC001A](https://atcoder.jp/contests/aalc001/tasks/aalc001_a)。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010;

int a[N];
namespace Segment_Tree
{
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Sgt { int l, r, w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = min(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r, a[l] };
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r) { sgt[u].w = k; return ; }
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (x <= mid) update(ls, x, k);
		if (x > mid)  update(rs, x, k);
		push_up(u);
	}
	inline int query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (r <= mid) return query(ls, l, r);
		if (l > mid)  return query(rs, l, r);
		return min(query(ls, l, r), query(rs, l, r));
	}
}
using namespace Segment_Tree;

int n, q;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld %lld", &n, &q);
	for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);
	
	build(1, 1, n);
	while (q--)
	{
		int opt, i, x; scanf("%lld %lld %lld", &opt, &i, &x);
		if (opt == 1) update(1, i, x);
		else printf("%lld\n", query(1, i, x));
	}
	return 0;
}
```

:::

通过上述内容可以发现，线段树的主要难点在于信息合并，如果找到信息了，剩下的都是板子。

---

### 题解 5：题解：AT_aalc001_a セグメント木

- 作者：Water_LemonSSj（UID 703682）
- 发布时间：2026-10-13 19:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gj27wp1w

[题目](https://www.luogu.com.cn/problem/AT_aalc001_a)

## 0x01 题目

对一个序列进行如下操作：

- 单点修改
- 区间最小值

## 0x02 做法

~~是线段树板子~~

我们使用线段树维护区间最小值。

- **单点修改**：从根节点出发，按照修改位置递归到对应的叶子更新，再在回溯过程中逐层修改父节点，递归复杂度 $O(\log n)$。

- **区间最小值**：查询区间 $[L,R]$ 时，若当前节点区间属于 $[L,R]$ 则直接返回该节点记录的区间最小值，否则进入与 $[L,R]$ 相交的左右儿子并取较小值，复杂度 $O(\log n)$。

总时间复杂度为 $O(n+q\log n)$。

:::info[代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
#define debug cout<<"---Successfully---\n"
#define fup(a,b,c) for(int a=(b);a<=(c);a++)
#define int long long
#define endl '\n'
#define ssj 0
const int N=200010;
int a[N],n,q;
struct Tree{
	int minn[N<<2];
	#define ls (p<<1)
	#define rs (p<<1|1)
	#define mid ((l+r)>>1)
	void push_up(int p){
		minn[p]=min(minn[ls],minn[rs]);
	}
	void build(int p,int l,int r){
		if(l==r){
			minn[p]=a[l];
			return ;
		}
		build(ls,l,mid),build(rs,mid+1,r);
		push_up(p);
	}
	void upd(int p,int l,int r,int k,int x){
		if(l==r){
			minn[p]=x;
			return ;
		}
		if(k<=mid) upd(ls,l,mid,k,x);
		if(mid<k) upd(rs,mid+1,r,k,x);
		push_up(p);
	}
	int que(int p,int l,int r,int L,int R){
		if(L<=l&&r<=R) return minn[p];
		int lans=1e18,rans=1e18;
		if(L<=mid) lans=que(ls,l,mid,L,R);
		if(mid<R) rans=que(rs,mid+1,r,L,R);
		return min(lans,rans);
	}
}tr;
signed main(){
	cin.tie(nullptr)->sync_with_stdio(false);
	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i];
	tr.build(1,1,n);
	while(q--){
		int op,x,y;
		cin>>op>>x>>y;
		if(op==1) tr.upd(1,1,n,x,y);
		else cout<<tr.que(1,1,n,x,y)<<endl;
	}
	return ssj;
}
```

:::

---

### 题解 6：题解：AT_aalc001_a セグメント木

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-10-13 15:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rm3b1dzf

线段树板子题。

## 题意简述

有两种操作，第一种操作是单点修改，第二种操作是查询区间最小值。

## 基本思想

线段树是一棵二叉树，其中每个节点存储着一个区间的信息。若一个节点的编号为 $id$，所存储的区间为 $[x, y]$。

那么令 $mid$ 为该区间的中点，它的左儿子编号为 $id \times 2$，存储着 $[l, mid]$ 之间的信息。右儿子编号为 $id \times 2 + 1$，存储着 $[mid + 1, r]$ 之间的信息。

在查询时，如果一个区间被当前的查询区间完全包含，那么就不用递归到叶子结点了。

## 单点修改

递归到需要修改的叶子节点修改，修改完成后向上递归即可。

代码：

---



```cpp
void modify(int id,int l,int r,int x,int y)
{
    if(l==r)
    {
        tre[id]=y;//修改当前值
        return;
    }
    int mid=(l+r)/2;
    if(x<=mid)//需要修改的点在左子树
        modify(id*2,l,mid,x,y);
    else//需要修改的点在右子树
        modify(id*2+1,mid+1,r,x,y);
    tre[id]=min(tre[id*2],tre[id*2+1]);//更新信息
}

```

## 区间查询

如果当前子区间已被查询区间完全包含，那么直接返回该区间最小值，否则分别对于左右子树递归。

代码：

---

```cpp
int query(int id,int l,int r,int ql,int qr)
{
    if(ql<=l&&qr>=r)//已经被完全包含
        return tre[id];
    int mid=(l+r)/2;
    int ans=1e9;
    if(ql<=mid)//左子树与查询区间相交
        ans=min(ans,query(id*2,l,mid,ql,qr));
    if(qr>mid)//右子树与查询区间相交
        ans=min(ans,query(id*2+1,mid+1,r,ql,qr));
    return ans;
}
```

## 完整代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e5+10;
int tre[4*maxn];
int a[maxn];
int n,m;
void build(int id,int l,int r)//建树
{
    if(l==r)
    {
        tre[id]=a[l];//递归到叶子结点
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);//建左子树
    build(id*2+1,mid+1,r);//建右子树
    tre[id]=min(tre[id*2],tre[id*2+1]);//更新信息
}
void modify(int id,int l,int r,int x,int y)
{
    if(l==r)
    {
        tre[id]=y;//修改当前值
        return;
    }
    int mid=(l+r)/2;
    if(x<=mid)//需要修改的点在左子树
        modify(id*2,l,mid,x,y);
    else//需要修改的点在右子树
        modify(id*2+1,mid+1,r,x,y);
    tre[id]=min(tre[id*2],tre[id*2+1]);//更新信息
}
int query(int id,int l,int r,int ql,int qr)
{
    if(ql<=l&&qr>=r)//已经被完全包含
        return tre[id];
    int mid=(l+r)/2;
    int ans=1e9;
    if(ql<=mid)//左子树与查询区间相交
        ans=min(ans,query(id*2,l,mid,ql,qr));
    if(qr>mid)//右子树与查询区间相交
        ans=min(ans,query(id*2+1,mid+1,r,ql,qr));
    return ans;
}
int op;
int l,r;
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for (int i=1;i<=n;i++)
        cin>>a[i];
    build(1,1,n);//建树
    while(m--)
    {
        cin>>op;
        if(op==1)
        {
            cin>>l>>r;
            modify(1,1,n,l,r);//单点修改
        }
        else
        {
            cin>>l>>r;
            cout<<query(1,1,n,l,r)<<'\n';//区间查询
        }
    }
}
```

---

