# AT_aalc001_l 数列間の swap

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_l

## 题目描述

给定长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$、$B=(B_1,B_2,\ldots,B_N)$ 和 $C=(C_1,C_2,\ldots,C_N)$。

需要处理 $Q$ 个操作。每个操作有以下 4 种类型之一：

- `1 l r`：对每个满足 $l\leq k\leq r$ 的整数 $k$，交换 $A_k$ 和 $B_k$ 的值。
- `2 l r`：对每个满足 $l\leq k\leq r$ 的整数 $k$，交换 $B_k$ 和 $C_k$ 的值。
- `3 l r`：对每个满足 $l\leq k\leq r$ 的整数 $k$，交换 $C_k$ 和 $A_k$ 的值。
- `4 i`：请输出满足 $i\leq j\leq N$ 且 $\displaystyle\sum_{k=i}^{j}A_k>0$ 的最小整数 $j$。如果不存在这样的 $j$，输出 $N+1$。

## 输入格式

输入从标准输入读取，格式如下：

$N\ Q\ A_1\ A_2\ \ldots\ A_N\ B_1\ B_2\ \ldots\ B_N\ C_1\ C_2\ \ldots\ C_N\\ \mathrm{query}_1\\ \mathrm{query}_2\\ \vdots\\ \mathrm{query}_Q$

每个操作之一，格式如下：

$1\ l\ r$

$2\ l\ r$

$3\ l\ r$

$4\ i$

## 输出格式

假设共有 $q$ 个类型为 $4$ 的操作。输出 $q$ 行，第 $j$ 行输出第 $j$ 个类型 $4$ 操作的答案。

## 样例

### 样例输入 #1

```text
5 7
3 -4 5 -2 1
-1 6 -3 4 -5
2 -7 1 8 -6
4 2
1 2 4
4 1
2 3 5
4 3
3 1 3
4 2
```

### 样例输出 #1

```text
3
1
4
4
```

### 样例输入 #2

```text
6 7
0 -3 3 -5 7 -2
-4 2 -1 0 5 -8
6 -2 0 4 -3 1
4 1
4 6
2 2 6
1 3 5
4 3
3 6 6
4 6
```

### 样例输出 #2

```text
5
7
4
7
```

## 提示

### 样例解释 1

对于第一个查询，$A_2=-4\leq 0$，且 $A_2+A_3=1>0$，所以输出 $3$。

接着进行第二个操作后，$A=(3,6,-3,4,1)$。

对于第三个查询，$A_1=3>0$，所以输出 $1$。

### 数据范围

- $1\leq N\leq 10^5$
- $1\leq Q\leq 10^5$
- $-10^9\leq A_i,B_i,C_i\leq 10^9$
- 对于类型 $1,2,3$ 的操作，$1\leq l\leq r\leq N$
- 对于类型 $4$ 的操作，$1\leq i\leq N$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_aalc001_l 数列間の swap

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-14 07:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2f9kbrca

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_l)。

区间交换，显然是需要用懒标记的，考虑怎么维护。

一个显然的想法是把这些区间交换全部放在一个 `queue` 里，看起来修改复杂度挺对的，但是由于开了 $4 \times 10^5$ 个 `queue` 导致[会被卡飞](https://atcoder.jp/contests/aalc001/submissions?f.Task=aalc001_l&f.LanguageName=&f.Status=&f.User=huashao_139)。

发现这些区间交换最多只有 $6$ 种状态，所以我们可以维护一个映射表示懒标记。  
就是说如果一个映射原本是 $\{0, 1, 2\}$，交换第 $0, 1$ 个序列，就相当于交换这个映射中下标位于 $0, 1$ 的值，这个就是好维护的了。

对于第四个条件，发现线段树二分即可。

好奇这题用 `queue` 能不能过。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 100010;

array <int, 3> a[N];
namespace Segment_Tree
{
	struct Tag
	{
		array <int, 3> Tra;
		inline array <int, 3> e () { return { 0, 1, 2 }; }
		
		inline friend bool operator == (const Tag &a, const Tag &b) { return a.Tra == b.Tra; }
		
		inline bool is_e () { return Tra == e(); }
		inline void set () { Tra = e(); }
	
		inline friend Tag operator + (const Tag &a, const Tag &b)
		{
			Tag T;
				for (int i = 0; i <= 2; i++)
				T.Tra[i] = a.Tra[b.Tra[i]];
			return T;
		}
	};
	struct Info
	{
		array <int, 3> Sum, Pre;
		inline friend Info operator + (const Info &a, const Tag &b)
		{
			Info T;
			for (int i = 0; i <= 2; i++)
				T.Sum[i] = a.Sum[b.Tra[i]], T.Pre[i] = a.Pre[b.Tra[i]];
			return T;
		}
		inline friend Info operator + (const Info &a, const Info &b)
		{
			Info T;
			for (int i = 0; i <= 2; i++)
				T.Sum[i] = a.Sum[i] + b.Sum[i], T.Pre[i] = max(a.Pre[i], a.Sum[i] + b.Pre[i]);
			return T;
		}
	};
	
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Sgt
	{
		int l, r; Info w; Tag tag;
		inline void push_tag (const Tag &_tag) { w = w + _tag, tag = tag + _tag; }
	} sgt[N * 4];
	
	inline void push_up (const int &u) { sgt[u].w = sgt[ls].w + sgt[rs].w; }
	inline void push_down (const int &u)
	{
		if (sgt[u].tag.is_e() == 0)
		{
			sgt[ls].push_tag(sgt[u].tag);
			sgt[rs].push_tag(sgt[u].tag);
			sgt[u].tag.set();
		}
	}
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u].l = l, sgt[u].r = r; sgt[u].tag.set();
		if (l == r)
		{
			for (int i = 0; i <= 2; i++)
			{
				sgt[u].w.Sum[i] = a[l][i];
				sgt[u].w.Pre[i] = max(a[l][i], 0ll);
			}
			sgt[u].tag.set();
			return ;
		}
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &l, const int &r, const Tag &tag)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) { sgt[u].push_tag(tag); return ; }
		push_down(u);
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (l <= mid) update(ls, l, r, tag);
		if (r > mid)  update(rs, l, r, tag);
		push_up(u);
	}
	inline Info query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) return sgt[u].w;
		push_down(u);
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (r <= mid) return query(ls, l, r);
		if (l > mid)  return query(rs, l, r);
		return query(ls, l, r) + query(rs, l, r);
	}
	
	inline int get_ans (const int &u, const int &lst, const int &T)
	{
		if (sgt[u].w.Pre[0] <= T) return -1;
		if (sgt[u].l == sgt[u].r) return sgt[u].l;
		push_down(u);
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (lst <= mid)
		{
			int Ans = get_ans(ls, lst, T);
			if (Ans != -1) return Ans;
		}
		return get_ans(rs, lst, T - sgt[ls].w.Sum[0]);
	}
}
using namespace Segment_Tree;

int n, q;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld %lld", &n, &q);
	for (int i = 0; i <= 2; i++)
		for (int j = 1; j <= n; j++)
			scanf("%lld", &a[j][i]);
	
	build(1, 1, n);
	while (q--)
	{
		int opt; scanf("%lld", &opt);
		if (opt == 1)
		{
			int l, r; scanf("%lld %lld", &l, &r);
			update(1, l, r, (Tag) {{ 1, 0, 2 }});
		}
		else if (opt == 2)
		{
			int l, r; scanf("%lld %lld", &l, &r);
			update(1, l, r, (Tag) {{ 0, 2, 1 }});
		}
		else if (opt == 3)
		{
			int l, r; scanf("%lld %lld", &l, &r);
			update(1, l, r, (Tag) {{ 2, 1, 0 }});
		}
		else
		{
			int x; scanf("%lld", &x);
			int Ans = get_ans(1, x, x == 1 ? 0 : query(1, 1, x - 1).Sum[0]);
			printf("%lld\n", Ans == -1 ? n + 1 : Ans);
		}
	}
	return 0;
}
```

:::

---

### 题解 2：题解：AT_aalc001_l 数列間の swap

- 作者：hu3141592（UID 1420939）
- 发布时间：2026-10-25 16:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s5setzfg

本题解少量（存疑）使用了deepseek修改格式以及润色，

---

### 思路

一般来说（联想比赛前几道题）容易想到维护区间和，二分寻找答案。

但是本题存在负值，导致前缀和并没有单调性。

可以发现，“数组区间和为正”等价于前缀和数组 $S$ 中，

$$
S_r>S_{l-1}
$$

检查区间 $[a,b]$ 内，是否存在 $r$ ，使得 $[l,r]$ 合法，即检查是否存在 $S_r$，使得 $S_r>S_{l-1}$ ，即 

$$\max\{S_a,S_{a+1},\ldots,S_b\}>S_{l-1}$$

所以用线段树维护前缀和的区间最大值，然后二分右端点即可。

难点在于区间交换两个数列后，如何维护前缀和。

---

### 交换的推导

假设交换 $X,Y$ 两个数列在 $[l,r]$ 上的值，交换前，前缀和分别为 $S_X,S_Y$。

记

$$
X_l=S_X[l-1],\quad X_r=S_X[r],\quad
Y_l=S_Y[l-1],\quad Y_r=S_Y[r]
$$

交换后：

对于 $i\in[l,r]$：

$$
S_X'[i]=S_Y[i]+X_l-Y_l
$$

$$
S_Y'[i]=S_X[i]+Y_l-X_l
$$

对于 $i>r$：

$$
S_X'[i]=S_X[i]+(Y_r-Y_l)-(X_r-X_l)
$$

$$
S_Y'[i]=S_Y[i]+(X_r-X_l)-(Y_r-Y_l)
$$

因此一次交换可以拆成：

1. 交换两棵线段树在 $[l,r]$ 内对应位置的值；
2. 对 $X$ 的 $[l,r]$ 加上 $X_l-Y_l$，对 $Y$ 的 $[l,r]$ 加上相反数；
3. 对 $X$ 的 $[r+1,n]$ 加上总变化量，对 $Y$ 的 $[r+1,n]$ 加上相反数。

线段树需要支持：

- 区间加；
- 区间最大值查询；
- 交换两棵线段树在某个区间上的对应子树。

写指针线段树会很好写（交换只需要交换指针），
交换子树时要注意先下传懒标记，否则子树的 `dat` 没有包含父节点的加法标记，或者之后下传到错误的对象，交换后会出错。

---

### 复杂度

- 每次交换：$O(\log N)$
- 每次查询：二分套线段树，$O(\log^2 N)$
- 空间：$O(N)$

总复杂度 $O(Q\log^2 N)$，可以通过。

---

### 代码

```cpp
#include <bits/stdc++.h>
#define qvq return 0
#define int long long
using namespace std ;

const int N = 1e6 + 10, mod = 998244353 ;

int n, a[N] ;

struct segtree
{
	segtree *ls, *rs, *fa ;
  //存父亲指针是为了交换时更新父亲的左/右儿子指针
	int l, r, mid, dat, adt ;
  // adt addtag 懒标记

	segtree( int x, int y )
	{
		fa = nullptr ;
		l = x, r = y ;
		mid = l + r >> 1 ;
		if( l != r )
			ls = new segtree( l, mid ),
			rs = new segtree( mid + 1, r ),
			dat = max( ls -> dat, rs -> dat ) ;
		else ls = rs = nullptr, dat = a[l] ;
	}


  // tagdown 懒标记下传
	void tgd( )
	{
		if( ls )
		{
			ls -> dat += adt ;
			rs -> dat += adt ;
			ls -> adt += adt ;
			rs -> adt += adt ;
		}
		adt = 0 ;
	}

	void add( int x, int y, int z )
	{
		if( x <= l && r <= y )
		{
			dat += z ;
			adt += z ;
			return ;
		}
		tgd() ;

		if( x <= mid )	ls -> add( x, y, z ) ;
		if( y > mid )	rs -> add( x, y, z ) ;

		dat = max( ls -> dat, rs -> dat ) ;
	}

	int get( int x, int y )
	{
		if( x <= l && r <= y )	return dat ;

		tgd() ;

		int ret = -1e18 ;
    //这里记得用负值

		if( x <= mid )	ret = max( ret, ls -> get( x, y ) ) ;
		if( y > mid )	ret = max( ret, rs -> get( x, y ) ) ;

		return ret ;
	}
}	*A, *B, *C ;

// 存父亲指针
void build( segtree* tr, segtree* fa )
{
	if( tr == nullptr )	return ;
	tr -> fa = fa ;
	build( tr -> ls, tr ) ;
	build( tr -> rs, tr ) ;
}

void swp( segtree* T1, segtree* T2, int l, int r )
{
	int L = T1 -> l, R = T1 -> r, mid = L + R >> 1 ;
	T1 -> tgd(), T2 -> tgd() ;
	if( l <= L && R <= r )
	{
		swap( T1, T2 ) ;
		swap( T1 -> fa, T2 -> fa ) ;
		if( T1 -> fa == nullptr )	return ;
		if( T1 -> fa -> r == T1 -> r )
			T1 -> fa -> rs = T1,
			T2 -> fa -> rs = T2 ;
		else
			T1 -> fa -> ls = T1,
			T2 -> fa -> ls = T2 ;
		return ;
	}
	if( l <= mid )	swp( T1 -> ls, T2 -> ls, l, r ) ;
	if( r > mid )	swp( T1 -> rs, T2 -> rs, l, r ) ;

	T1 -> dat = max( T1 -> ls -> dat, T1 -> rs -> dat ) ;
	T2 -> dat = max( T2 -> ls -> dat, T2 -> rs -> dat ) ;
}

signed main()
{
	// freopen( "test.in", "r", stdin ) ;
	// freopen( "test.out", "w", stdout ) ;

	ios_base::sync_with_stdio( false ) ;
	cin.tie( nullptr ), cout.tie( nullptr ) ;

	int qwq ;	cin >> n >> qwq ;

	for(int i=1; i<=n; i++)	cin >> a[i], a[i] = a[i] + a[i-1] ;
	A = new segtree( 0, n ) ;
	for(int i=1; i<=n; i++)	cin >> a[i], a[i] = a[i] + a[i-1] ;
	B = new segtree( 0, n ) ;
	for(int i=1; i<=n; i++)	cin >> a[i], a[i] = a[i] + a[i-1] ;
	C = new segtree( 0, n ) ;
  //我不会传数组指针（不嘻嘻）所以这里复用了一下a数组来搭建线段树（嘻嘻）

	build( A, nullptr ), build( B, nullptr ), build( C, nullptr ) ;
	
	while( qwq-- )
	{
		int op, l, r ;	cin >> op ;
		if( op != 4 )	cin >> l >> r ;
		if( !(--op) )
		{
			int Al = A -> get( l - 1, l - 1 ), 
				Ar = A -> get( r, r ),
				Bl = B -> get( l - 1, l - 1 ),
				Br = B -> get( r, r ) ;
			swp( A, B, l, r ) ;
			if( r < n )
				A -> add( r + 1, n, ( Br - Bl ) - ( Ar - Al ) ),
				B -> add( r + 1, n, ( Ar - Al ) - ( Br - Bl ) ) ;
			A -> add( l, r, Al - Bl ) ;
			B -> add( l, r, Bl - Al ) ;
		}
		else if( !(--op) )
		{
			int Bl = B -> get( l - 1, l - 1 ), 
				Br = B -> get( r, r ),
				Cl = C -> get( l - 1, l - 1 ),
				Cr = C -> get( r, r ) ;
			swp( B, C, l, r ) ;
			if( r < n )
				B -> add( r + 1, n, ( Cr - Cl ) - ( Br - Bl ) ),
				C -> add( r + 1, n, ( Br - Bl ) - ( Cr - Cl ) ) ;
			B -> add( l, r, Bl - Cl ) ;
			C -> add( l, r, Cl - Bl ) ;
		}
		else if( !(--op) )
		{
			int Al = A -> get( l - 1, l - 1 ), 
				Ar = A -> get( r, r ),
				Cl = C -> get( l - 1, l - 1 ),
				Cr = C -> get( r, r ) ;
			swp( A, C, l, r ) ;
			if( r < n )
				A -> add( r + 1, n, ( Cr - Cl ) - ( Ar - Al ) ),
				C -> add( r + 1, n, ( Ar - Al ) - ( Cr - Cl ) ) ;
			A -> add( l, r, Al - Cl ) ;
			C -> add( l, r, Cl - Al ) ;
		}
		else
		{
			int st ;	cin >> st ;
			l = st, r = n + 1 ;
			int w = A -> get( st - 1, st - 1 ) ;
			while( l < r )
			{
				int mid = l + r >> 1 ;
				if( A -> get( st, mid ) > w )	r = mid ;
				else							l = mid + 1 ;
			}
			cout << l << endl ;
		}
	}

	qvq ;
}
//  olD_mOwOn :)
/*
g++ -std=c++14 -w -O2 test.cpp -o test &&
( ./test < test.in > test.out )
*/
```

---

### 题解 3：AT_aalc001_l 题解

- 作者：albertting（UID 1024213）
- 发布时间：2026-10-14 19:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5dqy0vgu

### 评价

介于答辩和好题中间的状物。

### 做法

把同一个位置的三个值绑在一起方便维护。考虑懒标记维护交换关系，即一个原位置 $\to$ 新位置的映射。合并显然是好做的。对于一个节点的 apply 操作，显然直接把权值（和）按照懒标记记录内容交换即可。查询操作是线段树上二分，详见同一场的 C 题，只需要实现 $A$ 序列的查询即可。

### Code

```cpp
// Author: albertting
// Time: 2026/10/12 15:48:20
#include <bits/stdc++.h>
#define __Made return
#define in 0
#define China__ ;
#define ll long long
#define ld long double
#define lll __int128
#define pb push_back
#define uset unordered_set
#define umap unordered_map
using namespace std;

struct tag {
    array<int, 3> swp;
    tag operator+(const tag& o) const {
        return tag{swp[o.swp[0]], swp[o.swp[1]], swp[o.swp[2]]};
    };
    void operator+=(const tag& o) {
        *this = *this + o;
    }
};

struct node {
    array<ll, 3> vals;
    array<ll, 3> mx;

    node operator+(const node& o) const {
        node res{};
        for(int k = 0; k < 3; k++) {
            res.vals[k] = vals[k] + o.vals[k];
            res.mx[k] = max(mx[k], vals[k] + o.mx[k]);
        }
        return res;
    }
    node operator+(const tag& o) const {
        node res{};
        for(int k = 0; k < 3; k++) {
            res.vals[k] = vals[o.swp[k]];
            res.mx[k] = mx[o.swp[k]];
        }
        return res;
    }
    void operator+=(const node& o) {
        *this = *this + o;
    }
    void operator+=(const tag& o) {
        *this = *this + o;
    }
};

struct SegTree {
    using T = node;
    using Lazy = tag;

    int n;
    vector<T> tr;
    vector<Lazy> lazy;

public:
    SegTree(int _n = 0) { init(_n); }
    SegTree(vector<T> &a) { init((int)a.size() - 1); build(1, 1, n, a); }
    void build(vector<T> &a) { build(1, 1, n, a); }
    void update(int l, int r, Lazy k) { update(1, 1, n, l, r, k); }
    T query(int l, int r) { return query(1, 1, n, l, r); }

    int first_pos(int i) {
        ll base = 0;
        if(i > 1) base = query(1, i - 1).vals[0];

        return first_pos(1, 1, n, i, n, 0, base);
    }

private:
    void init(int _n) {
        n = _n;
        tr.assign(n << 2, {0, 0, 0, 0, 0, 0});
        lazy.assign(n << 2, Lazy{0, 1, 2});
    }

    void push_up(int u) {
        tr[u] = tr[u << 1] + tr[u << 1 | 1];
    }

    void push_down(int u, int l, int r) {
        int mid = (l + r) >> 1;
        apply(u << 1, l, mid, lazy[u]);
        apply(u << 1 | 1, mid + 1, r, lazy[u]);
        lazy[u] = {0, 1, 2};
    }

    void apply(int u, int l, int r, Lazy k) {
        tr[u] += k;
        lazy[u] += k;
    }

    void build(int u, int l, int r, vector<T> &a) {
        if(l == r) {
            tr[u] = a[l];
            return;
        }
        int mid = (l + r) >> 1;
        build(u << 1, l, mid, a);
        build(u << 1 | 1, mid + 1, r, a);
        push_up(u);
    }

    void update(int u, int l, int r, int L, int R, Lazy k) {
        if(L <= l && r <= R) {
            apply(u, l, r, k);
            return;
        }
        push_down(u, l, r);
        int mid = (l + r) >> 1;
        if(L <= mid) update(u << 1, l, mid, L, R, k);
        if(R > mid) update(u << 1 | 1, mid + 1, r, L, R, k);
        push_up(u);
    }

    T query(int u, int l, int r, int L, int R) {
        if(L <= l && r <= R) return tr[u];
        push_down(u, l, r);
        int mid = (l + r) >> 1;

        T res = T{0, 0, 0};
        if(L <= mid) res += query(u << 1, l, mid, L, R);
        if(R > mid) res += query(u << 1 | 1, mid + 1, r, L, R);
        return res;
    }

    int first_pos(int u, int l, int r, int L, int R, ll before, ll base) {
        if(r < L || l > R) return n + 1;
        if(before + tr[u].mx[0] <= base) return n + 1;
        if(l == r) return l;
        push_down(u, l, r);
        int mid = (l + r) >> 1;
        int ans = first_pos(u << 1, l, mid, L, R, before, base);
        if(ans != n + 1) return ans;
        return first_pos(u << 1 | 1, mid + 1, r, L, R,
                         before + tr[u << 1].vals[0], base);
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);
    
    int n, q;
    cin >> n >> q;

    vector<node> a(n + 1);
    for(int i = 1; i <= n; i++) cin >> a[i].vals[0];
    for(int i = 1; i <= n; i++) cin >> a[i].vals[1];
    for(int i = 1; i <= n; i++) cin >> a[i].vals[2];
    for(int i = 1; i <= n; i++) a[i].mx = a[i].vals;
    SegTree tr(a);

    while(q--) {
        int op;
        cin >> op;
        if(op <= 3) {
            int l, r;
            cin >> l >> r;
            tag t;
            if(op == 1) t = tag{{1, 0, 2}};
            else if(op == 2) t = tag{{0, 2, 1}};
            else t = tag{{2, 1, 0}};
            tr.update(l, r, t);
        } else {
            int i;
            cin >> i;
            cout << tr.first_pos(i) << '\n';
        }
    }
    __Made in China__
}

```

---

