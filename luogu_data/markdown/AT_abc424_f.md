# AT_abc424_f [ABC424F] Adding Chords

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 哈希 hashing
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc424_f

## 题目描述

在一个圆上等间隔地标有 $N$ 个点，顺时针编号为 $1,2,\dots,N$。

现在给你 $Q$ 个询问，请依次处理。

- 画一条连接第 $A_i$ 个点和第 $B_i$ 个点的线段。如果该线段与之前已经画过的任意一条线段相交，则不画这条线段。

这里保证 $2Q$ 个整数 $A_1,\ldots,A_Q,B_1,\ldots,B_Q$ 两两不同。

对于每个询问，回答该线段是否被画出。

## 输入格式

输入由标准输入提供，格式如下：

> $N\ Q$  
> $A_1\ B_1$  
> $A_2\ B_2$  
> $\vdots$  
> $A_Q\ B_Q$

## 输出格式

输出共 $Q$ 行。对于第 $i$ 个询问，如果第 $i$ 条线段被画出，则输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
8 3
1 5
2 7
3 4
```

### 样例输出 #1

```text
Yes
No
Yes
```

### 样例输入 #2

```text
999999 4
123456 987654
888888 999999
1 3
2 777777
```

### 样例输出 #2

```text
Yes
No
Yes
No
```

## 提示

### 样例解释 1

按照输入的询问，线段的绘制如图所示。

- 第 $1$ 次询问，连接点 $1$ 和点 $5$ 的线段被画出。
- 第 $2$ 次询问，连接点 $2$ 和点 $7$ 的线段由于与第 $1$ 次询问画出的线段相交，因此没有被画出。
- 第 $3$ 次询问，连接点 $3$ 和点 $4$ 的线段被画出。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc424_f/3dc579403cd0df4a2bc6a8aa67b038584c7914c1c1a12bc5de43471095caf0f8.png)

### 数据范围

- $2 \leq N \leq 10^6$
- $1 \leq Q \leq 3\times 10^5$
- $1 \leq A_i < B_i \leq N$
- $2Q$ 个整数 $A_1,\ldots,A_Q,B_1,\ldots,B_Q$ 互不相同。
- 所有输入值为整数。

由 ChatGPT 5 翻译

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：AT_abc424_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-09-21 12:57
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/kn12yq9v

不难的题。妙妙的题。

看到各方巨神都在写线段树，我等蒟蒻瑟瑟发抖……还是树状数组好用！

随便画几个图摇一摇，就可以把题意抽象化。有一个环，每次给定两个点，就判断这两个点是否处于环上的同一个区间；如果不处于，就输出 `No`，否则输出 `Yes`；输出 `Yes` 之后，还需要根据这两个点的位置继续分割区间。

很好解决的，可以用线段树，问题在于这是个环。可能破环成链一下就行吧，但好像各方巨神的代码里都有什么 $\min$、$\max$，我看不懂。而且线段树的码量实在是有点大！

因此我这里给大家介绍的是小码量的树状数组解法。

现在只是要考虑切割以及环上问题，环上问题又可以看作是首尾相接。

有一个很神秘的做法，就是更新的时候在 $x$ 位置和 $y$ 位置分别 $+S$ 和 $-S$（显然要先保证 $x < y$），然后每次算的时候就算 $[x,y]$ 这个区间的和是否为 $0$——为 $0$ 就代表可以，非 $0$ 就不行。

至于这个 $S$ 怎么求的——只要不碰上正好加起来等于另一个的这种情况就行，可以使用随机数。

解释一下这个玩意儿的原理。如果你在 $x$ 位置和 $y$ 位置分别 $+S$ 和 $-S$ 之后，只有两种情况会不计入这对 $S$：第一种情况是之后查询的 $[a,b]$ 区间完全被 $[x,y]$ 这个区间包含，那么就根本不会触发 $x$ 和 $y$ 处的 $+S$ 和 $-S$；第二种情况是之后查询的 $[a,b]$ 区间完全包含 $[x,y]$ 这个区间，那么就会触发 $x$ 和 $y$ 两个位置的值，这样的话 $+S-S$ 抵消掉，也没了。


反观一下，第二种情况还正好完美解决了环形的状态。

如果你还没理解，可以画个图分析分析，因为直接口述确实比较抽象。

然后就结束了，代码可比线段树短多啦。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 1e6+5;
LL n,Q,c[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void Add(LL x,LL k){
    while(x<=n)
        c[x]+=k,x+=x&-x;
    return;
}
LL Ask(LL x){
    LL sum=0;
    while(x)sum+=c[x],x-=x&-x;
    return sum;
}
int main(){
    n=read(),Q=read();
    mt19937_64 num(time(0));
    while(Q--){
        LL x=read(),y=read();
        if(x>y)swap(x,y);
        LL p=Ask(y)-Ask(x-1);
        if(p){cout<<"No\n";continue;}
        cout<<"Yes\n";
        LL s=num()%1000000;
        Add(x,s);Add(y,-s);
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，还麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：starowo（UID 1253524）
- 发布时间：2025-09-25 19:39
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/gzed46an

## [AT_abc424_f](https://www.luogu.com.cn/problem/AT_abc424_f)

题目大意不过多赘述了。

首先可以在纸上画几个图，分成不交叉的情况和交叉的情况两种。

![](https://cdn.luogu.com.cn/upload/image_hosting/hwykixt7.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/zaj9dzhp.png)

我们考虑把圆拆成一条链，发现：圆内没有交叉的，拆开后的线段要么无交集，要么一条线段被另一条完全包含；而圆内有交叉的，拆开后交叉的两条线段有交集但没有包含关系。

![](https://cdn.luogu.com.cn/upload/image_hosting/cy7jvr0e.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/dq7er54x.png)

（图片顺序对应，多边形的边仅用于辅助）

对于拆开的链，我们可以用线段树维护，现在考虑如何判断是否为相交。

对于一条线段，如果它之内与它相交的线段的右端点的最大值大于此线段的右端点，或左端点最小值小于该线段左端点，则该两条线段在圆内相交。

我们可以维护一棵最大值线段树 $t$ 和一棵最小值线段树 $t2$，其中 $t$ 存每个点为起点的线段的右端点，$t2$ 存每个点为终点的线段的左端点。

## code

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define mid ((l+r)>>1)
#define il inline
using namespace std;
const ll N=1e6+5,INF=0x3f3f3f3f;
ll n,m,x,y,t[N<<2],t2[N<<2];
il void push_up1(ll x){
	t[x]=max(t[ls(x)],t[rs(x)]);
}
il void push_up2(ll x){
	t2[x]=min(t2[ls(x)],t2[rs(x)]);
}
il void build1(ll x,ll l,ll r){
	if(l==r){
		t[x]=0;
		return;
	}
	build1(ls(x),l,mid);
	build1(rs(x),mid+1,r);
	push_up1(x);
}
il void build2(ll x,ll l,ll r){
	if(l==r){
		t2[x]=INF;
		return;
	}
	build2(ls(x),l,mid);
	build2(rs(x),mid+1,r);
	push_up2(x);
}
il void update(ll x,ll s,ll l,ll r,ll p){
	if(l==r){
		t[x]=p;
		t2[x]=p;
		return;
	}
	if(s<=mid) update(ls(x),s,l,mid,p);
	else update(rs(x),s,mid+1,r,p);
	push_up1(x);
	push_up2(x);
}
il ll query1(ll x,ll L,ll R,ll l,ll r){
	if(L<=l&&R>=r){
		return t[x];
	}
	ll res=0;
	if(L<=mid) res=max(res,query1(ls(x),L,R,l,mid));
	if(R>mid) res=max(res,query1(rs(x),L,R,mid+1,r));
	return res;
}
il ll query2(ll x,ll L,ll R,ll l,ll r){
	if(L<=l&&R>=r){
		return t2[x];
	}
	ll res=INF;
	if(L<=mid) res=min(res,query2(ls(x),L,R,l,mid));
	if(R>mid) res=min(res,query2(rs(x),L,R,mid+1,r));
	return res;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	build1(1,1,n);
	build2(1,1,n);
	while(m--){
		cin>>x>>y;
		if(x>y) swap(x,y);
		ll L=x+1, R=y-1;
		if(L<=R){
			ll mn=query2(1,L,R,1,n);
			ll mx=query1(1,L,R,1,n);
			if(mn<x||mx>y){
				cout<<"No\n";
			}else{
				cout<<"Yes\n";
				update(1,x,1,n,y);
				update(1,y,1,n,x);
			}
		}else{
			cout<<"Yes\n";
			update(1,x,1,n,y);
			update(1,y,1,n,x);
		}
	}
	return 0;
}
```

---

### 题解 3：AT_abc424_f [ABC424F] Adding Chords

- 作者：WanderFreeFish（UID 831588）
- 发布时间：2025-11-24 13:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ipnailto

## Analysis

考虑能画这条线段的条件。这条线段一定会把原来的环断成两条链，我们要求：

- 不存在一次修改“横跨”这两条链。

我们可以把这个转化一下，如果在一条链中不存在只有一个端点的线段，那么这两条链就一定都满足条件。

我们为每个线段赋一个随机值 $key$，开始的位置加上 $key$，结束的位置减去 $key$。能画线段的充要条件就是这条链的和是 $0$。这样的话就随便用一个支持单点修改区间查询的数据结构维护就可以了。

## Code

```cpp
#include <iostream>
#include <algorithm>
#include <vector>
#include <random>
#include <chrono>

using ll = long long int;
const int MAXN = 1e6 + 10;
static std::mt19937 rd(std::chrono::system_clock().now().time_since_epoch().count());

int n, q;

struct BIT {
    std::vector <ll> tr;

    BIT (int l) : tr(l) {}

    int lowbit (int x) {
        return x & -x;
    }

    void update (int idx, ll val) {
        for (; idx <= n; idx += lowbit(idx))
            tr[idx] += val;
    }

    ll query (int idx) {
        ll res = 0;
        for (; idx; idx -= lowbit(idx))
            res += tr[idx];
        return res;
    }

    ll query (int l, int r) {
        return query(r) - query(l - 1);
    }
};



int main () {
    std::cin >> n >> q;

    BIT fwt(n + 10);

    while (q--) {
        int l, r; std::cin >> l >> r;

        if (l > r) std::swap(l, r);

        if (fwt.query(l, r) == 0) {
            std::cout << "Yes\n";
            ll key = rd();
            fwt.update(l, key);
            fwt.update(r, -key);
        }
        else std::cout << "No\n";
    }


    return 0;
}
```

---

### 题解 4：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：CommandSR（UID 844860）
- 发布时间：2025-11-12 14:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wkn1hc6n

## Solution

很妙的异或哈希做法。

给每条弦随机一个权值，那么查询弦是否和之前加入过的相交就相当于查询区间异或和是否为 $0$，如果异或和为 $0$ 说明里面没有弦或者完全包含，否则就是只包含一个端点，即相交。

树状数组维护单点异或和区间异或和即可。

## Code

```cpp
int n, q;
ll c[1000005];
void upd(int p, ll x) {
	for (; p <= n; p += (p & -p)) c[p] ^= x;
}
ll qry(int p) {
	ll res = 0;
	for (; p; p -= (p & -p)) res ^= c[p];
	return res;
}
int main() {
	srand(time(0));
	n = rd(), q = rd();
	while (q--) {
		int x = rd(), y = rd();
		if (x > y) swap(x, y);
		if (qry(y) == qry(x-1)) {
			cout << "Yes\n";
			int com = rand() % 1000000000;
			upd(x, com), upd(y, com);
		} else cout << "No\n";
	}
	return 0;
}
```

---

### 题解 5：别笑，你来你也过得了 F 题

- 作者：f_K_e1207（UID 1415313）
- 发布时间：2025-09-26 22:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/74x945ul

对于环上的操作，将其转到链上去考虑。考虑每一条弦，它会覆盖一段优弧和一段劣弧，在链上表示为区间 $[a,b]$ 和 $[b,a+n]$。添加一条线段，不难发现，当且仅当新的线段覆盖以前的线段的端点个数为奇数时，该线段非法。在几何意义上，表现为新的弦的两端分别在以前弦的优弧和劣弧上，显然是与先前的弦相交的。该结论也可以推广到两条以上的线段上。

此时我们就可以设计算法了，暴力数点是 $O(n^2)$ 的。计算一个可重集中数字出现次数的奇偶性，可以使用异或的方法。于是我们可以给每条弦的两个端点编号，查询的时候区间异或，使用树状数组或线段树维护即可。但是如何编号呢？按照弦的序号显然不行，例如 $1\ \text{xor}\ 2\ \text{xor}\ 3=0$。这里介绍一种方法：将每条弦的端点附上随机数进行异或。这种方法称为异或哈希，产生错误的概率仅为 $\frac{q}{2^{64}}$。~读者自证不难~。

此时实现就十分显然了，给出代码：
~~~cpp
#include<bits/stdc++.h>
using namespace std;
using i64=int64_t;
template<typename T>
struct calc
{
  T operator()(T &a,T &b)
  const{
    return a^b;
  }
};
template<typename T,typename F=calc<T>>
class BIT
{
  vector<T> tree;
  public:
    BIT(int n):tree(n){}
    void update(size_t i,T v)
    {
      F op;
      for (;i<tree.size();i+=i&-i)
        tree[i]=op(tree[i],v);
    }
    T query(size_t i,T res=0)
    {
      F op;
      for (;i;i-=i&-i)
        res=op(tree[i],res);
      return res;
    }
};
int main()
{
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int n,q,a,b;
  mt19937_64 rnd(time(0));
  cin>>n>>q;
  BIT<size_t> tr(n+1);
  while (q--)
  {
    cin>>a>>b;
    if ((tr.query(b)^tr.query(a-1))==0)
    {
      cout<<"Yes\n";
      size_t tmp=rnd();
      tr.update(a,tmp);
      tr.update(b,tmp);
    }
    else cout<<"No\n";
  }
}
~~~

---

### 题解 6：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：AFO_kunkun127（UID 758985）
- 发布时间：2025-09-27 15:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/o2as8cue

赛时想 E 苦思冥想想不出来，还剩 10min 开 F 一眼认定线段树。

## 题意

很简单，我们需要判断按顺序添加的弦是否与之前已添加的弦相交。如果相交则不添加，否则添加。

## 思路

那么怎么判断呢？对于新弦 $(l, r)$，如果在 $(l + 1, r - 1)$ 内存在之前弦的端点，并且这些端点的配对点不在同一个区间内，则新弦与已有弦相交。

具体而言，对于新弦 $(l, r)$，我们检查区间 $(l + 1, r - 1)$ 内的所有端点，如果区间内最小配对点小于 $l + 1$ 或最大配对点大于 $r - 1$，则存在相交。然后添加弦，更新配对信息。

综上，我们又要检查，又要查询区间和，不难想到使用线段树。剩下就是套板子的事：开两个线段树，一个存区间内配对点最大、一个存最小。记得初始化！

## 参考代码

```cpp
#include <bits/stdc++.h>
#define endl '\n'
using namespace std;
//typedef long long LL;
const int MAXN = 1000005, INF = INT_MAX;
int mint[4 * MAXN], maxt[4 * MAXN];

void build(int root, int l, int r)
{
	if (l == r)
	{
		mint[root] = INF;
		maxt[root] = -INF;
		return ; 
	}
	int mid = (l + r) >> 1;
	build(2 * root, l, mid); build(2 * root + 1, mid + 1, r);
    mint[root] = min(mint[2 * root], mint[2 * root + 1]);
    maxt[root] = max(maxt[2 * root], maxt[2 * root + 1]);
    return ;
}

void upd(int root, int l, int r, int pos, int v) 
{
    if (l == r) 
	{
        mint[root] = v;
        maxt[root] = v;
        return;
    }
    int mid = (l + r) >> 1;
    if (pos <= mid) upd(2 * root, l, mid, pos, v);
    else upd(2 * root + 1, mid + 1, r, pos, v);
    mint[root] = min(mint[2 * root], mint[2 * root + 1]);
    maxt[root] = max(maxt[2 * root], maxt[2 * root + 1]);
    return ;
}

pair<int, int> query(int root, int l, int r, int ql, int qr) 
{
    if (ql > r || qr < l) return {INF, -INF};
    if (ql <= l && r <= qr) return {mint[root], maxt[root]};
    int mid = (l + r) >> 1;
    pair<int, int> left = query(2 * root, l, mid, ql, qr);
    pair<int, int> right = query(2 * root + 1, mid + 1, r, ql, qr);
    return {min(left.first, right.first), max(left.second, right.second)};
}

int main()
{
	int n, q; cin >> n >> q;
	build(1, 1, n);
	while (q--)
	{
		int l, r; cin >> l >> r;
		if (l > r) swap(l, r);
		if (l + 1 <= r - 1) // 如果弦的两个端点相邻，肯定不会相交
		{
			auto res = query(1, 1, n, l + 1, r - 1);
			int minn = res.first, maxn = res.second;
			if (minn < l + 1 || maxn > r - 1) cout << "No" << endl;
			else 
			{
				cout << "Yes" << endl;
				upd(1, 1, n, l, r); upd(1, 1, n, r, l);
			}
		}
		else
		{
			cout << "Yes" << endl;
			upd(1, 1, n, l, r); upd(1, 1, n, r, l);
		}
	}
	return 0;
}

```

---

### 题解 7：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：Igunareo（UID 841638）
- 发布时间：2025-09-26 19:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2wh92dcl

喜欢我们绿题拿~~和线段树差不多长的~~ 1.2KB 树套树无脑场切掉吗？

但是真的可以拿树套树过，而且很快就能写完，虽然复杂度劣一点，不过我的树套树时限三秒能飞到一秒内。

注意到这个问题其实和环没啥关系，可以把它转化成在一条链上做。

然后画一下图就可以发现，一条新边不合法当且仅当它包含的区间有边连到外面的点，我们可以统计一下这种边的数量。

那么就只用树套树维护每个点连到后面各个点的边，然后加边时查询 $(1,l-1)\to (l+1,r-1)$ 以及 $(l+1,r-1)\to (r+1,n)$ 的边数是否为 $0$ 即可，如果 $l+1=r$ 直接默认加边，如果合法就在树套树上修改。

感觉树套树做法的代码一眼就能看出是在干啥吧。

```cpp
#include<bits/stdc++.h>
#define N 1000005
using namespace std;
int cnt=0,n,q;
int lowbit(int u){return u&-u;}
struct Ty{int val,l,r;}y[N*75];
struct Ig{
	int root;
	void update(int &u,int l,int r,int id){
		if(!u)u=++cnt;
		y[u].val++;
		if(l==r&&l==id)return;
		int mid=(l+r)/2;
		if(id<=mid)update(y[u].l,l,mid,id);
		else update(y[u].r,mid+1,r,id);
		return;
	}
	int query(int u,int l,int r,int fl,int fr){
		if(!u)return 0;
		if(l==fl&&r==fr)return y[u].val;
		int mid=(l+r)/2;
		if(fr<=mid)return query(y[u].l,l,mid,fl,fr);
		else if(fl>mid)return query(y[u].r,mid+1,r,fl,fr);
		else return query(y[u].l,l,mid,fl,mid)+query(y[u].r,mid+1,r,mid+1,fr);
	}
}w[N];
void update(int u,int v){
	for(int i=u;i<=n;i+=lowbit(i))w[i].update(w[i].root,1,n,v);
	return;
}
int query(int u,int l,int r){
	int now=0;
	for(int i=u;i;i-=lowbit(i))now+=w[i].query(w[i].root,1,n,l,r);
	return now;
}
signed main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=q;i++){
		int u,v;
		scanf("%d%d",&u,&v);
		if(u+1==v){
			printf("Yes\n");
			continue;
		}
		int flag=query(u-1,u+1,v-1)+query(v-1,v+1,n)-query(u,v+1,n);
		if(flag>0){
			printf("No\n");
			continue;
		}
		update(u,v);
		printf("Yes\n");
	}
	return 0;
}
```

---

### 题解 8：圆形？

- 作者：YU_QE（UID 1266309）
- 发布时间：2025-11-22 11:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jk9cuwuc

在一个圆上等间隔地标有 $N$ 个点？化圆为线大法好！那现在就变成了区间问题。问两个点之间有没有不完全包含的线段，然后加入这条线段。要求一个 $O(Q \log N)$ 的算法。

- 考虑暴力？直接存储询问，看看有没有不完全包含的。这样时间复杂度是 $O(Q ^ 2)$，显然超时。可以考虑优化。

  - 想想为什么不完全包含？设原来的线段左端点是 $x$，右端点是 $y$。新加入的线段左端点为 $L$，右端点为 $R$。当 $L < x < R$ 且 $y > R$，阻挡。当 $L < y < R$ 且 $x < L$，也阻挡。

- 我们似乎可以快速的找到一条可能阻挡的线段。直接找极限值。我们可以让左端点对应右端点，一一对应（简单地说，设 $V$ 为标记数组，$V_x \to y, V_y \to x$）。线段树！在询问的线段之间*左端点*对应最大的*右端点*，*右端点*对应最小的*左端点*，按照上述条件判断。然后将他们添加进线段树。

```cpp
#include <bits/stdc++.h>
constexpr int N = 1e6 + 10;
using namespace std;
int n, q;
int t[N << 2], _t[N << 2];
void push_up(int i) {
	t[i] = max(t[i << 1], t[i << 1 | 1]); 
}
void _push_up(int i) {
	_t[i] = min(_t[i << 1], _t[i << 1 | 1]);
}
void _build(int l, int r, int i) {
    if (l == r) {
        _t[i] = 1e9;
        return;
    }
    int mid = (l + r) >> 1;
    _build(l, mid, i << 1);
    _build(mid + 1, r, i << 1 | 1);
    _push_up(i);
}
void add(int l, int r, int x, int y, int i) {
	if (l == r) {
		t[i] = y;
		return;
	}
	int mid = (l + r) >> 1;
	if (mid >= x) add(l, mid, x, y, i << 1);
	if (mid < x) add(mid + 1, r, x, y, i << 1 | 1);
	push_up(i);
}
void _add(int l, int r, int x, int y, int i) {
	if (l == r) {
		_t[i] = y;
		return;
	}
	int mid = (l + r) >> 1;
	if (mid >= x) _add(l, mid, x, y, i << 1);
	if (mid < x) _add(mid + 1, r, x, y, i << 1 | 1);
	_push_up(i);
}
int query(int l, int r, int x, int y, int i) {
	if (x <= l && r <= y) return t[i];
	int mid = (l + r) >> 1;
	int p = 0;
	if (mid >= x) p = max(p, query(l, mid, x, y, i << 1));
	if (mid < y) p = max(p, query(mid + 1, r, x, y, i << 1 | 1));
	return p;
}
int _query(int l, int r, int x, int y, int i) {
	if (x <= l && r <= y) return _t[i];
	int mid = (l + r) >> 1;
	int p = n + 1;
	if (mid >= x) p = min(p, _query(l, mid, x, y, i << 1));
	if (mid < y) p = min(p, _query(mid + 1, r, x, y, i << 1 | 1));
	return p;
}
int main() {
	cin >> n >> q;
    _build(1, n, 1);
	while (q--) {
		int a, b;
		cin >> a >> b;
		int k = query(1, n, a, b, 1);
		int l = _query(1, n, a, b, 1);
        // cout << k << ' ' << l << '\n';
		if (k > b || l < a) {
			cout << "No\n";
			continue;
		} 
		cout << "Yes\n";
		add(1, n, a, b, 1);
		_add(1, n, b, a, 1);
	} 
	return 0;
} 
```
> [Link](https://atcoder.jp/contests/abc424/submissions/71094314)

感谢你用心看完。

---

### 题解 9：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：lzdll（UID 925129）
- 发布时间：2025-09-27 22:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xkxzzw78

最后 20min 才做到 F，没想到这次的 F 这么水。

这道题做法挺多的，我来说说我的赛时做法。

## 做法
首先，我们可以转化一下题意。线段不相交，就说明之前画的所有线段都是完整地在 $[l,r]$ 之中或之外的，也就是说左右端点都是一一对应的。

这种区间问题，很容易想到在树状数组上给左端点 $l$ 赋一个 $1$，右端点 $r$ 赋一个 $-1$，然后判断 $[l,r]$ 的和是不是 $0$。但是这样赋值，会导致如果某个区间的左端点和另一个区间的右端点都在 $[l,r]$ 中的话，会**误判**为 $[l,r]$ 合法。所以我们想到给左端点赋一个随机值 $x$，右端点赋值 $-x$，这样只要 $[l,r]$ 的和为 $0$，我们就可以鉴定为 $[l,r]$ 不与别的线段相交。

这样冲突的概率极低，如果实在不放心，可以开多个树状数组，赋不同的随机值。当每个树状数组上 $[l,r]$ 的和都为 $0$ 时，才判定为合法。

但是注意这里的值不能赋太大，因为一个点最多被增加 $q$ 次，所以 $x$ 的上限应在 $10^{12}$ 左右。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define R(x) x=read()
using namespace std;
inline int read() {
	int x=0,y=1;
	char e=getchar();
	while(e<'0'||e>'9') {
		if(e=='-')y=-1;
		e=getchar();
	}
	while(e>='0'&&e<='9') {
		x=(x<<1)+(x<<3)+(e^'0');
		e=getchar();
	}
	return x*y;
}
const int N=2000005;
int n,q;
int t[N];
#define lb(x) (x&(-x))
void add(int x,int k) {
	while(x<N) {
		t[x]+=k;
		x+=lb(x);
	}
}
int ask(int x) {
	int res=0;
	while(x) {
		res+=t[x];
		x-=lb(x);
	}
	return res;
}
signed main() {
	srand(time(0));
	R(n),R(q);
	while(q--){
		int R(a),R(b);
		if(a>b)swap(a,b);
		if(ask(b)-ask(a-1)!=0){
			cout<<"No\n";
		}else{
			cout<<"Yes\n";
			int x=rand()*rand()*rand()*rand()%1000000000000;
			add(a,x),add(b,-x);
		}
	}
	return 0;
}
```
[赛时提交记录](https://atcoder.jp/contests/abc424/submissions/69501183)。

---

### 题解 10：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：Fail_Void_Vanish（UID 1296826）
- 发布时间：2025-09-27 18:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mcv6fzt4

线段树做法。

对于每一条**之前**能够画出来的线段，我们可以把线段的左端点记为 `(`，右端点记为 `)`。

对于当前线段 $[A ,B]$，我们把 $[A,B]$ 之间的括号提出来，如果这个括号序列为**平衡括号序列**（空字符不算），那么这条线段能画出来；否则不能画出来。

:::info[感性理解]{open}
首先平衡括号序列的定义应该都知道，就是 `()`，`(())`，`()()` 之类的括号序列，而 `(())))` 则不是。

对于一对配对的左端点下标为 $i$，右端点下标为 $j$ 的括号 `()`，代表一条圆周上从 $i$ 连向 $j$ 的线段。

对于两条从圆周上截取的线段 $(a ,b)$ 与 $(c ,d)$（$a < b$ 且 $c < d$），如果 $a < b < c < d$ 或 $c < d < a < b$，那么线段无交，这个手玩就能明白。

但是如果 $a < c < b < d$ 或 $c < a < d < b$，两条线段必然有一个交点，这个手玩也能明白。

发现满足条件的这个式子，很像平衡括号序列于是问题就转化为了判断 $[A,B]$ 之间的括号序列是否为平衡括号序列。

:::


那么如何判断一个区间是否是平衡括号序列呢？

:::info[前置知识]{open}
记 `(` 为 $1$，`)` 为 $-1$，这样构成一个整数序列 $\{a_i\}$。

记 $pre_i = \sum\limits_{j = 1}^i a_j$，特别地，记 $pre_0 = 0$。

- 条件一：$pre_B - pre_{A - 1} = 0$，表示每个左括号和右括号数量相等。

- 条件二：对于 $\forall l\le i\le r$，满足 $pre_i - pre_{A - 1} \ge 0$。即对于任意一个前缀都要满足左括号数量多于右括号数量，否则必然不合法。
:::

那么对于新加的线段 $A$，$B$，我们有以下流程：

- 计算 $res1 = pre_B - pre_{A - 1}$ 以及 $res2 = \min\limits_{i = A}^B pre_i$。

- 如果 $[res1 = 0]$ 且 $[res2\ge 0]$ 则该区间合法，把 $A$ 改为 $1$，$B$ 改为 $-1$，输出一行 `Yes`。

- 否则输出一行 `No`。

那么 $res1$ 和 $res2$ 两个信息怎么维护呢？

不难想到用线段树维护。对于一个线段树上的区间 $[l ,r]$，记录区间和 $sum = \sum\limits_{i = l}^r a_i$ 以及以 $pre = \min\limits_{i = l}^r a_i$，实质上就是单点修改和区间查询。

那么 `pushup` 就要这么写：

$$sum_u = sum_{2u} + sum_{2u + 1}$$

$$pre_u = \min\{pre_{2u} ,sum_{2u} + pre_{2u + 1}\}$$

另外会不会有的地方即为左端点又为右端点呢？其实不会，因为题目保证所有 $A$，$B$ 互不相同。

时间复杂度为 $\mathcal O(Q \log n)$，足以通过。

:::success[实现]
```cpp
# include <bits/stdc++.h>

# define int long long
# define up(i, x, y) for (int i = x; i <= y; i++)
# define dn(i, x, y) for (int i = x; i >= y; i--)
# define inf 1e12

using namespace std;
 
inline int read(){int x = 0, f = 0;char ch = getchar();while (!isdigit(ch)) {f |= (ch == '-');ch = getchar();}while (isdigit(ch))x = (x << 1) + (x << 3) + (ch ^ 48), ch = getchar();return f ? -x : x;}
inline void write(int x){if (x < 0)putchar('-'), x = -x;if (x > 9)write(x / 10);putchar(x % 10 | 48);}
inline void writeln(int x){write(x), putchar('\n');}
inline void writesp(int x){write(x), putchar(' ');}

const int N = 1e6 + 10;

namespace lolcrying {

    struct SGT {int sum ,pre ; } tr[N << 2];
    inline void pushup(int u){
        tr[u].sum = tr[u << 1].sum + tr[u << 1 | 1].sum;
        tr[u].pre = min(tr[u << 1].pre ,tr[u << 1].sum + tr[u << 1 | 1].pre);  
    } inline void build(int u ,int l ,int r){
        if(l == r) {tr[u] = {0 ,0} ; return ;}
        int mid = ((l + r) >> 1);
        build(u << 1 ,l ,mid) ,build(u << 1 | 1 ,mid +  1 ,r);
        pushup(u);    
    } inline void add(int u ,int l ,int r ,int x ,int v){
        if(l == r) {
            tr[u].sum = v;
            tr[u].pre = tr[u].sum; // 单个节点的两个信息都是它本身值。
            return ;
        } int mid = ((l + r) >> 1);
        if(x <= mid) add(u << 1 ,l ,mid ,x ,v);
        else add(u << 1 | 1 ,mid + 1 ,r ,x ,v);
        pushup(u);
    } inline SGT query(int u ,int l ,int r ,int ql ,int qr){ // 返回 SGT 方便这样不用写两个 query。
        if(l >= ql && r <= qr) return tr[u];
        int mid = ((l + r) >> 1);
        if(ql > mid) return query(u << 1 | 1 ,mid + 1 ,r ,ql ,qr);
        else if(qr <= mid) return query(u << 1 ,l ,mid ,ql ,qr);
        else {
            SGT res1 = query(u << 1 ,l ,mid ,ql ,qr) ,res2 = query(u << 1 | 1 ,mid + 1 ,r ,ql ,qr);
            SGT res = {0 ,0};
            res.sum = res1.sum + res2.sum;
            res.pre = min(res1.pre ,res1.sum + res2.pre);
            return res;
        } 
    } signed main () {
		
        int n = read() ,Q = read();
        build(1 ,1 ,n);
        up(i ,1 ,Q) {
            int l = read() ,r = read();
            if(l > r) swap(l ,r);
            SGT res = query(1 ,1 ,n ,l ,r);
            if(res.sum == 0 && res.pre >= 0) {
                add(1 ,1 ,n ,l ,1) ,
                add(1 ,1 ,n ,r ,-1); // 左端点 & 右端点。
                puts("Yes");
            } else puts("No");
        }   
        return 0;
	}
}
signed main () {
    int T = 1;
	while (T --) lolcrying :: main ();
	return 0;
}
```
:::

---

### 题解 11：[ABC424F] Adding Chords

- 作者：XXh0919（UID 814145）
- 发布时间：2025-09-26 21:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/lj1rrrvr

初赛爆了，写个题解安抚一下我的心情。

### 题意

一个圆上均匀分布着 $N$ 个点，按顺时针方向编号为 $1,2,…,N$。

给你 $Q$ 个如下形式的查询，请按顺序处理它们：

绘制连接点 $A_i$ 和 $B_i$ 的线段。但如果该线段与已绘制的任意一条线段相交，则不绘制。

题目保证 $2Q$ 个整数 $A_1,…,A_Q, B_1,…,B_Q$ 均互不相同。

对于每个查询，请回答该线段是否被绘制。

### 解法

手玩样例可以发现，如果把这个圆断成一个序列，那么题目就变成了查询一个区间内的端点是否为偶数个。于是我们可以想到对于每一个端点打上一个标记，查询的时候就看是否统计到偶数个端点，如果是就输出 `Yes`，否则输出 `No`。

对于这个标记，我们可以搞一个随机数，每次随机出来一个数并把它塞到数据结构里，最后看区间的异或和是否为 $0$ 即可。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int N = 1e6 + 15;
constexpr int INF = 1e9;

mt19937 rnd (114514);

int n, q;
struct FenwickTree {
	int tr[N];
	int lowbit (int x) {
		return x & -x;
	}
	
	void add (int x, int k) {
		for (; x <= N - 15; x += lowbit (x)) tr[x] ^= k;
	}
	
	int sum (int x) {
		int ans = 0;
		for (; x; x -= lowbit (x)) ans ^= tr[x];
		return ans;
	}
}fw;//这里写了树状数组

int main () {
    scanf ("%d%d", &n, &q);
    while (q --) {
    	int a, b;
    	scanf ("%d%d", &a, &b);
    	int S = fw.sum (b) ^ fw.sum (a);
    	if (S != 0) puts ("No");
    	else {
    		int k = rnd ();
    		fw.add (a, k);
    		fw.add (b, k);//打标记
    		puts ("Yes");
		}
	}
    return 0;
}
```

---

### 题解 12：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：4C45（UID 1443133）
- 发布时间：2025-09-25 07:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ti81kwqp

题目求圆上交点，把它展开成一段 $[1,n]$ 的数轴，那么一条连线就变成了一个区间，两条线相交就变成了两个区间相交。

现在需要快速求出区间内有没有某个区间的一个端点。我们给区间两段各赋一个相反数权值，那么区间求和等于 $0$ 就只有完全包含或完全不包含的情况了。这个用树状数组。

然而赋相同权值可能出现其它区间各计入一端错判的情况。加个随机数就好了。

## Code

```cpp
#include<bits/stdc++.h>
#define ll long long
#define rep(i,a,b) for(ll i=a;i<=b;i++)
#define ir(i,a,b) for(ll i=b;i>=a;i--)
using namespace std;
const int maxn=1e6+1145;
ll c[maxn]; int n,q;
int lowbit(int x)
{
	return x&(-x);
}
void add(int x,ll y)
{
	for(;x<=n;x+=lowbit(x))
	{
		c[x]+=y;
	}
}
int sum(int x)
{
	int res=0;
	for(;x;x-=lowbit(x)) res+=c[x];
	return res; 
}
int main()
{
	ll c=114514;
	cin>>n>>q;
	rep(i,1,q)
	{
		int a,b;
		cin>>a>>b;
		if(sum(b-1)-sum(a)!=0)
		{
			cout<<"No\n";
		}else{
			cout<<"Yes\n";
			add(a,i*c);add(b,-i*c);
			c=(c^(c<<5)^0x4C4588884C45ll)%998244353;
		}
	}
}
```

---

### 题解 13：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：wangyishan（UID 612044）
- 发布时间：2025-09-24 18:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fo4lzrjx

我们发现一条线段 $(A_i,B_i)$ 将整个圆分成了 $(A_i,B_i)$ 和 $[1,A_i]\cup[B_i,n]$ 两个部分。

两条线段 $(A_i,B_i)$ 和 $(A_j,B_j)$ 不交当且仅当 $(A_i,B_i)$ 和 $(A_j,B_j)$ 不交。

然后就是经典套路 xor-hashing：将每条线段随机一个权值 $c_i$，添加一条线段 $(A_i,B_i)$ 就将区间  $[A_i,B_i]$ 中每个点的权值异或上 $c_i$。判断一条线段 $(A_i,B_i)$ 能否被加入只需判断 $A_i$ 点和 $B_i$ 点的权值是否相同即可。区间异或操作使用线段树维护，时间复杂度 $\mathcal{O}(n\log n)$。

详细证明见 [Xor Hashing 学习笔记](https://www.luogu.com.cn/article/vlaoj9ee)。

赛时代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
using ull = unsigned long long;
int n,q;
ull s[1000010<<2],laz[1000010<<2];
#define ls p<<1
#define rs p<<1|1
void pushup(int p){
    s[p]=s[ls]^s[rs];
}
void pushdown(int p){
    s[ls]^=laz[p],s[rs]^=laz[p];
    laz[ls]^=laz[p],laz[rs]^=laz[p];
    laz[p]=0;
}
ull query(int p,int l,int r,int k){
    if(l==r&&l==k)return s[p];
    pushdown(p);
    int mid=(l+r)>>1;
    if(k<=mid)return query(ls,l,mid,k);
    else return query(rs,mid+1,r,k);
}
void modify(int p,int l,int r,int L,int R,ull v){
    if(L<=l&&r<=R){
        laz[p]^=v;
        s[p]^=v;
        return;
    }
    pushdown(p);
    int mid=(l+r)>>1;
    if(L<=mid)modify(ls,l,mid,L,R,v);
    if(mid<R)modify(rs,mid+1,r,L,R,v);
}
mt19937_64 rng(19260817);
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin>>n>>q;
    while(q--){
        int x,y;
        cin>>x>>y;
        if(x>y)swap(x,y);
        if(query(1,1,n,x)==query(1,1,n,y)){
            cout<<"Yes\n";
            modify(1,1,n,x,y-1,rng());
        }
        else cout<<"No\n";
    }
    return 0;
}
```

---

### 题解 14：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：hjyowl（UID 807041）
- 发布时间：2025-12-14 10:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ata8bfi9

其实 F 比 E 简单。

### 思路

首先先上个线段树。

环上问题肯定是 $2$ 倍，修改肯定是把 $a$ 到 $b$，$b$ 到 $a$，$a + n$ 到 $b + n$，$b + n$ 到 $a + n$。

然后询问肯定是直接最小值和最大值的差是否合理，令 $ll$ 为 $l+1$，$rr$ 为 $r+1$，然后求出 $ll$ 到 $rr$ 的最小值和最大值求出，判断是否小于 $ll$ 和大于 $rr$，如果是就无解。

然后做完了。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace hjyowl {
const long long N = 2000010;
struct owl {
    long long l, r;
    long long mn, mx;
} tr[N * 4];
long long n, Q;
void pushup(long long u) {
    tr[u].mx = max(tr[u << 1].mx, tr[u << 1 | 1].mx);
    tr[u].mn = min(tr[u << 1].mn, tr[u << 1 | 1].mn);
}
void build(long long u, long long l, long long r) {
    tr[u].l = l, tr[u].r = r;
    tr[u].mn = 1e18, tr[u].mx = -1e18;
    if (l == r) {
        return;
    }
    long long mid = l + r >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}
void modify(long long u, long long x, long long v) {
    if (tr[u].l == tr[u].r) {
        tr[u].mn = tr[u].mx = v;
        return;
    }
    long long mid = tr[u].l + tr[u].r >> 1;
    if (x <= mid) {
        modify(u << 1, x, v);
    } else {
        modify(u << 1 | 1, x, v);
    }
    pushup(u);
}
long long querymn(long long u, long long l, long long r) {
    if (l <= tr[u].l && tr[u].r <= r) {
        return tr[u].mn;
    }
    long long mid = tr[u].l + tr[u].r >> 1;
    long long res = 1e18;
    if (l <= mid) {
        res = min(res, querymn(u << 1, l, r));
    }
    if (r > mid) {
        res = min(res, querymn(u << 1 | 1, l, r));
    }
    return res;
}
long long querymx(long long u, long long l, long long r) {
    if (l <= tr[u].l && tr[u].r <= r) {
        return tr[u].mx;
    }
    long long mid = tr[u].l + tr[u].r >> 1;
    long long res = -1e18;
    if (l <= mid) {
        res = max(res, querymx(u << 1, l, r));
    }
    if (r > mid) {
        res = max(res, querymx(u << 1 | 1, l, r));
    }
    return res;
}
long long main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    cin >> n >> Q;
    build(1, 1, 2 * n);
    while (Q--) {
        long long a, b;
        cin >> a >> b;
        long long l = a, r = b;
        if (l == r) {
            cout << "No" << endl;
            continue;
        }
        if (r < l) {
            r += n;
        }
        long long ll = l + 1, rr = r - 1;
        long long st = 1;
        if (ll <= rr) {
            long long mn = querymn(1, ll, rr), mx = querymx(1, ll, rr);
            if (mn < ll || mx > rr) {
                st = 0;
            }
        }
        if (st) {
            cout << "Yes" << endl;
            modify(1, a, b);
            modify(1, b, a);
            modify(1, a + n, b + n);
            modify(1, b + n, a + n);
        } else {
            cout << "No" << endl;
        }
    }
    return 0;
}
}  // namespace hjyowl
int main() { return hjyowl::main(); }
```

---

### 题解 15：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：hjyowl（UID 807041）
- 发布时间：2025-09-27 22:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9pvs582j

### 思路

首先断环为链。

然后把两个点映射到区间，然后用线段树维护最小值和最大值。

然后对于线段 $l,r$ 如果要画的话，必须要求 $l+1,r-1$ 之间最小值 $mn,mx$ 满足 $l \le mn$ 并且 $mx \le r$，这样肯定不会相交，就直接加上就可以了。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace hjyowl {
const long long N = 2000010;
struct owl {
    long long l, r;
    long long mn, mx;
} tr[N * 4];
long long n, Q;
void pushup(long long u) {
    tr[u].mx = max(tr[u << 1].mx, tr[u << 1 | 1].mx);
    tr[u].mn = min(tr[u << 1].mn, tr[u << 1 | 1].mn);
}
void build(long long u, long long l, long long r) {
    tr[u].l = l, tr[u].r = r;
    tr[u].mn = 1e18, tr[u].mx = -1e18;
    if (l == r) {
        return;
    }
    long long mid = l + r >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}
void modify(long long u, long long x, long long v) {
    if (tr[u].l == tr[u].r) {
        tr[u].mn = tr[u].mx = v;
        return;
    }
    long long mid = tr[u].l + tr[u].r >> 1;
    if (x <= mid) {
        modify(u << 1, x, v);
    } else {
        modify(u << 1 | 1, x, v);
    }
    pushup(u);
}
long long querymn(long long u, long long l, long long r) {
    if (l <= tr[u].l && tr[u].r <= r) {
        return tr[u].mn;
    }
    long long mid = tr[u].l + tr[u].r >> 1;
    long long res = 1e18;
    if (l <= mid) {
        res = min(res, querymn(u << 1, l, r));
    }
    if (r > mid) {
        res = min(res, querymn(u << 1 | 1, l, r));
    }
    return res;
}
long long querymx(long long u, long long l, long long r) {
    if (l <= tr[u].l && tr[u].r <= r) {
        return tr[u].mx;
    }
    long long mid = tr[u].l + tr[u].r >> 1;
    long long res = -1e18;
    if (l <= mid) {
        res = max(res, querymx(u << 1, l, r));
    }
    if (r > mid) {
        res = max(res, querymx(u << 1 | 1, l, r));
    }
    return res;
}
long long main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    cin >> n >> Q;
    build(1, 1, 2 * n);
    while (Q--) {
        long long a, b;
        cin >> a >> b;
        long long l = a, r = b;
        if (l == r) {
            cout << "No" << endl;
            continue;
        }
        if (r < l) {
            r += n;
        }
        long long ll = l + 1, rr = r - 1;
        long long st = 1;
        if (ll <= rr) {
            long long mn = querymn(1, ll, rr), mx = querymx(1, ll, rr);
            if (mn < ll || mx > rr) {
                st = 0;
            }
        }
        if (st) {
            cout << "Yes" << endl;
            modify(1, a, b);
            modify(1, b, a);
            modify(1, a + n, b + n);
            modify(1, b + n, a + n);
        } else {
            cout << "No" << endl;
        }
    }
    return 0;
}
}  // namespace hjyowl
int main() { return hjyowl::main(); }
```

---

### 题解 16：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：AAA404（UID 723198）
- 发布时间：2025-09-26 13:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rti6dalu

这不比 E 水？abc 的排题没一场正常。

打了几十场 abc 的经验告诉我们，环上线段相交是假的，直接放在序列上考虑。

然后就转化成查询序列上区间是否严格相交，不算包含。

因为是不算包含的，所以考虑异或哈希，在两个端点上异或，这样如果全包含这个区间贡献就是 $0$。

如果查询的区间异或和不为 $0$，那么不可以插入，否则直接两个端点异或上随机权值。

用 BIT 维护即可，时间复杂度：$O(q\log n)$。

---

### 题解 17：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：AnotherDream（UID 1208546）
- 发布时间：2025-09-25 11:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/72m8kou1

## 题意简述
一个圆上均匀分布 $n$ 个点。

按顺序处理 $q$ 次操作，要求是给你一条弦，判断它是否与先前加入的弦相交，如果不相交则加入，并返回每条弦的加入状态。
## 思路
首先我们要知道两条弦什么时候会相交。  
现在有两条弦 $A$ 和 $B$。  
如果 $B$ 的左端点在 $A$ 的范围内，且 $B$ 的右端点在 $A$ 的右边，那么这两条相交。  
反之亦然成立，如果 $B$ 的右端点在 $A$ 的范围内，且 $B$ 的左端点在 $A$ 的左边，那么这两条相交。 

那么可以使用线段树维护右端点在一个区间内左端点的最小值和左端点在一个区间内右端点的最大值，这样的话每次插入直接判断修改就做完了。
## 代码
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 1e6 + 10, M = 1e6 + 10;
int n,q;
//这里都是线段树，此处不在过多赘述。
struct Node {
	int l,r,x;
}s1[N<<2],s2[N<<2];
inline void merge1(Node &f,Node &l,Node &r) {
	f.l=l.l,f.r=r.r;
	f.x=max(l.x,r.x);
}
inline void merge2(Node &f,Node &l,Node &r) {
	f.l=l.l,f.r=r.r;
	f.x=min(l.x,r.x);
}
inline void build1(int rt,int l,int r) {
	s1[rt]={l,r,-INF};
	if(l==r) return;
	int mid=l+r>>1;
	build1(rt<<1,l,mid);
	build1(rt<<1|1,mid+1,r);
}
inline void build2(int rt,int l,int r) {
	s2[rt]={l,r,INF};
	if(l==r) return;
	int mid=l+r>>1;
	build2(rt<<1,l,mid);
	build2(rt<<1|1,mid+1,r);
}
inline void add1(int rt,int x,int k) {
	int l=s1[rt].l,r=s1[rt].r;
	if(l==r) {
		s1[rt].x=max(s1[rt].x,k);
		return;
	}
	int mid=l+r>>1;
	if(x<=mid) add1(rt<<1,x,k);
	else add1(rt<<1|1,x,k);
	merge1(s1[rt],s1[rt<<1],s1[rt<<1|1]);
}
inline void add2(int rt,int x,int k) {
	int l=s2[rt].l,r=s2[rt].r;
	if(l==r) {
		s2[rt].x=min(s2[rt].x,k);
		return;
	}
	int mid=l+r>>1;
	if(x<=mid) add2(rt<<1,x,k);
	else add2(rt<<1|1,x,k);
	merge2(s2[rt],s2[rt<<1],s2[rt<<1|1]);
}
inline Node ask1(int rt,int st,int ed) {
	int l=s1[rt].l,r=s1[rt].r;
	if(st<=l&&r<=ed) return s1[rt];
	int mid=l+r>>1;
	if(mid>=ed) return ask1(rt<<1,st,ed);
	if(mid+1<=st) return ask1(rt<<1|1,st,ed);
	Node a1=ask1(rt<<1,st,ed),a2=ask1(rt<<1|1,st,ed);
	Node ans;
	merge1(ans,a1,a2);
	return ans;
}
inline Node ask2(int rt,int st,int ed) {
	int l=s2[rt].l,r=s2[rt].r;
	if(st<=l&&r<=ed) return s2[rt];
	int mid=l+r>>1;
	if(mid>=ed) return ask2(rt<<1,st,ed);
	if(mid+1<=st) return ask2(rt<<1|1,st,ed);
	Node a1=ask2(rt<<1,st,ed),a2=ask2(rt<<1|1,st,ed);
	Node ans;
	merge2(ans,a1,a2);
	return ans;
}
signed main() {
	fst;
	cin>>n>>q;
	build1(1,1,n);
	build2(1,1,n);//建树
	while(q--) {
		int l,r;
		cin>>l>>r;
		if(ask1(1,l,r).x>r||ask2(1,l,r).x<l) {//根据上面的结论判断相交了
			cout<<"No\n";
		}
		else {
			cout<<"Yes\n";
			add1(1,l,r);//没有相交的话就更新线段树
			add2(1,r,l);
		}
	}
	return 0;
}

```

---

### 题解 18：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2025-09-25 15:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e0bgupq0

线段树太强大。

写一句废话：一个点只能会被一个点占，所以其对应点也只有一个。

维护 $b_i$ 为 $i$ 所在线段的另一个端点的位置。如果一个线段区间内有一个点，其另一个端点伸出了这个区间（也就是大于即将加入线段的右端点，或小于左端点），这个线段就加不了了。于是用线段树维护区间最大最小即可。详情见代码。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair <int, int>
#define pll pair <ll, ll>
#define fi first
#define se second

using namespace std;

const int N = 1e6 + 50, p = 1e9 + 7;

int n, q;
struct node {
	int mn, mx;
	node() {}
	node(int x, int y) {mn = x, mx = y;}
} t[4 * N];
node operator + (node x, node y) {
	return node(min(x.mn, y.mn), max(x.mx, y.mx));
}

void build(int k, int l, int r) {
	if (l == r) {
		t[k] = node(n + 1, -1);
		return;
	}
	int mid = (l + r) / 2;
	build(k + k, l, mid);
	build(k + k + 1, mid + 1, r);
	t[k] = t[k + k] + t[k + k + 1];
}

void modify(int k, int l, int r, int x, int z) {
	if (l == r) {
		t[k] = node(min(t[k].mn, z), max(t[k].mx, z));
		return;
	}
	int mid = (l + r) / 2;
	if (x <= mid) modify(k + k, l, mid, x, z);
	else modify(k + k + 1, mid + 1, r, x, z);
	t[k] = t[k + k] + t[k + k + 1];
}

node query(int k, int l, int r, int x, int y) {
	if (l == x && r == y) return t[k];
	int mid = (l + r) / 2;
	if (y <= mid) return query(k + k, l, mid, x, y);
	else if (x > mid) return query(k + k + 1, mid + 1, r, x, y);
	else return query(k + k, l, mid, x, mid) + query(k + k + 1, mid + 1, r, mid + 1, y);
}

void init() {

}

void solve() {
	scanf("%d%d", &n, &q);
	build(1, 1, n);
	while (q--) {
		int x, y;
		scanf("%d%d", &x, &y);
		node res = query(1, 1, n, x, y);
		if (res.mn <= x || res.mx >= y) {
			printf("No\n");
			continue;
		}
		printf("Yes\n");
		modify(1, 1, n, x, y);
		modify(1, 1, n, y, x);
	}
}

int main() {
	init();
	int t = 1;
	// scanf("%d", &t);
	while (t--) solve();
	return 0;
}
```

---

### 题解 19：题解：AT_abc424_f [ABC424F] Adding Chords

- 作者：DerRichter（UID 768951）
- 发布时间：2025-09-24 22:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oyx3klt5

AtCoder 父母何在？F 又放套路题！
## 题意
给定一个圆，圆上有 $n$ 个等距离的点。每次给定两个点，要求在这两点之间连接线段，但是如果连接后有与其相交的线段，那么不连接。求每条线段是否连接。

## 思路
让我们想象出一个圆。

![](https://cdn.luogu.com.cn/upload/image_hosting/p3dy0n40.png)

如果我们将线段视为一个个区间，那么线段相交的等价条件就是：两区间相交，且不包含。

我们可以尝试使用一个线段树记录区间和，如果区间和为 0，那么就等价于线段相交（？）

答案是否定的。前面说过，不计算包含的情况。所以我们需要一个新的思路。

相交时，有两种情况：
1. 右端点在区间内，左端点在区间左端点左边；
2. 左端点在区间内，右端点在区间右端点右边。

对于这两种情况，我们可以开两个线段树，一个记录区间最小值，另一个记录区间最大值。第一个线段树需要将区间右端点当做下标，记录左端点。另一个反之。

此外，为了减少码量，我们可以使用 C++ 中的 `template`。我们传一个 `greater/less` 到模板里面，比较时，开一个优先队列，返回堆顶即可。

:::info[代码（[记录](https://atcoder.jp/contests/abc424/submissions/69507084)）]
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int MAXN = 1e6 + 10, INF = 2e9;

struct Node {
  ll val;
};

template <typename Compare, int Initval> class SegTree {
  public:
#define MID int mid = l + r >> 1
#define GET dat[root] = comb(dat[root << 1], dat[root << 1 | 1])
#define LC  root << 1, l, mid
#define RC  root << 1 | 1, mid + 1, r
  Node dat[MAXN << 2], E = {Initval};
  int Comp(int x, int y) {
    priority_queue<int, vector<int>, Compare> pq;
    pq.push(x), pq.push(y);
    return pq.top();
  }
  Node comb(const Node &dat1, const Node &dat2) {
    return {Comp(dat1.val, dat2.val)};
  }
  void build(int root, int l, int r) {
    if (l == r) {
      dat[root] = {Initval};
      return;
    }
    MID;
    build(LC);
    build(RC);
    GET;
  }
  void modify(int root, int l, int r, int pos, ll val) {
    if (l == r) {
      dat[root].val = Comp(dat[root].val, val);
      return;
    }
    MID;
    pos <= mid ? modify(LC, pos, val) : modify(RC, pos, val);
    GET;
  }
  Node query(int root, int l, int r, int L, int R) {
    if (L <= l && R >= r)
      return dat[root];
    if (L > r || R < l)
      return E;
    MID;
    return comb(query(LC, L, R), query(RC, L, R));
  }
};

SegTree<less<int>, 0> T1;
SegTree<greater<int>, INF> T2;
int n, q;

int main() {
  cin.tie(0)->sync_with_stdio(0);
  cin >> n >> q;
  T1.build(1, 1, n), T2.build(1, 1, n);
  for (int x, y; q--;) {
    cin >> x >> y;
    int mi = T2.query(1, 1, n, x, y).val, mx = T1.query(1, 1, n, x, y).val;
    if (mi <= x || mx >= y) {
      cout << "No\n";
      continue;
    }
    cout << "Yes\n";
    T1.modify(1, 1, n, x, y), T2.modify(1, 1, n, y, x);
  }
  return 0;
}
```
:::

有没有更快的单点修改区间最小值的方法？目前已知树状数组，常数小但理论时间复杂度大，已经超过了线段树的常数。

---

