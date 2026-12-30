# AT_aalc001_b 遅延セグメント木

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_b

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\ldots,A_N)$。

现在要处理 $Q$ 个查询。每个查询有以下两种类型之一：

- `1 l r x`：对于每个 $i=l,l+1,\ldots,r$，将 $x$ 加到 $A_i$ 上。
- `2 l r`：输出 $A_l,A_{l+1},\ldots,A_r$ 中的最小值。

## 输入格式

输入将通过标准输入给出，具体格式如下：

$N \ Q \ A_1 \ A_2 \ \ldots \ A_N \ \mathrm{query}_1 \ \mathrm{query}_2 \ \vdots \ \mathrm{query}_Q$

每个查询的格式如下之一：

$1 \ l \ r \ x$

$2 \ l \ r$

## 输出格式

设 $q$ 为类型 $2$ 查询的数量。请输出 $q$ 行，第 $j$ 行输出第 $j$ 个类型 $2$ 查询的答案。

## 样例

### 样例输入 #1

```text
5 7
5 3 7 9 1
2 2 4
1 2 4 5
2 2 4
1 4 5 10
2 3 5
1 1 5 2
2 1 5
```

### 样例输出 #1

```text
3
8
11
7
```

### 样例输入 #2

```text
1 5
1000000000
2 1 1
1 1 1 1000000000
2 1 1
1 1 1 1000000000
2 1 1
```

### 样例输出 #2

```text
1000000000
2000000000
3000000000
```

## 提示

### 样例解释 1

对于第一个查询，输出 $3$，即 $A_2,A_3,A_4$ 的最小值。

第二个查询会将 $A$ 变为 $(5,8,12,14,1)$。

对于第三个查询，输出 $8$，即 $A_2,A_3,A_4$ 的最小值。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 10^9$
- 对于类型 $1$ 的查询，$1 \leq l \leq r \leq N$，$0 \leq x \leq 10^9$
- 对于类型 $2$ 的查询，$1 \leq l \leq r \leq N$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_aalc001_b 遅延セグメント木

- 作者：XsIeEiKcEk（UID 1617786）
- 发布时间：2026-10-13 15:12
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/7j2uqlv8

刚刚还在说 A 怎么连区间修改都没有，这就来了（）。\
比 A 题加个 $tag$ 记录增加的值即可（话说都来做这题了应该做过【模板】线段树 1 了吧）。

:::success[Code]{open}
```cpp
#include <iostream>
using namespace std;
using ll = long long;

constexpr int MAXN = 2e5 + 10;

struct SegmentTree {ll mn, tag;} tree[MAXN << 2];
int n, q, a[MAXN];

#define ls u << 1
#define rs u << 1 | 1
#define mid (l + r >> 1)

inline void push_up(int u) {
    tree[u].mn = min(tree[ls].mn, tree[rs].mn);
}

inline void push_down(int u) {
    if (!tree[u].tag) return ;
    ll val = tree[u].tag;
    tree[ls].mn += val, tree[rs].mn += val, tree[ls].tag += val, tree[rs].tag += val, tree[u].tag = 0;
}

inline void build(int u, int l, int r) {
    if (l == r) return tree[u].mn = a[l], tree[u].tag = 0, void();
    build(ls, l, mid), build(rs, mid + 1, r), push_up(u);
}

inline void update(int u, int l, int r, int L, int R, ll x) {
    if (L <= l && r <= R) return tree[u].mn += x, tree[u].tag += x, void();
    push_down(u);
    if (L <= mid) update(ls, l, mid, L, R, x);
    if (R > mid) update(rs, mid + 1, r, L, R, x);
    push_up(u);
}

inline ll query(int u, int l, int r, int L, int R) {
    if (L <= l && r <= R) return tree[u].mn;
    ll res = 1e18;
    push_down(u);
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
        int op, l, r, k;
        cin >> op >> l >> r;
        if (op == 1) cin >> k, update(1, 1, n, l, r, k);
        else cout << query(1, 1, n, l, r) << '\n';
    }

    return 0;
}
```
:::

---

### 题解 2：题解：AT_aalc001_b 遅延セグメント木

- 作者：SharkTree（UID 1747567）
- 发布时间：2026-10-14 15:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wpqq5p1r

## 思路

线段树比赛怎么能写线段树呢？

发现题解区没有分块题解，遂写一篇分块的题解。

分块是一种暴力数据结构，原理是将原序列分为 $block$ 个块，每个块大小为 $\frac{n}{block}$。我们将一个完整的块称为整块，查询时无法覆盖整块的部分称为散块。

可以在整块上打懒标记，以本题为例，懒标记就是这个块还需要加上的值，因为整块暴力修改就太慢了，同时还可以处理出块内最小值。

修改时，对于散块，暴力修改即可，时间复杂度 $O(\frac{n}{block})$，因为最多在左右两边各有一个散块，对于整块，修改其懒标记即可，时间复杂度 $O(block)$。

查询时，对于散块，暴力查询即可，对于整块，直接查预处理过的块内最小值即可。

一次操作的复杂度是 $O(block+\frac{n}{block})$，根据均值不等式，可得 $block=\sqrt{n}$ 时最优，最劣复杂度为 $O(\sqrt{n})$。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
#define For(i,j,k) for(int i=j;i<=k;i++)
using namespace std;
const int N=2e5+10,inf=1e18;
int n,q,a[N],L[N],R[N],block,bel[N],tag[N],mn[N];
signed main(){
    cin>>n>>q;
    block=sqrt(n);
    For(i,1,n) cin>>a[i];
    For(i,1,block) L[i]=R[i-1]+1,R[i]=i*block,mn[i]=inf;//L和R是每个块的左右端点
    R[block]=n;
    For(i,1,block) For(j,L[i],R[i]) bel[j]=i,mn[i]=min(mn[i],a[j]);//先处理块内最小值，bel是每个位置所属的块编号
    while(q--){
        int op,l,r,x;
        cin>>op>>l>>r;
        if(op==1){
            cin>>x;
            if(bel[l]==bel[r]){//同一块内暴力即可
                For(i,l,r) a[i]+=x;
                mn[bel[l]]=inf;
                For(i,L[bel[l]],R[bel[l]]) mn[bel[l]]=min(mn[bel[l]],a[i]);
                continue;
            }
            For(i,l,R[bel[l]]) a[i]+=x;//散块暴力
            mn[bel[l]]=inf;
            For(i,L[bel[l]],R[bel[l]]) mn[bel[l]]=min(a[i],mn[bel[l]]);//重新计算块内最小值
            For(i,bel[l]+1,bel[r]-1) tag[i]+=x;//tag就是懒标记
            For(i,L[bel[r]],r) a[i]+=x;//散块暴力
            mn[bel[r]]=inf;
            For(i,L[bel[r]],R[bel[r]]) mn[bel[r]]=min(a[i],mn[bel[r]]);
        } else {
            if(bel[l]==bel[r]){
                int ans=inf;
                For(i,l,r) ans=min(ans,a[i]+tag[bel[l]]);
                cout<<ans<<'\n';
                continue;
            }
            int ans=inf;
            For(i,l,R[bel[l]]) ans=min(ans,a[i]+tag[bel[l]]);
            For(i,bel[l]+1,bel[r]-1) ans=min(ans,mn[i]+tag[i]);//记得加上懒标记
            For(i,L[bel[r]],r) ans=min(ans,a[i]+tag[bel[r]]);
            cout<<ans<<'\n';
        }
    }
    return 0;
}
```

---

### 题解 3：题解：AT_aalc001_b 遅延セグメント木

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-10-14 13:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5g3bwo12

## 思路

显然在区间修改时每一次修改都递归到叶子节点不优，所以考虑优化。我们可以在每一个节点打上一个懒标记。

具体地，每次区间修改操作仅对于修改管辖区间较大的结点进行递归修改，而对那些管辖区间较小的子结点的修改，将区间加法推迟到下一次遍历到该节点的时候进行．为了记录后续需要进行的修改操作，还需要未下放标记的节点处留下一个标记．用于记录了需要下放的节点。

注意在下放懒标记时只需要将区间最小值加上懒标记的值。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+10;
int tre[4*maxn];
int tg[4*maxn];
int a[maxn];
int n,m;
void build(int id,int l,int r)//建树
{
    if(l==r)//递归到叶子结点
    {
        tre[id]=a[l];
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);
    build(id*2+1,mid+1,r);
    tre[id]=min(tre[id*2],tre[id*2+1]);
}
void pushdown(int id,int l,int r)//下放懒标记
{
    if(tg[id])
    {
        int mid=(l+r)/2;
        tre[id*2]+=tg[id];
        tg[id*2]+=tg[id];
        tre[id*2+1]+=tg[id];
        tg[id*2+1]+=tg[id];
        tg[id]=0;
    }
}
void modify(int id,int l,int r,int ql,int qr,int x)
{
    if(l>=ql&&qr>=r)//直接在懒标记上修改
    {
        tre[id]+=x;
        tg[id]+=x;
        return;
    }
    int mid=(l+r)/2;
    pushdown(id,l,r);//修改前下放
    if(ql<=mid) 
        modify(id*2,l,mid,ql,qr,x);
	if(qr>mid) 
        modify(id*2+1,mid+1,r,ql,qr,x);
    tre[id]=min(tre[id*2],tre[id*2+1]);
}
int query(int id,int l,int r,int ql,int qr)
{
    if(ql<=l&&qr>=r)
        return tre[id];
    int mid=(l+r)/2;
    int ans=1e18;
    pushdown(id,l,r);
    if(ql<=mid)//被左子树包含
        ans=min(ans,query(id*2,l,mid,ql,qr));
    if(qr>mid)//被右子树包含
        ans=min(ans,query(id*2+1,mid+1,r,ql,qr));
    return ans;
}
int op;
int l,r;
int x;
signed main()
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
            cin>>x;
            modify(1,1,n,l,r,x);//修改
        }
        else
        {
            cin>>l>>r;
            cout<<query(1,1,n,l,r)<<'\n';//查询
        }
    }
}
```

---

### 题解 4：题解：AT_aalc001_b 遅延セグメント木

- 作者：thy2014（UID 1766722）
- 发布时间：2026-11-23 19:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jsvxmlu6

# 简要题意

要求维护一个数据结构，支持区间加和求区间最小值。

# 方法

使用线段树，用懒标记维护区间加，维护一下区间最小值即可。

# code

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int maxn=2e5+10;
int n,q,a[maxn];
struct node{
    int l,r;
    ll mn,lz;
    node(int L=0,int R=0):l(L),r(R){
        mn=1e18;
        lz=0;
    }
}tr[maxn<<2];
void pushdown(int x){
    if(tr[x].lz==0) return;
    tr[x<<1].mn+=tr[x].lz;
    tr[x<<1].lz+=tr[x].lz;

    tr[x<<1|1].mn+=tr[x].lz;
    tr[x<<1|1].lz+=tr[x].lz;

    tr[x].lz=0;
}
void pushup(int x){
    tr[x].mn=min(tr[x<<1].mn,tr[x<<1|1].mn);
}
void build(int x,int l,int r){
    tr[x]=node(l,r);
    if(l==r){
        tr[x].mn=a[l];
        return;
    }
    int mid=(l+r)>>1;
    build(x<<1,l,mid);
    build(x<<1|1,mid+1,r);
    pushup(x);
}
void modify(int x,int l,int r,int val){
    if(tr[x].l>=l&&tr[x].r<=r){
        tr[x].mn+=val;
        tr[x].lz+=val;
        return;
    }
    pushdown(x);
    int mid=(tr[x].l+tr[x].r)>>1;
    if(l<=mid){
        modify(x<<1,l,r,val);
    }
    if(r>mid){
        modify(x<<1|1,l,r,val);
    }
    pushup(x);
}
ll query(int x,int l,int r){
    if(tr[x].l>=l&&tr[x].r<=r){
        return tr[x].mn;
    }
    pushdown(x);
    int mid=(tr[x].l+tr[x].r)>>1;
    ll ans=1e18;
    if(l<=mid){
        ans=min(ans,query(x<<1,l,r));
    }
    if(r>mid){
        ans=min(ans,query(x<<1|1,l,r));
    }
    return ans;
}
int main(){
    scanf("%d%d",&n,&q);
    for(int i=1;i<=n;i++){
        scanf("%d",&a[i]);
    }
    build(1,1,n);
    while(q--){
        int op,l,r;
        scanf("%d%d%d",&op,&l,&r);
        if(op==1){
            int x;
            scanf("%d",&x);
            modify(1,l,r,x);
        }
        else{
            printf("%lld\n",query(1,l,r));
        }
    }
    return 0;
}
```

---

### 题解 5：题解：AT_aalc001_b 遅延セグメント木

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 21:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l0kj0bbl

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[前情提要](https://www.luogu.com.cn/paste/p9ktkkaf)。

我们已经讨论过单点改，单点查，区间查了。还有区间改没有说。

经过发现，对于区间查询，如果每次都暴力修改的话，单次复杂度会达到线性，无法接受。

因此我们使用 懒标记 来维护这个东西。

---

打懒标记：修改区间时每查到一个完整的区间都要打懒标记，复杂度上文说过，是 $\mathrm O(\log n)$。  
下传懒标记：懒标记有一个特点：需要用的时候再用，因此如果我们查询到了一个区间，先下传它的懒标记再进行操作。

### AALC001B Lazy Segment Tree

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_b)。

是个板子，可以看看代码加深理解。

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
	
	struct Sgt
	{
		int l, r, w, tag;
		inline void push_tag (const int &_tag) { tag += _tag; w += _tag; }
	} sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = min(sgt[ls].w, sgt[rs].w); }
	inline void push_down (const int &u)
	{
		if (sgt[u].tag)
		{
			sgt[ls].push_tag(sgt[u].tag);
			sgt[rs].push_tag(sgt[u].tag);
			sgt[u].tag = 0;
		}
	}
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r, a[l], 0 };
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &l, const int &r, const int &k)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) { sgt[u].push_tag(k); return ; }
		push_down(u); // 注意应该在判断叶节点之后下传 
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (l <= mid) update(ls, l, r, k);
		if (r > mid)  update(rs, l, r, k);
		push_up(u);
	}
	inline int query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
		push_down(u);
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
		int opt, i, x, p; scanf("%lld %lld %lld", &opt, &i, &x);
		if (opt == 1) scanf("%lld", &p), update(1, i, x, p);
		else printf("%lld\n", query(1, i, x));
	}
	return 0;
}
```

:::

---

### 题解 6：题解：AT_aalc001_b 遅延セグメント木

- 作者：_hxy_（UID 1803320）
- 发布时间：2026-11-23 19:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fk3b8hmb

## 思路解析：
线段树模板题，只要在原先线段树 $tag$ 的基础上再记录最小值就行了，每次在下传时把最小值标记加上值就完成的修改。记得用懒标记。
## 展示：
```cpp
#include <cstdio>
#include <iostream>
using namespace std;
const int N=1000010;
const long long inf=1e15+7;
int n,m,op,x,y,z,a[N];//原始数组
struct node {
	int l,r,sz; 
	long long sum,mi,tag;//加上v
}tr[N*4];
void upd(int p){
	tr[p].mi=min(tr[p<<1].mi,tr[p<<1|1].mi);
}
void build (int p,int L,int R){
	tr[p].l=L;tr[p].r=R;tr[p].sz=(R-L+1);
	tr[p].sum=tr[p].mi=a[L];tr[p].tag=0LL;
	if(L==R)return ;
	int mid=(L+R)/2;
	build(p<<1,L,mid);build(p<<1|1,mid+1,R);
	upd(p);
}
void pushdown(int p){
	tr[p<<1].mi+=tr[p].tag;
	tr[p<<1|1].mi+=tr[p].tag;
	tr[p<<1].tag+=tr[p].tag;
	tr[p<<1|1].tag+=tr[p].tag;
	tr[p].tag=0;
}
void modify(int p,int lx,int rx,int v){
	if(lx<=tr[p].l&&rx>=tr[p].r){
		tr[p].mi+=v,tr[p].tag+=v;
		return;
	}
	pushdown(p);
	int mid=tr[p<<1].r;
	if(lx<=mid)modify(p<<1,lx,rx,v);
	if(rx>mid)modify(p<<1|1,lx,rx,v);
	upd(p);
}
long long query(int p,int lx,int rx){
	if(lx<=tr[p].l&&rx>=tr[p].r)return tr[p].mi;
	pushdown(p);//递归前下放
	int mid=tr[p<<1].r;
	long long res=1e18;
	if(lx<=mid)res=min(res,query(p<<1,lx,rx));
	if(rx>mid)res=min(res,query(p<<1|1,lx,rx));
	return res;
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++)scanf("%d",&a[i]);
	build(1,1,n);
	while(m--){
		scanf("%d",&op);
		if(op==1){
			scanf("%d%d%d",&x,&y,&z);
			modify(1,x,y,z);
		}
		else {
			scanf("%d%d",&x,&y);
			printf("%lld\n",query(1,x,y));
		}
	}
	return 0;
}
```

---

### 题解 7：题解：AT_aalc001_b 遅延セグメント木

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 10:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/txabgd7b

这道题是 A 题加强版，其实也大差不差。

### 题意

维护一个支持区间加，区间求最小的序列。

### 做法

显然线段树，这道题需要支持区间修改。发现对于一个区间同时加上一个数，最小值也会加上同样的数。所以懒标记记录“加了多少”，下传时把子节点的 min 和 lazy 都加上这个值即可。

### AC code

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N = 2e5 + 5;
int n;
int a[N],tree[N << 2],tag[N << 2];
void build(int u,int l,int r){
	if(l == r){
		tree[u] = a[l];
		return;
	}
	int mid = l + r >> 1;
	build(u << 1,l,mid);
	build(u << 1 | 1,mid + 1,r);
	tree[u] = min(tree[u << 1],tree[u << 1 | 1]);
}
void pushdown(int u){
	if(!tag[u]) return;
	tag[u << 1] += tag[u];
	tag[u << 1 | 1] += tag[u];
	tree[u << 1] += tag[u];
	tree[u << 1 | 1] += tag[u];
	tag[u] = 0;
}
void update(int u,int l,int r,int L,int R,int x){
	if(r < L || l > R){
		return;
	}
	if(L <= l && r <= R){
		tree[u] += x;
		tag[u] += x;
		return;
	}
	pushdown(u);
	int mid = l + r >> 1;
	update(u << 1,l,mid,L,R,x);
	update(u << 1 | 1,mid + 1,r,L,R,x);
	tree[u] = min(tree[u << 1],tree[u << 1 | 1]);
}
int query(int u,int l,int r,int L,int R){
	if(r < L || l > R){
		return 1e18;
	}
	if(L <= l && r <= R){
		return tree[u];
	}
	pushdown(u);
	int mid = l + r >> 1;
	return min(query(u << 1,l,mid,L,R),query(u << 1 | 1,mid + 1,r,L,R));
}
int q;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	cin >> n >> q;
	for(int i = 1;i <= n;i++){
		cin >> a[i];
	}
	build(1,1,n);
	while(q--){
		int ops;
		cin >> ops;
		if(ops == 1){
			int l,r,x;
			cin >> l >> r >> x;
			update(1,1,n,l,r,x);
		}else{
			int l,r;
			cin >> l >> r;
			cout << query(1,1,n,l,r) << endl;
		}
	}
	return 0;
}
```

---

### 题解 8：题解：AT_aalc001_b 遅延セグメント木

- 作者：Cox6（UID 2057225）
- 发布时间：2026-10-17 16:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jlm9emnv

### Statement
给定一个长度为 $n$ 的数列 $A$，我们要支持两种操作：

+ 给定 $l, r, x$，对于 $i = l, l + 1, \text{. . .} , r$，给 $A_i$ 加上 $x$。

+ 给定 $l, r$，求 $\min(A_l, A_{l + 1}, \text{. . .} , A_r)$。
### Solution
线段树模板。

注意到修改和查询都针对区间，所以要用懒标记。
### Code
```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;

int n,q;
int op,x,y;
ll c,A[200005];
struct Segment_Tree{
    int l,r;
    ll minn;
    ll add; //懒标记
}SGT[800005];

inline void Push_up(int bh){
    SGT[bh].minn=min(SGT[bh<<1].minn,SGT[bh<<1|1].minn);
}

void Build(int bh,int l,int r){ //建树
    SGT[bh].l=l,SGT[bh].r=r;
    SGT[bh].add=0;
    if(l==r){
        SGT[bh].minn=A[l];
        return ;
    }
    int mid=(l+r)>>1;
    Build(bh<<1,l,mid);
    Build(bh<<1|1,mid+1,r);
    Push_up(bh);
}

inline void Spread(int bh){ //下传懒标记
    if(SGT[bh].add){
        SGT[bh<<1].minn+=SGT[bh].add;
        SGT[bh<<1|1].minn+=SGT[bh].add;
        SGT[bh<<1].add+=SGT[bh].add;
        SGT[bh<<1|1].add+=SGT[bh].add;
        SGT[bh].add=0;
    }
}

void Update(int bh,int l,int r,int ch){ //区间修改
    if(l<=SGT[bh].l&&SGT[bh].r<=r){
        SGT[bh].minn+=ch;
        SGT[bh].add+=ch;
        return ;
    }
    Spread(bh);
    int mid=(SGT[bh].l+SGT[bh].r)>>1;
    if(l<=mid){
        Update(bh<<1,l,r,ch);
    }
    if(r>mid){
        Update(bh<<1|1,l,r,ch);
    }
    Push_up(bh);
}

ll Minimum(int bh,int l,int r){ //区间查询
    if(l<=SGT[bh].l&&SGT[bh].r<=r){
        return SGT[bh].minn;
    }
    Spread(bh);
    int mid=(SGT[bh].l+SGT[bh].r)/2;
    ll res=LLONG_MAX;
    if(l<=mid){
        res=min(res,Minimum(bh<<1,l,r));
    }
    if(r>mid){
        res=min(res,Minimum(bh<<1|1,l,r));
    }
    return res;
}

int main(){
    cin>>n>>q;
    for(int i=1;i<=n;i++){
        cin>>A[i];
    }
    Build(1,1,n);
    while(q--){
        cin>>op;
        if(op==1){
            cin>>x>>y>>c;
            Update(1,x,y,c);
        }else{
            cin>>x>>y;
            cout<<Minimum(1,x,y)<<"\n";
        }
    }
}
```
如果您觉得这篇题解对您有帮助，就请点个赞吧！

---

### 题解 9：AT_aalc001_b 遅延セグメント木 题解

- 作者：Lin_Yi_Rui（UID 1126422）
- 发布时间：2026-10-16 14:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/offzo6pw

## 题意
区间加，区间求最小值。

## 做法
涉及区间修改，我们需要记录懒标记。        
只在需要查询的结点下传标记。而不涉及的结点则无需向下修改，只需记录标记，从而降低复杂度。

求区间最小值：修改时，懒标记加上修改值。因为对整个区间的元素加 $x$，该区间内的最小值也会加 $x$。

其他操作与 A 题一致。

## Code
```cpp
#include<iostream>

using namespace std;
typedef long long ll;

const int N = 2e5+5;
int n,m,q; 
ll a[N];

struct node {
	ll val,tag;
}tr[4*N];

void pushup(int u) {
	tr[u].val = min(tr[u<<1].val,tr[u<<1|1].val);
}

void pushdown(int u,int l,int r) {
	if(l!=r && tr[u].tag) {
		tr[u<<1].val += tr[u].tag;
		tr[u<<1].tag += tr[u].tag;
		tr[u<<1|1].val += tr[u].tag;
		tr[u<<1|1].tag += tr[u].tag;
		tr[u].tag = 0;
	}
}

void build(int u,int l,int r) {
	tr[u].tag = 0;
	if(l == r) {
		tr[u].val = a[l];
		return ;
	}
	int mid = l+((r-l)>>1);
	build(u<<1,l,mid);
	build(u<<1|1,mid+1,r);
	pushup(u);
}

void update(int u,int l,int r,ll w,int s,int t) {
	if(s <= l && r <= t) {
		tr[u].val += w;
		tr[u].tag += w;
		return ;
	}
	pushdown(u,l,r);
	int mid = l+((r-l)>>1);
	if(s <= mid) update(u<<1,l,mid,w,s,t);
	if(mid < t) update(u<<1|1,mid+1,r,w,s,t);
	pushup(u);
}

ll query(int u,int l,int r,int s,int t) {
	if(s <= l && r <= t)
		return tr[u].val;
	pushdown(u,l,r);
	int mid = l+((r-l)>>1);
	ll ans = 0x3f3f3f3f3f3f3f3f;
	if(s <= mid) ans =min(ans,query(u<<1,l,mid,s,t)) ;
	if(mid < t) ans = min(ans,query(u<<1|1,mid+1,r,s,t));
	return ans;
}

int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> q;
	for(int i = 1; i <= n; ++i) {
		cin >> a[i];
	}
	build(1,1,n);
	while(q--) {
		int opt;
		cin >> opt;
		if(opt == 1) {
			int l,r,x;
			cin >> l >> r >> x;
			update(1,1,n,x,l,r);
		}else {
			int l,r;
			cin >> l >> r;
			cout << query(1,1,n,l,r) << '\n';
		}
	}
	return 0;
}
```

---

