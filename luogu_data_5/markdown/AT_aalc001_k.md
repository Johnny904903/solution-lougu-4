# AT_aalc001_k 多重集合

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 树状数组, 离散化, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_k

## 题目描述

有一个整数多重集 $S$。最初，$S$ 包含 $N$ 个元素 $A_1, A_2, \ldots, A_N$。

现在要处理 $Q$ 个查询。每个查询有以下三种类型之一：

- `1 x`：向 $S$ 中添加 $1$ 个 $x$。
- `2 x`：从 $S$ 中删除 $1$ 个 $x$。保证在处理此查询之前，$S$ 中至少有 $1$ 个 $x$。
- `3`：设 $x_1, x_2, \ldots, x_k$ 为升序排列后（含重复）的 $S$ 中所有元素序列。输出 $ \displaystyle \sum_{i=1}^{k} i x_i $，并对 $998244353$ 取模。

当 $S$ 为空时，$k=0$，此时上述和定义为 $0$。

## 输入格式

输入从标准输入读入，格式如下：

> $N \ Q \ A_1 \ A_2 \ \ldots \ A_N \ \mathrm{query}_1 \ \mathrm{query}_2 \ \vdots \ \mathrm{query}_Q$

每个查询的格式如下：

> $1 \ x$

> $2 \ x$

> $3$

## 输出格式

设类型为 $3$ 的查询有 $q$ 次。输出 $q$ 行，第 $j$ 行输出第 $j$ 次类型为 $3$ 查询的答案。

## 样例

### 样例输入 #1

```text
4 8
3 1 3 2
3
1 0
3
2 3
3
2 3
3
1 2
```

### 样例输出 #1

```text
26
35
20
8
```

### 样例输入 #2

```text
1 5
998244353
3
2 998244353
3
1 1000000000
3
```

### 样例输出 #2

```text
0
0
1755647
```

## 提示

### 样例解释 1

将初始 $S$ 升序排列得到 $(1,2,3,3)$，所以第一个查询输出 $1 \times 1 + 2 \times 2 + 3 \times 3 + 4 \times 3 = 26$。

### 样例解释 2

对于类型为 $3$ 的查询，此时 $S$ 为空，因此输出 $0$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 10^9$
- 对于类型 $1$ 和 $2$ 的查询，$0 \leq x \leq 10^9$
- 对于每个类型 $2$ 查询，在处理之前，$S$ 中至少有 $1$ 个 $x$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_aalc001_k 多重集合

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-14 07:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/839nxl4o

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_k)。

把这个集合用权值线段树维护，发现合并是困难的，于是尝试化式子。

观察到

$$
\begin{aligned}
\sum_{i = 1}^r ix_i &= \sum_{i = 1}^l ix_i + \sum_{i = l + 1}^r ix_i \\
&= \sum_{i = 1}^l ix_i + \sum_{i = 1}^{r - l} (i + l)x_{i + l} \\
&= \sum_{i = 1}^l ix_i + \sum_{i = 1}^{r - l} ix_{i + l} + \sum_{i = 1}^{r - l} lx_{i + l} \\
\end{aligned}
$$

令 $\text{sum(A)}$ 为序列 $A$ 的和，$\text{len(A)}$ 为序列 $A$ 的长度，$\text{val(A)}$ 为序列 $A$ 的权值。

那么有 $\text{val(AB)} = \text{val(A)} + \text{val(B)} + \text{len(A)}\text{sum(B)}$。

照着这个维护即可，注意动态开点。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010, MaxN = 1e9, mod = 998244353;

namespace Segment_Tree
{
	struct Info { int val, len, sum; };
	inline Info push_up (const Info &l, const Info &r)
	{
		Info T;
		T.sum = (l.sum + r.sum) % mod; T.len = l.len + r.len;
		T.val = (l.val + r.val + l.len * r.sum) % mod;
		return T;
	}
	
	#define ls (sgt[u].l)
	#define rs (sgt[u].r)
	
	int idx = 0;
	struct Sgt { int l, r; Info w; } sgt[N * 40];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void update (int &u, const int &ql, const int &qr, const int &x, const int &k)
	{
		if (u == 0) u = ++idx;
		if (ql == qr)
		{
			if (k == 1) sgt[u].w.len++,
						(sgt[u].w.sum += x) %= mod,
						sgt[u].w.val = sgt[u].w.len * (sgt[u].w.len + 1) / 2 % mod * x % mod;
			else		sgt[u].w.len--,
						(((sgt[u].w.sum -= x) %= mod) += mod) % mod,
						sgt[u].w.val = sgt[u].w.len * (sgt[u].w.len + 1) / 2 % mod * x % mod;
			return ;
		}
		int mid = ql + qr >> 1;
		if (x <= mid) update(ls, ql, mid, x, k);
		else 		  update(rs, mid + 1, qr, x, k);
		push_up(u);
	}
	inline Info query (const int &u, const int &ql, const int &qr, const int &l, const int &r)
	{
		if (u == 0) return (Info) {0, 0, 0};
		if (l <= ql && qr <= r) return sgt[u].w;
		int mid = ql + qr >> 1;
		if (qr <= mid) return query(ls, ql, mid, l, r);
		if (ql > mid)  return query(rs, mid + 1, qr, l, r);
		return push_up(query(ls, ql, mid, l, r), query(rs, mid + 1, qr, l, r));
	}
}
using namespace Segment_Tree;

int n, q, rt;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld %lld", &n, &q);
	for (int i = 1; i <= n; i++)
	{
		int x; scanf("%lld", &x);
		update(rt, 0, MaxN, x, 1);
	}
	
	while (q--)
	{
		int opt;
		scanf("%lld", &opt);
		if (opt <= 2)
		{
			int x; scanf("%lld", &x);
			update(rt, 0, MaxN, x, 3 - opt * 2);
		}
		else printf("%lld\n", query(rt, 0, MaxN, 0, MaxN).val % mod);
	}
	return 0;
}
```

:::

---

### 题解 2：题解：AT_aalc001_k 多重集合

- 作者：_Alyx（UID 751367）
- 发布时间：2026-10-13 14:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kny9q7c2

### AAL Contest 001: Let's use fenwick tree!
维护答案。考虑插入一个值，且它的排名为 $rnk$，就会使答案增加 $rnk\times val$，以及所有后面的元素的排名会增加 $1$，答案增加它们的和。用两个树状数组分别维护排名以及和即可。

::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
inline int read(){
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9') f=(ch=='-')?-1:1,ch=getchar();
	while(ch>='0'&&ch<='9') x=x*10+ch-'0',ch=getchar();
	return x*f;
}
inline void print(int x){
	if(x<0) putchar('-'),x=-x;
	if(x>9) print(x/10);
	putchar(x%10+'0');
} 
const int N=4e5+10,mod=998244353;
struct Bit{
	int b[N];
	inline int lowbit(int x){return x&(-x);}
	void upd(int k,int x){for(int i=k;i<=N;i+=lowbit(i)) b[i]=(b[i]+x+mod)%mod;}
	int qry(int x){int res=0;for(int i=x;i;i-=lowbit(i)) res=(res+b[i])%mod;return res;}
}bit1,bit2;
int a[N],b[N];
pair<int,int> qry[N];
unordered_map<int,int> mp;
signed main(){
	int n=read(),q=read(),cnt=0;
	for(int i=1;i<=n;i++) a[i]=b[++cnt]=read();
	for(int i=1;i<=q;i++){
		int op=read(),x;
		if(op==3) qry[i]={op,0};
		else{
			if(op==1) x=read(),qry[i]={op,x};
			if(op==2) x=read(),qry[i]={op,x};
			b[++cnt]=x;
		}
	}sort(b+1,b+cnt+1),cnt=unique(b+1,b+cnt+1)-b-1;
	for(int i=1;i<=cnt;i++) mp[b[i]]=i;
	int sum=0;
	for(int i=1;i<=n;i++){
		int pos=mp[a[i]],rnk=bit1.qry(pos);
		bit1.upd(pos,1),sum=(sum+((rnk+1)*a[i])%mod)%mod;
		sum=(sum+(bit2.qry(cnt)-bit2.qry(pos)+mod)%mod)%mod,bit2.upd(pos,a[i]); 
	}
	for(int i=1;i<=q;i++){
		auto [op,x]=qry[i];
		if(op==1){
			int pos=mp[x],rnk=bit1.qry(pos);
			bit1.upd(pos,1),sum=(sum+((rnk+1)*x)%mod)%mod;
			sum=(sum+(bit2.qry(cnt)-bit2.qry(pos)+mod)%mod)%mod,bit2.upd(pos,x);
		}
		if(op==2){
			int pos=mp[x],rnk=bit1.qry(pos);
			bit1.upd(pos,-1),sum=(sum-(rnk*x)%mod+mod)%mod;
			sum=(sum-(bit2.qry(cnt)-bit2.qry(pos)+mod)%mod+mod)%mod,bit2.upd(pos,-x);
		}
		if(op==3) print(sum),putchar('\n');
	}
	return 0;
}

```
::::

---

### 题解 3：AT_aalc001_k 题解

- 作者：albertting（UID 1024213）
- 发布时间：2026-10-14 19:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5uk7uxah

### AAL Contest 001: Let's use Treap!

发现这个动态插入删除平衡树很能做，首先假设我们已经知道两个子树答案，然后这个加权和发现合并的时候，右子树的每个元素系数相当于整体平移了左子树和根的总大小，于是乘上一个这个系数即可。节点维护子树加权和，子树大小。

### Code

```cpp
// Author: albertting
// Time: 2026/10/12 15:20:04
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

constexpr ll P = 998244353;

struct FHQTreap {
    using T = int;

    struct Node {
        int l, r;
        T val;
        unsigned pri;
        int sz;
        ll sum;
        ll wsum;
    };

    int n;
    vector<Node> tr;
    int tot;
    int root;

    static unsigned rng() {
        static uint64_t x = chrono::steady_clock::now().time_since_epoch().count();
        x += 0x9e3779b97f4a7c15ULL;
        uint64_t z = x;
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        return (unsigned)(z ^ (z >> 31));
    }

public:
    FHQTreap(int _n = 0) { init(_n); }

    void init(int _n) {
        n = _n;
        tot = 0;
        root = 0;
        tr.assign(n + 10, Node{0, 0, T(0), 0, 0, 0, 0});
    }

    void insert(T x) {
        int a, b;
        split(root, x, a, b);
        root = merge(merge(a, newNode(x)), b);
    }

    void erase(T x) {
        int a, b, c;
        split(root, x, a, b);
        split(a, x - 1, a, c);
        c = merge(tr[c].l, tr[c].r);
        root = merge(merge(a, c), b);
    }

    ll queryWeightedSum() const {
        return tr[root].wsum;
    }

private:
    int newNode(T x) {
        tr[++tot] = {0, 0, x, rng(), 1, (ll)x % P, (ll)x % P};
        return tot;
    }

    void pushUp(int u) {
        int l = tr[u].l, r = tr[u].r;
        tr[u].sz = tr[l].sz + tr[r].sz + 1;
        tr[u].sum = (tr[l].sum + tr[r].sum + tr[u].val) % P;
        tr[u].wsum = (tr[l].wsum + tr[r].wsum
                + (ll)(tr[l].sz + 1) % P * ((tr[r].sum + tr[u].val) % P) % P) % P;
    }

    void split(int u, T key, int &l, int &r) {
        if(!u) {
            l = r = 0;
            return;
        }

        if(tr[u].val <= key) {
            l = u;
            split(tr[u].r, key, tr[u].r, r);
        } else {
            r = u;
            split(tr[u].l, key, l, tr[u].l);
        }
        pushUp(u);
    }

    int merge(int l, int r) {
        if(!l || !r) return l + r;
        if(tr[l].pri > tr[r].pri) {
            tr[l].r = merge(tr[l].r, r);
            pushUp(l);
            return l;
        } else {
            tr[r].l = merge(l, tr[r].l);
            pushUp(r);
            return r;
        }
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);
    
    int n, q;
    cin >> n >> q;
    FHQTreap tr(n + q + 5);
    for(int i = 1; i <= n; i++) {
        int x;
        cin >> x;
        tr.insert(x);
    }
    while(q--) {
        int op;
        cin >> op;
        if(op == 1) {
            int x;
            cin >> x;
            tr.insert(x);
        } else if(op == 2) {
            int x;
            cin >> x;
            tr.erase(x);
        } else {
            cout << tr.queryWeightedSum() % P << '\n';
        }
    }

    __Made in China__
}

```

---

### 题解 4：题解：AT_aalc001_k 多重集合

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-14 08:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rc43g1h9

权值线段树。

线段树内维护值域区间数的个数 $cnt$，和 $sum$，以及答案 $ans$。

维护 $cnt$ 的原因是直觉的，一个数对答案的贡献等于区间比她小的数个个数再乘 $val$。

维护 $sum$ 的原因在于左右子树合并：

1. $cnt,sum$ 是简单的，左右子树相加。
2. 对于 $ans_u$，$ans_{ls(u)}$ 是直接加的，没有变排名；而 $rs(u)$ 的所有数的排名都会往右移动 $cnt_{ls(u)}$ 个，那么对于答案就要再加上 $cnt_{ls(u)}sum_{rs(u)}$。

   所以 $ans_u=ans_{ls(u)}+ans_{rs(u)}+cnt_{ls(u)}sum_{rs(u)}$。

特殊地是对于叶子，$ans$ 是一个等差数列。

并且注意哪些地方要取模，哪些地方不能取模。

查询可以做到 $O(1)$。

由于值域很大我们做动态开点。

```cpp
const int MAX_NODE = 1.3e7 + 5 ;
const ll MOD = 998244353,INV2 = 499122177,INF = 1e9 ;
int n,q,root,idx ;
struct st {
	int ls,rs ;
	ll cnt,sum,ans ;
}t[MAX_NODE] ;
class ST {
private :
	inline void pushup (fi u) {
		re int ls = t[u].ls,rs = t[u].rs ;
		t[u].cnt = t[ls].cnt + t[rs].cnt ;
		t[u].sum = t[ls].sum + t[rs].sum ;
		if (t[u].sum >= MOD) t[u].sum -= MOD ;
		t[u].ans = (t[ls].ans + t[rs].ans + (t[ls].cnt % MOD) * t[rs].sum) % MOD ;
	}
public :
	inline void update (int &u,fl l,fl r,fl pos,fl d) {
		if (!u) u = ++idx ;
		if (l == r) {
			re ll c = t[u].cnt + d ;
			re ll v = pos % MOD ;
			re ll cm = c % MOD ;
			t[u].cnt = c ;
			t[u].sum = cm * v % MOD ;
			t[u].ans = cm * (cm + 1) % MOD * INV2 % MOD * v % MOD ;
			return ;
		}
		re ll mid = (l + r) >> 1 ;
		if (pos <= mid) update(t[u].ls,l,mid,pos,d) ;
		else update(t[u].rs,mid + 1,r,pos,d) ;
		pushup(u) ;
	}
	inline ll query () {
		return t[root].ans ;
	}
} ;
ST T ;
inline void solve () {
	read(n,q) ;
	for (re int i = 1 ; i <= n ; ++i) {
		re ll x ;
		read(x) ;
		T.update(root,0,INF,x,1) ;
	}
	while (q--) {
		re int op ;
		read(op) ;
		if (op == 1) {
			re ll x ;
			read(x) ;
			T.update(root,0,INF,x,1) ;
		} else if (op == 2) {
			re ll x ;
			read(x) ;
			T.update(root,0,INF,x,-1) ;
		} else {
			write(T.query(),endl) ;
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

### 题解 5：AT_aalc001_k

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-10-12 17:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yfnnhqhg

首先这个在线维护排名不太像是给人做的。考虑把每个数离线下来排序组成一个序列。那么一个数的贡献显然是它前面有多少个数（算上自己，也就是排名），再乘上他本身。

接下来就线段树维护了。对于节点 $o$，我们维护：

- $ans$，表示这个区间的答案;
- $sum$，表示这个区间的数的和;
- $cnt$，表示这个区间的数的个数。

合并的话，我们发现对于左儿子 $ls$，它的贡献是不变的；而右儿子 $rs$ 区间内，每个数的排名都会增加 $cnt_{ls}$，那么所有数就会增加 $cnt_{ls}\times sum_{rs}$。于是：

- $ans_o=ans_{ls}+ans_{rs}+cnt_{ls}\times sum_{rs}$；
- $sum_o=sum_{ls}+sum_{rs}$；
- $cnt_o=cnt_{ls}+cnt_{rs}$。

时间复杂度 $O((n+q)\log (n+q))$。

:::success[AC code]
```cpp
#define int ll
const int p = 998244353;
const int N = 4e5+8;
int n, q;
int a[N];
int len, b[N];
struct query {
	int op, x;
}que[N];
struct node {
	ll sum, cnt, ans;
};
struct SGT {
#define ls (o<<1)
#define rs (o<<1|1)
#define mid ((l+r)>>1)
	node t[N<<2];
	node pu(node lc, node rc) {
		node tmp;
		tmp.sum = (lc.sum+rc.sum)%p;
		tmp.cnt = lc.cnt+rc.cnt;
		tmp.ans = ((lc.ans+rc.ans)%p+lc.cnt*rc.sum%p)%p;
		return tmp;
	}
	void upd(int o, int l, int r, int pos, int v) {
		if(l == r) {
			ll val = b[l]%p; 
			if(v == 1) t[o].cnt++;
			t[o].ans = (t[o].ans+v*val%p*(t[o].cnt%p)%p+p)%p;
			t[o].sum = (t[o].sum+val*v%p+p)%p;
			if(v == -1) t[o].cnt--;
			return ;
		}
		if(pos <= mid) upd(ls, l, mid, pos, v);
		else upd(rs, mid+1, r, pos, v);
		t[o] = pu(t[ls], t[rs]);
	}
}T;
signed main()
{
	read(n);
	read(q);
	rep(i,1,n) read(a[i]), b[++len] = a[i];
	rep(i,1,q) {
		read(que[i].op);
		if(que[i].op == 1) read(que[i].x), b[++len] = que[i].x;
		else if(que[i].op == 2) read(que[i].x);
	}
	sort(b+1, b+len+1);
	len = unique(b+1, b+len+1)-b-1;
	rep(i,1,n) {
		int pos = lower_bound(b+1, b+len+1, a[i])-b;
		T.upd(1, 1, len, pos, 1);
	}
	rep(i,1,q) {
		int op = que[i].op;
		int x = que[i].x;
		if(op == 1) {
			int pos = lower_bound(b+1, b+len+1, x)-b;
			T.upd(1, 1, len, pos, 1);
		}
		else if(op == 2) {
			int pos = lower_bound(b+1, b+len+1, x)-b;
			T.upd(1, 1, len, pos, -1);
		}
		else cout << T.t[1].ans << "\n";
	}
	return 0;
}
```
:::

---

