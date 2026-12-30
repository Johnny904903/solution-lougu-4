# AT_aalc001_c セグメント木上の二分探索

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_c

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A = (A_1, A_2, \ldots, A_N)$。

你需要处理 $Q$ 个操作。每个操作有以下三种类型之一：

- `1 i x`：将 $A_i$ 修改为 $x$。
- `2 l t`：请输出满足 $\displaystyle \sum_{i=l}^{r} A_i \geq t$ 的 $l \leq r \leq N$ 的最小整数 $r$。若不存在这样的 $r$，请输出 $N+1$。
- `3 r t`：请输出满足 $\displaystyle \sum_{i=l}^{r} A_i \geq t$ 的 $1 \leq l \leq r$ 的最大整数 $l$。若不存在这样的 $l$，请输出 $0$。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ Q\ A_1\ A_2\ \ldots\ A_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

每个操作有以下三种格式之一：

> $1\ i\ x$

> $2\ l\ t$

> $3\ r\ t$

## 输出格式

设 $q$ 为所有第 $2$、$3$ 类型查询的数量。请按给定顺序输出 $q$ 行答案，第 $j$ 行输出第 $j$ 个类型为 $2$ 或 $3$ 的查询的答案。

## 样例

### 样例输入 #1

```text
5 8
2 1 3 0 4
2 2 4
3 5 5
1 3 1
2 2 4
3 5 5
2 4 5
3 2 4
2 1 2
```

### 样例输出 #1

```text
3
3
5
3
6
0
1
```

### 样例输入 #2

```text
1 6
0
2 1 1
3 1 1
1 1 1000000000
2 1 1000000000
3 1 1000000000
2 1 1000000000000000
```

### 样例输出 #2

```text
2
0
1
1
2
```

## 提示

### 样例说明 1

对于查询 $1$，$A_2=1 < 4$，但 $A_2+A_3=4$，因此输出 $3$。

对于查询 $2$，$A_3+A_4+A_5=7$，而 $A_4+A_5=4$，因此输出 $3$。

第 $3$ 个查询将 $A$ 修改为 $(2,1,1,0,4)$。

对于查询 $4$，$A_2+A_3+A_4=2<4$，但 $A_2+A_3+A_4+A_5=6$，因此输出 $5$。

对于查询 $5$，$A_4+A_5=4<5$，但 $A_3+A_4+A_5=5$，因此输出 $3$。

对于查询 $6$，$A_4+A_5=4<5$，不存在满足条件的 $r$，因此输出 $6$。

对于查询 $7$，$A_1+A_2=3<4$，不存在满足条件的 $l$，因此输出 $0$。

对于查询 $8$，$A_1=2$，因此输出 $1$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 10^9$
- 对于类型 $1$ 查询，$1 \leq i \leq N$，$0 \leq x \leq 10^9$
- 对于类型 $2$ 查询，$1 \leq l \leq N$，$1 \leq t \leq 10^{15}$
- 对于类型 $3$ 查询，$1 \leq r \leq N$，$1 \leq t \leq 10^{15}$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AALC001C 题解&浅谈线段树(3)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-13 18:28
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/yeugjc05

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)


# 关于线段树上二分

## 引入

观察题目，发现直接二分，二分之后在线段树上查询区间和，复杂度是 $O(n \times \log^2 n)$ 的，可过。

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
ll n,a[maxn],q,tr[maxn*4];
void pushup(ll u)
{
	tr[u]=tr[u*2]+tr[u*2+1];
}
void build(ll u,ll l,ll r)
{
	if(l==r) return tr[u]=a[l],void();
	ll mid=(l+r)/2;
	build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll x)
{
	if(l==r) return tr[u]=x,void();
	ll mid=(l+r)/2;
	if(pos<=mid) modify(u*2,l,mid,pos,x);
	else modify(u*2+1,mid+1,r,pos,x);
	pushup(u);
}
ll query(ll u,ll l,ll r,ll ql,ll qr)
{
	if(ql<=l&&r<=qr) return tr[u];
	ll mid=(l+r)/2,ans=0;
	if(ql<=mid) ans+=query(u*2,l,mid,ql,qr);
	if(mid<qr) ans+=query(u*2+1,mid+1,r,ql,qr);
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
		else if(op==2)
		{
			ll l,t,lo,hi=n,ans=n+1;
			cin>>l>>t,lo=l;
			while(lo<=hi)
			{
				ll mid=(lo+hi)/2;
				if(query(1,1,n,l,mid)>=t) ans=mid,hi=mid-1;
				else lo=mid+1;
			}
			cout<<ans<<"\n";
		}
		else
		{
			ll r,t,lo=1,hi,ans=0;
			cin>>r>>t,hi=r;
			while(lo<=hi)
			{
				ll mid=(lo+hi)/2;
				if(query(1,1,n,mid,r)>=t) ans=mid,lo=mid+1;
				else hi=mid-1;
			}
			cout<<ans<<"\n";
		}
	}
}
```
:::

但我们能成功的原因是 $n \le 2 \times 10^5$，如果开到 $n \le 4 \times 10^6$，就过不了了，需要 $O(n \log n)$ 的方法，这时候就要用线段树上二分了（线段树上二分和二分加线段树不同）。

## 线段树上二分的实现

显然，在线段树上二分的时候，要先查离查询端点最近且不超过查询范围的块。

如果这个区间的和大于等于 $t$，那么答案就在这个块里了，先查左儿子，如果左儿子有返回值则直接返回，否则返回右儿子的返回值。

如果这个块的区间和比 $t$ 小，那么答案绝对不在这个区间里，就把这个区间的和减掉。

因为我们访问到了这个块，那么它的父亲的区间和一定比 $t$ 大，所以这个块一定是它的父亲的左儿子。

因为在前面没有返回，所以这个块的父亲的前面的块的区间和肯定都被减掉了，右儿子不需要考虑之前的区间的和了，只需要考虑自己这个区间的和。

至此，我们得到了线段树上二分的核心实现。

# 回到题目

[luogu link](/problem/AT_aalc001_c)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_c)

## Solution

刚才已经讲过一遍了，不再阐述，但是线段树二分可以代替需要线段树 `check` 的任何二分。

## Code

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
ll n,a[maxn],q,tr[maxn*4];
void pushup(ll u)
{
	tr[u]=tr[u*2]+tr[u*2+1];
}
void build(ll u,ll l,ll r)
{
	if(l==r) return tr[u]=a[l],void();
	ll mid=(l+r)/2;
	build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll x)
{
	if(l==r) return tr[u]=x,void();
	ll mid=(l+r)/2;
	if(pos<=mid) modify(u*2,l,mid,pos,x);
	else modify(u*2+1,mid+1,r,pos,x);
	pushup(u);
}
ll query_r(ll u,ll l,ll r,ll ql,ll &sum)
{
	if(r<ql) return -1;
	if(ql<=l)
	{
		if(tr[u]<sum) return sum-=tr[u],-1;
		if(l==r) return l;
	}
	ll mid=(l+r)/2,ans=query_r(u*2,l,mid,ql,sum); // 注意：找右端点先找左儿子，找左端点先找右儿子
	if(~ans) return ans; // ~ans 相当于 ans!=-1
	return query_r(u*2+1,mid+1,r,ql,sum);
}
ll query_l(ll u,ll l,ll r,ll qr,ll &sum) 
{
	if(l>qr) return -1;
	if(r<=qr)
	{
		if(tr[u]<sum) return sum-=tr[u],-1;
		if(l==r) return l;
	}
	ll mid=(l+r)/2,ans=query_l(u*2+1,mid+1,r,qr,sum); // 注意：找右端点先找左儿子，找左端点先找右儿子
	if(~ans) return ans; // ~ans 相当于 ans!=-1
	return query_l(u*2,l,mid,qr,sum);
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
		else if(op==2)
		{
			ll l,t,ans;
			cin>>l>>t,ans=query_r(1,1,n,l,t),cout<<(~ans?ans:n+1)<<"\n";
		}
		else
		{
			ll r,t,ans;
			cin>>r>>t,ans=query_l(1,1,n,r,t),cout<<(~ans?ans:0)<<"\n";
		}
	}
}
```
:::

---

### 题解 2：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：_Z_2014_H_（UID 1621097）
- 发布时间：2026-11-26 18:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pqqljhnt

由于区间和显然随着 $r$ 的增加或 $l$ 的减小而增大，所以具有单调性。我们可以对于每一个询问，二分 $l$ 和 $r$。然后使用线段树或树状数组及其他可以支持单点修改，区间查询和的数据结构查询区间和判断即可，这里使用树状数组维护。
### 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define pq priority_queue
#define Ump unordered_map
#define st first
#define nd second
#define M(x,y) memset((x),(y),sizeof(x))
#define INF 0x3f3f3f3f3f3f3f3f
#define inf LLONG_MAX
#define Inf INT_MAX
#define inF 0x3f3f3f3f
using namespace std;
int n,q,a[200010],tr[200010];
void modify(int x,int k) {
    while (x<=n) {
        tr[x]+=k;
        x+=x&-x;
    }
}
int query(int x) {
    int sum=0;
    while (x) {
        sum+=tr[x];
        x-=x&-x;
    }
    return sum;
}
bool check(int l,int r,int t) {
    return query(r)-query(l-1)>=t;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> q;
    for (int i=1;i<=n;i++) {
        cin >> a[i];
        modify(i,a[i]);
    }
    while (q--) {
        int op,x,y;
        cin >> op >> x >> y;
        if (op==1) {
            int lax=query(x)-query(x-1);
            modify(x,y-lax);
        }
        else if (op==2) {
            int l=x,r=n,ans=n+1;
            while (l<=r) {
                int mid=(l+r)/2;
                // cout <<mid<<" "<<check(x,mid,y)<<'\n';
                if (check(x,mid,y)) {
                    ans=mid;
                    r=mid-1;
                }
                else {
                    l=mid+1;
                }
            }
            cout <<ans<<'\n';
        }
        else {
            int l=1,r=x,ans=0;
            while (l<=r) {
                int mid=(l+r)/2;
                if (check(mid,x,y)) {
                    ans=mid;
                    l=mid+1;
                }
                else {
                    r=mid-1;
                }
            }
            cout <<ans<<'\n';
        }
    }
    return 0;
}
```

---

### 题解 3：AT_aalc001_c セグメント木上の二分探索 题解

- 作者：Lin_Yi_Rui（UID 1126422）
- 发布时间：2026-11-17 10:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e5k3v023

非“线段树上二分”做法。

查找 $\sum_{i=l}^r A_i\ge t$ 的 $l\le r \le N$ 的最小整数 $r$。   
查找 $\sum_{i=l}^r A_i\ge t$ 的 $1\le l \le r$ 的最大整数 $l$。

显然可以直接二分答案，   
检查答案为 $mid$ 时，$\sum A_i \ge t$ 是否成立。需要用线段树快速查询 $\sum A_i$。

```cpp
#include<iostream>

using namespace std;
typedef long long ll;

const int N = 2e5+5;
int n,m,q; 
ll a[N];

struct node {
	ll val;
}tr[4*N];

void pushup(int u) {
	tr[u].val = tr[u<<1].val+tr[u<<1|1].val;
}
void build(int u,int l,int r) {
	if(l == r) {
		tr[u].val = a[l];
		return ;
	}
	int mid = l+((r-l)>>1);
	build(u<<1,l,mid);
	build(u<<1|1,mid+1,r);
	pushup(u);
}

void update(int u,int l,int r,int s,ll w) {
	if(l == r) {
		tr[u].val = w;
		return ;
	}
	int mid = l+((r-l)>>1);
	if(s <= mid) update(u<<1,l,mid,s,w);
	else update(u<<1|1,mid+1,r,s,w);
	pushup(u);
}

ll query(int u,int l,int r,int s,int t) {
	if(s > t) return 0;
	if(s <= l && r <= t)
		return tr[u].val;
	int mid = l+((r-l)>>1);
	ll ans = 0;
	if(s <= mid) ans += query(u<<1,l,mid,s,t);
	if(mid < t) ans += query(u<<1|1,mid+1,r,s,t);
	return ans;
}

int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> q;
	for(int i = 1; i <= n; ++i) {
		cin >> a[i];
	}
	build(1,1,n);
	while(q--) {
		int opt;
		cin >> opt;
		if(opt == 1) {
			int i;
			ll x;
			cin >> i >> x;
			update(1,1,n,i,x);
		} else if(opt == 2){
			int L;
			ll t;
			cin >> L >> t;
			int l = L,r = n;
			while(l < r) {
				int mid = (l+r)>>1;
				if(query(1,1,n,L,mid) >= t) r = mid;
				else l = mid+1;
			} 
			cout << (query(1,1,n,L,l)>=t?l:n+1) << '\n';
		} else {
			int R;
			ll t;
			cin >> R >> t;
			int l = 1,r = R;
			while(l < r) {
				int mid = (l+r+1)>>1;
				if(query(1,1,n,mid,R) >= t) l = mid;
				else r = mid-1;
			} 
			cout << (query(1,1,n,l,R)>=t?l:0) << '\n';
		}
	}
	return 0;
}
```

---

### 题解 4：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：ToastBread（UID 545809）
- 发布时间：2026-10-17 15:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lk43904y

可爱的分块！

对于每个块，我们维护块内所有元素的和。

对于查询，考虑一个暴力的过程：
- 先暴力处理端点所在块的过程。
- 我们每次暴力向后将整块加到答案，如果答案 $\geq x$，就回退这次整块的贡献，在这个块中搜一遍来确定答案；否则就继续下一个块。

不难发现，记块长为 $B$，这个暴力查找的复杂度为 $O(B+\frac{n}{B})$ 的，在 $B=\sqrt{n}$ 时有最优复杂度 $O(\sqrt{n})$。

至于单点改，直接修改这个数并更新块内和就完事了。

甚至比很多线段树跑得快！可爱的分块！

[提交记录](https://atcoder.jp/contests/aalc001/submissions/80095334)

```cpp
#include<bits/stdc++.h>
using namespace std;
#define homo_number 114514
#define mod 998244353
//#define mod 1000000007
#define int long long
int n,m,a[500005],op,l,r,x;
int blksz,blknum,belong[500005];
int tag[5005],sum[5005],st[5005],ed[5005],sz[5005];
void build()//建块
{
    blksz=sqrt(n);
    for(int i = 1;; i++)
    {
        st[i]=(i-1)*blksz+1;
        ed[i]=i*blksz;
        if(ed[i]>=n)
        {
            ed[i]=n;
            blknum=i;
            break;
        }
    }
    for(int i = 1; i <= blknum; i++)
    {
        for(int j = st[i]; j <= ed[i]; j++)
        {
            belong[j]=i;
            sum[i]+=a[j];//初始化块内元素和
        }
        sz[i]=ed[i]-st[i]+1;
    }
    return;
}
void add(int l,int d)//单点修改
{
    sum[belong[l]]-=a[l];
    a[l]=d;
    sum[belong[l]]+=a[l];
    return;
}
int queryl(int l,int x)//从左端点开始
{
    int ret=0;
    for(int i = l; i <= ed[belong[l]]; i++)//先暴力处理左端点所在的块
    {
        ret+=a[i];
        if(ret>=x) return i;//注意如果左端点找到了就直接返回
    }
    for(int i = belong[l]+1; i <= blknum; i++)//暴力扫块
    {
        ret+=sum[i];
        if(ret>=x)//答案在这个块内，开始枚举
        {
            ret-=sum[i];//回退这个块的贡献
            for(int j = st[i]; j <= ed[i]; j++)//枚举所有元素
            {
                ret+=a[j];
                if(ret>=x) return j;
            }
        }
    }
    return n+1;//没有找到
}
int queryr(int r,int x)//同queryl，注意枚举的顺序
{
    int ret=0;
    for(int i = r; i >= st[belong[r]]; i--)
    {
        ret+=a[i];
        if(ret>=x) return i;
    }
    for(int i = belong[r]-1; i >= 1; i--)
    {
        ret+=sum[i];
        if(ret>=x)
        {
            ret-=sum[i];
            for(int j = ed[i]; j >= st[i]; j--)
            {
                ret+=a[j];
                if(ret>=x) return j;
            }
        }
    }
    return 0;
}
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i = 1; i <= n; i++) cin>>a[i];
    build();
    for(int i = 1; i <= m; i++)
    {
        cin>>op>>l>>x;
        if(op==1) add(l,x);
        else if(op==2) cout<<queryl(l,x)<<'\n';
        else cout<<queryr(l,x)<<'\n';
    }
    return 0;
}
```

---

### 题解 5：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 21:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y6wreqr2

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

普通二分显然是 $\mathrm O(\log^2 n)$ 的。

线段树二分，顾名思义，就是在线段树上二分。

由于线段树具有在每个节点二叉的特点，所以在每个节点可以用一种和二分类似的方法向左、右子节点移动。

---

以 [AALC001C](https://atcoder.jp/contests/aalc001/tasks/aalc001_c) 为例，本题需要你第一个前、后缀和不小于 $t$ 的位置。

再以前缀和为例，如果父节点的权值和都小于 $t$，那就可以直接返回。  
否则如果左子结点的权值和小于 $t$，查询右子节点，否则查询左子结点。

那么不难写出代码。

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
	
	struct Sgt { int l, r, w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = sgt[ls].w + sgt[rs].w; }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r, a[l] };
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r) { sgt[u].w = k; return ; }
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (x <= mid) update(ls, x, k);
		if (x > mid)  update(rs, x, k);
		push_up(u);
	}
	inline int query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
		int mid = sgt[u].l + sgt[u].r >> 1, sum = 0;
		if (l <= mid) sum += query(ls, l, r);
		if (r > mid)  sum += query(rs, l, r);
		return sum;
	}
	inline int getl (const int &u, const int &x)
	{
		if (x > sgt[u].w) return sgt[u].r + 1;
		if (sgt[u].l == sgt[u].r) return sgt[u].l;
		if (x > sgt[ls].w) return getl(rs, x - sgt[ls].w);
		else return getl(ls, x);
	}
	inline int getr (const int &u, const int &x)
	{
		if (x > sgt[u].w) return sgt[u].l - 1;
		if (sgt[u].l == sgt[u].r) return sgt[u].l;
		if (x > sgt[rs].w) return getr(ls, x - sgt[rs].w);
		else return getr(rs, x);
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
			int l, t; scanf("%lld %lld", &l, &t);
			if (l > 1) t += query(1, 1, l - 1);
			printf("%lld\n", getl(1, t));
		}
		else
		{
			int l, t; scanf("%lld %lld", &l, &t);
			if (l < n) t += query(1, l + 1, n);
			printf("%lld\n", getr(1, t));
		}
	}
	return 0;
}
```

:::

---

### 题解 6：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 10:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s4veq0fl

板子线段树二分

### 题意

维护一个支持单点修改的非负整数序列。每次询问给定区间的一个端点和目标值 $t$，求满足区间和 $\ge t$ 的最大合法区间对应的另一端点。

### 做法

线段树维护区间和，查询时在线段树上二分。

给定左端点 $l$，向右找最小 $r$：从左往右遍历线段树，若当前节点完全在 $[l,n]$ 内且区间和 $< t$，则整段不够，减去该段和后继续向右；否则递归进入子节点，先左后右，走到叶子即为答案。
给定右端点 $r$，向左找最大 $l$：对称地，从右往左遍历，先查右儿子再查左儿子。

由于序列元素非负，区间和随区间扩大单调不减，因此二分正确。每次查询 $O(\log n)$，总复杂度 $O((n+q)\log n)$。注意 $t$ 最大 $10^{15}$，使用 long long。

### AC code

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N = 2e5 + 5;
int n;
int tree[N << 2];
int a[N];
void pushup(int u){
	tree[u] = tree[u << 1] + tree[u << 1 | 1];
}
void build(int u,int l,int r){
	if(l == r){
		tree[u] = a[l];
		return;
	}
	int mid = l + r >> 1;
	build(u << 1,l,mid);
	build(u << 1 | 1,mid + 1,r);
	pushup(u);
}
void update(int u,int l,int r,int x,int c){
	if(l == r){
		tree[u] = c;
		return;
	}
	int mid = l + r >> 1;
	if(x <= mid){
		update(u << 1,l,mid,x,c);
	}else{
		update(u << 1 | 1,mid + 1,r,x,c);
	}
	pushup(u);
}
int query(int u,int l,int r,int L,int R){
	if(r < L || l > R){
		return 0;
	}
	if(L <= l && r <= R){
		return tree[u];
	}
	int mid = l + r >> 1;
	return query(u << 1,l,mid,L,R) + query(u << 1 | 1,mid + 1,r,L,R);
}
int query2(int u,int l,int r,int L,int t){
	if(l == r){
		return l;
	}
	int mid = l + r >> 1;
	if(L > mid){
		return query2(u << 1 | 1,mid + 1,r,L,t);
	}
	int sum = query(u << 1,l,mid,L,mid);
	if(sum >= t){
		return query2(u << 1,l,mid,L,t);
	}
	return query2(u << 1 | 1,mid + 1,r,mid + 1,t - sum);
}
int query3(int u,int l,int r,int R,int t){
	if(l == r){
		return l;
	}
	int mid = l + r >> 1;
	if(R <= mid){
		return query3(u << 1,l,mid,R,t);
	}
	int sum = query(u << 1 | 1,mid + 1,r,mid + 1,R);
	if(sum >= t){
		return query3(u << 1 | 1,mid + 1,r,R,t);
	}
	return query3(u << 1,l,mid,mid,t - sum);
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
			int i,x;
			cin >> i >> x;
			update(1,1,n,i,x);
		}else if(ops == 2){
			int l,t;
			cin >> l >> t;
			if(query(1,1,n,l,n) < t){
				cout << n + 1 << endl;
			}else{
				cout << query2(1,1,n,l,t) << endl;
			}
		}else{
			int r,t;
			cin >> r >> t;
			if(query(1,1,n,1,r) < t){
				cout << 0 << endl;
			}else{
				cout << query3(1,1,n,r,t) << endl;
			}
		}
	}
	return 0;
}
```

---

### 题解 7：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：fdd1_（UID 2125067）
- 发布时间：2026-11-26 18:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3lgoxcf7

给出一种题解区没有的思路：树状数组 + 二分。

题目大意
---

给出一个长度为 $n$ 的序列，随后给出 $m$ 个操作，一共有三种操作。

- `1 i x`：将 $A_i$ 修改为 $x$。
- `2 l t`：请输出满足 $\displaystyle \sum_{i=l}^{r} A_i \geq t$ 的 $l \leq r \leq N$ 的最小整数 $r$。若不存在这样的 $r$，请输出 $N+1$。
- `3 r t`：请输出满足 $\displaystyle \sum_{i=l}^{r} A_i \geq t$ 的 $1 \leq l \leq r$ 的最大整数 $l$。若不存在这样的 $l$，请输出 $0$。

思路解析
---

我们可以用一个树状数组维护序列的前缀和。

对于第一种操作，我们直接 add 即可。

对于第二种操作，我们可以二分右端点，然后判断区间权值和即可。

同理，对于第三种操作，二分左端点即可。

总复杂度 $O(m \log^{2} n)$。

~~码量是线段树的不知道多少倍。~~

代码展示
---

```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m;
long long a[200010]; 
long long t[200010];
void add(int y,long long x){//前缀和维护单点加操作 
	for(int i=y;i<=n;i+=(i&-i)){
		t[i]+=x;
	}
}
long long get(int x){//得到前缀 
	long long res=0;
	for(int i=x;i>0;i-=(i&-i)){
		res+=t[i];
	}
	return res;
}
long long query(int x,int y){//区间权值和 
	return get(y)-get(x-1);
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++){
		add(i,a[i]);//初始化 
	}
	while(m--){
		int op;
		long long x,y;
		cin>>op>>x>>y;
		if(op==1){
			add(x,-a[x]);//减去原来的
			a[x]=y;
			add(x,a[x]);//加上现在的 
		}else if(op==2){
			int l=x;
			int r=n;
			int ans=n+1;//记得：没有答案输出 n+1 
			//下为二分右端点 
			while(l<=r){
				int mid=(l+r)/2;
				if(query(x,mid)>=y){
					ans=mid;
					r=mid-1;
				}else{
					l=mid+1;
				}
			} 
			cout<<ans<<"\n";
		}else{
			int l=1;
			int r=x;
			int ans=0;//记得：没有答案输出 0 
			//下为二分左端点 
			while(l<=r){
				int mid=(l+r)/2;
				if(query(mid,x)>=y){
					ans=mid;
					l=mid+1;
				}else{
					r=mid-1;
				}
			} 
			cout<<ans<<"\n";
		}
	}
	return 0; 
}
```
谢谢观看。

---

### 题解 8：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：Beacon_wolf（UID 690669）
- 发布时间：2026-10-26 14:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4gt3fs07

我们要找最小的 $r$ 使得 $[l, r]$ 的和 $\geq t$。等价于：在区间 $[l, N]$ 上，找最小的位置 $r$，使得前缀和 $S(r) - S(l-1) \geq t$，即 $S(r) \geq S(l-1) + t$。

考虑在线段树上做从 $l$ 开始向右的二分查找。

对称地，找最大的 $l$ 使得 $\sum_{i=l}^{r} A_i \geq t$，便可以从右往左二分。

[AC Code](https://atcoder.jp/contests/aalc001/submissions/80403000)

---

### 题解 9：题解：AT_aalc001_c セグメント木上の二分探索

- 作者：aTawa（UID 1394479）
- 发布时间：2026-10-19 20:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fk9auwgu

# Binary Search on a Segment Tree AtCoder - aalc001_c
线段树上二分。

本来线段树上二分好像只有用户自创的板子题，现在有 AtCoder 官方提供的板子题了，好耶！

对于修改操作，单点改即可，出门右转 [线段树一](https://www.luogu.com.cn/problem/P3372 "线段树一")。

对于查询操作，我们判断非解是容易的，只需要选择合法的最大区间查一下，判断是不是大于等于 $k$。但是具体的位置应该怎么求呢？

观察数据范围，注意到每个值时时刻刻都不会为负数。所以当确定一个端点时，另一个端点的位置与区间的和一定是有单调性的。这启发我们在查询时二分另一个端点位置，用区间求和来判断，从而得到 $O(n \log^2 n)$ 的写法，足以通过本题。

线段树本身就是一个二分分而治之的结构，我们可以在它上面进行二分，意为在线段树上走到对应的位置，而不是在外面使用二分，用线段树来 check。

以第二个操作举例，由于我们要尽可能右端点靠左，所以在当前区间中，如果左儿子的和已经大于等于要查询的值，就递归到左儿子中，否则就递归到右儿子中，此时查询的值减去左儿子的和。当其代表的区间长度为 $1$ 时，答案就是当前所在的位置。第三个操作同理。

由于题目对其中一个端点进行了限制，而写法为另一个端点是 $1$ 或 $n$ 时更简单，我们可以在查询时将目标值加上从头到另一个端点（左闭右开）的值，以保证答案的正确性。

参考代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define re register
#define endl '\n'
#define D(a) cout << #a << " : " << a << " "
#define nl cout << "\n"
const int N = 2e5+10;
struct TREE{
	long long sum;
	TREE operator + (const TREE &a) const{return{sum+a.sum};}
}tr[N*4]; 
int n,q;
int a[N];
int ls(int p) {return p*2;}
int rs(int p) {return p*2+1;}
int mid(int l,int r) {return (l+r)/2;}
void build(int p,int l,int r){
	if (l == r){
		tr[p].sum = a[l]; return;
	}
	build(ls(p),l,mid(l,r)); build(rs(p),mid(l,r)+1,r); 
	tr[p] = tr[ls(p)] + tr[rs(p)];
}
TREE qry(int p,int l,int r,int L,int R){
	if (R < 1 || l > n) return {0ll};
	if (L <= l && r <= R) return tr[p];
	TREE res = {0ll};
	if (L <= mid(l,r)) res = res + qry(ls(p),l,mid(l,r),L,R);
	if (mid(l,r) < R) res = res + qry(rs(p),mid(l,r)+1,r,L,R);
	return res;
}
void upd(int p,int l,int r,int x,int c){
	if (l == r){
		tr[p].sum = c; return;
	}
	if (x<=mid(l,r)) upd(ls(p),l,mid(l,r),x,c);
	else upd(rs(p),mid(l,r)+1,r,x,c);
	tr[p] = tr[ls(p)] + tr[rs(p)];
}
int search(int p,int l,int r,long long x){
	if (l == r) return l;
	if (tr[ls(p)].sum >= x) return search(ls(p),l,mid(l,r),x);
	else return search(rs(p),mid(l,r)+1,r,x-tr[ls(p)].sum);
}
int query(int p,int l,int r,long long x){
	if (l == r) return l;
	if (tr[rs(p)].sum >= x) return query(rs(p),mid(l,r)+1,r,x);
	else return query(ls(p),l,mid(l,r),x-tr[rs(p)].sum);
} 
signed main(){
	cin >> n >> q;
	for (int i=1;i<=n;i++) cin >> a[i];
	build(1,1,n);
	while (q--){
		long long op,x,y; cin >> op >> x >> y;
		if (op == 1) upd(1,1,n,x,y);
		else if (op == 2) {
			if (qry(1,1,n,x,n).sum < y) cout << n + 1 << "\n";
			else cout << search(1,1,n,qry(1,1,n,1,x-1).sum+y) << "\n";
		}else{
			if (qry(1,1,n,1,x).sum < y) cout << 0 << "\n";
			else cout << query(1,1,n,qry(1,1,n,x+1,n).sum+y) << "\n";
		}
	}
	return 0;
}
```

---

### 题解 10：AT_aalc001_c セグメント木上の二分探索 题解

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-10-13 16:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6qlp6fcb

## 题意简述

需要处理三种操作。

第一种操作：单点修改。

第二种操作：给定区间左端点，求出使得区间和大于等于输入的数 $x$ 的最小右端点。

第三种操作：给定区间左端点，求出使得区间和大于等于输入的数 $x$ 的最大左端点。

## 思路

考虑使用一棵线段树维护单点修改和区间查询。每次查询操作时在线段树上二分求出满足条件的答案。

具体地，我们可以使用线段树快速求出当前二分区间的和。

对于第二种操作，初始令二分左端点等于给出的左端点，二分右端点等于 $n$。若当前区间和大于等于输入的区间和 $x$，将右端点向左移动，否则将左端点向右移动。

对于第三种操作，初始令二分左端点等于 $1$，二分右端点等于给出的右端点，若当前区间和小于输入的区间和 $x$，将右端点向左移动，否则将左端点向右移动。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e5+10;
int tre[maxn*4];
int a[maxn];
int n,m;
void build(int id,int l,int r)//建树
{
    if(l==r)
    {
        tre[id]=a[l];
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);
    build(id*2+1,mid+1,r);
    tre[id]=tre[id*2]+tre[id*2+1];
}
void modify(int id,int l,int r,int x,int y)//单点修改
{
    if(l==r)//已经递归到叶子结点
    {
        tre[id]=y;
        return;
    }
    int mid=(l+r)/2;
    if(x<=mid)
        modify(id*2,l,mid,x,y);
    if(x>mid)
        modify(id*2+1,mid+1,r,x,y);
    tre[id]=tre[id*2]+tre[id*2+1];//更新信息
}
int query(int id,int l,int r,int ql,int qr)//区间查询和
{
    if(ql<=l&&qr>=r)
        return tre[id];
    int mid=(l+r)/2;
    int ans=0;
    if(ql<=mid)
        ans+=(ans,query(id*2,l,mid,ql,qr));
    if(qr>mid)
        ans+=(ans,query(id*2+1,mid+1,r,ql,qr));
    return ans;
}
int find(int st,int ed,int x)//二分
{
    int L=st,R=ed;
    int ans=-1;
    while(L<=R)
    {
        int mid=(L+R)/2;
        if(query(1,1,n,mid,ed)>=x)
        {
            ans=mid;//记录当前答案
            R=mid-1;//移动右端点
        }
        else
            L=mid+1;//移动左端点
    }
    return ans;
}
int Find(int st,int ed,int x)//二分
{
    int L=st,R=ed;
    int ans=-1;
    while(L<=R)
    {
        int mid=(L+R)/2;
        if(query(1,1,n,st,mid)<x)
        {
            ans=mid;//记录当前答案
            R=mid-1//移动右端点
        }
        else
            L=mid+1;//移动左端点
    }
    return ans;
}
int op;
int x,y;
int main()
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
            cin>>x>>y;
            modify(1,1,n,x,y);//单点修改
        }
        if(op==2)
        {
            cin>>x>>y;
            int idx=find(x,n,y);
            if(idx==-1)//无解
                cout<<n+1<<endl;
            else
                cout<<idx<<endl;
        }
        if(op==3)
        {
            cin>>x>>y;
            int idx=Find(1,x,y);
            if(idx==-1)//无解
                cout<<0<<endl;
            else
                cout<<idx<<endl;
        }
    }
}
```

---

