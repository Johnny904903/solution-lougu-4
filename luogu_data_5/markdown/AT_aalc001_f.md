# AT_aalc001_f 連

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_f

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\ldots,A_N)$。

需要处理 $Q$ 个操作。每个操作有以下两种类型之一：

- `1 i x`：将 $A_i$ 改为 $x$。
- `2 l r`：输出满足下列条件的最大正整数 $k$：
    - 存在一个整数 $p$，使得 $l \leq p \leq p+k-1 \leq r$ 且 $A_p=A_{p+1}=\cdots=A_{p+k-1}$。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ Q\ A_1\ A_2\ \ldots\ A_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

每个操作的格式如下其一：

> $1\ i\ x$

> $2\ l\ r$

## 输出格式

假设类型 2 的操作有 $q$ 次。请输出 $q$ 行，第 $j$ 行输出第 $j$ 个类型 2 操作的答案。

## 样例

### 样例输入 #1

```text
8 7
1 1 2 2 2 3 2 2
2 1 8
2 4 8
1 6 2
2 3 8
1 4 7
2 1 8
2 4 4
```

### 样例输出 #1

```text
3
2
6
4
1
```

### 样例输入 #2

```text
6 7
0 1000000000 1000000000 0 0 0
2 1 6
2 2 5
1 3 0
2 2 6
1 2 0
2 1 6
1 6 1000000000
```

### 样例输出 #2

```text
3
2
4
6
```

## 提示

### 样例解释 1

前两个操作的答案依次为 $3,2$。

处理完第 3 个操作后，$A=(1,1,2,2,2,2,2,2)$，因此下一个类型 2 查询的答案为 $6$。

### 约束条件

- $1\leq N\leq 2\times 10^5$
- $1\leq Q\leq 2\times 10^5$
- $0\leq A_i\leq 10^9$
- 对于类型 1 操作，$1\leq i\leq N$，$0\leq x\leq 10^9$
- 对于类型 2 操作，$1\leq l\leq r\leq N$
- 所有输入数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_aalc001_f 連

- 作者：FlyingCat（UID 1560211）
- 发布时间：2026-12-17 20:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ejeetxi1

:::align{center}

[view on cnblogs](https://www.cnblogs.com/loverfish/p/-/ds-segtree#_label5)

:::

对于线段树的每个区间，我们记录下：

- 左右端点的数 $\text{lv},\text{rv}$；
- 从左端点开始延伸可得的最大长度 $\text{pre}=\max\{i\mid l\leq i\leq r,a_l=a_{l+1}=\dots=a_i\}-l+1$，从右端点开始延伸可得的最大长度 $\text{suf}=r-\min\{i\mid l\leq i\leq r\}+1$；
- 区间最大连续长度 $\text{mx}=\max\{k\mid\exist s\in[l,r],a_s=a_{s+1}=\dots=a_{s+k-1}\}$；
- 区间长度 $\text{len}$。

合并时，分类讨论：

- 对于 $\text{pre}$，如果左子区间本身就是一个连续段并且左子区间的右端点和右子区间的左端点相同，那么左子区间就可以和右子区间的 $\text{pre}$ 合并，$\text{pre}=\text{Llen}+\text{Rpre}$；否则就是左子区间的 $\text{pre}$。
- $\text{suf}$ 同理。
- 对于 $\text{mx}$，如果左子区间的右端点和右子区间的左端点相同，那么左子区间的 $\text{suf}$ 就可以和右子区间的 $\text{pre}$ 合并，$\text{mx}=\text{Lpre}+\text{Rsuf}$；否则取左右子区间 $\text{mx}$ 的最大值。

:::success[Code]

```cpp
struct SegTree{
    struct Node{
        int lv, rv;//左右端点的数
        int pre, suf;//从左/右开始延伸的最大长度
        int len, mx;//区间长，最长连续段
        Node operator + (const Node &other) const {
            Node res;
            res.lv = lv, res.rv = other.rv;
            res.pre = (mx == len && other.lv == rv) ? len + other.pre : pre;
            res.suf = (other.mx == other.len && other.lv == rv) ? other.len + suf : other.suf;
            res.mx = (rv == other.lv) ? max(max(mx, other.mx), suf + other.pre) : max(mx, other.mx);
            res.len = len + other.len;
            return res;
        }
    };
    Node c[N << 2];
    #define mid ((l + r) >> 1)
    #define ls(u) ((u) << 1)
    #define rs(u) (((u) << 1) | 1)
    inline void MakeNode(int u, int x){
        c[u].lv = c[u].rv = x;
        c[u].mx = c[u].len = c[u].pre = c[u].suf = 1;
    }
    inline void build(int u, int l, int r){
        if(l == r){ MakeNode(u, a[l]); return ; }
        build(ls(u), l, mid);
        build(rs(u), mid + 1, r);
        c[u] = c[ls(u)] + c[rs(u)];
    }
    inline void update(int u, int l, int r, int i, int x){
        if(l == r){ MakeNode(u, x); return ; }
        if(i <= mid) update(ls(u), l, mid, i, x);
        else update(rs(u), mid + 1, r, i, x);
        c[u] = c[ls(u)] + c[rs(u)];
    }
    inline Node query(int u, int l, int r, int L, int R){
        if(L <= l && r <= R) return c[u];
        Node res = {-1};
        if(L <= mid) res = query(ls(u), l, mid, L, R);
        if(R > mid){
            Node qr = query(rs(u), mid + 1, r, L, R);
            res = res.lv == -1 ? qr : res + qr;
        }
        return res;
    }
} tree;
```

:::

---

### 题解 2：AALC001F 题解&浅谈线段树(6)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-14 13:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/o539enuv

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)

[AALC001C 题解&浅谈线段树(3)](/article/yeugjc05)

[AALC001D 题解&浅谈线段树(4)](/article/b62j51wa)

[AALC001E 题解&浅谈线段树(5)](/article/oksqqc41)

本题是普通线段树的一个习题，所以直接进入题目。

[luogu link](/problem/AT_aalc001_f)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_f)

# Solution

对于一个节点 $[l,r]$，我们维护 $mxl,mxr,mx,len,lnum,rnum$，分别表示左端点是 $l$ 的最长段长度，右端点是 $r$ 的最长段长度，没有限制的最长段长度，区间长，$a_l$ 和 $a_r$。

合并也很简单，就是这样：

:::info[合并方式]
对于 $mxl$，肯定能取左儿子的 $mxl$。如果左儿子 $mxl=len$ 且两个儿子的 $lnum$ 相同，就可以取两个儿子的 $mxl$ 之和。

同理，对于 $mxl$，肯定能取右儿子的 $mxr$。如果右儿子 $mxr=len$ 且两个儿子的 $rnum$ 相同，就可以取两个儿子的 $mxr$ 之和。

对于 $mx$，要么就是两个儿子的 $mx$，要么就是这个节点的 $mxl$ 或 $mxr$，要么就是左儿子的 $mxr$ 加右儿子的 $mxl$（前提是左儿子的 $rnum$ 和右儿子的 $lnum$ 相同），在这五个数里取一个最大值。

对于 $len$，肯定是两个儿子 $len$ 之和。

$lnum,rnum$ 就是左儿子的 $lnum$ 和右儿子的 $rnum$。
:::

:::info[线段树节点]
```cpp
struct node
{
	ll mxl,mxr,mx,len,lnum,rnum;
	node operator+(node a) const
	{
		return {
    (mxl==len&&lnum==a.lnum?mxl+a.mxl:mxl),
    (a.mxr==a.len&&rnum==a.rnum?mxr+a.mxr:a.mxr),
    max({mx,a.mx,(mxl==len&&lnum==a.lnum?mxl+a.mxl:mxl),
    (a.mxr==a.len&&rnum==a.rnum?mxr+a.mxr:a.mxr),
    (rnum==a.lnum?mxr+a.mxl:0)}),
    len+a.len,lnum,a.rnum
    };
	}
}tr[maxn*4];
```
:::

查询实现方式就是 [D 题](/problem/AT_aalc001_d)，[E 题](/problem/AT_aalc001_e) 的了。
# Code

:::success[code]
```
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
ll n,a[maxn],q;
struct node
{
	ll mxl,mxr,mx,len,lnum,rnum;
	node operator+(node a) const
	{
		return {(mxl==len&&lnum==a.lnum?mxl+a.mxl:mxl),(a.mxr==a.len&&rnum==a.rnum?mxr+a.mxr:a.mxr),max({mx,a.mx,(mxl==len&&lnum==a.lnum?mxl+a.mxl:mxl),(a.mxr==a.len&&rnum==a.rnum?mxr+a.mxr:a.mxr),(rnum==a.lnum?mxr+a.mxl:0)}),len+a.len,lnum,a.rnum};
	}
}tr[maxn*4];
void pushup(ll u)
{
    tr[u]=tr[u*2]+tr[u*2+1]; 
}
void update(ll u,ll x)
{
    tr[u]={1,1,1,1,x,x};
}
void build(ll u,ll l,ll r)
{
    if(l==r) return update(u,a[l]);
    ll mid=(l+r)/2;
    build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll x)
{
    if(l==r) return update(u,x);
    ll mid=(l+r)/2;
    if(pos<=mid) modify(u*2,l,mid,pos,x);
    else modify(u*2+1,mid+1,r,pos,x);
    pushup(u);
}
node query(ll u,ll l,ll r,ll ql,ll qr)
{
    if(ql<=l&&r<=qr) return tr[u];
    ll mid=(l+r)/2;
    if(ql<=mid&&qr<=mid) return query(u*2,l,mid,ql,qr);
    if(ql>mid&&qr>mid) return query(u*2+1,mid+1,r,ql,qr);
    return query(u*2,l,mid,ql,qr)+query(u*2+1,mid+1,r,ql,qr);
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
			ll l,r;
			cin>>l>>r,cout<<query(1,1,n,l,r).mx<<"\n";
		}
	}
}
```
:::

---

### 题解 3：题解：AT_aalc001_f 連

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-13 18:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/urdx0ed1

类似最大字段和。

### sol

考虑线段树维护的信息：

1. 最左、右边的数 $lv,rv$，这关系合并时能不能拼上；
2. 从最左向右延申，最长相同颜色的长度 $pre$；
3. 从最右向左延申，最长相同颜色长度 $suf$；
4. 区间最长相同颜色长度 $mx$；
5. 区间长度 $len$（这个实际可以线段树递归的时候算出左右端点，但是懒得改了）；

合并左右子树时是直觉的：

1. $lv,rv,len$ 不用说；
2. 如果左子树所有数都相同并且和右子树最左边的数一样，那么 $pre_u=len_{rs(u)}+pre_{rs(u)}$；否则 $pre_u=pre_{ls(u)}$。
3. 如果右子树所有数都相同并且和左子树最右边的数一样，那么 $suf_u=suf_{ls(u)}+len_{rs(u)}$；否则 $suf_u=suf_{rs(u)}$。
4. $mx_u=\max(mx_{ls(u)},mx_{rs(u)})$，如果 $rv_{ls(u)}=lv_{rs(u)}$，那么中间还可以拼一拼，$mx_u=max(mx_u,suf_{ls(u)}+pre_{rs(u)})$。

剩下的就简单了。

### code

```cpp
const int N = 2e5 + 2 ;
int n,q ;
ll a[N] ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	struct st {
		int len,pre,suf,mx ;
		ll lv,rv ;
		st () {len = pre = suf = mx = 0,lv = rv = -1 ;}
	}t[N << 2] ;
	inline st merge (const st &a,const st &b) {
		re st c ;
		c.len = a.len + b.len ;
		c.lv = a.lv,c.rv = b.rv ;
		c.pre = a.pre ;
		if (a.pre == a.len && a.rv == b.lv) c.pre += b.pre ;
		c.suf = b.suf ;
		if (b.suf == b.len && a.rv == b.lv) c.suf += a.suf ;
		c.mx = max(a.mx,b.mx) ;
		if (a.rv == b.lv) c.mx = max(c.mx,a.suf + b.pre) ;
		return c ;
	}
	inline void pushup (fi u) {
		t[u] = merge(t[ls(u)],t[rs(u)]) ;
	}
public :
	inline void build (fi u,fi l,fi r) {
		if (l == r) {
			t[u].len = t[u].pre = t[u].suf = t[u].mx = 1 ;
			t[u].lv = t[u].rv = a[l] ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u) ;
	}
	inline void update (fi u,fi l,fi r,fi x,fl k) {
		if (l == r) {
			t[u].len = t[u].pre = t[u].suf = t[u].mx = 1 ;
			t[u].lv = t[u].rv = k ;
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
		re int op,l,r,x ;
		re ll k ;
		read(op) ;
		if (op == 1) {
			read(x,k) ;
			a[x] = k ;
			T.update(1,1,n,x,k) ;
		}
		if (op == 2) {
			read(l,r) ;
			write(T.query(1,1,n,l,r).mx,endl) ;
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

### 题解 4：题解：AT_aalc001_f 連

- 作者：woden（UID 1124941）
- 发布时间：2026-11-04 20:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yiq30z1u

要维护某个最长连续段，考虑使用和最大子段和类似的维护方法。

具体地，我们发现左右儿子信息的合并比较困难，因此对于区间 $[l,r]$，记录区间最长颜色段长度 $val$，$a_l$ 的颜色 $lcol$，$l$ 开头的极长颜色段长度 $llen$，$a_r$ 的颜色 $rcol$，$r$ 结尾的极长颜色段长度 $rlen$。

合并时，判断左儿子的 $rcol$ 和右儿子的 $lcol$ 是否相同，如果不相同只需取左右儿子 $val$ 的最大值即可，否则额外令 $val$ 与左儿子 $rlen$ 与右儿子 $llen$ 的和取 $\max$。

对于合并后的 $llen$，发现不等于左儿子 $llen$ 当且仅当整个左区间颜色都相同且右区间 $lcol$ 与左区间颜色相同，这种情况下再加上右区间 $llen$ 即可。

$rlen$ 同理。
::::success[code]
```cpp
const int N=2e5+99;
int n,q;
int a[N];
struct node{
	int lcol,rcol;
	int llen,rlen;
	int val,len;
	node (){
		lcol=-1,rcol=-1;
		llen=0,rlen=0;
		val=0;
	}
}t[N<<2];
node merge(node a,node b){
	node res;
	res.len=a.len+b.len;
	res.lcol=a.lcol;
	res.rcol=b.rcol;
	res.llen=(a.llen==a.len?a.llen+(a.rcol==b.lcol?b.llen:0):a.llen);
	res.rlen=(b.rlen==b.len?b.rlen+(a.rcol==b.lcol?a.rlen:0):b.rlen);
	res.val=max({a.val,b.val,a.rcol==b.lcol?a.rlen+b.llen:0});
	return res;
}
void pushup(int rt){
	int ls=rt<<1,rs=rt<<1|1;
	t[rt]=merge(t[ls],t[rs]);
}
void build(int rt,int l,int r){
	if(l==r){
		t[rt].lcol=t[rt].rcol=a[l];
		t[rt].llen=t[rt].rlen=1;
		t[rt].val=t[rt].len=1;
		return;
	}
	int mid=l+r>>1;
	int ls=rt<<1,rs=rt<<1|1;
	build(ls,l,mid);
	build(rs,mid+1,r);
	pushup(rt);
}
void update(int rt,int l,int r,int x,int val){
	if(l==r){
		t[rt].lcol=t[rt].rcol=val;
		t[rt].llen=t[rt].rlen=1;
		t[rt].val=t[rt].len=1;
		return;
	}
	int mid=l+r>>1;
	int ls=rt<<1,rs=rt<<1|1;
	if(x<=mid){
		update(ls,l,mid,x,val);
	}else{
		update(rs,mid+1,r,x,val);
	}
	pushup(rt);
}
node query(int rt,int l,int r,int ql,int qr){
	if(ql<=l&&r<=qr){
		return t[rt];
	}
	int mid=l+r>>1;
	int ls=rt<<1,rs=rt<<1|1;
	node resl,resr;
	if(ql<=mid){
		resl=query(ls,l,mid,ql,qr);
	}
	if(mid<qr){
		resr=query(rs,mid+1,r,ql,qr);
	}
	if(resl.lcol!=-1&&resr.rcol!=-1){
		return merge(resl,resr);
	}else if(resl.lcol!=-1){
		return resl;
	}else if(resr.lcol!=-1){
		return resr;
	}else{
		return resl;
	}
}
signed main(){
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	build(1,1,n);
	while(q--){
		int op;
		cin>>op;
		if(op==1){
			int x,val;
			cin>>x>>val;
			update(1,1,n,x,val);
		}else{
			int l,r;
			cin>>l>>r;
			cout<<query(1,1,n,l,r).val<<endl;
		}
	}
	return 0;
}
```
::::

---

### 题解 5：题解：AT_aalc001_f 連

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-11-23 19:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9b6bei86

## 题意

单点修改，区间查询最长连续同色段长度。

## 思路

我们在线段树中可以维护一下几个信息：区间前缀的最长连续同色段，区间后缀的最长连续同色段，左端点颜色，右端点颜色，区间长度，区间最长连续同色段长度。

区间最长连续同色段长度即为左儿子的最长连续同色段长度，右儿子的最长连续同色段长度，跨过中点的最长连续同色段长度。

对于维护区间前缀的最长连续同色段和区间后缀的最长连续同色段这两个信息，我们需要分两种情况讨论。

若左儿子的最长连续同色段长度等于区间长度，那么目前结点的区间前缀的最长连续同色段长度即为左儿子区间长度加上右端点的区间前缀的最长连续同色段长度。

否则，目前结点的区间前缀的最长连续同色段长度为左儿子的最长连续同色段长度。

区间后缀最长连续同色段长度同理。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e5+10;
struct node
{
    int lc,rc;
    int pre,suf;
    int ans;
    int len;
};
node tre[maxn*4];
int a[maxn];
node merge(node x,node y)//合并节点信息
{
    node ans;
    ans.lc=x.lc;//左端点颜色
    ans.rc=y.rc;//右端点颜色
    ans.len=x.len+y.len;//区间长度
    if(x.pre==x.len&&x.rc==y.lc)
        ans.pre=x.len+y.pre;
    else
        ans.pre=x.pre;//前缀
    if(y.suf==y.len&&x.rc==y.lc)
        ans.suf=y.len+x.suf;
    else
        ans.suf=y.suf;//后缀
    ans.ans=max(x.ans,max(y.ans,(x.rc==y.lc)*(x.suf+y.pre)));//更新答案
    return ans;
}
void build(int id,int l,int r)
{
    if(l==r)
    {
        tre[id]={a[l],a[l],1,1,1,1};//初始化
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);//递归左儿子
    build(id*2+1,mid+1,r);//递归右儿子
    tre[id]=merge(tre[id*2],tre[id*2+1]);//合并信息
}
void modify(int id,int l,int r,int x,int y)
{
    if(l==r)
    {
        tre[id]={y,y,1,1,1,1};//修改
        return;
    }
    int mid=(l+r)/2;
    if(x<=mid)//要修改的节点在左子树
        modify(id*2,l,mid,x,y);
    else//需要在右子树修改
        modify(id*2+1,mid+1,r,x,y);
    tre[id]=merge(tre[id*2],tre[id*2+1]);//合并信息
}
node query(int id,int l,int r,int ql,int qr)
{
    if(ql<=l&&qr>=r)//当前区间已被查询区间包含
        return tre[id];
    int mid=(l+r)/2;
    if(qr<=mid)//全部在左子树
        return query(id*2,l,mid,ql,qr);
    if(ql>mid)//全部在右子树
        return query(id*2+1,mid+1,r,ql,qr);
    return merge(query(id*2,l,mid,ql,qr),query(id*2+1,mid+1,r,ql,qr));
}
int n,m;
int op;
int x,y;
int main()
{
    cin>>n>>m;
    for(int i=1;i<=n;i++)
        cin>>a[i];
    build(1,1,n);//建树
    while(m--)
    {
        cin>>op;
        if(op==1)
        {
            cin>>x>>y;
            modify(1,1,n,x,y);//单点修改
        }
        else
        {
            cin>>x>>y;
            cout<<query(1,1,n,x,y).ans<<endl;
        }
    }
}
```

---

### 题解 6：题解：AT_aalc001_f 連

- 作者：_hxy_（UID 1803320）
- 发布时间：2026-11-23 19:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tjjmq0ry

## 思路解析：
线段树上每个点，我们记录这个区间的最长相同子串，前缀最长子串，后缀最长子串，区间最左端和最右端的数值。每次合并时检查左右儿子是否能拼出一个更长的连续段，对于修改，我们检查会不会断开某个连续段，从叶子往回走的每一层，都用和建树完全相同的 $pushup$ 重算当前节点就行了。代码十分简短。
## 代码展示：
```cpp
#include <cstdio>
#include <iostream>
#include <algorithm>
using namespace std;
const int N=200005;
int n,m,a[N];
struct node{
    int len,lv,rv,pre,suf,ans;
}tr[N*4];
node pushup(node l,node r){
    node u;
    u.len=l.len+r.len;
    u.lv=l.lv;u.rv=r.rv;
    u.pre=l.pre;u.suf=r.suf;
    u.ans=max(l.ans,r.ans);
    if(l.rv==r.rv){ 
        if(l.rv==r.lv){
            u.ans=max(u.ans,l.suf+r.pre);
            if(l.pre==l.len)u.pre+=r.pre;
            if(r.suf==r.len)u.suf+=l.suf;
        }
    }
    return u;
}
void build(int p,int L,int R){
    if(L==R){
        tr[p]={1,a[L],a[L],1,1,1};
        return;
    }
    int mid=(L+R)>>1;
    build(p<<1,L,mid);build(p<<1|1,mid+1,R);
    tr[p]=pushup(tr[p<<1],tr[p<<1|1]);
}
void modify(int p,int L,int R,int x,int v){
    if(L==R){
        tr[p]={1,v,v,1,1,1};
        return;
    }
    int mid=(L+R)>>1;
    if(x<=mid)modify(p<<1,L,mid,x,v);
    else modify(p<<1|1,mid+1,R,x,v);
    tr[p]=pushup(tr[p<<1],tr[p<<1|1]);
}
node query(int p,int L,int R,int lx,int rx){
    if(lx<=L&&R<=rx)return tr[p];
    int mid=(L+R)>>1;
    if(rx<=mid)return query(p<<1,L,mid,lx,rx);
    if(lx>mid)return query(p<<1|1,mid+1,R,lx,rx);
    node l=query(p<<1,L,mid,lx,rx);
    node r=query(p<<1|1,mid+1,R,lx,rx);
    return pushup(l,r);
}
int main(){
    scanf("%d%d",&n,&m);
    for(int i=1;i<=n;i++)scanf("%d",&a[i]);
    build(1,1,n);
    while(m--){
        int op,x,y;
        scanf("%d",&op);
        if(op==1){
            scanf("%d%d",&x,&y);
            modify(1,1,n,x,y);
        }else{
            scanf("%d%d",&x,&y);
            printf("%d\n",query(1,1,n,x,y).ans);
        }
    }
    return 0;
}
```

---

### 题解 7：题解：AT_aalc001_f 連

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 22:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q879oqde

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_f)。

简单题。

最大连续相同值就是 左边的最大连续相同值，右边的最大连续相同值，横跨两边的最大连续相同值 取最大值。

而 横跨两边的最大连续相同值 是 左子结点的最后一个数等于右子节点的第一个数的情况下  
左子节点最大后缀连续相同值 加 右子节点最大前缀连续相同值。

因此我们要维护：最大前、后缀连续相同值，最左、右边的数，最大连续相同值。  
我写的有点拉，还维护了区间长度。

看不懂汉字就看代码吧。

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
	
	struct Info { int Maxl, Maxr, l, r, Max, len; };
	inline Info push_up (const Info &a, const Info &b)
	{
		Info T;
		T.l = a.l, T.r = b.r; T.len = a.len + b.len;
		T.Maxl = a.Maxl + (a.Maxl == a.len ? (a.r == b.l) * b.Maxl : 0);
		T.Maxr = b.Maxr + (b.Maxr == b.len ? (a.r == b.l) * a.Maxr : 0);
		T.Max = max({a.Max, b.Max, (a.Maxr + b.Maxl) * (a.r == b.l)});
		return T;
	}
	
	struct Sgt { int l, r; Info w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r }; sgt[u].w = (Info) { 1, 1, a[l], a[l], 1, r - l + 1 };
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r) { sgt[u].w.l = sgt[u].w.r = k; return ; }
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
			int l, r; scanf("%lld %lld", &l, &r);
			printf("%lld\n", query(1, l, r).Max);
		}
	}
	return 0;
}
```

:::

---

### 题解 8：题解：AT_aalc001_f 連

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 11:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i8zp7hxu

感觉很像[这道题](https://www.luogu.com.cn/problem/P6492)。

### 题意

维护一个支持单点修改，区间求最长连续相同值的子段长度的序列。

### 做法

和上面的类似的，可以定义线段树节点维护以下信息：区间左端点和右端点的值、从左端点开始的最长连续相同值子段长、从右端点结束的最长连续相同值子段长度、区间内最长连续相同值子段长度、区间长度。


合并的时候，如果前后可以拼接，即前子段的右端点和后子段的左端点相同，答案可以由前后拼接。


每次操作 $O(\log n)$，总复杂度 $O((n+q)\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N = 2e5 + 5;
int n;
struct node{
    int ans,l,r,ansl,ansr,len;
    bool empty;
    node(){
        ans = 0; l = 0; r = 0; ansl = 0; ansr = 0; len = 0;
        empty = true;
    }
}tree[N << 2];
int a[N];
node pushup(node a,node b){
    if(a.empty) return b;
    if(b.empty) return a;
    node c;
    c.empty = false;
    c.len = a.len + b.len;
    c.l = a.l;
    c.r = b.r;
    c.ans = max(a.ans,b.ans);
    c.ansl = a.ansl;
    c.ansr = b.ansr;
    if(a.r == b.l){
        c.ans = max(c.ans,a.ansr + b.ansl);
        if(a.ansl == a.len) c.ansl = a.len + b.ansl;
        if(b.ansr == b.len) c.ansr = b.len + a.ansr;
    }
    return c;
}
void build(int u,int l,int r){
    if(l == r){
        tree[u].ans = 1;
        tree[u].l = tree[u].r = a[l];
        tree[u].ansl = tree[u].ansr = 1;
        tree[u].len = 1;
        tree[u].empty = false;
        return;
    }
    int mid = (l + r) >> 1;
    build(u << 1,l,mid);
    build(u << 1 | 1,mid + 1,r);
    tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
void update(int u,int l,int r,int x,int c){
    if(l == r){
        tree[u].ans = 1;
        tree[u].l = tree[u].r = c;
        tree[u].ansl = tree[u].ansr = 1;
        tree[u].len = 1;
        tree[u].empty = false;
        return;
    }
    int mid = (l + r) >> 1;
    if(x <= mid) update(u << 1,l,mid,x,c);
    else update(u << 1 | 1,mid + 1,r,x,c);
    tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
node query(int u,int l,int r,int L,int R){
    if(r < L || l > R) return node();
    if(L <= l && r <= R) return tree[u];
    int mid = (l + r) >> 1;
    return pushup(query(u << 1,l,mid,L,R),query(u << 1 | 1,mid + 1,r,L,R));
}
int q;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(nullptr);
    cin >> n >> q;
    for(int i = 1; i <= n; i++) cin >> a[i];
    build(1,1,n);
    while(q--){
        int ops;
        cin >> ops;
        if(ops == 1){
            int x,c;
            cin >> x >> c;
            update(1,1,n,x,c);
        }else{
            int l,r;
            cin >> l >> r;
            cout << query(1,1,n,l,r).ans << endl;
        }
    }
    return 0;
}
```

[赛时 AC 记录](https://atcoder.jp/contests/aalc001/submissions/79985685)

---

