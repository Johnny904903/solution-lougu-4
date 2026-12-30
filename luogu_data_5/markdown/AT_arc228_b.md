# AT_arc228_b [ARC228B] Minimize Topological Order

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 线段树, 单调栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc228_b

## 题目描述

给定一个长度为 $N$ 的排列 $P = (P_1, P_2, \dots, P_N)$，其为 $1$ 到 $N$ 的一个排列，以及一个长度为 $N$ 的正整数序列 $A = (A_1, A_2, \dots, A_N)$。

对于一个有 $N$ 个顶点、顶点编号为 $1$ 到 $N$ 的有根树 $T$，定义 $f(T)$ 如下。

> 对于所有 $1$ 到 $N$ 的排列 $Q = (Q_1, Q_2, \dots, Q_N)$，如果满足以下条件，则称 $Q$ 是一个**好排列**。
>
> - 对于根以外的每个顶点 $v$，令其父节点为 $u$，在 $Q$ 中 $u$ 必须出现在 $v$ 之前。
>
> 定义 $f(T)$ 为所有**好排列**中字典序最小的排列。

并且，定义有根树 $T$ 的代价为 $\sum_{i=1}^{N} A_i c_i^2$，其中 $c_i$ 表示节点 $i$ 在 $T$ 中的子节点数量。

请你求出满足 $f(T) = P$ 的有根树 $T$ 的最小代价。

## 输入格式

输入从标准输入给出，格式如下：

> $N$  
> $P_1\ P_2\ \dots\ P_N$  
> $A_1\ A_2\ \dots\ A_N$

## 输出格式

输出满足条件的树的最小代价。

## 样例

### 样例输入 #1

```text
3
1 2 3
1 2 1
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
5
3 1 5 2 4
4 1 1 2 1
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
10
8 4 7 9 1 3 2 10 6 5
816977 838423 186050 232610 582528 327642 432740 420943 194307 966417
```

### 样例输出 #3

```text
3901780
```

## 提示

## 样例解释 1

满足条件的树 $T$ 有如下两种，它们都以顶点 $1$ 为根。

$T_1$ 的代价为 $1 \times 2^2 + 2 \times 0^2 + 1 \times 0^2 = 4$，$T_2$ 的代价为 $1 \times 1^2 + 2 \times 1^2 + 1 \times 0^2 = 3$，因此最小代价是 $3$。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc228_b/cf9300e56ac01dae51920457d36a2acbd06c61d04710bd961f2f72bc3a1126fe.png)

## 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $P$ 是 $1$ 到 $N$ 的一个排列。
- $1 \leq A_i \leq 10^6$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：ARC228B 题解

- 作者：Register_int（UID 406941）
- 发布时间：2026-08-30 21:43
- 点赞：27
- 原文链接：https://www.luogu.com.cn/article/umja1juc

*800 放 B，ARC 你这辈子有了。

先刻画一下这个字典序最小的拓扑序对树结构的限制。对于一个 $i$，找出其左侧最近的 $j$ 满足 $p_i<p_j$，那么 $i$ 的父亲必须在 $[j,i)$ 区间内。否则完全能先取 $i$ 再取 $j$ 得到更优的拓扑序。容易发现这个条件也是充要的。于是问题转化为；有 $n-1$ 个区间，在每个区间内选一个位置 $+1$，设 $c_i$ 为第 $i$ 个位置的值，最小化 $\sum a_ic_i^2$。

进一步观察可以发现，这 $n-1$ 个区间，两两要么不交要么包含。这意味着大区间的选点范围一定囊括了小区间，因此直接从左往右贪心，选择增量最小的那个点即可。用线段树维护，时间复杂度 $\mathcal{O}(n\log n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;
typedef pair<ll, int> pli;

const int MAXN = 2e5 + 10;
const ll inf = 1e18;

int n, p[MAXN], a[MAXN]; 

pli t[MAXN << 2]; int len;

inline void pushup(int p) { t[p] = min(t[p << 1], t[p << 1 | 1]); }

inline 
void build() {
	for (len = 1; len < n; len <<= 1);
	for (int i = 0; i < len << 1; i++) t[i] = make_pair(inf, -1);
	for (int i = 1; i < n; i++) t[len + i] = make_pair(a[p[i]], i);
	for (int i = len; i; i--) pushup(i);
}

inline 
void modify(int k, pli x) {
	t[k += len] = x;
	for (k >>= 1; k; k >>= 1) pushup(k);
}

inline 
pli ask(int l, int r) {
	pli res{ inf, -1 };
	for (l += len - 1, r += len + 1; l ^ r ^ 1; l >>= 1, r >>= 1) {
		if (~l & 1) res = min(res, t[l ^ 1]);
		if (r & 1) res = min(res, t[r ^ 1]);
	}
	return res;
}

int l[MAXN], c[MAXN];

int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) scanf("%d", &p[i]);
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
	{
		static int s[MAXN], tp = 0; *s = 1;
		for (int i = 1; i <= n; i++) {
			for (; tp && p[s[tp]] < p[i]; --tp);
			l[i] = s[tp], s[++tp] = i;
		}
	}
	ll ans = 0; build();
	for (int i = 2; i <= n; i++) {
		pli tmp = ask(l[i], i - 1);
		ans += tmp.first; int k = tmp.second;
		modify(k, make_pair((ll)a[p[k]] * (++c[k] << 1 | 1), k));
	}
	printf("%lld", ans);
}
```

---

### 题解 2：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：wmq2012（UID 788825）
- 发布时间：2026-08-31 21:22
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/e1mt1pv9

题目大意
----

给定一个排列 $P$，和一个数组 $A$。  
对于一棵有根树 $T$，定义好排列为满足所有父子约束的拓扑序，即父节点必须在子节点之前出现。  
所有好排列中字典序最小的记为 $f(T)$。  
现在要找到所有 $f(T) = P$ 的有根树 $T$，并输出代价的最小值。  
代价定义为求和，所有点的儿子个数的平方乘以 $A_i$。

思路
----

**核心思路：** 按照 $P$ 的顺序**考虑每一个点，贪心地让它挂在代价最小的位置下面当儿子。**

+ 根节点一定是 $P_1$。  
> 因为根节点没有父亲，所以它一定是第一个输出，也就是 $P_1$。

+  每个节点的父亲位置的范围。  
对每一个节点，它能挂的范围是在它前面第一个比它大的数到它的前一个。  
   若我们现在考虑到的点是 $P_u$，$P_u$ 的**前面第一个** $P_v > P_u$ 的下标 $v$ ($v < u$)，那么现在 $u$ 的父亲只能是 $[v, u - 1]$。  
   右边界的范围是显然正确的，因为这样就保证了对于好的序列的限制（所选取的父亲一定在这个点之前出现）。  
   
   关于左边界的范围：因为我们如果把 $P_u$ 这个点挂到了 $P_v$ 的子树外，那么我们扫到一个时候，因为 $P_u < P_v$，会优先去选择 $P_u$ 的方向，实际上 $v < u$，我们应该需要先选 $P_v$，所以为了避免这种情况，$P_u$，$P_v$，就一定要有祖孙关系制约或者来说至少不让它抢在 $P_v$ 前面输出。  
   
   反过来，如果现在 $P_v < P_u$，那么 $P_u$ 继续挂到 $P_v$ 的上面的点的儿子并没有影响，因为现在如果 $P_u$ 和 $P_v$ 做兄弟，那也会先去选 $P_v$。  

::::info[准确解释]
若将 $P_u$ 挂在 $P_v$ 之前的某个节点下面，那么 $P_u$ 的父亲会先于 $P_v$ 输出，这会导致 $P_u$ 变为可用状态时，$P_v$ 还没有输出，字典序就会选 $u$。我们限制 $u$ 的选取范围不超过 $v$，就保证了 $P_u$ 至少不会抢在 $P_v$ 前面输出。
::::

+  接下来每一个点就只需要选它能挂到的点，并且找挂的最小代价。

实现
----

+  对于每一个下标 $i$，我们找到 $P_i$ 这个点的父亲范围 $[q_i, i - 1]$，这个用单调栈就行了。  
+  对于一个下标 $i$，如果 $P_i$ 已经有 $c_i$ 个儿子，那么再增加一个儿子的代价就是  
$$A_{P_i}((c_i + 1) ^ 2 - c_i ^ 2) = A_{P_i}(2c_i + 1)$$  
这个我们顺序扫过去，线段树查询区间内代价最小的点，把当前点送过去当儿子。  
单点修改这个点的儿子数量更新它的代价。  
同时加入这个当前点的代价，它的儿子数量为 $0$。

+ **注意**：先查询 $i$，后加入 $i$，因为 $i$ 不能作为自己的父亲。

+ 总时间复杂度 $O(N \log N)$。

代码
----

::::success[$\text{code}$]
```cpp
#include<bits/stdc++.h>
#define int long long
#define fore(i, a, b) for( int i = (a); i <= (b); ++ i)
#define repe(i, a, b) for( int i = (a); i >= (b); -- i)
using namespace std;
const int N = 2e5 + 10;
int n, h[N], A[N];
int a[N];
int c[N];
int ans;
int q[N];
int st[N], top;
inline int ls(int p) {
	return (p << 1);
}
inline int rs(int p) {
	return ((p << 1) | 1);
}
struct Segtr{
	int t[N << 2], g[N << 2];
	void pushup(int p) {
		t[p] = min(t[ls(p)], t[rs(p)]);
		if(t[ls(p)] < t[rs(p)]) g[p] = g[ls(p)];
		else g[p] = g[rs(p)];
	}
	void modify(int p,int l,int r,int pos,int val) {
		if(l == r) {
			t[p] = val;
			g[p] = pos;
			return;
		}
		int mid = (l + r) >> 1;
		if(pos <= mid) modify(ls(p), l, mid, pos, val);
		else modify(rs(p), mid + 1, r, pos, val);
		pushup(p);
	}
	pair<int,int> query(int p,int l,int r,int L,int R) {
		if(L <= l && r <= R) {
			return {t[p], g[p]};
		}
		int mid = (l + r) >> 1;
		pair<int,int> res = {1e18, 0};
		if(L <= mid) {
			pair<int,int> tmp = query(ls(p), l, mid, L, R);
			if(tmp.first< res.first) res = tmp;
		}
		if(R >= mid + 1) {
			pair<int,int> tmp = query(rs(p), mid + 1, r, L, R);
			if(tmp.first < res.first) res = tmp;
		}
		return res;
	}
	void build(int p,int l,int r) {
		if(l == r) {
			t[p] = 1e18;
			g[p] = 0;
			return;
		}
		int mid = (l + r) >> 1;
		build(ls(p), l, mid);
		build(rs(p), mid + 1, r);
		pushup(p);
	}
}T;
signed main()
{
	ios::sync_with_stdio(false);
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	cin >> n;
	fore(i, 1, n) cin >> h[i];
	fore(i, 1, n) cin >> a[i];
	fore(i, 1, n) {
		A[i] = a[h[i]];
	}
	h[0] = 1e18;
	st[++ top] = 0;
	fore(i, 1, n) {
		while(top > 0 && h[i] > h[st[top]]) top --;
		q[i] = st[top];
		if(q[i] == 0) q[i] = 1;
		st[++ top] = i;
	}
	T.build(1, 1, n);
	T.modify(1, 1, n, 1, A[1] * (2 * c[1] + 1));
//	cout << "Q :";
//	fore(i, 1, n) cout << q[i] << ' ';
//	cout << '\n';
	fore(i, 2, n) {
		pair<int,int> res = T.query(1, 1, n, q[i], i - 1);
//		cout << "Res :";
//		cout << res.first << ' ' << res.second << '\n';
		ans = ans + res.first;
		int p = res.second;
		c[p] ++;
		T.modify(1, 1, n, p, A[p] * (2 * c[p] + 1));
		T.modify(1, 1, n, i, A[i] * (2 * c[i] + 1));
	}
	cout << ans << '\n';
	return 0;
}

---

### 题解 3：Delicious Problem: AT_arc228_b

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-10-21 14:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/03l58pju

标有 Delicious Problem 标号的题目将有 Hint 题解。这种题目适合一步步品尝。

:::info[Hint 1]
如果没有字典序的要求，那么对于给定的序列，你能否给出一个构造 $T$ 的方式，使得当前序列是其代价最小的序列？（仔细理解一下这个问题）
:::

:::success[Answer 1]
这当然可以了。

首先根节点不用说。对于每个非根节点 $v$，考虑怎样的代价最小。设 $v$ 的父亲为 $u$，原来 $u$ 的孩子个数为 $c_u$，则新增代价为 $a_u(c_u+1)^2 - a_uc_u^2=a_u(2c_u+1)$，只需要找到 $a_u(2c_u+1)$ 最小的点即可。

:::

:::info[Hint 2]
考虑一下，如果加入了字典序的要求，会有什么变化？
:::

:::success[Answer 2]
设当前遍历到 $p_i$。考虑任意的 $p_j(j>i)$。如果 $p_j > p_i$，那么没什么影响，可能是字典序导致的。但是如果 $p_j < p_i$，那就说明 $p_j$ 受到了前面某个节点 $p_k$ 的约束（不一定是 $p_i$），也即 $p_j$ 在 $p_k$ 的子树内，使其无法往前。显然，$p_j$ 只会受到最大的 $k<j$ 且 $p_k > p_j$ 的节点的约束，因为更前面的节点无法说明一定是它导致的逆序。

于是 $p_j$ 的父亲在排列中的编号就不能小于 $k$，也即 $f_{p_j} \in \{p_k,p_{k+1},\cdots,p_{j-1}\}$。
:::


:::info[Hint 3]
怎么把前两个 Hint 提供的信息结合起来？
:::

:::success[Answer 3]
你会发现 $p_j$ 父亲的取值是在 $p$ 的一个区间里的，那直接用线段树维护区间最小值及其标号，并进行更新就可以了。
:::

:::success[Code]
```cpp
#include <iostream>
#define N 200005
using namespace std;

typedef long long ll;

ll n, p[N], a[N], c[N], top;

ll st[N];

struct node {
	ll l, r, minn, mink;
}b[N << 2];

void push_up(ll x) {
	b[x].minn = min(b[x << 1].minn, b[x << 1 | 1].minn);
	if(b[x << 1].minn < b[x << 1 | 1].minn) b[x].mink = b[x << 1].mink;
	else b[x].mink = b[x << 1 | 1].mink;
}

void build(ll l, ll r, ll x) {
	b[x].l = l, b[x].r = r;
	if(l == r) {
		b[x].minn = a[p[l]];
		b[x].mink = l;
		return;
	}
	ll mid = (l + r) >> 1;
	build(l, mid, x << 1);
	build(mid + 1, r, x << 1 | 1);
	push_up(x);
}

void change(ll id, ll k, ll x) {
	if(b[x].l > id || b[x].r < id) return;
	if(b[x].l == b[x].r) {
		b[x].minn = k;
		return;
	}
	change(id, k, x << 1);
	change(id, k, x << 1 | 1);
	push_up(x);
}

pair <int, int> query(ll l, ll r, ll x) {
	if(b[x].l >= l && b[x].r <= r) return make_pair(b[x].minn, b[x].mink);
	ll mid = (b[x].l + b[x].r) >> 1;
	if(r <= mid) return query(l, r, x << 1);
	else if(l > mid) return query(l, r, x << 1 | 1);
	else {
		pair <int, int> lx = query(l, r, x << 1), rx = query(l, r, x << 1 | 1), nx;
		nx.first = min(lx.first, rx.first);
		if(lx.first < rx.first) nx.second = lx.second;
		else nx.second = rx.second;
		return nx;
	} 
}

int main() {
	cin >> n;
	for(ll i = 1; i <= n; i++) cin >> p[i];
	for(ll i = 1; i <= n; i++) cin >> a[i];
	build(1, n, 1);
	st[++top] = 1;
	ll ans = 0;
	for(ll i = 2; i <= n; i++) {
		ll cs = 1;
		while(top && p[st[top]] < p[i]) top--;
		if(top) cs = st[top];
		st[++top] = i;
		pair <int, int> sr = query(cs, i - 1, 1);
		ans += sr.first;
		ll t = sr.second;
		c[p[t]]++;
		change(t, a[p[t]] * (2 * c[p[t]] + 1), 1);
	}
	cout << ans;
}

```
:::

---

### 题解 4：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：KaedeTwilight（UID 1037841）
- 发布时间：2026-10-21 10:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/m8p9dkb7

# solution
首先我们可以刻画一下题目的限制。相当于 $\forall i$，如果想要作为子节点连向 $j$，需要 $\max_{j<k<i} p_{k}<p_{i}$。

刻画完就好做了吧（事实上我在上一步卡了很久进行了要么不充分要么不必要的刻画）。我们不妨单调栈求出父节点可以选择的区间，然后从中选择最小的，还需要更新选择的代价 $a_{i}(2c_{i}+1)$。由于需要区间查最值和单点改，使用线段树即可。

补充一下每次选最小值的正确性。发现后面的位置的选择区间要么与当前值的选择区间不交，要么包含当前的区间，所以直接选当前最优解不劣。

时间 $O(n\log n)$，空间 $O(n)$。

# code
```cpp
#include<bits/stdc++.h>
#define int long long
#define mid ((l+r)>>1)
using namespace std;
const int N=1000000;
int n,p[N],a[N],c[N],ans=0,ll[N];
vector<int> v[N];
stack<int> s;
struct SGT
{
	int tree[N],w[N];
	void build(int x,int l,int r)
	{
		if(l==r)
		{
			w[x]=l;
			tree[x]=a[p[l]];
			return;
		}
		build(x*2,l,mid);
		build(x*2+1,mid+1,r);
		if(tree[x*2]<tree[x*2+1])
		{
			w[x]=w[x*2],tree[x]=tree[x*2];
		}
		else
		{
			w[x]=w[x*2+1],tree[x]=tree[x*2+1];
		}
		return;
	}
	void update(int x,int l,int r,int qp,int op)
	{
		if(l==r)
		{
			tree[x]=op;
			return;
		}
		if(qp<=mid)
		{
			update(x*2,l,mid,qp,op);
		}
		else
		{
			update(x*2+1,mid+1,r,qp,op);
		}
		if(tree[x*2]<tree[x*2+1])
		{
			w[x]=w[x*2],tree[x]=tree[x*2];
		}
		else
		{
			w[x]=w[x*2+1],tree[x]=tree[x*2+1];
		}
		return;
	}
	pair<int,int> query(int x,int l,int r,int ql,int qr)
	{
		if(ql<=l&&qr>=r)
		{
			return make_pair(tree[x],w[x]);
		}
		pair<int,int> res=make_pair(1e9,0);
		if(ql<=mid)
		{
			res=query(x*2,l,mid,ql,qr);
		}
		if(qr>mid)
		{
			res=min(res,query(x*2+1,mid+1,r,ql,qr));
		}
		return res;
	}
}S;
signed main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>p[i];
	}
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
	}
	//我们单调栈求出可以连的范围，然后怎么办，一定要线段树吗 
	for(int i=n;i>=1;i--)
	{
		while(!s.empty()&&p[s.top()]<p[i])
		{
			ll[s.top()]=i;
			s.pop();
		}
		s.push(i);
	}
	S.build(1,1,n);
	for(int i=2;i<=n;i++)
	{
        if(!ll[i])
        {
            ll[i]=1;
        }
		pair<int,int> g=S.query(1,1,n,ll[i],i-1);
		ans+=g.first;
		c[p[g.second]]++;
		S.update(1,1,n,g.second,a[p[g.second]]*(2*c[p[g.second]]+1));
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 5：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-10-09 18:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/835iuipa

我们去考虑把节点按照它们在 $p$ 中的顺序一个一个插进去。

设我们当前插入的节点为 $i$，已经插入的数值最大的节点（根节点除外）为 $j$，如果树是独根树则 $j=0$。

分两种情况：

1. 如果 $j \lt i$，那么 $i$ 可以随便插入，结束。
2. 否则，$i$ 必须插入到 $j$ 的子树当中，否则 $i$ 必然比 $j$ 先出现，就矛盾了，然后我们在 $j$ 的子树中递归地去考虑这个事情。

然后你就会发现这个东西可以用一个单调栈去维护，我们下一步要决定到底插入在哪。

贪心地插入肯定不劣，我们可以用一个可并堆去求插入点。

由于我不会可并堆，在这里我直接用普通的二叉堆启发式合并，然后用 `make_heap` 优化了一下。

时间复杂度 $\mathcal{O}(n \log^{2} n)$，不过由于卡不满而且常数很小，跑得飞快，手写可并堆或者用 `__gnu_pbds::priority_queue` 是 $\mathcal{O}(n \log n)$。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned;

using i128 = __int128;
using u128 = unsigned __int128;

mt19937_64 mrand((u64)random_device{}() << 32 ^ random_device{}() ^
	chrono::high_resolution_clock::now().time_since_epoch().count());
template<class T = i64,class T2>T rnd(T l,T2 r){
return uniform_int_distribution<T>(l,r)(mrand);}

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int n;
	cin >> n;

	vector<int> p(n + 1),a(n + 1),c(n + 1,1);

	for (int i = 1;i <= n;i++) cin >> p[i];
	for (int i = 1;i <= n;i++) cin >> a[i];

	vector<int> stk = {p[1]};
	vector<vector<int>> stk2 = {{p[1]}};

	auto cmp = [&](int x,int y){return a[x] * 1LL * c[x] > a[y] * 1LL * c[y];};

	auto merge = [&](vector<int> &x,vector<int> &y){
		int n = x.size(),m = y.size();

		if (n + m <= min(n,m) * __lg(n + m)){
			x.insert(x.end(),y.begin(),y.end());
			make_heap(x.begin(),x.end(),cmp);
		}else if (n >= m)
			for (auto i:y) x.push_back(i),push_heap(x.begin(),x.end(),cmp);
		else{
			swap(x,y);
			for (auto i:y) x.push_back(i),push_heap(x.begin(),x.end(),cmp);
		}

//		y.clear();
	};

	i64 ans = 0;

	for (int i = 2;i <= n;i++){
		int x = p[i];
		for (;stk.size() > 1&&stk.back() < x;){
			merge(stk2[stk.size() - 2],stk2.back());
			stk2.pop_back();
			stk.pop_back();
		}
		int id = stk2.back().front();
/*		for (auto i:stk2){
			cout << "[";
			for (auto j:i) cout << j << ' ';
			cout << "]\n";
		}
		cout << x << '\n';//*/
		ans += a[id] * 1LL * c[id];
		pop_heap(stk2.back().begin(),stk2.back().end(),cmp);
		c[id] += 2;
		push_heap(stk2.back().begin(),stk2.back().end(),cmp);
		stk.push_back(x);
		stk2.push_back({x});
	}

	cout << ans << '\n';
}
```

---

### 题解 6：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-08-31 13:22
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/2enb9exq

呈现我考场上的思考过程，希望有所帮助。

首先我们肯定要尝试研究一下 $P$ 有哪些性质以方便我们做题，不然啥都做不了。

$P$ 中有两个限制：

- 父亲结点在 $P$ 中必须位于儿子结点的前面。
- 字典序最小。

我们往这棵树中不断将 $P$ 中的结点加进树里，考虑一下点 $P_i$ 能挂在哪。为了满足限制一，$P_i$ 可以挂在某个结点的下面当儿子。但是是可以随便乱挂的吗？显然不是的，还要满足限制二。

如果 $P_i$ 比当前树中每个结点都大那么确实是随便乱挂的，因为不管怎么挂 $P_i$ 都确实是 $P$ 中前 $i$ 个结点最后被遍历到的。但如果 $P_i$ 前面有比它大的呢？我们考虑 $i$ 之前第一个比 $P_i$ 大的结点记作 $P_j$，如果 $P_i$ 位于 $P_j$ 的子树中，根据前面的分析同理可得是想挂哪就挂哪的。但如果 $P_i$ 不在 $P_j$ 的子树中，构造 $P$ 序列的过程中 $P_i$ 就一定比 $P_j$ 更先遍历到（使用反证法，想一想为什么），也就不满足字典序最小限制了！当然也可以理解成不满足 $i > j$ 的限制了。综上，$P_i$ 必须挂在 $P_j$ 子树中任意一个结点下当儿子。

:::info[关于如果 $P_i$ 不在 $P_j$ 的子树中，$P_i$ 就一定比 $P_j$ 更先遍历到的证明]
反证法，假设 $P_i$ 晚于 $P_j$ 被遍历。

我们考虑一下如果这棵树已知，要怎么构造出 $P$ 序列，相当于对这棵树拓扑排序（把无向边改造成父亲向儿子的有向边），并每次从队列里取编号最小的结点扩展（其实就是把队列改成小根堆）。

因此我们假设当前扩展到了 $P_j$，由于 $P_j > P_i$，那么 $P_i$ 一定还没有被扩展且入度不为 $0$，我们从 $P_i$ 开始一直跳父亲跳到一个入度为 $0$ 的结点记作 $P_k$。

显然 $P_k > P_j$，又因为 $P_j > P_i$ 故 $P_k > P_i$，因此 $P_k$ 也是在 $i$ 前面并且比 $P_i$ 大的元素。但是在当前拓扑图中，$P_k$ 要晚于 $P_j$ 访问（当前正要扩展 $P_j$），这与 $P_j$ 是 $i$ 之前第一个比 $P_i$ 大的结点矛盾。

:::

$P_j$ 可以使用单调栈求出。

那么，我们应该挂在哪里最优呢？假如我们将 $P_i$ 挂在某个结点 $u$ 下，而 $u$ 当前的儿子数量为 $c_u$，那么增加的代价就是 $A_u \times ((c_u + 1)^2 - c_u^2) = A_u \times (2 \times c_u + 1)$。按照这个维护一个小根堆即可。

诶问题又来了，我怎么保证小根堆里都是 $P_j$ 子树中的结点呢？我们可以这样考虑：我们对单调栈中每个结点都开一个堆，维护自己的子树中的结点**并除掉单调栈中下一个元素的子树中的结点**（如果有下一个元素的话）。然后每次找 $P_j$ 的时候有一个把 $< P_i$ 的 $P_k$ 弹掉的过程，这个时候把 $P_k$ 的堆往单调栈中前一个元素合并，那么到最后，以 $P_j$ 为根的子树中所有结点就都在 $P_j$ 的堆里了。最后新增只有一个元素的堆，代表以 $P_i$ 为根的子树。

如果使用优先队列启发式合并，复杂度 $O(n \log^2 n)$。如果你使用可并堆应该可以做到 $O(n \log n)$，但是显然前者更好写，所以我考场上选择了前者。

[code & submission](https://atcoder.jp/contests/arc228/submissions/78850974)

---

### 题解 7：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：liumuyunG2028（UID 1283971）
- 发布时间：2026-10-21 11:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qr199u53

简单题

~~注意到是子节点不是子树~~

考虑对于点 $i$ 父亲的范围，显然如果有 $p_j > p_i$ 且 $j < i$，那么只能在 $[j,i)$ 中取，然后就没其他限制了。

因为每个点能取得区间要么包含前一个点的区间，要么和前一个不交，那么要么前一个能取的自己也能取，要么全部都不能取，所以不会存在前面取一个次优的，会使答案变小，所以线段树维护贪心取最小就做完了。

```cpp
#include<bits/stdc++.h>
#define llo long long
#define ls (x<<1)
#define rs (x<<1|1)
#define mid ((L+R)>>1)
using namespace std;
const int N=2e5+5;
struct Tree{
	int c;llo val;int id;
}tr[N<<2];
int a[N],p[N],n,la[N];
void push_up(int x){
	if(tr[ls].val<tr[rs].val) tr[x]=tr[ls];
	else tr[x]=tr[rs];
}
void build(int x,int L,int R){
	if(L==R) return tr[x]={1,a[p[L]],L},void();
	build(ls,L,mid),build(rs,mid+1,R);
	push_up(x);
}
void update(int x,int L,int R,int pos){
	if(L==R) return tr[x].c++,tr[x].val=(tr[x].c*2-1)*a[p[L]],void();
	pos<=mid?update(ls,L,mid,pos):update(rs,mid+1,R,pos);
	push_up(x);
}
Tree query(int x,int L,int R,int l,int r){
	if(l<=L&&R<=r) return tr[x];
	if(l>mid) return query(rs,mid+1,R,l,r);
	if(r<=mid) return query(ls,L,mid,l,r);
	Tree ll=query(rs,mid+1,R,l,r),rr=query(ls,L,mid,l,r);
	if(ll.val<rr.val) return ll;
	return rr;
}
stack<int> s;
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++) cin>>p[i];
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=1;i<=n;i++){
		while(!s.empty()&&p[s.top()]<p[i]) s.pop();
		if(!s.empty()) la[i]=s.top();
		else la[i]=1;
		s.push(i);
	}
	build(1,1,n);
	llo ans=0;
	for(int i=2;i<=n;i++){
		Tree t=query(1,1,n,la[i],i-1);
		ans+=t.val;
		update(1,1,n,t.id);
	}
	cout<<ans<<"\n";
}
```

---

### 题解 8：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：ty_mxzhn（UID 768195）
- 发布时间：2026-09-08 08:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6qo5rdgp

[题目链接](https://www.luogu.com.cn/problem/AT_arc228_b)。

从前往后做不好做，考虑从后往前做。

发现当 $x$ 加入时，$y,z<x$ 这些数必须成为 $x$ 的儿子。而 $w,v>x$ 这些数可以成为 $x$ 的儿子。感性理解一下。

由上面可得：假设 $P_j>P_i$，$j<i$，且 $j$ 最大，那么 $j\le\mathrm{fa}_i<i$。

若连边 $i\to j$，构成一棵树。每个点的 $\mathrm{fa}_i$ 从它的父亲，比它早的儿子的整个子树里取。

仍然不直观。考虑 dp。设 $u$ 的第 $i$ 个儿子是 $v_i$，第 $i$ 个儿子的决策范围是 $S_i$。

若 $i>1$，$S_i=S_{i-1}\cup \mathrm{subtree}(v_{i-1})$。$S_1=\{u\}$。

那我们设 $g_{v_i}(x)$ 表示在 $v_i$ 作为 $u$ 的第 $i$ 个儿子时，整个 $S_i$ 被 $x$ 个后面的点认爹。

设 $f_{u}(x)$ 表示整个子树被 $x$ 个后面的点认爹。

转移：

$$
g_{v_i}(x)=\min_{t=0}^xg_{v_{i-1}}(t+1)+f_{v_{i-1}}(x-t)
$$

归纳证明 $f_{u},g_{v_i}$ 都是凸函数，相当于把差分数组丢掉第一项再归并。

这是什么意思？其实就是从前往后贪心选，每次找增量最小的位置！暴力 $O(n^2)$，用线段树优化做到 $O(n\log n)$。

我知道这个绕了很大一圈，但是这个对于 OI 选手来讲应该算比较好的证明。没有用到凸函数性质的证明不一定严谨。

---

### 题解 9：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：mkrsi（UID 1499743）
- 发布时间：2026-08-31 23:34
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xqbcj91l

可恶场上95min才过。

建议评蓝。

讲一下场上想的思路。

## Solution

首先，$P$ 如果得是 $T$ 的好序列，那么对于任何 $P_i$ ，只需要将其作为子节点加入 $T$ ，其父结点为 $P_1,P_2,...,P_{i-1}$ 中的某个节点，证明显然。

接下来考虑怎么满足字典序。

记 $g_i=\max\limits_{1\leq j < i,P_j>P_i}j$ ，即在 $P_i$ 前且大于 $P_i$ 且离 $P_i$ 最近的 $P_j$ 。

则 $P_i$ 必须处于 $g_i$ 的子树内，否则一定违反了字典序最小。

否则因为要使字典序最小，所以用 $T$ 构造出好序列时一定会选择节点编号最小的候选点来加入好序列，若 $P_i$ 不在 $g_i$ 的子树下则在选择 $g_i$ 前就一定会选到 $P_i$ 或比 $P_i$ 更小的节点，因为 $P_i$ 更小。

此时易得 $P_i$ 的父节点一定位于 $[g_i,i-1]$ 中，用线段树维护最小添加节点所增加代价和最小代价所对应的节点编号，并在每一次加入新节点后增加该节点下次增加新节点所需增加新代价，时间复杂度 $O(n\log n)$。

代价为：$A_i(c_i+1)^2-A_i c_i^2=A_i(2c_i+1)$ ，每一次修改增加 $i$ 号节点 $2A_i$ 即可。

计算 $g_i$ 可以用单调栈，单调栈保持单调递减，时间复杂度 $O(n)$ 。

总时间复杂度 $O(n\log n)$ 。

## Code

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define int long long
using namespace std;
const int N=2e5+2,M=3e5+5,eps=1e-8;
const int INF=0x3f3f3f3f,MOD=998244353;
int n,a[N],b[N],g[N],ans,maxx;
struct Tree{
	int l,r,data,datai;
}tree[N*4];
void build(int l,int r,int u){
	tree[u].l = l,tree[u].r = r;
	if(l==r){
		tree[u].datai = l;
		tree[u].data = a[b[l]];
		return;
	}
	int mid=(l+r)>>1;
	build(l,mid,u<<1);
	build(mid+1,r,u<<1|1);
	if(tree[u<<1].data<tree[u<<1|1].data)tree[u].data = tree[u<<1].data,tree[u].datai = tree[u<<1].datai;
	else tree[u].data = tree[u<<1|1].data,tree[u].datai = tree[u<<1|1].datai;
}
void change(int i,int u){
	if(tree[u].r<i||tree[u].l>i)return;
	if(tree[u].l==i&&tree[u].r==i){
		tree[u].data+=2*a[b[i]];
		return;
	}
	change(i,u<<1);
	change(i,u<<1|1);
	if(tree[u<<1].data<tree[u<<1|1].data)tree[u].data = tree[u<<1].data,tree[u].datai = tree[u<<1].datai;
	else tree[u].data = tree[u<<1|1].data,tree[u].datai = tree[u<<1|1].datai;
}
Tree query(int l,int r,int u){
	if(tree[u].r<l||tree[u].l>r)return {0,0,INF*INF,0};
	if(tree[u].l>=l&&tree[u].r<=r)return tree[u];
	Tree L=query(l,r,u<<1),R=query(l,r,u<<1|1);
	if(L.data<R.data)return L;
	else return R;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>b[i];
	stack<int>s;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		while(!s.empty()&&b[s.top()]<b[i])s.pop();
		if(s.empty())g[i] = 1;
		else g[i] = s.top();
		s.push(i);
//		cout<<g[i];
	}
	build(1,n,1);
	for(int i=2;i<=n;i++){
		Tree tmp=query(g[i],i-1,1);
		ans = ans+tmp.data;
		change(tmp.datai,1);
	//	cout<<tmp.data<<" "<<tmp.datai<<endl;
	}
	cout<<ans;
	return 0;
}

```

[AC提交](https://atcoder.jp/contests/arc228/submissions/78851158)

---

### 题解 10：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-31 13:12
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/7uzqb67c

40min 过。

## Solution

考虑什么样树能满足这个字典序的要求。考虑逐个把点加进去，对于一个 $p_i$ 找到它左边第一个比它大的记为 $p_l$，那么 $p_i$ 可以作为 $p[l,i-1]$ 这些点中任意一个的儿子。否则排列中 $p_i$ 就出现在 $p_l$ 前面。这里 $p_l$ 可以单调栈求出。若不存在比它大的，$l=1$。

考虑什么时候代价最小，你发现每一次加点“找父亲”操作可看作是独立的，即之前的点的选择不会影响后面的点。因此考虑增加的代价。

::::info[为什么每一次操作可看作是独立的]
操作不独立只有两种情况，待选择区间包含，待选择区间相交但不包含。

首先考虑包含，一定是小区间先操作，而大区间是在小区间的基础上再操作，小区间不会受大区间影响，而大区间会受小区间影响，这样的影响已经算上了。

然后考虑相交但不包含，实际上不存在这种情况。设 $i$ 的操作区间 $[l_i,i-1]$，$j$ 的操作区间 $[l_j,j-1]$，令 $i<j$，我们证明 $i-1\ge l_j$ 不可能成立。

区间包含就相当于 $l_i<l_j<i-1<j-1$。

因为 $p_{l_j}$ 是 $j$ 左边第一个比它大的，所以 $p_{l_j}>p_j$。

因为 $i-1$ 在 $l_j$ 右边，所以 $p_{i-1}<p_j$。

所以 $p_{i-1}<p_{l_j}$。

而 $l_j$ 又在 $l_i$ 右边，因此 $l_j$ 才是 $i$ 左边第一个比它大的，即 $l_i=l_j$，与区间不包含矛盾。

故不存在相交但不包含的区间，而纯包含的区间保证了最优。
::::

若以 $j$ 为父亲，增加的代价为 $a_j(c_j+1)^2-a_jc_j^2=a_j(2c_j+1)$。记 $v_j=a_j(2c_j+1)$，在 $[l,i-1]$ 这些点中选一个 $v_{p_j}$ 最小的点作为父亲即可。

选完父亲后需要将父亲的 $c_j\rightarrow c_j+1$，也就是 $v_j\rightarrow v_j+2a_j$。

需要支持区间查最小值和最小值对应位置，支持单点修改，线段树即可。

## Code

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define pb push_back
#define sz(x) ((int)x.size())
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
#define FIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
void ckmax(int &x,int y) {x=(x>y)?(x):(y);}
void ckmin(int &x,int y) {x=(x<y)?(x):(y);}
const int N = 2e5 + 5;
int n, a[N], b[N], p[N], ans, c[N];
int stk[N], L[N], top;
struct Node {
	int mn, mp;
} tr[N<<2];
#define lc(x) (x<<1)
#define rc(x) (x<<1|1)
void up(int o) {
	tr[o].mn = min(tr[lc(o)].mn, tr[rc(o)].mn);
	tr[o].mp = (tr[lc(o)].mn < tr[rc(o)].mn ? tr[lc(o)].mp : tr[rc(o)].mp);
}
void bd(int o, int l, int r) {
	if (l == r) {
		tr[o].mn = a[l], tr[o].mp = l;
		return;
	}
	int mid = (l + r) >> 1;
	bd(lc(o), l, mid), bd(rc(o), mid + 1, r);
	up(o);
}
void upd(int o, int l, int r, int p) {
	if (l == r) {
		tr[o].mn += a[l] * 2;
		return;
	}
	int mid = (l + r) >> 1;
	(p <= mid ? upd(lc(o), l, mid, p) : upd(rc(o), mid + 1, r, p));
	up(o);
}
#define pii pair<int,int>
#define fi first
#define se second
// mn mp
pii qry(int o, int l, int r, int L, int R) {
	if (l >= L && r <= R) {
		return make_pair(tr[o].mn, tr[o].mp);
	}
	int mid = (l + r) >> 1;
	if (R <= mid) return qry(lc(o), l, mid, L, R);
	if (L > mid) return qry(rc(o), mid + 1, r, L, R);
	pii lo = qry(lc(o), l, mid, L, R), ro = qry(rc(o), mid + 1, r, L, R);
	return (lo.fi < ro.fi ? lo : ro);
}
void sol() {
	cin >> n;
	F(i, 1, n) {
		cin >> p[i];
		while (top && p[stk[top]] <= p[i]) --top;
		L[i] = stk[top];
		stk[++top] = i;
		
	}
	F(i, 1, n) {
		cin >> b[i];
	}
	F(i, 1, n) a[i] = b[p[i]];
	bd(1, 1, n);
	F(i, 2, n) {
		int l = 1; // r = i-1
		if (L[i]) l = L[i];
		pii tmp = qry(1, 1, n, l, i-1);
		upd(1, 1, n, tmp.se);
		ans += a[tmp.se] * (2*c[tmp.se]+1);
		++c[tmp.se];
	}
	cout << ans << '\n';
}
signed main() {
	FIO
	int T = 1; 
	F(_, 1, T) sol();
	return 0;
}
```

---

### 题解 11：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：zhoumurui（UID 305928）
- 发布时间：2026-08-31 20:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k7nz9dwi

### 题面展示

给出一个长度为 $n$ 的排列 $p_i$ 和序列 $a_i$。

对于一棵 $n$ 个点的有根树 $T$，它的代价为 $\sum_{i=1}^{n}a_i c_i^2$，其中 $c_i$ 为 $i$ 号点在 $T$ 中的儿子数。

定义一个 $n$ 个点的有根树 $T$ 合法当且仅当 $p_1,\dots,p_n$ 是 $T$ 的字典序最小拓扑序。

求所有 $n$ 个点的合法有根树的最小代价。

### 解题思路

见到一个题先研究性质。

考虑什么样的树是合法的。

首先考虑根据拓扑序构造树。

- $p_1$ 是根。
- 对于 $p_1,\dots,p_i$ 构建的树，加入 $p_{i+1}$ 时，选择 $p_1,\dots,p_i$ 中的一个点作为它的父亲。

如何确保 $p_1,\dots,p_n$ 是字典序最小的拓扑序？

这意味着，对于每一个位置 $p_i$，不能有 $p_j < p_i$ 使得 $p_j$ 的父亲在 $\{p_1,\dots,p_{i-1}\}$ 中。否则显然存在更小的拓扑序。

只要满足这一条件，$p_1,\dots,p_n$ 就是最小的拓扑序。因为此时考虑拓扑排序的过程，每一选都是最优的。

这个性质不太好刻画，转化一下，变成对于每一个位置 $p_j$，令 $i$ 为最大的满足 $p_i > p_j$ 的下标，你不能选择满足 $k<i$ 的 $p_k$ 作为 $p_j$ 的父亲。

否则考虑拓扑排序的过程，在选到 $p_i$ 之前，$p_j$ 会先被选到，从而 $p$ 就不是最小拓扑序了。

如何对于每个位置 $p_j$ 得到 $i$？如果维护 $T_{p_k} = k$，那么 $i$ 本质是 $T_{p_j+1},\dots,T_n$ 的最小值。这就很线段树了，直接维护。

接下来考虑最小代价。

考虑已经有一棵树，我要连一个新的儿子上去。设选择的父亲是 $u$，它对代价的贡献就从 $a_u c_u^2$ 变成了 $a_u (c_u+1)^2 = a_u (c_u^2+2c_u +1)$。

那么这条边的贡献就是：

- 代价增加 $a_u(2c_u+1)$。
- $c_u$ 增加 $1$。

注意到选择一次 $u$ 之后 $u$ 的代价不会减少。于是想到一个贪心，每次选择代价最小的父亲。

证明考虑每个点的代价都不会在你选择它一次之后变小。只考虑这一次操作可以选择的点，这些点中当前代价最小的点，如果你不选，你也要选至少一次其他的，而其他的代价必然全部比这个高，不如换成选这个。

代价也可以用线段树维护。用第二个线段树维护每个节点的代价。从第一个线段树询问到合法父亲的范围之后（必然是一个区间），用第二个线段树询问代价最小的合法父亲是哪一个，然后它的儿子个数增加，代价也随之更新。最后将新加入的点也添加进去，这样就维护成功了。

### 代码展示

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int M=998244353;
int n,p[1000005],a[1000005];
int cnt[1000005];
struct node{
    int l,r;
    int mn,mx,mnpos;
};
struct segtree{
    node t[1000005];
    void pushup(int rt){
        t[rt].mn=min(t[rt*2].mn,t[rt*2+1].mn);
        t[rt].mx=max(t[rt*2].mx,t[rt*2+1].mx);
        if (t[rt*2].mn<t[rt*2+1].mn)t[rt].mnpos=t[rt*2].mnpos;
        else t[rt].mnpos=t[rt*2+1].mnpos;
    }
    void build(int rt,int l,int r){
        t[rt].l=l,t[rt].r=r;t[rt].mn=1e18,t[rt].mx=-1e18;
        if (l==r){
            t[rt].mnpos=l;
            return;
        }
        int mid=(l+r)/2;
        build(rt*2,l,mid);
        build(rt*2+1,mid+1,r);
        pushup(rt);
    }
    void add(int rt,int k,int x){
        //if (rt==1)cout<<"add"<<k<<" "<<x<<"\n";
        if (t[rt].l>k||t[rt].r<k)return;
        if (t[rt].l==t[rt].r){
            t[rt].mn=x;
            t[rt].mx=x;
            return;
        }
        add(rt*2,k,x);
        add(rt*2+1,k,x);
        pushup(rt);
    }
    pair<int,int> getmin(int rt,int l,int r){
        if (l>r)return {1e18,0};
        //cout<<"T2 "<<rt<<" "<<t[rt].l<<" "<<t[rt].r<<" "<<l<<" "<<r<<" "<<t[rt].mn<<endl;
        if (t[rt].l>=l&&t[rt].r<=r){
            return {t[rt].mn,t[rt].mnpos};
        }
        int mid=(t[rt].l+t[rt].r)/2;
        if (l>mid)return getmin(rt*2+1,l,r);
        if (r<=mid)return getmin(rt*2,l,r);
        return min(getmin(rt*2,l,r),getmin(rt*2+1,l,r));
    }
    int getmax(int rt,int l,int r){
        if (l>r)return -1e18;
        //cout<<"T1 "<<rt<<" "<<t[rt].l<<" "<<t[rt].r<<" "<<l<<" "<<r<<endl;
        if (t[rt].l>=l&&t[rt].r<=r){
            return t[rt].mx;
        }
        int mid=(t[rt].l+t[rt].r)/2;
        if (l>mid)return getmax(rt*2+1,l,r);
        if (r<=mid)return getmax(rt*2,l,r);
        return max(getmax(rt*2,l,r),getmax(rt*2+1,l,r));
    }
}T1,T2;
signed main(){
    cin>>n;
    for (int i=1;i<=n;i++){
        cin>>p[i];
    }
    for (int i=1;i<=n;i++){
        cin>>a[i];
    }
    int ans=0;
    T1.build(1,1,n);
    T2.build(1,1,n);
    T1.add(1,p[1],1);
    T2.add(1,1,a[p[1]]);
    for (int i=2;i<=n;i++){
        int l=max(1LL,T1.getmax(1,p[i]+1,n));
        T1.add(1,p[i],i);
        int r=T2.getmin(1,l,i-1).second;
        ans+=a[p[r]]*(cnt[p[r]]*2+1);
        cnt[p[r]]++;
        T2.add(1,r,a[p[r]]*(cnt[p[r]]*2+1));
        T2.add(1,i,a[p[i]]);
        //cout<<i<<" "<<l<<" "<<r<<"\n";
    }
    cout<<ans<<"\n";
}
```

---

### 题解 12：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：BGM114514（UID 705058）
- 发布时间：2026-08-31 16:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a35myvpf

题目不要读错。

## Sol

对 $P$ 而言，合法的树 $T$ 满足什么性质？

设集合 $S$ 表示根 $root$ 所在的连通块。

由于点 $u$ 被选要求父节点被选，可以推出 $u$ 被选要求所有祖先被选。故所有被选的点组成一个包含 $root$ 的连通块。

考虑从树 $T$ 出发是如何构造 $Q$ 的。

1. 初始 $S=\set{root}$，$Q_1=root$。
2. 将所有直接与 $S$ 中点相连且不在 $S$ 内的点中编号最小的点 $p$ 接在 $Q$ 后，并加入 $S$。
3. 重复步骤 $2$。

根据以上过程进行总结，可以得出以下两个性质：

1. 对于 $P$ 的任意前缀，在树上构成一个连通块。
2. 对于任意 $P_i$，设 $pos$ 为最大的满足 $1\le pos<i\land P_{pos}>P_i$ 的数，$P_i$ 在树 $T$ 上的父节点 $P_{fa}$ 满足 $pos\le fa<i$。

第一个性质容易理解，因为 $Q$ 就是这么构造的。第二个性质是因为题目还要求 $Q$ 的字典序最小，如果 $fa<pos$ 的话构造策略就会选择 $Q_i$ 而不是 $Q_{pos}$。

考虑根据这两个性质构造最小代价。

首先 $P_1$ 一定是树的根 $root$。

维护一个集合 $S$，意义同前文，初始时 $S=\set{P_1}$。

我们考虑将构造 $Q$ 的过程反过来，用 $P$ 还原 $T$，枚举 $i=2\cdots n$，依次贪心考虑 $P_i$ 挂在当前 $S$ 中哪个点下方。

::::info[为什么这样是对的？]
可以用交换法证明，证明是平凡的。
::::
设 $cnt_i$ 表示点 $i$ 下挂了 $cnt_i$ 个点。

加入点 $P_i$ 后，设 $P_i$ 挂在 $P_{fa}$ 下，在 $P_i$ 下挂点的代价是 $A_{P_i}$，在 $P_{fa}$ 下挂点的代价为 $A_{P_{fa}}(cnt_{P_{fa}}+1)^2-A_{P_{fa}}(cnt_{P_{fa}})^2=A_{P_{fa}}(2cnt_{P_{fa}}+1)$。

因为加入 $P_i$ 和修改 $P_i$ 父亲节点的代价要求单点修改，而性质二要求区间查询最小值，故这里选择线段树。

$pos$ 可以使用单调栈进行维护。

具体实现看代码。

## Code
::::success[[AC Code](https://atcoder.jp/contests/arc228/submissions/78863088)]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+5;
typedef pair<int,int> pii;
struct seg{// 线段树，支持区间求 min ，单点修改
#define lc (o<<1)
#define rc (o<<1|1)
#define mid ((l+r)>>1)
	int Min[maxn<<2],id[maxn<<2];
	void pushup(int o){
		if(Min[lc]<=Min[rc])id[o]=id[lc],Min[o]=Min[lc];
		else id[o]=id[rc],Min[o]=Min[rc];
	}
	void update(int o,int l,int r,int pos,int k){
		if(l==r){Min[o]=k,id[o]=pos;return;}
		if(pos<=mid)update(lc,l,mid,pos,k);
		else update(rc,mid+1,r,pos,k);
		pushup(o);
	}
	pii query(int o,int l,int r,int L,int R){
		if(L<=l&&r<=R)return {Min[o],id[o]};
		if(L<=mid&&R>mid)return min(query(lc,l,mid,L,R),query(rc,mid+1,r,L,R));
		else if(L<=mid)return query(lc,l,mid,L,R);
		else return query(rc,mid+1,r,L,R);
	}
}T;
int n,p[maxn],a[maxn],cnt[maxn];// cnt[] 表示每个节点下挂了多少个点
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>p[i];
	for(int i=1;i<=n;i++)cin>>a[i];
	stack<int> st;st.push(1);T.update(1,1,n,1,a[p[1]]);// st 是单调栈，cnt[1] = 0，初始时 p[1] 的代价为 a[p[1]]
	int ans=0;
	for(int i=2;i<=n;i++){
		while(!st.empty()&&p[st.top()]<p[i])st.pop();
		int pos;
		if(st.empty())pos=1;else pos=st.top();// 求出 pos
		auto [val,id]=T.query(1,1,n,pos,i-1);// fa 满足 pos <= fa < i
		// val 表示最小代价，id 表示达到最小代价的父节点（即文中 fa）
		ans+=val;cnt[p[id]]++;// 更新 ans 和 cnt[p[id]]
		T.update(1,1,n,id,a[p[id]]*(cnt[p[id]]*2+1));// 下一个挂在 fa 下的点需要的代价是 a[p[fa]]*(2*cnt[p[fa]]+1)
		T.update(1,1,n,i,a[p[i]]);// 由于 i 还没有挂点，故代价为 a[p[i]]
		st.push(i);// 加入单调栈
	}
	cout<<ans<<endl;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```
::::

---

### 题解 13：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：Iruka_Okazaki（UID 507374）
- 发布时间：2026-08-31 09:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7infm48u

感觉这个题应该不只 AT*1297。

首先对于一个节点 $u$，其父亲需要满足 $fa_u$ 需要满足：$\forall i \in (fa_u,u),p_i < p_u$。那么我们就可以确定 $fa_u$ 所在的一个区间 $[L_u,R_u]$。

假设我们现在需要确定一个节点 $u$ 的父亲，我们肯定选 $[L_u,R_u]$ 这个区间内会使得答案增加最少的那一个父亲，如果有相同，那么我们就选择在加入这个点之后会使得答案加最少的父亲。

接下来我们就考虑我们要以什么顺序来钦定父亲。我们发现直接按照 $[L_u,R_u]$ 这个区间大小小到大来钦定父亲就是对的。因为我们发现我们的区间关系只有包含，假设我们的两个区间分别为 $[L_u,R_u],[L_v,R_v]$ 且 $R_u - L_u + 1 > L_v - R_v + 1$，然后我们考虑枚举所有可能的情况：

- 若 $[L_u,L_v) \cup (R_v,R_u]$ 中存在比 $[L_v,R_v]$ 还要优秀的点：那么无论是先给 $u$ 选父亲还是先给 $v$ 选父亲都一样。
- 否则我们先给谁选父亲选到的都是一个点，而第二个节点的父亲就有可能是除了这个点外的最小值或者还是这个点。那么由于 $[L_u,R_u]$ 包含了 $[L_v,R_v]$ 所以除了这个点之外的最小值肯定不会比 $[L_v,R_v]$ 内的最小值小。

综上先选区间更小的再选区间更大的是最优的。

复杂度 $\mathrm O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int maxn = 2e5 + 10;
int p[maxn],a[maxn],c[maxn],stk[maxn],L[maxn],n,top;
namespace Segment
{
    #define ls p << 1
    #define rs p << 1 | 1
    struct node
    {
        int nw,nx,pos;
        node operator+(const node &p)const
        {
            node ans;
            if(nw < p.nw)ans = {nw,nx,pos};
            else if(nw > p.nw)ans = p;
            else
            {
                if(nx < p.nx)ans = {nw,nx,pos};
                else ans = p;
            }
            return ans;
        }
    }tr[maxn << 2];
    void pushup(int p){tr[p] = tr[ls] + tr[rs];}
    void update(int p,int l,int r,int x,int val)
    {
        if(l == r)return tr[p] = {tr[p].nx,val,l},void();
        int mid = l + r >> 1;
        if(x <= mid)update(ls,l,mid,x,val);
        else update(rs,mid + 1,r,x,val);
        pushup(p);
    }
    node query(int p,int l,int r,int L,int R)
    {
        if(L <= l && r <= R)return tr[p];
        int mid = l + r >> 1;
        if(R <= mid)return query(ls,l,mid,L,R);
        else if(L > mid)return query(rs,mid + 1,r,L,R);
        else return query(ls,l,mid,L,R) + query(rs,mid + 1,r,L,R);
    }
}using namespace Segment;
struct Node{int l,r;}seg[maxn];
signed main()
{
    cin >> n;
    for(int i = 1;i <= n;i++)cin >> p[i];
    for(int i = 1;i <= n;i++)cin >> a[i];
    for(int i = n;i >= 1;i--)
    {
        while(p[stk[top]] < p[i] && top)L[stk[top--]] = i;
        stk[++top] = i;
    }
    while(top)L[stk[top--]] = 1;
    for(int i = 1;i <= n;i++)update(1,1,n,i,a[p[i]]),update(1,1,n,i,a[p[i]] * 3);
    for(int i = 2;i <= n;i++)seg[i] = {L[i],i - 1};
    sort(seg + 2,seg + n + 1,[&](Node p,Node q){return p.r - p.l < q.r - q.l;});
    int ans = 0;
    for(int i = 2;i <= n;i++)
    {
        node tmp = query(1,1,n,seg[i].l,seg[i].r);
        ans += tmp.nw;c[tmp.pos]++;
        update(1,1,n,tmp.pos,a[p[tmp.pos]] * (c[tmp.pos] * 2 + 3));
    }
    cout << ans;
    return 0;
}

```

---

### 题解 14：罚自建出的 B 题

- 作者：WFHFAQFXY（UID 722016）
- 发布时间：2026-08-31 20:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3u3ec7xd

应该是被训了，居然打了 100 分钟才弄出来。本文中的拓扑序指把这棵树看作外向树之后跑拓扑排序得到的序列。

## 题目详解

首先考虑如何从一棵树生成字典序最小的拓扑序。

由字典序的定义，两个字典序的大小只取决于最前面那个不同的位置的值的大小。我们可以得到以下算法流程：

1. 将根节点加入队列中。
2. 将队列中的最小元素取出。
3. 将与这个最小元素相连的所有点加入队列。
4. 循环 2，3 步骤，直到这棵树被遍历完。

::::info[神秘比较感性的证明]
如果在任意时刻 $x$ 不取出队列内最小的点，那么 $x$ 时刻之后无论怎么优都不会被考虑到，因为字典序的定义，$x$ 位置既然已经不一样了后面的位就不需要比了，$x$ 位置上还不是最小的，那么自然这个方式得到的拓扑序就不是最优的了。
::::

反过来考虑，现在题目里给出了这个字典序最小的拓扑序，我们要还原这棵树，借助树生成拓扑序的方法来考虑。

首先比较显然的是，每一个点可以选为父亲的点集只和输入的序列有关，不和前面的点选了谁作为父亲有关，这里暂且不做证明。

考虑一个点可以选择怎么样的点作为它的父亲。

分两类考虑，设现在正在考虑 $i$，设左边第一个比他大的点在 $x$。

1. 对于 $j<i$ 同时 $P_j<P_i$ 的 $j$，此时它能连到的比它大的点只有它左边第一个比它大的点，此时能选的范围是 $\{x\}$。

::::info[证明]
对于 $i<j,P_i>P_j$ 的情况，因为如果点 $j$ 连向了点 $k$ 且满足 $k<i$，那么必定有一个时刻，会出现 $P_i,P_j$ 同时出现在构造拓扑序的小根堆里的情况，此时因为上面的贪心构造法，$P_x$ 小的会先出队，会导致 $j$ 比 $i$ 先出队的情况，这最后得到的结果和给出的拓扑序一定不同。因此对于 $i<j,P_i>P_j$，点 $j$ 连向了点 $k$ 且满足 $k<i$ 的情况不正确。

又发现这个引理对于所有的 $i<j,P_i>P_j$ 均成立，那么能选为父亲的点的左界就是点 $j$ 左边第一个比它大的点。
::::

2. 对于 $j<i$ 同时 $P_j>P_i$ 的 $j$，此时它能连到的点：设左边第一个比他大的点在 $x$，当前考虑的位置是 $i$ ，则能选的范围是 $[x+1,i-1]$。

::::info[证明]
对于 $i<j,P_i<P_j$ 的情况，与上一种情况不同，由于构造拓扑序时每次取出小根堆中最小的点，就算 $i,j$ 两个点同时存在于小根堆中也不会使构造出的拓扑序和给出的序列不同。
::::

综上，设左边第一个比他大的点在 $x$，当前考虑的位置是 $i$，则能选的范围是 $[x,i-1]$。求出这个区间可以使用单调栈。

接下来就是如何选取出最小值。

先给出结论：每次选使答案增加最少的点，如果有相同的选取最左边的点，累加答案同时将这个点的 $c_i$ 加一。使用线段树维护，单点加和区间查询最小值位置。

::::info[简易证明]
只有三种情况，区间之间包含，区间之间相交但不包含，区间之间不相交。

考虑区间之间不交，明显每次选取使答案增加最小的最优。

考虑包含，因为从左向右操作，先扫到小区间再扫到大区间，而大区间在小区间的基础上再操作，小区间不受大区间影响，而大区间虽然会受小区间影响，但是无论小的区间选什么，大的区间都可以选更优的，无论小区间选的是不是同样在大区间内是最优的。

考虑相交但不包含，但是这种情况不存在。设目前在 $i$ ，它的操作区间是 $[l_i,i-1]$，$j$ 的操作区间 $[l_j,j-1]$，令 $i<j$，证明不相交实际上就是证明证明 $i-1\ge l_j$ 不成立，也就相当于 $l_i<l_j<i-1<j-1$。

由单调栈，因为 $P_{l_j}$ 是 $j$ 左边第一个比它大的，所以 $P_{l_j}>P_j$。

因为 $i-1$ 在 $l_j$ 右边，所以 $P_{i-1}<P_j$，否则 $i-1$ 才是 $l_j$ 左边第一个比它大的。

所以 $P_{i-1}<P_{l_j}$。

而 $l_j$ 又在 $l_i$ 右边，因此 $l_j$ 才是 $i$ 左边第一个比它大的，即 $l_i=l_j$，与区间不包含的假设矛盾，所以这种情况不存在。

所以这种贪心方法是正确的。
::::

因此就这个思路实现即可，时间复杂度 $O(n\log n)$ 。

### [Code by WFHFAQFXY(uid 722016)](https://atcoder.jp/contests/arc228/submissions/78851100)

---

### 题解 15：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：ANDER_（UID 1226854）
- 发布时间：2026-09-03 21:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gy1llthv

依旧 tiling 在 ballmachine 后面。

对于 $T$ 满足 $f(T) = P$，发掘 $T$ 的性质。

- $P$ 的前缀在 $T$ 上对应一个联通块。

因为如果出现了断连，意味着拓扑跳了一个点走到了其孩子，显然非法。于是我们可以考虑顺序建树。

- 对于 $P_i(i \ge 2)$，对于最大的 $j < i$ 满足 $P_j > P_i$。特别地，若不存在，$j = 1$。则 $i$ 在树上的父亲在 $T$ 上属于区间 $P_j,P_{j + 1},\cdots,P_{i - 1}$。

反证法，若不成立。因为 $P_i < P_j$，显然在遍历到 $j$ 前就遍历到 $i$ 字典序更小，矛盾。于是可以得到若干区间 $[l_i,i - 1]$，表示父亲区间。

- 所有区间两两不交或完全包含。

比较经典，首先 $l_i = 1$ 的区间显然符合，可以忽略。否则考虑反证法。对于 $i,j(i<j)$ 对应的区间 $[l_i,i - 1],[l_j,j - 1]$，假设 $l_i < l_j < i - 1 < j - 1$，即 $l_i < l_j < i < j$，分讨：

- 若 $P_i > P_j$，显然 $l_j \ge i$，矛盾。
- 若 $P_i < P_j$，依定义有 $P_{l_j} > P_j > P_i$，故 $l_i \ge l_j$，矛盾。

所以不存在区间相交。

既然如此选择父亲的操作就可以直接贪心。区间从小到大取，每次取最优的父亲，直接操作即可。使用线段树维护每个父亲的当前代价、儿子数量、最优父亲位置就能 $\Theta(n\log n)$ 做了。

[code](https://atcoder.jp/contests/arc228/submissions/78923593)。

---

### 题解 16：题解：AT_arc228_b [ARC228B] Minimize Topological Order

- 作者：jokersen（UID 1602807）
- 发布时间：2026-08-31 12:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/toyscc16

不难发现 $P$ 的任意前缀中的点在最终的树都中都一定形成一个连通块。

:::info[证明]
考虑归纳证明：

对于全部 $n$ 个节点显然成立。

对于长度为 $i$ 的前缀，记 $x$ 为最后面的点，显然在这个前缀中没有 $x$ 的儿子。

假设这个前缀为连通块，那么由于 $x$ 在其中没有儿子，删去 $x$ 后的长度为 $i-1$ 的前缀也是连通块。
:::

因此可以依次考虑 $P$ 中的点把它作为叶节点加入 $T$ 中，假设当前考虑的是第 $i$ 个。

记 $p_i$ 为 满足 $p_i<i,P_{p_i}>P_i$ 的最大值，即 $i$ 往前找到第一个值大于它的位置，若不存在则为 $1$。这个可以用单调栈求出。

容易发现在题目约束下 $i$ 的父亲在 $P$ 中的位置一定在 $[p_i,i)$ 中。

考虑一个贪心，每次在所有 $i$ 可能的父亲中选择代价最小的。

正确性较为显然：每个点对于同一个父亲的影响都相同，且每个点无论放什么位置自己的代价也相同。

考虑如何维护，记 $v_i$ 为在 $P_i$ 节点加一个儿子的新增代价。初始每个点都没有儿子，$v_i=A_{P_i}$。

查询相当于在一个区间中找到 $v$ 最小的位置，给 $P_i$ 加一个儿子相当于 $v_i\to v_i+2A_{P_i}$。

用线段树维护即可，时间复杂度 $\mathcal O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define N 200005
#define l(i) i<<1
#define r(i) i<<1|1
using namespace std;
using ll=long long;
struct node{
	int p;ll v;
	bool operator<(const node &x)
		const{return v<x.v;}
}T[N<<2];int n,a[N],P[N],pos[N];ll ans;
void build(int x=1,int l=1,int r=n){
	if(l==r) return
		T[x]={l,a[P[r]]},void();
	int mid=l+r>>1;
	build(l(x),l,mid);
	build(r(x),mid+1,r);
	T[x]=min(T[l(x)],T[r(x)]);
}
void upd(int p,int x=1,int l=1,int r=n){
	if(l==r) return
		T[x].v+=a[P[T[x].p]]<<1,void();
	int mid=l+r>>1;p<=mid?
	upd(p,l(x),l,mid):upd(p,r(x),mid+1,r);
	T[x]=min(T[l(x)],T[r(x)]);
}
node qry(int ql,int qr,int x=1,int l=1,int r=n){
	if(ql<=l&&qr>=r) return T[x];
	int mid=l+r>>1;node res={0,LLONG_MAX};
	if(ql<=mid) res=min(res,qry(ql,qr,l(x),l,mid));
	if(qr>mid) res=min(res,qry(ql,qr,r(x),mid+1,r));
	return res;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++) scanf("%d",P+i);
	for(int i=1;i<=n;i++) scanf("%d",a+i);
	stack<int>stk;build();for(int i=1;i<=n;i++){
		for(;!stk.empty()&&P[stk.top()]<P[i];stk.pop());
		pos[i]=stk.empty()?1:stk.top();stk.emplace(i);
	}for(int i=2;i<=n;i++){auto [p,v]=qry(pos[i],i-1);upd(p),ans+=v;}
	printf("%lld",ans);
	return 0;
}
```

---

