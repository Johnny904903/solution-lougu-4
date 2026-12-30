# AT_abc428_f [ABC428F] Pyramid Alignment

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc428_f

## 题目描述

在数轴上有 $N$ 个区间，编号从 $1$ 到 $N$。

第 $i$ 个区间的左端点坐标为 $0$，右端点坐标为 $W_i$。其中 $W_1 < W_2 < \dots < W_N$。

你需要依次处理 $Q$ 个操作，每个操作为以下三种类型之一：

- 类型 $1$（`1 v`）：令 $l$ 为当前第 $v$ 个区间的**左端点**的坐标。将编号不超过 $v$ 的每个区间整体平移，使其**左端点**都在坐标 $l$。
- 类型 $2$（`2 v`）：令 $r$ 为当前第 $v$ 个区间的**右端点**的坐标。将编号不超过 $v$ 的每个区间整体平移，使其**右端点**都在坐标 $r$。
- 类型 $3$（`3 x`）：输出当前包含坐标 $x+\frac{1}{2}$ 的区间数量。

## 输入格式

输入由标准输入给出，格式如下：

> $N$  $W_1$  $\dots$  $W_N$  $Q$
> $\textrm{query}_1$
> $\textrm{query}_2$
> $\vdots$
> $\textrm{query}_Q$

其中，第 $j$ 个操作 $\textrm{query}_j$ 的格式如下：

> $1$  $v$

> $2$  $v$

> $3$  $x$

## 输出格式

设类型 $3$ 的操作有 $q$ 个，对于每一次类型 $3$ 的操作，输出一行答案。第 $j$ 行（$1 \leq j \leq q$）输出第 $j$ 个类型 $3$ 操作的答案。

## 样例

### 样例输入 #1

```text
4
2 4 6 10
5
2 3
1 2
3 2
2 4
3 1
```

### 样例输出 #1

```text
4
1
```

## 提示

### 样例解释 1

初始时，区间依次为 $[0,2], [0,4], [0,6], [0,10]$。

- 第 $1$ 次操作前，第 $3$ 个区间的**右端点**坐标为 $6$。操作后区间的状态依次为 $[4,6], [2,6], [0,6], [0,10]$。
- 第 $2$ 次操作前，第 $2$ 个区间的**左端点**坐标为 $2$。操作后区间的状态依次为 $[2,4], [2,6], [0,6], [0,10]$。
- 第 $3$ 次操作时，包含坐标 $2+\frac{1}{2}$ 的区间为第 $1,2,3,4$ 个，共 $4$ 个区间，应输出 $4$。
- 第 $4$ 次操作前，第 $4$ 个区间的**右端点**坐标为 $10$。操作后区间的状态依次为 $[8,10], [6,10], [4,10], [0,10]$。
- 第 $5$ 次操作时，包含坐标 $1+\frac{1}{2}$ 的区间只有第 $4$ 个区间，共 $1$ 个区间，应输出 $1$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq W_i \leq 10^9$（$1 \leq i \leq N$）
- $W_1 < W_2 < \dots < W_N$
- 类型 $1$、$2$ 操作给定的 $v$ 满足 $1 \leq v \leq N$。
- 类型 $3$ 操作给定的 $x$ 满足 $0 \leq x \leq 10^9$。
- 至少有一次类型 $3$ 的操作。
- 所有输入数据均为整数。

由 ChatGPT 5 翻译

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：nansn（UID 1047077）
- 发布时间：2025-10-19 16:59
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/brxunync

首先有一个观察：每个区间 $i$ 都是在区间 $i + 1$ 之内移动，且满足左端点与 $i + 1$ 重合或右端点与 $i + 1$ 重合。

那么对于区间 $i$ 如果一个位置 $x$ 被 $i$ 包含，那么一定被 $i + 1$ 包含。

所以查询 $3$ 一定是形如 $[i, n]$ 的后缀区间包含 $x$，这是可以二分的。

现在考虑怎么高效算出一个点的位置。

看操作 $1$ 和 $2$，给定 $v$，把编号 $\le v$ 的区间平移使区间左 $/$ 右端点与 $v$ 的左 $/$ 右端点重合。

这就相当于把 $[1, i]$ 的 $l/r$ 区间赋值，又发现只要有 $l/r$ 之一就可以获得区间的具体位置。

所以开两个用于区间赋值，单点查询的线段树即可。

实现时可以通过在修改完 $l$ 时，将 $r$ 区间赋值成 $-1$ 来确定后续查询时是根据区间的左端点还是右端点来获取位置。
修改 $r$ 同理。
```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair<int, int>
#define fi first
#define se second
using namespace std;
const int maxn = 2e5 + 50, inf = 1e9 + 5;

int n, q, w[maxn], op, x, now;

struct Segtree{
    #define ls (id << 1)
    #define rs (id << 1 | 1)
    struct node{ int l, r, val, tag; } tr[maxn << 2];
    void down(int id, int val){ tr[id].tag = tr[id].val = val; }
    void pushdown(int id){
        if(tr[id].tag == inf) return ;
        down(ls, tr[id].tag), down(rs, tr[id].tag), tr[id].tag = inf;
    }
    void build(int id, int l, int r){
        tr[id] = {l, r, w[l], inf};
        if(l == r) return ;
        int mid = (l + r) >> 1;
        build(ls, l, mid), build(rs, mid + 1, r);
    }
    void update(int id, int l, int r, int val){
        if(l <= tr[id].l && tr[id].r <= r) return down(id, val), void();
        int mid = (tr[id].l + tr[id].r) >> 1;
        pushdown(id);
        if(l <= mid) update(ls, l, r, val);
        if(r > mid) update(rs, l, r, val);
    }
    int query(int id, int pos){
        if(tr[id].l == tr[id].r) return tr[id].val;
        int mid = (tr[id].l + tr[id].r) >> 1;
        pushdown(id);
        return pos <= mid ? query(ls, pos) : query(rs, pos);
    }
} TL, TR;

pii getp(int i){
    int l = TL.query(1, i), r = TR.query(1, i);
    if(l == -1) return pii{r - w[i], r};
    return pii{l, l + w[i]};
}

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n;
    for(int i = 1; i <= n; i++) cin >> w[i];
    TL.build(1, 1, n), TL.update(1, 1, n, 0), TR.build(1, 1, n);
    cin >> q;
    for(int i = 1, mxr = 1; i <= q; i++){
        cin >> op >> x;
        if(op == 1){
            pii pos = getp(x);
            TL.update(1, 1, x, pos.fi), TR.update(1, 1, x, -1);
        }else if(op == 2){
            pii pos = getp(x);
            TL.update(1, 1, x, -1), TR.update(1, 1, x, pos.se);
        }else{
            int l = 1, r = n, res = 0;
            while(l <= r){
                int mid = (l + r) >> 1;
                pii pos = getp(mid);
                if(pos.fi <= x && x < pos.se) r = mid - 1;
                else res = mid, l = mid + 1;
            }
            cout << n - res << '\n';
        }
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：2022tysc0776（UID 790748）
- 发布时间：2025-10-20 09:01
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/y9gbh9h5

感谢[大佬](https://www.luogu.com.cn/user/733154)提供的思路。

## 大致题意

给你 $n$ 条初始位于，第 $i$ 条线段初始位于 $[0,w_i]$，每条线段**长度**固定。（$w$ 序列单调递增）。

有三种操作：

 1.将所有**编号**比 $i$ 小的线段的左端点与第 $i$ 条线段的左端点对齐。

 2.将所有**编号**比 $i$ 小的线段的右端点与第 $i$ 条线段的右端点对齐。

 3.查询包含 $x+\frac{1}{2}$ 的线段个数。

## 做法

容易发现在任何时候线段一定包含所有编号比它小的线段。

证明很简单，感性理解一下：初始时所有线段都包含编号比它小的线段，而两种修改操作又不会使一条线段超出任何一条比它大的线段的范围。画个图就能很快理解了。

那说明什么呢，任何时候能贡献答案的线段一定是一段后缀（因为比他大的线段一定包含它，所以当一条线段满足要求时，编号比它大的线段一定也满足要求）。

所以对于每个询问，可以直接二分第一个包含 $x+\frac{1}{2}$ 的线段 $i$，那么答案就是 $n-i+1$。

然后发现只会单点查询，所以我们可以直接对线段树叶子维护线段右端点（因为长度固定，所以也可以同样求出左端点），其他节点维护 $tag$ 即可。

时间复杂度 $O(n \log^2 n)$。

[记录](https://atcoder.jp/contests/abc428/submissions/70304829)。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define lson x<<1
#define rson x<<1|1
const int N=200010;
int n,w[N],Q;
struct Node{
	int r,tag0,tag1;
}tr[N<<2];
void build(int x,int l,int r){
	if(l==r){
		tr[x].r=w[l];
		return;
	}
	int mid=(l+r)>>1;
	build(lson,l,mid);
	build(rson,mid+1,r);
}
void settag(int x,int l,int r,int tag0,int tag1){
	if(l==r){
		if(tag0==2) tr[x].r=tag1;
		else tr[x].r=tag1+w[l];
	}
	else tr[x].tag0=tag0,tr[x].tag1=tag1;
} 

void pushdown(int x,int l,int r,int mid){
	if(!tr[x].tag0) return;
	settag(x<<1,l,mid,tr[x].tag0,tr[x].tag1);
	settag(x<<1|1,mid+1,r,tr[x].tag0,tr[x].tag1);
	tr[x].tag0=0;
}
void upd(int x,int l,int r,int cl,int cr,int opr,int d){
	if(cl<=l&&r<=cr){
		if(l==r){
			if(opr==2) tr[x].r=d;
			else tr[x].r=d+w[l];
		}else tr[x].tag0=opr,tr[x].tag1=d;
		return;
	}
	int mid=(l+r)>>1;
	pushdown(x,l,r,mid);
	if(mid>=cl) upd(lson,l,mid,cl,cr,opr,d);
	if(mid<cr) upd(rson,mid+1,r,cl,cr,opr,d);
}
int qry(int x,int l,int r,int d){
	if(l==r) return tr[x].r;
	int mid=(l+r)>>1;
	pushdown(x,l,r,mid);
	if(mid>=d) return qry(lson,l,mid,d);
	else return qry(rson,mid+1,r,d);
}
int main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>w[i];
	build(1,1,n);
	cin>>Q;
	while(Q--){
		int op,x;
		cin>>op>>x;
		if(op==1){
			upd(1,1,n,1,x,1,qry(1,1,n,x)-w[x]);
		}else if(op==2){
			upd(1,1,n,1,x,2,qry(1,1,n,x));
		}else{
			int l=0,r=n+1;
			while(l+1!=r){
				int mid=(l+r)>>1,qm=qry(1,1,n,mid);
//				cout<<mid<<' '<<qm-w[mid]<<' '<<qm<<'\n';
				if(qm>x&&qm-w[mid]<=x) r=mid;
				else l=mid;
			}
			cout<<n-r+1<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：Debug618（UID 558147）
- 发布时间：2025-10-21 23:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cv18meow

**注：题面中的大写变量名在本文中皆为小写。**

## 思路

暴力的时间复杂度是 $O(nq)$ 的，显然过不了。

~~注意到~~每次把一些区间对齐之后，这些区间的某个端点是相同的。又由于每个区间的长度是固定的，所以只要知道了区间的左端点或右端点的位置，这条区间的另一个端点就确定了。于是可以把一些端点相同的区间压成一个块，用一个三元组 $(r,f,x)$ 表示，即从编号到 $r$ 为止的区间按 $f$ 进行对齐，对齐的端点位于 $x$。钦定当 $f=0$ 时表示左对齐，当 $f=1$ 时表示右对齐（当然你在实现也可以反过来，或者用其他压缩方式）。

~~这个时候可能有人要问了~~，这里只说了“编号到 $r$ 为止”，可是从哪里开始呢？

~~问得好~~。实际上，除非总共只有一个区间，每个区间必定和至少一个其他区间对齐，所以每个块代表的区间的起始编号是上一个块代表的区间的截止编号。

举个例子，对于以下区间：

```cpp
编号
1		---
2		-----
3		-------
4	-----------
5	-------------
	0 1 2 3 4 5 6
```

可以这么压缩：

```cpp
3 0 2 // 表示编号 1~3 的区间在坐标 2 处左对齐
4 1 5 // 表示编号 3~4 的区间在坐标 5 处右对齐
5 0 0 // 表示编号 4~5 的区间在坐标 0 处左对齐
```

当然你要是乐意，也可以把左边界也压进去，不过没有必要，~~毕竟可以省一点空间~~

接下来可以考虑操作 $1$ 和 $2$ 怎么实现。

首先，我们要把编号 $1$ 到 $v$ 的区间重新设置端点，于是先把所有右边界小于等于 $v$ 的块全部取出来，然后再把表示 $1$ 到 $v$ 的区间的块放进去。具体来说，假设表示这个块的三元组是 $(r,f,x)$，显然 $r = v$，$f$ 取决于操作是 $1$ 还是 $2$，而 $x$ 算起来就有点麻烦了。假设 $v$ 这个区间操作前的对齐情况是 $f'$、对齐点为 $x'$，那么如果 $f = f'$，对齐点不变。否则，如果 $f' = 0$，即操作前区间 $v$ 是左对齐的，那么操作后就应该右对齐，对齐点 $x$ 应为 $x' + w_v$；如果 $f' = 1$，即操作前区间 $v$ 是右对齐的，那么操作后应该左对齐，对齐点 $x$ 应为 $x' - w_v$。感觉有点绕的话可以自己画图辅助理解一下。（别问我为什么不画，~~绝对不是因为我懒~~）

最后是询问。

询问可以暴力实现，但是这样最坏复杂度仍然是 $O(nq)$。~~诶等等题目标签里怎么有一个二分~~

经过思考发现，这些区间不管怎么对齐永远是嵌套关系，编号小的套在编号大的里面。于是，一个点如果被编号小的包含，那么编号大的也会包括这个点。所以，我们能够找到一个 $i$，使得区间 $1$ 到 $i - 1$ 不包含这个点，而区间 $i$ 到 $n$ 包含这个点。这说明询问是满足单调性的，可以二分。

首先，我们通过二分求出可以包含这个点且边界最靠前的块（即让最终找到的块表示的区间中最大的编号尽量小），然后在这个块内继续二分，找出编号最小的能够包含这个点的区间，则这个比区间编号大的所有区间都可以包含这个点，于是询问就解决了。

最后的问题，复杂度能否保证？

首先，每次对齐区间的操作实际上最多只会增加 $1$ 个块，所以最多只会有 $q$ 个块，询问复杂度可以看做是 $\log n$ 级别的，于是总复杂度 $q \log n$，能过。

注意在区间对齐时是从前往后删块的，所以可以倒过来存，相当于一个栈。

代码细节有点多，条起来有亿点点费脑子，实在不会实现可以过来看看。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int n, q, op, x; 
	cin >> n; 
	vector<int> a(n + 5); 
	for (int i = 1; i <= n; i++) cin >> a[i]; 
	cin >> q; 
	vector<tuple<int, bool, int>> segs{{n, false, 0}}; // 最开始所有区间都是左对齐到坐标 0 的
	while (q--) {
		cin >> op >> x; 
		if (op == 3) {
			int l = 0, r = segs.size() - 1; // 二分找最靠前的包含 x 的块
			while (l < r) {
				int mid = l + r + 1 >> 1; 
				auto [d, f, p] = segs[mid]; // 吐槽一下，这玩意只能 C++17 用，C++ 14 得写成后面 tie 函数的形式，十分麻烦，所以 CCF 什么时候能改用 C++17
				int q = p + ((!f << 1) - 1) * a[d]; // 求出这个块的另一个端点
				// (!f << 1) - 1 等价于 !f ? 1 : -1
				if (p > q) swap(p, q); // 让 p 为左端点，q 为右端点
				if (p <= x && x < q) l = mid; // 因为询问的是 x + 0.5，所以左边是 <= 右边是 <（相当于把区间当成左闭右开的，问是不是包含 x）
				else r = mid - 1; 
			}
			bool f; int d; 
			tie(r, f, d) = segs[l]; 
			l = l < segs.size() - 1 ? get<0>(segs[l + 1]) : 1; // 时刻注意存储是倒过来的（这个地方没有按倒过来的写让我条了半天） 
			// 如果得到的是最前面的块，左端点就为 1
			r++; // 注意这里千万要 ++，因为有可能 x 会比最长的区间长度还大，即不被任何区间覆盖（这个地方没 ++ 导致又条了半天）
			while (l < r) { // 继续二分
				int mid = l + r >> 1, p = d, q = d + ((!f << 1) - 1) * a[mid]; // 获取区间左右端点
				if (p > q) swap(p, q); 
				if (p <= x && x < q) r = mid; 
				else l = mid + 1; 
			}
			cout << n - l + 1 << '\n'; 
		} else {
			bool flag = op == 2; 
			while (!segs.empty() && get<0>(segs.back()) < x) segs.pop_back(); // 如果当前块边界比 x 小就一直弹出
			auto [r, f, p] = segs.back(); 
			if (x == r) segs.pop_back(); // 如果边界和 x 一样也弹出
			segs.emplace_back(x, flag, f != flag ? p + ((flag << 1) - 1) * a[x] : p); // 把表示 1~x 区间的块放进去
		}
	}
	return 0; 
}

```

*完结撒花！*

---

### 题解 4：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：light_searcher（UID 724648）
- 发布时间：2025-10-19 09:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4367lyms

注意到一个性质：无论怎么操作，区间 $i$ 一定包含区间 $i-1$，读者不难自证。也就是说每次查询的答案都是一段后缀区间。

所以可以用线段树维护每个区间其中的一个端点，可以看作是区间推平操作，查询的时候二分找到第一个能包含这个点的区间即可，则排在它后面的所有区间都能覆盖这个点。

这样每次操作 $1,2$ 复杂度都是 $\mathcal O(\log n)$ 的，每次操作 $3$ 复杂度是 $\mathcal O(\log^2 n)$ 的，可以通过。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int n,q,a[N],tag[2][4*N];
void push_down(int x){
	if(~tag[0][x]){
		tag[1][2*x]=tag[1][2*x+1]=-1;
		tag[0][2*x]=tag[0][2*x+1]=tag[0][x];
		tag[0][x]=-1;
	}
	if(~tag[1][x]){
		tag[0][2*x]=tag[0][2*x+1]=-1;
		tag[1][2*x]=tag[1][2*x+1]=tag[1][x];
		tag[1][x]=-1;
	}
}
void modify(int x,int l,int r,int L,int R,int v,int t){
	if(l>=L&&r<=R){
		tag[t][x]=v;
		tag[!t][x]=-1;
		return;
	}
	push_down(x);
	int mid=(l+r)/2;
	if(L<=mid) modify(2*x,l,mid,L,R,v,t);
	if(R>mid) modify(2*x+1,mid+1,r,L,R,v,t);
}
pair<int,int>query(int x,int l,int r,int h){
	if(l==r){
		if(~tag[0][x]) return make_pair(tag[0][x],0);
		return make_pair(tag[1][x],1);
	}
	push_down(x);
	int mid=(l+r)/2;
	if(h<=mid) return query(2*x,l,mid,h);
	return query(2*x+1,mid+1,r,h);
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	memset(tag,-1,sizeof(tag));
	modify(1,1,n,1,n,0,0);
	cin>>q;
	for(int opt,x;q;q--){
		cin>>opt>>x;
		if(opt==1){
			pair<int,int>A=query(1,1,n,x);
			int l;
			if(!A.second) l=A.first;
			else l=A.first-a[x];
			modify(1,1,n,1,x,l,0);
		}
		else if(opt==2){
			pair<int,int>A=query(1,1,n,x);
			int r;
			if(A.second) r=A.first;
			else r=A.first+a[x];
			modify(1,1,n,1,x,r,1);
		}
		else{
			int l=1,r=n,mid=0,ans=n+1;
			while(l<=r){
				mid=(l+r)/2;
				pair<int,int>A=query(1,1,n,mid);
				int L,R;
				if(!A.second) L=A.first,R=A.first+a[mid];
				else R=A.first,L=A.first-a[mid];
				if(L<=x&&R>x){
					ans=mid;
					r=mid-1;
				}
				else l=mid+1;
			}
			cout<<n-ans+1<<'\n';
		}
	}
	return 0;
}

---

### 题解 5：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：liukangyi（UID 875889）
- 发布时间：2025-10-21 16:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wwl4brfo

挺综合的一道好题

---
题意不啰嗦了，重点讲一下思路

这种类似于区间赋值的操作，自然地让人想到线段树，但其实还有另外一种维护方式：我们可以建立一个操作列表，设 $(L,R,0/1,p)$ 表示 $L$ 到 $R$ 的区间左端点/右端点被群体赋值为了 $p$。

接下来，我们脑海中要对这个操作列表有一个大致的刻画，我们发现如果默认操作列表中初始有一个 $(1,n,0,0)$，那么每次加入操作后操作列表中所有操作区间是覆盖 $[1,n]$ 的，这是个很重要的性质。

然后再考虑维护，对于动态的操作列表，不妨用 vector 来维护。接着思考一下：每次加入操作需要干些什么？

①：加入操作后会完全覆盖之前的一些操作。

②：之前的一个操作可能被切成了两半，后一半是不会变化的，而前一半被覆盖住。

③：正是要依靠②中被切成两半的区间，才能得出当前加入区间的左端点/右端点。

④：加入当前操作。

这几步还是比较直接的，仔细思考一下其实细节也不是很难。

但是时间复杂度有保证吗？有的有的，我们注意到每次会删除很多操作，而最多却只加入一个，所以均摊一下是没问题的，而且我们使用 vector 可以将靠前的区间放在尾部，这样每次取尾部的就行了。

---
解决了加入操作的问题后，询问又该怎么处理呢？

可以注意到，编号相邻的区间永远都是包含关系，具体地：对于所有 $1 \le i <n$，都有 $i+1$ 号区间包含 $i$ 号区间。这用归纳法很容易证明（但需要观察力，在考场上建议手玩样例辅助观察）。所以说一定存在 $k$ （$0 \le k \le n$） 使 $1$ 到 $k$ 号区间不包含 $x+\frac{1}{2}$，其余的区间包含。即这具有单调性。故考虑二分，但是得先对操作列表进行二分，再在一个操作区间中二分。

---

### 题解 6：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：Kenopsia（UID 945788）
- 发布时间：2025-10-20 22:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5hl0lj7p

## Problem 
[https://www.luogu.com.cn/problem/AT_abc428_f](https://www.luogu.com.cn/problem/AT_abc428_f)
## Analysis
通过观察，我们得出了这个重要性质：

所有区间可以被划分为若干连续段，**每个连续段的特征为一个段点相同，编号连续，区间一层一层包含**（当然这个可以推广到所有区间关系）。
 
那么我们用 $(l,r,t,x)$ 描述这一个连续段，它表示的意义是编号在 $[l,r]$ 的左 $(t=0)$/右 $(t=1)$ 端点在 $x$ 处。
 
接下来分析操作。

第一第二个操作相似，只讨论操作一：找到包含 $v$ 的连续段 $k$，把 $k$ 以下的连续段都删去，并把 $v$ 分离出来，单独构建一个 $(1,v,0,l_v)$ 的连续段插入连续段集合中。

询问操作：询问内容等价于问有多少个区间包含 $[x,x+1]$。由于上面分析得出小区间必定被大区间包含，所以只需要求出最小的包含 $[x,x+1]$ 的区间 $m$，则答案为 $n-m+1$。\
由于区间包含具有**长度单调性**，我们可以二分找到最小的连续段包含 $[x,x+1]$，再在连续段中二分找到哪个区间。

进行一下连续段的复杂度分析，所有连续段只会被最多删除 $q$ 次，插入 $q$ 次，均摊是 $O(q)$ 的。
## AC Code
时间复杂度：$O(n\log n)$
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=2e5+10;
int n,q;
int w[N];
struct Node{
	int l,r,t,x;
};
vector<Node> s;//倒叙存储连续段，方便删除插入
void calc(int &lx,int &rx,int k,int x){//计算第k个连续中编号为x的区间左右端点
    if(s[k].t==0) lx=s[k].x,rx=lx+w[x];
    else rx=s[k].x,lx=rx-w[x];
}
int find1(int x){//找到x所在连续段
	int l=0,r=(int)s.size()-1;
	while(l<r){
		int mid=l+r+1>>1;
		if(s[mid].r>=x) l=mid;
		else r=mid-1; 
	}
	return l;
}
int find2(int x){//查询[x,x+1]恰好被哪个连续段包含
	int l=0,r=(int)s.size()-1;
	while(l<r){
		int mid=l+r+1>>1;
		int lx,rx;
        calc(lx,rx,mid,s[mid].r);
		if(lx<=x&&x+1<=rx) l=mid;
		else r=mid-1;
	}
	return l;
}
int find3(int k,int x){//看一下在第k个连续段中哪个区间恰好包含[x,x+1]
	int l=s[k].l,r=s[k].r;
	while(l<r){
		int mid=l+r>>1;
		int lx,rx;
        calc(lx,rx,k,mid);
		if(lx<=x&&x+1<=rx) r=mid;
		else l=mid+1;
	}
	return l;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>w[i];
	}
	for(int i=n;i>=1;i--){
		s.push_back({i,i,0,0});
	}
	cin>>q;
	while(q--){
		int opt,x;
		cin>>opt>>x;
		if(opt<=2){
			int k=find1(x);
			while(s.size()-1>k) s.pop_back();

			int lx,rx;//区间x的左右端点
			calc(lx,rx,k,x);

			if(s[k].r==x) s.pop_back();
			else s[k].l=x+1;

			if(opt==1) s.push_back({1,x,0,lx});
			else s.push_back({1,x,1,rx}); 
		}
		else{
			//找到[x,x+1]被哪个区间包含，一定能找到，每个区间长度至少为2
			int k=find2(x);
			int lx,rx;
			calc(lx,rx,k,s[k].r);
			if(x+1<=lx||rx<=x){
				cout<<0<<'\n';
			}
			else{
				int p=find3(k,x);
                int lx,rx;
                calc(lx,rx,k,p);
                if(x+1<=lx||rx<=x) cout<<0<<'\n';
				else cout<<n-p+1<<'\n';
			}
		}
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2025-10-19 22:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dvkmpten

# AT_abc428_f 题解

## 思路

由题目数据范围可知，区间的长度是单调递增的。

继续分析，初始的时候所有区间的左端点对齐 $0$，每一次操作都会将某个前缀的所有区间的左或右端点对齐，所以我们可以得到，对于每个区间，它与下一个区间要么左边对齐要么右边对齐，又因为区间长度是递增的，所以当某个点属于一个区间时，它必定属于其后面的所有区间。

所以对于每一个操作三，通过二分，找出第一个包含它的区间 $i$，答案就是 $n-i+1$，要注意可能无解。

线段树里面可以维护一个二元组 $(type,pos)$，若 $type=0$ 则表示该区间左端点对齐 $pos$，若 $type=1$ 则表示该区间右端点对齐 $pos$，那么只要得到这个信息就可以求出当前区间的位置了，修改的时候也是很简单的。

认为 $n,q$ 同阶，则复杂度 $\mathcal{O}(n \log^2 n)$。

如果用的是线段树二分，即直接在线段树结点上跳，复杂度会少一个 $\log$。

## 代码

不难实现，思路也讲得很清晰了，这里就不给出代码了。

---

### 题解 8：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：__FL__（UID 967074）
- 发布时间：2025-10-19 11:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hbnfjhz1

# AT_abc428_f [ABC428F] Pyramid Alignment
## Problem
有 $N$ 个滑块叠成一摞，从上往下第 $i$ 个滑块的长为 $w_i$，且上面滑块的长度总是严格小于下面滑块的长度。初始时，每个滑块的左端点都为 $0$。

现在有 $Q$ 组询问，对询问 $1$ 和 $2$，需将所有位于 $v$ 上的滑块的左端点/右端点设为 $v$ 的左端点/右端点；对询问 $3$，询问覆盖了点 $x+0.5$ 的滑块数量。
## Solution
考虑一个性质：若点 $x$ 被滑块 $v$ 覆盖到了，则滑块 $v$ 及其以下的滑块一定都可以覆盖 $x$，显然这是具有单调性的，那么我们可以二分最上面的可以覆盖 $x$ 的滑块 $i$，最后 $n-i+1$ 即为答案。我们考虑如何维护每个滑块的位置信息。

对于一个滑块，无论我们明确了它的左端点还是右端点，都能的到它的位置信息。那么对于一次修改操作，我们先求出滑块 $v$ 的左端点/右端点，然后对它上面的滑块做区间覆盖（另一个端点赋为 $-1$ 表示尚不明确）。这样无论何时我们总是能得知滑块 $i$ 其中一个端点的位置。
## Time complexity
二分+线段树，时间复杂度 $O(n\log ^2n)$。
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 200005;
int n,q,w[N];
struct node
{
	int l,r;
}f[N<<2],g[N<<2];
void build(int root,int l,int r)
{
	if (l >= r)
	{
		f[root] = {0,-1};
		return;
	}
	int mid = (l+r)/2;
	build(root*2,l,mid);
	build(root*2+1,mid+1,r);
}
inline void pushdown(int root)
{
	f[root*2] = f[root*2+1] = g[root*2] = g[root*2+1] = g[root];
	g[root] = {0,0};
}
void update(bool isl,int root,int l,int r,int ql,int qr,int x) //isl表示覆盖的是左端点还是右端点
{
	if (ql <= l && qr >= r)
	{
		if (isl) f[root] = g[root] = {x,-1};
		else f[root] = g[root] = {-1,x};
		return;
	}
	if (g[root].l != 0 || g[root].r != 0) pushdown(root);
	int mid = (l+r)/2;
	if (qr <= mid) update(isl,root*2,l,mid,ql,qr,x);
	else if (ql > mid) update(isl,root*2+1,mid+1,r,ql,qr,x);
	else update(isl,root*2,l,mid,ql,mid,x),update(isl,root*2+1,mid+1,r,mid+1,qr,x);
}
node query(int root,int l,int r,int x)
{
	if (l >= r) return f[root];
	if (g[root].l != 0 || g[root].r != 0) pushdown(root);
	int mid = (l+r)/2;
	if (x <= mid) return query(root*2,l,mid,x);
	return query(root*2+1,mid+1,r,x);
}
inline int get_x_l(int x)
{
	node k = query(1,1,n,x);
	if (k.l == -1) return k.r-w[x];
	return k.l;
}
inline int get_x_r(int x)
{
	node k = query(1,1,n,x);
	if (k.r == -1) return k.l+w[x];
	return k.r;
}
signed main()
{
	ios_base::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++)
		cin >> w[i];
	build(1,1,n);
	cin >> q;
	while (q--)
	{
		int op,x;
		cin >> op >> x;
		if (op == 1)
		{
			update(1,1,1,n,1,x,get_x_l(x));
		}
		else if (op == 2)
		{
			update(0,1,1,n,1,x,get_x_r(x));
		}
		else
		{
			int l = 1,r = n+1;
			while (l < r)
			{
				int mid = (l+r)/2;
				if (x+0.5 >= get_x_l(mid) && x+0.5 <= get_x_r(mid)) r = mid;
				else l = mid+1;
			}
			cout << n-l+1 << '\n';
		}
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：yr409892525（UID 1094030）
- 发布时间：2025-10-19 09:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f1hq62s2

## 题解：AT_abc428_f [ABC428F] Pyramid Alignment
感觉比较水。

容易发现不管如何操作，都有区间 $i$ 包含区间 $i - 1$，所以操作 $3$ 可以直接二分。

对于操作 $1$ 和操作 $2$ 使用线段树区间修改左或右端点，开两个线段树，并加入修改时间即可。

查询时，肯定选择修改时间大的，再利用区间长度算出左右端点。

时间 $O(n \log n \log n)$，卡一下常就能过。

```cpp
#include <bits/stdc++.h>

using namespace std;
using Pii = pair<int, int>;

inline int read() {
  int x = 0, f = 1;
  char ch = getchar();
  while (!isdigit(ch)) {
    if (ch == '-') f = -1;
    ch = getchar();
  }
  while (isdigit(ch)) {
    x = (x << 1) + (x << 3) + (ch ^ 48);
    ch = getchar();
  }
  return x * f;
}
inline void write(int x) {
  if (x < 0) putchar('-'), x = -x;
  if (x > 9) write(x / 10);
  putchar(x % 10 + '0');
}

const int kMaxN = 2e5 + 5;

int n, q, w[kMaxN];
struct T {
  Pii v, l;
} t[2][kMaxN << 2];

void Push(int o, int k) {
  t[o][k << 1].l = max(t[o][k << 1].l, t[o][k].l), t[o][k << 1 | 1].l = max(t[o][k << 1 | 1].l, t[o][k].l);
  t[o][k << 1].v = max(t[o][k << 1].v, t[o][k].l), t[o][k << 1 | 1].v = max(t[o][k << 1 | 1].v, t[o][k].l);
  t[o][k].l = {0, 0};
}

void Pull(int o, int k) {
  t[o][k].v = max(t[o][k << 1].v, t[o][k << 1 | 1].v);
}

void C(int o, int k, int l, int r, int tl, int tr, int p, int v) {
  if (tl <= l && r <= tr) {
    t[o][k].v = {p, v}, t[o][k].l = {p, v};
  } else {
    int m = l + r >> 1;
    if (m >= tl) {
      C(o, k << 1, l, m, tl, tr, p, v);
    }
    if (m + 1 <= tr) {
      C(o, k << 1 | 1, m + 1, r, tl, tr, p, v);
    }
  }
}

Pii Q(int o, int k, int l, int r, int p) {
  if (l == r) {
    return t[o][k].v;
  }
  int m = l + r >> 1;
  Pii res = {0, 0};
  Push(o, k);
  if (m >= p) {
    res = max(res, Q(o, k << 1, l, m, p));
  }
  if (m + 1 <= p) {
    res = max(res, Q(o, k << 1 | 1, m + 1, r, p));
  }
  Pull(o, k);
  return res;
}

Pii C(int x) {
  Pii a = Q(0, 1, 1, n, x), b = Q(1, 1, 1, n, x);
  int l, r;
  if (a > b) {
    l = a.second, r = l + w[x];
  } else {
    l = b.second - w[x], r = b.second;
  }
  return {l, r};
}

int main() {
  n = read();
  for (int i = 1; i <= n; i++) {
    w[i] = read();
    C(0, 1, 1, n, i, i, 0, 0), C(1, 1, 1, n, i, i, 0, w[i]);
  }
  q = read();
  for (int o, x, i = 1; i <= q; i++) {
    o = read(), x = read();
    if (o == 1) {
      C(0, 1, 1, n, 1, x, i, C(x).first);
    } else if (o == 2) {
      C(1, 1, 1, n, 1, x, i, C(x).second);
    } else {
      int l = 0, r = n + 1;
      for (; l + 1 < r;) {
        int m = l + r >> 1;
        Pii p = C(m);
        (p.first <= x && x + 1 <= p.second) ? (r = m) : (l = m);
      }
      write(n - r + 1);
      puts("");
    }
  }
  return 0;
}
```

---

### 题解 10：[ABC428F] Pyramid Alignment 题解

- 作者：tcqwq（UID 532560）
- 发布时间：2025-10-18 22:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u95sqr7o

$\textcolor{DAD000}{*2073}$。感谢这题使我从 rk1000+ 翻到了 rk300。

线段树做法。

## 思路

观察两个修改，这使得区间 $1 \sim v$ 的左端点变为相同的值，或者使得区间 $1 \sim v$ 的右端点变为相同的值。这一点非常像区间推平，于是考虑**线段树**。

我们维护两颗 $1 \sim n$ 的线段树，一颗**专门处理左端点相同**的情况，另一颗**专门处理右端点相同**的情况。这种做法的线段树可以标记永久化，会比下放的好写不少。

还需要维护操作的**时间戳**。因为对于一个区间，其位置取决于最后一个发生在它身上的修改。

## 具体实现

首先要 $O(\log n)$ 求出 $i$ 号区间的真实位置。具体地，在两颗线段树上分别查看包含 $i$ 的所有区间，取时间戳最靠后的一个的懒标记，然后还原出它的位置。

修改部分，就在其中一颗线段树上区间推平，带上时间戳。

问询部分，根据这些区间的性质，第 $i+1$ 个区间一定完全包含第 $i$ 个区间，可以**二分**找到第一个包含 $x+0.5$ 的区间，这个后缀长度就是答案。

时间复杂度 $O(n \log^2 n)$，空间复杂度 $O(n)$。实际上跑的很快。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 400009
int n,T,w[N];
struct segment{ int l,r,tag,clk; };
struct node{ int num,clk; };
struct tree{
	segment tr[N << 2];
	inline void build(int u,int l,int r){
		tr[u].l = l; tr[u].r = r;
		if(l == r) return; 
		int mid = (l + r) / 2;
		build(u << 1,l,mid);
		build(u << 1 | 1,mid + 1,r);
	}
	inline void upd(int u,int l,int r,int k,int c){
		if(l <= tr[u].l && tr[u].r <= r){  
			tr[u].tag = k;
			tr[u].clk = c;
			return;
		}
		if(tr[u].l > r || tr[u].r < l) return;
		upd(u << 1,l,r,k,c);
		upd(u << 1 | 1,l,r,k,c);
	}
	inline node qry(int u,int x){
		if(tr[u].l == tr[u].r) return (node){tr[u].tag,tr[u].clk};
		node res = {0,0};
		if(x <= tr[u << 1].r) res = qry(u << 1,x);
		else res = qry(u << 1 | 1,x);
		return (tr[u].clk > res.clk ? (node){tr[u].tag,tr[u].clk} : res);
	}
} T1,T2;
struct range{ int l,r; };
inline range ask(int x){
	node res1 = T1.qry(1,x);
	node res2 = T2.qry(1,x);
	int mx = max(res1.clk,res2.clk);
	if(mx == res1.clk) return (range){res1.num,res1.num + w[x]};
	if(mx == res2.clk) return (range){res2.num - w[x],res2.num};
}
signed main(){
	cin.tie(0); cout.tie(0);
	ios::sync_with_stdio(0);
	cin>>n;
	T1.build(1,1,n);
    T2.build(1,1,n);
	for(int i = 1;i <= n;i++){
		cin>>w[i];
		T1.upd(1,i,i,0,1);
		T2.upd(1,i,i,w[i],1);
	}
	cin>>T;
	for(int t = 2;t <= T + 1;t++){
		int op,x;
		cin>>op>>x;
		if(op == 1) T1.upd(1,1,x,ask(x).l,t);
		if(op == 2) T2.upd(1,1,x,ask(x).r,t);
		if(op == 3){
			int l = 1,r = n,pos = n + 1;
			while(l <= r){
				int mid = (l + r) >> 1;
				range tmp = ask(mid);
				if(tmp.l <= x && x < tmp.r) pos = mid,r = mid - 1;
				else l = mid + 1;
			}
			cout<<n - pos + 1<<"\n";
		}
	}
}
```
::::
点个赞喵。

---

### 题解 11：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-11-18 20:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fb4p6tmg

不用线段树。

首先发现两个区间必定是包含关系。不难想到二分。

考虑一个操作 $v$ 会删除所有 $\le v$ 的操作，因此单调栈维护。

以栈内元素把区间分段，先二分属于哪段，再二分在该段内的位置。

考虑二分第一个。需要维护栈内区间左端点。

（具体地，考虑栈插入时左端点从上一个元素转移，加上一次对齐的偏移量，类似前缀和。）

考虑二分第二个。这些区间与对应的栈内元素对齐，简单推下此时区间的左右端点即可。

:::info[note]
具体地，如何维护栈：

插入元素并删除完之后，如果剩下的操作种类和当前一样，显然忽略当前操作。

此时，相邻元素的操作种类不同。可以考虑偶下标维护 $l$ 操作。

注意 $v=n$ 操作是否会使得维护的奇偶性破坏。
:::
:::warning[ouch]
upd：如果栈的大小为 $t$，可能需要 $s_{t+1}\leftarrow0$！

~~我承认写题解的时候其实没过，今天对拍才发现错误然后才过了。~~

---

### 题解 12：ABC428F Pyramid Alignment

- 作者：Dtw_（UID 938933）
- 发布时间：2025-10-22 09:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/si65g5dc

从来没有见过这种题，好神秘。
## Solution
考虑如何描述每个区间。

如果我知道了 $l$，那么 $r = l + w_i$。

那我知道了 $r$，$l = r - w_i$。

因此我们考虑用 $a + b\times w_i$ 来表示每个区间。$b$ 只有 $0$ 和 $-1$ 两种取值。

假设我们维护出了所有点的 $(a, b)$。

* 考虑操作 $1$，我们可以求出目前的 $l$，然后把 $1\sim x$ 这段前缀的 $(a, b)$ 全赋值成 $(l, 0)$。
* 操作 $2$，求出目前的 $r$，然后把 $1\sim x$ 的 $(a, b)$ 变成 $(r, -1)$。

先考虑如何维护 $(a, b)$。

* 我们可以用 set 维护每段区间的 $(a, b)$，然后删除就暴力删，然后插入新的即可。如果要分裂当前区间那就分裂。

> 由于我们至多会新增 $2q$ 个块，每个块只会被删一次，所以复杂度是对的。

然后考虑如何求操作 $3$。

因为我们每一次都是对前缀操作，而且还是变成和当前点有关的值，并且 $w_i$ 还递增。

所以所有的 $l_i$ 都是递减的，所有 $r_i$ 都是递增的。

然后满足 $l\leq x$ 是一段后缀，$x > r$ 的也是一段后缀，对他们取交集，交集的长度就是答案。我们可以二分一个 $i$，然后判断 $i$ 是否满足即可。

总时间复杂度 $O(q\log^2 n)$。
## Code
细节有一点。
```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 1e6 + 10, inf = 0x3f3f3f3f;

int n, m, w[N];

struct node {
    int l, r;
    int a, b;
    bool operator < (const node &x) const {
        if (x.l == l) {
            if (r == x.r) {
                if (a == x.a)
                    return b < x.b;
                return a < x.a;
            }
            return r < x.r;
        }
        return l < x.l;
    }
};
multiset<node> q;

bool chk(int i, int x)
{
    auto p = q.upper_bound({i, n + 1, 0, -1}); p--;
    int l = (*p).a + (*p).b * w[i];
    return l <= x;
}

bool chk1(int i, int x)
{
    auto p = q.upper_bound({i, n + 1, 0, -1}); p--;
    int r = (*p).a + ((*p).b + 1) * w[i];
    return r > x;
}

int main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> w[i];
    q.insert({1, n, 0, 0});
    cin >> m;
    for (int _ = 1; _ <= m; _++) {
        int opt, x; cin >> opt >> x;
        if (opt == 1) {
            auto p = q.upper_bound({x, n + 1, 0, -1}); p--;
            int L = (*p).a + (*p).b * w[x];
            while (q.begin() != p) q.erase(q.begin());
            if ((*p).r != x) q.insert({x + 1, (*p).r, (*p).a, (*p).b});
            q.insert({1, x, L, 0});
            q.erase(p);
        } else if (opt == 2) {
            auto p = q.upper_bound({x, n + 1, 0, -1}); p--;
            int R = (*p).a + ((*p).b + 1) * w[x];
            while (q.begin() != p) q.erase(q.begin());
            if ((*p).r != x) q.insert({x + 1, (*p).r, (*p).a, (*p).b});
            q.insert({1, x, R, -1});
            q.erase(p);
        } else {
            int l = 1, r = n, L = n + 1, R = n + 1;
            while (l <= r) {
                int mid = (l + r) / 2;
                if (chk(mid, x)) r = (L = mid) - 1;
                else l = mid + 1;
            }
            l = 1, r = n;
            while (l <= r) {
                int mid = (l + r) / 2;
                if (chk1(mid, x)) r = (R = mid) - 1;
                else l = mid + 1;
            }
            cout << max(0, n - max(L, R) + 1) << "\n";
        }
    }
    return 0;
}
```

---

### 题解 13：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：F1raC0de（UID 528430）
- 发布时间：2025-10-21 13:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/inf1k3e2

考虑两种操作，左端点要么是变成一个数，要么是变成一个数剪掉长度。

所以考虑设左端点都为 $a + b \cdot len$，其中 $len$ 为线段长度。

然后我们把 $a, b$ 相同的分为一类，然后每一类对应一个区间。

那么每次修改就把在 $1 \sim v$ 中的区间和 $v + 1 \sim n$ 的区间分裂开，然后将在 $1 \sim v$ 的区间都删除，并修改成对应的 $a + b \cdot len$。

然后显然左右端点都有单调性，直接二分即可找出合法区间。

---

### 题解 14：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：WuMin4（UID 766913）
- 发布时间：2025-10-20 11:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7dj905tj

## 思路

首先发现区间之间一定是下包含上的关系，且不会在修改过程中改变。假如某个端点被区间 $i$ 覆盖，那么它一定会被区间 $(i+1)$ 覆盖，也就具有了单调性，可以二分分界点。

问题就变为了维护每个区间的位置，支持区间修改单点查询，这种东西看着就很线段树，考虑使用线段树维护。

发现区间的长度不会改变，所以如果知道了一个区间的某个端点，那么另外一个端点的位置可以计算出来。刚好两次修改操作都是区间修改左端点位置和右端点位置，于是我们维护两个懒标记，表示是否修改了左端点或右端点。由于不是区间查询，所以上传信息都省了。

时间复杂度 $O(n\log^2 n)$。

## 代码

```cpp
#include<bits/stdc++.h>
#define ls (u<<1)
#define rs ((u<<1)|1)
#define mid (l+r)/2
using namespace std;
int n,q,a[200005];
int bl[800005],br[800005];
bool tp[800005];
pair<bool,int> lz[800005];
void lz_tag(int u,pair<bool,int> v){
	lz[u]=v,tp[u]=v.first;
	if(!tp[u]) bl[u]=v.second;
	else br[u]=v.second;
}
void push_down(int u){
	if(lz[u].second!=-1){
		lz_tag(ls,lz[u]);
		lz_tag(rs,lz[u]);
		lz[u].second=-1;
	}
}
void build(int u,int l,int r){
	lz[u]={0,-1};
	if(l==r)
		return;
	build(ls,l,mid);
	build(rs,mid+1,r);
}
void ql(int u,int l,int r,int x,int v){
	if(r<=x){
		lz_tag(u,{0,v});
		return;
	}
	push_down(u);
	ql(ls,l,mid,x,v);
	if(mid<x)
		ql(rs,mid+1,r,x,v);
}
void qr(int u,int l,int r,int x,int v){
	if(r<=x){
		lz_tag(u,{1,v});
		return;
	}
	push_down(u);
	qr(ls,l,mid,x,v);
	if(mid<x)
		qr(rs,mid+1,r,x,v);
}
pair<int,int> qu(int u,int l,int r,int x){
	if(l==r){
		if(!tp[u])
			return {bl[u],bl[u]+a[l]};
		else
			return {br[u]-a[l],br[u]};
	}
	push_down(u);
	if(x<=mid)
		return qu(ls,l,mid,x);
	else
		return qu(rs,mid+1,r,x);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(),cout.tie();
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	build(1,1,n);
	cin>>q;
	while(q--){
		int op,x;
		cin>>op>>x;
		if(op==1)
			ql(1,1,n,x,qu(1,1,n,x).first);
		else if(op==2)
			qr(1,1,n,x,qu(1,1,n,x).second);
		else{
			int l=1,r=n;
			double xx=x+0.5;
			while(l<=r){
				pair<int,int> res=qu(1,1,n,mid);
				if(res.first<=xx&&xx<=res.second)
					r=mid-1;
				else
					l=mid+1;
			}
			cout<<(n-r)<<endl;
		}
	}
	return 0;
}
```

---

### 题解 15：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-10-19 19:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3ophuszm

注意到 $W$ 是单调的，于是我们考虑左右端点的单调性，容易发现左端点单调不升，右端点单调不降，~~结合标题~~，我们发现不包含 $x+\frac{1}{2}$ 的一定一段前缀！

**为了方便，以下坐标都 $\times 2$。**

考虑维护左端点的最小值，右端点的最大值，那么一次操作（以对齐左边为例）对于左端点来说就是区间覆盖，对于右端点就是当前左端点加上区间长度的最大值！对齐右边同理。

考虑查询，由于一定是一段前缀，我们找到最左边的一个点满足右端点的最大值 $\le 2x+1$，记作 $i1$ 和最左边的一个点满足左端点的最小值 $\ge 2x+1$，记作 $i2$，那么 $[\max(i1,i2),n]$ 这段区间就是答案区间。

:::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define RR p<<1|1
#define LL p<<1
using namespace std;
const int N=1e6+7;
int Min[N],Max[N],maxW[N];
int lazy1[N];
int lazy2[N];
int a[N];
int n,q;
inline void change1(int p,int val)
{
	lazy1[p]=1;
	lazy2[p]=val;
	Min[p]=val;
	Max[p]=val+maxW[p];
}
inline void change2(int p,int val)
{
	lazy1[p]=2;
	lazy2[p]=val;
	Max[p]=val;
	Min[p]=val-maxW[p];
}
inline void change(int p,int opt,int v)
{
	if(opt==1) change1(p,v);
	else change2(p,v);
}
inline void pushdown(int p)
{
	if(lazy1[p])
	{
		int t=lazy1[p];
		int v=lazy2[p];
		change(LL,t,v);
		change(RR,t,v);
		lazy1[p]=0;
	}
}
inline void pushup(int p)
{
	Min[p]=min(Min[LL],Min[RR]);
	Max[p]=max(Max[LL],Max[RR]);
}
inline void build(int p,int l,int r)
{
	lazy1[p]=0;
	if(l==r)
	{
		maxW[p]=a[l];
		Min[p]=0;
		Max[p]=a[l];
		return;
	}
	int m=(l+r)>>1;
	build(LL,l,m);
	build(RR,m+1,r);
	maxW[p]=max(maxW[LL],maxW[RR]);
	pushup(p);
}
inline void update(int p,int l,int r,int L,int R,int id,int val)
{
	if(L<=l&&r<=R)
	{
		if(id==1)change1(p,val);
		else change2(p,val);
		return;
	}
	pushdown(p);
	int m=(l+r)>>1;
	if(L<=m)update(LL,l,m,L,R,id,val);
	if(R>m)update(RR,m+1,r,L,R,id,val);
	pushup(p);
}
inline int getL(int p,int l,int r,int pos)
{
	if(l==r)return Min[p];
	pushdown(p);
	int m=(l+r)>>1;
	if(pos<=m)return getL(LL,l,m,pos);
	else return getL(RR,m+1,r,pos);
}
inline int find_l(int p,int l,int r,int x)
{
	if(Min[p]>x)return n+1;
	if(l==r)return l;
	pushdown(p);
	int m=(l+r)>>1;
	if(Min[LL]<=x)return find_l(LL,l,m,x);
	else return find_l(RR,m+1,r,x);
}
inline int find_r(int p,int l,int r,int x)
{
	if(Max[p]<x)return n+1;
	if(l==r)return l;
	pushdown(p);
	int m=(l+r)>>1;
	if(Max[LL]>=x)return find_r(LL,l,m,x);
	else return find_r(RR,m+1,r,x);
}
signed main()
{
	scanf("%lld",&n);
	for(int i=1,x;i<=n;i++)scanf("%lld",&x),a[i]=x*2;
	build(1,1,n);
	scanf("%lld",&q);
	while(q--)
	{
		int t;
		scanf("%lld",&t);
		if(t==1)
		{
			int v;
			scanf("%lld",&v);
			int Lv=getL(1,1,n,v);
			update(1,1,n,1,v,1,Lv);
		}
		else if(t==2)
		{
			int v;
			scanf("%lld",&v);
			int Lv=getL(1,1,n,v);
			int Rv=Lv+a[v];
			update(1,1,n,1,v,2,Rv);
		}
		else
		{
			int x;
			scanf("%lld",&x);
			x=2*x+1;
			int i1=find_l(1,1,n,x);
			int i2=find_r(1,1,n,x);
			int idx=max(i1,i2);
			if(idx>n)printf("0\n");
			else printf("%lld\n",n-idx+1);
		}
	}
}
```
:::

---

### 题解 16：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：Departure_（UID 544520）
- 发布时间：2025-10-19 17:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jedz6st5

每次操作后，一个前缀的区间的某个端点相等，而每次操作至多增加一个连续段，这启发我们维护连续段。考虑用栈倒序维护连续段，维护一个连续段的右边界，段中区间哪个端点均等，以及这个点的位置。

修改时，不断弹出栈顶直到栈顶连续段右边界大于目标前缀，再将新的连续段入栈。查询时，先二分出段尾的区间能包含 $x$ 的第一个段，再在这个段里二分出第一个能包含 $x$ 的区间即可。

时间复杂度 $O((n+Q)\log (n+Q))$。

```cpp
int n,Q; cin>>n;
vec<int> a(n+5);
rep(i,1,n) cin>>a[i];
struct zz{int r,t,x;};
vec<zz> z{{n,0,0}};
for(cin>>Q; Q--; ){
    int op; cin>>op;
    if(op==1){
        int i; cin>>i;
        if(i==n){ z={{n,0,0}}; continue; }
        while(z.rbegin()->r<=i) z.pop_back();
        if(z.rbegin()->t==0) continue;
        z.pb({i,0,z.rbegin()->x-a[i]});
    }else if(op==2){
        int i; cin>>i;
        if(i==n){ z={{n,1,a[n]}}; continue; }
        while(z.rbegin()->r<=i) z.pop_back();
        if(z.rbegin()->t==1) continue;
        z.pb({i,1,z.rbegin()->x+a[i]});
    }else{
        int x; cin>>x;
        if(x>=a[n]){ cout<<0<<'\n'; continue; } // 注意这个特判
        auto chk1=[&](int j){
            int l,r;
            if(z[j].t==0) l=z[j].x, r=z[j].x+a[z[j].r];
            else l=z[j].x-a[z[j].r], r=z[j].x;
            return l<=x && x+1<=r;
        };
        int l=0, r=SIZ(z)-1, j=-1, i=-1;
        while(l<=r){
            int mid=(l+r)>>1;
            if(chk1(mid)) j=mid, l=mid+1; else r=mid-1;
        }
        auto chk2=[&](int i){
            int l,r;
            if(z[j].t==0) l=z[j].x, r=z[j].x+a[i];
            else l=z[j].x-a[i], r=z[j].x;
            return l<=x && x+1<=r;
        };
        l=z[j].r, r=(j==SIZ(z)-1 ? 1 : z[j+1].r+1);
        while(l>=r){
            int mid=(l+r)>>1;
            if(chk2(mid)) i=mid, l=mid-1; else r=mid+1;
        }
        cout<<n-i+1<<'\n';
    }
}
```

---

### 题解 17：题解：AT_abc428_f [ABC428F] Pyramid Alignment

- 作者：wzhm54nr（UID 1071328）
- 发布时间：2025-10-19 11:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1xghalyk

# [题面](https://www.luogu.com.cn/problem/AT_abc428_f)
# 思路
## 结论 $1$
> 任意时刻，每个区间都被包含于所有下标大于它区间。

证明如下：
> 如果对于状态 $s$ 满足该条件，考虑进行一次操作 $1$ 或操作 $2$ 后的状态 $s'$。假设对 $i$ 进行了操作。那么，对于所有下标小于 $i$ 的区间，由于其长度小于区间 $i$，所以操作之后一定被区间 $i$ 包含。对于下标大于 $i$ 的区间，由于其位置没有变化，所以仍然包含区间 $i$。所以 $s'$ 是满足条件的。而初始状态下显然满足条件，故原命题得证。
## 结论 $2$
> 任意查询，满足条件的区间一定构成一段后缀。

证明显然：
> 由结论 $1$，只要某个区间包含所查询的数，那么所有下标大于它的区间都将包含这个数。因此，构成一段后缀。
## 解法
我们维护一个区间覆盖，单点查询的线段树。对于操作 $1$ 和操作 $2$，我们查询得知当前区间的左右端点，对于它前面的所有区间进行覆盖。对于 $3$ 操作，二分一个下标，判断这个区间是否符合条件，最终可以二分出第一个满足条件的区间，输出其后缀长度即可（记得判 $0$）。值得注意的是，覆盖时不得改变该区间的长度，所以可以采取覆盖某个端点，推算另一个端点的方式。非常值得小心的是，你的 `pushdown` 写对了吗？此外，就是一个很板子的线段树了，复杂度 $O(n\log^2 n)$ 稳过。显然可以把二分套线段树改成线段树上二分，但是没有必要，还会徒增代码难度。
# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
#define ls (p<<1)
#define rs (p<<1|1)
#define mid ((l+r)>>1)
int n,q,w[N];
int lt[N<<2],rt[N<<2],len[N<<2],tg1[N<<2],tg2[N<<2];
void pushdn(int p){
	if(tg1[p]!=-1){
		tg1[ls]=tg1[rs]=tg1[p];tg2[ls]=tg2[rs]=-1;
		if(len[ls])  lt[ls]=tg1[p],rt[ls]=lt[ls]+len[ls];
		if(len[rs])  lt[rs]=tg1[p],rt[rs]=lt[rs]+len[rs];
		tg1[p]=-1;
	}
	if(tg2[p]!=-1){
		tg2[ls]=tg2[rs]=tg2[p];tg1[ls]=tg2[rs]=-1;
		if(len[ls])  rt[ls]=tg2[p],lt[ls]=rt[ls]-len[ls];
		if(len[rs])  rt[rs]=tg2[p],lt[rs]=rt[rs]-len[rs];
		tg2[p]=-1;
	}
}
void build(int p,int l,int r){
	tg1[p]=tg2[p]=-1;
	if(l==r)  return rt[p]=len[p]=w[l],void();
	build(ls,l,mid);build(rs,mid+1,r);
}
typedef pair<int,int> pii;
pii query(int p,int l,int r,int k){
	if(l==r)  return make_pair(lt[p],rt[p]);
	pushdn(p);
	if(k<=mid)  return query(ls,l,mid,k);
	else  return query(rs,mid+1,r,k);
}
void upd1(int p,int l,int r,int y,int v){
	if(r<=y){
		if(len[p])  lt[p]=v,rt[p]=lt[p]+len[p];
		else  pushdn(p),tg1[p]=v;
		return;
	}
	pushdn(p);
	upd1(ls,l,mid,y,v);
	if(y>mid)  upd1(rs,mid+1,r,y,v);
}
void upd2(int p,int l,int r,int y,int v){
	if(r<=y){
		if(len[p])  rt[p]=v,lt[p]=rt[p]-len[p];
		else  pushdn(p),tg2[p]=v;
		return;
	}
	pushdn(p);
	upd2(ls,l,mid,y,v);
	if(y>mid)  upd2(rs,mid+1,r,y,v);
}
signed main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)  scanf("%d",w+i);
	build(1,1,n);
	scanf("%d",&q);
while(q--){
	int op,x;scanf("%d%d",&op,&x);
	if(op==1){
		auto i=query(1,1,n,x);
		upd1(1,1,n,x,i.first);
	}
	else if(op==2){
		auto i=query(1,1,n,x);
		upd2(1,1,n,x,i.second);
	}
	else{
		int l=1,r=n;++x;
		auto i=query(1,1,n,n);
		if(i.first>x||i.second<x){puts("0");continue;}
		while(l<r){
			auto i=query(1,1,n,mid);
			if(i.first<=x&&x<=i.second)  r=mid;
			else  l=mid+1;
		}
		printf("%d\n",n-l+1);
	}
}
	return 0;
}
```

请尤其注意 `pushdn` 部分的实现。
# 废话
感谢 [@Network\_Flow](https://www.luogu.com.cn/user/673517) 对此代码做出的极大贡献，特别是对拍时贡献的两发错误的暴力解法以及对出数据之后跟我犟了 $10$ 分钟说我代码输出没错。我们成功地在赛后半个小时调出了这道题，我成功地掉大分了。

---

