# AT_abc417_f [ABC417F] Random Gathering

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 线段树, 颜色段均摊（珂朵莉树 ODT）, 期望
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc417_f

## 题目描述

有 $N$ 个盘子，按照盘子 $1$、盘子 $2$、$\ldots$、盘子 $N$ 的顺序从左到右排列。最开始，盘子 $i$（$1\leq i\leq N$）中有 $A_i$ 个石子。

对这些盘子进行 $M$ 次操作。第 $i$ 次操作（$1\leq i\leq M$）会给出两个整数 $L_i, R_i$，依次进行如下操作：

- 将盘子 $L_i$、盘子 $L_i+1$、$\ldots$、盘子 $R_i$ 这 $R_i-L_i+1$ 个盘子中的所有石子全部从盘子上取下。
- 从 $L_i$ 到 $R_i$ 之间的整数中等概率随机选取一个，记为 $x$。
- 将所有取下的石子全部放到盘子 $x$ 上。

对于 $i=1,2,\ldots,N$，请你求出 $M$ 次操作全部结束后，每个盘子 $i$ 上石子的期望个数，结果对 $998244353$ 取模。

所谓对 $998244353$ 取模的期望，是指期望值一定是有理数。在本题的约束下，若将其表示为最简分数 $\frac{P}{Q}$，则 $Q\not\equiv 0\pmod{998244353}$ 也成立。因此，存在唯一的整数 $R$ 满足 $R\times Q\equiv P\pmod{998244353},\ 0\leq R<998244353$。本题要求的就是这个 $R$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $M$  
> $A_1$ $A_2$ $\ldots$ $A_N$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_M$ $R_M$

## 输出格式

请输出 $N$ 个整数，用空格隔开。第 $i$ 个（$1\leq i\leq N$）表示 $M$ 次操作全部结束后，盘子 $i$ 上石子的期望个数对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
7 4
30 10 40 10 50 90 20
4 6
5 7
1 6
3 7
```

### 样例输出 #1

```text
35 35 36 36 36 36 36
```

### 样例输入 #2

```text
2 1
0 1
1 2
```

### 样例输出 #2

```text
499122177 499122177
```

### 样例输入 #3

```text
15 10
61477244 450343304 812961384 836482955 280670539 405068748 318805088 304825858 518212597 316347783 589272551 505875419 944071276 364842194 5376942
2 11
5 9
8 15
6 7
6 8
1 2
1 10
4 9
12 15
6 11
```

### 样例输出 #3

```text
449356308 449356308 449356308 449356308 449356308 648148154 648148154 648148154 648148154 648148154 648148154 643863031 643863031 643863031 643863031
```

## 提示

## 数据范围

- $1\leq N\leq 2\times 10^5$
- $1\leq M\leq 2\times 10^5$
- $0\leq A_i<998244353\ (1\leq i\leq N)$
- $1\leq L_i\leq R_i\leq N\ (1\leq i\leq M)$
- 输入均为整数

## 样例解释 1

例如，操作过程如下：

- 第 $1$ 次操作选中了 $4$。此时盘子 $1$ 到盘子 $7$ 上的石子数分别为 $30$、$10$、$40$、$150$、$0$、$0$、$20$。
- 第 $2$ 次操作选中了 $6$。此时盘子 $1$ 到盘子 $7$ 上的石子数分别为 $30$、$10$、$40$、$150$、$0$、$20$、$0$。
- 第 $3$ 次操作选中了 $2$。此时盘子 $1$ 到盘子 $7$ 上的石子数分别为 $0$、$250$、$0$、$0$、$0$、$0$、$0$。
- 第 $4$ 次操作选中了 $3$。此时盘子 $1$ 到盘子 $7$ 上的石子数分别为 $0$、$250$、$0$、$0$、$0$、$0$、$0$。

所有操作结束后，盘子 $1$、盘子 $2$ 上的石子期望数为 $35$，盘子 $3$、盘子 $4$、盘子 $5$、盘子 $6$、盘子 $7$ 上的石子期望数为 $36$，因此应输出 `35 35 36 36 36 36 36`。

## 样例解释 2

注意要对期望值取 $998244353$ 的模。所有操作结束后，每个盘子有 $\frac{1}{2}$ 的概率有 $1$ 个石子，$\frac{1}{2}$ 的概率没有石子。因此，石子的期望个数为 $\frac{1}{2}$。由于 $499122177\times 2\equiv 1\pmod{998244353}$，所以应输出 `499122177 499122177`。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-08-02 19:55
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/77hskt4w

## AT_abc417_f [ABC417F] 随机集合 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc417_f)

### 题目大意

给出 $N$ 个格子，初始第 $i$ 处有 $A_i$ 个石子，现在给出 $M$ 次操作，每次给出 $L$ 和 $R$，将 $L$ 到 $R$ 所有石子合在一起放在 $L$ 到 $R$ 间随机一个格子中。求解最终每个格子里面的石子的期望数量。

### 思路及实现

暂且不考虑分数以及分数的取模表达，我们能如何解决这个题目？模拟。

如何计算随机事件的期望数量，显然，后续操作先不管它，我们已经知道我们这一段的期望石子数量和，只需要将之除以事件总数——即 $R - L + 1$，即可知道每个位置上的期望数量，然后将之全部赋值为此即可。

这是一个区间求和区间赋值的问题，算上最后的查询，还有单点查询，所以可以用线段树解决。维护求和运算和赋值的线段树非常好写，因此其原理略过不表。

对于期望，线段树一样行得通，不过我们需要期望的取模。这样我们就需要逆元。根据费马小定理，我们采用一个快速幂即可求所有数的逆元，并且时间可以认为是 $O(1)$。那么对于期望的取模，线段树可以吗？

事实上，由于取模对于加减乘完美的支持度，包括逆元完成除法，只需要在恰当的地方添加取模运算，线段树可以胜任这项工作。

最后，做好主函数输入输出适配，别忘了最后输出和中间取模。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
inline ll fpow(ll b, ll n)
{
	ll ans = 1;
	while (n > 0)
	{
		if (n % 2 == 1)
		{
			ans *= b;
			ans %= mod;
		}
		n /= 2;
		b *= b;
		b %= mod;
	}
	return ans;
}
inline ll inv(ll x)
{
	return fpow(x, mod - 2) % mod;
}
ll N, M, A[200005], L, R;
ll ls(ll id) { return id * 2; }
ll rs(ll id) { return id * 2 + 1; }
ll mid(ll l, ll r) { return (l + r) / 2; }
struct node
{
	ll sum, lt_set;
} tree[800005];
void pushup(ll id, ll l, ll r)
{
	if (l >= r) return ;
	ll m = mid(l, r);
	tree[id].sum = tree[ls(id)].sum + tree[rs(id)].sum;
	tree[id].sum %= mod;
}
void pushdown(ll id, ll l, ll r)
{
	if (l >= r) return ;
	ll m = mid(l, r);
	if (tree[id].lt_set != -1)
	{
		ll tmp = tree[id].lt_set;
		tree[id].lt_set = -1;
		tree[ls(id)].sum = tmp * (m - l + 1) % mod;
		tree[ls(id)].lt_set = tmp;
		tree[rs(id)].sum = tmp * (r - m) % mod;
		tree[rs(id)].lt_set = tmp;
	}
}
void build(ll id, ll l, ll r)
{
	if (l > r) return ;
	if (l == r)
	{
		tree[id].sum = A[l];
		tree[id].lt_set = -1;
		return ;
	}
	ll m = mid(l, r);
	build(ls(id), l, m);
	build(rs(id), m + 1, r);
	pushup(id, l, r);
	tree[id].lt_set = -1;
}
void modify(ll id, ll l, ll r, ll ml, ll mr, ll x)
{
	if (l > r) return ;
	if (ml <= l && r <= mr)
	{
		tree[id].sum = x * (r - l + 1) % mod;
		tree[id].lt_set = x;
		return ;
	}
	ll m = mid(l, r);
	if (ml <= m) modify(ls(id), l, m, ml, mr, x);
	if (mr >= m + 1) modify(rs(id), m + 1, r, ml, mr, x);
	pushup(id, l, r);
}
ll query(ll id, ll l, ll r, ll ql, ll qr)
{
	if (l > r) return 0;
	if (ql <= l && r <= qr)
	{
		return tree[id].sum % mod;
	}
	ll m = mid(l, r), ans = 0;
	pushdown(id, l, r);
	if (ql <= m) ans += query(ls(id), l, m, ql, qr);
	ans %= mod;
	if (qr >= m + 1) ans += query(rs(id), m + 1, r, ql, qr);
	ans %= mod;
	return ans;
}
int main()
{
	scanf("%lld%lld", &N, &M);
	for (int i = 1; i <= N; i++)
		scanf("%lld", &A[i]);
	build(1, 1, N);
	for (int i = 1; i <= M; i++)
	{
		scanf("%lld%lld", &L, &R);
		ll sum = query(1, 1, N, L, R) % mod;
		ll len = R - L + 1;
		ll fac = sum * inv(len) % mod;
		modify(1, 1, N, L, R, fac);
	}
	for (int i = 1; i <= N; i++)
		printf("%lld ", query(1, 1, N, i, i));
	printf("\n");
	return 0;
}
```

---

### 题解 2：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：lw393（UID 1033990）
- 发布时间：2025-08-03 11:33
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hxk8wbpg

看了题目以后发现可以用线段树维护。

我们设当前的每个位置的期望为 $E_i$，那么操作 $[l, r]$，则 $[l, r]$ 区间内的期望盘子总数为 $E_{[l,r]}=\sum_{i=l}^r E_i$。

则根据期望的计算公式：$E(X)=\sum p_iX_i$，有新的期望为 $E_i'=\frac{1}{r-l+1}E_{[l,r]}$，即平均分配。

所以题目很快就变成了区间赋值，区间求和的线段树板子。

代码就不贴了，太简单了。

---

### 题解 3：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：lzdll（UID 925129）
- 发布时间：2025-08-03 10:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/sok2l4w7

## 前言
比赛的时候切完 C 之后，D 和 E 都没一眼掉，于是来看 F，没想到一发就过了。

## 思路
这道题看上去比较吓人，全是期望。但是我们仔细分析，每次把 $l$ 到 $r$ 的总数全都赋予 $l$ 到 $r$ 中的一个，由于选择是随机的，所以假设 $l$ 到 $r$ 的总数为 $s$，则每个位置的期望就是 $\dfrac{s}{r-l+1}$。

所以我们只需要使用线段树，支持区间赋值，区间求和即可。每次先求出 $l$ 到 $r$ 的和，然后把 $l$ 到 $r$ 的每个位置都变成 $\dfrac{s}{r-l+1}$ 即可。

题目要求对 $998244353$ 取模，所以就是 $s$ 乘上 $r-l+1$ 的逆元，即 $s\times (r-l+1)^{mod-2}\bmod mod$。

## 代码

赛时代码如下。
```cpp
#include<bits/stdc++.h>
#define int long long
#define R(x) x=read()
using namespace std;
inline int read() {
	int x=0,y=1;
	char e=getchar();
	while(e<'0'||e>'9') {
		if(e=='-')y=-1;
		e=getchar();
	}
	while(e>='0'&&e<='9') {
		x=(x<<1)+(x<<3)+(e^'0');
		e=getchar();
	}
	return x*y;
}
const int mod=998244353;
int n,m,a[200005];
int ksm(int a,int b){
	int as=1,bs=a;
	while(b){
		if(b&1)as=as*bs%mod;
		bs=bs*bs%mod;
		b>>=1;
	}return as;
}
#define lo (nw<<1)
#define ro (nw<<1|1)
#define md ((l+r)>>1)
struct node{
	int s,laz,sz;
}t[1000005];
void update(int nw){
	t[nw].s=(t[lo].s+t[ro].s)%mod;
	t[nw].sz=t[lo].sz+t[ro].sz;
}
void pushdown(int nw){
	if(t[nw].laz){
		t[lo].s=t[nw].laz*t[lo].sz;
		t[ro].s=t[nw].laz*t[ro].sz;
		t[lo].laz=t[ro].laz=t[nw].laz;
		t[nw].laz=0;
	}
}
void build(int nw,int l,int r){
	if(l==r){
		t[nw].sz=1;
		t[nw].s=a[l];
		return ;
	}
	build(lo,l,md);
	build(ro,md+1,r);
	update(nw);
}
void mak(int nw,int l,int r,int x,int y,int k){
	if(x<=l&&r<=y){
		t[nw].s=k*t[nw].sz;
		t[nw].laz=k;return ;
	}
	pushdown(nw);
	if(x<=md)mak(lo,l,md,x,y,k);
	if(y>md)mak(ro,md+1,r,x,y,k);
	update(nw);
}
int ask(int nw,int l,int r,int x,int y){
	if(x<=l&&r<=y){
		return t[nw].s;
	}
	pushdown(nw);
	int sum=0;
	if(x<=md)sum=(sum+ask(lo,l,md,x,y))%mod;
	if(y>md)sum=(sum+ask(ro,md+1,r,x,y))%mod;
	return sum;
}
signed main() {
	R(n),R(m);
	for(int i=1;i<=n;++i){
		R(a[i]);
	}
	build(1,1,n);
	while(m--){
		int R(l),R(r);
		int sum=ask(1,1,n,l,r);
		mak(1,1,n,l,r,sum*ksm(r-l+1,mod-2)%mod);
	}
	for(int i=1;i<=n;++i){
		cout<<ask(1,1,n,i,i)<<" ";
	}
	return 0;
}


```

---

### 题解 4：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-08-03 14:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8dr1iyi8

## 思路

不是很难，按题意%你即可。

容易发现，每次操作后，区间 $[l,r]$ 内每个盘子的期望石子数是相等的，都等于 $\displaystyle\frac{\sum_{i=l}^r A_i}{r-l+1}$。

所以每次操作分成 $3$ 步：

1. 计算区间 $[l,r]$ 内石子数之和 $S$；
2. 计算区间内每个盘子的新期望值 $a = S \times \operatorname{inv}(r-l+1) \operatorname{mod} 998244353$，其中 $\operatorname{inv}(x)$ 表示 $x$ 在模 $998244353$ 意义下的逆元；
3. 将区间内的所有盘子的期望值赋值为 $a$。

当然，暴力的复杂度无法通过此题，所以我们要用线段树维护，支持：

- 区间查询：查询区间之和
- 区间修改：为区间内所有数赋值

## 代码

[AC 记录](https://atcoder.jp/contests/abc417/submissions/68179552)

```cpp
#include<iostream>
using namespace std;

typedef long long lld;
const lld mod = 998244353;

struct Node{
	int l,r;
	lld s,ass;
}t[4*200100];
lld a[200100];

int lc(int u){
	return 2*u;
}
int rc(int u){
	return 2*u+1;
}
void pushup(int u){
	t[u].s = (t[lc(u)].s+t[rc(u)].s)%mod;
}
void pushdown(int u){
	if(t[u].ass != -1){
		t[lc(u)].s = (t[lc(u)].r-t[lc(u)].l+1)*t[u].ass%mod;
		t[rc(u)].s = (t[rc(u)].r-t[rc(u)].l+1)*t[u].ass%mod;
		t[lc(u)].ass = t[u].ass;
		t[rc(u)].ass = t[u].ass;
		t[u].ass = -1;
	}
}
void build(int u,int l,int r){
	t[u] = {l,r,a[l],-1};
	if(l == r){
		return;
	}
	int m = l+r>>1;
	build(lc(u),l,m);
	build(rc(u),m+1,r);
	pushup(u);
}
void update(int u,int l,int r,lld x){
	if(l>t[u].r || r<t[u].l){
		return;
	}
	if(l<=t[u].l && r>=t[u].r){
		t[u].s = (t[u].r-t[u].l+1)*x%mod;
		t[u].ass = x;
		return;
	}
	pushdown(u);
	update(lc(u),l,r,x);
	update(rc(u),l,r,x);
	pushup(u);
}
lld query(int u,int l,int r){
	if(l>t[u].r || r<t[u].l){
		return 0;
	}
	if(l<=t[u].l && r>=t[u].r){
		return t[u].s;
	}
	pushdown(u);
	return (query(lc(u),l,r)+query(rc(u),l,r))%mod;
}
lld inv(lld a){
	lld s=1,b=mod-2;
	while(b){
		if(b & 1){
			s = s*a%mod;
		}
		a = a*a%mod;
		b >>= 1;
	}
	return s;
}

int main(){
	int n,m,l,r;
	lld t;
	cin>>n>>m;
	for(int i = 1; i <= n; i++){
		cin>>a[i];
	}
	build(1,1,n);
	while(m--){
		cin>>l>>r;
		update(1,l,r,query(1,l,r)*inv(r-l+1)%mod);
	}
	for(int i = 1; i <= n; i++){
		cout<<query(1,i,i)%mod<<' ';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：hjyowl（UID 807041）
- 发布时间：2025-08-03 10:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r58clhnf

### 思路

注意到其实每次操作都在重新覆盖区间内所有点的期望值。

这让我们想到使用线段树维护每个点的期望值，对于每次操作求得 $l$ 到 $r$ 的期望值之和，然后除以 $r-l+1$ 得到新的期望值，然后再把 $l$ 到 $r$ 的地方全部覆盖为新的期望值，最后输出每个点的期望即可。

注意本题还需要求分数取模，所以说我们线段树上每个点都要维护成一个分数即可。

另外注意本题分数不需要约分，因为反正都要对 $998244353$ 取模，分数约分会多一个 $\log n$，然后再加上线段树的大常数 $\log n$ 很有可能会导致超时。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace hjyowl {
const long long N = 1000010, mod = 998244353;
struct frac {
    long long a, b;
    frac(long long a = 0, long long b = 1) : a(a), b(b) {
        if (b < 0) {
            a = -a, b = -b;
        }
        if (a == 0) {
            b = 1;
        }
        a %= mod, b %= mod;
    }
    frac operator+(const frac& o) const {
        return frac((a * o.b % mod + b * o.a % mod) % mod, b * o.b % mod);
    }
    frac operator-(const frac& o) const {
        return frac((a * o.b % mod - b * o.a % mod + mod) % mod, b * o.b % mod);
    }
    frac operator*(const frac& o) const {
        return frac(a * o.a % mod, b * o.b % mod);
    }
    frac operator/(const frac& o) const {
        return frac(a * o.b % mod, b * o.a % mod);
    }
    bool operator==(const frac& o) const { return a == o.a && b == o.b; }
    frac operator=(const frac& o) {
        a = o.a, b = o.b;
        if (b < 0) {
            a = -a, b = -b;
        }
        if (a == 0) {
            b = 1;
        }
        a %= mod, b %= mod;
        return *this;
    }
};
long long a[N];
struct owl {
    long long l, r;
    frac v, q;
} tr[N * 4];
void pushdown(long long u) {
    if (tr[u].q.a != 0) {
        tr[u << 1].v = tr[u].q * (tr[u << 1].r - tr[u << 1].l + 1);
        tr[u << 1 | 1].v = tr[u].q * (tr[u << 1 | 1].r - tr[u << 1 | 1].l + 1);
        tr[u << 1].q = tr[u].q;
        tr[u << 1 | 1].q = tr[u].q;
        tr[u].q = frac();
    }
}
void pushup(long long u) { tr[u].v = tr[u << 1].v + tr[u << 1 | 1].v; }
void build(long long u, long long l, long long r) {
    tr[u].l = l, tr[u].r = r;
    if (l == r) {
        tr[u].v = frac(a[l], 1);
        return;
    }
    long long mid = l + r >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}
void modify(long long u, long long l, long long r, frac v) {
    if (tr[u].l >= l && tr[u].r <= r) {
        tr[u].v = v * (tr[u].r - tr[u].l + 1);
        tr[u].q = v;
        return;
    }
    pushdown(u);
    long long mid = tr[u].l + tr[u].r >> 1;
    if (l <= mid) {
        modify(u << 1, l, r, v);
    }
    if (r > mid) {
        modify(u << 1 | 1, l, r, v);
    }
    pushup(u);
}
frac query(long long u, long long l, long long r) {
    if (tr[u].l >= l && tr[u].r <= r) {
        return tr[u].v;
    }
    pushdown(u);
    frac res = 0;
    long long mid = tr[u].l + tr[u].r >> 1;
    if (l <= mid) {
        res = res + query(u << 1, l, r);
    }
    if (r > mid) {
        res = res + query(u << 1 | 1, l, r);
    }
    return res;
}
long long qmi(long long a, long long k) {
    long long res = 1;
    while (k) {
        if (k & 1) {
            res = res * a % mod;
        }
        a = (a * a) % mod;
        k >>= 1;
    }
    return res;
}
long long main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    long long n, m;
    cin >> n >> m;
    for (long long i = 1; i <= n; i++) {
        cin >> a[i];
    }
    build(1, 1, n);
    for (long long i = 1; i <= m; i++) {
        long long l, r;
        cin >> l >> r;
        frac t = query(1, l, r);
        t = t / frac((r - l + 1), 1);
        modify(1, l, r, t);
    }
    for (long long i = 1; i <= n; i++) {
        frac t = query(1, i, i);
        cout << t.a * qmi(t.b, mod - 2) % mod << " ";
    }
    return 0;
}
};  // namespace hjyowl
int main() { return hjyowl::main(); }
```

---

### 题解 6：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：lty2233（UID 1013479）
- 发布时间：2025-08-03 10:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z2gbb0zj

本题考虑使用线段树实现。

## 样例解释

我们先以样例输入为例，逐步说明每一步操作后盘子的**期望石子数**：

---

#### **初始状态**（操作前）
盘子 $1$ 到 $7$ 的石子数：  
`[30, 10, 40, 10, 50, 90, 20]`

---

#### **操作 1**
- 清空盘子 $4, 5, 6$，总石子数 = $10 + 50 + 90 = 150$
- 随机选择 $x \in \{4,5,6\}$（概率各 $\frac{1}{3}$）
- 每个盘子 $4,5,6$ 的期望石子数 = $150 \div 3 = 50$
- **操作后状态**：  
  `[30 10 40 50 50 50 20]`

---

#### **操作 2**
- 清空盘子 $5, 6, 7$，总石子数 = $50 + 50 + 20 = 120$
- 随机选择 $x \in \{5,6,7\}$（概率各 $\frac{1}{3}$）
- 每个盘子 $5,6,7$ 的期望石子数 = $120 \div 3 = 40$
- **操作后状态**：  
  `[30 10 40 50 40 40 40]`

---

#### **操作 3**
- 清空盘子 $1$ 到 $6$，总石子数 = $30 + 10 + 40 + 50 + 40 + 40 = 210$
- 随机选择 $x \in \{1,2,3,4,5,6\}$（概率各 $\frac{1}{6}$）
- 每个盘子 $1$ 到 $6$ 的期望石子数 = $210 \div 6 = 35$
- **操作后状态**：  
  `[35 35 35 35 35 35 40]`

---

#### **操作 4**
- 清空盘子 $3$ 到 $7$，总石子数 = $35 + 35 + 35 + 35 + 40 = 180$
- 随机选择 $x \in \{3,4,5,6,7\}$（概率各 $\frac{1}{5}$）
- 每个盘子 $3$ 到 $7$ 的期望石子数 $= 180 \div 5 = 36$
- **最终状态**：  
  `[35 35 36 36 36 36 36]`

---

## 题目思路

因此，我们发现每次的期望值为**操作后区间内每个盘子的期望值 = 区间总石子数 / 区间长度**。

我们发现**区间总石子数**可以用线段树维护，而**区间重新赋值**也可以使用线段树实现，想到这代码就很简单了。注意，取模！

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=2e5;
const ll mod=998244353;
int n,m;
ll a[N+5];
int l,r;
#define ls (id<<1)
#define rs (id<<1|1)
struct ST{
	int l,r;
	ll val;
	ll tag;
}st[(N<<2)+5];
void push_up(int id){
	st[id].val=(st[ls].val+st[rs].val)%mod;
	return ;
}
void push_down(int id){
	if(!st[id].tag)
		return ;
	st[ls].val=(ll)(st[ls].r-st[ls].l+1)*st[id].tag%mod;
	st[rs].val=(ll)(st[rs].r-st[rs].l+1)*st[id].tag%mod;
	st[ls].tag=st[id].tag;
	st[rs].tag=st[id].tag;
	st[id].tag=0;
	return ;
}
void build(int id,int l,int r){
	st[id].l=l;
	st[id].r=r;
	if(l==r){
		st[id].val=a[l];
		return ;
	}
	int mid=(l+r)>>1;
	build(ls,l,mid);
	build(rs,mid+1,r);
	push_up(id);
	return ;
}
void update(int id,int l,int r,ll k){
	if(st[id].l>r||st[id].r<l)
		return ;
	if(st[id].l>=l&&st[id].r<=r){
		st[id].val=(ll)(st[id].r-st[id].l+1)*k%mod;
		st[id].tag=k;
		return ;
	}
	push_down(id);
	update(ls,l,r,k);
	update(rs,l,r,k);
	push_up(id);
	return ;
}
ll ask(int id,int l,int r){
	if(st[id].l>r||st[id].r<l)
		return 0;
	if(st[id].l>=l&&st[id].r<=r)
		return st[id].val;
	push_down(id);
	return (ask(ls,l,r)+ask(rs,l,r))%mod;
}
ll FastPow(ll a,ll b){
	ll res=1;
	a%=mod;
	while(b){
		if(b&1)
			res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	build(1,1,n);
	while(m--){
		cin>>l>>r;
		ll sum=ask(1,l,r)%mod;
		ll ave=sum*FastPow(r-l+1,mod-2)%mod;
		update(1,l,r,ave);
	}
	for(int i=1;i<=n;i++)
		cout<<ask(1,i,i)<<" ";
	cout<<"\n";
	return 0;
}
```

---

### 题解 7：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：zyn0309（UID 864310）
- 发布时间：2025-08-03 16:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jyqz0q66

[题目传送门](https://atcoder.jp/contests/abc417/tasks/abc417_f)

## 思路
把 $l$ 到 $r$ 的点权清空，然后全部加到随机的一个点上。对于期望来说，就是把 $l$ 到 $r$ 的所有期望点权修改为区间平均值，把相同的值合并到一个颜色段，区间推平可以用珂朵莉树维护，然后因为有颜色段均摊所以复杂度是对的。

### 复杂度证明
设势能为颜色段个数，最开始一共有 $N$ 个颜色段，每一次推平最多增加两个颜色段（把两边断开），只要一个颜色段被覆盖就会减少势能，所以势能总量为 $O(N+M)$。

## Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10,mod=998244353;
int n,q;
inline int qpow(int a,int b){
	int res=1;
	while(b){
	  if(b&1)res=res*a%mod;
	  a=a*a%mod;
	  b>>=1;
	}
	return res;
}
struct node{
	int l,r,val;
	node(int a=0,int b=0,int c=0){l=a,r=b,val=c;}
};
inline bool operator < (node a,node b){return a.l<b.l;}
set<node>s;
inline void update(int l,int r){
	auto it=s.lower_bound(node(l,0,0));
	if(it==s.end())--it;
	else if((*it).l!=l)--it;
	if((*it).l!=l){
	  int L=(*it).l,R=(*it).r,val=(*it).val;
	  s.erase(it);
	  s.insert(node(L,l-1,val));
	  s.insert(node(l,R,val));
	}
	it=s.lower_bound(node(r,0,0));
	if(it==s.end())--it;
	else if((*it).l!=r)--it;
	if((*it).r!=r){
	  int L=(*it).l,R=(*it).r,val=(*it).val;
	  s.erase(it);
	  s.insert(node(L,r,val));
	  s.insert(node(r+1,R,val));
	}
	auto L=s.lower_bound(node(l,0,0));
	if(L==s.end())--L;
	else if((*L).l!=l)--L;
	
	auto R=s.lower_bound(node(r,0,0));
	if(R==s.end())--R;
	else if((*R).l!=r)--R;
	int sum=0;
	++R;
	for(auto it=L;it!=R;++it)sum=(sum+(*it).val*((*it).r-(*it).l+1)%mod)%mod;
	sum=sum*qpow(r-l+1,mod-2)%mod;
	s.erase(L,R);
	s.insert(node(l,r,sum));
}
signed main(){
	cin>>n>>q;
	int x,l,r;
	for(int i=1;i<=n;++i){
	  cin>>x;
	  s.insert(node(i,i,x));
	}
	while(q--){
	  cin>>l>>r;
	  update(l,r);
	}
	for(auto p:s){
	  for(int i=p.l;i<=p.r;++i)
		cout<<p.val<<" ";
	}
	cout<<"\n";
	return 0;
}
```

---

### 题解 8：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：MorningStarCzy（UID 466596）
- 发布时间：2025-08-03 09:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r7cbwhrn

## 0x00 前言
赛时作者因为不知道期望怎么求（没做过任何求期望的题导致的）而没有做出此题，因此写一篇题解以记之。
## 0x01 思路&细节
这题一眼就知道是数据结构，考虑使用线段树。在求期望的时候，我们可以将区间赋值为区间平均值关于 $998244353$ 的逆元，就把期望求好了。

区间的平均值为 $\frac{sum}{len}$，由费马小定理知逆元为 $len^{99824435\color{red}1}\times sum$，可以使用快速幂进行计算。

线段树内容就是区间赋值区间求和，这里就不过多赘述了。

代码里记得常取模，记得开 long long 防止中间变量溢出。

## 0x02 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define mid (((l)+(r))>>1)
#define Ls ((rt)<<1)
#define Rs ((rt)<<1|1)
#define endl '\n'
using namespace std;
const int N=2e5+5;
const int mod=998244353;
int Pow(int a,int b)
{
	int res=1;
	while(b)
	{
		if(b&1) res=res*a%mod;
		b>>=1,a=(a*a)%mod;
	}
	return res%mod;
}
int a[N];
struct Tree{
	struct tree{
		int val,tag;
	}tr[N<<2];
	void Push_Up(int rt){tr[rt].val=tr[Ls].val+tr[Rs].val;}
	void Push_Down(int rt,int l,int r)
	{
		if(!tr[rt].tag) return;
		tr[Ls].tag=tr[Rs].tag=tr[rt].tag;
		tr[Ls].val=(mid-l+1)*tr[rt].tag;
		tr[Rs].val=(r-mid)*tr[rt].tag;
		tr[rt].tag=0;
	}
	void Build(int rt,int l,int r)
	{
		if(l==r){tr[rt].val=a[l],tr[rt].tag=0;return;}
		Build(Ls,l,mid);Build(Rs,mid+1,r);Push_Up(rt);
	}
	void Update(int rt,int l,int r,int x,int y,int k)
	{
		if(x<=l&&r<=y){tr[rt].tag=k,tr[rt].val=(r-l+1)*k;return;}
		Push_Down(rt,l,r);
		if(x<=mid) Update(Ls,l,mid,x,y,k);
		if(y>mid) Update(Rs,mid+1,r,x,y,k);
		Push_Up(rt);
	}
	int Query(int rt,int l,int r,int x,int y)
	{
		if(x<=l&&r<=y) return tr[rt].val;
		int ans=0;Push_Down(rt,l,r);
		if(x<=mid) ans=(ans+Query(Ls,l,mid,x,y))%mod;
		if(y>mid) ans=(ans+Query(Rs,mid+1,r,x,y))%mod;
		return ans%mod;
	}
}t;
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int n,q;cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i];
	t.Build(1,1,n);
	for(int i=1;i<=q;i++)
	{
		int x,y;cin>>x>>y;
		int s=t.Query(1,1,n,x,y)%mod;
		s=s*Pow(y-x+1,mod-2)%mod;
		t.Update(1,1,n,x,y,s);
	}
	for(int i=1;i<=n;i++) cout<<t.Query(1,1,n,i,i)%mod<<" ";
	return 0;
}
```

---

### 题解 9：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：StarsIntoSea（UID 1121518）
- 发布时间：2025-08-03 09:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7sunymke

赛时因为不知道模运算后的有理数可以相加导致写了一个错误的做法，写个题解警戒自己。

假设在没有执行操作时，第 $i$ 个位置有期望 $A_i$ 个。那么每次更新数组 $A$ 时，计算 $s=\sum_{t=L_i}^{R_i} A_t$，表示区间 $[L_i,R_i]$ 中期望一共有 $s$ 个。因为分配的时候，每个位置得到 $s$ 的概率是相同的，所以这些位置都是期望有 $\frac{s}{R_i-L_i+1}$ 个，直接更新即可。

如果你跟我一样是概率期望小白，务必记住有理数在模运算后仍表示期望，模运算后的有理数是可以相加相减的。比如 $\frac{a_1}{b_1} \equiv \frac{a_1}{b_1} \times b_1 \times b_1^{-1} \equiv a_1 b_1^{-1} \pmod M$，同理 $\frac{a_2}{b_2} \equiv a_2 b_2^{-1} \pmod M$。把模完后的结果相加，就是 $a_1 b_1^{-1} + a_2 b_2^{-1} \equiv \frac{a_1}{b_1}+\frac{a_2}{b_2} \pmod M$。可以看出丝毫没有影响。

这样只需要区间求和、区间赋值，线段树即可。

```cpp
#include <stdio.h>
#define lc (p<<1)
#define rc (p<<1|1)
#define mid ((l+r)>>1)
const int N=2e5+5;
#define int long long
int a[N],t[N*4],tag[N*4],mod=998244353,n,m;
void pushup(int p){
	t[p]=(t[lc]+t[rc])%mod;
}
void pushdown(int p,int l,int r){
	if(tag[p]!=-1){
		t[lc]=(mid-l+1)*tag[p]%mod;
		t[rc]=(r-mid)*tag[p]%mod;
		tag[lc]=tag[p];
		tag[rc]=tag[p];
		tag[p]=-1;
	}
}
void build(int p,int l,int r){
	tag[p]=-1;
	if(l==r) return void(t[p]=a[l]);
	build(lc,l,mid);
	build(rc,mid+1,r);
	pushup(p);
}
void update(int p,int l,int r,int x,int y,int k){
	if(x<=l&&r<=y){
		t[p]=(r-l+1)*k%mod;
		tag[p]=k; return ;
	}
	pushdown(p,l,r);
	if(x<=mid) update(lc,l,mid,x,y,k);
	if(y>mid) update(rc,mid+1,r,x,y,k);
	pushup(p);
}
int query(int p,int l,int r,int x,int y){
	if(x<=l&&r<=y) return t[p];
	pushdown(p,l,r);
	int ans=0;
	if(x<=mid) ans=query(lc,l,mid,x,y);
	if(y>mid) ans+=query(rc,mid+1,r,x,y);
	return ans%mod;
}
void exgcd(int a,int b,int &x,int &y){
	if(!b){
		x=1,y=0; return;
	}
	exgcd(b,a%b,x,y);
	int tx=x; x=y;
	y=tx-a/b*y;
}
signed main(){
	scanf("%lld%lld",&n,&m);
	for(int i=1;i<=n;++i) scanf("%lld",&a[i]);
	build(1,1,n);
	while(m--){
		int L,R,X,Y; scanf("%lld%lld",&L,&R);
		int s=query(1,1,n,L,R);
		exgcd(R-L+1,mod,X,Y);
		X=(X%mod+mod)%mod;
		update(1,1,n,L,R,s*X%mod);
	}
	for(int i=1;i<=n;++i) printf("%lld ",query(1,1,n,i,i)%mod);
	printf("\n");
}
```

---

### 题解 10：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-08-03 09:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y2k738rj

简单题。

## Solution AT_abc417_f

### Idea

考虑朴素 dp：设 $dp_{i,j}$ 为第 $i$ 次操作后，第 $j$ 个位置的期望值。

那么对于所有 $j\in[l,r]$，有转移方程：

$$dp_{i,j}=\dfrac{\sum_{k=l}^rdp_{i-1,k}}{r-l+1}$$

其中 $r-l+1$ 为区间长度。

这样做复杂度是 $\operatorname{O}(n^2)$ 的，一看就炸。

不难发现，每次我们更改和求和的都是一个区间。

于是问题转化成：

你需要维护一个数据结构，支持以下操作：

- 区间赋值。
- 区间求和。

这个显然是线段树了。

接下来的问题是区间赋值怎么做。我在 ABC 赛时采用了[【模板】线段树 2](/problem/P3373) 的写法，将赋值转化为乘 $0$ 再加。

最后单点查询就是该位置的答案。

### Code

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1000005,mod=998244353,m=998244353;
long long mul[N*4],add[N*4],tr[N*4];
int n,a[N];
void pushup(int now){
	tr[now]=tr[now*2]+tr[now*2+1];
    tr[now]%=mod;
}
void build(int l,int r,int now){
	mul[now]=1;
	if(l==r){
		tr[now]=a[l];
		return;
	}
	int mid=(l+r)/2;
	build(l,mid,now*2);
	build(mid+1,r,now*2+1); 
	pushup(now);
}
void pushdown(int now,int l,int r){
	int mid=(l+r)/2;
	if(mul[now]!=1){
		mul[now*2]=mul[now*2]*mul[now]%m;
		mul[now*2+1]=mul[now*2+1]*mul[now]%m;
		add[now*2]=add[now*2]*mul[now]%m;
		add[now*2+1]=add[now*2+1]*mul[now]%m;
		tr[now*2]=tr[now*2]*mul[now]%m;
		tr[now*2+1]=tr[now*2+1]*mul[now]%m;
		mul[now]=1;
	}
	if(add[now]){
		add[now*2]=(add[now*2]+add[now])%m;
		add[now*2+1]=(add[now*2+1]+add[now])%m;
		tr[now*2]=(tr[now*2]+add[now]*(mid-l+1)%m)%m;
		tr[now*2+1]=(tr[now*2+1]+add[now]*(r-mid)%m)%m;
		add[now]=0;
	}
	return;
}
void addd(int opt,int l,int r,int al,int ar,int x,int now){
		if(al<=l&&r<=ar){//加
			add[now]+=x;
			add[now]%=m;
			tr[now]=(tr[now]+1ll*x*(r-l+1)%mod)%m;
			return;
		}
		pushdown(now,l,r);
		int mid=(l+r)>>1;
		if(al<=mid)addd(opt,l,mid,al,ar,x,now*2);
		if(ar>mid)addd(opt,mid+1,r,al,ar,x,now*2+1);
		pushup(now);
	}
	else{//乘
		if(al<=l&&r<=ar){
			mul[now]=mul[now]*x%mod;
			add[now]=add[now]*x%mod;
			tr[now]=tr[now]*x%mod;
			return;
		}
		pushdown(now,l,r);
		int mid=(l+r)>>1;
		if(al<=mid)addd(opt,l,mid,al,ar,x,now*2);
		if(ar>mid)addd(opt,mid+1,r,al,ar,x,now*2+1);
		pushup(now);
	}
}
long long query(int l,int r,int al,int ar,int now){
	pushdown(now,l,r);
	if(al<=l&&r<=ar){
		return tr[now];
	}
	int mid=(l+r)>>1;
	long long res=0;
	if(al<=mid)res=(res+query(l,mid,al,ar,now*2))%mod;
	if(ar>mid)res=(res+query(mid+1,r,al,ar,now*2+1))%mod;
	return res;
}
int q;
int qpow(int a,int b){
    int res=1;
    while(b){
        if(b&1)res=res*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>q;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    build(1,n,1);
    for(int l,r;q;q--){
        cin>>l>>r;
        int t=query(1,n,l,r,1);
        addd(2,1,n,l,r,0,1);
        t=t*qpow((r-l+1),mod-2)%mod;
        addd(1,1,n,l,r,t,1);
    }
    for(int i=1;i<=n;i++){
        cout<<query(1,n,i,i,1)<<' ';
    }
}
```

---

### 题解 11：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2025-08-03 17:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i3ku2hzj

# AT_abc417_f 题解

## 思路

假设存在一个操作区间 $[l,r]$，那么我们需要求出 $\sum\limits_{i=l}^r a_i$，然后平均分配到每一个 $a_i (i \in [l,r])$，也就是 $\forall i, a_i' \leftarrow \sum\limits_{j=l}^r a_j$，问题转化成了给定一个序列，需要支持三种操作：区间求和、区间修改、单点查询，显然可以用线段树维护。

由于期望是分数，所以我们不妨用 `pair<int,int>` 来维护每一个分数，然后定义一下一些基本操作即可：

```cpp
typedef pair<int,int> pii;

pii operator + (const pii& a,const pii& b) {
    return pii{(a.first*b.second+a.second*b.first)%mod,a.second*b.second%mod};
}

pii operator * (const pii& a,const int& b) {
    return pii{a.first*b%mod,a.second};
}
```

线段树的前置知识自行查看 [P3372](https://www.luogu.com.cn/problem/P3372) 和 [P3373](https://www.luogu.com.cn/problem/P3373)，求乘法逆元的前置知识也自行查看相关模板题。

## 代码

```cpp
const int N=200005;
const int mod=998244353;

int n,m;
int a[N];

struct Seg {
    int l,r;
    pii v;
    pii set;
} tr[N<<2];

int exgcd(int a,int b,int& x,int& y) {
    if (!b) {
        x=1,y=0;
        return a;
    }
    int d=exgcd(b,a%b,y,x);
    y-=a/b*x;
    return d;
}

int inverse(int a) {
    int x,y;
    exgcd(a,mod,x,y);
    x=(x%mod+mod)%mod;
    return x;
}

pii operator + (const pii& a,const pii& b) {
    return pii{(a.first*b.second+a.second*b.first)%mod,a.second*b.second%mod};
}

pii operator * (const pii& a,const int& b) {
    return pii{a.first*b%mod,a.second};
}

void pushup(int u) {
    tr[u].v=tr[u<<1].v+tr[u<<1|1].v;
}

void pushdown(int u) {
    auto &root=tr[u],&left=tr[u<<1],&right=tr[u<<1|1];
    if (~root.set.first && ~root.set.second) {
        left.set=root.set;
        left.v=root.set*(left.r-left.l+1);
        right.set=root.set;
        right.v=root.set*(right.r-right.l+1);
        root.set=pii{-1,-1};
    }
}

void build(int u,int l,int r) {
    tr[u]={l,r,pii{a[l],1},pii{-1,-1}};
    if (l==r) return;
    int mid=l+r>>1;
    build(u<<1,l,mid);
    build(u<<1|1,mid+1,r);
    pushup(u);
}

void modify(int u,int l,int r,pii k) {
    if (tr[u].l>=l && tr[u].r<=r) {
        tr[u].set=k;
        tr[u].v=k*(tr[u].r-tr[u].l+1);
    } else {
        pushdown(u);
        int mid=tr[u].l+tr[u].r>>1;
        if (l<=mid) modify(u<<1,l,r,k);
        if (r>mid) modify(u<<1|1,l,r,k);
        pushup(u);
    }
}

pii query(int u,int l,int r) {
    if (tr[u].l>=l && tr[u].r<=r) return tr[u].v;
    pushdown(u);
    pii ans,L={0,1},R={0,1};
    int mid=tr[u].l+tr[u].r>>1;
    if (l<=mid) L=query(u<<1,l,r);
    if (r>mid) R=query(u<<1|1,l,r);
    ans=L+R;
    return ans;
}

i32 main() {
    read(n),read(m);
    _rep(i,1,n) read(a[i]);
    build(1,1,n);
    while (m--) {
        int l,r;
        read(l),read(r);
        pii sum=query(1,l,r);
        // cout<<"sum: "<<sum.first<<" "<<sum.second<<endl;
        sum.second=sum.second*(r-l+1)%mod;
        modify(1,l,r,sum);
    }
    _rep(i,1,n) {
        auto res=query(1,i,i);
        int ans=res.first*inverse(res.second)%mod;
        writesp(ans);
    }
    return 0;
}
```

---

### 题解 12：题解：AT_abc417_f [ABC417F] Random Gathering

- 作者：Tairitempest（UID 785784）
- 发布时间：2025-08-03 08:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k14mjn0o

## [ABC417F] Random Gathering

有 $N$ 个盘子，初始时第 $i$ 个盘子上有 $A_i$ 个石子。接下来要按顺序执行 $M$ 次操作。对于第 $i$ 次操作，给定一个区间 $[L_i, R_i]$，执行以下步骤：

1. 将区间 $[L_i, R_i]$ 内所有盘子上的石子全部收集起来。
2. 从区间 $[L_i, R_i]$ 中等概率随机选择一个盘子 $x$。
3. 将所有收集到的石子全部放到盘子 $x$ 上。该区间内其他盘子的石子数变为 $0$。

要求计算出经过 $M$ 次操作后，每个盘子 $i$ ($1 \le i \le N$) 上石子数量的期望值，并对 $998244353$ 取模。

### 思路分析

对于任意一次操作，设其区间为 $[L, R]$。操作前，该区间内石子总数的期望值，等于区间内每个盘子石子数期望值之和，我们记这个和为 $S$。

操作时，会将这 $S$ 的期望石子数，等概率地分配到区间 $[L, R]$ 的 $R-L+1$ 个盘子中的某一个。因此，对于区间内的任意一个盘子 $j \in [L, R]$，它在操作后获得所有石子的概率是 $\frac{1}{R-L+1}$，获得 $0$ 石子的概率是 $1 - \frac{1}{R-L+1}$。所以，操作后盘子 $j$ 的新期望值为 $S \times \frac{1}{R-L+1} + 0 \times (1 - \frac{1}{R-L+1}) = \frac{S}{R-L+1}$。

这个结论是解题的关键：**每次操作后，操作区间内所有盘子的期望石子数，都会变为它们操作前期望石子数的平均值。** 而区间外的盘子，其期望值不受影响。

这启发我们直接维护每个盘子上石子数量的期望值。对于每一次操作，算法流程变为：
1. 查询区间 $[L, R]$ 内所有盘子当前的期望值之和。
2. 计算这个和的平均值。
3. 将区间 $[L, R]$ 内所有盘子的期望值更新为这个平均值。

“区间求和”与“区间赋值”是线段树的经典应用场景。因此，我们可以构建一棵带懒标记的线段树来维护每个盘子的期望值。对于每次操作，先进行一次区间查询，然后进行一次区间修改，即可在 $O(\log N)$ 的时间内完成。

最终，对每个位置 $i$ 进行一次单点查询，即可得到最终答案。

### Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
#define MOD 998244353
ll n,m,a[200010];

ll inv(ll p){
	ll k=MOD-2,x=p,ans=1;
	while(k>0){
		if(k&1) ans=(ans*x)%MOD;
		k/=2;
		x=(x*x)%MOD;
	}
	return ans;
}

struct TreeNode{
	ll l,r,sum,tag;
} t[800010];

void build(ll l,ll r,ll id){
	t[id].l=l;t[id].r=r;
	t[id].tag=-1;
	if(l==r){
		t[id].sum=a[l];
	}else{
		ll mid=(l+r)/2;
		build(l,mid,id*2);
		build(mid+1,r,id*2+1);
		t[id].sum=(t[id*2].sum+t[id*2+1].sum)%MOD;
	}
}

void push(ll id){
	if(t[id].tag>=0){
		t[id*2].tag=t[id].tag;
		t[id*2].sum=t[id].tag*(t[id*2].r-t[id*2].l+1)%MOD;
		t[id*2+1].tag=t[id].tag;
		t[id*2+1].sum=t[id].tag*(t[id*2+1].r-t[id*2+1].l+1)%MOD;
		t[id].tag=-1;
	}
}

void modify(ll k,ll l,ll r,ll id){
	if(l<=t[id].l&&t[id].r<=r){
		t[id].sum=(t[id].r-t[id].l+1)*k%MOD;
		t[id].tag=k;
	}else{
		push(id);
		ll mid=(t[id].l+t[id].r)/2;
		if(l<=mid) modify(k,l,r,id*2);
		if(r>mid) modify(k,l,r,id*2+1);
		t[id].sum=(t[id*2].sum+t[id*2+1].sum)%MOD;
	}
}

ll query(ll l,ll r,ll id){
	if(l<=t[id].l&&t[id].r<=r){
		return t[id].sum;
	}else{
		push(id);
		ll mid=(t[id].l+t[id].r)/2,ans=0;
		if(l<=mid) ans+=query(l,r,id*2);
		if(r>mid) ans+=query(l,r,id*2+1);
		return ans%MOD;
	}
	
}

int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>a[i];
	build(1,n,1);
	for(int i=1;i<=m;i++){
		ll l,r;
		cin>>l>>r;
		ll re=query(l,r,1)*inv(r-l+1)%MOD;
		modify(re,l,r,1);
	}
	for(int i=1;i<=n;i++) cout<<query(i,i,1)<<' ';
	return 0;
}
```
```

---

### 题解 13：AT_abc417_f の题解

- 作者：aaron0919（UID 818165）
- 发布时间：2025-08-03 04:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ru0v5you

# AT_abc417_f の题解

[博客使用更佳！](https://aaron20100919.github.io/display/tutorial/AT_abc417_f.html)

简单线段树板题。

## 题意

有 $N$ 个盘子初始各有石子，进行 $M$ 次操作，每次操作移除区间 $[L_i, R_i]$ 内所有石子的总和，并随机选一个该区间内的盘子放回这些石子，求最终每个盘子的期望石子数，结果模 $998244353$。

## 分析

实际上随机选一个就等价于平均分了，所以考虑用线段树实现。

## 实现

需要实现区间推平，区间求和，打起来还是很简单的。

注意取模，我就因为这个吃了 $3$ 发罚时。

## 补充

为了提高效率，我通常都会 `define` 一堆东西，有需要的自取，打起来就很爽。

```cpp
#define mid (l + r) / 2
#define ls (u << 1)
#define rs (ls | 1)
#define tu t[u]
#define lu t[ls]
#define ru t[rs]
#define fl ls, l, mid
#define fr rs, mid + 1, r
```

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
#define int ll

const int N = 1e6 + 10;
const int INF = 1e18;
const int MOD = 998244353;

int n, m;
int a[N], t[N][2];

#define mid (l + r) / 2
#define ls (u << 1)
#define rs (ls | 1)
#define tu t[u]
#define lu t[ls]
#define ru t[rs]
#define fl ls, l, mid
#define fr rs, mid + 1, r

ll qpow(ll a, ll b = MOD - 2)
{
    ll res = 1;
    while (b)
    {
        if (b & 1)
        {
            res = res * a % MOD;
        }
        a = a * a % MOD;
        b >>= 1;
    }
    return res;
}

void pushup(int u)
{
    tu[0] = (lu[0] + ru[0]) % MOD;
}

void pushdown(int u, int l, int r)
{
    if (tu[1])
    {
        lu[0] = (mid - l + 1) * tu[1] % MOD;
        ru[0] = (r - mid) * tu[1] % MOD;
        lu[1] = ru[1] = tu[1];
        tu[1] = 0;
    }
}

void build(int u, int l, int r)
{
    if (l == r)
    {
        tu[0] = a[l];
        return;
    }
    build(fl), build(fr);
    pushup(u);
}

void update(int u, int l, int r, int ql, int qr, int z)
{
    if (ql <= l && r <= qr)
    {
        tu[0] = (r - l + 1) * z % MOD;
        tu[1] = z;
        return;
    }
    if (qr < l || r < ql)
    {
        return;
    }
    pushdown(u, l, r);
    update(fl, ql, qr, z), update(fr, ql, qr, z);
    pushup(u);
}

int query(int u, int l, int r, int ql, int qr)
{
    if (ql <= l && r <= qr)
    {
        return tu[0];
    }
    if (qr < l || r < ql)
    {
        return 0;
    }
    pushdown(u, l, r);
    return (query(fl, ql, qr) + query(fr, ql, qr)) % MOD;
}

void print(int u, int l, int r)
{
    if (l == r)
    {
        cout << tu[0] << ' ';
        return;
    }
    pushdown(u, l, r);
    print(fl), print(fr);
}

signed main()
{
    cin.tie(0)->sync_with_stdio(false), cout.setf(ios::fixed), cout.precision(10);

    cin >> n >> m;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
    }
    build(1, 1, n);
    for (int i = 1, l, r; i <= m; i++)
    {
        cin >> l >> r;
        int sum = query(1, 1, n, l, r);
        update(1, 1, n, l, r, sum * qpow(r - l + 1) % MOD);
    }
    print(1, 1, n);

    return 0;
}
```

---

