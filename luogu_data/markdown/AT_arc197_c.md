# AT_arc197_c [ARC197C] Removal of Multiples

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 贪心, 线段树, 树状数组, 素数判断
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc197_c

## 题目描述

你有一个包含所有正整数的无限集 $S$。

你要对它进行 $Q$ 次操作。每次操作有两个参数 $(A_i,B_i)$，你首先要移除 $S$ 中所有 $A_i$ 的倍数，然后输出 $S$ 中第 $B_i$ 小的数字。

容易证明**在此题的数据范围下** $S$ 总为无限集。

## 输入格式

第一行一个整数 $Q(1\le Q\le 10^5)$。\
接下来 $Q$ 行，每行两个整数 $A_i,B_i(2\le A_i\le 10^9,1\le B_i\le 10^5)$。

## 输出格式

输出 $Q$ 行，第 $i$ 行一个整数表示第 $i$ 次操作后的询问的答案。

## 样例

### 样例输入 #1

```text
5
5 10
6 1
6 10
9 10
123456789 111
```

### 样例输出 #1

```text
12
1
14
16
178
```

## 提示

**样例解释**

为了方便我们将只展示 $S$ 的前几项。

- 进行操作前，$S=\{1,2,3,4,5,6,7,8,9,10,\cdots\}$。
- 第一次操作移除了 $S$ 中 $5$ 的倍数，$S=\{1,2,3,4,6,7,8,9,11,12,\cdots\}$。
- 第二次操作移除了 $S$ 中 $6$ 的倍数，$S=\{1,2,3,4,7,8,9,11,13,14,\cdots\}$。
- 第三次操作移除了 $S$ 中 $6$ 的倍数，$S=\{1,2,3,4,7,8,9,11,13,14,\cdots\}$。
- 第四次操作移除了 $S$ 中 $9$ 的倍数，$S=\{1,2,3,4,7,8,11,13,14,16,\cdots\}$。
- 第五次操作移除了 $S$ 中 $123456789$ 的倍数，$S=\{1,2,3,4,7,8,11,13,14,16,\cdots\}$。

By @[chenxi2009](/user/1020063)

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：Walrus（UID 908424）
- 发布时间：2025-05-08 15:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2lya5x8s

upd：幼年痴呆记性不好上界记错了。

## Solution

题目中所求的集合第 $k$ 大可以通过线段树或者主席树简单维护。

考虑如何快速修改，一个简单的方式是对于每个 $x$ 直接枚举其倍数，但上界是什么？

发现题目中 $B_i\leq 2\times 10^5$，并且一个质数 $p$ 只会在 $A_i=p$ 的时候被删除，所以答案上界至多为第 $2\times 10^5$ 个质数，当时看的这个数是 $2750159$ 也即 $3\times 10^6$，于是直接暴力修改即可，注意不要删已经删过的数。

```cpp
#include <bits/stdc++.h>
#define FASTIO ios::sync_with_stdio(0), cin.tie(nullptr), cout.tie(nullptr)
#define rep(i, j, k) for (int i = j; i <= k; ++i)
#define pre(i, j, k) for (int i = j; i >= k; --i)
#define PII pair<int, int>
#define fi first
#define se second
#define pb push_back
#define lb lower_bound
#define ub upper_bound
#define inf 0x3fffffff
#define iv inline void
#define il inline int
#define ic inline char
#define int long long

//#define getchar getchar_unlocked
//#define putchar putchar_unlocked

using LL = long long;
using i64 = __int128;
using namespace std;

const int N = 4e6 + 5;
const int mod = 376544743;

#define cmax(a, b) (a = a > b ? a : b)
#define cmin(a, b) (a = a < b ? a : b)
#define cadd(a, b) (a = ((a + b) % mod + mod) % mod)
#define cdel(a, b) (a = ((a - b) % mod + mod) % mod)

int n, m, q, pr[N], vis[N];

namespace T {
	int s[N << 2];
	#define ls (p << 1)
	#define rs (p << 1 | 1)
	#define mid (l + r >> 1)
	void build(int p = 1, int l = 1, int r = n) {
		s[p] = r - l + 1;
		if(l == r) return;
		build(ls, l, mid), build(rs, mid + 1, r);
	}
	void upd(int x, int p = 1, int l = 1, int r = n) {
		if(l > x || r < x) return; --s[p];
		if(l == r) return;
		upd(x, ls, l, mid), upd(x, rs, mid + 1, r);
	}
	int ask(int k, int p = 1, int l = 1, int r = n) {
		if(l == r) return l;
		if(s[ls] < k) return ask(k - s[ls], rs, mid + 1, r);
		return ask(k, ls, l, mid);
	}
}



void init(int n) {
	rep(i, 2, n) {
		if(!vis[i]) pr[++m] = i;
		for(int j = 1; j <= m && i * pr[j] <= n; ++j) {
			vis[i * pr[j]] = 1;
			if(i % pr[j] == 0) break;
		}
	}
}

void era(int x) {
	if(vis[x]) return;
	for(int i = x; i <= n; i += x) if(!vis[i]) vis[i] = 1, T::upd(i);
}


void sol() {
	memset(vis, 0, sizeof vis); T::build();
	cin >> q;
	while(q--) {
		int A, B;
		cin >> A >> B;
		if(A <= n) era(A);
		cout << T::ask(B) << '\n';
	}
}

signed main() {
	FASTIO;
	init(4e6); n = pr[200000];
	int _; _ = 1;
	while(_--) sol();
	
	return 0;
}
```

---

### 题解 2：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-05-05 09:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/aavf8rc7

## 思路分析

很重要的有三点性质：

1. 调和级数 $O(n\log n)$；
2. 如果一个数被删，就不可能去删掉别的更多的数；
3. 一个质数只能被自己删掉。

所以说，删除的复杂度是严格小于 $V\log V$，大概有 $\frac{1}{50}$ 常数。你可以暴力的修改他，只要他是 $O(1)$ 的。查询也不需要特别快，$O(\log n)$ 或者 $O(\sqrt n)$ 都能接受。

$3$ 性质其实限制了答案最大为第 $2\times 10^5$ 个质数。

所以，手打一个分块不就行了？代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
int t, n, m, sz = ceil(sqrt(2750160)); 
bool ext[2750160]; int cnt[1660];
#define blk(i) ((i - 1) / sz + 1)
inline void del(int v) {
	for (int i = v;i < 2750160;i += v)
		if (ext[i]) ext[i] = 0, cnt[blk(i)]--;
}
inline int que(int v) {
	int bk = 0;
	while (v > cnt[bk + 1])
		bk++, v -= cnt[bk];
	bk = sz * bk + 1;
	while (1)
		if (ext[bk] && !--v)
			return bk;
		else bk++;
}
signed main() {
	ios::sync_with_stdio(0);
	memset(ext, 1, sizeof ext);
	for (int i = 1;i != 2750160;++i)
		cnt[blk(i)]++;
	for (cin >> t;t;t--) {
		cin >> n >> m;
		if (n < 2750160 && ext[n]) del(n);
		cout << que(m) << endl;
	}
}
```

---

### 题解 3：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：Double_Light（UID 761137）
- 发布时间：2025-05-08 21:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s1tj2emj

每次只会删除一个质数，删除操作最多 $10^5$ 次，所以前 $2\times10^5$ 个质数在所有操作结束之后至少还剩下 $10^5$ 个。

只会查询集合中前 $10^5$ 小的数，那么查询的答案不会超过第 $2\times10^5$ 个质数。由于质数的密度是 $\dfrac{1}{\ln n}$ 级别的，这个质数的值大概在 $n=4\times 10^6$ 左右，所以我们只维护前 $n$ 个数是否在集合中就可以。

如果遇到删除操作，我们看一下这个数的倍数之前是不是已经被删了。如果没有，暴力删除这个数的倍数。根据调和级数，这个复杂度是 $O(n\ln n)$ 的。我们再用值域树状数组维护一下 $1\sim x$ 的数中有多少数没被删除，于是时间复杂度大概是 $O(n\log^2n)$。

遇到查询操作直接二分答案，然后上树状数组上查。这个复杂度也是 $O(n\log^2n)$ 的。

于是就做完了。

---

### 题解 4：AT_arc197_c 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2025-05-08 08:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rjquey7w

考虑前 $2\times 10^5$ 个素数，每次至多删掉一个，因此，答案必然小于第 $2\times 10^5$ 个素数，大概是 $3\times 10^6$ 左右。然后就是暴力删除，在线段树什么上面维护一下，就好了。

一个 corner 是注意不要删除已经被删除的，这样会 TLE。

```cpp
#include<bits/stdc++.h>
#define ls (p << 1)
#define rs (p << 1 | 1)
#define mid (l + r >> 1)
using namespace std;
const int N = 3e6 + 5;
int q, a, b, prim[N], cnt, tr[N << 2];
bool vis[N];
inline void init(int n){
    for(int i = 2; i <= n; i++) {
        if(!vis[i]){
            prim[++cnt] = i;
        }
        vis[i] = false;
        for(int j = 1; j <= cnt && i * prim[j] <= n; j++){
            vis[i * prim[j]] = 1;
            if(i % prim[j] == 0) break ;
        }
    }
}
inline void build(int p, int l, int r){
    tr[p] = r - l + 1;
    if(l == r) return ;
    build(ls, l, mid), build(rs, mid + 1, r);
}
inline void upd(int p, int l, int r, int x){
    tr[p]--;
    if(l == r) return ;
    if(mid >= x) upd(ls, l, mid, x);
    else upd(rs, mid + 1, r, x);
}
inline int find(int p, int l, int r, int x){
    if(tr[p] < x) assert(false);
    if(l == r) return l;
    if(tr[ls] >= x) return find(ls, l, mid, x);
    return find(rs, mid + 1, r, x - tr[ls]);
}
int main(){
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    init(N - 5);
    build(1, 1, N - 5);
    // cerr << cnt << endl;
    scanf("%d", &q);
    while(q--){
        scanf("%d%d", &a, &b);
        if(a <= N - 5 && !vis[a]) for(int i = a; i <= N - 5; i += a) if(!vis[i]){
            vis[i] = true;
            upd(1, 1, N - 5, i);
        }
        printf("%d\n", find(1, 1, N - 5, b));
    }
    return 0;
}
```

---

### 题解 5：ARC197C

- 作者：Fearlessy（UID 1268478）
- 发布时间：2025-11-20 18:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/800g72wh

什么神秘题。

正常做感觉不太能做。注意到 $B_i \le 10^5$。考虑在这上面做文章。我们考虑答案最大能到多少。

显然每次删质数删的是最多的。假设 $10^5$ 次操作每次都删了一个质数，那么最后一次查第 $10^5$ 小的数，答案的最大值就不会超过第 $2\times 10^5$ 个质数。实际会更小。这个很好理解。

本地算一下第 $2 \times 10^5$ 个质数是 $2750159$。是 $V = 3 \times 10^6$ 量级。于是可以暴力修改。调和级数证明暴力修改是 $\mathcal{O(n\ln n)}$ 的。注意不要重复修改同个数。

考虑查询。容易想到二分答案。咋判断 $x$ 是否还在呢？使用值域 bit 维护 $[x,V]$ 中数出现的个数即可。时间复杂度 $\mathcal{O(n \log^2 n)}$。

实际上可以使用值域 sgt。在 sgt 上二分可以去掉一个 log。不过得益于 sgt 的大常数两个东西跑的应该差不多快。

[Submission](https://atcoder.jp/contests/arc197/submissions/71084185)

---

### 题解 6：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：Toorean（UID 188850）
- 发布时间：2025-10-22 13:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qdb6bots

> 给出包含所有正整数的无限集 $S$。
>
> 每次 $Q$ 次操作 $(A,B)$，先删掉 $S$ 中 $A$ 的倍数，再查询第 $B$ 小的数字。
>
> $Q\le 10^5,2\le A\le 10^9,B\le 10^5$。

敏锐地观察到从小到大筛，每次筛掉的数一定是越来越少。且按照质数筛，应该是筛的最多的。

因此考虑钦定一个值域 $V$，每次筛掉 $V$ 内的数字。

由于至多筛 $Q=1\times 10^5$ 次，考虑筛前 $1\times 10^5$ 个质数，打表发现 $V$ 取 $3\times 10^6$ 时能剩 $116817$ 个数。所以把值域设为 $V=3\times 10^6$，每次筛掉该值域内的数即可。

这个可以用树状数组统计，查询直接在树状数组上二分即可。实测，$2\log $ 做法仍然跑的飞快。

```cpp
#include <iostream>

using namespace std;

const int N = 3e6 + 10;

char mn[N];

struct BIT {
    int t[N], n;
    int lb (int x) { return x & -x; }
    void init (int x) { n = x; for (int i = 1; i <= n; i ++) t[i] = 0; }
    void add (int x, int k) { for (; x <= n; x += lb (x)) t[x] += k; }
    int qry (int x) { int ret = 0; for (; x; x -= lb (x)) ret += t[x]; return ret; }  
    int qry_kth_ (int u) {
        int pos = 0, np;
        for (int i = 21; ~i; i --) 
            if ((np = pos | (1 << i)) <= n && t[np] < u)
                pos = np, u -= t[np];
        return pos + 1;
    }
} t;

int main (void) {

    t.init (3e6); for (int i = 1; i <= 3e6; i ++) t.add (i, 1);
    int q; scanf ("%d", &q); 
    while (q --) {
        int u, v; scanf ("%d%d", &u, &v);
        if (u <= 3e6 && !mn[u]) for (int i = u; i <= 3e6; i += u) if (!mn[i]) t.add (i, -1), mn[i] = 1;
        printf ("%d\n", t.qry_kth_ (v));
    }

    return 0;
}
```

---

### 题解 7：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-09-12 22:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7f1w0eo8

## Solution AT_arc197_c

### Idea

本题解主要说明 $3\times 10^6$ 是怎么来的。

首先，我们的查询操作不会超过 $10^5$ 次。又因为最大可以输出第 $10^5$ 个元素，所以前 $2\times 10^5$ 个质数中，操作完成之后至少有 $10^5$ 个幸存。

所以理论来说，答案的最大值应该是第 $2\times 10^5$ 个质数。

那么如何说明答案的理论上界不会更小呢？

我们考虑抛掉前 $10^5$ 个质数。不难发现，第 $100001$ 个质数是 $1299721$（可以考虑线性筛），第 $200000$ 个质数是 $2790159$。

由于质因数中不能有前 $100000$ 个质数，不难发现满足这个条件的最小合数 $1299721^2$ 远大于 $2790159$，所以答案最大值就是 $2790159$，可以看做 $n=3\times 10^6$。

然后我们考虑暴力枚举 $a$ 的倍数，然后如果没有被删过，就暴力修改。查询可以在线段树上二分。

查询是 $\operatorname{O}(\log n)$ 很显然，而且由于每个数只会被修改一次，所以修改的总复杂度是 $\operatorname{O}(n\log n)$，总复杂度是 $\operatorname{O}(n\log n)$。

ATC 的快机子和 $4$ 秒的时限叠加，可以通过。

### Code

```
#include<bits/stdc++.h>
#define ls (now<<1)
#define rs ((now<<1)|1)
using namespace std;
const int N=3000005;
int tr[N<<2],vis[N],n=3000000;
int q;
void pushup(int now){
	tr[now]=tr[ls]+tr[rs];
}
void build(int l,int r,int now){
	if(l==r){
		tr[now]=1;return;
	}
	int mid=(l+r)>>1;
	build(l,mid,ls);build(mid+1,r,rs);
	pushup(now);
}
void update(int now,int l,int r,int pos){
	if(l==r){
		tr[now]--;
		return;
	}
	int mid=(l+r)>>1;
	if(pos<=mid)update(ls,l,mid,pos);
	else update(rs,mid+1,r,pos);
	pushup(now);
}
int query(int now,int l,int r,int k){
	if(l==r)return l;
	int mid=(l+r)>>1;
	if(tr[ls]>=k)return query(ls,l,mid,k);
	else return query(rs,mid+1,r,k-tr[ls]);
}
int main(){
	scanf("%d",&q);
	build(1,n,1);
	for(int a,b;q;q--){
		scanf("%d%d",&a,&b);
		if(a<=n&&!vis[a]){
			for(int i=a;i<=n;i+=a){
				if(!vis[i]){
					vis[i]=1;
					update(1,1,n,i);
				}
			}
		}
		printf("%d\n",query(1,1,n,b));
	}
	return 0;
}
```

下面是求第 $100000$ 和第 $200000$ 个质数的代码。

```
#include<iostream>
using namespace std;
int prime[10000001],p,a[10000001],n;
void Prime(){
	for(int i=2;i<=n;i++){
		if(a[i]==0)prime[++p]=i;
		for(int j=1;j<=p&&prime[j]*i<=n;j++){
			a[prime[j]*i]=1;
			if(i%prime[j]==0)break;
		}
	}
}
void Write(){
	cout<<prime[100000]<<' '<<prime[100001]<<' '<<prime[200000];
}
int main(){
	n=10000000;
	Prime();
	Write();
	return 0;
}
```

---

### 题解 8：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：千花秋雨（UID 826079）
- 发布时间：2025-09-10 20:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qb2uxah8

豪题。

---
注意到题目容斥复杂不可做。

注意到 $B_i$ 很小。

猜测答案不会很大，有时间复杂度范围内的上界。

注意到，删数字最狠的时候，小的数少（因为被删掉了）。第 $B_i$ 个数就比其它情况更大，那么这个极端情况下的第 $B_i$ 个数，就是我们找的上界。

注意到质数的倍数最不易与其它数倍数重复。所以删的较狠。

在最坏情况，我们删了前 $10^5$ 个质数的倍数。剩下的数里，第 $10^5$ 小的数也不会超过第 $2×10^5$ 个质数（实际会更小，因为剩下的数里还有非质数）。

线性筛筛出第 $2\times 10^5$ 个质数大小为 $2750159$。那么定上界 $lim=28000000$。

---


如果 $A_i > lim$，它的倍数超过 $lim$，不在维护的范围内，删了也不影响答案。

否则就把 $[1,lim]$ 中所有 $A_i$ 的倍数标记为被删，用树状数组记录。

二分查找 $[1,lim]$。记录 $num_x$ 表示 $[1,x]$ 内被删的数个数。

找到最小的 $x$，使得 $x-num_x \geq B_i$，这个 $x$ 就是答案。

---

### 题解 9：题解：AT_arc197_c 移除倍数

- 作者：ran_qwq（UID 743048）
- 发布时间：2025-05-10 22:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/47echqga

下面设 $B=\max b_i$。

一个质数 $x$ 被删掉当且仅当 $a_i=x$ 时，所以答案一定不超过第 $2B$ 个质数（小于 $3\times10^6$）。

考虑维护 $\le3\times10^6$ 的集合 $S$。删数时暴力删 $a_i$ 的倍数，如果 $a_i$ 以前出现过就不删。查询时求第 $b_i$ 小数，可以用树状数组/线段树/平衡树实现。赛时用的平衡树，常数巨大。

```cpp
#include<bits/stdc++.h>
#define il inline
#define ui unsigned int
#define ll long long
#define ull unsigned ll
#define lll __int128
#define db double
#define ldb long double
#define pii pair<int,int>
#define vi vector<int>
#define vpii vector<pii>
#define fir first
#define sec second
#define gc getchar
#define pc putchar
#define pb push_back
#define lb lower_bound
#define ub upper_bound
#define pct __builtin_popcount
#define mst(a,x) memset(a,x,sizeof a)
#define mcp(a,b) memcpy(a,b,sizeof b)
using namespace std;
const int N=3e6,INF=0x3f3f3f3f,MOD=998244353;
const ll INFll=0x3f3f3f3f3f3f3f3f;
il int rd() {int x=0,f=1; char ch=gc(); while(ch<'0'||ch>'9') {if(ch=='-') f=-1; ch=gc();} while(ch>='0'&&ch<='9') x=x*10+ch-'0',ch=gc(); return x*f;}
il ll rdll() {ll x=0; int f=1; char ch=gc(); while(ch<'0'||ch>'9') {if(ch=='-') f=-1; ch=gc();} while(ch>='0'&&ch<='9') x=x*10+ch-'0',ch=gc(); return x*f;}
il void wr(int x) {if(x==INT_MIN) return printf("-2147483648"),void(); if(x<0) return pc('-'),wr(-x); if(x<10) return pc(x+'0'),void(); wr(x/10),pc(x%10+'0');}
il void wrll(ll x) {if(x==LLONG_MIN) return printf("-9223372036854775808"),void(); if(x<0) return pc('-'),wrll(-x); if(x<10) return pc(x+'0'),void(); wrll(x/10),pc(x%10+'0');}
il void wr(int x,const char *s) {wr(x),printf("%s",s);}
il void wrll(ll x,const char *s) {wrll(x),printf("%s",s);}
il int vmod(int x) {return x>=MOD?x-MOD:x;}
il int vadd(int x,int y) {return vmod(x+y);}
il int vsub(int x,int y) {return vmod(x-y+MOD);}
il int vmul(int x,int y) {return 1ll*x*y%MOD;}
il int qpow(int x,int y) {int r=1; for(;y;y>>=1,x=vmul(x,x)) if(y&1) r=vmul(r,x); return r;}
il void cadd(int &x,int y) {x=vmod(x+y);}
il void csub(int &x,int y) {x=vmod(x-y+MOD);}
il void cmul(int &x,int y) {x=vmul(x,y);}
il void cmax(int &x,int y) {x<y&&(x=y);}
il void cmaxll(ll &x,ll y) {x<y&&(x=y);}
il void cmin(int &x,int y) {x>y&&(x=y);}
il void cminll(ll &x,ll y) {x>y&&(x=y);}
int n,vs[N+10],bk[N+10];
struct FHQ {
	int rt,tt;
	struct NODE {int sz,vl,vr,ls,rs;} tr[N+10];
#define sz(id) tr[id].sz
#define vl(id) tr[id].vl
#define vr(id) tr[id].vr
#define ls(id) tr[id].ls
#define rs(id) tr[id].rs
	il void pu(int u) {sz(u)=sz(ls(u))+sz(rs(u))+1;}
	void spt(int u,int k,int &x,int &y) {
		if(!u) return x=y=0,void();
		if(vl(u)<k) x=u,spt(rs(u),k,rs(u),y);
		else y=u,spt(ls(u),k,x,ls(u));
		pu(u);
	}
	int mg(int x,int y) {
		if(!x||!y) return x|y;
		if(vr(x)<vr(y)) {rs(x)=mg(rs(x),y),pu(x); return x;}
		ls(y)=mg(x,ls(y)),pu(y); return y;
	}
	void ins(int k) {
		int x,y,u;
		spt(rt,k,x,y),tr[u=++tt]={1,k,rand()<<15|rand()},rt=mg(mg(x,u),y);
	}
	void del(int k) {
		int x,y,z;
		spt(rt,k,x,y),spt(y,k+1,y,z);
		if(y) y=mg(ls(y),rs(y)); rt=mg(mg(x,y),z);
	}
	int gvl(int k) {
		int u=rt;
		while(1) {
			if(sz(ls(u))+1>k) u=ls(u);
			else if(sz(ls(u))+1==k) break;
			else k-=sz(ls(u))+1,u=rs(u);
		}
		return vl(u);
	}
} fhq;
//int _vs[N+10];
void QwQ() {
	n=rd();
	for(int i=1;i<=N;i++) fhq.ins(i);
//	for(int i=2;i<=N;i++) for(int j=i*2;j<=N;j+=i) _vs[j]=1;
//	for(int i=1;i<=10;i++) wr(_vs[i]," ");
//	exit(0);
	for(int a=1,b;n--;) {
//		a++;
//		while(_vs[a]) a++;
//		b=1e5;
		a=rd(),b=rd();
		if(a<=N&&!vs[a]) {
			vs[a]=1;
			for(int i=a;i<=N;i+=a) if(!bk[i]) bk[i]=1,fhq.del(i);
		}
		wr(fhq.gvl(b),"\n");
	}
}
signed main() {
//	freopen("in.in","r",stdin);
//	freopen("out.out","w",stdout);
	int T=1; while(T--) QwQ();
}
```

---

### 题解 10：题解：【ARC197 C】Removal of Multiples

- 作者：JXR_Kalcium（UID 1069167）
- 发布时间：2025-05-10 19:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jjyefec2

## 题目大意

定义所有正整数集合为 $S$，现有 $Q$ 次操作，每次操作给定 $(A,B)$，表示先移除 $S$ 中 $A$ 的所有倍数，然后求出 $S$ 中第 $B$ 小的数字，数据范围 $Q,B\le 10^5$。

## 解题思路

因为 $Q,B\le 10^5$，所以如果每次都删最小的前 $10^5$ 个质数，最后一次查询第 $10^5$ 个数即可最大化答案，计算可得答案即为第 $2\times 10^5$ 个质数 $N=2750159$，所以最终答案不会超过 $N$。于是即可每次查询暴力删掉 $A$ 的所有倍数（前提是 $A\le N$），并使用树状数组维护到数字 $i$ 时 $1\sim i$ 有多少数没有被删掉。最后查询第 $B$ 个数时只需在树状数组上二分答案，运用均摊可得时间复杂度 $O(Q\log^2N)$。

## AC 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define endl putchar(10)
#define spc putchar(32)
#define R register
#define lowbit(x) x&-x
using namespace std;
#ifndef ONLINE_JUDGE
#define debug(x) cerr << #x << " = " << x, endl
#endif

inline ll read()
{
    ll x=0,f=1; char c=getchar();

    while(c<48 || c>57)
    {
        if(c=='-') f=-1;
        c=getchar();
    }

    while(c>47 && c<58)
    x=(x<<1)+(x<<3)+c-48, c=getchar();
    return x*f;
}

inline void write(ll x)
{
    static ll sta[41]; ll top=0;
    if(x<0) putchar('-'), x=-x;
    do sta[top++]=x%10, x/=10; while(x);
    while(top) putchar(sta[--top]+48);
}

ll q,x,y,bz[3000001],v[3000001],t[3000001],l,r,mid;
void add(ll x, ll y)
{while(x<3e6) t[x]+=y, x+=lowbit(x);}

ll find(ll x)
{
	ll res=0; while(x) res+=t[x],
	x-=lowbit(x); return res;
}

int main()
{
	q=read(); for(R int i=1; i<3e6; ++i) add(i,1);
	
	while(q--)
	{
		x=read(); y=read(); l=0; r=3e6;
		
		if(x<3e6 && !bz[x])
		{
			for(R int i=x; i<3e6; i+=x)
			{
				if(!v[i]) add(i,-1), v[i]=1;
			}
			
			bz[x]=1;
		}
		
		while(l<r-1)
		{
			mid=l+r>>1;
			if(find(mid)<y) l=mid;
			else r=mid;
		}
		
		write(r); endl;
	}

    return 0;
}
```

---

### 题解 11：题解：AT_arc197_c [ARC197C] Removal of Multiples

- 作者：Crazyouth（UID 766339）
- 发布时间：2025-05-08 11:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6e9beu3u

## 分析

我们发现第 $b$ 个数不会太大，只有 $O(b\ln b)$ 量级，所以我们用树状数组维护 $1\sim 4\times 10^6$ 的数，删除的时候直接暴力删除（即把树上该位置赋值为 $0$），复杂度 $O(n\log n)$（当然这是不重复删除的时候），查询的时候树状数组二分，找到 $x$ 满足树状数组上前缀和等于 $b$ 的数，且本身未被删除。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
int tr[4000010];
void upd(int k,int c)
{
	while(k<=4e6)
	{
		tr[k]+=c;
		k+=k&-k;
	}
}
int qry(int k)
{
	int ret=0;
	while(k)
	{
		ret+=tr[k];
		k-=k&-k;
	}
	return ret;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	for(int i=1;i<=4e6;i++) upd(i,1);
	int q;
	cin>>q;
	while(q--)
	{
		int a,b;
		cin>>a>>b;
		if(a<=4e6&&qry(a)-qry(a-1))
		{
			for(int i=a;i<=4e6;i+=a)
			if(qry(i)-qry(i-1)) upd(i,-1);
		}
		int l=0,r=4e6,mid,res;
		while(l<=r)
		{
			mid=l+r>>1;
			if(qry(mid)==b&&qry(mid-1)==b-1)
			{
				cout<<mid<<'\n';
				goto E;
			}
			if(qry(mid)>=b) r=mid-1;
			else l=mid+1;
		}
		E:;
	}
}

---

### 题解 12：题解：AT_arc197_c 移除倍数

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-05-10 14:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ssxoic73

## 思路

看起来似乎是奇奇怪怪的容斥，但发现数据满足 $B_i \le 10^5$，直觉告诉我们答案不会太大。

然后考虑证明，发现删得最多的情况是每个 $A_i$ 都是质数，此时答案最大是第 $2 \times 10^5$ 个质数，大概是 $3 \times 10^6$。

那么此时就简单了，直接上树状数组，然后二分查找即可，时间复杂度：$O(Q \log^2n)$，$4$ 秒时限完全不虚。

## code

[link](https://atcoder.jp/contests/arc197/submissions/65518379)

---

