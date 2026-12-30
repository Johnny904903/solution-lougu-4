# AT_aalc001_j 長い 01 列

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 离散化
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_j

## 题目描述

有一个长度为 $10^{18}$ 的字符串 $S$，由字符 `0` 和 `1` 组成。记 $S_i$ 表示 $S$ 的第 $i$ 个字符。

最开始，$S$ 的所有字符都是 `0`。

现有 $Q$ 个操作。每个操作有以下两种类型之一：

- `1 l r`：翻转 $S_l,S_{l+1},\ldots,S_r$，即将每个 `0` 变为 `1`，每个 `1` 变为 `0`。
- `2 l r`：输出 $S_l,S_{l+1},\ldots,S_r$ 中 `1` 的数量。

## 输入格式

输入通过标准输入给出，格式如下：

> $Q$
> $\mathrm{query}_1$
> $\mathrm{query}_2$
> $\vdots$
> $\mathrm{query}_Q$

每个操作满足下列两种格式之一：

> $1\ l\ r$

> $2\ l\ r$

## 输出格式

设有 $q$ 个类型为 $2$ 的操作。你需要输出 $q$ 行，第 $j$ 行输出第 $j$ 个类型为 $2$ 的操作的答案。

## 样例

### 样例输入 #1

```text
8
2 1 10
1 3 7
2 1 10
1 5 12
2 4 9
2 3 12
1 1 4
2 1 12
```

### 样例输出 #1

```text
0
5
3
7
7
```

### 样例输入 #2

```text
6
1 999999999999999998 1000000000000000000
2 999999999999999997 1000000000000000000
1 1 1000000000000000000
2 1 1000000000000000000
2 999999999999999997 1000000000000000000
2 1 1
```

### 样例输出 #2

```text
3
999999999999999997
1
1
```

## 提示

### 示例解释 1

初始时，$S$ 的所有字符均为 `0`。

执行完第 $2$ 个操作后，字符 $S_3,S_4,S_5,S_6,S_7$ 被翻转为 `1`。

执行完第 $4$ 个操作后，字符 $S_3,S_4,S_8,S_9,S_{10},S_{11},S_{12}$ 被翻转为 `1`。

### 数据范围

- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq l \leq r \leq 10^{18}$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_aalc001_j 長い 01 列

- 作者：XsIeEiKcEk（UID 1617786）
- 发布时间：2026-10-13 17:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6inavni9

使用线段树维护每个区间的答案，反转时记录 $tag$，再将答案变成被区间长度的结果（即 $ans \gets len - ans$）即可。\
但是注意到 $l, r$ 很大，然而我又不想离散化，考虑动态开点，可以先做[【模板】线段树 1.5](https://www.luogu.com.cn/problem/P13825)。\
但是又发现，线段树数组开大了 MLE，开小了 RE，最后开 $3 \times 10 ^ 7$ 过了 /hec。

:::success[Code]{open}
```cpp
#include <iostream>
using namespace std;
using ll = long long;

constexpr ll V = 1e18;

struct SegmentTree {
    ll sum; bool tag; int lson, rson;
    SegmentTree() {sum = tag = lson = rson = 0;}
} tree[30000010];
int q, tot = 0, root = 0;

#define ls tree[u].lson
#define rs tree[u].rson
#define mid (l + r >> 1)

inline void push_up(int u) {
    tree[u].sum = 0;
    if (ls) tree[u].sum += tree[ls].sum;
    if (rs) tree[u].sum += tree[rs].sum;
}

inline void push_down(int u, ll l, ll r) {
    if (!tree[u].tag) return ;
    if (!ls) ls = ++tot; if (!rs) rs = ++tot;
    tree[ls].tag ^= 1, tree[ls].sum = (mid - l + 1) - tree[ls].sum, tree[rs].tag ^= 1, tree[rs].sum = (r - mid) - tree[rs].sum, tree[u].tag = 0;
}

inline void update(int &u, ll l, ll r, ll L, ll R) {
    if (!u) u = ++tot;
    if (L <= l && r <= R) return tree[u].tag ^= 1, tree[u].sum = (r - l + 1) - tree[u].sum, void();
    push_down(u, l, r);
    if (L <= mid) update(ls, l, mid, L, R);
    if (R > mid) update(rs, mid + 1, r, L, R);
    push_up(u);
}

inline ll query(int u, ll l, ll r, ll L, ll R) {
    if (!u) return 0;
    if (L <= l && r <= R) return tree[u].sum;
    ll res = 0;
    push_down(u, l, r);
    if (L <= mid) res += query(ls, l, mid, L, R);
    if (R > mid) res += query(rs, mid + 1, r, L, R);
    return res;
}

int main() {
    ios :: sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> q;

    while (q--) {
        int op; ll l, r;
        cin >> op >> l >> r;
        if (op == 1) update(root, 1, V, l, r);
        else cout << query(root, 1, V, l, r) << '\n';
    }

    return 0;
}
```
:::

---

### 题解 2：AT_aalc001_j 题解

- 作者：albertting（UID 1024213）
- 发布时间：2026-10-14 20:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ne20na0x

### AAL Contest 001: Let's use Treap!

节点维护一整个区间，翻转的时候会把一个区间劈成两个，这时候取出这两个边界块进行分裂再放回去。区间 flip 可以用懒标记维护，仿照线段树的手法。查询时同样会查询到不完整的边界块，不管是把块分裂开还是直接查询不分裂块都时间复杂度是正确的，只不过前者会多至多两倍查询次数个节点。

### Code

```cpp
// Author: albertting
// Time: 2026/10/12 14:44:14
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

struct FHQTreap {
    struct Node {
        int l, r;
        ll tl, tr;
        int val;
        int lazy;
        unsigned pri;
        ll sz;
        ll cnt;
    };

    vector<Node> tr;
    vector<int> reuse;
    int tot, root;

    static unsigned rng() {
        static uint64_t x = chrono::steady_clock::now().time_since_epoch().count();
        x += 0x9e3779b97f4a7c15ULL;
        uint64_t z = x;
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        return (unsigned)(z ^ (z >> 31));
    }

    FHQTreap(ll n, int cap) { init(n, cap); }

    void init(ll n, int cap) {
        tot = root = 0;
        tr.reserve(cap), reuse.reserve(cap);
        tr.pb(Node{0, 0, 0, 0, 0, 0, 0, 0, 0});
        root = newNode(1, n, 0);
    }

    void flip(ll L, ll R) {
        int a, b, c;
        split(root, L - 1, a, b);
        split(b, R, b, c);
        if (b) applyFlip(b);
        root = merge(merge(a, b), c);
    }

    ll query(ll L, ll R) {
        int a, b, c;
        split(root, L - 1, a, b);
        split(b, R, b, c);
        ll ans = tr[b].cnt;
        root = merge(merge(a, b), c);
        return ans;
    }

private:
    ll len(const Node &u) { return u.tr - u.tl + 1; }

    int newNode(ll L, ll R, int v) {
        int u;
        if (!reuse.empty()) {
            u = reuse.back();
            reuse.pop_back();
        } else {
            tr.pb(Node());
            u = ++tot;
        }
        tr[u].l = tr[u].r = 0;
        tr[u].tl = L, tr[u].tr = R;
        tr[u].val = v;
        tr[u].lazy = 0;
        tr[u].pri = rng();
        tr[u].sz = R - L + 1;
        tr[u].cnt = v ? tr[u].sz : 0;
        return u;
    }

    void pushUp(int u) {
        ll self = len(tr[u]);
        tr[u].sz = self + tr[tr[u].l].sz + tr[tr[u].r].sz;
        tr[u].cnt = (tr[u].val ? self : 0) + tr[tr[u].l].cnt + tr[tr[u].r].cnt;
    }

    void applyFlip(int u) {
        tr[u].val ^= 1;
        tr[u].lazy ^= 1;
        tr[u].cnt = tr[u].sz - tr[u].cnt;
    }

    void pushDown(int u) {
        if (!tr[u].lazy) return;
        if (tr[u].l) applyFlip(tr[u].l);
        if (tr[u].r) applyFlip(tr[u].r);
        tr[u].lazy = 0;
    }

    void split(int u, ll key, int &l, int &r) {
        if (!u) { l = r = 0; return; }

        if (tr[u].tr <= key) {
            pushDown(u);
            l = u;
            split(tr[u].r, key, tr[u].r, r);
            pushUp(l);
        } else if (tr[u].tl > key) {
            pushDown(u);
            r = u;
            split(tr[u].l, key, l, tr[u].l);
            pushUp(r);
        } else {
            pushDown(u);
            int oldR = tr[u].r;
            int v = newNode(key + 1, tr[u].tr, tr[u].val);
            tr[v].r = oldR;
            tr[u].tr = key;
            tr[u].r = 0;
            pushUp(u);
            pushUp(v);
            l = u, r = v;
        }
    }

    int merge(int l, int r) {
        if (!l || !r) return l + r;
        if (tr[l].pri > tr[r].pri) {
            pushDown(l);
            tr[l].r = merge(tr[l].r, r);
            pushUp(l);
            return l;
        } else {
            pushDown(r);
            tr[r].l = merge(l, tr[r].l);
            pushUp(r);
            return r;
        }
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);
    
    int q;
    cin >> q;
    FHQTreap tr(1e18, q * 2 + 5);
    while(q--) {
        int op;
        cin >> op;
        if(op == 1) {
            ll l, r;
            cin >> l >> r;
            tr.flip(l, r);
        } else {
            ll l, r;
            cin >> l >> r;
            cout << tr.query(l, r) << '\n';
        }
    }
    __Made in China__
}

```

---

### 题解 3：题解：AT_aalc001_j 長い 01 列

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 22:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l2dakp2j

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

动态开点，就是动态地分配每个节点，具体思想是如果遍历到某个点再建立这个节点。

普通的线段树需要在维护序列前调用 `build` 函数，并且树的大小是线性的。  
对于动态开点，不难发现其空间复杂度大约在 $\mathrm O(q \log V)$ 的。实际由于 `push_down` 函数的影响，需要开到这个数的 $2$ 到 $3$ 倍。

注意：对于每个根节点，都要引用地下传。

讲完了。

### AALC001J Long Binary String

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_j)。

运用上面讲的东西，写就行了。

注意这里 `Sgt` 结构体中的 `l, r` 是左、右儿子，而非区间的左右端点，区间的左右端点在递归的过程中下传。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010, MaxN = 1e18;

int a[N];
namespace Segment_Tree
{
	#define ls (sgt[u].l)
	#define rs (sgt[u].r)
	
	struct Sgt { int l, r, w, rev; inline void push_rev (const int &len) { rev ^= 1; w = len - w; } } sgt[160 * N];
	int idx;
	
	inline void push_up (const int &u) { sgt[u].w = sgt[ls].w + sgt[rs].w; }
	inline void push_down (const int &u, const int &len)
	{
		if (sgt[u].rev)
		{
			if (ls == 0) ls = ++idx;
			if (rs == 0) rs = ++idx;
			sgt[ls].push_rev(len - len / 2); sgt[rs].push_rev(len / 2);
			sgt[u].rev = 0;
		}
	}
	
	inline void update (int &u, const int &ql, const int &qr, const int &l, const int &r)
	{
		if (u == 0) u = ++idx;
		if (l <= ql && qr <= r) { sgt[u].push_rev(qr - ql + 1); return ; }
		push_down(u, qr - ql + 1);
		int mid = ql + qr >> 1;
		if (l <= mid) update(ls, ql, mid, l, r);
		if (r > mid)  update(rs, mid + 1, qr, l, r);
		push_up(u);
	}
	inline int query (const int &u, const int &ql, const int &qr, const int &l, const int &r)
	{
		if (u == 0) return 0;
		if (l <= ql && qr <= r) return sgt[u].w;
		push_down(u, qr - ql + 1);
		int mid = ql + qr >> 1, Ans = 0;
		if (l <= mid) Ans += query(ls, ql, mid, l, r);
		if (r > mid)  Ans += query(rs, mid + 1, qr, l, r);
		return Ans;
	}
}
using namespace Segment_Tree;

int q, rt;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld", &q);
	while (q--)
	{
		int opt, l, r; scanf("%lld %lld %lld", &opt, &l, &r);
		if (opt == 1) update(rt, 1, MaxN, l, r);
		else printf("%lld\n", query(rt, 1, MaxN, l, r));
	}
	return 0;
}
```

:::

---

### 题解 4：题解：AT_aalc001_j 長い 01 列

- 作者：lmz_2030（UID 1799062）
- 发布时间：2026-11-20 20:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x8fhr5bq

# 题目评级

洛谷评级：绿

At评级：1300

# 题目链接

[洛谷](https://www.luogu.com.cn/problem/AT_aalc001_j)

[Atcoder](https://atcoder.jp/contests/aalc001/tasks/aalc001_j)

# 正文

看到区间修改和区间查询，自然想到了线段树处理。

但是注意到 $n$ 的取值范围，直接做肯定是会炸的。

于是，本题要用到的便是**动态开点线段树**。

动态开点，顾名思义，就是不提前建树，而是只在访问到的时候，若这个点没有建出来，就现建一个点。

这样的话，我们对于一个点，就不能把他的左右儿子设为 `p*2` 和 `p*2+1`，也不能存储它的左右边界了，我们要给每个点一个编号，然后存储它左右儿子的编号，若它的哪个儿子编号为 $0$，即暂未建出这个点，就给它一个编号，并把那个父亲节点的儿子编号设为这个编号。

至于每个点的左右边界，放到函数里下传就好啦。

这样空间复杂度就对了。

不过要好好想想开多少，因为本题开小越界，开大点爆空间。

个人感觉 $4\times 10^7$ 是好的。

处理完这一点，就很简单了，维护区间内 $1$ 的个数，若进行翻转操作，就让这个值等于区间长度减去原值。

然后这道动态开点板子就做完啦。

**[我的提交记录](https://atcoder.jp/contests/aalc001/submissions/80018357)**

---

### 题解 5：题解：AT_aalc001_j 長い 01 列

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 12:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zmuprl9r

## 题意

有一个长度为 $10^{18}$ 的全 `0` 字符串 $S$，支持两种操作：

- `1 l r`：将 $S_l,\dots,S_r$ 翻转（`0`↔`1`）
- `2 l r`：查询 $S_l,\dots,S_r$ 中 `1` 的个数

$l,r \le 10^{18}$。

## 做法

注意到有用的点**只有查询 / 修改涉及的端点**，所以先离散化。

用线段树维护区间 $0,1$ 的个数，然后就是线段树板子了。

$O(q \log q)$。

## AC code

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N = 5e5 + 5;
vector<int>lxy;
int n;
struct node{
	int cnt1;
	int len;
	bool tag;
	node(){
		cnt1 = 0,len = 0,tag = 0;
	}
}tree[N << 2];
void pushup(int u){
	tree[u].cnt1 = tree[u << 1].cnt1 + tree[u << 1 | 1].cnt1;
}
void build(int u,int l,int r){
	if(l == r){
		tree[u].len = lxy[l + 1] - lxy[l];
		return;
	}
	int mid = l + r >> 1;
	build(u << 1,l,mid);
	build(u << 1 | 1,mid + 1,r);
	tree[u].len = tree[u << 1].len + tree[u << 1 | 1].len;
}
void pushdown(int u){
	if(!tree[u].tag) return;
	tree[u << 1].cnt1 = tree[u << 1].len - tree[u << 1].cnt1;
	tree[u << 1].tag ^= 1;
	tree[u << 1 | 1].cnt1 = tree[u << 1 | 1].len - tree[u << 1 | 1].cnt1;
	tree[u << 1 | 1].tag ^= 1;
	tree[u].tag = 0;
}
void update(int u,int l,int r,int L,int R){
	if(r < L || l > R) return;
	if(L <= l && r <= R){
		tree[u].cnt1 = tree[u].len - tree[u].cnt1;
		tree[u].tag ^= 1;
		return;
	}
	pushdown(u);
	int mid = l + r >> 1;
	update(u << 1,l,mid,L,R);
	update(u << 1 | 1,mid + 1,r,L,R);
	pushup(u);
}
int query(int u,int l,int r,int L,int R){
	if(r < L || l > R) return 0;
	if(L <= l && r <= R){
		return tree[u].cnt1;
	}
	pushdown(u);
	int mid = l + r >> 1;
	return query(u << 1,l,mid,L,R) + query(u << 1 | 1,mid + 1,r,L,R);
}
struct Node{
	int t,l,r;
}qs[N];
int q;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	cin >> q;
	lxy.push_back(0);
	for(int i = 1;i <= q;i++){
		int t,l,r;
		cin >> t >> l >> r;
		qs[i] = {t,l,r};
		lxy.push_back(l);
		lxy.push_back(r + 1);
	}
	sort(lxy.begin() + 1,lxy.end());
	lxy.erase(unique(lxy.begin() + 1,lxy.end()),lxy.end());
	n = lxy.size() - 2;
	build(1,1,n);
	for(int i = 1;i <= q;i++){
		int t = qs[i].t,l = qs[i].l,r = qs[i].r;
		int li = lower_bound(lxy.begin() + 1,lxy.end(),l) - lxy.begin();
		int ri = lower_bound(lxy.begin() + 1,lxy.end(),r + 1) - lxy.begin();
		if(t == 1){
			update(1,1,n,li,ri - 1);
		}else{
			cout << query(1,1,n,li,ri - 1) << endl;
		}
	}
	return 0;
}
```

---

### 题解 6：题解：AT_aalc001_j 長い 01 列

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-14 07:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2ek3sb4l

区间异或，区间查 $1$ 的个数。

我们线段树内维护区间 $1$ 个数 $sum$。

修改很简单，把 $sum$ 变成 $len - sum$ 就行了。  
打 $tag$ 也是简单的，因为打两次相当于没打。

然后就是数列很大，可以动态开点，也可以离散化左右端点。

### code

```cpp
const int N = 5e5 + 5 ;
int q,m ;
ll p[N] ;
struct node {
	int op ;
	ll l,r ;
}ask[N] ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	struct st {
		ll sum,len ;
		int tag ;
		st () {sum = len = tag = 0 ;}
	}t[N << 2] ;
	inline void maketag (fi u) {
		t[u].sum = t[u].len - t[u].sum ;
		t[u].tag ^= 1 ;
	}
	inline void pushdown (fi u) {
		if (!t[u].tag) return ;
		maketag(ls(u)),maketag(rs(u)) ;
		t[u].tag = 0 ;
	}
	inline void pushup (fi u) {
		t[u].sum = t[ls(u)].sum + t[rs(u)].sum ;
		t[u].len = t[ls(u)].len + t[rs(u)].len ;
	}
public :
	inline void build (fi u,fi l,fi r) {
		t[u].tag = 0 ;
		if (l == r) {
			t[u].len = p[l + 1] - p[l] ;
			t[u].sum = 0 ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u) ;
	}
	inline void update (fi u,fi l,fi r,fi L,fi R) {
		if (L <= l && r <= R) return maketag(u) ;
		pushdown(u) ;
		if (L <= mid) update(ls(u),l,mid,L,R) ;
		if (R > mid) update(rs(u),mid + 1,r,L,R) ;
		pushup(u) ;
	}
	inline ll query (fi u,fi l,fi r,fi L,fi R) {
		if (L <= l && r <= R) return t[u].sum ;
		pushdown(u) ;
		re ll res = 0 ;
		if (L <= mid) res += query(ls(u),l,mid,L,R) ;
		if (R > mid) res += query(rs(u),mid + 1,r,L,R) ;
		return res ;
	}
#undef mid
#undef ls
#undef rs
} ;
ST T ;
inline void solve () {
	read(q) ;
	for (re int i = 1 ; i <= q ; ++i) {
		read(ask[i].op,ask[i].l,ask[i].r) ;
		p[++m] = ask[i].l ;
		p[++m] = ask[i].r + 1 ;
	}
	sort(p + 1,p + m + 1) ;
	m = unique(p + 1,p + m + 1) - (p + 1) ;
	T.build(1,1,m - 1) ;
	for (re int i = 1 ; i <= q ; ++i) {
		re int L = lower_bound(p + 1,p + m + 1,ask[i].l) - p ;
		re int R = lower_bound(p + 1,p + m + 1,ask[i].r + 1) - p - 1 ;
		if (ask[i].op == 1) {
			T.update(1,1,m - 1,L,R) ;
		}
		if (ask[i].op == 2) {
			write(T.query(1,1,m - 1,L,R),endl) ;
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

