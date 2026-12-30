# AT_abc415_f [ABC415F] Max Combo

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc415_f

## 题目描述

有一个长度为 $N$ 的仅由小写英文字母组成的字符串 $S$。请处理共 $Q$ 个如下的查询：

- 类型 $1$：将 $S$ 的第 $i$ 个字符修改为 $x$。
- 类型 $2$：取当前 $S$ 的第 $l$ 个字符到第 $r$ 个字符组成的子串 $t$。对于该字符串，求如下定义的 $f(t)$。
  - $f(t)$ 是 $t$ 中相同字符连续出现的最大长度。
  - 更严格地说，选择满足 $1\leq a\leq b\leq |t|$ 且 $t$ 的第 $a$ 个字符到第 $b$ 个字符全部相等的整数 $a,b$ 时，$f(t)$ 是所有 $b-a+1$ 的最大值。
  - 例如，$f($`aaaccbbbb`$)=4$，$f($`bbaaabb`$)=3$，$f($`x`$)=1$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $Q$  
> $S$  
> $\rm{Query}_1$  
> $\rm{Query}_2$  
> $\vdots$  
> $\rm{Query}_Q$

其中，$\rm{Query}_i$ 表示第 $i$ 个查询。

类型 $1$ 的查询格式如下：

> 1 $i$ $x$

类型 $2$ 的查询格式如下：

> 2 $l$ $r$

## 输出格式

每当出现类型 $2$ 的查询时，输出对应的答案，每个答案占一行。  
注意，输入输出数据量可能较大，建议使用高效的输入输出方法。

## 样例

### 样例输入 #1

```text
10 5
babaacczcc
2 1 4
1 3 a
2 1 10
1 8 c
2 1 10
```

### 样例输出 #1

```text
1
4
5
```

### 样例输入 #2

```text
1 1
a
1 1 z
```

### 样例输出 #2

```text

```

## 提示

### 限制条件

- $N$ 是 $1$ 到 $5\times 10^5$ 之间的整数。
- $S$ 是长度为 $N$ 的小写英文字母字符串。
- $Q$ 是 $1$ 到 $5\times 10^5$ 之间的整数。
- 类型 $1$ 查询满足以下限制：
  - $i$ 是 $1$ 到 $N$ 之间的整数。
  - $x$ 是小写英文字母。
- 类型 $2$ 查询满足以下限制：
  - $l,r$ 是满足 $1\leq l\leq r\leq N$ 的整数。

### 样例解释 1

本输入包含 $5$ 个查询。
- 初始字符串 $S$ 为 `babaacczcc`。
- 第 $1$ 个查询为类型 $2$，$l=1,r=4$。
- 取出的子串为 `baba`，$f($`baba`$)=1$。
- 第 $2$ 个查询为类型 $1$，$i=3,x=$`a`。
- 修改后字符串 $S=$`baaaacczcc`。
- 第 $3$ 个查询为类型 $2$，$l=1,r=10$。
- 取出的子串为 `baaaacczcc`，$f($`baaaacczcc`$)=4$。
- 第 $4$ 个查询为类型 $1$，$i=8,x=$`c`。
- 修改后字符串 $S=$`baaaaccccc`。
- 第 $5$ 个查询为类型 $2$，$l=1,r=10$。
- 取出的子串为 `baaaaccccc`，$f($`baaaaccccc`$)=5$。

### 样例解释 2

也有可能没有任何输出。

由 ChatGPT 4.1 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：qzmoot（UID 774854）
- 发布时间：2025-07-21 14:29
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/2h5lwxn1

# 题解：AT_abc415_f [ABC415F] Max Combo
## 题外话
难得打到了 `F` 题，发现是一眼的题，但是最后没调出来，还吃了三发罚时，气死了。
## 题目大意
给你一个序列，要求你实现单点修改，区间查询最长连续子串。
## 题目分析
不难发现，这是一道线段树维护序列的典题，我们只需要记录线段树所在区间最左边的字符和最右边的字符和左边的最长连续长度和右边的最长连续长度，和该区间是否被同一个字符覆盖。\
那么重点就在于 `pushup` 该如何写。我们在合并的时候先继承左右孩子对应的左右字符和长度，然后判断是否左右孩子可以在中间连上，更新相应的连续长度，和是否被同一字符覆盖即可。\
代码如下：
```cpp
inline void pu(int k)
{
	tr[k].mx=max(tr[ls].mx,tr[rs].mx);
	tr[k].l=tr[ls].l;
	tr[k].r=tr[rs].r;
	tr[k].lv=tr[ls].lv;
	tr[k].rv=tr[rs].rv;
	if(tr[ls].rv==tr[rs].lv)
	{
		tr[k].mx=max(tr[k].mx,tr[ls].r+tr[rs].l);
		if(tr[ls].cov)
			tr[k].l+=tr[rs].l;
		if(tr[rs].cov)
			tr[k].r+=tr[ls].r;
		tr[k].cov=tr[ls].cov&tr[rs].cov;
	}
	else
		tr[k].cov=0;
}
```
注意这里的 `else` 里的内容很重要，每次更新后也要清除覆盖标记，否则就会和我一样在赛事没调出来。\
同样的，区间查询的合并其实和 `pushup` 的写法没有任何区别，直接复制然后修改一点点即可。
## CODE
```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int N=5e5+5;
int n,q;
string s;
struct node{
	int mx,l,r,cov;
	char lv,rv;
}tr[N<<2];
#define ls k<<1
#define rs k<<1|1
inline void pu(int k)
{
	tr[k].mx=max(tr[ls].mx,tr[rs].mx);
	tr[k].l=tr[ls].l;
	tr[k].r=tr[rs].r;
	tr[k].lv=tr[ls].lv;
	tr[k].rv=tr[rs].rv;
	if(tr[ls].rv==tr[rs].lv)
	{
		tr[k].mx=max(tr[k].mx,tr[ls].r+tr[rs].l);
		if(tr[ls].cov)
			tr[k].l+=tr[rs].l;
		if(tr[rs].cov)
			tr[k].r+=tr[ls].r;
		tr[k].cov=tr[ls].cov&tr[rs].cov;
	}
	else
		tr[k].cov=0;
}
void build(int k,int l,int r)
{
	if(l==r)
	{
		tr[k].mx=tr[k].l=tr[k].r=tr[k].cov=1;
		tr[k].lv=tr[k].rv=s[l];
		return;
	}
	int mid=l+r>>1;
	build(ls,l,mid);
	build(rs,mid+1,r);
	pu(k);
}
void upd(int k,int l,int r,int pos,char val)
{
	if(l==r)
	{
		tr[k].lv=tr[k].rv=val;
		return;
	}
	int mid=l+r>>1;
	if(pos<=mid)
		upd(ls,l,mid,pos,val);
	else
		upd(rs,mid+1,r,pos,val);
	pu(k);
}
node query(int k,int l,int r,int L,int R)
{
	if(r<L || R<l)
		return (node){-1,0,0,0,'.','.'};
	if(L<=l && r<=R)
		return tr[k];
	int mid=l+r>>1;
	node res1=query(ls,l,mid,L,R);
	node res2=query(rs,mid+1,r,L,R);
	if(res1.mx==-1)
		return res2;
	if(res2.mx==-1)
		return res1;
	node res;
	res.mx=max(res1.mx,res2.mx);
	res.l=res1.l;
	res.r=res2.r;
	res.lv=res1.lv;
	res.rv=res2.rv;
	if(res1.rv==res2.lv)
	{
		res.mx=max(res.mx,res1.r+res2.l);
		if(res1.cov)
			res.l+=res2.l;
		if(res2.cov)
			res.r+=res1.r;
		res.cov=res1.cov&res2.cov;
	}
	return res;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
//	freopen("data.in","r",stdin);
//	freopen("wa.out","w",stdout);
	cin>>n>>q>>s;
	s=" "+s;
	build(1,1,n);
	while(q--)
	{
		int opt,l,r,i;
		char x;
		cin>>opt;
		if(opt==1)
		{
			cin>>i>>x;
			upd(1,1,n,i,x);
		}
		else
		{
			cin>>l>>r;
			cout<<query(1,1,n,l,r).mx<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-07-21 12:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kid8mamy

传奇 F 题居然能出现超板的线段树，太强了。~~而我看到 $525$ 分居然不看。~~

- - -

看到操作，一眼线段树。具体的做法如下。

### 更新节点值

以下设 $res_i$ 为该区间的答案，$per_i$ 为其最大前缀，$nex_i$ 为其最大后缀，$[l_i, r_i]$ 为其范围。

显然 $res_i$ 至少是 $\max(res_{2i}, \,res_{2i+1})$。但还不够，还可能左右两边都取。  
两边都取的答案是 $nex_{2i} + per_{2i+1}$，前提是 $S_{r_{2i}} = S_{l_{2i+1}}$。两种取最大值即可。

$per_i$ 也很好更新，分两种情况。

- 只有左边：$per_{2i}$。
- 左右都有：$per_{2i} + per_{2i+1}$，前提是 $per_{2i} = r_{2i} - l_{2i} + 1 \land S_{r_{2i}} = S_{l_{2i+1}}$。

两种取最大值即可。

至于 $nex_i$，与更新 $per_i$ 的方法类似。  
节点范围 $[l_i, r_i]$ 直接在建树时解决。

### 建树

正常建即可，记得求 $[l_i, r_i]$。

### 更新字符

直接改 $S$，然后向上更新即可。

### 查询

正常查询。如果只查左或右时就直接查。

至于左右都有时，先都查，获得两边的答案，然后用上面的更新方法更新即可。  
注意查询时要返回更新节点值操作的那五个值，不然不好更新。

- - -

时间复杂度 $O(n \log n)$。

---

### 题解 3：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：psiggy（UID 1037440）
- 发布时间：2025-12-20 17:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/238rss22

构建线段树。

具体的每个节点需要维护以下信息：

- 该区间内最长连续相同字符的长度。

- 以该区间左端点字符开头的连续相同字符长度。

- 以该区间右端点字符结尾的连续相同字符长度。

- 区间左端点的字符。

- 区间右端点的字符。

这样，合并两个子节点信息时，父节点的最长连续相同字符的长度有三种可能：

1. 左子区间的最长连续相同字符的长度。

2. 右子区间的最长连续相同字符的长度。

3. 如果左子区间的右端点的字符等于右子区间的左端点的字符，则可能是左子区间内以左子区间右端点的字符结尾的连续相同字符长度与右子区间内以右子区间左端点的字符开头的连续相同字符长度之和。

嗯。绕口令。

---

### 题解 4：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：lhz2022（UID 822439）
- 发布时间：2025-07-21 16:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lsmfnwjp

这是一道很经典的线段树题目。

## 1. 结构体存什么

这是我的写法：

```cpp
struct tree{
	int sz;
	char l,r;
	int ll,rl;
	int ans;
	int sm;
}tr[N<<2];
```

分别代表了当前的大小，这一段最左边或最右边是什么字符，以这个最左边往后或者最右边往左最长有多少个连续的相同字符，答案，是否全部都是一种字符。

## 2. 如何合并

这里的写法有很多，但核心是 $ll,rl,ans$。

我们只要把结构体里面的东西写出来，就容易合并了。

```cpp
tree combine(tree l,tree r){
	tree res;
	res.sz=l.sz+r.sz;
	res.sm=l.sm&&r.sm&&l.l==r.r;
	res.l=l.l,res.r=r.r;
	if(l.r==r.l) res.ans=max({l.rl+r.ll,l.ans,r.ans});
	else res.ans=max({l.ans,r.ans});
	if(l.sm&&l.l==r.l) res.ll=l.sz+r.ll;
	else res.ll=l.ll;
	if(r.sm&&r.r==l.r) res.rl=r.sz+l.rl;
	else res.rl=r.rl;
	return res;
}
```

这里最主要的是对于一个可能的新答案的判定：如果左右两个区间，左边的最右边的字符和右边的最左边的字符是一样的，那么合并之后就是一串更长的连续字符，有可能比左、右两段各自的最大值还要大，所以去这三个的最大值（如果这两个字符不一样，只需取左、右的最大值的最大值即可）。

对于 $ll,rl$ 两个变量，以 $ll$ 举例，$rl$ 同理，我们就知道，如过左边的一半全都是同一个字符，则有可能在合并的时候使新的 $ll$ 变更长，所以需要判断。

其他值正常维护即可。

## 3. 如何修改

由于这一题只需要单点修改，所以我们在递归找到叶子节点时，直接赋值即可。

根据我们我们要维护的值的含义，有：

```cpp
void update(int rt,int l,int r,int idx,char x){
	if(l==r){
		tr[rt]={1,x,x,1,1,1,1};
		return;
	}
	int mid=(l+r)>>1;
	if(idx<=mid) update(rt<<1,l,mid,idx,x);
	else update((rt<<1)|1,mid+1,r,idx,x);
	push_up(rt);
}
```

建树同理。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define debug() cerr<<"I Will AK\n"
#define N 500007
int n,m;
string a;
struct tree{
	int sz;
	char l,r;
	int ll,rl;
	int ans;
	int sm;
}tr[N<<2];
tree combine(tree l,tree r){
	tree res;
	res.sz=l.sz+r.sz;
	res.sm=l.sm&&r.sm&&l.l==r.r;
	res.l=l.l,res.r=r.r;
	if(l.r==r.l) res.ans=max({l.rl+r.ll,l.ans,r.ans});
	else res.ans=max({l.ans,r.ans});
	if(l.sm&&l.l==r.l) res.ll=l.sz+r.ll;
	else res.ll=l.ll;
	if(r.sm&&r.r==l.r) res.rl=r.sz+l.rl;
	else res.rl=r.rl;
	return res;
}
void push_up(int rt){
	tr[rt]=combine(tr[rt<<1],tr[rt<<1|1]);
}

tree query(int rt,int l,int r,int ql,int qr){
	if(ql<=l&&qr>=r) return tr[rt];
	int mid=(l+r)>>1;
	if(qr<=mid)	return query(rt<<1,l,mid,ql,qr);
	if(ql>mid) return query((rt<<1)|1,mid+1,r,ql,qr);
	tree lc=query(rt<<1,l,mid,ql,qr),rc=query((rt<<1)|1,mid+1,r,ql,qr);
	return combine(lc,rc);
}

void update(int rt,int l,int r,int idx,char x){
	if(l==r){
		tr[rt]={1,x,x,1,1,1,1};
		return;
	}
	int mid=(l+r)>>1;
	if(idx<=mid) update(rt<<1,l,mid,idx,x);
	else update((rt<<1)|1,mid+1,r,idx,x);
	push_up(rt);
}


void build(int rt,int l,int r){
	if(l==r) tr[rt]={1,a[l],a[l],1,1,1,1};
	else{
		int mid=(l+r)>>1;
		build(rt<<1,l,mid);
		build(rt<<1|1,mid+1,r);
		push_up(rt);
	}
}
signed main(){
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	cin>>n>>m;
	cin>>a;
	a=' '+a;
	build(1,1,n);
	while(m--){
		int op;
		cin>>op;
		if(op==1){
			int x;
			char c;
			cin>>x>>c;
			update(1,1,n,x,c);
		}
		else{
			int l,r;
			cin>>l>>r;
			cout<<query(1,1,n,l,r).ans<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 5：ABC415F题解

- 作者：Awsdkl（UID 671690）
- 发布时间：2025-07-21 07:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/53cf3zha

题目要求区间查询最大连续相同字母串的长度，单点修改。  

可以用线段树维护。维护一个区间对于每个字母靠左端点、靠右端点、中间的最大连续相同字母串，和字母总数以及区间长度。则我们可以像维护区间最大子段和一样维护这些东西。  

注意当某个字母总数等于区间长度时，表示区间全为这种字母，此时合并时的算法就和区间最大子段和不同了。对于靠左或靠右的最大值，要加上那个全为这种字母的区间的长度。

#### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN = 5e5+5;

struct Node
{
    int lm[35], mm[35], rm[35];
    int sum[35];
    int len;
    Node operator+(const Node &_) const
    {
        Node res;
        for(int i = 1;i <= 26;i++)
        {
            if(sum[i] == len) res.lm[i] = sum[i] + _.lm[i];
            else res.lm[i] = lm[i];

            if(_.sum[i] == _.len) res.rm[i] = _.sum[i] + rm[i];
            else res.rm[i] = _.rm[i];

            res.mm[i] = max({mm[i], _.mm[i], rm[i] + _.lm[i]});

            res.sum[i] = _.sum[i] + sum[i];
        }
        res.len = len + _.len;
        return res;
    }
    void init(char c)
    {
        len = 1;
        for(int i = 1;i <= 26;i++)
        {
            lm[i] = mm[i] = rm[i] = sum[i] = 0;
        }
        lm[c-'a'+1] = mm[c-'a'+1] = rm[c-'a'+1] = sum[c-'a'+1] = 1;
    }
};

int n, m;
char ss[MAXN];

struct SegmentTree
{
    #define lp (p<<1)
    #define rp (p<<1|1)
    Node tree[MAXN<<2];
    void push_up(int p)
    {
        tree[p] = tree[lp] + tree[rp];
    }
    void build(int s, int t, int p)
    {
        if(s == t)
        {
            tree[p].init(ss[s]);
            return;
        }
        int mid = (s + t) >> 1;
        build(s, mid,  lp);
        build(mid+1, t, rp);
        push_up(p);
    }
    void set(int x, int s, int t, int p, char k)
    {
        if(x == s && t == s)
        {
            tree[p].init(k);
            return;
        }
        int mid = (s + t) >> 1;
        if(x <= mid) set(x, s, mid, lp, k);
        if(x > mid) set(x, mid+1, t, rp, k);
        push_up(p);
    }
    Node query(int l, int r, int s, int t, int p)
    {
        if(l <= s && t <= r)
        {
            return tree[p];
        }
        int mid = (s + t) >> 1;
        if(l > mid) return query(l, r, mid+1, t, rp);
        if(r <= mid) return query(l, r, s, mid, lp);
        return query(l, r, s, mid, lp) + query(l, r, mid+1, t, rp);
    }
    int query(int l, int r)
    {
        Node re = query(l, r, 1, n, 1);
        int res = 0;
        for(int i = 1;i <= 26;i++) res = max(res, re.mm[i]);
        return res;
    }
}tree;

int main()
{
    scanf("%d%d", &n, &m);
    scanf("%s", ss+1);
    tree.build(1, n, 1);
    for(int i = 1;i <= m;i++)
    {
        int op;
        scanf("%d", &op);
        if(op == 1)
        {
            int x; char c[5];
            scanf("%d%s", &x, c+1);
            tree.set(x, 1, n, 1, c[1]);
        }
        if(op == 2)
        {
            int l, r;
            scanf("%d%d", &l, &r);
            printf("%d\n", tree.query(l, r));
        }
    }
    return 0;
}
```

---

### 题解 6：solution - AT_abc415_f

- 作者：littlebug（UID 541634）
- 发布时间：2025-07-20 09:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tukzh55j

题外话：Max Combo，看起来像是 phi 打多了的样子。

一眼线段树。

应该是有原题的吧。

很套路的了。线段树上维护区间的答案、左端点字符、左端点能延伸的最长长度、右端点字符、右端点能延伸的最长长度、以及整个串是否为同一个字符。

pushup 的时候讨论左儿子的右端点是否与右儿子的左端点字符相同，如果相同进一步讨论左右儿子是否都为同一字符，并同时更新当前节点的左右端点。

具体可以看看代码，不过写的有点冗余了。

```cpp
v[pos].mx=max(lc.mx,rc.mx);
v[pos].la=lc.la,v[pos].l=lc.l,v[pos].ra=rc.ra,v[pos].r=rc.r;
if(lc.r==rc.l) chmax(v[pos].mx,lc.ra+rc.la);
if(lc.r==rc.l && lc.op && rc.op) v[pos].la=v[pos].ra=lc.la+rc.ra,v[pos].op=1;
else v[pos].op=0;
if(lc.r==rc.l && lc.op) chmax(v[pos].la,lc.la+rc.la);
if(lc.r==rc.l && rc.op) chmax(v[pos].ra,rc.ra+lc.ra);
```

然后因为只需要单点修改，所以没必要打懒标记，直接暴力改就可以。查询时的合并函数和 pushup 类似。

完整代码：

```cpp
int n,Q,a[N];
string s;

class __segment_tree
{
#define lc v[pos<<1]
#define rc v[pos<<1|1]
#define lcp pos<<1
#define rcp pos<<1|1
	
private:
	
	int *a,n;
	struct node{int mx,la,l,ra,r; bool op;} v[N<<2];
	int k,lt,rt;
	
	il void pushup(int pos)
	{
		v[pos].mx=max(lc.mx,rc.mx);
		v[pos].la=lc.la,v[pos].l=lc.l,v[pos].ra=rc.ra,v[pos].r=rc.r;
		if(lc.r==rc.l) chmax(v[pos].mx,lc.ra+rc.la);
		if(lc.r==rc.l && lc.op && rc.op) v[pos].la=v[pos].ra=lc.la+rc.ra,v[pos].op=1;
		else v[pos].op=0;
		if(lc.r==rc.l && lc.op) chmax(v[pos].la,lc.la+rc.la);
		if(lc.r==rc.l && rc.op) chmax(v[pos].ra,rc.ra+lc.ra);
	}
	
	il node merge(node a,node b)
	{
		if(a.mx==-1) return b;
		if(b.mx==-1) return a;
		
		node c;
		c.mx=max(a.mx,b.mx);
		c.la=a.la,c.l=a.l,c.ra=b.ra,c.r=b.r;
		if(a.r==b.l) chmax(c.mx,a.ra+b.la);
		if(a.r==b.l && a.r==b.r && a.r==a.l && a.op && b.op) c.la=c.ra=a.la+b.ra,c.op=1;
		else c.op=0;
		if(a.r==b.l && a.op) chmax(c.la,a.la+b.la);
		if(a.r==b.l && b.op) chmax(c.ra,b.ra+a.ra);
		
		return c;
	}
	
	il void build(int l,int r,int pos)
	{
		if(l==r) return v[pos]={1,1,a[l],1,a[l],1},void();
		int mid=l+r>>1;
		build(l,mid,lcp),build(mid+1,r,rcp);
		pushup(pos);
	}
	
	il void update(int l,int r,int pos)
	{
		if(l>=lt && r<=rt) return v[pos]={1,1,k,1,k,1},void();
		int mid=l+r>>1;
		mid>=lt && (update(l,mid,lcp),1);
		mid+1<=rt && (update(mid+1,r,rcp),1);
		pushup(pos);
	}
	
	il node query(int l,int r,int pos)
	{
		if(l>=lt && r<=rt) return v[pos];
		int mid=l+r>>1; node res={-1};
		mid>=lt && (res=merge(query(l,mid,lcp),res),1);
		mid+1<=rt && (res=merge(res,query(mid+1,r,rcp)),1);
		return res;
	}
	
public:
	il void bui(int _n) {build(1,n,1);}
	il void bui(int *_a,int _n) {a=_a,n=_n,build(1,n,1);}
	il void upd(int l,int r,int _k) {l>r && (swap(l,r),1); k=_k,lt=l,rt=r; update(1,n,1);}
	il int q(int l,int r) {l>r && (swap(l,r),1); lt=l,rt=r; return query(1,n,1).mx;}
	
#undef lc
#undef rc
#undef lcp
#undef rcp
} tr;

il void solve()
{
	read(n,Q),read(s),s="$"+s;
	rep(i,1,n) a[i]=s[i];
	
	tr.bui(a,n);
	
	int op,l,r,p; char x;
	while(Q--)
	{
		read(op);
		if(op==1) read(p),read(x),tr.upd(p,p,x);
		else read(l,r),write(tr.q(l,r),'\n');
	}
}
```

---

华风夏韵，洛水天依！

---

### 题解 7：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：zhoujiefu（UID 378915）
- 发布时间：2025-07-21 10:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4svg3xot

## 前言
这道题连读题带想题加上写题总共用了 15 分钟，帮助我翻进前 1000。
## 题意
给你一个字符串 $s$。有两种操作。第一种让你把 $s_x$ 变成 $y$。第二种询问你 $[l,r]$ 区间里最长的字符相同的段的长度。
## 做法
一眼线段树。在线段树里维护 5 个量，$ans,lcol,lans,rcol,rans$，分别表示区间里的答案，区间左边的字符，以区间最左边开始的答案，区间右边的字符，以区间最右边开始的答案。单点修改的时候递归到叶子节点暴力修改。区间合并的时候讨论一下左儿子右边的颜色和右儿子左边的颜色就行。
## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
using namespace std;
const int N=5e5+5;
int n,q;
string s;
struct SGT{
	#define ls i<<1
	#define rs i<<1|1
	struct node{
		int l,r,ans,lans,rans;
		char lcol,rcol;
	}t[N<<2],ans;
	inline node merge(node a,node b){
		node ans;
		ans.l=a.l,ans.r=b.r;
		ans.lcol=a.lcol,ans.rcol=b.rcol;
		if(a.lans==a.r-a.l+1){
			if(a.rcol==b.lcol) ans.lans=a.lans+b.lans;
			else ans.lans=a.lans;
		}else{
			ans.lans=a.lans;
		}
		if(b.rans==b.r-b.l+1){
			if(b.lcol==a.rcol) ans.rans=b.rans+a.rans;
			else ans.rans=b.rans;
		}else{
			ans.rans=b.rans;
		}
		ans.ans=max(a.ans,b.ans);
		if(a.rcol==b.lcol) ans.ans=max(ans.ans,a.rans+b.lans);
		return ans;
	}
	inline void pushup(int i){
		t[i]=merge(t[ls],t[rs]);
	}
	void build(int i,int l,int r){
		t[i]={l,r,0,0,0,' ',' '};
		if(l==r){
			t[i].ans=t[i].lans=t[i].rans=1;
			t[i].lcol=t[i].rcol=s[l];
			return;
		}
		int mid=l+r>>1;
		build(ls,l,mid);
		build(rs,mid+1,r);
		pushup(i);
	}
	void update(int i,int x,char c){
		if(t[i].l==t[i].r){
			t[i].lcol=t[i].rcol=c;
			return;
		}
		int mid=t[i].l+t[i].r>>1;
		if(x<=mid) update(ls,x,c);
		else update(rs,x,c);
		pushup(i);
	}
	node query(int i,int l,int r){
		if(l<=t[i].l&&t[i].r<=r) return t[i];
		int mid=t[i].l+t[i].r>>1;
		node ans={t[i].l,t[i].r,0,0,0,' ',' '};
		if(l<=mid) ans=query(ls,l,r);
		if(r>=mid+1) ans=merge(ans,query(rs,l,r));
		return ans;
	}
	inline void debug(){
		rep(i,1,20){
			cout<<"node: "<<i<<" l:"<<t[i].l<<" r:"<<t[i].r<<" ans:"<<t[i].ans<<" lans:"<<t[i].lans<<" rans:"<<t[i].rans<<'\n';
		}
	}
}sgt;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>q>>s;
	s=" "+s;
	sgt.build(1,1,n);
	while(q--){
		int op;
		cin>>op;
		if(op==1){
			int x;char c;
			cin>>x>>c;
			sgt.update(1,x,c);
		}else{
			int l,r;
			cin>>l>>r;
			sgt.ans=sgt.query(1,l,r);
			cout<<sgt.ans.ans<<'\n';
		}
//		sgt.debug();
	}
	return 0;
}

```

---

### 题解 8：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-07-21 10:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ipvwoiu3

## 思路

很明显，这题要用线段树维护，需要支持点修区查。

线段树需要维护 $6$ 个量：

|名称|解释|
|:-:|:-:|
|`l`|区间左端点|
|`r`|区间右端点|
|`len`|区间长度|
|`ls`|从左开始最长连续字符长度|
|`rs`|从右开始最长连续字符长度|
|`s`|区间内最长连续字符长度|

与模版只有 $\operatorname{pushup}$ 函数（更新节点）不同：

我们设左子树为 `a`，右子树 `b`。

|变量|更新方法|解释|
|:-:|:-:|:-:|
|`l`|`a.l`|-|
|`r`|`b.r`|-|
|`len`|`b.r-a.l+1`|-|
|`ls`|`a.ls`|因为父节点的左端点与左儿子的左端点相同，所以可以由左儿子的得到|
|`rs`|`b.rs`|因为父节点的右端点与右儿子的右端点相同，所以可以由有儿子的得到|
|`s`|`max(a.s,b.s)`|可以从左右儿子内部的最大连续相同字符长度得到|

还有一种特殊情况，当左儿子右端点字符与右儿子左端点字符相等时，连续相同字符可通过左右儿子拼接得到：

|变量|更新方法|解释|
|:-:|:-:|:-:|
|`ls`|`a.ls`|**要先判断左儿子内部字符是否全部相等**，如果相等，便可通过左子节点区间长度+右子节点从左端点开始的最大连续相同字符长度得到|
|`rs`|`b.rs`|**要先判断右儿子内部字符是否全部相等**，原理同上|
|`s`|`max(s,a.rs+b.ls)`|表示包含左子结点右端点开始和右子节点从左端点开始的最大连续相同字符长度相加得到|

然后，我们就得到了代码，时间复杂度 $O(Q \log N)$，注意细节别搞错。

## 代码

[AC 记录](https://atcoder.jp/contests/abc415/submissions/67775951)

```cpp
#include<iostream>
#include<string>
using namespace std;

struct Node{
	int l,r,len,ls,rs,s;
}t[4*500100];
string s;

int lc(int u){
	return 2*u;
}
int rc(int u){
	return 2*u+1;
}
Node pushup(Node a,Node b){
	Node u = {a.l,b.r,b.r-a.l+1,a.ls,b.rs,max(a.s,b.s)};
	if(s[a.r] == s[b.l]){
		u.s = max(u.s,a.rs+b.ls);
		if(a.ls == a.len){
			u.ls = a.ls+b.ls;
		}
		if(b.rs == b.len){
			u.rs = b.rs+a.rs;
		}
	}
	return u;
}
void build(int u,int l,int r){
	t[u] = {l,r,r-l+1,1,1,1};
	if(l == r){
		return;
	}
	int m = l+r>>1;
	build(lc(u),l,m);
	build(rc(u),m+1,r);
	t[u] = pushup(t[lc(u)],t[rc(u)]);
}
void update(int u,int x){
	if(t[u].l == t[u].r){
		return;
	}
	int m = t[u].l+t[u].r>>1;
	if(x <= m){
		update(lc(u),x);
	}else{
		update(rc(u),x);
	}
	t[u] = pushup(t[lc(u)],t[rc(u)]);
}
Node query(int u,int l,int r){
	if(l>t[u].r || r<t[u].l){
		return {0,0,0,0,0,0};
	}
	if(l<=t[u].l && r>=t[u].r){
		return t[u];
	}
	return pushup(query(lc(u),l,r),query(rc(u),l,r));
}

int main(){
	int n,q,l,r,o,p;
	char x;
	cin>>n>>q>>s;
	s = ' '+s;
	build(1,1,n);
	while(q--){
		cin>>o;
		if(o == 1){
			cin>>p>>x;
			s[p] = x;
			update(1,p);
		}else{
			cin>>l>>r;
			cout<<query(1,l,r).s<<'\n';
		}
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-07-19 21:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mdzrqgm3

## AT_abc415_f [ABC415F] 最大连续 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc415_f)

### 题目大意

给出字符串 $S$ 和两种操作。

操作 $1$ 将 $S_i$ 改为 $x$ 字符。

操作 $2$ 查询 $S$ 在 $[l, r]$ 子字符串中的最大连续相同字符子串的长度。

`aaaccbbbb` 的最大连续相同字符子串长度是 $4$，` bbaaabb` 是 $3$，而 `x` 是 $1$。

$N, Q \le 5 \times 10 ^ 5$。

### 思路及实现

线段树。

单点修改容易，如何维护区间最大连续子串长呢？考虑如何从两个子区间的值得到它。

---

假设当前区间是 $[l, r]$，编号为 $id$，左子区间 $[l, m]$，编号 $ls$，右子 $[m + 1, r]$，编号 $rs$。记最大连续长为 $mx$。

显然，$id.mx$ 可以是 $ls.mx$ 和 $rs.mx$ 中较大者，这是不跨越两子区间的最长选择。

但是如果左右两个子区间中间夹着的字符相同，可以跨区间呢？

记区间最左侧字符为 $lc$，右侧 $rc$，这个也在单点修改中容易维护。

那此时 $ls.rc = rs.lc$，意味着左右区间相通，可以跨区间。虽然跨区间的连续子串只会是一种字符，且我们知道，但是它的长度如何求呢？（如下图第一部分）

![](https://cdn.luogu.com.cn/upload/image_hosting/su2x3t9w.png)

看上图第二部分，我们维护量 $lz$ 和 $rz$ 表示这个区间左侧和右侧分别与 $lc$ 和 $rc$ 字符相同者的最长长度。此时，跨区间子串的长度是 $ls.rz + rs.lz$。

那这两个量如何维护呢？直观来看，它可以像 $lc$ 和 $rc$ 那样，左侧服从左子，右侧服从右子。

但是有一些特殊情况，如上图第三部分，如果左右子中有恰好纯色，此时 $lz$ 或 $rz$ 将延长至对方区间，此种是未曾考虑的。

当 $ls.rc = rs.lc$ 时，关注 $ls.lz$ 是否等于 $ls$ 的长度 $m - l + 1$，是的话，则 $id.lz = (m - l + 1) + rs.lz$。右侧同理可得。

---

对于查询，只要是完全被包含在查询区间，就返回自己，反之，要考虑左右区间。这里返回值也不能只是一个 $mx$，而是整个区间的数据，因为一旦左右子都与查询区间相交，就必须想办法将之合并。逻辑同上。

---

具体可参考下方代码，~~码风清奇但逻辑尚可看~~，其中 $showtree$ 是为了调试，不曾调用。

本题连懒标记都没用，所以可能有不用线段树之法，但是都想到这了，写出来应该很容易了。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
inline ll ls(ll x) { return x * 2; }
inline ll rs(ll x) { return x * 2 + 1; }
inline ll mid(ll l, ll r) { return (l + r) / 2; }
ll N, Q; string S;
struct node
{
	ll id, l, r;
	ll lz, rz;
	char lc, rc;
	ll mx;
} tree[2000005];
void pushup(ll id, ll l, ll r)
{
	if (l >= r) return ;
	ll m = mid(l, r);
	tree[id].mx = max(tree[ls(id)].mx, tree[rs(id)].mx);
	if (tree[ls(id)].rc == tree[rs(id)].lc) tree[id].mx = max(tree[id].mx, tree[ls(id)].rz + tree[rs(id)].lz);
	tree[id].lc = tree[ls(id)].lc;
	tree[id].rc = tree[rs(id)].rc;
	tree[id].lz = tree[ls(id)].lz;
	if (tree[ls(id)].rc == tree[rs(id)].lc && tree[ls(id)].lz == (m - l + 1)) tree[id].lz = (m - l + 1) + tree[rs(id)].lz;
	tree[id].rz = tree[rs(id)].rz;
	if (tree[ls(id)].rc == tree[rs(id)].lc && tree[rs(id)].rz == (r - m)) tree[id].rz = (r - m) + tree[ls(id)].rz;
}
void build(ll id, ll l, ll r)
{
	if (l > r) return ;
	tree[id].id = id;
	tree[id].l = l;
	tree[id].r = r;
	if (l == r)
	{
		tree[id].lz = tree[id].rz = tree[id].mx = 1;
		tree[id].lc = tree[id].rc = S[l - 1];
		return ;
	}
	ll m = mid(l, r);
	build(ls(id), l, m);
	build(rs(id), m + 1, r);
	pushup(id, l, r);
}
void modify(ll id, ll l, ll r, ll pos, char x)
{
	if (l > r) return ;
	if (l == r && l == pos)
	{
		tree[id].lz = tree[id].rz = tree[id].mx = 1;
		tree[id].lc = tree[id].rc = x;
		return ;
	}
	ll m = mid(l, r);
	if (pos <= m) modify(ls(id), l, m, pos, x);
	if (pos >= m + 1) modify(rs(id), m + 1, r, pos, x);
	pushup(id, l, r);
}
node query(ll id, ll l, ll r, ll ql, ll qr)
{
	if (l > r) return (node) {0, 0, 0, 0, 0, ' ', ' ', 0};
	if (ql <= l && r <= qr)
		return tree[id];
	ll m = mid(l, r);
	node c1, c2, ans;
	if (ql <= m) c1 = query(ls(id), l, m, ql, qr);
	if (qr >= m + 1) c2 = query(rs(id), m + 1, r, ql, qr);
	if (ql <= m && qr < m + 1) return c1;
	if (ql > m && qr >= m + 1) return c2;
	if (ql <= m && qr >= m + 1)
	{
		ans.l = c1.l;
		ans.r = c2.r;
		ans.mx = max(c1.mx, c2.mx);
		if (c1.rc == c2.lc) ans.mx = max(ans.mx, c1.rz + c2.lz);
		ans.lc = c1.lc;
		ans.rc = c2.rc;
		ans.lz = c1.lz;
		if (c1.rc == c2.lc && c1.lz == (c1.r - c1.l + 1)) ans.lz = (c1.r - c1.l + 1) + c2.lz;
		ans.rz = c2.rz;
		if (c1.rc == c2.lc && c2.rz == (c2.r - c1.r)) ans.rz = (c2.r - c1.r) + c1.rz;
		return ans;
	}
}
void showtree(ll id, ll l, ll r)
{
	if (l > r) return ;
	if (l == r)
	{
		printf("%lld [%lld ~ %lld]\n", tree[id].id, tree[id].l, tree[id].r);
		printf("%lld %c %lld %c %lld\n", tree[id].lz, tree[id].lc, tree[id].rz, tree[id].rc, tree[id].mx);
		return ;
	}
	ll m = mid(l, r);
	showtree(ls(id), l, m);
	showtree(rs(id), m + 1, r);
}
ll op, l, r;
char x;
int main()
{
	scanf("%lld%lld", &N, &Q); cin >> S;
	build(1, 1, N);
	for (int i = 1; i <= Q; i++)
	{
		scanf("%lld", &op);
		if (op == 1)
		{
			scanf("%lld %c", &l, &x);
			modify(1, 1, N, l, x);
		}
		else
		{
			scanf("%lld%lld", &l, &r);
			printf("%lld\n", query(1, 1, N, l, r).mx);
		}
	}
	return 0;
}
```

---

### 题解 10：AT_abc415_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-20 20:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/subn9543

[也许更好的阅读体验？](https://www.cnblogs.com/LcukyCat/p/18994548/AT_abc415_f)

怎么说呢。它的这个思路并不是很难，然后吧，个人感觉这个代码的细节并不是很多。

我是比赛一结束就会了，然后立刻补的。没怎么调，一下子就过了。

就是说，这东西是个很显然的线段树。它处理的是单点修改区间查询。

那线段树要维护啥呢？其实也很显然。或者说，比较典。

首先是这个区间的这个 $\max$ 的长度，对吧，就记作 $mx$ 好了。

然后呢，区间合并，也就是 `push_up` 的时候，还需要用到每个区间左边一段同样字母的情况，以及右边一段同样字母的情况。

左边一段字母是 $Lh$，长度为 $Lc$，右边的话字母 $Rh$ 长度 $Rc$。

那就没事了，去维护就成。

这还是没啥难度的吧。

代码……不算很长，然后感觉细节也不多，大家看着来吧。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int N = 2e6+5;
struct Tree{
    int Lc;char Lh;
    int Rc;char Rh;
    int mx,len;
}t[N];
int n,Q;
string s;
int ls(int u){return (u<<1);}
int rs(int u){return (u<<1|1);}
Tree operator + (const Tree x,const Tree y){
    Tree A;
    A.mx=max(x.mx,y.mx);
    A.len=x.len+y.len;
    if(x.Rh==y.Lh)A.mx=max(A.mx,x.Rc+y.Lc);
    A.Lc=x.Lc,A.Lh=x.Lh;
    if(x.len==x.Lc&&y.Lh==x.Lh)A.Lc+=y.Lc;
    A.Rc=y.Rc,A.Rh=y.Rh;
    if(y.len==y.Rc&&y.Rh==x.Rh)A.Rc+=x.Rc;
    return A;
}
void build(int u,int l,int r){
    if(l==r){t[u]={1,s[l],1,s[r],1,1};return;}
    int mid=(l+r)/2;
    build(ls(u),l,mid);build(rs(u),mid+1,r);
    t[u]=t[ls(u)]+t[rs(u)];return;
}
void change(int u,int l,int r,int LR,char k){
    if(l>LR||r<LR)return;
    if(l==LR&&r==LR){s[l]=k;t[u]={1,k,1,k,1,1};return;}
    int mid=(l+r)/2;
    change(ls(u),l,mid,LR,k);change(rs(u),mid+1,r,LR,k);
    t[u]=t[ls(u)]+t[rs(u)];
    return;
}
Tree query(int u,int l,int r,int L,int R){
    if(L<=l&&r<=R)return t[u];int mid=(l+r)/2;
    if(R<=mid)return query(ls(u),l,mid,L,R);
    if(L>mid)return query(rs(u),mid+1,r,L,R);
    return query(ls(u),l,mid,L,R)+query(rs(u),mid+1,r,L,R);
}
int main(){
    cin>>n>>Q>>s;s=" "+s;build(1,1,n);
    while(Q--){
        int opt;cin>>opt;
        if(opt==1){int i;char x;cin>>i>>x;change(1,1,n,i,x);}
        else{int l,r;cin>>l>>r;cout<<query(1,1,n,l,r).mx<<"\n";}
    }
    return 0;
}
```

---

### 题解 11：题解：AT_abc415_f

- 作者：gavinliu266（UID 694360）
- 发布时间：2025-07-20 09:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xc55yxeo

# 思路
稍微复杂一点的线段树。

考虑每个节点记录左起的答案、右起的答案、左边的字符、右边的字符、区间长度以及不加任何限制的答案。

如果左边区间右边的字符与右边区间左边的字符相同，两者部分答案需要合并。

```cpp
struct node {
    int len, val, lv, rv;
    char lc, rc;
} d[N * 4];
node max(node a, node b) {
    node ret;
    ret.len = a.len + b.len;
    ret.val = max(a.val, b.val);
    ret.lv = a.lv, ret.rv = b.rv;
    ret.lc = a.lc, ret.rc = b.rc;
    if(a.rc == b.lc) {
        ret.val = max(ret.val, a.rv + b.lv);
        if(a.val == a.len) ret.lv = a.len + b.lv;
        if(b.val == b.len) ret.rv = b.len + a.rv;
    }
    return ret;
}
```

然后接下来就是线段树单点修改区间查询了。

注意在区间查询的时候，只有在线段树左右孩子都有在询问区间内部分时才合并答案，否则直接返回。

# 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 5e5 + 5;
int n, q;
char s[N];
struct node {
    int len, val, lv, rv;
    char lc, rc;
} d[N * 4];
node max(node a, node b) {
    node ret;
    ret.len = a.len + b.len;
    ret.val = max(a.val, b.val);
    ret.lv = a.lv, ret.rv = b.rv;
    ret.lc = a.lc, ret.rc = b.rc;
    if(a.rc == b.lc) {
        ret.val = max(ret.val, a.rv + b.lv);
        if(a.val == a.len) ret.lv = a.len + b.lv;
        if(b.val == b.len) ret.rv = b.len + a.rv;
    }
    return ret;
}
void pushup(int p) { d[p] = max(d[p << 1], d[p << 1 | 1]); }
void build(int l, int r, int p) {
    if(l == r) {
        d[p].len = d[p].val = d[p].lv = d[p].rv = 1;
        d[p].lc = d[p].rc = s[l];
        return;
    }
    int mid = (l + r) >> 1;
    build(l, mid, p << 1);
    build(mid + 1, r, p << 1 | 1);
    pushup(p);
}
void modify(int l, int r, int s, char o, int p) {
    if(l == r) {
        d[p].lc = d[p].rc = o;
        return;
    }
    int mid = (l + r) >> 1;
    if(s <= mid) modify(l, mid, s, o, p << 1);
    else modify(mid + 1, r, s, o, p << 1 | 1);
    pushup(p);
}
node query(int l, int r, int s, int t, int p) {
    if(s <= l && r <= t) return d[p];
    int mid = (l + r) >> 1;
    node ret;
    if(s <= mid) ret = query(l, mid, s, t, p << 1);
    if(t > mid) {
        node _t = query(mid + 1, r, s, t, p << 1 | 1);
        if(s <= mid)  // 这里如果直接求 max 会 WA 很多
            ret = max(ret, _t);
        else ret = _t;
    }
    return ret;
}
int main() {
    scanf("%d%d%s", &n, &q, s + 1);
    build(1, n, 1);
    while(q--) {
        int op, l, r;
        char s[3];
        scanf("%d%d", &op, &l);
        if(op == 1) {
            scanf("%s", s);
            modify(1, n, l, s[0], 1);
        } else {
            scanf("%d", &r);
            node ret = query(1, n, l, r, 1);
            printf("%d\n", ret.val);
        }
    }
}
```

---

### 题解 12：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：anke2017（UID 1076971）
- 发布时间：2025-07-21 17:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zmmi8cre

## 本人的错误示范

看到求最长颜色段先想 ODT，然后发现是单点修改，而且 atcoder 没有数据随机，直接坠机。

## 正解

看到求最长颜色段，由于有求颜色段数量的题的启发，先想可不可以用少数几个变量刻画出来，并且 $O(1)$ 合并，并且满足结合律。

然后我们得到了这样一个东西：

```cpp
struct node
{
	int lc,rc,mx;//左右颜色、最大值
	int ls,rs;//左右颜色的长度
	bool only_one;//是否只有一种颜色构成，后面要用
	inline node operator +(node t)
	{
		return (node)
{lc,t.rc,max(max(mx,t.mx),rc==t.lc?rs+t.ls:0),(only_one&&t.lc==rc)?ls+t.ls:ls,(t.only_one&&t.lc==rc)?rs+t.rs:t.rs,only_one&&t.only_one&&(rc==t.lc)};
	}
  //第三项是两边取最大值与中间合并求最大，
  //第四、五段是看能不能把一整个节点和另一个节点的一部分连接起来，如果可以就连接，否则另一个节点对这个答案没有影响，就不用管了。
  //第六项是直接判断是否两个节点颜色相同，而且都只有一个颜色段。
};
```

然后，我们发现它是具有结合律的，可以上线段树。单点修改直接修改即可。

代码：

```cpp
#include<bits/stdc++.h>

using namespace std;
struct node
{
	int lc,rc,mx;
	int ls,rs;
	bool only_one;
	inline node operator +(node t)
	{
		return 
			(node){lc,t.rc,max(max(mx,t.mx),rc==t.lc?rs+t.ls:0),(only_one&&t.lc==rc)?ls+t.ls:ls,(t.only_one&&t.lc==rc)?rs+t.rs:t.rs,only_one&&t.only_one&&(rc==t.lc)};
	}
};
inline node get_node(int x){return (node){x,x,1,1,1,1};}
constexpr int maxn=5e5+10;
char st[maxn];
struct seg
{
	node val[maxn<<2];
	inline int ls(int x){return x<<1;}
	inline int rs(int x){return (x<<1)|1;}
	inline void push_up(int x)
	{
		val[x]=val[ls(x)]+val[rs(x)];
	}
	inline void build(int now,int l,int r)
	{
		if(l==r)
		{
			val[now]=get_node(st[l]);
			return;
		}
		int mid=(l+r)>>1;
		build(ls(now),l,mid);
		build(rs(now),mid+1,r);
		push_up(now);
	}
	inline void change(int now,int l,int r,int pos,int v)
	{
		if(l==r)
		{
			val[now]=get_node(v);
			return;
		}
		int mid=(l+r)>>1;
		if(pos<=mid)change(ls(now),l,mid,pos,v);
		else change(rs(now),mid+1,r,pos,v);
		push_up(now);
	}
	inline node query(int now,int l,int r,int ql,int qr)
	{
		if(ql<=l&&r<=qr)return val[now];
		int mid=(l+r)>>1;
		if(ql<=mid)
		{
			if(mid<qr)return query(ls(now),l,mid,ql,qr)+query(rs(now),mid+1,r,ql,qr);
			else return query(ls(now),l,mid,ql,qr);
		}
		else return query(rs(now),mid+1,r,ql,qr);
	}
}tree;
int main()
{
	ios::sync_with_stdio(false);cin.tie(0);
	int n,m;cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>st[i];
	tree.build(1,1,n);
	for(int i=1;i<=m;i++)
	{
		int type;cin>>type;
		if(type==1)
		{
			char t;int pos;cin>>pos>>t;
			tree.change(1,1,n,pos,t);
		}
		else
		{
			int l,r;cin>>l>>r;
			cout<<tree.query(1,1,n,l,r).mx<<'\n';
		}
	}
	return 0;
}

```

---

### 题解 13：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：Freezyfish（UID 983555）
- 发布时间：2025-07-21 11:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oidg8v3t

## 题意
给一个字符串 $s$，共 $q$ 次操作，每次操作要么将第 $i$ 个字符改为 $x$，要么让你求区间中连续相同字母的字母数的最大值。
## 思路
这查询格式，一眼线段树。

首先考虑线段树节点维护什么。应该有答案 $val$ 表示该区间连续相同字母的字母数的最大值，当我们 $\text{pushup}$ 的时候，此时的答案可能来源于哪里呢？肯定有两个子节点的答案最大值，但当左儿子后面几个字母与右儿子前面几个字母相同时，答案是不是也可以是这几个相同字母的数量？我们称后面相同的字母为后缀，前面的为前缀。
![s1](https://cdn.luogu.com.cn/upload/image_hosting/pw1ri3om.png)
于是我们还需要记录区间前面连续相同的字母（前缀）的个数 $lmax$、后面连续相同字母（后缀）的个数 $rmax$ 以及他们分别是哪个数 $ls$、$rs$。这样，答案就很好转移了。

那这些 $lmax$ 和 $rmax$ 该怎么转移呢？一般情况下，该节点 $lmax$ 为左儿子的 $lmax$，但当左儿子全是 $ls$ 并且右儿子的前缀与左儿子的前缀相同的时候，该节点的前缀就应是整个左儿子加右儿子的前缀（~~很好想吧~~）。后缀同理。
## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+15;
struct node{
	int l,r,lmax,rmax,ls,rs;
	int val;
}t[N<<2];
int n,q,a[N];
void push_up(int u)
{
	t[u].ls=t[u<<1].ls;//前缀是哪个数肯定是毋庸置疑的
	t[u].lmax=t[u<<1].lmax;
	if(t[u<<1].lmax==t[u<<1].r-t[u<<1].l+1)//当整个左儿子都是前缀时
	{
		if(t[u<<1].ls==t[u<<1|1].ls)
		{
			t[u].lmax=t[u<<1].lmax+t[u<<1|1].lmax;
		}
	}
	
	t[u].rs=t[u<<1|1].rs;
	t[u].rmax=t[u<<1|1].rmax;
	if(t[u<<1|1].rmax==t[u<<1|1].r-t[u<<1|1].l+1)
	{
		if(t[u<<1|1].rs==t[u<<1].rs)
		{
			t[u].rmax=t[u<<1].rmax+t[u<<1|1].rmax;
		}
	}
	
	t[u].val=max(t[u<<1].val,t[u<<1|1].val);//答案有三种来源
	if(t[u<<1].rs==t[u<<1|1].ls)
	{
		t[u].val=max(t[u].val,t[u<<1].rmax+t[u<<1|1].lmax);
	}
}
void build(int u,int l,int r)
{
	t[u].l=l,t[u].r=r;
	if(l==r)//初始化
	{
		t[u].val=1;
		t[u].ls=t[u].rs=a[l];
		t[u].rmax=t[u].lmax=1;
		return;
	}
	int mid=l+r>>1;
	build(u<<1,l,mid);
	build(u<<1|1,mid+1,r);
	push_up(u);
}
void change(int u,int x,int w)
{
	if(t[u].l==t[u].r)
	{
		t[u].ls=t[u].rs=w;
		return;
	}
	int mid=t[u].l+t[u].r>>1;
	if(x<=mid) change(u<<1,x,w);
	else change(u<<1|1,x,w);
	push_up(u);
}
int query(int u,int l,int r)
{
	if(l<=t[u].l&&t[u].r<=r)
	{
		return t[u].val;
	}
	int mid=t[u].l+t[u].r>>1,ans=0;
	if(l<=mid)
	{
		ans=max(ans,query(u<<1,l,r));
		if(r>mid)//这里有一个细节，当你找的区间横跨两个子节点时，应判断左儿子后缀与右儿子前缀是否相同，类似于pushup，如果不写，query是查不出来的
		{
			if(t[u<<1].rs==t[u<<1|1].ls)
			{
				ans=max(ans,min(mid-l+1,t[u<<1].rmax)+min(r-mid,t[u<<1|1].lmax));//min是因为当后缀数（后前缀）多于我们需要的数量时就只须取我们要的个数即可
			}
		}
	}
	if(r>mid)
	{
		ans=max(ans,query(u<<1|1,l,r));
	}
	return ans;
}
int main()
{
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++)
	{
		char ch;
		cin>>ch;
		a[i]=ch-'a';
	}
	build(1,1,n);
	for(int i=1;i<=q;i++)
	{
//		for(int u=1;u<=25;u++) 	cout<<u<<" "<<t[u].l<<"->"<<t[u].r<<" "<<" "<<t[u].lmax<<" "<<t[u].ls<<":"<<t[u].rmax<<" "<<t[u].rs<<"      "<<t[u].val<<endl;

		int op,l,r;
		scanf("%d%d",&op,&l);
		if(op==1)
		{
			char c;
			cin>>c;
			change(1,l,c-'a');
		}
		else
		{
			scanf("%d",&r);
			printf("%d\n",query(1,l,r));
		}
	}
	return 0;
}
```

---

### 题解 14：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：沃若（UID 55572）
- 发布时间：2025-07-21 12:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ykv87qht

## ABC 415 F - Max Combo

### 题目大意

有一个长度为 $N$ 的由小写英文字母组成的字符串 $S$。请按以下步骤处理总共 $Q$ 次操作：

- `1 i x`：将 $S$ 的 $i$ 个字符改为 $x$。
- `2 l r`：输出子串 $S[l \cdots r]$ 中连续相同字符的最大长度。

### 题目标签

- 线段树
- 字符串

### 题解

利用线段树维护区间内的 $6$ 个信息：左端点字符 `lc`、右端点字符 `rc`、长度 `len`、前缀连续相同字符的最大长度 `pre`、后缀连续相同字符的最大长度 `suf`、区间内连续相同字符的最大长度 `res`。

合并两区间时（建议直接阅读代码理解）：

- 左端点字符：直接从『左侧子区间』的『左端点字符』得到。
- 右端点字符：直接从『右侧子区间』的『右端点字符』得到。
- 长度：直接将左、右两侧子区间的长度求和得到。
- 前缀连续相同字符的最大长度：如果『左侧子区间』只包含一种字符，且『右侧子区间』的『左端点字符』和左侧一致，则为『左侧子区间长度』与『右侧子区间』的『前缀连续相同字符的最大长度』之和。
- 后缀连续相同字符的最大长度：如果『右侧子区间』只包含一种字符，且『左侧子区间』的『右端点字符』和右侧一致，则为『右侧子区间长度』与『左侧子区间』的『后缀连续相同字符的最大长度』之和。
- 区间内连续相同字符的最大长度：取左、右两侧子区间的『区间内连续相同字符的最大长度』的较大值，如果『左侧子区间』的『右端点字符』与『右侧子区间』的『左端点字符』一致，则还要对『左侧子区间』的『后缀连续相同字符的最大长度』与『右侧子区间』的『前缀连续相同字符的最大长度』之和取 `max`。

时间复杂度：$O(n + q \log n)$。

额外空间复杂度：$O(n)$。

### 参考代码

```cpp
#include <bits/stdc++.h>
#include <atcoder/segtree>

using namespace std;

struct S {
	char lc, rc;
	int len, pre, suf, res;
};

S op(S x, S y) {
	return S {
		x.lc,
		y.rc,
		x.len + y.len,
		x.pre != x.len || x.lc != y.lc ? x.pre : x.len + y.pre,
		y.suf != y.len || x.rc != y.rc ? y.suf : x.suf + y.len,
		max({x.res, y.res, x.rc == y.lc ? x.suf + y.pre : -1})
	};
}

S e() {
	return S {'\0', '\0', -1, -1, -1, -1};
}

int n, q;
string s;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> q;
	cin >> s;
	vector<S> v(n);
	for (int i = 0; i < n; i++)
		v[i] = S {s[i], s[i], 1, 1, 1, 1};
	atcoder::segtree<S, op, e> segt(v);
	for (int i = 1, type; i <= q; i++) {
		cin >> type;
		if (type == 2) {
			int l, r;
			cin >> l >> r;
			cout << segt.prod(l - 1, r).res << '\n';
		}
		else {
			int p;
			char c;
			cin >> p >> c;
			segt.set(--p, S {c, c, 1, 1, 1, 1});
		}
	}
	return 0;
}
```

整场比赛题解：[AtCoder Beginner Contest 415 题解](https://www.luogu.com.cn/article/iy3ew0ei)。

---

### 题解 15：AT_abc415_f 题解

- 作者：I_am_kunzi（UID 765452）
- 发布时间：2025-07-20 13:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rllfxxpy

# AT_abc415_f 题解

### 题目翻译

给你一个长度为 $ N $ 的字符串 $ S$，有以下两种操作，共 $ Q $ 次：

1. 第一种操作，格式为 $ 1 $ $ i $ $ x$，即将 $ S_i $ 的值更改为 $ x$；

2. 第二种操作，格式为 $ 2 $ $ l $ $ r$，即计算并输出 $ S_l \sim S_r $ 的连续相同字符的最大个数。例如：```aaaccbbbb``` 计算出的答案为 $ 4$（即子串 ```bbbb```）；```bbaaabb``` 计算出的答案为 $ 3$（即子串 ```aaa```）；```x``` 计算出的答案为 $ 1$（即子串 ```x```）。

### 题目思路

~~易得本题做法为线段树，且有多倍经验，如 [P4513 小白逛公园](https://www.luogu.com.cn/problem/P4513)。~~

上面一段显然不假，但我们还是要把为什么用线段树的思路顺一遍。

下面称原题面中的操作一为修改操作，操作二为查询操作，“连续相同字符的最大个数”为 $ ans$。

首先，如果我们处理每次查询操作时都遍历一遍 $ S_l \sim S_r$，那么最坏复杂度是 $ O(N Q) $ 的，无法接受。所以本题肯定需要一些算法。

不妨先思考一个简单的情况。如果这 $ Q $ 次操作中只有查询操作，但每次的 $ l , r $ 不同，应该怎么解决呢？

当然，我们通常会用线段树处理这种区间操作，而 $ ans $ 是可合并的。如果到这一步还想不到线段树，那么不妨考虑这个思路：处理区间操作的办法之一就是拆成两个长度相等或差一的区间，分别计算答案后再合并，所以我们只需要想办法记录一些东西，使得答案可以根据这些东西合并即可，而这个思想可以用线段树实现。所以我们先讲解合并 $ ans $ 的部分。（因为下一段有点长，所以将其分割成了若干条有序列表。）

1. 我们分别记录下包含左右端点的 $ ans $ 及这段的字符种类，再记录下整段的 $ ans$。为了方便，可以把这些变量定义成结构体。

2. 关于记下包含左右端点的 $ ans $ 的原因，我们可以这样考虑：若最终 $ ans $ 包含左右端点，显然需要记录左右端点的 $ ans$；若最终 $ ans $ 在整段的中间位置，那么在不断对半拆开区间的过程中，一定有若干个区间使得最终 $ ans $ 的一部分是某个区间包含左端点或右端点的 $ ans$。故需要记录每个区间包含左右端点的 $ ans$。

3. 合并时第一段包含左端点的 $ ans $ 作为整段的包含左端点的 $ ans$；第二段包含右端点的 $ ans $ 作为整段的包含右端点的 $ ans$。

4. 如果整段的 $ ans $ 包含左端点或右端点，那么可以通过左右端点的合并（需要判断这两段的字符种类是否相同）来更新 $ ans $ 的值。

5. 如果整段的 $ ans $ 在这段字符串的中间位置，则不需要记下具体位置。因为两边还有字符，会将这段包围起来，这段字符串就无法在后续合并的过程中作为左右端点来更新答案，所以不需要单独记录中间部分的字符种类及 $ ans$。

6. 但只做这些操作还是不够的。如果 ``` ba ``` 和 ``` aa ``` 合并，合并后的整个字符串 ``` baaa ``` 的包含右端点的 $ ans $ 就会出现问题，正确的长度应该为 $ 3$，但如果只将第二段包含右端点的 $ ans = 2 $ 作为整段的包含右端点的 $ ans$，则实际得出的 $ ans = 2$，这就错了。

7. 所以我们需要记录下一段字符串的所有字符是否全部相同，或在合并过程中特判这一点。具体反例可参考第 $ 6 $ 条。

8. 但这样还不行。如果在查询操作合并答案的过程中，代码中用一个全是 $ 0 $ 的 $ ans $ 变量来更新答案，那么包含左端点或右端点的 $ ans $ 就会被更新成 $ 0$（具体看这个答案变量的位置在合并的左边还是右边）。所以我们还需要定义这个结构体的判断相等的符号，合并答案的时候也需要判断是否有一方为 $ 0$，如果有的话，让答案等于另一方。

这样就可以完成两段字符的 $ ans $ 合并操作了。至于修改操作，可以对原字符串的 $ S_i $ 修改之后，把线段树中所有含 $ S_i $ 的区间全部更新一遍即可。当然我们发现，当递归找到 $ S_i $ 的时候，这个过程中的所有区间恰好是线段树中所有包含 $ S_i $ 的区间。所以，修改操作也用这个思路顺下来了。

至于查询操作，和一般的线段树是一样的，直接查就可以了。最后返回合并好的答案。

### 题目代码

我翻了翻排行榜，前几名大部分用的都是 ```atcoder::segtree```。但我不太会这个东西，所以还是写的完整线段树。代码长度可能较长，但加入注释还是能理解的。

[这份代码是特判所有字符是否相同的。](https://atcoder.jp/contests/abc415/submissions/67775504)

[这份代码是定义 ``` bool ``` 变量判断的。](https://atcoder.jp/contests/abc415/submissions/67775604)

两份代码只有定义存储答案的结构体和合并操作时有区别。

---

### 题解 16：题解：AT_abc415_f [ABC415F] Max Combo

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-07-19 21:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/88itvpv0

## 思路分析

线段树板子题。

我们对于每一个区间，维护左右边界的字符及其连续的数量，区间长度和区间内最长连续字符数即可。

合并的时候一般情况下直接取最左边或者最右边，当中间的字符一样的时候可以合并出一个新的区间统计到区间内最长连续字符数中。

特别注意中间可以合并的是不是直接和边界接上了。注意区分左右区间，注意细节不要打错。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, m; char c[500005], s;
struct val {
	char lc, rc; int lv, rv, mv, ln;
	inline void set(char c) {
		lv = rv = mv = ln = 1; lc = rc = c;
	}
	inline val operator+(const val& r) {
		val ret = { 0 };
		ret.lc = lc; ret.rc = r.rc;
		ret.lv = lv; ret.rv = r.rv;
		ret.mv = max(mv, r.mv);
		ret.ln = ln + r.ln;
		if (rc == r.lc) {
			if (lv == ln) ret.lv = ln + r.lv;
			if (r.rv == r.ln) ret.rv = r.ln + rv;
			ret.mv = max(ret.mv, rv + r.lv);
		}
		return ret;
	}
};
struct seg_tree {
	struct node { int l, r; val v; }re[500005 << 2];
	inline void pup(int p) { re[p].v = re[p << 1].v + re[p << 1 | 1].v; }
	inline void build(int l, int r, int p) {
		re[p].l = l; re[p].r = r;
		if (l == r) return re[p].v.set(c[l]);
		build((l + r >> 1) + 1, r, p << 1 | 1);
		build(l, (l + r >> 1), p << 1); pup(p);
	}
	inline void ins(int cp, char cc, int p) {
		if (re[p].l == re[p].r) return re[p].v.set(cc);
		if (cp <= re[p << 1].r) ins(cp, cc, p << 1);
		else ins(cp, cc, p << 1 | 1); pup(p);
	}
	inline val que(int l, int r, int p) {
		if (re[p].l >= l && re[p].r <= r) return re[p].v;
		if (l > re[p << 1].r) return que(l, r, p << 1 | 1);
		if (r <= re[p << 1].r) return que(l, r, p << 1);
		return que(l, r, p << 1) + que(l, r, p << 1 | 1);
	}
}sgt;
signed main(){
	ios::sync_with_stdio(0);
	cin >> n >> m >> (c + 1); sgt.build(1, n, 1);
	for (int i = 1, o, l, r; i <= m; ++i)
		if (cin >> o >> l, o & 1) cin >> s, sgt.ins(l, s, 1);
		else cin >> r, cout << sgt.que(l, r, 1).mv << endl;
}
```

---

