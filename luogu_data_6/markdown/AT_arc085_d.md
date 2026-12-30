# AT_arc085_d [ARC085F] NRE

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 线段树, 动态规划优化
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc085_d

## 题目描述

你有两个长度为 $n$ 的数组 $a, b$，其中 $a$ 初始全 $0$ ，$b$ 是给定的由 $0$ 和 $1$ 组成的数组。

你还有 $q$ 种操作，每种操作形如一个区间 $[l,r]$，表示将 $a$ 数组的 $[l,r]$ 区间内的值全部赋为 $1$。

请通过执行 $q$ 种操作中的若干种，最小化满足 $a_i \ne b_i$ 的位置个数。

## 输入格式

第一行输入一个整数，表示 $n$。

接下来一行 $n$ 个整数，表示 $b$ 数组。

接下来一行一个整数，表示 $q$。

接下来 $q$ 行，每行两个整数 $l,r$，表示可以对区间 $[l,r]$ 进行操作。

## 输出格式

输出一行一个整数，表示操作后满足 $a_i \ne b_i$ 的位置的最小个数。

## 样例

### 样例输入 #1

```text
3
1 0 1
1
1 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
3
1 0 1
2
1 1
3 3
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
3
1 0 1
2
1 1
2 3
```

### 样例输出 #3

```text
1
```

### 样例输入 #4

```text
5
0 1 0 1 0
1
1 5
```

### 样例输出 #4

```text
2
```

### 样例输入 #5

```text
9
0 1 0 1 1 1 0 1 0
3
1 4
5 8
6 7
```

### 样例输出 #5

```text
3
```

### 样例输入 #6

```text
15
1 1 0 0 0 0 0 0 1 0 1 1 1 0 0
9
4 10
13 14
1 7
4 14
9 11
2 6
7 8
3 12
7 13
```

### 样例输出 #6

```text
5
```

### 样例输入 #7

```text
10
0 0 0 1 0 0 1 1 1 0
7
1 4
2 5
1 3
6 7
9 9
1 5
7 9
```

### 样例输出 #7

```text
1
```

## 提示

- $1 \le n,q \le 2 \times 10^5$
- $\forall i \in [1,q], 1 \le l_i \le r_i \le n$
- 所有 $[l_i,r_i]$ 互不相同。

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解 AT3673 【[ARC085D] NRE】

- 作者：奇米（UID 308464）
- 发布时间：2020-03-09 17:06
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/urfhutyb

## 题解- $AT3673 [ARC085D] NRE$

[$$\huge\color{blue}\boxed{\color{Violet}\mathfrak{There\ is \ my \ blog}}$$](https://www.luogu.com.cn/blog/wyy2020/)


* **题目意思**

	就是你原有一个全是$0$的序列$a$，有$m$个操作，你可以选取其中任意多个，每次操作$(l,r)$，即把$a_l-a_r$的值变为$1$，问$\sum a_i≠b_i$。
    
* $Sol$
	
    一道比较难的思维+数据结构题。
    
    首先我们把$a_i,b_i$看作一个二元组$(a,b)$,其实对答案的贡献$\sum\limits_{i=1}^n(0,1) +\sum\limits_{i=1}^n(1,0)$。同时我们又可以把这个柿子化为$\sum\limits_{i=1}^n(0,1) +\sum\limits_{i=1}^n(?,0)-\sum\limits_{i=1}^n(0,0)$。于是其实现在已经和$(1,?)$没关系了。
    
    于是我们就开始$DP$，设$f_i$表示前$i$个数使得$[(0,1)-(0,0)]$最小值。我们可以用线段树来优化（只要分选或不选的情况即可），具体的$f_i=f_{i-1}+(a[i])?1:-1$，因为由$[(0,1)-(0,0)]$可知，还是比较显然的。
    
    这道题目总体来说还是挺难的，关键是这个思路的转化。
    
    
* $Code$

```cpp
#include <bits/stdc++.h>
using namespace std;

inline int read()
{
	int sum=0,ff=1; char ch=getchar();
	while(!isdigit(ch))
	{
		if(ch=='-') ff=-1;
		ch=getchar();
	}
	while(isdigit(ch))
		sum=sum*10+(ch^48),ch=getchar();
	return sum*ff;
}

const int N=2e5+5;

int n,m,suf[N][2],laz[N<<2],tr[N<<2];
int ans,a[N],f[N];
vector<int> po[N];

struct nood
{
	int l,r;
	inline bool friend operator < (const nood&c,const nood &d)
	{
		return c.l<d.l;
	}
};
nood c[N];

inline int min(int x,int y) 
{
	return (x>y)?y:x;
}

inline void build(int rt,int l,int r)
{
	tr[rt]=1e9;
	if(l==r) return;
	int mid=(l+r)/2;
	build(rt<<1,l,mid); 
	build(rt<<1|1,mid+1,r);
	tr[rt]=min(tr[rt<<1],tr[rt<<1|1]);
}

inline void modify(int rt,int l,int r,int pos,int val)
{
	if(l==r)
	{
		tr[rt]=min(tr[rt],val);
		return;
	}
	int mid=(l+r)/2;
	if(pos<=mid) modify(rt<<1,l,mid,pos,val);
	else modify(rt<<1|1,mid+1,r,pos,val);
	tr[rt]=min(tr[rt<<1],tr[rt<<1|1]);
}

inline int query(int rt,int l,int r,int ll,int rr)
{
	if(ll<=l&&r<=rr) return tr[rt];
	int mid=(l+r)/2;
	int ret=1e9;
	if(ll<=mid) ret=min(ret,query(rt<<1,l,mid,ll,rr));
	if(rr>mid) ret=min(ret,query(rt<<1|1,mid+1,r,ll,rr));
	return ret;
}

signed main()
{
	n=read();
	for ( int i=1;i<=n;i++ ) 
	{
		int x=read();
		a[i]=x;
		suf[i][0]=suf[i-1][0]+(x==0);
		suf[i][1]=suf[i-1][1]+(x==1);
	}
	memset(f,127/3,sizeof(f));
	m=read();
	for ( int i=1;i<=m;i++ ) c[i]=(nood){read(),read()};
	sort(c+1,c+m+1);
	for ( int i=1;i<=m;i++ ) po[c[i].l].push_back(c[i].r);
	f[0]=0;
	build(1,1,n);
	for ( int i=1;i<=n;i++ ) 
	{
		for ( int j=0;j<po[i].size();j++ )
		{
			int r=po[i][j];
			int mi=f[i-1];
			mi=min(mi,query(1,1,n,max(i-1,1),r));
			if(mi<f[r])
			{
				f[r]=mi;
				modify(1,1,n,r,mi);
			}
		}
		f[i]=min(f[i],f[i-1]+((a[i]==1)?1:-1));
	}
	printf("%d\n",f[n]+suf[n][0]);
	return 0;
}

	
			 
```

---

### 题解 2：题解 AT3673 【[ARC085D] NRE】

- 作者：Skyjoy（UID 178556）
- 发布时间：2022-07-07 15:18
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/4q1gvk4j

upd ：修改了一些笔误

模拟赛见到了这道题并意外地做了出来。赛时觉得好像是我看到过但没去做的一道 ARC 的题，赛后发现还真的是 ARC 的原题。这题挺有意思的，写篇题解纪念一下。

# 思路

- 首先有一个很显然的 dp 思路。我们先讲区间按左端点排序。设 $f_i$ 表示我们考虑完前 $i$ 个区间并**接受第 $i$ 个区间**时**全局的**最小海明距离。然后我们往 $i$ 前面枚举区间 $j$ 。假设原数组的前缀和数组为 $sum$ ，第 $i$ 个区间所对应的集合为 $S_i$ ，那么我们可以得到下面的柿子：

$$f_i=\begin{cases}
\min{f_j+r_i-l_i+1-2(sum_{r_i}-sum_{l_i-1})},S_i\cap S_j=\varnothing\\
\min{f_j+r_i-r_j-2(sum_{r_i}-sum_{r_j})},S_i\cap S_j\neq\varnothing\ \text{且}\ S_i\subsetneq S_j\\
\min{f_j},S_i\subseteq S_j
\end{cases}$$

- 最后答案就是 $f_i$ 的最小值了。因为求的是所有 $f_i$ 的最小值，所以上述转移方程中的第 3 条显然可以忽略，只需要前 2 条就可以转移了。如果暴力转移的话复杂度是 $O(q^2)$ 的，那么怎么优化呢？

- 我们发现冗余的操作主要是出现在取 $\min$ 部分的，所以我们要将这一部分简化。由于我们将区间按左端点排序，我们发现，当 $j<i$ 时， $S_i\cap S_j=\varnothing$ 的充要条件是 $r_j<l_i$ ， $S_i\cap S_j\neq\varnothing\ \text{且}\ S_i\subsetneq S_j$ 的充要条件是 $r_j\in [l_i,r_i]$ 。所以我们只需要建两棵线段树分别维护两个方程就可以了。

- 具体地，我们根据区间的值域开线段树，当我们枚举到区间 $i$ 时，我们将 $f_i$ 和 $f_i-r_i+2sum_{r_i}$ 分别插入两棵线段树的 $r_i$ 处即可。查询时查询第 1 棵线段树的 $[1,l_i-1]$ 区间和第 2 棵线段树的 $[l_i,r_i]$ 区间再加上一些方程里的其他值比大小就行了。当然，不要忘了 $f_i$ 一开始是要从 $f_0$ 开始转移的。时间复杂度是 $O(qlog_2n)$ ，可以通过此题。剩下的细节就看代码吧！

# 代码

```cpp
#include<bits/stdc++.h>
#define I using
#define love namespace
#define Elaina std
I love Elaina;
const int N=200010;
int read(){
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){
		if(ch=='-')f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=(x<<3)+(x<<1)+ch-'0';
		ch=getchar();
	}
	return x*f;
}
int n,m,a[N],sum[N],f[N],ans,res;
struct qry{
	int l,r;
	bool operator<(const qry &rhs)const{
		return (l!=rhs.l)?l<rhs.l:r<rhs.r;
	}
}qwq[N];
namespace AyaseEli{
	#define ls(k) (k<<1)
	#define rs(k) (k<<1|1)
	struct node{
		int minn,l,r;
	}tree[2][N<<2];
	void pushup(node *tree,int k){
		tree[k].minn=min(tree[ls(k)].minn,tree[rs(k)].minn);
	}
	void build(node *tree,int k,int l,int r){
		tree[k].l=l,tree[k].r=r,tree[k].minn=0x3f3f3f3f;
		if(l==r)return;
		int mid=(l+r)/2;
		build(tree,ls(k),l,mid),build(tree,rs(k),mid+1,r);
		pushup(tree,k);
	}
	void modify(node *tree,int k,int q,int v){
		if(tree[k].l==tree[k].r){
			tree[k].minn=v;
			return;
		}
		int mid=(tree[k].l+tree[k].r)/2;
		if(q<=mid)modify(tree,ls(k),q,v);
		else modify(tree,rs(k),q,v);
		pushup(tree,k);
	}
	int query(node *tree,int k,int ql,int qr){
		int res=0x3f3f3f3f;
		if(ql<=tree[k].l&&tree[k].r<=qr)return tree[k].minn;
		int mid=(tree[k].l+tree[k].r)/2;
		if(ql<=mid)res=min(res,query(tree,ls(k),ql,qr));
		if(mid<qr)res=min(res,query(tree,rs(k),ql,qr));
		return res;
	}
}
I love AyaseEli;
int main(){
	memset(f,0x3f,sizeof(f));
	n=read();
	build(tree[0],1,1,n),build(tree[1],1,1,n);
	for(int i=1;i<=n;i++)a[i]=read(),sum[i]=sum[i-1]+a[i];
	ans=sum[n];
	m=read();
	for(int i=1;i<=m;i++)qwq[i]=(qry){read(),read()};
	sort(qwq+1,qwq+m+1);
	for(int i=1;i<=m;i++){
        f[i]=sum[n]+qwq[i].r-qwq[i].l+1-2*(sum[qwq[i].r]-sum[qwq[i].l-1]);
		if(qwq[i].l!=1)f[i]=min(f[i],query(tree[0],1,1,qwq[i].l-1)+qwq[i].r-qwq[i].l+1-2*(sum[qwq[i].r]-sum[qwq[i].l-1]));
		f[i]=min(f[i],query(tree[1],1,qwq[i].l,qwq[i].r)+qwq[i].r-2*sum[qwq[i].r]);
		modify(tree[0],1,qwq[i].r,f[i]),modify(tree[1],1,qwq[i].r,f[i]-qwq[i].r+2*sum[qwq[i].r]);
		ans=min(ans,f[i]);
	}
	printf("%d",ans);
	return 0;
}
```

祝各位大神们 NOI 加油！

---

### 题解 3：[ARC085D] NRE 题解

- 作者：mazihang2025（UID 729229）
- 发布时间：2022-06-18 19:15
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/wcoe4qf4

### 题目大意:

你有一个全 0 序列 a , 给出一个 0/1 序列 b 和一些区间 [ l , r ]，任意选择一些区间令 a[ l , r ]=1 ,求 $a$ 和 $b$ 最少有多少个数不同。

### 思路：

不同数最少不是很好做，所以可转换为相同数最多，答案就为 $n-k$ 。初始相同数为 b 中 0 的个数，如果 b[ i ]=1 修改后就会加1，否则减1。S[ i ] 为修改 [ 1 , i ] 对相同数的影响。

考虑 dp，现将区间按右端点升序排序，保证 dp 无后效性。

$$dp[i]=dp[j]+s[r[i]]-s[l[i]-1](j < i, r[j]<l[i])$$
$$dp[i]=dp[j]+s[r[i]]-s[r[j]](j<i,r[j]\geq l[i])$$

如果 $l[j]\geq l[i],r[j]\leq r[i]$ 则对答案没有贡献。

很明显，可以用数据结构优化转移方程，考虑线段树。

因为两个方程不太相同，所以建立两棵线段树，分别维护两个方程。

第一个维护 dp[ j ] 的最大值，每个区间只会对右端点之后的区间有贡献。第二个维护 dp[ j ] - s[ r[ j ] ] 的最大值，对左端点在 l[ j ] 到 r[ j ] 之间的区间有贡献。

注意第一个方程要考虑前面不选区间的转移。

### code:

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int read() {
	int x=0,f=0; char ch=getchar();
	while(!isdigit(ch)) f|=(ch=='-'),ch=getchar();
	while(isdigit(ch)) x=x*10+ch-'0',ch=getchar();
	return f?-x:x;
}
void put(int x) {
	if(x<0) putchar('-'),x=-x;
	if(x>=10) put(x/10);
	putchar(x%10^48);
}
const int Maxn=2e5+10,inf=1e9;
int n,sum,res,m;
int a[Maxn];
struct node {
	int l,r;
	bool operator <(const node &b) const {
		return r!=b.r?r<b.r:l<b.l;
	}
}d[Maxn];
struct Tree {
	#define ls (x<<1)
	#define rs (x<<1|1)
	#define mid (l+r>>1)
	int t[Maxn<<2],tag[Maxn<<2];
	void build(int x,int l,int r) {
		t[x]=tag[x]=-inf;
		if(l==r) return;
		build(ls,l,mid),build(rs,mid+1,r);
	}
	void pushdown(int x) {
		t[ls]=max(t[ls],tag[x]),tag[ls]=max(tag[ls],tag[x]);
		t[rs]=max(t[rs],tag[x]),tag[rs]=max(tag[rs],tag[x]);
		tag[x]=-inf;
	}
	void modify(int x,int l,int r,int L,int R,int v) {
		if(L>R) return;
		if(l>=L&&r<=R) {
			t[x]=max(t[x],v),tag[x]=max(tag[x],v);
			return;
		}
		pushdown(x);
		if(mid>=L) modify(ls,l,mid,L,R,v);
		if(mid<R) modify(rs,mid+1,r,L,R,v);
		t[x]=max(t[ls],t[rs]);
	}
	int ask(int x,int l,int r,int p) {
		if(l==r) return t[x];
		pushdown(x);
		if(mid>=p) return ask(ls,l,mid,p);
		return ask(rs,mid+1,r,p);
	}
}t1,t2;
signed main() {
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	n=read();
	for(int i=1;i<=n;++i) 
		a[i]=a[i-1]+(read()?1:-1);
	sum=(n-a[n])/2;
	m=read(),res=sum;
	for(int i=1;i<=m;++i) d[i].l=read(),d[i].r=read();
	sort(d+1,d+m+1);
	t1.build(1,0,n),t2.build(1,1,n);
	t1.modify(1,0,n,0,n,sum);
	for(int i=1;i<=m;++i) {
		int x=t1.ask(1,0,n,d[i].l)+a[d[i].r]-a[d[i].l-1];
		x=max(x,t2.ask(1,1,n,d[i].l)+a[d[i].r]);
		t1.modify(1,0,n,d[i].r+1,n,x);
		t2.modify(1,1,n,d[i].l,d[i].r,x-a[d[i].r]);
		res=max(res,x);
	}
	put(n-res);
	return 0;
}
```

---

### 题解 4：题解：AT_arc085_d [ARC085F] NRE

- 作者：Purslane（UID 120947）
- 发布时间：2024-06-13 10:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/5snomm3v

# Solution

线段树优化 DP 板子题。

我们可以计算出每个位置被覆盖后的贡献，一个 $\pm 1$  序列 $v$。因此问题转化为选择若干个区间，使得这些区间的并覆盖的点的权值最大。

设 $dp_{l,r}$ 表示考虑了所有左端点 $\le l$ 的线段，目前覆盖的最右端的点是 $r$，点权和的最大值。特别的，如果 $r=l-1$ 表示 $l$ 点没有被覆盖。

注意到此时 $[l,r]$ 里面所有点都被覆盖了。因此如果要加入 $(l,R)$ 转移到 $dp_{l,R}$，应有：

$$
dp_{l,R} = \max_{l-1 \le j \le R} dp_{l-1,j} + \sum_{i=j+1}^R v_i
$$

把 $v$ 求前缀和得到 $pre$，有：

$$
dp_{l,R} - pre_R = \max_{l-1 \le j \le R} dp_{l-1,j} - pre_j
$$

特别的，$dp_{l,l-1}$ 可以由 $dp_{l-1,l-2}$ 转移而来。

使用线段树可以简单维护。

```cpp
#include<bits/stdc++.h>
#define ffor(i,a,b) for(int i=(a);i<=(b);i++)
#define roff(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int MAXN=200000+10;
int n,q,b[MAXN],cnt,v[MAXN],ans,mx[MAXN<<2];
vector<int> G[MAXN];
#define lson (k<<1)
#define rson (k<<1|1)
#define mid (l+r>>1)
void update(int k,int l,int r,int pos,int v) {
	if(l==r) return mx[k]=min(mx[k],v),void();
	if(pos<=mid) update(lson,l,mid,pos,v);
	else update(rson,mid+1,r,pos,v);
	return mx[k]=min(mx[lson],mx[rson]),void();
}
int query(int k,int l,int r,int x,int y) {
	if(x<=l&&r<=y) return mx[k];
	if(y<=mid) return query(lson,l,mid,x,y);
	if(x>mid) return query(rson,mid+1,r,x,y);
	return min(query(lson,l,mid,x,y),query(rson,mid+1,r,x,y));	
}
int main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n; ffor(i,1,n) cin>>b[i];
	ffor(i,1,n) if(b[i]==1) cnt++,v[i]=-1+v[i-1]; else v[i]=1+v[i-1];
	memset(mx,0x3f,sizeof(mx)),update(1,0,n,0,0),cin>>q;
	ffor(i,1,q) {int l,r;cin>>l>>r,G[l].push_back(r);}
	ffor(i,1,n) {
		if(i!=1) update(1,0,n,i-1,query(1,0,n,i-2,i-2)+v[i-2]-v[i-1]);
		for(auto r:G[i]) {
			int val=query(1,0,n,i-1,r)+v[r];
			ans=min(ans,val),update(1,0,n,r,val-v[r]);	
		}
	}
	cout<<cnt+ans;
	return 0;
}
```

---

### 题解 5：ARC085D NRE

- 作者：wwlw（UID 83337）
- 发布时间：2021-08-20 16:58
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/tft3otye

### Descrption
给定序列 $\{a_n\}$，值域为 $\{0,1\}$，和 $m$ 种操作，每个操作可以将 $\{b_n\}$ 的某个区间全部赋为一（$b_i$ 初始时全为零）。最小化 $\sum_{i=1}^n [a_i\neq b_i]$

### Solution

可以看作最大化 $\sum_{i=1}^n [a_i=b_i]$，初始的答案是 0 的个数。考虑赋值操作对答案的影响，原来为 0，贡献就是 -1，原来是 1，贡献就是 1，记为 $c_i$。所以问题就转换为可以使得一个区间的元素都被选择，要使得最后被选择的所有元素的权值和最大。

那就有点类似背包了，但是会有交集的问题，所以考虑按右端点排序，分类讨论。令 $f_i$ 表示将第 $i$ 个区间作为结尾的最大权值和。那么就有两种情况。
  1. 两个区间无交集，可以直接转移，$f_i=f_j+S_{r_i}-S_{l_i-1}$
  2. 区间有交集，但不能有完全覆盖，$f_i=f_j+S_{r_i}-S_{r_j}$
考虑形式化这些限制条件。第一个就是 $r_j <l_i\leq r_i$，第二个是 $r_j\leq r_i$、$r_j\geq l_i$ 并且 $l_j<l_i$。发现是个三维偏序，所以无脑 CDQ 分治就可了。

```cpp
#include<stdio.h>
#include<algorithm>
#include<cassert>
using namespace std;

typedef long long ll;

inline int read(){
    int x=0,flag=1; char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') flag=0;c=getchar();}
    while(c>='0'&&c<='9'){x=(x<<1)+(x<<3)+c-48;c=getchar();}
    return flag? x:-x;
}

const int N=2e5+7;

struct Seg{
    int l,r,dp;
}a[N];

int s[N],c[N],n;

inline bool Cmp1(const Seg &X,const Seg &Y){return X.r<Y.r;}
inline bool Cmp2(const Seg &X,const Seg &Y){return X.l<Y.l;}

inline int lowbit(int x){return -x&x;}
inline void add(int x,int v){while(x<=n) c[x]=max(c[x],v),x+=lowbit(x);}
inline int query(int x){int ret=-n;while(x)ret=max(ret,c[x]),x-=lowbit(x);return ret;}
inline void Clear(int x){while(x<=n)c[x]=-n,x+=lowbit(x);}

void CDQ(int lf,int rf){
    if(lf==rf) return ;
    int mid=(lf+rf)>>1; CDQ(lf,mid);
    sort(a+mid+1,a+rf+1,Cmp2);
    for(int i=mid+1,ret=0,j=lf;i<=rf;i++){
        while(j<=mid&&a[j].r<=a[i].l)
            ret=max(ret,a[j].dp),j++;
        a[i].dp=max(a[i].dp,ret+s[a[i].r]-s[a[i].l]);
    }
    sort(a+lf,a+mid+1,Cmp1); int j=mid;
    for(int i=rf;i>mid;i--){
        while(j>=lf&&a[j].r>a[i].l)
            add(a[j].l+1,a[j].dp-s[a[j].r]),j--;
        a[i].dp=max(a[i].dp,query(a[i].l)+s[a[i].r]);
    }
    for(int i=mid;i>j;i--) Clear(a[i].l+1);
    sort(a+mid+1,a+rf+1,Cmp1);
    CDQ(mid+1,rf);
}

int main(){
    n=read(); int ans=0;
    for(int i=1,x;i<=n;i++)
        s[i]=((x=read())? 1:-1)+s[i-1],ans+=x;
    int m=read();
    for(int i=1;i<=n;i++) c[i]=-n;
    for(int i=1;i<=m;i++)
        a[i].l=read()-1,a[i].r=read(),a[i].dp=-n;
    a[++m]=(Seg){0,0,0},sort(a+1,a+1+m,Cmp1),CDQ(1,m);
    int ret=0; for(int i=1;i<=m;i++) ret=max(ret,a[i].dp);
    printf("%d",ans-ret);
}
```

---

### 题解 6：题解：AT_arc085_d [ARC085F] NRE

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-18 13:17
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/mfiulrc5

nfls d8t1.

只会签到的 every day。垫底的 every day。

---

考虑通过对贡献的转化强行使得被盖成 $\texttt1$ 的位置不参与贡献的计算。

考虑到 $\texttt1$ 产生贡献的时候必然有对应位是 $\texttt0$，我们不妨把对应位 $\texttt0$ 的全部记录贡献，于是这样就变成了如果对应位 $\texttt0$ 面向这里不产生贡献，那么获得 $1$ 个负贡献。

这样通过类似容斥的做法就成功把贡献全部变成来自 $\texttt0$ 的，脑筋急转弯的部分到此结束。

这个时候就好 dp 很多，变成我们可以禁用掉一些点，然后把剩下的点按位匹配算贡献。

定义 $dp_{x,1}$ 表示第 $x$ 位必选，然后可以获得的最优贡献。

考虑一个禁用区间应该在什么时候加入考虑，显然的如果目前从左向右 dp 的端点还没有移出这个区间的范围，那么考虑这个区间来转移一定会把当前考虑的这个点给禁用掉，这样就很难受，所以我们把所有区间都放在当前点刚好超出右端点的时候来加入考虑。

转移 $dp_{i,1}$ 就直接对每个刚在上一格结尾的区间，在其开头之前的那个点的 $dp_{j,0/1}$ 取 $\min$ 转移就是了。其中 $dp_{x,0}$ 表示第 $x$ 位不选的贡献。

那么你要转移 $dp_{i,0}$ 咋处理呢？

显然的对于每次加入禁用区间的时候，整个区间内的所有点都要从区间头的前一格转移过来，所以用一个区间取 $\min$ 区间求 $\min$ 的线段树维护即可。

时间复杂度 $O(n\log n)$。看我狂暴饭堂 3h 糖死你们！！1

```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 200005
struct seg_tr{
    int tr[(N<<2)+5],lz[(N<<2)+5];
    void pushup(int x){
        tr[x]=min(tr[x<<1],tr[(x<<1)+1]);
    }
    void build(int u,int l,int r){
        tr[u]=1e9;
        lz[u]=1e9;
        if(l==r)return;
        int mid=(l+r)>>1;
        build(u<<1,l,mid);
        build((u<<1)+1,mid+1,r);
        pushup(u);
    }
    void pushdown(int x,int l,int r){
        int mid=(l+r)>>1;
        tr[x<<1]=min(lz[x],tr[x<<1]);
        tr[x<<1|1]=min(lz[x],tr[x<<1|1]);
        lz[x<<1]=min(lz[x],lz[x<<1]);
        lz[x<<1|1]=min(lz[x],lz[x<<1|1]);
        lz[x]=1e9;
    }
    void upd(int u,int l,int r,int L,int R,int x){
        if(L<=l&&r<=R){
            tr[u]=min(tr[u],x);
            lz[u]=min(lz[u],x);
            return;
        }
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        if(L<=mid)upd(u<<1,l,mid,L,R,x);
        if(R>mid)upd((u<<1)+1,mid+1,r,L,R,x);
        pushup(u);
    }
    int qry(int u,int l,int r,int L,int R){
        if(L==0&&R==0)return 0;
        if(L<=l&&r<=R)return tr[u];
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        int ans=1e9;
        if(mid>=L)ans=min(ans,qry(u<<1,l,mid,L,R));
        if(mid<R)ans=min(ans,qry((u<<1)+1,mid+1,r,L,R));
        return ans;
    }
}tr;
int a[200005];
vector<int>ve[200005];
int dp[200005];
int ans;
int main(){
    // freopen("cover.in","r",stdin);
    // freopen("cover.out","w",stdout);
    int n;
    cin>>n;
    tr.build(1,1,n);
    for(int i=1;i<=n;i++)
    cin>>a[i],ans+=a[i]==0;
    int q;
    cin>>q;
    while(q--){
        int u,v;
        cin>>u>>v;
        ve[v+1].push_back(u-1);
    }
    for(int i=1;i<=n+1;i++){
        for(int j:ve[i])
        tr.upd(1,1,n,j+1,i-1,min(tr.qry(1,1,n,j,j),dp[j]));
        dp[i]=dp[i-1];
        for(int j:ve[i])
        dp[i]=min({dp[i],dp[j],tr.qry(1,1,n,j,j)});
        if(i==n+1)break;
        if(a[i]==0)dp[i]--;
        else dp[i]++;
    }
    cout<<dp[n+1]+ans;
    return 0;
}
// 去了就会被杀。

// 应该有提醒民众注意即使被她诱惑，也绝对不能过去才对。
// 分明如此。

//「……他究竟为什么跑去洋馆？」

// 商人特地前往谣言中有危险的地点，令人百思不解。
// 我感到一股难以抹灭的违和感。
```

---

### 题解 7：题解：AT_arc085_d [ARC085F] NRE

- 作者：___Fengwenjie1___（UID 1850927）
- 发布时间：2026-10-01 14:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tk9d67yl

挑战题解区最没细节、最好调做法。

~~谁懂一遍过，根本没 debug 的爽感。~~

## 说明

- 下标从 $1$ 开始。

## 题意

> [AT_arc085_d [ARC085F] NRE](https://www.luogu.com.cn/problem/AT_arc085_d)
> 
> 你有两个长度为 $n$ 的数组 $a, b$，其中 $a$ 初始全 $0$ ，$b$ 是给定的由 $0$ 和 $1$ 组成的数组。
> 
> 你还有 $q$ 种操作，每种操作形如一个区间 $[l,r]$，表示将 $a$ 数组的 $[l,r]$ 区间内的值全部赋为 $1$。
> 
> 请通过执行 $q$ 种操作中的若干种，最小化满足 $a_i \ne b_i$ 的位置个数。
> 
> $$1 \le n,q \le 2 \times 10^5$$

## 思路

首先，$a_i\ne b_i$ 很别扭，转化为让 $a_i=b_i$ 的位置数量最大化。

一眼看不出什么贪心，所以直接 DP。

设 $b$ 的前 $i$ 个位置中，为 $0$ 的数量为 $sum_{i,0}$，为 $1$ 的数量为 $sum_{i,1}$。

先考虑，如果我们把一段全 $0$ 的区间 $[l,r]$ 全部赋成 $1$，会对答案产生多少贡献（设为 $\operatorname{cal}(l,r)$）？

- 所有 $b$ 中为 $0$ 的位置失去贡献，所以减掉 $(sum_{r,0}-sum_{l-1,0})$。
- 所有 $b$ 中为 $1$ 的位置获得贡献，所以加上 $(sum_{r,1}-sum_{l-1,1})$。

如果设 $dif_i=sum_{i,1}-sum_{i,0}$，则贡献为 $\operatorname{cal}(l,r)=dif_r-dif_{l-1}$。

好了，知道这个，我们就可以开始 DP 了。如果我们设 $dp_i$ 为：

:::align{center}

决策完前 $i$ 个操作，必选 $i$，且**右端点最大值**在区间 $i$ 取到，此时 $a_k=b_k$ 的 $k$ 数量的最大值。

:::

初始时没有应用任何操作，全部是 $0$，所以 $dp_0=sum_{n,0}$。

考虑如何加入一个操作，由于要无后效性，所以我们肯定是考虑按某一维排序。

- 若按右端点升序，则你当前的左端点伸到左边去，不能确定前面的覆盖情况。
- 若按左端点升序，则可以分成三种情况考虑。

---

假设我们要计算 $dp_j$ 对 $dp_i$ 的贡献，由于我们已经对 $l$ 排好序，所以对 $j$ 的右端点可以分成三种情况：

情况 1：$r_j\in[0,l_i)$

此时两个区间完全不重叠，新贡献就是 $\operatorname{cal}(l_i,r_i)$，所以 $dp_i\gets dp_j+\operatorname{cal}(l_i,r_i)$。

情况 2：$r_j\in[l_i,r_i]$

此时区间 $j$ 的右端点已经伸进区间 $i$ 里面了。

这个时候就不能再算 $[l_i,r_j]$ 的贡献了，所以 $dp_i\gets dp_j+\operatorname{cal}(r_j+1,r_i)$。

情况 3：$r_j\in(r_i,n]$

此时区间 $j$ 的右端点已经伸到区间 $i$ 的右边去了。

这时候，按照我们的定义“最大的右端点在区间 $i$ 取到”，$dp_j$ **不能**对 $dp_i$ 有贡献。

---

好的，那我们看看怎么维护。

既然后面的分讨要看右端点，那一个单纯的想法就是把得到的 $dp$ 值放在右端点的位置，然后区间查询。

如果我们设 $tree_i$ 为当前所有区间右端点在 $i$ 上的 $dp$ 最大值，线段树维护。

比如说，我刚处理完一个区间 $[x,y]$，我就让 $tree_y$ 和得到的 $dp$ 值比个 $\max$。

因为 $\operatorname{cal}(l_i,r_i)$ 为定值，第一种情况的贡献就能很快解决：

$$dp_i\gets \left(\max_{k=0}^{l_i-1}tree_k\right)+\operatorname{cal}(l_i,r_i)$$

那第二种情况如何解决呢？我们把式子拆开看看：

$$dp_j+\operatorname{cal}(r_j+1,r_i)=dp_j+dif_{r_i}-dif_{r_j}=(dp_j-dif_{r_j})+dif_{r_i}$$

括号外的是定值，并且括号里的也只和 $j$ 有关，所以我们再维护一个线段树 $tree'$，值为 $(dp_j-dif_{r_j})$ 的最大值。

于是：

$$dp_i\gets \left(\max_{k=l_i}^{r_i}tree'_k\right)+dif_{r_i}$$

所以这样就做完了。

注意 $0$ 的边界问题即可。

## 代码

常数不算大，跑了 100ms。

代码中将 $tree$ 命名为 `tree1`，将 $tree'$ 命名为 `tree2`。

```cpp line-numbers
static constexpr int MAXN = (int)(2e5) + 10;
static constexpr int MAXM = (int)(2e5) + 10;

int n, m; int il[MAXN];
pr opt[MAXM]; int sum0, sum1, dif[MAXN];

struct SGT {
	struct Node {
		int val;
		Node() : val(-inf) {}
	}; vector<Node> t;
	
	#define ls(p) (p << 1)
	#define rs(p) (p << 1 | 1)
	void init(int n) {
		t.resize(4 * n + 100);
	}
	inline void pushup(int p) {
		t[p].val = max(t[ls(p)].val, t[rs(p)].val);
	}
	void point(int p, int l, int r, int id, int x) {
//		cout << "point:" << l << ' ' << r << '\n';
		if (l == r) return cmax(t[p].val, x), void();
		int mid = (l + r >> 1);
		if (id <= mid) point(ls(p), l, mid, id, x);
		else point(rs(p), mid + 1, r, id, x); pushup(p);
	}
	int query(int p, int l, int r, int ql, int qr) {
//		cout << "query:" << l << ' ' << r << '\n';
//		cout << "ql=" << ql << ' ' << "qr=" << qr << '\n';
		if (ql <= l && r <= qr) return t[p].val;
		int mid = (l + r >> 1), res = -inf;
		if (ql <= mid) cmax(res, query(ls(p), l, mid, ql, qr));
		if (qr > mid) cmax(res, query(rs(p), mid + 1, r, ql, qr)); return res;
	}
};

SGT tree1, tree2;

signed main() {
	std::ios::sync_with_stdio(false);
	cin.tie(nullptr), cout.tie(nullptr);
	
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> il[i];
	for (int i = 1; i <= n; i++) {
		(il[i] == 0 ? sum0 : sum1)++;
		dif[i] = sum1 - sum0;
	}
	cin >> m;
	for (int i = 1; i <= m; i++)
		cin >> opt[i].fst >> opt[i].scd;
	std::sort(opt + 1, opt + m + 1);
	
	tree1.init(n), tree2.init(n);
	tree1.point(1, 0, n, 0, sum0);
	tree2.point(1, 0, n, 0, sum0);
	for (int i = 1; i <= m; i++) {
		int l = opt[i].fst, r = opt[i].scd;
		int res1 = tree1.query(1, 0, n, 0, l - 1);
		int res2 = tree2.query(1, 0, n, l, r);
		res1 += dif[r] - dif[l - 1], res2 += dif[r];
		int res = max(res1, res2);
		tree1.point(1, 0, n, r, res);
		tree2.point(1, 0, n, r, res - dif[r]);
	}
	
	int ans = 0;
	for (int i = 0; i <= n; i++)
		cmax(ans, tree1.query(1, 0, n, i, i));
	cout << n - ans << '\n';
	
	return 0;
}
```

---

### 题解 8：AT_arc085_d [ARC085F] 嗯啊咦

- 作者：BigRooster（UID 658293）
- 发布时间：2026-07-18 16:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k7j241ua

一道思路紫，但实现难度只有绿的题。

## 题意

有一个 01 序列和一个区间的集合，初始时另一个 01 序列为全 $0$，你可以选择集合的任意一个子集，对于该子集中的每个区间，将新序列的该下标区间覆盖 $1$，你要最小化新序列和原序列不同值的下标个数。

## 思路

我们可以做一些转化，首先把不同值变成相同值，然后发现初始时的贡献为原序列 $0$ 的个数，考虑刻画覆盖对答案造成的影响。

容易发现，对一个区间进行覆盖，会增加该区间 $1$ 个数的贡献，减少该区间 $0$ 个数的贡献。则可以再做一步转化，令每覆盖到一个 $1$ 就贡献 $+1$，覆盖到一个 $0$ 就贡献 $-1$，那么问题转化为选择若干个区间，使得它们的并集对应的贡献和最大。

考虑 DP，自然地，令 $f_i$ 表示决策完前 $i$ 个区间，且必须选择第 $i$ 个区间的最大贡献，则答案为 $n-p+\max f_i$，其中 $p$ 为初始答案。但在此之前，我们必然要将所有区间按照某种方式排序。

考虑转移，从 $f_j$ 转移向 $f_i$，由于是并集，我们自然地考察两个区间的关系：相离，相交和包含。对于相离，是好做的，直接令 $f_j+(s_{r_i}-s_{l_i})\to f_i$；对于相交，也不是特别难想，即令 $f_j+(s_{r_i}-s_{r_j})\to f_i$，这里有个伏笔，等会再讲；最后想一下包含，发现有点麻烦，因为包含会导致 $l_j<l_i$ 的 $j$ 最终影响到 $r_j>r_i$，使我们无法判断 $i$ 对应区间的后方是否还有被覆盖的点。但我们反过来想，我们真的有必要考虑被包含的区间吗？发现没有必要，因为如果想从大区间转移到小区间，小区间没有产生任何新贡献，而如果选择小区间更优，我们也不需要管大区间。换句话说，**对于一些包含的区间，总有一个区间的 $f$ 满足仅考虑相交和包含即为最优解**，这即为本题 Key Observation。

转移方式梳理完了，接下来就是处理转移条件的偏序规则。发现如果按照左端点 $l$ 排序，则 $j\to i$ 相离为 $r_j<l_i$，相交为 $l_i\leq r_j\leq r_i$，这些不等式中与 $j$ 有关的量只有 $r$，且转移范围都是区间，所以直接上线段树即可。具体地，在 $r_i$ 位置插入 $f_i$，查询分别为 $[1,l_i-1]$ 和 $[l_i,r_i]$。

时间复杂度 $O(n\log n)$。

:::info[代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
vector<int>a;
vector<pair<int,int>>q;
vector<int>f;
int ori,res;
int val[3200010]={-1000000000};
int ch[3200010][2];
int rt1,rt2,id;
void insert(int &p,int l,int r,int i,int x)
{
    if(!p) p=++id;
    if(l==r)
    {
        val[p]=x;
        return;
    }
    int mid=(l+r)>>1;
    if(i<=mid) insert(ch[p][0],l,mid,i,x);
    else insert(ch[p][1],mid+1,r,i,x);
    val[p]=max(val[ch[p][0]],val[ch[p][1]]);
}
vector<int>qrs;
void extract(int p,int l,int r,int lx,int rx)
{
    if(!p) return;
    if(lx<=l&&r<=rx)
    {
        qrs.push_back(p);
        return;
    }
    int mid=(l+r)>>1;
    if(lx<=mid) extract(ch[p][0],l,mid,lx,rx);
    if(rx>mid) extract(ch[p][1],mid+1,r,lx,rx);
}
int query(int p,int l,int r,int lx,int rx)
{
    qrs.clear();
    extract(p,l,r,lx,rx);
    int ans=-2000000000;
    for(auto it:qrs) ans=max(ans,val[it]);
    return ans;
}
main()
{
    cin>>n;
    a.resize(n+1,0);
    for(int i=1;i<=n;i++) cin>>a[i],ori+=(!a[i]),a[i]=(a[i]==1?1:-1),a[i]+=a[i-1];
    cin>>m;
    q.resize(m+1,{0,0});
    f.resize(m+1,0);
    for(int i=1,u,v;i<=m;i++)
        cin>>u>>v,q[i]={u,v};
    sort(q.begin()+1,q.end(),[](const pair<int,int>&x,const pair<int,int>&y)
    {
        return x.first<y.first||(x.first==y.first&&x.second>y.second);
    });
    for(int i=1;i<=m;i++)
    {
        int l=q[i].first,r=q[i].second;
        f[i]=a[r]-a[l-1];
        // for(int j=1;j<i;j++)朴素转移
        // {
        //     int lx=q[j].first,rx=q[j].second;
        //     if(lx<l&&r<rx) continue;
        //     if(l<lx&&rx<r) continue;
        //     if(rx<l) f[i]=max(f[i],f[j]+a[r]-a[l-1]);
        //     else f[i]=max(f[i],f[j]+a[r]-a[rx]);
        // }
        if(l!=1) f[i]=max(f[i],query(rt1,1,n,1,l-1)+a[r]-a[l-1]);
        f[i]=max(f[i],query(rt2,1,n,l,r)+a[r]);
        insert(rt1,1,n,r,f[i]);
        insert(rt2,1,n,r,f[i]-a[r]);
        res=max(res,f[i]);
    }
    cout<<n-(ori+res);
}
```

:::

---

### 题解 9：题解：AT_arc085_d [ARC085F] NRE

- 作者：_Frommyvalleyuphard_（UID 957205）
- 发布时间：2026-09-30 12:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eciqhi22

一个比较简单的线段树优化动态规划。

首先，考虑 $O(n^2)$ 做法，我们先给所有操作的左端点进行排序，然后我们可以设 $dp_{a,b}$ 表示，操作的左边最小已经是 $a$ （如果没有为 $a$ 没关系，但是肯定没有一个操作的左边 $<a$），且右边已经覆盖到了 $b$ （可以知道，$\ge a$ 的块满足单调性），每次我们先进行 $dp_{a,b}=dp_{a-1,b}$，如果有线段的操作，那么$dp_{l_i,r_i}=\max_{j={l_i}}^{r_i} dp_{l_i,j}+\sum_{k=j}^{l_i} p_k$。最后还要清理掉残留的 $dp_{a-1,a-1}$，也就是 $dp_{a,a}=\max(dp_{a,a},dp_{a,a-1})$。

这个方式，我们可以通过滚动数组和前缀和得到以下的 $O(n^2)$ 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int dp[500005],dpr[500005],n,m,x,y,b[500005],fr[500005];vector<int> ls[500005];
int main(){
	cin>>n;n++;
	for(int j=1;j<n;j++){
		cin>>b[j];fr[j]=fr[j-1]+b[j];
	}
	for(int j=0;j<n;j++){
	    dpr[j]=fr[n-1]-fr[j];
	}
	cin>>m;
	for(int j=0;j<m;j++){
		cin>>x>>y;ls[x].push_back(y); 
	}
	for(int j=1;j<n;j++){
		for(int k=0;k<ls[j].size();k++){
			for(int l=j-1;l<ls[j][k];l++){
				dpr[ls[j][k]]=max(dpr[ls[j][k]],dpr[l]);
			}
			dp[ls[j][k]]=max(dp[ls[j][k]],dpr[ls[j][k]]-fr[n-1]+fr[ls[j][k]]);
		}
		dp[j]=max(dp[j],dp[j-1]+1-b[j]);dpr[j]=max(dpr[j],dp[j]+fr[n-1]-fr[j]);
	}
	cout<<n-1-dp[n-1];
}
```

之后，我们考虑优化，可以直接单点加，区间查最大值进行线段树优化，得到 $O(n \log n)$ 做法：

```cpp
#include<bits/stdc++.h>
using namespace std;
int dp[500005],tr[2000005],n,m,x,y,b[500005],fr[500005];vector<int> ls[500005];
void ad(int l,int r,int a,int dd,int pp){
	if(l>dd||r<dd){
		return ;
	}
	if(l==dd&&r==dd){
		tr[a]=max(tr[a],pp);
	}else{
		ad(l,(l+r)/2,2*a,dd,pp);ad((l+r)/2+1,r,2*a+1,dd,pp);
		tr[a]=max(tr[2*a],tr[2*a+1]);
	}
}
int ma(int l,int r,int a,int qa,int qb){
	if(l>qb||r<qa){
		return 0;
	}
	if(l>=qa&&r<=qb){
		return tr[a];
	}else{
		return max(ma(l,(l+r)/2,2*a,qa,qb),ma((l+r)/2+1,r,2*a+1,qa,qb));
	}
}
int main(){
	cin>>n;n++;
	for(int j=1;j<n;j++){
		cin>>b[j];fr[j]=fr[j-1]+b[j];
	}
	for(int j=0;j<n;j++){
		ad(0,n-1,1,j,fr[n-1]-fr[j]);
	}
	cin>>m;
	for(int j=0;j<m;j++){
		cin>>x>>y;ls[x].push_back(y); 
	}
	for(int j=1;j<n;j++){
		for(int k=0;k<ls[j].size();k++){
			int bg=ma(0,n-1,1,j-1,ls[j][k]-1);ad(0,n-1,1,ls[j][k],bg);
			dp[ls[j][k]]=max(dp[ls[j][k]],ma(0,n-1,1,ls[j][k],ls[j][k])-fr[n-1]+fr[ls[j][k]]);
		}
		dp[j]=max(dp[j],dp[j-1]+1-b[j]);ad(0,n-1,1,j,dp[j]+fr[n-1]-fr[j]);
	}
	cout<<n-1-dp[n-1];
}//AC
```

---

### 题解 10：题解：AT_arc085_d [ARC085F] NRE

- 作者：highkj（UID 381053）
- 发布时间：2024-10-22 16:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/12cg0p4y

# 前言
一道比较典的题目。
# 思路
首先可以考虑 dp，但是我们发现如果区间不排序将会有后效性所以考虑将区间按右端点排序，然后我们定义 $f_i$ 表示现在选到了第 $i$ 个区间第 $i$ 个必选的 $\sum (a_i=b_i)$ 的最大值（题目求的是不等于的最小值，转换一下就是这个），考虑转移，发现要分情况，下文都将上一个选的区间定义为 $j$。

- 当 $i$ 与 $j$ 区间包含时，我们发现 $j$ 的存在并没有意义所以无需转移。
- 当 $i$ 与 $j$ 无交集时，$f_i=f_j+sum_{1,r_i}-sum_{1,l_i-1}+sum_{0,l_{i}-1}-sum_{0,r_j}$，此时的条件为 $r_j<l_i$，柿子中的 $sum_{i,j}$ 表示在 $1\sim j$ 中 $b_x=i$ 的 $x$ 的数量。
- 当 $i$ 与 $j$ 有交集时，$f_{i}=f_j+sum_{1,r_i}-sum_{1,r_j}$ 此时的条件为 $l_j<l_i\leq r_j\leq r_i$。

上述过程用暴力实现是 $n^2$ 的所以考虑优化，我们发现后两种情况分别是二维偏序和三维偏序，所以考虑直接用 cdq 去维护。

注：此 cdq 的 $mid+1\sim r$ 这一段区间必须要在 $l\sim r$ 中不在同一边的答案已经求过之后再去递归，不然后面的前一段都没有值，无法转移。还要注意初始将树状数组中的最大值都赋为极小的。
# 代码
```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
#include <ext/rope>
using namespace __gnu_pbds;
using namespace std;
#define pb push_back
#define rep(i,x,y) for(register int i=x;i<=y;i++)
#define rep1(i,x,y) for(register int i=x;i>=y;--i)
#define int long long
#define fire signed
#define il inline
template<class T> il void print(T x) {
	if(x<0) printf("-"),x=-x;
	if (x > 9) print(x / 10);
	putchar(x % 10 + '0');
}
const int bufsize = 230005;
char buf[bufsize], *f1, *f2;
#define getchar() (f1 == f2 && (f2 = buf + fread(f1 = buf, 1, bufsize, stdin)) == buf? EOF: *f1++)
template<class T> il void in(T &x) {
    x = 0; char ch = getchar();
    int f = 1;
    while (ch < '0' || ch > '9') {if(ch=='-') f = -1; ch = getchar(); }
    while (ch >= '0' && ch <= '9') { x = (x << 3) + (x << 1) + (ch ^ 48); ch = getchar(); }
    x *= f;
}
int T=1;
const int N=2e5+10;
struct nodes{
	int l,r,f;
}s[N];
int tr[N];
bool cmp(nodes a,nodes b) {
	return a.r<b.r;
}
bool cmp1(nodes a,nodes b) {
	return a.l<b.l;
}
int b[N],sum[N],n,m,f[N],sum0[N];
int tt[N];
int lowbit(int x) {
	return x&-x;
}
void add(int x,int k) {
	for(;x<=n;x+=lowbit(x)) tt[x]=max(tt[x],k);
}
void modify(int x,int k) {
	for(;x<=n;x+=lowbit(x)) tr[x]=max(tr[x],k);
}
int Ans(int x) {
	int res=-INT_MAX;
	for(;x;x-=lowbit(x)) res=max(tr[x],res);
	return res;
}
int Ans1(int x) {
	int res=-INT_MAX;
	for(;x;x-=lowbit(x)) res=max(res,tt[x]);
	return res;
}
void clear1(int x,int k) {
	for(;x<=n;x+=lowbit(x)) tr[x]=k;
}
void clear(int x,int k) {
	for(;x<=n;x+=lowbit(x)) tt[x]=k;
}
void get(int l,int r) {
	if(l>=r) {
		if(l==r) s[l].f=max(s[l].f,sum[s[l].r]-sum[s[l].l-1]+sum0[s[l].l-1]);
		return;
	}
	int mid=l+r>>1;
	get(l,mid);
	sort(s+l,s+1+mid,cmp1);
	sort(s+mid+1,s+r+1,cmp1);
	rep(i,l,r) {
		if(i>=mid+1) s[i].f=max(s[i].f,Ans(s[i].l-1)+sum[s[i].r]-sum[s[i].l-1]+sum0[s[i].l-1]);
		if(i<=mid) modify(s[i].r,s[i].f-sum0[s[i].r]);
	}
	rep(i,l,mid) clear1(s[i].r,-INT_MAX);
	int j=l;
	rep(i,mid+1,r) {
		while(s[j].l<s[i].l&&j<=mid) {
			add(n-s[j].r+1,s[j].f-sum[s[j].r]);
			j++;
		}
		s[i].f=max(s[i].f,Ans1(n-s[i].l+1)+sum[s[i].r]);
	}
	rep(k,l,j-1) clear(n-s[k].r+1,-INT_MAX);
	sort(s+mid+1,s+r+1,cmp);
	get(mid+1,r);
}
void solve() {
	in(n);
	rep(i,1,n) in(b[i]);
	in(m);
	rep(i,1,m) in(s[i].l),in(s[i].r);
	sort(s+1,s+1+m,cmp);
	rep(i,1,n) sum[i]=sum[i-1]+(b[i]==1),sum0[i]=sum0[i-1]+(b[i]==0);
	rep(i,1,n) tr[i]=tt[i]=-INT_MAX;
	get(1,m);
	int res=sum0[n];
	rep(i,1,m) {
		res=max(res,s[i].f+sum0[n]-sum0[s[i].r]);
	}
	printf("%lld\n",n-res);
}
fire main() {
	while(T--) {
		solve();
	}
	return false;
}
```

---

### 题解 11：AtCoder Regular Contest 085 D

- 作者：RainFestival（UID 36957）
- 发布时间：2021-12-19 09:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e6ippdi2

$\rm unofficial~rating=\color{red} 3049$

我们首先把问题转化为选取一些操作后，$a_i=b_i$ 的 $i$ 数量最多。

**注意到操作的顺序是没有关系的**，所以我们可以按照我们喜欢的顺序考虑每一个操作。

**我们把操作按照 $r$ 从小到大进行排序**，依次考虑每一个操作。

记 $s(l,r)$ 为把 $[l,r]$ 这个区间的所有数字全部改成 $1$ 之后，对答案的贡献，如果 $l>r$ 那么 $s(l,r)=0$。

那么 $s(l,r)=b_l\dots r$ 中 $1$ 的个数 $-$ $0$ 的个数。利用前缀和优化，我们可以在 $\mathcal{O(1)}$ 的时间算出任意一个 $s(l,r)$ 的值。

我们记 $dp_i$ 的值为选取的线段中最后一条线段的右端点为 $i$ 的最大答案，$t_i$ 为选取最后一条线段为 $i$ 的最大答案。

记最终选取线段集合为 $S$，那么我们发现 $S$ 中的线段**不存在包含的情况**，只有相离与相交。

我们假设现在正在考虑线段 $i$，如果最优方案中，上一条选取线段为 $j$，那么我们分**两**种情况讨论：

+ $l_j\le r_j<l_i\le r_i$

这时候，线段 $j$ 对线段 $i$ 所包含的区间没有任何影响。于是我们不用关心 $j$ 是哪条线段，只用关心 $r_j<l_i$ 即可。

于是这一种情况的答案 $w_1=s(l_i,r_i)+\max\limits_{k=1}^{l_i-1}{dp_k}$。

我们记 $ps_i=\max\limits_{k=1}^{i}{dp_k}$，那么 $w_1=s(l_i,r_i)+ps_{l_i-1}$。

+ $l_j\le l_i\le r_j\le r_i$


这个时候，$r_i$ 的贡献就没有那么大了。它会受到 $j$ 的影响，具体来说，贡献为 $s(r_j+1,r_i)$。当 $r_i=r_j$ 时，可能出现 $j$ 包含 $i$。

所以，我们来看一看总贡献：

$w_2=\max\limits_{l_j\le l_i\le r_j< r_i} t_j+s(r_j+1,r_i)$

我们把式子拆开，得到

$w_2=s(1,s_i)+\max\limits_{1\le l_j\le l_i,l_i\le r_j\le r_i} t_j-s(1,r_j)$

前半部分只和 $i$ 有关，容易计算；

后半部分我们发现，如果 $(l_j,r_j)$ 这个点表示 $j$ 的话，那么符合条件的 $j$ 的对应的点 $(l_j,r_j)$ 在矩形 $(1\dots l_i,l_i\dots r_i)$，相当于在一个矩形中查询最值。由于第一维的左边界始终为 $1$，所以我们考虑用树状数组套线段树的方式解决这个问题。

至此，两种情况都解决了。

代码如下：

```cpp
#include<cstdio>
#include<algorithm>
#include<vector>
struct node
{
	int ls,rs,s;
};
node a[20000005];
int n,q,cnt=0,rt[200005];
void pushup(int k)
{
	a[k].s=-1000000000;
	if (a[k].ls) a[k].s=std::max(a[k].s,a[a[k].ls].s);
	if (a[k].rs) a[k].s=std::max(a[k].s,a[a[k].rs].s);
}
int qry(int &k,int x,int y,int l,int r)
{
	if (!k) return -1000000000;
	if (x<=l&&r<=y) return a[k].s;
	int mid=(l+r)/2,ans=-1000000000;
	if (x<=mid) ans=std::max(ans,qry(a[k].ls,x,y,l,mid));
	if (mid<y) ans=std::max(ans,qry(a[k].rs,x,y,mid+1,r));
	return ans;
}
void update(int &k,int x,int val,int l,int r)
{
	if (!k) k=++cnt,a[k].s=-1000000000;
	if (l==r) return a[k].s=std::max(a[k].s,val),void();
	int mid=(l+r)/2;
	if (x<=mid) update(a[k].ls,x,val,l,mid);
	if (mid<x) update(a[k].rs,x,val,mid+1,r);
	pushup(k);
}
std::vector<int> p;
int lowbit(int x){return x&(-x);}
void getask(int x)
{
	p.clear();
	for (;x>=1;x=x-lowbit(x)) p.push_back(x);
}
void getupd(int x)
{
	p.clear();
	for (;x<=n;x=x+lowbit(x)) p.push_back(x);
}
int ask(int id,int x,int y)
{
	getask(id);
	int ans=-1000000000;
	for (int i=0;i<(int)p.size();i++) ans=std::max(ans,qry(rt[p[i]],x,y,1,n));
	return ans;
}
void upd(int id,int x,int val)
{
	getupd(id);
	for (int i=0;i<(int)p.size();i++) update(rt[p[i]],x,val,1,n);
}
int f[200005],s[200005],dp[200005],ps[200005],ans=0;
struct query
{
	int l,r;
};
int cmp(query x,query y){return x.r<y.r;}
query qq[200005];
int calc(int x,int y)
{
	int d=s[y]-s[x-1],len=y-x+1;
	return 2*d-len;
}
int main()
{
	scanf("%d",&n);
	for (int i=1;i<=n;i++) scanf("%d",&f[i]),s[i]=s[i-1]+f[i];
	scanf("%d",&q);
	for (int i=1;i<=q;i++) scanf("%d%d",&qq[i].l,&qq[i].r);
	std::sort(qq+1,qq+q+1,cmp);
	ps[0]=dp[0]=n-s[n];
	int now=1;
	for (int i=1;i<=n;i++)
	{
		while (now<=q&&qq[now].r==i)
		{
			int x=qq[now].l,y=qq[now].r;
			int w1=ps[x-1]+calc(x,y);
			int w2=ask(x,x,y)+calc(1,y);
			int ss=std::max(w1,w2);
			upd(x,y,ss-calc(1,i));
			dp[i]=std::max(dp[i],ss);
			++now;
		}
		ps[i]=std::max(ps[i-1],dp[i]);
	}
	for (int i=0;i<=n;i++) ans=std::max(ans,dp[i]);
	printf("%d\n",n-ans);
	return 0;
}
```

用时 $\tt 73s$，花费 $\tt 205.93MB$ 内存，代码长度 $\tt 2.13KB$。

---

### 题解 12：题解：AT_arc085_d [ARC085F] NRE

- 作者：Tomwsc（UID 1418967）
- 发布时间：2026-09-30 15:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x0jbm1n3

写一个我的做法吧，感觉还是有一些小小的不同。

不妨转化一下题目要求的东西，答案便是总数减去相同位置的最大值。同时，我们可以考虑先求出 $\text{dis}(a, b)$，然后在加上操作产生的贡献即可求出最大相同位置。

考虑一下每个操作会产生的贡献。

- 如果一个操作将 $0\to 1$ 且 $b$ 中该位为 $0$，那么贡献为 $-1$。
- 如果一个操作将 $0\to 1$ 且 $b$ 中该位为 $1$，那么贡献为 $1$。

知道了这个以后，记贡献数组为 $s$，则每次操作产生的贡献便是：

$$
\sum_{i=l}^{r}s_i
$$

考虑一个 DP。设 $f_i$ 表示考虑了前 $i$ 位且某个操作以 $i$ 为结尾。

转移需要分讨一下，设当前枚举到操作 $[l_i, r_i]$：

- 若 $j\to i$，且 $r_j<l_i$，即区间不交。则直接取 $f_i\leftarrow \max\{f_j\}+\sum\limits_{k=l_i}^{r_i}s_k$。
- 若 $j\to i$，且 $l_j\le l_i\le r_j\le r_i$，即区间有交。则我们考虑维护 $s$ 的前缀和 $g$，转移可以写成 $f_i\leftarrow \max\{f_j-g_{r_j}\}+g_{r_i}$。
- 若 $j\to i$，且 $l_i\le l_j\le r_j\le r_i$，即区间包含。这里我们可以将其归类成第一种情况，因为执行完操作 $i$ 之后 $[l_j, r_j]$ 一定也被操作了。

这样便得到了一个 $\mathcal O(n^2+q)$ 的做法。考虑优化一下。

发现既然已经使用了前缀和，那么我们维护一下 $f_j-g_{r_j}$ 的 $\max$。考察区间有交的情况，发现 $j\to i$ 时有交当且仅当 $l_i\in[l_j, r_j]$。于是，我们每次只需要将 $[l_j, r_j]$ 对 $f_j-g_{r_j}$ 取 $\max$，然后每次单点查询 $l_i$ 即可。

用线段树、前缀 $\max$ 与前缀和维护，可以做到 $\mathcal O(n\log n+q)$。

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using uint = unsigned int;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

#define fi first
#define se second

#define rep(i, j, k) for (int i = (j); i < (k); i++)
#define rrep(i, j, k) for (int i = (j); i > (k); i--)
#define _rep(i, j, k, l) for (int i = (j); i < k; i += l)
#define _rrep(i, j, k, l) for (int i = (j); i > k; i -= l)
#define __rep(i, j, k) for (int i = (j); i <= (k); i++)
#define __rrep(i, j, k) for (int i = (j); i >= (k); i--)
#define ___rep(i, j, k, l) for (int i = (j); i <= k; i += l)
#define ___rrep(i, j, k, l) for (int i = (j); i >= k; i -= l) 

constexpr ll inf = (1ll << 62);
constexpr int N = 2e5 + 10;

template <typename T> void chkmax(T& a, T b) { a = max(a, b); }
template <typename T> void chkmin(T& a, T b) { a = min(a, b); }

template <typename Seg>
class SegmentTree {
private:
    struct Node {
        Seg sum, maxn, minn;
        Seg taga, tagm, tagc;
        bool has_cover;
        
        Node() : sum(0), maxn(0), minn(0), taga(0), tagm(1), tagc(-1e9), has_cover(false) {}
    };
    
    int n;
    vector<Node> tree;
    vector<Seg> arr;
    
    void pushup(int p) {
        tree[p].sum = tree[p << 1].sum + tree[p << 1 | 1].sum;
        tree[p].maxn = max(tree[p << 1].maxn, tree[p << 1 | 1].maxn);
        tree[p].minn = min(tree[p << 1].minn, tree[p << 1 | 1].minn);
    }
    
    void apply_cover(int p, int l, int r, Seg val) {
		chkmax(tree[p].maxn, val);
		chkmax(tree[p].tagc, val);
        tree[p].has_cover = true;
    }
    
    void apply_add(int p, int l, int r, Seg val) {
        tree[p].sum += val * (r - l + 1);
        tree[p].maxn += val;
        tree[p].minn += val;
        tree[p].taga += val;
    }
    
    void apply_mul(int p, int l, int r, Seg val) {
        tree[p].sum *= val;
        tree[p].maxn *= val;
        tree[p].minn *= val;
        tree[p].tagm *= val;
        tree[p].taga *= val;
    }
    
    void pushdown(int p, int l, int r) {
		int mid = l + r >> 1;
        if (tree[p].has_cover) {
            apply_cover(p << 1, l, mid, tree[p].tagc);
            apply_cover(p << 1 | 1, mid + 1, r, tree[p].tagc);
            tree[p].has_cover = false;
        }
    }
    
    void build(int p, int l, int r) {
        if (l == r) {
            tree[p].sum = tree[p].maxn = tree[p].minn = arr[l];
            return;
        }
        int mid = (l + r) >> 1;
        build(p << 1, l, mid);
        build(p << 1 | 1, mid + 1, r);
        pushup(p);
    }

public:
    SegmentTree(const vector<Seg>& nums) {
        n = nums.size();
        arr = nums;
        tree.resize(4 * n);
        build(1, 0, n - 1);
    }

    SegmentTree(int _n) {
        n = _n;
        tree.resize(4 * n);
    }
    
    void cover(int p, int l, int r, int ql, int qr, Seg val) {
        if (ql <= l && r <= qr) {
            apply_cover(p, l, r, val);
            return;
        }
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        if (ql <= mid) cover(p << 1, l, mid, ql, qr, val);
        if (qr > mid) cover(p << 1 | 1, mid + 1, r, ql, qr, val);
        pushup(p);
    }
    
    void add(int p, int l, int r, int ql, int qr, Seg val) {
        if (ql <= l && r <= qr) {
            apply_add(p, l, r, val);
            return;
        }
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        if (ql <= mid) add(p << 1, l, mid, ql, qr, val);
        if (qr > mid) add(p << 1 | 1, mid + 1, r, ql, qr, val);
        pushup(p);
    }
    
    void mul(int p, int l, int r, int ql, int qr, Seg val) {
        if (ql <= l && r <= qr) {
            apply_mul(p, l, r, val);
            return;
        }
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        if (ql <= mid) mul(p << 1, l, mid, ql, qr, val);
        if (qr > mid) mul(p << 1 | 1, mid + 1, r, ql, qr, val);
        pushup(p);
    }
    
    Seg sum(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tree[p].sum;
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        Seg res = 0;
        if (ql <= mid) res += sum(p << 1, l, mid, ql, qr);
        if (qr > mid) res += sum(p << 1 | 1, mid + 1, r, ql, qr);
        return res;
    }
    
    Seg maxn(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tree[p].maxn;
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        Seg res = numeric_limits<Seg>::min();
        if (ql <= mid) res = max(res, maxn(p << 1, l, mid, ql, qr));
        if (qr > mid) res = max(res, maxn(p << 1 | 1, mid + 1, r, ql, qr));
        return res;
    }
    
    Seg minn(int p, int l, int r, int ql, int qr) {
        if (ql <= l && r <= qr) return tree[p].minn;
        pushdown(p, l, r);
        int mid = (l + r) >> 1;
        Seg res = numeric_limits<Seg>::max();
        if (ql <= mid) res = min(res, minn(p << 1, l, mid, ql, qr));
        if (qr > mid) res = min(res, minn(p << 1 | 1, mid + 1, r, ql, qr));
        return res;
    }

    void clear_all(int l, int r, int p) {
        tree[p].sum = tree[p].maxn = tree[p].minn = tree[p].taga = tree[p].tagm = tree[p].tagc = tree[p].has_cover = 0;
        if (l == r) return;
        int mid = l + r >> 1;
        clear_all(l, mid, p << 1);
        clear_all(mid + 1, r, p << 1 | 1);
    }
    
    void range_cover(int l, int r, Seg val) { cover(1, 0, n - 1, l, r, val); }
    void range_add(int l, int r, Seg val) { add(1, 0, n - 1, l, r, val); }
    void range_mul(int l, int r, Seg val) { mul(1, 0, n - 1, l, r, val); }
    void clear() { clear_all(0, n - 1, 1); }
    Seg range_sum(int l, int r) { return sum(1, 0, n - 1, l, r); }
    Seg range_maxn(int l, int r) { return maxn(1, 0, n - 1, l, r); }
    Seg range_minn(int l, int r) { return minn(1, 0, n - 1, l, r); }
};

void solve() {
	int n;
	cin >> n;
	vector<int> b(n + 1), s(n + 1);
	int cnt = n;
	__rep(i, 1, n) {
		cin >> b[i];
		s[i] = s[i - 1] + (!b[i] ? -1 : 1);
		cnt -= b[i];
	}
    vector<int> init(n + 1, -1e9);
	SegmentTree<int> seg(init);
	vector<vector<int>> qry(n + 1);
	int q;
	cin >> q;
	while (q--) {
		int l, r;
		cin >> l >> r;
		qry[r].emplace_back(l);
	}

	auto get = [&](int l, int r) -> int {
		if (l > r) return 0;
		return s[r] - (!l ? 0 : s[l - 1]);
	};

	vector<int> f(n + 1), maxn(n + 1);
	__rep(i, 1, n) {
		for (auto j : qry[i]) {
			int cur = max(maxn[j - 1] + get(j, i), s[i] + seg.range_maxn(j, j));
			chkmax(f[i], cur);
            seg.range_cover(j, i, cur - s[i]);
		}
		maxn[i] = max(maxn[i - 1], f[i]);
	}
	cout << n - cnt - *max_element(f.begin(), f.end()) << "\n";
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 13：AT_arc085_d [ARC085F] NRE 题解

- 作者：_qzc（UID 953181）
- 发布时间：2026-08-30 14:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s86ldpje

可以想到是 dp，如果记状态 $f_i$ 考虑到第 $i$ 位最小的答案，可以写出代码：
::::info[代码]{open}
```cpp
cin >> n;
for (int i = 1;i <= n;i++) cin >> b[i], b[i] += b[i - 1];
cin >> q;
for (int i = 1, l, r;i <= q;i++) cin >> l >> r, se[r].emplace_back(l);
int mn = 0;
for (int i = 1;i <= n;i++) {
  f[i] = min(b[i], mn + b[i]);
  for (auto j : se[i])
    f[i] = min(f[i], f[j - 1] + (i - j + 1) - (b[i] - b[j - 1]));
  mn = min(mn, f[i] - b[i]);
}
cout << f[n] << "\n";
```
::::
大概的思路是对于每一条线段 $[l, r]$ 更新 $f_r$，由 $f_{l-1}$ 转移而来，或者是直接转移。但是很可惜这个思路是错的，上面的代码只会考虑所有线段不相交的情况，如果要做得话需要对状态添加更多的限制。

::::info[与下面基本等价（可以不看）]
但是我并不会，所以考虑换一个状态 $f_i$ 考虑强制选第 $i$ 条线段的最小答案（线段的顺序等会再说），从 $j$ 转移，考虑三种状态：相交、相离、包含。

+ 相离：$f_i = f_j + w_0(r_j + 1, l_i - 1) + w_1(l_i, r_i)$，意思就是 $i$ 和 $j$ 之间的 $0$ 的贡献加上线段 $i$ 覆盖为 $1$ 的贡献。
+ 相交：$f_i = f_j + w_1(r_j + 1, r_i)$，意思是相较于 $j$ 多覆盖为 $1$ 的地方的贡献。
+ 包含：转移式子较为复杂，但是如果说是包含的话，必然只选一条（两条都选就等价于只选长的那一条）。
::::

虽然已经可以把式子展开并优化了。进行一个小小的变化，由 $\sum [a_i \neq b_i]$ 最小变为 $\sum [a_i = b_i]$，并以最初全是 $0$ 作为基准，状态 $f_i$ 为必选 $i$ 相对于基准 $\sum [a_i = b_i]$ 最大可以变化多少。那么式子会变得简单（因为不需要考虑）。

+ 相离：$f_i = f_j + 2(b_{r_i} - b_{l_i - 1}) - (r_i - l_i + 1)$（$b$ 为 $1$ 的前缀和）。
+ 相交：$f_i = f_j + 2(b_{r_i} - b_{r_j}) - (r_i - r_j)$。
+ 包含：同上，要考虑怎么去掉。

可以把式子 $j$ 相关的东西放在一起，由于还要考虑三种关系，所以丢到线段树里维护，具体地，将所有线段按照左端点升序排序（注意左端点相同要按右端点降序，为了方便处理包含），线段树维护右端点为 $i$ 的最大值，那么相离就是查询 $[0, l_i-1]$，相交就是查询 $[l_i,r_i]$，由于排序的方式，这样正好可以将包含的给去掉（画一下就知道了）。

::::success[代码]{open}
```cpp
#include <bits/stdc++.h>
#define lc (rt << 1)
#define rc (rt << 1 | 1)
#define mid (l + r >> 1)
using namespace std;

const int N = 2e5 + 10;
int n, q, b[N], f[N], ans;
struct node { int l, r; } a[N];
struct SGT {
	int d[N * 4];
	void init() { memset(d, 0xc0, sizeof(d)); }
	void update(int rt, int l, int r, int x, int y) {
		if (l == r) {
			d[rt] = max(d[rt], y);
			return ;
		}
		if (x <= mid) update(lc, l, mid, x, y);
		else update(rc, mid + 1, r, x, y);
		d[rt] = max(d[lc], d[rc]);
	}
	int query(int rt, int l, int r, int x, int y) {
		if (y < l || x > r) return 0xc0c0c0c0;
		if (x <= l && r <= y) return d[rt];
		return max(query(lc, l, mid, x, y), query(rc, mid + 1, r, x, y));
	}
} tr1, tr2; // 两种转移的式子不同，要用两个维护
int main() {
	freopen("cover.in", "r", stdin);
	freopen("cover.out", "w", stdout);
	ios::sync_with_stdio(false);
	cin.tie(nullptr); cout.tie(nullptr);

	cin >> n;
	for (int i = 1;i <= n;i++) cin >> b[i], b[i] += b[i - 1];
	cin >> q;
	for (int i = 1;i <= q;i++) cin >> a[i].l >> a[i].r;
	sort(a + 1, a + 1 + q, [](const node &a, const node &b) { return a.l == b.l ? a.r > b.r : a.l < b.l; });
	// 初始化，注意要把 0 放进去
	tr1.init(), tr2.init(); tr1.update(1, 0, n, 0, 0), tr2.update(1, 0, n, 0, 0);
	for (int i = 1;i <= q;i++) {
		int x = tr1.query(1, 0, n, 0, a[i].l - 1) + 2 * (b[a[i].r] - b[a[i].l - 1]) - (a[i].r - a[i].l + 1);
		int y = tr2.query(1, 0, n, a[i].l, a[i].r) + 2 * b[a[i].r] - a[i].r;
		f[i] = max(x, y);
		tr1.update(1, 0, n, a[i].r, f[i]), tr2.update(1, 0, n, a[i].r, f[i] - 2 * b[a[i].r] + a[i].r);
	}
	for (int i = 1;i <= q;i++) ans = max(ans, f[i]);
	cout << (b[n] - ans) << "\n";
	return 0;
}
/*
转化为相同的最多，初始即为0的个数。
f[i]必选i，最多增大多少（相对于初始）
         -------
-----
f[i] = f[j] + 2 * (b[r[i]] - b[l[i] - 1]) - (r[i] - l[i] + 1)

       ----------
------------
f[i] = f[j] + 2 * (b[r[i]] - b[r[j]]) - (r[i] - r[j])
	 = f[j] - 2 * b[r[j]] + r[j] + 2 * b[r[i]] - r[i]

--------------
  -------
包含的两个必然只选一个即可

按左端点升序排序，线段树下标用右端点即可
*/
```
::::

---

### 题解 14：题解：AT_arc085_d [ARC085F] NRE

- 作者：CMWabc123（UID 1260931）
- 发布时间：2026-07-18 22:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ooa4lmmy

[题目传送门](https://www.luogu.com.cn/problem/AT_arc085_d)

令 $c_i$ 在 $b_i=0$ 时为 $1$，$b_i=1$ 是为 $-1$。

那么最终的答案为 $\sum_{i=1}^{n} b_i+\sum_{i\in S}c_i$，其中 $S$ 为被选中的区间。

令 $s_i=\sum_{j=1}^{i}c_j$，$dp_i$ 表示 $S$ 中最右边被覆盖到的点为 $i$ 时的 $\min{\sum c_j}$。

对于一个区间 $[l,r]$，如果上一个被覆盖到的点为 $j$，那么转移方程为：

$$
dp_i=\min_j(dp_j+(s_i-s_{j}))
$$

注意到 $s_i$ 可以提出来。

$$
dp_i=s_i+\min_j(dp_j-s_j)
$$

那么就是要维护 $dp_j-s_j$ 的最小值。线段树即可。

:::info[代码]
```cpp
//#include <bits/stdc++.h>
//using namespace std;
//const int N=2e5+10;
//int n,q;
//int a[N],b[N],s[N];
//struct node {
//	int l,r;
//} ask[N];
//int ans=1e9;
//int main() {
//	freopen("cover.in","r",stdin);
//	freopen("cover.out","w",stdout);
//	cin>>n;
//	for(int i=1; i<=n; i++)cin>>b[i];
//	cin>>q;
//	for(int i=1; i<=q; i++)cin>>ask[i].l>>ask[i].r;
//	if(n<=25) {
//		for(int mask=0; mask<(1<<n); mask++) {
//			int cnt=0;
//			for(int i=1; i<=n; i++)a[i]=0;
//			for(int i=0; i<n; i++) {
//				if(mask&(1<<i)) {
//					for(int j=ask[i+1].l; j<=ask[i+1].r; j++) {
//						a[j]=1;
//					}
//				}
//			}
//			for(int i=1; i<=n; i++) {
//				cnt+=a[i]!=b[i];
//			}
//			ans=min(ans,cnt);
//		}
//		cout<<ans;
//	} else {
//		for(int i=1; i<=n; i++)s[i]=s[i-1]+b[i];
//		for(int i=1; i<=q; i++) {
//			int x=ask[i].r-ask[i].l+1,y=s[ask[i].r]-s[ask[i].l-1];
//			if(2*y>x) {
//				for(int j=ask[i].l; j<=ask[i].r; j++) {
//					a[j]=1;
//				}
//			}
//		}
//		int cnt=0;
//		for(int i=1; i<=n; i++) {
//			cnt+=a[i]!=b[i];
//		}
//		cout<<cnt;
//	}
//	return 0;
//}
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+10;
const ll INF=0x3f3f3f3f3f3f3f3f;
int n,q;
int b[N],c[N],s[N];
int sum;
vector<int>v[N];
ll ans,w;
struct ASK {
	int l,r;
} ask[N];
struct node {
	ll minn;
	node(ll x=INF):minn(x) {}
	static void pushup(node &p,const node &l,const node &r) {
		p.minn=min(l.minn,r.minn);
	}
};
template<class T>
struct SGT {
	int n;
	T tr[N<<2];
	void init(int n_) {
		n=n_;
		build(1,1,n);
	}
	int ls(int p) {
		return p<<1;
	}
	int rs(int p) {
		return p<<1|1;
	}
	void build(int p,int l,int r) {
		if(l==r) {
			tr[p]=T(INF);
			return;
		}
		int mid=(l+r)>>1;
		build(ls(p),l,mid);
		build(rs(p),mid+1,r);
		T::pushup(tr[p],tr[ls(p)],tr[rs(p)]);
	}
	void update(int P,const T&d) {
		update(1,1,n,P,d);
	}
	void update(int p,int l,int r,int P,const T&d) {
		if(l==r) {
			tr[p].minn=min(tr[p].minn,d.minn);
			return;
		}
		int mid=(l+r)>>1;
		if(P<=mid)update(ls(p),l,mid,P,d);
		else update(rs(p),mid+1,r,P,d);
		T::pushup(tr[p],tr[ls(p)],tr[rs(p)]);
	}
	T query(int l,int r) {
		return query(1,1,n,l,r);
	}
	T query(int p,int l,int r,int L,int R) {
		if(L<=l&&r<=R)return tr[p];
		int mid=(l+r)>>1;
		if(R<=mid)return query(ls(p),l,mid,L,R);
		if(L>mid)return query(rs(p),mid+1,r,L,R);
		T ans;
		T::pushup(ans,query(ls(p),l,mid,L,R),query(rs(p),mid+1,r,L,R));
		return ans;
	}
};
SGT<node>sgt;
int main() {
	//freopen("cover.in","r",stdin);
	//freopen("cover.out","w",stdout);
	cin>>n;
	for(int i=1; i<=n; i++) {
		cin>>b[i];
		sum+=b[i];
		if(b[i]==0)c[i]=1;
		else c[i]=-1;
		s[i]=s[i-1]+c[i];
	}
	cin>>q;
	for(int i=1; i<=q; i++) {
		cin>>ask[i].l>>ask[i].r;
		v[ask[i].r].push_back(ask[i].l);
	}
	sgt.init(n+1);
	sgt.update(1,node(0));
	for(int i=1; i<=n; i++) {
		w=INF;
		for(int l:v[i]) {
			ll k=sgt.query(l,i).minn;
			if(k<INF/2)w=min(w,s[i]+k);
		}
		if(w<INF/2) {
			ans=min(ans,w);
			sgt.update(i+1,node(w-s[i]));
		}
	}
	cout<<sum+ans;
	return 0;
}
```
:::

---

### 题解 15：题解：AT_arc085_d [ARC085F] NRE

- 作者：TLE_AK（UID 788951）
- 发布时间：2024-08-29 00:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/669aqg9w

#### 前言
一种更显然的 dp 思路。
### 题意
有一个全是 $0$ 的长度为 $n$ 的序列 $A$，给你一个长度为 $n$ 的 $01$ 序列 $B$ 与 $q$ 个区间，你可以任意选取对应的区间铺成 $1$，求最少有多少 $i$ 满足 $A_i \ne B_i$。

## 思路
为了方便处理，我们把求最少不等改为求最多相等，最后只要减去即可。

发现不好贪心，考虑动态规划，设 $dp_{i,j}$ 表示考虑第 $i$ 个数，现在**必须**覆盖 $1$ 到第 $j$ 个数。  
想一下转移：

- 当 $B_i=0$，有 $dp_{i,j}=dp_{i-1,j}+[i<j])$。
- 当 $B_i=1$，有 $dp_{i,j}=dp_{i-1,j}+[j\ge i])$。
- 当有操作的左端点于 $i$ 时，$dp_{i,j}=\max dp_{i-1,k}(0 \le k \le r)$。

发现 $i$ 这一维可以被滚掉，剩下一维可以线段树优化，然后就做完啦！
## 代码
```
#include<bits/stdc++.h>
using namespace std;

namespace acac
{
	int A[200010];
	 
	struct node
	{
		int l,r;	
	}line[200010];
	
	bool cmp(node a,node b)
	{
		if(a.l==b.l)return a.r<b.r;
		return a.l<b.l;
	}
	
	int tree[800010][3];
	
	void pd(int u)
	{
		if(tree[u][1])
		{
			tree[2*u][0]+=tree[u][1];
			tree[2*u+1][0]+=tree[u][1];
			tree[2*u][1]+=tree[u][1];
			tree[2*u+1][1]+=tree[u][1];
			tree[u][1]=0;
		}
	}
	
	void pu(int u)
	{
		tree[u][0]=max(tree[2*u][0],tree[2*u+1][0]);
	}
	
	void build(int u,int l,int r)
	{
		if(l==r)
		{
			if(l==0)tree[u][0]=0;
			else tree[u][0]=-1e9;
			return ;
		}
		int mid=(l+r)>>1;
		build(2*u,l,mid);
		build(2*u+1,mid+1,r);
		pu(u);
	}
	//这里线段树偷了个懒，当dp数组用了 
	void c(int u,int l,int r,int L,int R,int op,int num)
	{
		if(L>R||L>r||l>R)return ;
		if(L<=l&&R>=r)
		{
			if(op)
			{
				tree[u][0]=num;
				return ;
			}
			tree[u][0]++;
			tree[u][1]++;
			return ;
		}
		pd(u);
		int mid=(l+r)>>1;
		c(2*u,l,mid,L,R,op,num);
		c(2*u+1,mid+1,r,L,R,op,num);
		pu(u);
	}
	
	int q(int u,int l,int r,int L,int R)
	{
		if(L>R||L>r||l>R)return -1e9;
		if(L<=l&&R>=r)return tree[u][0];
		pd(u);
		int mid=(l+r)>>1;
		return max(q(2*u,l,mid,L,R),q(2*u+1,mid+1,r,L,R));
	}
	
	int main()
	{
		int n,m;
		scanf("%d",&n);
		for(int i=1;i<=n;i++)
		{
			scanf("%d",&A[i]);
		}
		scanf("%d",&m);
		for(int i=1;i<=m;i++)
		{
			scanf("%d%d",&line[i].l,&line[i].r);
		}
		sort(line+1,line+1+m,cmp);
		build(1,0,n);
		int w=1;
		for(int i=1;i<=n;i++)
		{
			//前两种转移 
			if(A[i])c(1,0,n,i,n,0,0);
			else c(1,0,n,0,i-1,0,0);
			//最后一种 
			while(w<=m&&line[w].l==i)
			{
				int maxn=-1e9;
				if(A[i])maxn=max(q(1,0,n,0,i-1)+1,q(1,0,n,i,line[w].r));
				else maxn=max(q(1,0,n,0,i-1)-1,q(1,0,n,i,line[w].r));
				c(1,0,n,line[w].r,line[w].r,1,maxn);
				w++;
			}
			
		}	
		cout<<n-q(1,0,n,0,n);
		return 0;
	}
}

int main()
{
	acac::main();
	return 0;
}
```

---

