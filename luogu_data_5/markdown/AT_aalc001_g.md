# AT_aalc001_g k 乗和

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 线段树
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_g

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\ldots,A_N)$。

需要处理 $Q$ 个询问，每个询问为以下两种类型之一：

- `1 l r x`：将 $x$ 加到 $A_l,A_{l+1},\ldots,A_r$ 的每一个元素上。
- `2 l r k`：输出 $\displaystyle \sum_{i=l}^{r} A_i^k$，结果对 $998244353$ 取模。

## 输入格式

输入由标准输入给出，格式如下：

> $N\ Q\ A_1\ A_2\ \ldots\ A_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

每条询问按照以下两种格式之一给出：

> $1\ l\ r\ x$

> $2\ l\ r\ k$

## 输出格式

设有 $q$ 个第 2 类询问。输出 $q$ 行，第 $j$ 行输出第 $j$ 个第 2 类询问的答案。

## 样例

### 样例输入 #1

```text
4 5
1 2 3 4
2 1 4 1
2 2 4 2
1 2 3 5
2 1 3 3
2 2 4 4
```

### 样例输出 #1

```text
10
29
856
6753
```

### 样例输入 #2

```text
3 5
998244352 0 2
2 1 3 2
1 1 2 1
2 1 3 4
1 2 3 1000000000
2 1 3 1
```

### 样例输出 #2

```text
5
17
3511297
```

## 提示

### 样例解释 1

对于第 1 个询问，输出 $1+2+3+4=10$。

第 3 个询问后，$A=(1,7,8,4)$。因此对于第 4 个询问，输出 $1^3+7^3+8^3=856$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 10^9$
- 对于第 1 类询问，$1 \leq l \leq r \leq N$，$0 \leq x \leq 10^9$
- 对于第 2 类询问，$1 \leq l \leq r \leq N$，$1 \leq k \leq 4$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AALC001G 题解&浅谈线段树(7)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-14 14:13
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0md6vqj1

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)

[AALC001C 题解&浅谈线段树(3)](/article/yeugjc05)

[AALC001D 题解&浅谈线段树(4)](/article/b62j51wa)

[AALC001E 题解&浅谈线段树(5)](/article/oksqqc41)

[AALC001F 题解&浅谈线段树(6)](/article/o539enuv)

本题是普通线段树的一个习题，所以直接进入题目。

[luogu link](/problem/AT_aalc001_g)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_g)

# Solution

对于一个区间，维护它的一次方至四次方之和，然后暴力二项式定理 `pushdown` 即可。

:::info[展开公式]
$$
\begin{cases}
\begin{aligned}
(x+y)^1&=x+y\\
(x+y)^2&=x^2+2 \times x \times y+y^2\\
(x+y)^3&=x^3+3 \times x^2 \times y+3 \times x \times y^2+y^3\\
(x+y)^4&=x^4+4 \times x^3 \times y+6 \times x^2 \times y^2+4 \times x \times y^3+y^4
\end{aligned}
\end{cases}
$$
:::

当然，一个区间的最后一项要乘上 $len$。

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
const ll inf=9e18,maxn=2e5+1,mod=998244353;
const i128 Inf=1e35;
ll n,a[maxn],q,tr[maxn*4][5],lazy[maxn*4];
void pushup(ll u)
{
	for(int i=1;i<=4;i++) tr[u][i]=(tr[u*2][i]+tr[u*2+1][i])%mod;
}
void build(ll u,ll l,ll r)
{
	if(l==r)
	{
		ll now=1;
		for(int i=1;i<=4;i++) now=now*a[l]%mod,tr[u][i]=now;
		return;
	}
	ll mid=(l+r)/2;
	build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void update(ll u,ll len,ll k,ll k2,ll k3,ll k4)
{
	ll a1=tr[u][1],a2=tr[u][2],a3=tr[u][3],a4=tr[u][4];
	tr[u][1]=(a1+len*k)%mod,tr[u][2]=(a2+2*a1*k%mod+len*k2)%mod,tr[u][3]=(a3+3*a2*k%mod+3*a1*k2%mod+len*k3)%mod,tr[u][4]=(a4+4*a3*k%mod+6*a2*k2%mod+4*a1*k3%mod+len*k4)%mod,lazy[u]=(lazy[u]+k)%mod;
}
void pushdown(ll u,ll l,ll r)
{
	if(!lazy[u]) return;
	ll k1=lazy[u],k2=k1*k1%mod,k3=k2*k1%mod,k4=k3*k1%mod,mid=(l+r)/2;
	update(u*2,mid-l+1,k1,k2,k3,k4),update(u*2+1,r-mid,k1,k2,k3,k4),lazy[u]=0;
}
void modify(ll u,ll l,ll r,ll ql,ll qr,ll x1,ll x2,ll x3,ll x4)
{
	if(ql<=l&&r<=qr) return update(u,r-l+1,x1,x2,x3,x4);
	pushdown(u,l,r);
	ll mid=(l+r)/2;
	if(ql<=mid) modify(u*2,l,mid,ql,qr,x1,x2,x3,x4);
	if(qr>mid) modify(u*2+1,mid+1,r,ql,qr,x1,x2,x3,x4);
	pushup(u);
}
ll query(ll u,ll l,ll r,ll ql,ll qr,ll k)
{
	if(ql<=l&&r<=qr) return tr[u][k];
	pushdown(u,l,r);
	ll mid=(l+r)/2,ans=0;
	if(ql<=mid) ans=(ans+query(u*2,l,mid,ql,qr,k))%mod;
	if(qr>mid) ans=(ans+query(u*2+1,mid+1,r,ql,qr,k))%mod;
	return ans;	
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
  	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i],a[i]%=mod;
	build(1,1,n);
	while(q--)
	{
		ll op,l,r;
		cin>>op>>l>>r;
		if(op==1)
		{
			ll x;
			cin>>x,x%=mod,modify(1,1,n,l,r,x,x*x%mod,x*x%mod*x%mod,x*x%mod*x%mod*x%mod);
		}
		else
		{
			ll k;
			cin>>k,cout<<query(1,1,n,l,r,k)<<"\n";
		}
	}
}
```
:::

---

### 题解 2：题解：AT_aalc001_g k 乗和

- 作者：XsIeEiKcEk（UID 1617786）
- 发布时间：2026-10-13 16:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/s4ywx8vw

先推式子，设 $sum1_{l, r} = \sum_{i = l} ^ r a_i$，$sum2_{l, r} = \sum_{i = l} ^ r a_i ^ 2$，$sum3$ 与 $sum4$ 以此类推，可以发现，若在 $[l, r]$ 增加了 $\Delta$，由二项式定理易得
$$sum1_{l, r} \gets sum1_{l, r} + (r - l + 1) \Delta \\ sum2_{l, r} \gets sum2_{l, r} + 2 \Delta sum1_{l, r} + (r - l + 1) \Delta ^ 2 \\ sum3_{l, r} \gets sum3_{l, r} + 3 \Delta sum2_{l, r} + 3 \Delta ^ 2 sum1_{l, r} + (r - l + 1) \Delta ^ 3 \\ sum4_{l, r} \gets sum4_{l, r} + 4 \Delta sum3_{l, r} + 6 \Delta ^ 2 sum2_{l, r} + 4 \Delta ^ 3 sum1_{l, r} + (r - l + 1) \Delta ^ 4$$
于是可以直接用线段树维护每一个区间的 $sum1$，$sum2$，$sum3$，$sum4$，并记录增加的 $\Delta$ 即 $tag$，最后查询即可。

:::success[Code]{open}
代码有点长。

```cpp
#include <iostream>
using namespace std;
using ll = long long;

constexpr int MAXN = 2e5 + 10;
constexpr int mod = 998244353;

struct SegmentTree {
    ll sum1, sum2, sum3, sum4, tag;
    SegmentTree() {sum1 = sum2 = sum3 = sum4 = tag = 0;}
} tree[MAXN << 2];
int n, q, a[MAXN];

#define ls u << 1
#define rs u << 1 | 1
#define mid (l + r >> 1)

inline ll power(ll x, int b) { // 计算 x ^ b
    switch (b) {
        case 2: return x * x % mod;
        case 3: return x * x % mod * x % mod;
        default: return x * x % mod * x % mod * x % mod;
    }
}

inline void push_up(int u) {
    tree[u].sum1 = tree[ls].sum1 + tree[rs].sum1, tree[u].sum2 = tree[ls].sum2 + tree[rs].sum2, tree[u].sum3 = tree[ls].sum3 + tree[rs].sum3, tree[u].sum4 = tree[ls].sum4 + tree[rs].sum4, tree[u].sum1 %= mod, tree[u].sum2 %= mod, tree[u].sum3 %= mod, tree[u].sum4 %= mod;
}

inline void push_down(int u, int l, int r) {
    if (!tree[u].tag) return ;
    ll val = tree[u].tag;
    tree[ls].sum4 += 4 * val % mod * tree[ls].sum3 % mod + 6 * power(val, 2) % mod * tree[ls].sum2 % mod + 4 * power(val, 3) % mod * tree[ls].sum1 % mod + (mid - l + 1) * power(val, 4) % mod, tree[ls].sum3 += 3 * val % mod * tree[ls].sum2 % mod + 3 * power(val, 2) % mod * tree[ls].sum1 % mod + (mid - l + 1) * power(val, 3) % mod, tree[ls].sum2 += 2 * val % mod * tree[ls].sum1 % mod + (mid - l + 1) * power(val, 2) % mod, tree[ls].sum1 += (mid - l + 1) * val % mod, tree[rs].sum4 += 4 * val % mod * tree[rs].sum3 % mod + 6 * power(val, 2) % mod * tree[rs].sum2 % mod + 4 * power(val, 3) % mod * tree[rs].sum1 % mod + (r - mid) * power(val, 4) % mod, tree[rs].sum3 += 3 * val % mod * tree[rs].sum2 % mod + 3 * power(val, 2) % mod * tree[rs].sum1 % mod + (r - mid) * power(val, 3) % mod, tree[rs].sum2 += 2 * val % mod * tree[rs].sum1 % mod + (r - mid) * power(val, 2) % mod, tree[rs].sum1 += (r - mid) * val % mod, tree[ls].tag += val, tree[rs].tag += val, tree[ls].sum1 %= mod, tree[ls].sum2 %= mod, tree[ls].sum3 %= mod, tree[ls].sum4 %= mod, tree[ls].tag %= mod, tree[rs].sum1 %= mod, tree[rs].sum2 %= mod, tree[rs].sum3 %=mod, tree[rs].sum4 %= mod, tree[rs].tag %= mod, tree[u].tag = 0;
}

inline void build(int u, int l, int r) {
    if (l == r) return tree[u].sum1 = a[l], tree[u].sum2 = power(a[l], 2), tree[u].sum3 = power(a[l], 3), tree[u].sum4 = power(a[l], 4), void();
    build(ls, l, mid), build(rs, mid + 1, r), push_up(u);
}

inline void update(int u, int l, int r, int L, int R, ll val) {
    if (L <= l && r <= R) return tree[u].sum4 += 4 * val % mod * tree[u].sum3 % mod + 6 * power(val, 2) % mod * tree[u].sum2 % mod + 4 * power(val, 3) % mod * tree[u].sum1 % mod + (r - l + 1) * power(val, 4) % mod, tree[u].sum3 += 3 * val % mod * tree[u].sum2 % mod + 3 * power(val, 2) % mod * tree[u].sum1 + (r - l + 1) * power(val, 3) % mod, tree[u].sum2 += 2 * val % mod * tree[u].sum1 % mod + (r - l + 1) * power(val, 2), tree[u].sum1 += (r - l + 1) * val % mod, tree[u].tag += val % mod, tree[u].sum1 %= mod, tree[u].sum2 %= mod, tree[u].sum3 %= mod, tree[u].sum4 %= mod, tree[u].tag %= mod, void();
    push_down(u, l, r);
    if (L <= mid) update(ls, l, mid, L, R, val);
    if (R > mid) update(rs, mid + 1, r, L, R, val);
    push_up(u);
}

// query_i 表示求 sum_i

inline ll query1(int u, int l, int r, int L, int R) {
    if (L <= l && r <= R) return tree[u].sum1;
    push_down(u, l, r);
    ll res = 0;
    if (L <= mid) res = (res + query1(ls, l, mid, L, R)) % mod;
    if (R > mid) res = (res + query1(rs, mid + 1, r, L, R)) % mod;
    return res;
}

inline ll query2(int u, int l, int r, int L, int R) {
    if (L <= l && r <= R) return tree[u].sum2;
    push_down(u, l, r);
    ll res = 0;
    if (L <= mid) res = (res + query2(ls, l, mid, L, R)) % mod;
    if (R > mid) res = (res + query2(rs, mid + 1, r, L, R)) % mod;
    return res;
}

inline ll query3(int u, int l, int r, int L, int R) {
    if (L <= l && r <= R) return tree[u].sum3;
    push_down(u, l, r);
    ll res = 0;
    if (L <= mid) res = (res + query3(ls, l, mid, L, R)) % mod;
    if (R > mid) res = (res + query3(rs, mid + 1, r, L, R)) % mod;
    return res;
}

inline ll query4(int u, int l, int r, int L, int R) {
    if (L <= l && r <= R) return tree[u].sum4;
    push_down(u, l, r);
    ll res = 0;
    if (L <= mid) res = (res + query4(ls, l, mid, L, R)) % mod;
    if (R > mid) res = (res + query4(rs, mid + 1, r, L, R)) % mod;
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
        cin >> op >> l >> r >> k;

        if (op == 1) update(1, 1, n, l, r, k);
        else {
            switch (k) {
                case 1: cout << query1(1, 1, n, l, r) << '\n'; break;
                case 2: cout << query2(1, 1, n, l, r) << '\n'; break;
                case 3: cout << query3(1, 1, n, l, r) << '\n'; break;
                default: cout << query4(1, 1, n, l, r) << '\n'; break;
            }
        }
    }

    return 0;
}
```
:::

---

### 题解 3：题解：AT_aalc001_g k 乗和

- 作者：FlyingCat（UID 1560211）
- 发布时间：2026-12-13 18:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/thvqqwra

本题的特殊就在于乘方。仔细观察数据范围就不难发现 $k\leq 4$。

这使得我们可以用二项式定理暴力展开，记录下每个区间 $1\sim 4$ 次方的和。假设我们对区间的数加上 $k$，这时我们有以下等式：

假设区间长度为 $m$。

- $\sum (A_i+k)=\sum A_i+mk$
- $\sum (A_i+k)^2=\sum (A_i^2+2kA_i+k^2)=\sum A_i^2+2k\sum A_i+mk^2$
- $\sum (A_i+k)^3=\sum (A_i^3+3kA_i^2+3k^2A_i+k^3)=\sum A_i^3+3k\sum A_i^2+3k^2\sum A_i+mk^3$
- $\sum (A_i+k)^4=\sum (A_i^4+4kA_i^3+6k^2A_i^2+4k^3A_i+k^4)=\sum A_i^4+4k\sum A_i^3+6k^2\sum A_i^2+4k^3\sum A_i+mk^4$

然后就是普通的线段树模板了。

:::success[Code]

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5+5, mod = 998244353;
int n, q, a[N];
string s;
struct SegTree{
    struct Node{
        long long p1, p2, p3, p4, len;
        Node operator + (const Node &other) const {
            Node res;
            res.p1 = (p1 + other.p1) % mod;
            res.p2 = (p2 + other.p2) % mod;
            res.p3 = (p3 + other.p3) % mod;
            res.p4 = (p4 + other.p4) % mod;
            res.len = len + other.len;
            return res;
        }
    };
    Node c[N << 2]; long long tag[N];
    #define mid ((l + r) >> 1)
    #define ls(u) ((u) << 1)
    #define rs(u) (((u) << 1) | 1)
    inline void add(int u, int k){
        long long p1 = c[u].p1, p2 = c[u].p2, p3 = c[u].p3, p4 = c[u].p4;
        c[u].p1 = (p1 + c[u].len * k % mod) % mod;
        c[u].p2 = (p2 + p1 * k * 2 % mod + c[u].len * k % mod * k % mod) % mod;
        c[u].p3 = (p3 + p2 * k * 3 % mod + p1 * k % mod * k * 3 % mod + c[u].len * k % mod * k % mod * k % mod) % mod;
        c[u].p4 = (p4 + p3 * k * 4 % mod + p2 * k % mod * k * 6 % mod + p1 * k % mod * k % mod * k * 4 % mod + c[u].len * k % mod * k % mod * k % mod * k % mod) % mod;
    }
    inline void pushdown(int u){
        if(tag[u]){
            tag[ls(u)] = (tag[ls(u)] + tag[u]) % mod, tag[rs(u)] = (tag[rs(u)] + tag[u]) % mod;
            long long k = tag[u];
            add(ls(u), k);
            add(rs(u), k);
            tag[u] = 0;
        }
    }
    inline void MakeNode(int u, int x){
        c[u].p1 = x;
        c[u].p2 = (c[u].p1 * x) % mod;
        c[u].p3 = (c[u].p2 * x) % mod;
        c[u].p4 = (c[u].p3 * x) % mod;
        c[u].len = 1;
    }
    inline void build(int u, int l, int r){
        if(l == r){ MakeNode(u, a[l]); return ; }
        build(ls(u), l, mid);
        build(rs(u), mid + 1, r);
        c[u] = c[ls(u)] + c[rs(u)];
    }
    inline void update(int u, int l, int r, int L, int R, int x){
        pushdown(u);
        if(L <= l && r <= R){ add(u, x); tag[u] += x; return ; }
        if(L <= mid) update(ls(u), l, mid, L, R, x);
        if(R > mid) update(rs(u), mid + 1, r, L, R, x);
        c[u] = c[ls(u)] + c[rs(u)];
    }
    inline Node query(int u, int l, int r, int L, int R){
        pushdown(u);
        if(L <= l && r <= R) return c[u];
        Node res = {0, 0, 0, 0, 0};
        if(L <= mid) res = res + query(ls(u), l, mid, L, R);
        if(R > mid) res = res + query(rs(u), mid + 1, r, L, R);
        return res;
    }
    inline void debug(int u, int l, int r){
        printf("[%d,%d]: %lld %lld %lld %lld\n", l, r, c[u].p1, c[u].p2, c[u].p3, c[u].p4);
        if(l == r) return ;
        debug(ls(u), l, mid);
        debug(rs(u), mid + 1, r);
    }
} tree;
int main(){
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    cin >> n >> q;
    for(int i = 1; i <= n; i++) cin >> a[i];
    tree.build(1, 1, n);
    while(q--){
        int o; cin >> o;
        if(o == 1){
            int l, r, x;
            cin >> l >> r >> x;
            tree.update(1, 1, n, l, r, x);
        } else {
            int l, r, k;
            cin >> l >> r >> k;
            if(k == 1) cout << tree.query(1, 1, n, l, r).p1 << '\n';
            else if(k == 2) cout << tree.query(1, 1, n, l, r).p2 << '\n';
            else if(k == 3) cout << tree.query(1, 1, n, l, r).p3 << '\n';
            else cout << tree.query(1, 1, n, l, r).p4 << '\n';
        }
        //tree.debug(1, 1, n);
    }
    return 0;
}

```

:::

---

### 题解 4：题解：AT_aalc001_g k 乗和

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 22:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9geem8se

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_g)。

题不难，但是有点难调。

区间加，区间 $k$ 次方和（$k \le 4$）。

可以发现：

$$
\begin{aligned}
\sum (a_i + x)^4 &= \sum a_i^4 + 4x\sum a_i^3 + 6x^2\sum a_i^2 + 4x^3\sum a_i + x^4\sum a_i^0 \\
\sum (a_i + x)^3 &= \sum a_i^3 + 3x\sum a_i^2 + 3x^2\sum a_i^2 + x^3\sum a_i^0 \\
\sum (a_i + x)^2 &= \sum a_i^2 + 2x\sum a_i + x^2\sum a_i^0 \\
\sum (a_i + x)^1 &= \sum a_i + x\sum a_i^0 \\
\end{aligned}
$$

按次数从高到低维护即可。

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
	
	struct Info { array <int, 5> Ans; int len; };
	inline Info push_up (const Info &l, const Info &r)
	{
		Info T;
		for (int i = 0; i <= 4; i++) T.Ans[i] = (l.Ans[i] + r.Ans[i]) % mod;
		T.len = l.len + r.len;
		return T;
	}
	inline void push_down (Info &w, const int &x)
	{
		w.Ans[4] = (w.Ans[4] + 4 * x * w.Ans[3] % mod + 6 * x * x % mod * w.Ans[2] % mod + 4 * x * x % mod * x % mod * w.Ans[1] % mod + x * x % mod * x % mod * x % mod * w.len % mod) % mod;
		w.Ans[3] = (w.Ans[3] + 3 * x * w.Ans[2] % mod + 3 * x * x % mod * w.Ans[1] % mod + x * x % mod * x % mod * w.len % mod) % mod;
		w.Ans[2] = (w.Ans[2] + 2 * x * w.Ans[1] % mod + x * x % mod * w.len % mod) % mod;
		w.Ans[1] = (w.Ans[1] + x * w.len % mod) % mod;
	}
	
	struct Sgt { int l, r, tag; Info w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	inline void push_down (const int &u)
	{
		if (sgt[u].tag)
		{
			push_down(sgt[ls].w, sgt[u].tag);
			push_down(sgt[rs].w, sgt[u].tag);
			(sgt[ls].tag += sgt[u].tag) %= mod; (sgt[rs].tag += sgt[u].tag) %= mod;
			sgt[u].tag = 0;
		}
	}
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r, 0 }; sgt[u].w.len = r - l + 1; sgt[u].w.Ans = {0, a[l], a[l] * a[l] % mod, a[l] * a[l] % mod * a[l] % mod, a[l] * a[l] % mod * a[l] % mod * a[l] % mod};
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &l, const int &r, const int &k)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) { push_down(sgt[u].w, k); (sgt[u].tag += k) %= mod; return ; }
		push_down(u);
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (l <= mid) update(ls, l, r, k);
		if (r > mid)  update(rs, l, r, k);
		push_up(u);
	}
	inline Info query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) return sgt[u].w;
		push_down(u);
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
			int l, r, k; scanf("%lld %lld %lld", &l, &r, &k);
			update(1, l, r, k);
		}
		else if (opt == 2)
		{
			int l, r, x; scanf("%lld %lld %lld", &l, &r, &x);
			printf("%lld\n", query(1, l, r).Ans[x] % mod);
		}
	}
	return 0;
}
```

:::

---

### 题解 5：题解：AT_aalc001_g k 乗和

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-13 19:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tvpoaiwj

注意到 $k\le 4$ 启发我们直接维护 $0\sim k$ 次方和就行了。

### sol

这个题左右子树合并是简单的，我们只需要看区间加就行了。

我们就以 $k=4$ 为例，$S_i$ 表示区间的 $i$ 次方和。

区间加 $x$：

1. $S_1'= S_1+xS_0$；
2. $S_2'= S_2+2xS_1+x^2S_0$
3. $S_3'= S_3+3xS_2+3x^2S_1+x^3S_0$；
4. $S_4'= S_4+4xS_3+6x^2S_2+4x^3S_1+x^4S_0$；

然后 $S_1\gets S_1',S_2\gets S_2',S_3\gets S_3',S_4 \gets S_4'$。

其中 $S_0$ 就是区间长度。

就是暴力展开然后往里带。

注意统一求出新的后统一更新旧的。

剩下就简单了，注意取模。

### code

```cpp
const int N = 2e5 + 2,MOD = 998244353 ;
int n,q ;
ll a[N] ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	struct st {
		ll s[5],tag ;
		st () {s[0] = s[1] = s[2] = s[3] = s[4] = tag = 0 ;}
	}t[N << 2] ;
	inline void maketag (fi u,fl k) {
		re ll v = k % MOD ;
		if (!v) return ;
		re ll v2 = v * v % MOD ;
		re ll v3 = v2 * v % MOD ;
		re ll v4 = v3 * v % MOD ;
		re ll s0 = t[u].s[0],s1 = t[u].s[1],s2 = t[u].s[2],s3 = t[u].s[3],s4 = t[u].s[4] ;
		t[u].s[4] = (s4 + 4 * v % MOD * s3 + 6 * v2 % MOD * s2 + 4 * v3 % MOD * s1 + v4 * s0) % MOD ;
		t[u].s[3] = (s3 + 3 * v % MOD * s2 + 3 * v2 % MOD * s1 + v3 * s0) % MOD ;
		t[u].s[2] = (s2 + 2 * v % MOD * s1 + v2 * s0) % MOD ;
		t[u].s[1] = (s1 + v * s0) % MOD ;
		t[u].tag = (t[u].tag + v) % MOD ;
	}
	inline void pushdown (fi u) {
		if (!t[u].tag) return ;
		maketag(ls(u),t[u].tag),maketag(rs(u),t[u].tag) ;
		t[u].tag = 0 ;
	}
	inline void pushup (fi u) {
		for (re int i = 0 ; i <= 4 ; ++i) {
			t[u].s[i] = t[ls(u)].s[i] + t[rs(u)].s[i] ;
			if (t[u].s[i] >= MOD) t[u].s[i] -= MOD ;
		}
	}
public :
	inline void build (fi u,fi l,fi r) {
		if (l == r) {
			re ll v = a[l] % MOD ;
			re ll v2 = v * v % MOD ;
			re ll v3 = v2 * v % MOD ;
			re ll v4 = v3 * v % MOD ;
			t[u].s[0] = 1,t[u].s[1] = v,t[u].s[2] = v2,t[u].s[3] = v3,t[u].s[4] = v4,t[u].tag = 0 ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u) ;
	}
	inline void update (fi u,fi l,fi r,fi L,fi R,fl k) {
		if (L <= l && r <= R) return maketag(u,k) ;
		pushdown(u) ;
		if (L <= mid) update(ls(u),l,mid,L,R,k) ;
		if (R > mid) update(rs(u),mid + 1,r,L,R,k) ;
		pushup(u) ;
	}
	inline ll query (fi u,fi l,fi r,fi L,fi R,fi k) {
		if (L <= l && r <= R) return t[u].s[k] ;
		pushdown(u) ;
		re ll res = 0 ;
		if (L <= mid) res += query(ls(u),l,mid,L,R,k) ;
		if (R > mid) res += query(rs(u),mid + 1,r,L,R,k) ;
		return res % MOD ;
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
		re int op,l,r ;
		read(op,l,r) ;
		if (op == 1) {
			re ll x ;
			read(x) ;
			T.update(1,1,n,l,r,x) ;
		}
		if (op == 2) {
			re int k ;
			read(k) ;
			write(T.query(1,1,n,l,r,k),endl) ;
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

### 题解 6：题解：AT_aalc001_g k 乗和

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-11-24 19:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jq7wexcq

## 题意

有两种操作。

操作一：给定 $l$，$r$，$k$，让符合 $l \le i \le r$ 的 $a_i$ 加上 $k$。

操作二：给定 $l$，$r$，求出 $\sum_{i=l}^{r} a_i ^ k$。

$n \le 2 \times 10^5$。

## 思路

我们原来维护的是区间 $[l,r]$ 中的 $\sum_{i=l}^r a_i ^ k$，现在要求的是 $\sum_{i=1}^r (a_i + x)^k$，考虑如何维护这个问题。

当 $k = 1$ 时，答案很显然就是 $\sum_{i=l}^r a_i + (r - l + 1) \times x$，那么如何拓展到 $k$ 更大的情况呢。

以 $k = 2$，区间长度等于 $3$ 的情况为例：

$(a_1 + x)^2 = a_1^2 + 2x \cdot a_1 + x^2$

$(a_2 + x)^2 = a_2^2 + 2x \cdot a_2 + x^2$

$(a_3 + x)^2 = a_3^2 + 2x \cdot a_3 + x^2$

那么新的区间平方和就是 $(a_1^2 + a_2^2 + a_3^2)+2 \times (a_1 + a_2 + a_3) + 3 \times x^2$。

显然，第一项和第二项是我们维护过的，第三项可以直接求出。

那么三次方同理，可以暴力展开，这里仅给出展开后的结果。

设 $S_i$ 为该区间所有数 $i$ 次方的总和：


$S_{3}+3x\cdot S_{2}+3x^{2}\cdot S_{1}+n\cdot x^{3}$

因为二项式定理，该多项式其实就是一个杨辉三角。

系数可以通过二项式定理推出来。

暴力下放懒标记即可。

## 代码

```cpp
#include<bits/stdc++.h>
#define int __int128
using namespace std;
const int maxn=2e5+10;
const int mod=998244353;
int tre[4*maxn][5];
int tg[4*maxn];
int32_t a[maxn];
void build(int id,int l,int r)
{
    if(l==r)
    {
        tre[id][1]=a[l]%mod;
        tre[id][2]=tre[id][1]*a[l]%mod;
        tre[id][3]=tre[id][2]*a[l]%mod;
        tre[id][4]=tre[id][3]*a[l]%mod;
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);
    build(id*2+1,mid+1,r);
    for (int i=1;i<=4;i++)
        tre[id][i]=(tre[id*2][i]%mod+tre[id*2+1][i]%mod)%mod;
}
void solve(int id,int l,int r,int y)//区间[l,r]加上y
{
    int len=r-l+1;//区间长度
    y%mod,len%=mod;
    int s1=tre[id][1]%mod,s2=tre[id][2]%mod,s3=tre[id][3]%mod,s4=tre[id][4]%mod;//记录一下原始值
    int y1=y%mod,y2=y*y%mod,y3=y*y*y%mod,y4=y*y*y*y%mod;//记录y的幂次
    tre[id][4]=(s4+4*y1%mod*s3%mod+6*y2%mod*s2%mod+4*y3%mod*s1%mod+len*y4%mod)%mod;
    tre[id][3]=(s3+3*y1%mod*s2%mod+3*y2%mod*s1%mod+len*y3%mod)%mod;
    tre[id][2]=(s2+2*y1%mod*s1%mod+len*y2%mod)%mod;
    tre[id][1]=(s1+len*y1%mod)%mod;
    tg[id]=(tg[id]+y)%mod;//懒标记累加
}
void pushdown(int id,int l,int r)
{
    if(tg[id])
    {
        int mid=(l+r)/2;
        solve(id*2,l,mid,tg[id]);//下放懒标记
        solve(id*2+1,mid+1,r,tg[id]);//下放懒标记
        tg[id]=0;//清空懒标记
    }
}
void modify(int id,int l,int r,int ql,int qr,int x)
{
    if(ql<=l&&r<=qr)
    {
        solve(id,l,r,x);//区间加
        return;
    }
    pushdown(id,l,r);
    int mid=(l+r)/2;
    if(ql<=mid)
        modify(id*2,l,mid,ql,qr,x);
    if(qr>mid)
        modify(id*2+1,mid+1,r,ql,qr,x);
    for (int i=1;i<=4;i++)
        tre[id][i]=(tre[id*2][i]%mod+tre[id*2+1][i]%mod)%mod;
}
int query(int id,int l,int r,int ql,int qr,int x)
{
    if(ql<=l&&r<=qr)
        return tre[id][x];
    int ans=0;
    pushdown(id,l,r);
    int mid=(l+r)/2;
    if(ql<=mid)
        ans+=query(id*2,l,mid,ql,qr,x);
    ans%=mod;
    if(qr>mid)
        ans+=query(id*2+1,mid+1,r,ql,qr,x);
    ans%=mod;
    return ans;
}
int32_t n,m;
int32_t op;
int32_t l,r,x;
signed main()
{
    cin>>n>>m;
    for (int i=1;i<=n;i++)
        cin>>a[i];
    build(1,1,n);//建树
    while(m--)
    {
        cin>>op;
        if(op==1)
        {
            cin>>l>>r>>x;
            modify(1,1,n,l,r,x);
        }
        else
        {
            cin>>l>>r>>x;
            cout<<(int32_t)query(1,1,n,l,r,x)<<endl;
        }
    }
}
```

---

### 题解 7：题解：AT_aalc001_g k 乗和

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 12:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c7ldaeln

这道题赛时三罚时，有点恶心。

### 题意
维护一个支持区间加，区间求 $\sum a_i^k$ 的序列。其中 $1 \le k \le 4$。

### 做法

显然使用线段树，考虑维护区间的一次方的和，二次方的和，三次方的和，四次方的和。

设当前节点维护的区间长度为 $len$，区间内每个数整体加上 $x$。根据二项式定理，有：

$$(a+x)^1 = a + x$$

$$(a+x)^2 = a^2 + 2ax + x^2$$

$$(a+x)^3 = a^3 + 3a^2x + 3ax^2 + x^3$$

$$(a+x)^4 = a^4 + 4a^3x + 6a^2x^2 + 4ax^3 + x^4$$

对区间内所有元素求和，记 $S_k = \sum a_i^k$，则更新后的各次幂和为：

$$S_1' = S_1 + len \cdot x$$

$$S_2' = S_2 + 2x \cdot S_1 + len \cdot x^2$$

$$S_3' = S_3 + 3x \cdot S_2 + 3x^2 \cdot S_1 + len \cdot x^3$$

$$S_4' = S_4 + 4x \cdot S_3 + 6x^2 \cdot S_2 + 4x^3 \cdot S_1 + len \cdot x^4$$

**注意更新顺序必须从高次到低次**（先算 $S_4'$，再算 $S_3'$，以此类推），因为计算 $S_4'$ 时需要用到旧的 $S_3$，如果先更新 $S_3$ 就会用上新值导致错误。

单次询问复杂度 $O(\log n)$，总复杂度 $O(n + q \log n)$。

### 注意
注意更新顺序。且每次乘了一坨东西后一定要取模，否则会溢出。如果你老是 WA，可以检查一下取模。

这是更新的代码
```cpp
void adde(int u,int x,int len){
	tree[u].ans4 = (tree[u].ans4 + 4 * tree[u].ans3 % mod * x % mod + 6 * tree[u].ans2 % mod * x % mod * x % mod + 4 * tree[u].ans1 % mod * x % mod * x % mod * x % mod + len * x % mod * x % mod * x % mod * x % mod) % mod;
    tree[u].ans3 = (tree[u].ans3 + 3 * tree[u].ans1 % mod * x % mod * x % mod + 3 * tree[u].ans2 % mod * x % mod + len * x % mod * x % mod * x % mod) % mod; 
    tree[u].ans2 = (tree[u].ans2 + len * x % mod * x % mod + 2 * tree[u].ans1 % mod * x % mod) % mod;
    tree[u].ans1 = (tree[u].ans1 + len * x % mod) % mod;
}
```

### AC code
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int mod = 998244353;
const int N = 2e5 + 5;
int n;
struct node{
    int ans1,ans2,ans3,ans4;
    node(){
    	ans1 = 0,ans2 = 0,ans3 = 0,ans4 = 0;
    }
}tree[N << 2];
int a[N],tag[N << 2];
void pushup(int u){
    tree[u].ans1 = (tree[u << 1].ans1 + tree[u << 1 | 1].ans1) % mod;
    tree[u].ans2 = (tree[u << 1].ans2 + tree[u << 1 | 1].ans2) % mod;
    tree[u].ans3 = (tree[u << 1].ans3 + tree[u << 1 | 1].ans3) % mod;
    tree[u].ans4 = (tree[u << 1].ans4 + tree[u << 1 | 1].ans4) % mod;
}
void build(int u,int l,int r){
    if(l == r){
        tree[u].ans1 = a[l] % mod;
        tree[u].ans2 = tree[u].ans1 * a[l] % mod;
        tree[u].ans3 = tree[u].ans2 * a[l] % mod;
        tree[u].ans4 = tree[u].ans3 * a[l] % mod;
        return;
    }
    int mid = (l + r) >> 1;
    build(u << 1,l,mid);
    build(u << 1 | 1,mid + 1,r);
    pushup(u);
}
void adde(int u,int x,int len){
	tree[u].ans4 = (tree[u].ans4 + 4 * tree[u].ans3 % mod * x % mod + 6 * tree[u].ans2 % mod * x % mod * x % mod + 4 * tree[u].ans1 % mod * x % mod * x % mod * x % mod + len * x % mod * x % mod * x % mod * x % mod) % mod;
    tree[u].ans3 = (tree[u].ans3 + 3 * tree[u].ans1 % mod * x % mod * x % mod + 3 * tree[u].ans2 % mod * x % mod + len * x % mod * x % mod * x % mod) % mod; 
    tree[u].ans2 = (tree[u].ans2 + len * x % mod * x % mod + 2 * tree[u].ans1 % mod * x % mod) % mod;
    tree[u].ans1 = (tree[u].ans1 + len * x % mod) % mod;
}
void pushdown(int u,int l,int r){
	if(!tag[u]) return;
	int mid = l + r >> 1;
	adde(u << 1,tag[u],mid - l + 1);
	adde(u << 1 | 1,tag[u],r - mid);
	tag[u << 1] = (tag[u] + tag[u << 1]) % mod;
	tag[u << 1 | 1] = (tag[u] + tag[u << 1 | 1]) % mod;
	tag[u] = 0;
	pushup(u);
} 
void update(int u,int l,int r,int L,int R,int x){
    if(r < L || l > R){
    	return;
	}
    if(L <= l && r <= R){
    	int len = r - l + 1;
    	adde(u,x,len);
    	tag[u] = (tag[u] + x) % mod;
    	return;
	}
	pushdown(u,l,r);
    int mid = (l + r) >> 1;
    update(u << 1,l,mid,L,R,x);
    update(u << 1 | 1,mid + 1,r,L,R,x);
    pushup(u);
}
int query(int u,int l,int r,int L,int R,int k){
    if(r < L || l > R) return 0;
    if(L <= l && r <= R){
    	if(k == 1){
    		return tree[u].ans1;
		}
		if(k == 2){
			return tree[u].ans2;
		}
		if(k == 3){
			return tree[u].ans3;
		}
    	return tree[u].ans4;
	}
	pushdown(u,l,r);
    int mid = (l + r) >> 1;
    return (query(u << 1,l,mid,L,R,k) + query(u << 1 | 1,mid + 1,r,L,R,k)) % mod;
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
            int l,r,k;
            cin >> l >> r >> k;
            cout << query(1,1,n,l,r,k) << endl;
        }
    }
    return 0;
}
```

[赛时AC记录](https://atcoder.jp/contests/aalc001/submissions/79987214)

---

