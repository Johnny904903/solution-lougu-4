# AT_aalc001_i 連続部分列

- 难度：省选/NOI−（difficulty=6）
- 标签：线段树, 矩阵乘法, 分块, 动态 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_i

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$。

你需要处理 $Q$ 个查询，每个查询有以下两种类型之一：

- `1 i x`：把 $A_i$ 改成 $x$。
- `2 l r`：在序列 $(A_l,A_{l+1},\ldots,A_r)$ 中，任选 $0$ 到 $2$ 个互不重叠的非空连续子序列，输出所选连续子序列元素和的最大值。

这里，一个 $(A_l,A_{l+1},\ldots,A_r)$ 的非空连续子序列，指的是选取满足 $l\leq s\leq t\leq r$ 的整数 $s, t$，得到的序列 $(A_s,A_{s+1},\ldots,A_t)$。

此外，若选择了 $2$ 个连续子序列，它们所包含的位置不能重叠。

## 输入格式

输入数据从标准输入读取，格式如下：

> $N$   $Q$   $A_1$   $A_2$   $\ldots$   $A_N$   $\mathrm{query}_1$   $\mathrm{query}_2$   $\vdots$   $\mathrm{query}_Q$

每一个查询有如下格式之一：

> $1$   $i$   $x$

> $2$   $l$   $r$

## 输出格式

假设有 $q$ 个第 $2$ 类查询。请输出 $q$ 行，第 $j$ 行输出第 $j$ 个第 $2$ 类查询的答案。

## 样例

### 样例输入 #1

```text
7 7
4 -5 3 -1 2 -6 5
2 1 7
2 2 6
1 4 10
2 1 7
1 6 1
2 1 7
2 2 2
```

### 样例输出 #1

```text
9
5
20
25
0
```

### 样例输入 #2

```text
4 5
-8 -3 -5 -2
2 1 4
1 2 7
2 1 4
1 4 6
2 1 4
```

### 样例输出 #2

```text
0
7
13
```

## 提示

### 样例解释 1

对于第一个第 $2$ 类查询，选择 $(A_3,A_4,A_5)=(3,-1,2)$ 和 $(A_7)=(5)$，和为 $9$，这是最大值。

对于第 $4$ 个查询，此时 $A$ 为 $(4,-5,3,10,2,-6,5)$。此时选择 $(A_3,A_4,A_5)$ 和 $(A_7)$，和为 $20$，是最大值。

对于第 $7$ 个查询，选择不选任何连续子序列，结果为 $0$，为最大值。

### 约束条件

- $1\leq N\leq 10^5$
- $1\leq Q\leq 10^5$
- $-10^9\leq A_i\leq 10^9$
- 对于第 $1$ 类查询，$1\leq i\leq N$，$-10^9\leq x\leq 10^9$
- 对于第 $2$ 类查询，$1\leq l\leq r\leq N$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_aalc001_i 連続部分列

- 作者：JohnYam（UID 552950）
- 发布时间：2026-11-01 19:35
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ym87tzk0

提供一个超简洁赛时做法，以下默认读者已经掌握线段树求区间最大子段和的方法。

套路地在线段树上维护：

- 区间和；
- 区间最大前缀和及其右端点；
- 区间最大后缀和及其左端点；
- 区间最大子段和及其左右端点。

此外还需要维护：

- 区间最小前缀和；
- 区间最小后缀和；
- 区间最小子段和。

修改操作是容易的。对于查询操作，若区间最大子段和为 $0$ 则不选择任何子段，答案为 $0$。

此时先取出区间最大子段和，假设其在区间 $[L,R]$ 取得，注意到若 $L>l$ 则还可以从该区间左侧另取一子段，若 $R<r$ 则还可以从右侧另取一子段，分别计算这两种情况下得到的和。此外，最大子段和当中可能有 $<0$ 的元素，因此从该区间中挖去一个最小子段和也可以作为备选。对上述三者同最大子段和取 $\max$ 即为答案。复杂度单 $\log$。

代码有较为严重的压行：

```cpp line-numbers
#include <bits/stdc++.h>
#define int long long
#define ls (u << 1)
#define rs (u << 1 | 1)
#define mid (l + r >> 1)
#define I int u = 1, int l = 1, int r = n
#define IL ls, l, mid
#define IR rs, mid + 1, r
using namespace std;
const int N = 4e5 + 5;
int n, q, op, x, y, a[N];
struct node {int sum, premax, sufmax, premin, sufmin, mx, mn, l, r, L, R;} t[N];
node merge (node f, node g) {
	node h;
	h.sum = f.sum + g.sum;
	h.premax = max(f.premax, f.sum + g.premax);
	h.L = h.premax == f.premax ? f.L : g.L;
	h.sufmax = max(g.sufmax, g.sum + f.sufmax);
	h.R = h.sufmax == g.sufmax ? g.R : f.R;
	h.mx = max({f.mx, g.mx, f.sufmax + g.premax});
	if (h.mx == f.mx) h.l = f.l, h.r = f.r;
	else if (h.mx == g.mx) h.l = g.l, h.r = g.r;
	else h.l = f.R, h.r = g.L;
	h.premin = min(f.premin, f.sum + g.premin);
	h.sufmin = min(g.sufmin, g.sum + f.sufmin);
	h.mn = min({f.mn, g.mn, f.sufmin + g.premin});
	return h;
}
void build (I) {
	if (l == r) {
		t[u] = {a[l], a[l], a[l], a[l], a[l], a[l], a[l], l, l, l, l}; 
		return;
	}
	build(IL), build(IR), t[u] = merge(t[ls], t[rs]);
}
void upd (int x, int k, I) {
	if (l == r) {
		t[u] = {k, k, k, k, k, k, k, l, l, l, l};
		return;
	}
	x <= mid ? upd(x, k, IL) : upd(x, k, IR), t[u] = merge(t[ls], t[rs]);
}
node qry (int L, int R, I) {
	if (L <= l && r <= R) return t[u];
	if (R <= mid) return qry(L, R, IL);
	if (L > mid) return qry(L, R, IR);
	return merge(qry(L, R, IL), qry(L, R, IR));
}
signed main () {
	cin >> n >> q;
	for (int i = 1; i <= n; ++i)
		cin >> a[i];
	build();
	while (q--) {
		cin >> op >> x >> y;
		if (op == 1) upd(x, y);
		else {
			node d = qry(x, y), d1, d2;
			if (d.mx < 0) {puts("0"); continue;}
			int l = d.l, r = d.r;
			d1.mx = d2.mx = 0;
			if (l > x) d1 = qry(x, l - 1);
			if (r < y) d2 = qry(r + 1, y);
			cout << max(d.mx - qry(l, r).mn, d.mx + max({d1.mx, d2.mx, 0ll})) << endl;
		}
	}
	return 0;
}
```

---

### 题解 2：题解：AT_aalc001_i 連続部分列

- 作者：MZMTab（UID 1046687）
- 发布时间：2026-10-14 10:28
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/86mi7uxf

单点修改，区间最大化取 $\le 3$ 子段和。

~~按小白逛公园做可能要死人。~~

考虑 DDP。

对于全局问题设 $f_{i,S}$ 表示现在考虑到第 $i$ 个数，状态为 $S$。具体的状态含义：

- $0$：第 $i$ 个数仍然属于第一个子段；
- $1$：已经选好了第一个子段，第 $i$ 个数不属于第一个子段；
- $2$：第 $i$ 个数仍然属于第二个子段；
- $3$：已经完全完成了所有子段的选择。

不选择 $i$ 转移关系（$x \to y$ 即 $f_{i,y} \xleftarrow{\max} f_{i-1,x}$）：

$$
0 \to 1;\ 1 \to 1;\ 2 \to 3;\ 3 \to 3;
$$

选择 $i$ 转移关系（$x\to y$ 即 $f_{i,y} \xleftarrow{\max} f_{i-1,x} + a_i$；$\varnothing$ 表示从没选择转移，即 $f_{i,0}\xleftarrow{\max} a_i$）：

$$
\varnothing \to 0;\ 0 \to 0;\ 1 \to 2;\ 2 \to 2;
$$

现在就很像矩阵乘法了（注意是 max‑plus 矩阵乘法，省略的位置为 $- \infty$，为了方便 $x$ 即 $a_i$）。

$$
\begin{bmatrix}
x& & & &x \\ 
0&0& & & \\ 
 &x&x& & \\ 
 & &0&0& \\ 
 & & & &0
\end{bmatrix}
\begin{bmatrix}
f_{i-1,0} \\ f_{i-1,1} \\ f_{i-1,2} \\ f_{i-1,3} \\ 0
\end{bmatrix}= \begin{bmatrix}
f_{i,0} \\ f_{i,1} \\ f_{i,2} \\ f_{i,3} \\ 0
\end{bmatrix}
$$

由于转移关系构成图：

$$
\begin{array}{c}
&\curvearrowleft&&\curvearrowleft&&\curvearrowleft&&\curvearrowleft\\
\varnothing \to & 0 & \to & 1 &\to &2& \to &3\\
\end{array}
$$

只需要保留 $0,1,2,3$ 的自环和前者向后者的贡献即可，即只需要保留 $14$ 个状态（$\varnothing \to 0 \sim 3,0 \to 0 \sim ,1 \to 1 \sim 3 ,2\to 2,2\to 3,3\to 3$）。一次可以压缩到 $30$ 次加法和 $19$ 次 $\max$ 运算。

线段树上维护矩阵，向上合并信息为左右儿子的 max‑plus 矩乘结果，结果为区间的矩乘中 $\varnothing \to 0 \sim 3$ 的最大值，并与 $0$ 取 $\max$（可以一个不选）。

最后放个 [AC 记录](https://atcoder.jp/contests/aalc001/submissions/80026855)。

---

### 题解 3：题解：AT_aalc001_i 連続部分列

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 22:08
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/x5lxzxce

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_i)。

如果不写转移矩阵简直就是精神污染，但 ~~ddp 太困难了我不会~~，所以这里不写转移矩阵。

类似于求区间最大子段和的方法，这里定义 $\text{One}_{i, j},\text{Two}_{i, j}$（$i, j \in \{0, 1\}$）为是否覆盖左、右端点的连续一段或两段的最大子段和。  
其中 $i, j$ 表示是否覆盖左、右端点，是为 $1$，不是为 $0$。

那么转移的话，画出图来，不打错就行了，或者直接去看代码吧。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010;

int a[N];
namespace Segment_Tree
{
	struct Info { array <array <int, 2>, 2> One, Two; };
	inline Info push_up (const Info &l, const Info &r)
	{
		Info T;
		T.One[0][0] = max({l.One[0][0], r.One[0][0], l.One[0][1] + r.One[1][0]});
		T.One[0][1] = max({l.One[0][1] + r.One[1][1], r.One[0][1]});
		T.One[1][0] = max({l.One[1][1] + r.One[1][0], l.One[1][0]});
		T.One[1][1] = l.One[1][1] + r.One[1][1];
		T.Two[0][0] = max({l.Two[0][0], l.Two[0][1], r.Two[1][0], r.Two[0][0], l.One[0][0] + r.One[0][0], l.One[0][1] + r.One[0][0], l.One[0][0] + r.One[1][0], l.One[0][1] + r.Two[1][0], l.Two[0][1] + r.One[1][0]});
		T.Two[0][1] = max({r.Two[0][1], r.Two[1][1], l.One[0][1] + r.Two[1][1], l.One[0][1] + r.One[0][1], l.One[0][0] + r.One[0][1], l.One[0][0] + r.One[1][1], l.Two[0][1] + r.One[1][1]});
		T.Two[1][0] = max({l.Two[1][0], l.Two[1][1], l.Two[1][1] + r.One[1][0], l.One[1][0] + r.One[1][0], l.One[1][0] + r.One[0][0], l.One[1][1] + r.One[0][0], l.One[1][1] + r.Two[1][0]});
		T.Two[1][1] = max({l.One[1][1] + r.Two[1][1], l.One[1][1], r.One[0][1], l.One[1][0] + r.One[0][1], l.One[1][0] + r.One[1][1], l.Two[1][1] + r.One[1][1]});
		return T;
	}
	
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Sgt { int l, r; Info w; } sgt[N * 4];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u].l = l, sgt[u].r = r;
		if (l == r)
		{
			sgt[u].w.One[0][0] = sgt[u].w.One[1][0] = sgt[u].w.One[0][1] = 0;
			sgt[u].w.Two[0][0] = sgt[u].w.Two[1][0] = sgt[u].w.Two[0][1] = sgt[u].w.Two[1][1] = 0;
			sgt[u].w.One[1][1] = a[l];
			return ;
		}
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r) { sgt[u].w.One[1][1] = k; return ; }
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (x <= mid) update(ls, x, k);
		else		  update(rs, x, k);
		push_up(u);
	}
	inline Info query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) return sgt[u].w;
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (r <= mid) return query(ls, l, r);
		if (l > mid)  return query(rs, l, r);
		return push_up(query(ls, l, r), query(rs, l, r));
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
		int opt;
		scanf("%lld", &opt);
		if (opt == 1)
		{
			int i, x; scanf("%lld %lld", &i, &x);
			update(1, i, x);
		}
		else if (opt == 2)
		{
			int l, r; scanf("%lld %lld", &l, &r);
			Info cnt = query(1, l, r); int Ans = 0;
			for (int i = 0; i <= 1; i++) for (int j = 0; j <= 1; j++) Ans = max({Ans, cnt.One[i][j], cnt.Two[i][j]});
			printf("%lld\n", Ans);
		}
	}
	return 0;
}
```

:::

---

### 题解 4：AALC001I 题解&浅谈线段树(9)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-20 15:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/s92zi7wk

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)

[AALC001C 题解&浅谈线段树(3)](/article/yeugjc05)

[AALC001D 题解&浅谈线段树(4)](/article/b62j51wa)

[AALC001E 题解&浅谈线段树(5)](/article/oksqqc41)

[AALC001F 题解&浅谈线段树(6)](/article/o539enuv)

[AALC001G 题解&浅谈线段树(7)](/article/0md6vqj1)

[AALC001H 题解&浅谈线段树(8)](/article/kqj4gc2n)

本题是普通线段树的一个习题，所以直接进入题目。

[luogu link](/problem/AT_aalc001_i)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_i)

# Solution

思考一下可以发现一个转移和定义都非常直接的维护方式：维护 $sum,mxl1,mxr1,mx1,mxlr2,mxl2,mxr2,mx2$，分别表示：

1. 区间和；
2. 一个一定取 $l$，不取 $r$ 的区间的最大区间和；
3. 一个一定不取 $l$，取 $r$ 的区间的最大区间和；
4. 一个一定不取 $l$，不取 $r$ 的区间的最大区间和；
5. 两个并集一定取 $l$，取 $r$ 的区间的最大区间和；
6. 两个并集一定取 $l$，不取 $r$ 的区间的最大区间和；
7. 两个并集一定不取 $l$，取 $r$ 的区间的最大区间和；
8. 两个并集一定不取 $l$，不取 $r$ 的区间的最大区间和。

转移似乎很好推，怕错画个转移矩阵，所以直接给了（左儿子的变量名 $lsum,lmxl1,lmxr1,lmx1,lmxlr2,lmxl2,lmxr2,lmx2$，右儿子  $rsum,rmxl1,rmxr1,rmx1,rmxlr2,rmxl2,rmxr2,rmx2$）：

$$
\begin{cases}
\begin{aligned}
sum&=lsum+rsum\\
mxl1&=\max(lsum+rmxl1,lmxl1)\\
mxr1&=\max(lmxr1+rsum,rmxr1)\\
mx1&=\max(lmx1,rmx1,lmxr1+rmxl1)\\
mxlr2&=\max(lmxl1+rmxr1,lmxlr2+rsum,lsum+rmxlr2)\\
mxl2&=\max(lmxl2,lmxl1+rmx1,lsum+rmxl2,lmxlr2+rmxl1)\\
mxr2&=\max(rmxr2,lmx1+rmxr1,lmxr2+rsum,lmxr1+rmxlr2)\\
mx2&=\max(lmx2,rmx2,lmxr2,rmxl2,lmx1+rmx1,lmxr1+rmx1,lmx1+rmxl1,lmxr1+rmxl2,mxr2+rmxl1)
\end{aligned}
\end{cases}
$$

合并直接合并即可，答案就是 $\max(0,sum,mxl1,mxr1,mx1,mxlr2,mxl2,mxr2,mx2)$，注意要和 $0$ 取最大值，注意叶子节点不可以取到两个区间，所以要赋极小值。

# Code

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
const ll inf=9e18,maxn=1e5+1;
const i128 Inf=1e35;
ll n,q,a[maxn];
struct node
{
	ll sum,mxl1,mxr1,mx1,mxlr2,mxl2,mxr2,mx2;
	node operator+(node nd) const
	{
		return {
			sum+nd.sum,
			max(sum+nd.mxl1,mxl1),
			max(mxr1+nd.sum,nd.mxr1),
			max({mx1,nd.mx1,mxr1+nd.mxl1}),
			max({mxl1+nd.mxr1,mxlr2+nd.sum,sum+nd.mxlr2}),
			max({mxl2,mxl1+nd.mx1,sum+nd.mxl2,mxlr2+nd.mxl1}),
			max({nd.mxr2,mx1+nd.mxr1,mxr2+nd.sum,mxr1+nd.mxlr2}),
			max({mx2,nd.mx2,mxr2,nd.mxl2,mx1+nd.mx1,mxr1+nd.mx1,mx1+nd.mxl1,mxr1+nd.mxl2,mxr2+nd.mxl1})
		};
	}
}tr[maxn*4];
void pushup(ll u)
{
	tr[u]=tr[u*2]+tr[u*2+1];
}
void build(ll u,ll l,ll r)
{
	if(l==r) return tr[u]={a[l],a[l],a[l],a[l],-inf,-inf,-inf,-inf},void();
	ll mid=(l+r)/2;
	build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll val)
{
	if(l==r) return tr[u]={val,val,val,val,-inf,-inf,-inf,-inf},void();
	ll mid=(l+r)/2;
	if(pos<=mid) modify(u*2,l,mid,pos,val);
	else modify(u*2+1,mid+1,r,pos,val);
	pushup(u);
}
node query(ll u,ll l,ll r,ll ql,ll qr)
{
	if(ql<=l&&r<=qr) return tr[u];
	ll mid=(l+r)/2;
	if(ql<=mid&&qr<=mid) return query(u*2,l,mid,ql,qr);
	if(ql>mid&&qr>mid) return query(u*2+1,mid+1,r,ql,qr);
	return query(u*2,l,mid,ql,qr)+query(u*2+1,mid+1,r,ql,qr);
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
			cin>>l>>r;
			node nd=query(1,1,n,l,r);
			cout<<max({0ll,nd.sum,nd.mxl1,nd.mxr1,nd.mx1,nd.mxlr2,nd.mxl2,nd.mxr2,nd.mx2})<<"\n";
		}
	}	
}
```
:::

---

