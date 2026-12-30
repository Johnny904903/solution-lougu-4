# AT_aalc001_d 転倒数

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_d

## 题目描述

给定一个长度为 $N$ 的序列 $A=(A_1,A_2,\ldots,A_N)$，其中每个元素均为 $0,1,2$ 之一。

你需要处理 $Q$ 个操作，每个操作有以下两种类型之一：

- `1 i x`：将 $A_i$ 改为 $x$。
- `2 l r`：输出序列 $(A_l,A_{l+1},\ldots,A_r)$ 的逆序对数。

这里，一个长度为 $k$ 的序列 $B=(B_1,B_2,\ldots,B_k)$ 的逆序对数，定义为满足 $1 \leq i < j \leq k$ 且 $B_i > B_j$ 的整数对 $(i, j)$ 的数量。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $Q$ $A_1$ $A_2$ $\ldots$ $A_N$  
> $\mathrm{query}_1$  
> $\mathrm{query}_2$  
> $\vdots$  
> $\mathrm{query}_Q$

每个查询按以下格式之一给出：

> $1$ $i$ $x$

> $2$ $l$ $r$

## 输出格式

假设总共有 $q$ 个类型为 $2$ 的查询。请输出 $q$ 行，第 $j$ 行输出第 $j$ 个类型为 $2$ 的查询的答案。

## 样例

### 样例输入 #1

```text
5 5
2 0 1 2 0
2 1 5
2 2 4
1 2 2
2 1 3
2 2 5
```

### 样例输出 #1

```text
5
0
2
4
```

### 样例输入 #2

```text
6 6
0 2 1 0 2 1
2 1 6
1 1 2
2 1 4
1 4 2
2 3 6
2 4 4
```

### 样例输出 #2

```text
5
5
2
0
```

## 提示

### 样例解释 1

初始时，$A=(2,0,1,2,0)$。

在执行完第 3 个查询后，$A=(2,2,1,2,0)$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 2$
- 对于类型为 $1$ 的查询，$1 \leq i \leq N$，$0 \leq x \leq 2$
- 对于类型为 $2$ 的查询，$1 \leq l \leq r \leq N$
- 输入中所有数均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AALC001D 题解&浅谈线段树(4)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-13 21:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/b62j51wa

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)

[AALC001C 题解&浅谈线段树(3)](/article/yeugjc05)

本题是普通线段树的一个习题，所以直接进入题目。

[luogu link](/problem/AT_aalc001_d)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_d)


# Solution

因为数据范围保证：$0 \le A_i \le 2$，所以逆序对只可能有 $1,0$，$2,0$ 和 $2,1$ 三种情况，所以对于一个区间，维护它的 $0,1,2$ 的个数 $cnt_0,cnt_1,cnt_2$ 和 $(1,0),(2,0),(2,1)$ 数对的个数 $cnt_{1,0},cnt_{2,0},cnt_{2,1}$。

这个也挺好合并的，因为数对 $(x,y)$ 的两个数要么在同一个块，要么在两个不同的块。在同一块的就是两个儿子的 $cnt_{x,y}$ 之和。在不同块的就利用乘法原理，有左儿子的 $cnt_x$ 乘上右儿子的 $cnt_y$ 个。

:::info[一个节点]
```cpp
struct node
{
    ll cnt0,cnt1,cnt2,cnt10,cnt20,cnt21;
    node operator+(node a) const
    {
        return {cnt0+a.cnt0,cnt1+a.cnt1,cnt2+a.cnt2,cnt10+a.cnt10+cnt1*a.cnt0,cnt20+a.cnt20+cnt2*a.cnt0,cnt21+a.cnt21+cnt2*a.cnt1}; // 合并方式
    }
}tr[maxn*4];
```
:::

对于我们要查询的区间，直接用区间查询的方法查询，但不可以直接加起来，因为块之间也有逆序对，所以也要查询 `node`，然后每次合并左右儿子的结果。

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
const ll inf=9e18,maxn=2e5+1;
const i128 Inf=1e35;
ll n,a[maxn],q;
struct node
{
    ll cnt0,cnt1,cnt2,cnt10,cnt20,cnt21;
    node operator+(node a) const
    {
        return {cnt0+a.cnt0,cnt1+a.cnt1,cnt2+a.cnt2,cnt10+a.cnt10+cnt1*a.cnt0,cnt20+a.cnt20+cnt2*a.cnt0,cnt21+a.cnt21+cnt2*a.cnt1};
    }
}tr[maxn*4];
void pushup(ll u)
{
    tr[u]=tr[u*2]+tr[u*2+1]; 
}
void update(ll u,ll x)
{
    tr[u]={(x==0),(x==1),(x==2),0,0,0};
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
    node ans={0,0,0,0,0,0};
    if(ql<=mid) ans=ans+query(u*2,l,mid,ql,qr);
    if(qr>mid) ans=ans+query(u*2+1,mid+1,r,ql,qr);
    return ans;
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
            cin>>l>>r;
            node nd=query(1,1,n,l,r);
            cout<<nd.cnt10+nd.cnt20+nd.cnt21<<"\n";
        }
    }
}
```
:::

---

### 题解 2：题解：AT_aalc001_d 転倒数

- 作者：hat_factory（UID 1636127）
- 发布时间：2026-10-14 09:21
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kaac069p

数学题？

## 中文题面

有两个操作，需要实现一个数据结构，支持把 $A_i$ 改为 $x$ 和为查询 $[l, r]$ 这个区间内的逆序对。

## 思路

注意到 $A_i$ 最大只有 2，则逆序对只可能有 $(1, 0), (2, 0), (2, 1)$ 这三种情况，于是考虑统计 0、1、2 的数量。

设 c0 为区间内 0 的数量，c1 为区间内 1 的数量，c2 为区间内 2 的数量，cnt 为区间逆序对总数，则 pushup 应为：

$$
cnt_{ls} + cnt_{rs} + c2_{ls} \times (c0_{ls} + c1_{ls}) + c1_{ls} \times c0_{rs}
$$

:::info[如果你写的是平衡树]

我是这样写的。

则应该考虑当前节点产生的逆序对。
设当前节点为 pos，值为 val，那 pushup 应该加上：

$$
c2_{ls} \times ([val_{pos} = 0] + [val_{pos} = 1]) + ([val_{pos} = 2]) \times (c0_{ls} + c1_{ls}) + [val_{pos} = 1] \times c0_{rs}
$$

其中 $[P]$ 表示当 $P$ 为真时为 1，否则为 0。

合并一下，完整的 pushup：

$$
cnt_{ls} + cnt_{rs} + (c2_{ls} + [val_{pos} = 2]) \times (c0_{ls} + [val_{pos} = 0] + c1_{ls} + [val_{pos} = 1]) + (c1_{ls} + [val_{pos} = 1]) \times (c0_{rs} + [val_{pos} = 0])
$$

因为 $val_{pos} = 1, 2, 3$ 中只有一个会满足，所以可以这样写。

注意 `+` 的优先级是大于 `==` 所以需要打上括号。

:::

由于这题是单点修改所以不用 pushdown。

## AC Code

record: <https://atcoder.jp/contests/aalc001/submissions/80026060>

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, q;

mt19937 rd(chrono::high_resolution_clock::now().time_since_epoch().count());

struct Treap {
    struct node {
        int val;
        unsigned pr;
        int sz;
        int l, r;
        int c0, c1, c2;
        long long cnt;
    } tr[200005];

    int rt;

    void pushup(int p) {
        tr[p].cnt = tr[tr[p].l].cnt + tr[tr[p].r].cnt + (long long)(tr[tr[p].l].c2 + (tr[p].val == 2)) * (tr[tr[p].r].c1 + tr[tr[p].r].c0 + !tr[p].val + (tr[p].val == 1)) + (long long)(tr[tr[p].l].c1 + (tr[p].val == 1)) * (tr[tr[p].r].c0 + !tr[p].val);
        tr[p].c0 = tr[tr[p].l].c0 + tr[tr[p].r].c0 + !tr[p].val;
        tr[p].c1 = tr[tr[p].l].c1 + tr[tr[p].r].c1 + (tr[p].val == 1);
        tr[p].c2 = tr[tr[p].l].c2 + tr[tr[p].r].c2 + (tr[p].val == 2);
        tr[p].sz = tr[tr[p].l].sz + tr[tr[p].r].sz + 1;
    }

    void split(int p, int qs, int &x, int &y) {
        if (!p) {
            x = y = 0;
            return;
        }
        if (tr[tr[p].l].sz + 1 <= qs) {
            x = p;
            split(tr[p].r, qs - tr[tr[p].l].sz - 1, tr[p].r, y);
        } else {
            y = p;
            split(tr[p].l, qs, x, tr[p].l);
        }
        pushup(p);
    }

    int merge(int x, int y) {
        if (!x || !y) {
            return x | y;
        }
        if (tr[x].pr < tr[y].pr) {
            tr[x].r = merge(tr[x].r, y);
            pushup(x);
            return x;
        } else {
            tr[y].l = merge(x, tr[y].l);
            pushup(y);
            return y;
        }
    }
} tr;

int main() {
    cin >> n >> q;
    for (int i = 1; i <= n; i++) {
        int a;
        cin >> a;
        tr.tr[i].val = a;
        tr.tr[i].pr = rd();
        tr.tr[i].sz = 1;
        tr.tr[i].l = tr.tr[i].r = 0;
        tr.tr[i].c0 = (a == 0);
        tr.tr[i].c1 = (a == 1);
        tr.tr[i].c2 = (a == 2);
        tr.tr[i].cnt = 0LL;
        tr.rt = tr.merge(tr.rt, i);
    }
    while (q--) {
        int op, l, r;
        cin >> op >> l >> r;
        if (op == 1) {
            int x, y, z;
            tr.split(tr.rt, l - 1, x, y);
            tr.split(y, 1, y, z);
            tr.tr[y].val = r;
            tr.tr[y].pr = rd();
            tr.tr[y].sz = 1;
            tr.tr[y].l = tr.tr[y].r = 0;
            tr.tr[y].c0 = (r == 0);
            tr.tr[y].c1 = (r == 1);
            tr.tr[y].c2 = (r == 2);
            tr.tr[y].cnt = 0LL;
            tr.rt = tr.merge(x, tr.merge(y, z));
        } else {
            int x, y, z;
            tr.split(tr.rt, l - 1, x, y);
            tr.split(y, r - l + 1, y, z);
            cout << tr.tr[y].cnt << '\n';
            tr.rt = tr.merge(x, tr.merge(y, z));
        }
    }
    return 0;
}
```

---

### 题解 3：题解：AT_aalc001_d 転倒数

- 作者：woden（UID 1124941）
- 发布时间：2026-10-22 21:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v972hxcs

发现 $0\le A_i \le 2$，容易发现区间内的逆序对只有 $(1,0),(2,1),(2,0)$，因此我们只需要维护区间 $0,1,2$ 的个数，记为 $cnt0,cnt1,cnt2$，则合并区间 $L,R$ 时的答案即为 $cnt1(L)\times cnt0(R)+cnt2(L)\times cnt1(R) + cnt2(L)\times cnt0(R)+ans(L)+ans(R)$，其中 $ans(S)$ 表示区间 $S$ 的逆序对数。

::::success[code]
```cpp
const int N=2e5+99;
int n,q;
int a[N];
struct node{
	ll cnt0,cnt1,cnt2;
	ll val;
}t[N<<2];
node merge(node a,node b){
	node res;
	res.cnt0=a.cnt0+b.cnt0;
	res.cnt1=a.cnt1+b.cnt1;
	res.cnt2=a.cnt2+b.cnt2;
	res.val=a.cnt1*b.cnt0+a.cnt2*b.cnt0+a.cnt2*b.cnt1+a.val+b.val;
	return res;
}
void pushup(int rt){
	int ls=rt<<1,rs=rt<<1|1;
	t[rt]=merge(t[ls],t[rs]);
}
void build(int rt,int l,int r){
	if(l==r){
		if(a[l]==0){
			t[rt]={1,0,0,0};
		}else if(a[l]==1){
			t[rt]={0,1,0,0};
		}else{
			t[rt]={0,0,1,0};
		}
		return;
	}
	int mid=l+r>>1;
	int ls=rt<<1,rs=rt<<1|1;
	build(ls,l,mid);
	build(rs,mid+1,r);
	pushup(rt);
//	cout<<rt<<' '<<l<<' '<<r<<' '<<t[rt].val<<endl;
}
void update(int rt,int l,int r,int x,int val){
	if(l==r){
		if(val==0){
			t[rt]={1,0,0,0};
		}else if(val==1){
			t[rt]={0,1,0,0};
		}else{
			t[rt]={0,0,1,0};
		}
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
	node resl={0,0,0,0},resr={0,0,0,0};
	if(ql<=mid){
		resl=query(ls,l,mid,ql,qr);
	}
	if(mid<qr){
		resr=query(rs,mid+1,r,ql,qr);
	}
	return merge(resl,resr);
}
signed main(){
//	freopen("xxx.in","r",stdin);
//	freopen("xxx.out","w",stdout);
	fst;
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

### 题解 4：题解：AT_aalc001_d 転倒数

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-10-14 14:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/13tqqgzo

## 题意简述

维护一棵支持单点修改区间，查询逆序对个数的线段树。

## 思路

注意到 $a_i$ 的范围很小，所以我们可以直接通过维护区间内每个数的出现次数。每次合并时对于每个数在答案中累加上它前面比它小的所有数的出现次数。

使用线段树维护以下几种信息：

- 区间中 $0$ 的出现次数。
- 区间中 $1$ 的出现次数。
- 区间中 $2$ 的出现次数。
- 区间逆序对数。

那么在合并时，一个右子树的 $1$ 贡献即为左子树的 $0$ 的个数，所以整棵右子树 $1$ 的贡献即为右子树中 $1$ 的个数乘上左子树中 $0$ 的个数。

同理，整棵右子树的 $2$ 的贡献即为右子树中 $2$ 的个数乘上左子树中数字 $1$ 和数字 $0$ 的总数。

剩下三种信息维护并不难，只需要把左右子树中的出现次数相加即可，读者可以尝试自己实现。

合并部分代码：

---

```cpp
node pushup(node x,node y) 
{
    node ans;
    ans.num+=x.sum1*y.sum0;//后半部分0的个数乘上前半部分1的个数
    ans.num+=x.sum2*y.sum0;//后半部分2的个数乘上前半部分1的个数
    ans.num+=x.sum2*y.sum1;//后半部分2的个数乘上前半部分1的个数
    ans.num+=x.num+y.num;//累加答案
    ans.sum0=x.sum0+y.sum0;//累计0的个数
    ans.sum1=x.sum1+y.sum1;//累计1的个数
    ans.sum2=x.sum2+y.sum2;//累计2的次数
    return ans;
}
```

其他部分只需要按照普通单点修改区间查询线段树模版写就可以了。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+10;
struct node
{
    int num=0;
    int sum0=0,sum1=0,sum2=0;//初始化
}tre[4*maxn];
int a[maxn];
node pushup(node x,node y)//合并左右子树
{
    node ans;
    ans.num+=x.sum1*y.sum0;
    ans.num+=x.sum2*y.sum0;
    ans.num+=x.sum2*y.sum1;
    ans.num+=x.num+y.num;
    ans.sum0=x.sum0+y.sum0;
    ans.sum1=x.sum1+y.sum1;
    ans.sum2=x.sum2+y.sum2;
    return ans;
}
void build(int id,int l,int r)//建树
{
    if(l==r)
    {
        tre[id].num=0;
        if(a[l]==0)
            tre[id].sum0=1;
        if(a[l]==1)
            tre[id].sum1=1;
        if(a[l]==2)
            tre[id].sum2=1;
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);
    build(id*2+1,mid+1,r);
    tre[id]=pushup(tre[id*2],tre[id*2+1]);
}
void modify(int id,int l,int r,int x,int y)
{
    if(l==r)//修改
    {
        tre[id].num=tre[id].sum0=tre[id].sum1=tre[id].sum2=0;
        if(y==0)
            tre[id].sum0=1;
        if(y==1)
            tre[id].sum1=1;
        if(y==2)
            tre[id].sum2=1;
        return;
    }
    int mid=(l+r)/2;
    if(x<=mid)//在左子树
        modify(id*2,l,mid,x,y);
    else//在右子树
        modify(id*2+1,mid+1,r,x,y);
    tre[id]=pushup(tre[id*2],tre[id*2+1]);
}
node query(int id,int l,int r,int ql,int qr)
{
    node ans;
    if(r<ql||qr<l)//不在查询区间
        return ans;//返回空
    if(l>=ql&&r<=qr)//完全被查询区间包含
        return tre[id];
    int mid=(l+r)/2;
    return pushup(query(id*2,l,mid,ql,qr),query(id*2+1,mid+1,r,ql,qr));
}
int n,m;
int op;
int l,r;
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
            cin>>l>>r;
            modify(1,1,n,l,r);//单点修改
        }
        else
        {
            cin>>l>>r;
            cout<<query(1,1,n,l,r).num<<endl;
        }
    }
}
```

---

### 题解 5：题解：AT_aalc001_d 転倒数

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-13 16:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pdh4tlos

注意到 $a_i$ 只有 $0,1,2$，显然我们直接可以在线段树里维护答案。

线段树维护四个东西：$0,1,2$ 的个数，答案 $inv$。

考虑左右子树合并：

- 数的个数是简单的，左右相加就行了；

- 答案就是左子树的答案加右子树的答案，然后让右子树的 $2$ 和左子树的 $0,1$ 配逆序对、右子树的 $1$ 和左子树的 $0$ 配逆序对：

$$
inv_u = inv_{ls(u)} + inv_{rs(u)} + (c0_{ls(u)}+c1_{ls(u)})c2_{rs(u)}+c0_{ls(u)}c1_{rs(u)}
$$

查答案直接查，修改正常改。

时间 $O(n\log n)$。

```cpp
const int N = 2e5 + 2 ;
int n,q,a[N] ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	struct st {
		ll cnt[3],inv ;
		st () {cnt[0] = cnt[1] = cnt[2] = inv = 0 ;}
	}t[N << 2] ;
	inline st merge (const st &a,const st &b) {
		st c ;
		c.cnt[0] = a.cnt[0] + b.cnt[0] ;
		c.cnt[1] = a.cnt[1] + b.cnt[1] ;
		c.cnt[2] = a.cnt[2] + b.cnt[2] ;
		c.inv = a.inv + b.inv + a.cnt[1] * b.cnt[0] + a.cnt[2] * b.cnt[0] + a.cnt[2] * b.cnt[1] ;
		return c ;
	}
	inline void pushup (fi u) {
		t[u] = merge(t[ls(u)],t[rs(u)]) ;
	}
public :
	inline void build (fi u,fi l,fi r) {
		if (l == r) {
			t[u].cnt[0] = t[u].cnt[1] = t[u].cnt[2] = 0 ;
			t[u].cnt[a[l]] = 1 ;
			t[u].inv = 0 ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u) ;
	}
	inline void update (fi u,fi l,fi r,fi x,fi k) {
		if (l == r) {
			t[u].cnt[0] = t[u].cnt[1] = t[u].cnt[2] = 0 ;
			t[u].cnt[k] = 1 ;
			t[u].inv = 0 ;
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
		re int op,x,k,l,r ;
		read(op) ;
		if (op == 1) {
			read(x,k) ;
			T.update(1,1,n,x,k) ;
		}
		if (op == 2) {
			read(l,r) ;
			write(T.query(1,1,n,l,r).inv,endl) ;
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

### 题解 6：题解：AT_aalc001_d 転倒数

- 作者：aTawa（UID 1394479）
- 发布时间：2026-10-19 21:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uuckztg2

### Inversion Count AtCoder - aalc001_d

一开始看到有单点改，还有求区间逆序对数量，不知如何下手。仔细看数据范围 $0 \le A_i \le 2$，我突然释怀地笑。

这个数据范围下的逆序对，只会形如 `2 1`，`2 0` 和 `1 0`。所以实际上只需要统计这三种格式的数量。

有一个常见的技巧，以解决此类问题。我们在线段树内的区间上维护 $0$ 的数量、$1$ 的数量、$2$ 的数量。通过上面三个信息可以维护出 `2 1`，`2 0` 和 `1 0` 的数量，求和即是答案。

前三个的维护不必多说，重点说一下之后的三个。以 `2 1` 举例：线段树节点对应的区间上，$2$ 和 $1$ 可能都在左区间，在左区间的节点信息里已经统计了。同理在右区间中的，也在右区间的节点信息里统计了。$2$ 在左区间，$1$ 在右区间的，需要我们在当前节点上统计，左端点 $2$ 的个数乘上右端点 $1$ 的个数即可。

参考代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define endl '\n'
#define D(a) cout << #a << " : " << a << " "
#define nl cout << "\n"
const int N = 2e5+10;
struct TREE{
	int cnt0,cnt1,cnt2,ans;
	TREE operator + (const TREE&a) const{
		return {cnt0+a.cnt0,cnt1+a.cnt1,cnt2+a.cnt2,ans+a.ans+cnt1*a.cnt0+cnt2*a.cnt0+cnt2*a.cnt1};
	}
}tr[N*4];
int ls(int p) {return p*2;}
int rs(int p) {return p*2+1;}
int mid(int l,int r) {return (l+r)/2;}
int a[N];
void build(int p,int l,int r){
	if (l == r){
		if (a[l] == 0) tr[p].cnt0 = 1;
		else if (a[l] == 1) tr[p].cnt1 = 1;
		else tr[p].cnt2 = 1;
		return;
	}
	build(ls(p),l,mid(l,r));
	build(rs(p),mid(l,r)+1,r);
	tr[p] = tr[ls(p)] + tr[rs(p)];
}
void upd(int p,int l,int r,int x,int c){
	if (l == r){
		tr[p].cnt0 = tr[p].cnt1 = tr[p].cnt2 = 0;
		if (c == 0) tr[p].cnt0 = 1;
		else if (c == 1) tr[p].cnt1 = 1;
		else tr[p].cnt2 = 1;
		return;
	} 
	if (x<=mid(l,r)) upd(ls(p),l,mid(l,r),x,c);
	else upd(rs(p),mid(l,r)+1,r,x,c);
	tr[p] = tr[ls(p)] + tr[rs(p)];
}
TREE qry(int p,int l,int r,int L,int R){
	if (L <= l && r <= R) return tr[p];
	TREE res = {0,0,0,0};
	if (L <= mid(l,r)) res = res + qry(ls(p),l,mid(l,r),L,R);
	if (mid(l,r)<R) res = res + qry(rs(p),mid(l,r)+1,r,L,R);
	return res;
}
int n,q;
signed main(){
	cin >> n >> q;
	for (int i=1;i<=n;i++) cin >> a[i];
	build(1,1,n);
	while (q--){
		int op,x,y; cin >> op >> x >> y;
		if (op == 1){
			upd(1,1,n,x,y);
		}else{
			cout << qry(1,1,n,x,y).ans << "\n";
		}
	}
	return 0;
}
```

---

### 题解 7：题解：AT_aalc001_d 転倒数

- 作者：starowo（UID 1253524）
- 发布时间：2026-10-13 21:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lp19l6e0

题意就是在序列上执行单点修改及查询区间逆序对数，序列值域 $[0,2]$。

考虑线段树。因为值域极小，只可能有 $(2,1)$，$(2,0)$，$(1,0)$ 三种逆序对，可以对于每个树节点统计 $0,1,2$ 的个数，`pushup` 时，将当前树节点答案加上跨左右儿子区间的答案即可。

设 $cnt_{x,0/1/2}$ 为树节点 $x$ 的 $0$、$1$、$2$ 个数，$ls$、$rs$ 为左右儿子，那么统计答案时就为左右儿子区间分别的逆序对数加上 $cnt_{ls,2}\times cnt_{rs,0}+cnt_{ls,2}\times cnt_{rs,1}+cnt_{ls,1}\times cnt_{rs,0}$。

实现细节见代码。

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define mid ((l+r)>>1)
using namespace std;
const int N=2e5+5,inf=1e18;
int a[N],t[N<<2],tag[N<<2],cnt[N<<2][3];
void push_up(int x){
	cnt[x][0]=cnt[ls(x)][0]+cnt[rs(x)][0];
	cnt[x][1]=cnt[ls(x)][1]+cnt[rs(x)][1];
	cnt[x][2]=cnt[ls(x)][2]+cnt[rs(x)][2];
	t[x]=t[ls(x)]+t[rs(x)]+cnt[ls(x)][2]*cnt[rs(x)][0]+cnt[ls(x)][1]*cnt[rs(x)][0]+cnt[ls(x)][2]*cnt[rs(x)][1];
} 
void build(int x,int l,int r){
	if(l==r){
		t[x]=0;
		cnt[x][a[l]]=1;
		return ;
	}
	build(ls(x),l,mid);
	build(rs(x),mid+1,r);
	push_up(x);
}
void update(int x,int l,int r,int L,int k){
	if(l==r){
		cnt[x][0]=0;
		cnt[x][1]=0;
		cnt[x][2]=0;
		cnt[x][k]=1;
		t[x]=0;
		return ;
	}
	if(L<=mid) update(ls(x),l,mid,L,k);
	else update(rs(x),mid+1,r,L,k);
	push_up(x);
}
int querycnt(int x,int l,int r,int L,int R,int k){
	if(L<=l&&r<=R) return cnt[x][k];
	int res=0;
	if(L<=mid) res+=querycnt(ls(x),l,mid,L,R,k);
	if(R>mid) res+=querycnt(rs(x),mid+1,r,L,R,k);
	return res;
}
int query(int x,int l,int r,int L,int R){
	if(L<=l&&r<=R) return t[x];
	if(L<=mid&&R>mid) return query(ls(x),l,mid,L,R)+query(rs(x),mid+1,r,L,R)+querycnt(ls(x),l,mid,L,R,2)*querycnt(rs(x),mid+1,r,L,R,0)+querycnt(ls(x),l,mid,L,R,1)*querycnt(rs(x),mid+1,r,L,R,0)+querycnt(ls(x),l,mid,L,R,2)*querycnt(rs(x),mid+1,r,L,R,1);
	if(L<=mid) return query(ls(x),l,mid,L,R);
	if(R>mid) return query(rs(x),mid+1,r,L,R);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>a[i];
	build(1,1,n);
	for(int i=1;i<=m;i++){
		int op,x,y,k;
		cin>>op;
		if(op==1){
			cin>>x>>k;
			update(1,1,n,x,k);
		}else{
			cin>>x>>y;
			cout<<query(1,1,n,x,y)<<endl;
		}
	}
	return 0;
} 
```

---

### 题解 8：题解：AT_aalc001_d 転倒数

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/owcqixg8

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_d)。

区间逆序对，但是值域只有 $[0, 2]$。

可以发现，父节点的逆序对数量是他两个儿子的逆序对数量之和再加上横跨左右两个区间的逆序对数量。

注意到逆序对只可能是 $(1, 0), (2, 0), (2, 1)$，统计左右子节点的 $0, 1, 2$ 三种数的个数，暴力合并即可。

用 `Info` 维护了需要用到的值，`Info` 的 `push_up` 是合并信息的。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010;

int a[N];
namespace Segment_Tree
{
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Info { array <int, 3> sum; int Ans; };
	inline Info push_up (const Info &a, const Info &b)
	{
		Info T;
		for (int i = 0; i <= 2; i++) T.sum[i] = a.sum[i] + b.sum[i];
		T.Ans = a.Ans + b.Ans + a.sum[1] * b.sum[0] + a.sum[2] * b.sum[1] + a.sum[2] * b.sum[0];
		return T;
	}
	
	struct Sgt { int l, r; Info w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r, (Info){{a[l] == 0, a[l] == 1, a[l] == 2}, 0} };
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r) { sgt[u].w.sum[0] = sgt[u].w.sum[1] = sgt[u].w.sum[2] = 0; sgt[u].w.sum[k]++; return ; }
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
			printf("%lld\n", query(1, l, r).Ans);
		}
	}
	return 0;
}
```

:::

---

### 题解 9：题解：AT_aalc001_d 転倒数

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 11:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zad9mj8p

### 题意

维护一个支持单点修改、区间求逆序对的整数序列。保证任何时刻序列中所有元素都属于 $\{0,1,2\}$。

### 做法

注意到值域较小，考虑用线段树维护区间内 $0,1,2$ 的个数，那么合并两个子区间时，逆序对只可能产生于“左区间的较大值”和“右区间的较小值”之间。

具体来说，设当前节点由左儿子 $L$ 和右儿子 $R$ 合并而来，记 $c(v, x)$ 为节点 $v$ 中值 $x$ 的出现次数，则跨区间的逆序对贡献为：

$$
c(L,2)\cdot c(R,0) + c(L,2)\cdot c(R,1) + c(L,1)\cdot c(R,0)
$$

即 $2$ 对 $0$、$2$ 对 $1$、$1$ 对 $0$ 的配对数之和。

每次操作 $O(\log n)$，总复杂度 $O((n+q)\log n)$。

### AC code

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N = 2e5 + 5;
int n;
struct node{
	int sum0,sum1,sum2,ans;
	node(){
		sum0 = 0,sum1 = 0,sum2 = 0,ans = 0;
	}
}tree[N << 2];
int a[N];
node pushup(node a,node b){
	node c;
	c.ans = a.ans + b.ans;
	c.sum0 = a.sum0 + b.sum0;
	c.sum1 = a.sum1 + b.sum1;
	c.sum2 = a.sum2 + b.sum2;
	c.ans += (a.sum1 * b.sum0 + a.sum2 * (b.sum0 + b.sum1));
	return c;
}
void build(int u,int l,int r){
	if(l == r){
		if(a[l] == 0){
			tree[u].sum0++;
		}
		if(a[l] == 1){
			tree[u].sum1++;
		}
		if(a[l] == 2){
			tree[u].sum2++;
		}
		return;
	}
	int mid = l + r >> 1;
	build(u << 1,l,mid);
	build(u << 1 | 1,mid + 1,r);
	tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
void update(int u,int l,int r,int x,int c){
	if(l == r){
		tree[u].ans = 0;
		tree[u].sum0 = 0;
		tree[u].sum1 = 0;
		tree[u].sum2 = 0;
		if(c == 0){
			tree[u].sum0++;
		}
		if(c == 1){
			tree[u].sum1++;
		}
		if(c == 2){
			tree[u].sum2++;
		}
		return;
	}
	int mid = l + r >> 1;
	if(x <= mid){
		update(u << 1,l,mid,x,c);
	}else{
		update(u << 1 | 1,mid + 1,r,x,c);
	}
	tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
node query(int u,int l,int r,int L,int R){
	node c;
	if(r < L || l > R){
		return c;
	}
	if(L <= l && r <= R){
		return tree[u];
	}
	int mid = l + r >> 1;
	return pushup(query(u << 1,l,mid,L,R),query(u << 1 | 1,mid + 1,r,L,R));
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

---

