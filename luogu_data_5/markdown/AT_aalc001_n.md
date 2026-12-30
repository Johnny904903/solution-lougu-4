# AT_aalc001_n 九九

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 扫描线, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_n

## 题目描述

有一个 $N$ 行 $N$ 列的网格。设 $(i,j)$ 表示第 $i$ 行第 $j$ 列的格子。

初始时，格子 $(i,j)$ 内的整数为 $i \times j$。

进行 $Q$ 次如下操作。在第 $k$ 次操作中，将满足 $a_k \leq i \leq c_k$ 且 $b_k \leq j \leq d_k$ 的所有格子的整数覆盖为 $0$。

请你求出所有操作结束后，网格中所有格子的整数之和，对 $998244353$ 取模。

## 输入格式

输入从标准输入按以下格式给出：

> $N$  $Q$  $a_1$  $b_1$  $c_1$  $d_1$  $a_2$  $b_2$  $c_2$  $d_2$  $\vdots$  $a_Q$  $b_Q$  $c_Q$  $d_Q$

## 输出格式

输出操作全部完成后，网格中所有格子的整数之和，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
3 1
2 2 3 3
```

### 样例输出 #1

```text
11
```

### 样例输入 #2

```text
3 2
1 2 2 3
2 1 3 2
```

### 样例输出 #2

```text
10
```

### 样例输入 #3

```text
4 3
1 1 2 4
3 1 4 2
3 3 4 4
```

### 样例输出 #3

```text
0
```

## 提示

### 样例解释 1

初始时网格中的整数如下：

```
1 2 3
2 4 6
3 6 9
```

全部操作后，网格中的整数如下：

```
1 2 3
2 0 0
3 0 0
```

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq a_k \leq c_k \leq N$
- $1 \leq b_k \leq d_k \leq N$
- 输入中的所有数都是整数。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_aalc001_n 九九

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-14 09:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jysfmve7

简单扫描线？

考虑把所有矩形都放到平面上，对于 $[x_1,x_2]\times[y_1,y_2]$ 的矩形，我们在 $x_1$ 处给 $[y_1,y_2]$ 打个 $+1$ 覆盖，再在 $x_2$ 给 $[y_1,y_2]$ 打个 $-1$ 撤销覆盖。

仅当一个点的覆盖次数为 $0$ 的时候她才能被计入答案。

然后我们考虑枚举横坐标，线段树维护纵坐标。

线段树内维护一个区间被覆盖次数 $cov$、没被覆盖的点的纵坐标和 $uncov$。

初始位置 $j$ 的值为 $j$。

合并顺着想就可以了：

如果 $cov_u>0$ 那么 $uncov_u=0$。  
否则 $uncov_u=uncov_{ls(u)}+uncov_{rs(u)}$，如果 $u$ 是叶子那 $umcov_u$ 就是 $l$。

累加答案 $i\times uncov_1$。

注意顺序是先打进覆盖再查询，再撤销覆盖；注意取模。

然后这个题目可以不用打 $tag$，因为一个区间被 $cov$ 了，我们便不再去关心她的左右子树，并且查询只查根节点。

### code

```cpp
const int N = 2e5 + 5 ;
const ll MOD = 998244353 ;
int n,q ;
struct seg {
	int l,r ;
} ;
vector<seg> add_e[N],del_e[N] ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	struct st {
		int cov ;
		ll uncov ;
		st () {cov = 0,uncov = 0 ;}
	}t[N << 2] ;
	inline void pushup (fi u,fi l,fi r) {
		if (t[u].cov > 0) {
			t[u].uncov = 0 ;
		} else {
			if (l == r) {
				t[u].uncov = l % MOD ;
			} else {
				t[u].uncov = t[ls(u)].uncov + t[rs(u)].uncov ;
				if (t[u].uncov >= MOD) t[u].uncov -= MOD ;
			}
		}
	}
public :
	inline void build (fi u,fi l,fi r) {
		t[u].cov = 0 ;
		if (l == r) {
			t[u].uncov = l % MOD ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u,l,r) ;
	}
	inline void update (fi u,fi l,fi r,fi L,fi R,fi v) {
		if (L <= l && r <= R) {
			t[u].cov += v ;
			pushup(u,l,r) ;
			return ;
		}
		if (L <= mid) update(ls(u),l,mid,L,R,v) ;
		if (R > mid) update(rs(u),mid + 1,r,L,R,v) ;
		pushup(u,l,r) ;
	}
	inline ll query () {
		return t[1].uncov ;
	}
#undef mid
#undef ls
#undef rs
} ;
ST T ;
inline void solve () {
	read(n,q) ;
	for (re int i = 1 ; i <= q ; ++i) {
		re int a,b,c,d ;
		read(a,b,c,d) ;
		add_e[a].push_back({b,d}) ;
		del_e[c].push_back({b,d}) ;
	}
	T.build(1,1,n) ;
	re ll ans = 0 ;
	for (re int i = 1 ; i <= n ; ++i) {
		for (auto &e : add_e[i]) T.update(1,1,n,e.l,e.r,1) ;
		ans = (ans + 1ll * i * T.query()) % MOD ;
		for (auto &e : del_e[i]) T.update(1,1,n,e.l,e.r,-1) ;
	}
	write(ans,endl) ;
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

### 题解 2：题解：AT_aalc001_n 九九

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-14 08:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i7odpnf1

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_n)。

没说在线就离线。

考虑从上到下一行行维护，如果是矩形的上面的边，就打上标记，下面的边就去掉标记。

考虑如何维护打的标记。

发现无论如何，每一行加上的值都是没有打标记的，那么可以直接为护标记为 $0$ 的数的和。  
对于加边，懒标记区间加 $1$ 即可，减边同理。  
但是这样有一个弊端就是复杂度假了，因此我们不维护标记为 $0$ 的数的和，改为维护 区间内最小标记的值 与 取得这个值的数的和。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010, mod = 998244353;

namespace Segment_Tree
{
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Info { int Min, Min_val; };
	inline Info push_up (const Info &a, const Info &b)
	{
		if (a.Min == b.Min) return (Info) { a.Min, a.Min_val + b.Min_val };
		else if (a.Min < b.Min) return a;
		else return b;
	}
	inline void push_down (Info &w, const int &Tag) { w.Min += Tag; }
	
	struct Sgt { int l, r, tag, val; Info w; } sgt[N * 4];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	inline void push_down (const int &u)
	{
		if (sgt[u].tag)
		{
			push_down(sgt[ls].w, sgt[u].tag); sgt[ls].tag += sgt[u].tag;
			push_down(sgt[rs].w, sgt[u].tag); sgt[rs].tag += sgt[u].tag;
			sgt[u].tag = 0;
		}
	}
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u].l = l, sgt[u].r = r, sgt[u].tag = 0;
		if (l == r)
		{
			sgt[u].val = l; sgt[u].w = (Info) { 0, l };
			return ;
		}
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &l, const int &r, const int &Tag)
	{
		if (l <= sgt[u].l && sgt[u].r <= r)
		{
			sgt[u].w.Min += Tag; sgt[u].tag += Tag;
			return ;
		}
		push_down(u);
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (l <= mid) update(ls, l, r, Tag);
		if (r > mid)  update(rs, l, r, Tag);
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

int idx;
array <int, 4> Que[N * 2];

int n, q;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld %lld", &n, &q);
	for (int i = 1; i <= q; i++)
	{
		int a, b, c, d; scanf("%lld %lld %lld %lld", &a, &b, &c, &d);
		Que[++idx] = {a, b, d, 1}; Que[++idx] = {c, b, d, -1};
	}
	sort(Que + 1, Que + idx + 1, [](const array <int, 4> &a, const array <int, 4> &b) -> bool
	{
		if (a[0] != b[0]) return a[0] < b[0];
		if (a[3] != b[3]) return a[3] > b[3];
		return a[2] < b[2];
	}); build(1, 1, n);
	
	int T = 0, Ans = 0;
	for (int i = 1; i <= n; i++)
	{
		while (T < idx && Que[T + 1][0] <= i && Que[T + 1][3] == 1) ++T, update(1, Que[T][1], Que[T][2], 1);
		Info w = query(1, 1, n); (Ans += i * (w.Min == 0) * w.Min_val) %= mod;
		while (T < idx && Que[T + 1][0] <= i && Que[T + 1][3] == -1) ++T, update(1, Que[T][1], Que[T][2], -1);
	}
	printf("%lld\n", Ans);
	return 0;
}
```

:::

---

### 题解 3：题解：AT_aalc001_n 九九

- 作者：_Alyx（UID 751367）
- 发布时间：2026-10-14 19:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o7w4vos0

考虑扫描线，把矩形的操作差分下来，在矩形左边第一列对应位置区间加 $1$，右边最后一列后面一列区间减 $1$。建一颗线段树，维护区间最小值，支持区间减。为了计算答案，再维护最小值对应的坐标和。扫描后如果全局 $\min$ 是 $0$ 就增加答案。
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
const int N=2e5+10,mod=998244353;
struct st{int xl,yl,xr,yr;}a[N];
struct Sgt{
	int minx[N<<2],mins[N<<2],flg[N<<2];
	void psu(int k){
		minx[k]=min(minx[k<<1],minx[k<<1|1]);
		mins[k]=(mins[k<<1]*(minx[k]==minx[k<<1])+mins[k<<1|1]*(minx[k]==minx[k<<1|1]))%mod;
	}
	void mkt(int k,int s){minx[k]+=s,flg[k]+=s;}
	void psd(int k){if(flg[k]) mkt(k<<1,flg[k]),mkt(k<<1|1,flg[k]),flg[k]=0;}
	void build(int k,int l,int r){
		if(l==r){mins[k]=l;return;}
		int mid=(l+r)>>1;build(k<<1,l,mid),build(k<<1|1,mid+1,r),psu(k);
	}
	void upd(int l,int r,int x,int y,int k,int s){
		if(x<=l&&r<=y){mkt(k,s);return;}
		int mid=(l+r)>>1;psd(k);
		if(x<=mid) upd(l,mid,x,y,k<<1,s);
		if(y>mid) upd(mid+1,r,x,y,k<<1|1,s);psu(k);
	}
}sgt;
vector<array<int,3>> upd[N];
signed main(){
	int n=read(),q=read();
	for(int i=1;i<=q;i++){
		a[i].xl=read(),a[i].yl=read(),a[i].xr=read(),a[i].yr=read();
		upd[a[i].xl].push_back({a[i].yl,a[i].yr,1});
		upd[a[i].xr+1].push_back({a[i].yl,a[i].yr,-1});
	}sgt.build(1,1,n);
	int ans=0;
	for(int i=1;i<=n;i++){
		for(auto [l,r,s]:upd[i]) sgt.upd(1,n,l,r,1,s);
		if(sgt.minx[1]==0) ans=(ans+i*sgt.mins[1])%mod;
	}print(ans);
	return 0;
}
```
::::

---

