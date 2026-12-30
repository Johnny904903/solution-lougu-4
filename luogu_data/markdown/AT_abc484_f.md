# AT_abc484_f [ABC484F] Make them monochrome

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc484_f

## 题目描述

给定一个长度为 $ N $ 的整数序列 $ A=(A_1,A_2,\dots,A_N) $。请依次处理以下 $ Q $ 次询问。

类型 $ 1 $：

> $1$ $ i $ $ x $

将 $ A_i $ 修改为 $ x $。

类型 $ 2 $：

> $2$ $ l $ $ r $

假设可以将 $ A_l,A_{l+1},\dots,A_r $ 中的每个 $ -1 $ 分别替换为任意正整数。如果能使 $ A_l,A_{l+1},\dots,A_r $ 中的所有元素都相等，则输出 `Yes`，否则输出 `No`。这些替换不会实际修改序列。

## 输入格式

从标准输入读入数据，格式如下，其中 $ {\rm Query}_i $ 表示第 $ i $ 次询问：

> $ N $ $ Q $  
> $ A_1 $ $ A_2 $ $ \dots $ $ A_N $  
> $ {\rm Query}_1 $  
> $ {\rm Query}_2 $  
> $ \vdots $  
> $ {\rm Query}_Q $

## 输出格式

对于每次类型 $ 2 $ 的询问，输出一行答案。

## 样例

### 样例输入 #1

```text
8 9
5 -1 3 -1 2 3 4 5
2 3 6
1 5 -1
2 3 6
1 7 5
2 7 8
2 1 8
1 3 5
1 6 -1
2 1 8
```

### 样例输出 #1

```text
No
Yes
Yes
No
Yes
```

## 提示

### 样例 1 解释

该样例包含 $ 9 $ 次询问。下面解释前 $ 3 $ 次询问。

- 初始时，$ A=(5,-1,3,-1,2,3,4,5) $。
- 第 $ 1 $ 次询问是类型 $ 2 $，对应的子数组为 $ (3,-1,2,3) $。按题目所述的方式替换后，无法使所有元素都相等，因此输出 `No`。
- 第 $ 2 $ 次询问是类型 $ 1 $，将 $ A_5 $ 修改为 $ -1 $。修改后，$ A=(5,-1,3,-1,-1,3,4,5) $。
- 第 $ 3 $ 次询问是类型 $ 2 $，对应的子数组为 $ (3,-1,-1,3) $。按题目所述的方式替换后，可以使所有元素都相等，因此输出 `Yes`。

### 数据范围

- 所有输入值均为整数。
- $ 1 \le N,Q \le 3 \times 10^5 $。
- $ -1 \le A_i \le 10^6 $。
- $ A_i \neq 0 $。
- 类型 $ 1 $ 的询问满足以下约束：
  - $ 1 \le i \le N $。
  - $ -1 \le x \le 10^6 $。
  - $ x \neq 0 $。
- 类型 $ 2 $ 的询问满足以下约束：
  - $ 1 \le l \le r \le N $。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_abc484_f [ABC484F] Make them monochrome

- 作者：humingyang2（UID 1286999）
- 发布时间：2026-11-16 09:40
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/0dh66fua

## 思路简介
线段树维护区间最小值与最大值并排除 $-1$ 的影响，最后比较最大值与最小值是否相同。再根据初始化的不同分为两种思路。  
第一种思路：判断 $-1$ 时将最小值与最大值初始化为 $0$，用线段树维护最大值与最小值，更新最小值时进行特判，最后比较。  
第二种思路：判断 $-1$ 时将最小值初始化为 $10^9$，最大值设为 $0$，用线段树维护最大值与最小值，在输出时判断最大值是否为 $0$，如果为 $0$，那么区间全是 $-1$，否则正常判断。

## ACcode

:::success[思路一]
```cpp
#include<bits/stdc++.h>
#define endl "\n"
using namespace std;
struct STR {
	int lz=0,mn=0,mx=0,lh;
} a[2000005];
int b[500005];
void build(int p,int l,int r) {
	if(l==r) {
		if(b[l]!=-1) {
			a[p].mn=a[p].mx=b[l];
			a[p].lh=0;
		} else {
			a[p].mn=a[p].mx=0;
			a[p].lh=1;
		}
		return;
	}
	int mid=(l+r)/2;
	if(l<=mid) {
		build(p*2,l,mid);
	}
	if(r>mid) {
		build(p*2+1,mid+1,r);
	}
	a[p].mx=max(a[p*2].mx,a[p*2+1].mx);
	if(a[p*2].mn==0) {
		a[p].mn=a[p*2+1].mn;
	} else if(a[p*2+1].mn==0) {
		a[p].mn=a[p*2].mn;
	} else {
		a[p].mn=min(a[p*2].mn,a[p*2+1].mn);
	}
	a[p].lh=(a[p*2].lh|a[p*2+1].lh);
}
void cg(int p,int l,int r,int s,int t,int k) {
	if(s<=l&&t>=r) {
		if(k!=-1) {
			a[p].mn=a[p].mx=k;
			a[p].lh=0;
		} else {
			a[p].mn=a[p].mx=0;
			a[p].lh=1;
		}
		return;
	}
	int mid=(l+r)/2;
	if(s<=mid) {
		cg(p*2,l,mid,s,t,k);
	}
	if(t>mid) {
		cg(p*2+1,mid+1,r,s,t,k);
	}
	a[p].mx=max(a[p*2].mx,a[p*2+1].mx);
	if(a[p*2].mn==0) {
		a[p].mn=a[p*2+1].mn;
	} else if(a[p*2+1].mn==0) {
		a[p].mn=a[p*2].mn;
	} else {
		a[p].mn=min(a[p*2].mn,a[p*2+1].mn);
	}
	a[p].lh=(a[p*2].lh|a[p*2+1].lh);
}
int ask(int p,int l,int r,int s,int t) {
	if(s<=l&&t>=r) {
		return a[p].mx;
	}
	int mid=(l+r)/2,ans=0;
	if(s<=mid) {
		ans=max(ans,ask(p*2,l,mid,s,t));
	}
	if(t>mid) {
		ans=max(ans,ask(p*2+1,mid+1,r,s,t));
	}
	return ans;
}
int ask1(int p,int l,int r,int s,int t) {
	if(s<=l&&t>=r) {
		return a[p].mn;
	}
	int mid=(l+r)/2,ans=1e9;
	if(s<=mid) {
		ans=min(ans,ask1(p*2,l,mid,s,t));
	}
	if(t>mid) {
		int da=ask1(p*2+1,mid+1,r,s,t);
		if(ans==0){
			ans=da;
		}else if(da==0&&ans!=1e9){
			ans=ans;
		}else ans=min(ans,da);
	}
	return ans;
}
void solve() {
	int n,m;
	cin>>n>>m;
	for(int i=1; i<=n; i++) {
		cin>>b[i];
	}
	build(1,1,n);
	for(int j=1; j<=m; j++) {
		int op,x,y;
		cin>>op>>x>>y;
		if(op==1) {
			cg(1,1,n,x,x,y);
		} else {
			if(x>y)swap(x,y);
			cout<<((ask(1,1,n,x,y)==ask1(1,1,n,x,y))?"Yes":"No")<<endl;
		}
	}
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	solve();
	return 0;
}
```
:::

:::success[思路二]
```cpp
#include<bits/stdc++.h>
#define endl "\n"
using namespace std;
struct STR {
	int lz=0,mn=0,mx=0,lh;
} a[2000005];
int b[500005];
void build(int p,int l,int r) {
	if(l==r) {
		if(b[l]!=-1) {
			a[p].mn=a[p].mx=b[l];
		} else {
			a[p].mn=1e9;
			a[p].mx=0;
		}
		return;
	}
	int mid=(l+r)/2;
	if(l<=mid) {
		build(p*2,l,mid);
	}
	if(r>mid) {
		build(p*2+1,mid+1,r);
	}
	a[p].mx=max(a[p*2].mx,a[p*2+1].mx);
		a[p].mn=min(a[p*2].mn,a[p*2+1].mn);
}
void cg(int p,int l,int r,int s,int t,int k) {
	if(s<=l&&t>=r) {
		if(k!=-1) {
			a[p].mn=a[p].mx=k;
		} else {
			a[p].mn=1e9;
			a[p].mx=0;
		}
		return;
	}
	int mid=(l+r)/2;
	if(s<=mid) {
		cg(p*2,l,mid,s,t,k);
	}
	if(t>mid) {
		cg(p*2+1,mid+1,r,s,t,k);
	}
	a[p].mx=max(a[p*2].mx,a[p*2+1].mx);
		a[p].mn=min(a[p*2].mn,a[p*2+1].mn);
}
int ask(int p,int l,int r,int s,int t) {
	if(s<=l&&t>=r) {
		return a[p].mx;
	}
	int mid=(l+r)/2,ans=0;
	if(s<=mid) {
		ans=max(ans,ask(p*2,l,mid,s,t));
	}
	if(t>mid) {
		ans=max(ans,ask(p*2+1,mid+1,r,s,t));
	}
	return ans;
}
int ask1(int p,int l,int r,int s,int t) {
	if(s<=l&&t>=r) {
		return a[p].mn;
	}
	int mid=(l+r)/2,ans=1e9;
	if(s<=mid) {
		ans=min(ans,ask1(p*2,l,mid,s,t));
	}
	if(t>mid) {
		ans=min(ans,ask1(p*2+1,mid+1,r,s,t));
	}
	return ans;
}
void solve() {
	int n,m;
	cin>>n>>m;
	for(int i=1; i<=n; i++) {
		cin>>b[i];
	}
	build(1,1,n);
	for(int j=1; j<=m; j++) {
		int op,x,y;
		cin>>op>>x>>y;
		if(op==1) {
			cg(1,1,n,x,x,y);
		} else {
			if(x>y)swap(x,y);
			cout<<((ask(1,1,n,x,y)==ask1(1,1,n,x,y)||ask(1,1,n,x,y)==0)?"Yes":"No")<<endl;
		}
	}
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	solve();
	return 0;
}
```
:::

## 后记

:::info
思路一的细节较多，考场上没切出来，考试后发现是 $\min$ 的合并少判断了情况。
:::

---

### 题解 2：题解：AT_abc484_f 让他们颜色一样！

- 作者：tZEROちゃん（UID 219791）
- 发布时间：2026-11-15 09:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/basfleks

> 给定一个长度为 $n$ 的数列 $a$。有 $q$ 个操作：
> - `1 i x`：将 $A_i$ 修改为 $x$。
> - `2 l r`：把 $a_l, a_{l+1}, \dots, a_r$ 中的 $-1$ 替换成任意正整数，如果可以让 $a_l, a_{l+1}, \dots, a_r$ 全部相等，输出 `Yes`，否则输出 `No`。
> 
> $1\le n\le 3 \times 10^5$，$a_i\in \{-1\} \cup [1, 10^6]$。


F 题放模板题何意味？

注意到把 $-1$ 替换成任意正整数使 $a_l, a_{l+1}, \dots, a_r$ 全部相等，当且仅当 $a_l, a_{l+1}, \dots, a_r$ 这些数中除了 $-1$ 全都相等，然后就转化成了一个模板题，你只需要实现一个支持单点修改和查询区间内的数是否全部相等的数据结构就可以了。

然后一个好想的做法就是用一个线段树维护除了 $-1$ 以外区间最大值和最小值，查询的时候直接判断是否相等或者是否区间全是 $-1$ 就行了，时间复杂度 $O(n+q\log n)$。或者不怕被卡的话可以跟我赛时一样写个分块，记录一下每个块内是否有非 $-1$ 元素、是否出现了两个非 $-1$ 元素值以及唯一的非 $-1$ 元素值是多少，似乎也能跑过去，最慢的点似乎是 $500$ 多毫秒左右，时间复杂度 $O(n+q\sqrt n)$。

代码就是模板稍微改一点就行了。

:::info[Code (Segment Tree)]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(a, b, c) for (auto a = b; a <= c; ++a)
#define per(a, b, c) for (auto a = b; a >= c; --a)

#define int long long

const int N = 4e5 + 10;
const int inf = 1e18;
int a[N], mn[N << 2], mx[N << 2];
int n, m;

void pushup(int p) {
  mn[p] = min(mn[p << 1], mn[p << 1 | 1]);
  mx[p] = max(mx[p << 1], mx[p << 1 | 1]);
}

void build(int p, int l, int r) {
  if (l == r) {
    if (a[l] == -1) mn[p] = inf, mx[p] = -inf;
    else mn[p] = mx[p] = a[l];
    return;
  }
  int mid = (l + r) >> 1;
  build(p << 1, l, mid);
  build(p << 1 | 1, mid + 1, r);
  pushup(p);
}

void modify(int p, int l, int r, int pos, int x) {
  if (l == r) {
    if (x == -1) mn[p] = inf, mx[p] = -inf;
    else mn[p] = mx[p] = x;
    return;
  }
  int mid = (l + r) >> 1;
  if (pos <= mid) modify(p << 1, l, mid, pos, x);
  else modify(p << 1 | 1, mid + 1, r, pos, x);
  pushup(p);
}

pair<int, int> query(int p, int l, int r, int ql, int qr) {
  if (ql <= l && r <= qr) return {mn[p], mx[p]};
  int mid = (l + r) >> 1;
  int rmn = inf, rmx = -inf;
  if (ql <= mid) {
    auto [x, y] = query(p << 1, l, mid, ql, qr);
    rmn = min(rmn, x);
    rmx = max(rmx, y);
  }
  if (qr > mid) {
    auto [x, y] = query(p << 1 | 1, mid + 1, r, ql, qr);
    rmn = min(rmn, x);
    rmx = max(rmx, y);
  }
  return {rmn, rmx};
}

signed main() {
  cin >> n >> m;
  rep (i, 1, n) {
    cin >> a[i];
  }
  build(1, 1, n);
  while (m--) {
    int op; cin >> op;
    if (op == 1) {
      int i, x; cin >> i >> x;
      modify(1, 1, n, i, x);
    }
    else {
      int l, r; cin >> l >> r;
      auto [mnv, mxv] = query(1, 1, n, l, r);
      cout << (mnv == inf || mnv == mxv ? "Yes\n" : "No\n");
    }
  }
}
```
::::

---

### 题解 3：题解：AT_abc484_f [ABC484F] Make them monochrome

- 作者：pipilong2024（UID 1258210）
- 发布时间：2026-11-15 11:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/91jnoleu

写完化学作业突然想到今晚有 ABC，迅速打开电脑，虽然我已经是 AFOer 了。好像是说这场 F 特别水，但我确实思考时间不超过 5min。

考虑一下如果没有 $-1$ 可以怎么做，是不是只需要维护一个单点改，区间最值的线段树就好了，每次判断一个区间内的最大值和最小值是否相同。

现在加入 $-1$，容易发现一个区间是好的当且仅当去掉该区间内的所有 $-1$ 后剩下元素全部相同（若剩下元素为滚木，也认为全部相同），这就等价于维护线段树信息时忽略 $-1$ 元素，不用其值更新父节点。

然后就做完了，具体看代码。

:::info[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 5e5 + 10;
namespace SegTree {
	inline int min(const int &a, const int &b) {
		return (a < b ? a : b);
	}
	inline int max(const int &a, const int &b) {
		return (a > b ? a : b);
	}
	struct Tree {
		struct Node {
			int mi, mx;
		} tr[maxn * 4];
		int a[maxn];
		Node Union(Node x, Node y) {
			auto [mix, mxx] = x;
			auto [miy, mxy] = y;
			return {(mix == -1 ? miy : (miy == -1 ? mix : min(mix, miy))), max(mxx, mxy)};
			//显然 -1 小于所有整数，所以 mx 直接取 max 与抛弃 -1 是等价的。
		}
		void build(int x, int l, int r) {
			if (l == r) {
				tr[x].mi = tr[x].mx = a[l];
				return;
			}
			int mid = (l + r) >> 1;
			build(x * 2, l, mid);
			build(x * 2 + 1, mid + 1, r);
			tr[x] = Union(tr[x * 2], tr[x * 2 + 1]);
		}
		Node query(int x, int l, int r, int ql, int qr) {
			if (l > qr || ql > r) return {-1, -2};
			if (l >= ql && r <= qr) return tr[x];
			int mid = (l + r) >> 1;
			return Union(query(x * 2, l, mid, ql, qr), query(x * 2 + 1, mid + 1, r, ql, qr));
		}
		void modify(int x, int l, int r, int q, int k) {
			if (l == r && r == q) {
				tr[x].mi = tr[x].mx = k;
				return;
			}
			if (q < l || q > r) return;
			int mid = (l + r) >> 1;
			modify(x * 2, l, mid, q, k);
			modify(x * 2 + 1, mid + 1, r, q, k);
			tr[x] = Union(tr[x * 2], tr[x * 2 + 1]);
		}
	};
}
using namespace SegTree;
const string ans[] = {"No\n", "Yes\n"};
Tree T;
int n, q;
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> q;
	for (int i = 1; i <= n; i++) cin >> T.a[i];
	T.build(1, 1, n);
	for (int i = 1, opt, l, r, d, k; i <= q; i++) {
		cin >> opt;
		if (opt == 1) {
			cin >> d >> k;
			T.modify(1, 1, n, d, k);
		} else {
			cin >> l >> r;
			auto [mi, mx] = T.query(1, 1, n, l, r);
			cout << ans[mi == mx];
		}
	}
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc484_f [ABC484F] Make them monochrome

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-11-16 08:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ux3jyfx3

# 题意
给定一个数列，其中只有正整数和 $-1$，有两种操作：
1. 单点修改为正整数或 $-1$。
2. 给定区间，判断**如果**能将该区间中所有 $-1$ 替换为任意正整数，能否让区间所有数相等。

# 做法
操作二查询的东西用人话翻译就是忽略所有 $-1$ 后剩下的数都相等（或全是 $-1$，没有剩下的数）。

直接判断是否所有数相等不好做。发现一堆数都相等当且仅当它们的最大值等于最小值，可以直接用线段树维护。

具体地，线段树维护以 $-1$ 为单位元的最大值和最小值，即如果有一个操作数为 $-1$ 就返回另一个，否则才求最值，这样就能把 $-1$ 忽略掉。全是 $-1$ 的情况无需特殊判断，因为此时两者均为 $-1$。

然后直接判断最大值和最小值是否相等就行了，时间复杂度 $O(n+q\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=300005;
int n,q,a[N];
struct node{
	int l,r,mx,mn;
}tree[N<<2];
inline void pushup(int x){ // 上传，维护以 -1 为单位元的最值
	if(!~tree[x<<1].mx)tree[x].mx=tree[x<<1|1].mx; // 左边为 -1 就返回右边
	else if(!~tree[x<<1|1].mx)tree[x].mx=tree[x<<1].mx; // 右边为 -1 就返回左边
	else tree[x].mx=max(tree[x<<1|1].mx,tree[x<<1].mx); // 左右都不为 -1，返回左右最大值
	if(!~tree[x<<1].mn)tree[x].mn=tree[x<<1|1].mn; // 同理
	else if(!~tree[x<<1|1].mn)tree[x].mn=tree[x<<1].mn;
	else tree[x].mn=min(tree[x<<1|1].mn,tree[x<<1].mn);
}
void build(int x,int l,int r){ // 建树
	tree[x].l=l;
	tree[x].r=r;
	if(l==r){
		tree[x].mx=tree[x].mn=a[l];
		return;
	}
	int mid=l+r>>1;
	build(x<<1,l,mid);
	build(x<<1|1,mid+1,r);
	pushup(x);
}
void add(int x,int p,int v){ // 单点修改
	int L=tree[x].l,R=tree[x].r;
	if(L==R){
		tree[x].mx=tree[x].mn=v;
		return;
	}
	int mid=L+R>>1;
	if(p<=mid)add(x<<1,p,v);
	else add(x<<1|1,p,v);
	pushup(x);
}
int qmax(int x,int l,int r){ // 区间求以 -1 为单位元的最大值
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return -1;
	if(l<=L&&R<=r)return tree[x].mx;
	int ql=qmax(x<<1,l,r),qr=qmax(x<<1|1,l,r);
	int res=0;
	if(!~ql)res=qr;
	else if(!~qr)res=ql;
	else res=max(ql,qr);
	return res;
}
int qmin(int x,int l,int r){ // 区间求以 -1 为单位元的最小值
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return -1;
	if(l<=L&&R<=r)return tree[x].mn;
	int ql=qmin(x<<1,l,r),qr=qmin(x<<1|1,l,r);
	int res=0;
	if(!~ql)res=qr;
	else if(!~qr)res=ql;
	else res=min(ql,qr);
	return res;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++)cin>>a[i];
	build(1,1,n);
	while(q--){
		int o,x,y;
		cin>>o>>x>>y;
		if(o&1){
			add(1,x,y); // 单点修改
		}else{
			cout<<"No\0Yes"+(qmax(1,x,y)==qmin(1,x,y))*3<<'\n'; // 判断以 -1 为单位元的最大值和最小值是否相等
		}
	}
	return 0;
}
```

---

### 题解 5：题解AT_abc484_f【[ABC484F] Make them monochrome】

- 作者：clo201111（UID 1123752）
- 发布时间：2026-11-15 09:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9wzjx4pw

史无前例最水也是最板的 F 题！

### 思路
线段树。

非常容易想到，一个区间符合条件，当且仅当除 $-1$ 外区间内所有数均相等，当然这可以拆分为两种情况：若全为 $-1$ 则符合条件，否则除 $-1$ 外区间内所有数均相等，而后者等价于区间内除 $-1$ 外的最大值等于最小值。因此我们直接用线段树维护区间最大值和最小值，对于 $-1$ 将它对于最大值来说看作 $0$，对于最小值来说看作 $\operatorname{INF}$，然后判定是否符合条件即区间最大值等于 $0$ 或区间最大值等于最小值。

于是就做完了，就是这么地简单，ABC 已经连续好几次出大量的板子题，这次通过 F 题的甚至有 1k+ 人！真的无语。/fn

### 代码
```cpp
#include<iostream>
#include<stdlib.h>
#include<algorithm>
#include<string.h>
#include<numeric>
#include<vector>
#include<set>
#include<queue>
using namespace std;
struct node {
  int max,min;
};
int n,q,opt,x,v,l,r;
int a[400005];
node tr[2000005];
node merge(node a,node b) {
  return (node){max(a.max,b.max),min(a.min,b.min)};
}
void build(int p,int l,int r) {
  if(l==r) {
    if(a[l]==-1)
      tr[p]=(node){0,0x3F3F3F3F};
    else
      tr[p]=(node){a[l],a[l]};
    return;
  }
  int mid=(l+r)>>1;
  build(p*2,l,mid);
  build(p*2|1,mid+1,r);
  tr[p]=merge(tr[p*2],tr[p*2|1]);
}
void change(int p,int l,int r,int x) {
  if(l==r) {
    if(a[l]==-1)
      tr[p]=(node){0,0x3F3F3F3F};
    else
      tr[p]=(node){a[l],a[l]};
    return;
  }
  int mid=(l+r)>>1;
  if(x<=mid)
    change(p*2,l,mid,x);
  else
    change(p*2|1,mid+1,r,x);
  tr[p]=merge(tr[p*2],tr[p*2|1]);
}
node ask(int p,int l,int r,int x,int y) {
  if(x<=l && r<=y)
    return tr[p];
  int mid=(l+r)>>1;
  if(x<=mid && y>mid)
    return merge(ask(p*2,l,mid,x,y),ask(p*2|1,mid+1,r,x,y));
  else
  if(x<=mid)
    return ask(p*2,l,mid,x,y);
  else
    return ask(p*2|1,mid+1,r,x,y);
}
int main() {
  ios::sync_with_stdio(0);
  cout.tie(0);
  cin>>n>>q;
  for(int i=1;i<=n;i++)
    cin>>a[i];
  build(1,1,n);
  while(q--) {
    cin>>opt;
    if(opt==1) {
      cin>>x>>v;
      a[x]=v;
      change(1,1,n,x);
	}
	else {
	  cin>>l>>r;
	  node res=ask(1,1,n,l,r);
	  cout<<string(res.max==0 or res.max==res.min?"Yes":"No")<<'\n';
	}
  }
}

```

---

### 题解 6：题解：AT_abc484_f [ABC484F] Make them monochrome

- 作者：user_s（UID 2156325）
- 发布时间：2026-11-16 07:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b2tpi12y

我们可以用一个线段树维护。

对于单点更新，直接模拟即可，但是区间查询呢？

对一个区间，两种情况答案都是 `Yes`。都是 $-1$ 的，$-1$ 和某非负整数混杂的。设全是 $-1$ 状态为 $-1$，和非负整数混杂的，为该非负整数对应的状态。否则是 $-2$。

如果已知两个区间的状态，怎么合并？

- 如果有 $-2$ 直接返回 $-2$。
- 如果都是 $-1$ 返回 $-1$。
- 如果一个 $-1$ 一个非负，返回非负数。
- 两个相同的非负数，返回该非负数。
- 两个不同的非负数，返回 $-2$。

答案判一下是不是等于 $-2$ 就行了。

复杂度 $O(q \log n)$。

```cpp
#include <iostream>
#include <vector>
#include <atcoder/segtree>
using namespace atcoder;
using namespace std;
int e() {
    return -1;
}
int op(int a, int b) {
    if (a == -1 && b == -1) return -1;
    else if (a == -1) return b;
    else if (b == -1) return a;
    else if (a == b) return a;
    else return -2;
}
int main() {
    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    segtree<int, op, e> sg(a);
    while (q--) {
        int op;
        cin >> op;
        if (op == 1) {
            int p, x;
            cin >> p >> x;
            --p;
            sg.set(p, x);
        } else {
            int l, r;
            cin >> l >> r;
            --l;
            if (sg.prod(l, r) != -2) cout << "Yes";
            else cout << "No";
            cout << endl;
        }
    }
}
```

---

### 题解 7：题解：AT_abc484_f [ABC484F] Make them monochrome

- 作者：xujiachang（UID 797694）
- 发布时间：2026-11-16 08:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/16f8mklp

[原题传送门](https://atcoder.jp/contests/abc484/tasks/abc484_f)

## Solution

好久没见到这么可爱的 F 题了。

区间操作，一眼线段树，每个区间维护这个区间是否合法以及对应的数字，几乎就是板子了，时间复杂度 $O(n\log n)$。细节看代码吧。

## ACcode

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define ls(p) p<<1
#define rs(p) p<<1|1
int n,q;
int a[300005];
struct xds
{
    int num; //变成什么数字
    bool f; //是否合法
}xxkan[300005<<2];
void pushup(int p)
{
    if(xxkan[ls(p)].f&&xxkan[rs(p)].f)//只有两边都合法才能上传
    {
        if(xxkan[ls(p)].num==-1) xxkan[p]=xxkan[rs(p)];
        else if(xxkan[rs(p)].num==-1) xxkan[p]=xxkan[ls(p)];
        else if(xxkan[ls(p)].num==xxkan[rs(p)].num) xxkan[p]=xxkan[ls(p)];
        else xxkan[p]={0,0};
    }
    else xxkan[p]={0,0};
}
void build(int p,int l,int r)
{
    if(l==r)
    {
        xxkan[p].num=a[l];
        xxkan[p].f=1;
        return ;
    }
    int mid=(l+r)>>1;
    build(ls(p),l,mid);
    build(rs(p),mid+1,r);
    pushup(p);
}
void ud(int p,int nl,int nr,int wei,int k)
{
    if(nl==nr)
    {
        xxkan[p].num=k;
        return ;
    }
    int mid=(nl+nr)>>1;
    if(wei<=mid) ud(ls(p),nl,mid,wei,k);
    if(wei>mid) ud(rs(p),mid+1,nr,wei,k);
    pushup(p);
}
xds query(int p,int nl,int nr,int l,int r)
{
    if(l<=nl&&nr<=r)
    {
        return xxkan[p];
    }
    int mid=(nl+nr)>>1;
    if(r<=mid) return query(ls(p),nl,mid,l,r);
    if(l>mid) return query(rs(p),mid+1,nr,l,r);
    xds xx1=query(ls(p),nl,mid,l,r),xx2=query(rs(p),mid+1,nr,l,r);
    xds re={0,0};
    if(xx1.f&&xx2.f)
    {
        if(xx1.num==xx2.num||xx1.num==-1||xx2.num==-1)
        {
            re=(xx1.num!=-1?xx1:xx2);
        }
    }
    return re;
}
signed main()
{
    cin>>n>>q;
    for(int i=1;i<=n;i++) cin>>a[i];
    build(1,1,n);
    while(q--)
    {
        int op,l,r;
        cin>>op>>l>>r;
        if(op==1)
        {
            ud(1,1,n,l,r);
        }
        else 
        {
            xds re=query(1,1,n,l,r);
            if(re.f) cout<<"Yes\n";
            else cout<<"No\n";
        }
    }
    return 0;
}
```

---

