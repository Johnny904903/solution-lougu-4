# AT_aalc001_h 加算と modulo 演算

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 二分, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_h

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2, \ldots, A_N)$。

需要处理 $Q$ 个查询。每个查询有以下两种类型之一：

- `1 i x`: 将 $A_i$ 的值修改为 $x$。
- `2 l r x`: 以给定的 $x$ 开始，依次对 $i=l,l+1, \ldots, r$ 进行如下操作，输出最终的 $x$ 值。
    - 如果 $A_i=0$，则将 $x$ 修改为 $x \bmod 998244353$。
    - 如果 $A_i>0$，则将 $x$ 修改为 $x+A_i$。

## 输入格式

输入按照以下格式从标准输入读取：

> $N\ Q\ A_1\ A_2\ \ldots\ A_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

每个查询有以下两种格式之一：

> $1\ i\ x$

> $2\ l\ r\ x$

## 输出格式

设有 $q$ 个类型为 2 的查询。请按顺序输出 $q$ 行，每行输出第 $j$ 个类型 2 查询的答案。

## 样例

### 样例输入 #1

```text
4 5
8 0 11 5
2 1 4 998244350
1 2 6
2 2 4 10
1 4 0
2 3 4 1000000000
```

### 样例输出 #1

```text
21
32
1755658
```

### 样例输入 #2

```text
6 7
650000000 0 910000007 123456789 0 870000013
2 3 4 750000021
2 2 6 987654321
1 5 420000009
2 3 6 314159265
1 1 0
2 1 3 271828182
2 6 6 1000000000
```

### 样例输出 #2

```text
1783456817
894622424
2637616083
1181828189
1870000013
```

## 提示

### 样例解释 1

对第一个查询，$x$ 的变化过程为 $998244350,998244358,5,16,21$，因此输出 $21$。

经过第二个查询后，$A=(8,6,11,5)$。

对第三个查询，$x$ 的变化过程为 $10,16,27,32$，因此输出 $32$。

### 数据范围

- $1\leq N\leq 2\times 10^5$
- $1\leq Q\leq 2\times 10^5$
- $0\leq A_i\leq 10^9$
- 对于类型 1 查询，$1\leq i\leq N$，$0\leq x\leq 10^9$
- 对于类型 2 查询，$1\leq l\leq r\leq N$，$0\leq x\leq 10^9$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AALC001H 题解&浅谈线段树(8)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-14 15:34
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/kqj4gc2n

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)

[AALC001C 题解&浅谈线段树(3)](/article/yeugjc05)

[AALC001D 题解&浅谈线段树(4)](/article/b62j51wa)

[AALC001E 题解&浅谈线段树(5)](/article/oksqqc41)

[AALC001F 题解&浅谈线段树(6)](/article/o539enuv)

[AALC001G 题解&浅谈线段树(7)](/article/0md6vqj1)

本题是普通线段树的一个习题，所以直接进入题目。

[luogu link](/problem/AT_aalc001_h)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_h)

# Solution

注意到 $x+0=x$，所以线段树上二分查找区间最后一个 $0$ 的位置 $x$，查询 $[l,x]$ 的区间和并对 $998244353$ 取模，然后不取模查询 $[x+1,r]$ 的区间和，把两个数加起来就是答案了，只需要维护区间和和区间 min。

注意区间是否存在，注意还有一个 $x$。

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
const ll inf=9e18,maxn=2e5+1;
const i128 Inf=1e35;
ll n,a[maxn],q,tr[maxn*4],mn[maxn*4];
void pushup(ll u)
{
    tr[u]=tr[u*2]+tr[u*2+1],mn[u]=min(mn[u*2],mn[u*2+1]);
}
void build(ll u,ll l,ll r)
{
    if(l==r) return tr[u]=mn[u]=a[l],void();
    ll mid=(l+r)/2;
    build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll x)
{
    if(l==r) return tr[u]=mn[u]=x,void();
    ll mid=(l+r)/2;
    if(pos<=mid) modify(u*2,l,mid,pos,x);
    else modify(u*2+1,mid+1,r,pos,x);
    pushup(u);
}
ll query(ll u,ll l,ll r,ll ql,ll qr)
{
    if(ql<=l&&r<=qr) return tr[u];
    ll mid=(l+r)/2,ans=0;
    if(ql<=mid) ans+=query(u*2,l,mid,ql,qr);
    if(qr>mid) ans+=query(u*2+1,mid+1,r,ql,qr);
    return ans;
}
ll find(ll u,ll l,ll r,ll ql,ll qr)
{
    if(r<ql||qr<l||mn[u]) return -1;
    if(l==r) return l;
    ll mid=(l+r)/2,ans=find(u*2+1,mid+1,r,ql,qr);
    if(~ans) return ans;
    return find(u*2,l,mid,ql,qr);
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
            ll l,r,x,p;
            cin>>l>>r>>x,p=find(1,1,n,l,r);
            if(p<l) cout<<x+query(1,1,n,l,r)<<"\n"; // 没有 0，不用取模
            else if(l<=p&&p<r) cout<<(x+query(1,1,n,l,p))%998244353+query(1,1,n,p+1,r)<<"\n"; // 中间有 0，有一部分要取模
            else cout<<(x+query(1,1,n,l,r))%998244353<<"\n"; // 最后是 0，全都要取模
        }
    }
}
```
:::

---

### 题解 2：题解：AT_aalc001_h 加算と modulo 演算

- 作者：灵茶山艾府（UID 266651）
- 发布时间：2026-10-20 11:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/8zrkpnzx

提供一个纯树状数组做法。

用两棵树状数组，一棵维护 $a$ 的前缀和，另一棵（记作 $\textit{zeroT}$）维护 $a$ 的前缀中的 $0$ 的个数。

分类讨论：

- 如果 $[\ell,r]$ 中没有 $0$，那就是普通树状数组求子数组和。
- 否则，设 $i$ 是 $[\ell,r]$ 中最后一个 $0$ 的下标，用树状数组算出 $[\ell,i]$ 的和，以及 $[i,r]$ 的和（注意 $a[i]=0$，不影响和）。

如何求出最后一个 $0$ 的下标？设 $[1,r]$ 中的 $0$ 的个数为 $k$，在 $\textit{zeroT}$ 中做树状数组二分（$\texttt{kth}$），即可求出第 $k$ 个 $0$ 的下标，原理见 [OI Wiki](https://oi-wiki.org/ds/fenwick/#%E5%8D%95%E7%82%B9%E4%BF%AE%E6%94%B9%E6%9F%A5%E8%AF%A2%E5%85%A8%E5%B1%80%E7%AC%AC-k-%E5%B0%8F)。

AC 代码（Golang）：

```go
package main
import("bufio";."fmt"; "os")

type fenwick []int

func (t fenwick) update(i, val int) {
	for ; i < len(t); i += i & -i {
		t[i] += val
	}
}

func (t fenwick) pre(i int) (res int) {
	for ; i > 0; i &= i - 1 {
		res += t[i]
	}
	return
}

func (t fenwick) query(l, r int) int {
	return t.pre(r) - t.pre(l-1)
}

func (t fenwick) kth(k int) int {
	i := 0
	for bit := 1 << 17; bit > 0; bit >>= 1 {
		nxt := i | bit
		if nxt < len(t) && t[nxt] < k {
			k -= t[nxt]
			i = nxt
		}
	}
	return i + 1
}

func main() {
	in := bufio.NewReader(os.Stdin)
	out := bufio.NewWriter(os.Stdout)
	defer out.Flush()

	var n, q, x, op, l, r int
	Fscan(in, &n, &q)
	a := make([]int, n+1)
	t := make(fenwick, n+1)
	zeroT := make(fenwick, n+1)
	// O(n) 建树
	for i := 1; i <= n; i++ {
		Fscan(in, &a[i])
		t[i] += a[i]
		if a[i] == 0 {
			zeroT[i]++
		}
		j := i + i&-i
		if j <= n {
			t[j] += t[i]
			zeroT[j] += zeroT[i]
		}
	}

	const mod = 998244353
	for range q {
		Fscan(in, &op, &l, &r)
		if op == 1 {
			if a[l] == 0 {
				zeroT.update(l, -1)
			}
			if r == 0 {
				zeroT.update(l, 1)
			}
			t.update(l, r-a[l])
			a[l] = r
		} else {
			Fscan(in, &x)
			lz, rz := zeroT.pre(l-1), zeroT.pre(r)
			if lz == rz { // 区间没有 0
				Fprintln(out, x+t.query(l, r))
			} else {
				i := zeroT.kth(rz) // 区间最后一个 0 的下标
				Fprintln(out, (x+t.query(l, i))%mod+t.query(i, r))
			}
		}
	}
}
```

---

### 题解 3：题解：AT_aalc001_h 加算と modulo 演算

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 12:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/715io25c

### 题意

维护序列 $A$，支持单点修改。每次询问给定 $l,r,x$，从左到右模拟：

- $A_i=0$：$x \gets x \bmod 998244353$
- $A_i>0$：$x \gets x + A_i$

输出最终 $x$。

### 思路

**中间的所有取模操作，在模意义下都会被最后一次取模“吸收”。**

设 $[l,r]$ 内最后一个 $A_i=0$ 的位置为 $p$。

- 位置 $p$ 之前：无论中间取模多少次，最终到达 $p$ 时的值在模 $P$ 意义下等于 $x + \text{sum}(l,p-1)$。
- 位置 $p$：取模，得到 $(x + \text{sum}(l,p-1)) \bmod P < P$。
- 位置 $p$ 之后：没有 $0$ 了，只做加法，不会取模。

所以答案就是：$(x + \text{sum}(l,p-1)) \bmod P + \text{sum}(p+1,r)$

若区间内没有 $0$，答案直接是 $x + \text{sum}(l,r)$。

## 做法

线段树维护**区间和**和**区间内最右边**的 $0$ 的位置（不存在为 $0$）

查询时先找 $[l,r]$ 内最右边的 $0$（先查右儿子），再求两段区间和。

## 复杂度

$O((n+q)\log n)$。

## AC code

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int mod = 998244353;
const int N = 2e5 + 5;
int n, q;
int a[N];
struct node{
	int sum;
	int cnt;
	node(){
		sum = 0;
		cnt = 0;
	}
}tree[N << 2];
node pushup(node a, node b){
	node c;
	c.sum = a.sum + b.sum;
	if(b.cnt != 0){
		c.cnt = b.cnt;
	}else{
		c.cnt = a.cnt;
	}
	return c;
}
void build(int u,int l,int r){
	if(l == r){
		tree[u].sum = a[l];
		if(a[l] == 0){
			tree[u].cnt = l;
		}else{
			tree[u].cnt = 0;
		}
		return;
	}
	int mid = l + r >> 1;
	build(u << 1,l,mid);
	build(u << 1 | 1,mid + 1,r);
	tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
void update(int u,int l,int r,int x,int c){
	if(l == r){
		tree[u].sum = c;
		if(c == 0){
			tree[u].cnt = l;
		}else{
			tree[u].cnt = 0;
		}
		return;
	}
	int mid = l + r >> 1;
	if(x <= mid){
		update(u << 1,l,mid,x,c);
	}else{
		update(u << 1 | 1,mid + 1,r,x,c);
	}
	tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
int query1(int u,int l,int r,int L,int R){
	if(r < L || l > R){
		return 0;
	}
	if(L <= l && r <= R){
		return tree[u].sum;
	}
	int mid = l + r >> 1;
	return query1(u << 1,l,mid,L,R) + query1(u << 1 | 1,mid + 1,r,L,R);
}
int query2(int u,int l,int r,int L,int R){
	if(r < L || l > R){
		return 0;
	}
	if(L <= l && r <= R){
		return tree[u].cnt;
	}
	int mid = l + r >> 1;
	int lxy = query2(u << 1 | 1,mid + 1,r,L,R);
	if(lxy != 0){
		return lxy;
	}
	return query2(u << 1,l,mid,L,R);
}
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
			int i,x;
			cin >> i >> x;
			update(1,1,n,i,x);
		}else{
			int l,r,x;
			cin >> l >> r >> x;
			int p = query2(1,1,n,l,r);
			if(p == 0){
				cout << x + query1(1,1,n,l,r) << endl;
			}else{
				cout << (x + query1(1,1,n,l,p - 1)) % mod + query1(1,1,n,p + 1,r) << endl;
			}
		}
	}
	return 0;
}
```

[赛时 AC 记录](https://atcoder.jp/contests/aalc001/submissions/79987920)

---

### 题解 4：题解：AT_aalc001_h 加算と modulo 演算

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 22:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xlepohx8

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

> 应当补充对解法进一步的说明，解法应在代码外使用正常文字书写，而不应只体现在代码中。

这种题有什么可解释的。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_h)。

超级简单题，就是从区间开始到最后一个 $0$ 出现的位置的区间和（取模）加上另一半区间的区间和（不取模）。

因为它是遇到 $0$ 就取模，所以最后一个 $0$ 之前的区间要取模，之后没有 $0$ 了，就不用取模了。

那就维护最后一个 $0$ 出现的位置，维护区间和，没了。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010, mod = 998244353;

int a[N];
namespace Segment_Tree
{
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Info { int lst, sum; };
	inline Info push_up (const Info &l, const Info &r)
	{
		Info T;
		T.lst = max(l.lst, r.lst); T.sum = l.sum + r.sum;
		return T;
	}
	
	struct Sgt { int l, r; Info w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r }; sgt[u].w = (Info) { (a[l] == 0 ? l : -1), a[l] };
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r) { sgt[u].w = (Info) { (k == 0 ? x : -1), k }; return ; }
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (x <= mid) update(ls, x, k);
		if (x > mid)  update(rs, x, k);
		push_up(u);
	}
	inline Info query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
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
		int opt; scanf("%lld", &opt);
		if (opt == 1)
		{
			int i, x; scanf("%lld %lld", &i, &x);
			update(1, i, x);
		}
		else if (opt == 2)
		{
			int l, r, x; scanf("%lld %lld %lld", &l, &r, &x);
			int lst = query(1, l, r).lst;
			if (lst == -1) printf("%lld\n", x + query(1, l, r).sum);
			else printf("%lld\n", (x + query(1, l, lst).sum) % mod + (lst != r ? query(1, lst + 1, r).sum : 0));
		}
	}
	return 0;
}
```

:::

---

### 题解 5：题解：AT_aalc001_h 加算と modulo 演算

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-13 19:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l0eios0q

急转弯题。

想到了那句什么话来着，~取模只有零次和无数次！~

观察 $x$ 从 $l$ 走到 $r$ 的过程，发现只有最后一次取模是有用的~一次取模等于无数次取模~。

所以我们只需要记录区间最后一个 $0$ 即可，合并、修改都是简单的。

实现就是 $x$ 加上区间最后一个 $0$ 前面的所有数然后取模，然后再加上最后的 $0$ 后面的所有数就行了。

注意区间有没有 $0$。

### code

```cpp
const int N = 2e5 + 2 ;
const ll MOD = 998244353 ;
int n,q ;
ll a[N] ;
struct st {
	ll sum ;
	int p ;
	st () {sum = p = 0 ;}
} ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	st t[N << 2] ;
	inline st merge (const st &a,const st &b) {
		st c ;
		c.sum = a.sum + b.sum ;
		c.p = max(a.p,b.p) ;
		return c ;
	}
	inline void pushup (fi u) {
		t[u] = merge(t[ls(u)],t[rs(u)]) ;
	}
public :
	inline void build (fi u,fi l,fi r) {
		if (l == r) {
			t[u].sum = a[l] ;
			t[u].p = (a[l] == 0 ? l : 0) ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u) ;
	}
	inline void update (fi u,fi l,fi r,fi x,fl k) {
		if (l == r) {
			t[u].sum = k ;
			t[u].p = (k == 0 ? l : 0) ;
			return ;
		}
		if (x <= mid) update(ls(u),l,mid,x,k) ;
		else update(rs(u),mid + 1,r,x,k) ;
		pushup(u) ;
	}
	inline st query (fi u,fi l,fi r,fi L,fi R) {
		if (L <= l && r <= R) return t[u] ;
		if (R <= mid) return query(ls(u),l,mid,L,R) ;
		if (L > mid) return query(rs(u),mid + 1,r,L,R) ;
		return merge(query(ls(u),l,mid,L,R),query(rs(u),mid + 1,r,L,R)) ;
	}
#undef mid
#undef ls
#undef rs
} ;
ST T ;
inline void solve () {
	read(n,q) ;
	for (re int i = 1 ; i <= n ; ++i) read(a[i]) ;
	T.build(1,1,n) ;
	while (q--) {
		re int op ;
		read(op) ;
		if (op == 1) {
			re int x ;
			re ll k ;
			read(x,k) ;
			a[x] = k ;
			T.update(1,1,n,x,k) ;
		}
		if (op == 2) {
			re int l,r ;
			re ll x ;
			read(l,r,x) ;
			st res = T.query(1,1,n,l,r) ;
			re int p = res.p ;
			if (p < l) {
				write(x + res.sum,endl) ;
			} else {
				re ll ans = (x + T.query(1,1,n,l,p).sum) % MOD ;
				if (p < r) ans += T.query(1,1,n,p + 1,r).sum ;
				write(ans,endl) ;
			}
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

