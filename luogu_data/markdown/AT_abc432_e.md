# AT_abc432_e [ABC432E] Clamp

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 线段树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc432_e

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1, A_2, \dots, A_N)$。

有 $Q$ 个查询，需要按顺序处理。每个查询有以下两种格式之一：

- `1 x y`：将 $A_x$ 的值改为 $y$。
- `2 l r`：求 $\displaystyle \sum_{1\leq i\leq N} \max(l, \min(r, A_i))$ 的值。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ Q$
>
> $A_1\ A_2\ \dots\ A_N$
>
> $\text{query}_1$
>
> $\text{query}_2$
>
> $\vdots\ $
>
> $\text{query}_Q$

这里，$\text{query}_i\ (1\leq i\leq Q)$ 表示第 $i$ 个查询，格式为以下之一：

> $1\ x\ y$

> $2\ l\ r$

## 输出格式

设 $K$ 为第二种类型查询的个数。输出共 $K$ 行，第 $i$ 行（$1\leq i\leq K$）为第 $i$ 个第二种类型查询的答案。

## 样例

### 样例输入 #1

```text
3 4
4 3 2
1 1 7
2 3 5
1 2 0
2 4 2
```

### 样例输出 #1

```text
11
12
```

### 样例输入 #2

```text
8 10
320 578 244 604 145 839 156 857
2 400 556
1 5 168
2 254 62
2 145 301
1 1 23
1 3 0
2 413 758
2 297 613
1 8 451
2 598 692
```

### 样例输出 #2

```text
3824
2032
2073
4350
3596
4884
```

## 提示

### 样例解释 1

初始时 $A=(4,3,2)$。

- 第一个查询：将 $A_1$ 改为 $7$，$A$ 变为 $(7,3,2)$。
- 第二个查询：输出 $\max(3, \min(5, 7))+\max(3, \min(5, 3))+\max(3, \min(5, 2))=5+3+3=11$。
- 第三个查询：将 $A_2$ 改为 $0$，$A$ 变为 $(7,0,2)$。
- 第四个查询：输出 $\max(4, \min(2, 7))+\max(4, \min(2, 0))+\max(4, \min(2, 2))=4+4+4=12$。

### 数据范围

- $1 \leq N \leq 5\times 10^5$
- $1 \leq Q \leq 2\times 10^5$
- $0 \leq A_i \leq 5\times 10^5$
- 对于第一种类型的查询，
    - $1 \leq x \leq N$
    - $0 \leq y \leq 5\times 10^5$
- 对于第二种类型的查询，
    - $0 \leq l,r \leq 5\times 10^5$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：AT_abc432_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-11-16 20:47
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/rt5nce3z

得亏这题我想得快，不然我就不是离青名只有两分了（

考虑题目让你干什么。说直白的就是，给你一个数组，然后会有一些修改，查询操作就是给定区间 $[l,r]$ 然后算出数组中值在 $[l,r]$ 范围内的总和加上 $l$ 乘上所有没 $l$ 大的数的个数再加上 $r$ 乘上所有比 $r$ 大的数的个数。嗯，说起来有些绕口，但是拆解之后大概就是这样子的。

注意这题它很坑，有 $l>r$ 的情况，这时候我采取的方案是直接将 $r$ 修改为 $l$，这样影响不大。

根据上面~~神秘又绕口~~的拆解我们可以知道，只需要维护数值区间范围内的个数以及总和即可。很容易发现这是一个单点修改区间查询，还愣着干什么，树状数组呀！这个就完全没必要线段树了吧，树状数组好写多了。维护两个即可，每次修改的时候先删再加。

赛后我发现对于 $l>r$ 的情况，其实都不需要搞这么多麻烦的了，直接 $n \times l$ 输出不就好了！这个原理很好懂吧。

这里放上赛时代码，在 $l>r$ 时是将 $r$ 修改为 $l$ 的，当然你也可以特判这种情况然后直接输出 $n \times l$ 对吧。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 5e5+5;
const int UP = 500002;
struct TreeP{
    LL t[N];
    void clr(){for(int i=0;i<=UP;i++)t[i]=0;return;}
    void upd(int x,LL k){while(x<=UP)t[x]+=k,x+=x&-x;return;}
    LL ask(int x){LL sm=0;while(x)sm+=t[x],x-=x&-x;return sm;}
}Sm,Ct;
LL n,Q,a[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read(),Q=read();
    for(int i=1;i<=n;i++)a[i]=read()+1;
    Sm.clr(),Ct.clr();
    for(int i=1;i<=n;i++)
        Ct.upd(a[i],1),Sm.upd(a[i],a[i]);
    while(Q--){
        int opt=read();
        if(opt==1){
            LL x=read(),y=read()+1;
            Ct.upd(a[x],-1),Sm.upd(a[x],-a[x]);
            Ct.upd(y,1),Sm.upd(y,y),a[x]=y;
        }else{
            LL l=read()+1,r=read()+1;
            if(l>r)r=l;
            LL ans=Sm.ask(r)-Sm.ask(l-1);
            ans+=Ct.ask(l-1)*l;
            ans+=(n-Ct.ask(r))*r;
            cout<<ans-n<<"\n";
        }
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc432_e [ABC432E] Clamp

- 作者：miyachn（UID 1295276）
- 发布时间：2025-11-22 08:30
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/54d13f7l

# 题解 - AT_abc432_e [ABC432E] Clamp

## 题目大意

给定一个长度为 $N$ 的整数序列 $A$，需要处理 $Q$ 次操作，操作有两种类型：

1. 修改操作：将 $A_x$ 的值改为 $y$
2. 查询操作：计算 $\displaystyle \sum_{i=1}^N \max(l, \min(r, A_i))$ 的值

其中 $1 \leq N \leq 5 \times 10^5$，$1 \leq Q \leq 2 \times 10^5$，$0 \leq A_i, l, r, y \leq 5 \times 10^5$。

---

观察查询操作，对于每个元素 $A_i$，我们可以将其值分为三种情况：

1. 如果 $A_i < l$，则贡献为 $l$
2. 如果 $l \leq A_i \leq r$，则贡献为 $A_i$
3. 如果 $A_i > r$，则贡献为 $r$

因此，我们可以将答案分解为三个部分：
- 所有小于 $l$ 的数的个数乘以 $l$
- 所有在 $[l, r]$ 范围内的数的和
- 所有大于 $r$ 的数的个数乘以 $r$

为了高效处理这些查询和更新，我们可以使用两个树状数组：
- `cnt` 树状数组：记录每个数值出现的次数
- `sum` 树状数组：记录每个数值的总和

对于查询操作 `2 l r`：
1. 计算小于 $l$ 的数的个数 `lc` 和它们的总和 `ls`
2. 计算小于等于 $r$ 的数的个数 `rc` 和它们的总和 `rs`
3. 答案 = `lc * l + (rs - ls) + (n - rc) * r`

对于修改操作 `1 x y`：
1. 从树状数组中移除原来的 $A_x$ 值
2. 更新 $A_x$ 为新值 $y$
3. 将新值 $y$ 添加到树状数组中

## 时间复杂度

- 预处理：$O(N \log M)$，其中 $M$ 是数值范围
- 单次查询/修改：$O(\log M)$
- 总复杂度：$O((N+Q) \log M)$

## 代码实现

```cpp
#include<bits/stdc++.h>
typedef long long ll;
using namespace std;
const int N=500009;
int n,q,a[N];
struct FW{
	ll c[N+5];
	void upd(int x,ll v){
		for(int i=x+1;i<=N+1;i+=i&-i) c[i]+=v;
	}
	ll query(int x){
		ll res=0;
		for(int i=x+1;i;i-=i&-i) res+=c[i];
		return res;
	}
}cnt,sum;//树状数组
signed main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
		cnt.upd(a[i],1);
		sum.upd(a[i],a[i]);//初始化
	}
	while(q--){
		int op,x,y,l,r;
		scanf("%d",&op);
		if(op==1){
			scanf("%d%d",&x,&y);
			cnt.upd(a[x],-1);
			sum.upd(a[x],-a[x]);
			a[x]=y;
			cnt.upd(a[x],1);
			sum.upd(a[x],a[x]);//更新
		}
		else{
			scanf("%d%d",&l,&r);
			if(l>r){
				printf("%lld\n",n*l);
				continue;
			}
			ll lc=cnt.query(l-1),ls=sum.query(l-1);
			ll rc=cnt.query(r),rs=sum.query(r);
			ll ans=lc*l+(rs-ls)+(n-rc)*r;
			printf("%lld\n",ans);//查询
		}
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc432_e [ABC432E] Clamp

- 作者：xsyqwq（UID 862537）
- 发布时间：2025-11-22 07:21
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/qoao30yb

考虑 $\displaystyle{\sum\limits_{i=1}^{n}\max(l,\min(r,a_i))}$。

- 当 $l \le r$ 时，原式等于以下三部分之和：

  - 序列中所有值在 $[l,r]$ 之间的元素的和。
  
  - 序列中所有值在 $[0,l)$ 之间的元素个数乘以 $l$。
 
  - 序列中所有值在 $(r,+ \infin)$ 之间的元素个数乘以 $r$。

- 当 $l > r$ 时，原式即为 $n \times l$。

考虑权值线段树，维护值域上每一个区间内元素的个数与元素权值总和。

对于操作 $1$，先在权值线段树中删去原始值，再加入新的值。注意实时维护 $a_i$。

对于操作 $2$，先查询出值域 $[l,r]$ 中的元素总和，再分别查询出值域 $[0,l)$ 与 $(r,+ \infin)$ 中的元素个数，分别乘上 $l$ 或 $r$ 即可。注意特判 $l > r$。

然后就做完了。

:::info[Code]

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define mkp make_pair
#define fi first
#define se second

const int N=5e5+10;

using namespace std;

int n,q,_n=5e5,a[N];

int cnt[N];

int t[N<<2],w[N<<2];

inline int read(){
	int ret=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9')ret=ret*10+(ch&15),ch=getchar();
	return ret*f;
}

void push_up(int now){
	t[now]=t[now<<1]+t[(now<<1)|1];
	w[now]=w[now<<1]+w[(now<<1)|1];
}

void Build(int now,int l,int r){
	if(l==r){
		t[now]=cnt[l];
		w[now]=cnt[l]*l;
		return;
	}
	int ls=now<<1,rs=(now<<1)|1,mid=(l+r)>>1;
	Build(ls,l,mid),Build(rs,mid+1,r);
	push_up(now);
}

void Add(int x,int k,int now,int l,int r){
	if(l==r){
		t[now]+=k;
		w[now]+=k*l;
		return;
	}
	int ls=now<<1,rs=(now<<1)|1,mid=(l+r)>>1;
	if(x<=mid)Add(x,k,ls,l,mid);
	else Add(x,k,rs,mid+1,r);
	push_up(now);
}

pii Query(int x,int y,int now,int l,int r){
	if(x<=l&&r<=y)return mkp(t[now],w[now]);
	int ls=now<<1,rs=(now<<1)|1,mid=(l+r)>>1;
	pii ret=mkp(0,0);
	if(x<=mid){
		pii now=Query(x,y,ls,l,mid);
		ret.fi+=now.fi,ret.se+=now.se;
	}
	if(mid+1<=y){
		pii now=Query(x,y,rs,mid+1,r);
		ret.fi+=now.fi,ret.se+=now.se;
	}
	return ret;
}

void upd(int x,int k){
	Add(a[x],-1,1,0,_n);
	a[x]=k;
	Add(a[x],1,1,0,_n);
}

int qry(int l,int r){
	if(l>r)return n*l;
	pii cnt=Query(l,r,1,0,_n);
	int ret=cnt.se;
	if(l>0){
		pii cnt1=Query(0,l-1,1,0,_n);
		ret+=cnt1.fi*l;
	}
	if(r<_n){
		pii cnt2=Query(r+1,_n,1,0,_n);
		ret+=cnt2.fi*r;
	}
	return ret;
}

signed main(){
	n=read(),q=read();
	for(int i=1;i<=n;i++)a[i]=read();
	for(int i=1;i<=n;i++)cnt[a[i]]++; 
	Build(1,0,_n);
	while(q--){
		int op=read(),x=read(),y=read();
		if(op&1)upd(x,y);
		else printf("%lld\n",qry(x,y));
	}
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc432_e [ABC432E] Clamp

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-11-22 10:33
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/pqovc8jg

树状数组板板题。

---

开树状数组对于 $x$ 维护 $[1,x]$ 中出现了几个 $A_i$ 以及它们的和。

于是就可以求值域区间和以及某个值域区间的数字数量。

直接按照题意求解答案即可。

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int tr[501005],trcnt[500105];
void add(int x,int op){
    for(int i=x+3;i<=500011;i+=(-i)&i)
    tr[i]+=op*x,trcnt[i]+=op;
}
int qry(int x){
    int ret=0;
    x+=2;
    for(int i=x+1;i;i-=(-i)&i)
    ret+=tr[i];
    return ret;
}
int cnt(int x){
    int ret=0;
    x+=2;
    for(int i=x+1;i;i-=(-i)&i)
    ret+=trcnt[i];
    return ret;
}
int a[500005];
void solve(){
    int n,q;
    cin>>n>>q;
    for(int i=1;i<=n;i++)cin>>a[i],add(a[i],1);
    while(q--){
        int op;
        cin>>op;
        int x,y;
        cin>>x>>y;
        if(op==1){
            add(a[x],-1);
            a[x]=y;
            add(a[x],1);
        }else{
            if(x>=y)cout<<n*x<<'\n';
            else cout<<qry(y)-qry(x-1)+cnt(x-1)*x+y*(cnt(500000)-cnt(y))<<'\n';
        }
    }
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
//「那么，嗯──这样──」

// 一道宛如枯树枝被折断的声音响起。
// 然后是宛如薄板被踏破的声响。

//「──也能算是──度过了有意义的一生吧──」

// 一阵风吹起。
// 一堆类似白色灰烬的物体随风消散。

// ──之后什么都没留下。
```

---

### 题解 5：题解：[ABC432E] Clamp

- 作者：chenyuan3（UID 559528）
- 发布时间：2025-11-15 21:41
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/ekkga3bg

题意简述：给定一个数组 $A_i$ 和 $Q$ 次操作，每次操作为修改一个数或求 $\sum_{i=1}^n\max(l,\min(r,A_i))$。

---

先分类讨论一下 $\max(l,\min(r,A_i))$：

- 当 $l<r$ 时：
  - 当 $A_i<l$ 时，$\max(l,\min(r,A_i))=l$
  - 当 $l\le A_i\le r$ 时，$\max(l,\min(r,A_i))=A_i$
  - 当 $A_i>r$ 时，$\max(l,\min(r,A_i))=r$
- 当 $l\ge r$ 时，容易发现不管 $A_i$ 取何值，值都为 $l$。

因此对于查询操作，如果 $l\ge r$，那么直接输出 $nl$；否则分三段求和：

- $A_i<l$ 的个数乘 $l$；
- $l\le A_i\le r$ 中 $A_i$ 的和；
- $A_i>r$ 的个数乘 $r$。

容易想到可以用两个树状数组，以 $A_i$ 的值为下标，分别存 $A_i$ 的个数和 $A_i$ 之和。因此三段求和可以分别 $O(\log\max_{i=1}^na_i)$ 的计算。

而修改操作也可以维护到树状数组上。

**注意 $A_i$、$l$、$r$ 可以为 $0$，因此不能直接存进树状数组里，要加一个偏移。**

代码：

``` cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll maxn = 5e5 + 10;
struct bit // 树状数组
{
	ll a[maxn];
	void add(ll id, ll v)
	{
		id++; // 偏移
		while (id < maxn)
		{
			a[id] += v;
			id += id & -id;
		}
	}
	ll query(ll id)
	{
		id++; // 偏移
		ll ans = 0;
		while (id)
		{
			ans += a[id];
			id -= id & -id;
		}
		return ans;
	}
	ll query(ll l, ll r)
	{
		return query(r) - query(l - 1);
	}
} t1, t2;
ll n, q, a[maxn], op, x, y;
void add(ll id, ll v)
{
	t1.add(id, v); // 存个数
	t2.add(id, v * id); // 存总和
}
void solve()
{
	cin >> n >> q;
	for (ll i = 1; i <= n; i++)
	{
		cin >> a[i];
		add(a[i], 1);
	}
	while (q--)
	{
		cin >> op >> x >> y;
		if (op == 1)
		{
			add(a[x], -1);
			a[x] = y;
			add(a[x], 1);
		}
		else
		{
			if (x >= y)
			{
				cout << x * n << endl;
				continue;
			}
			cout << t1.query(0, x) * x + t2.query(x + 1, y - 1) + t1.query(y, maxn - 2) * y << endl; // 下标从 0 开始！
		}
	}
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	ll t = 1;
	// cin >> t;
	while (t--)
	{
		solve();
	}
	return 0;
}
```

---

### 题解 6：题解：ABC432E Clamp

- 作者：WRT_Partisan（UID 755621）
- 发布时间：2025-11-15 22:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pnxza8eh

## 题目大意

给你一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\dots,A_N)$。

给你 $Q$ 个查询，你要按顺序处理这些查询。每个查询的格式如下：

- `1 x y`：将 $A_x$ 的值改为 $y$ 。
- `2 l r`：查找 $\displaystyle\sum_{1\le i\le N}\max(l,\min(r, A_i))$ 的值。

- $1\le N\le 5\times 10^5$
- $1\le Q\le 2\times 10^5$
- $0\le A_i\le 5\times 10^5$
- $1\le x\le N$
- $0\le y\le 5\times 10^5$
- $0\le l,r\le 5\times 10^5$

所有输入均为整数。

## 解题思路

一眼线段树。

操作一就是单点修改。

可以将操作二理解为给定一个上界 $r$ 和下界 $l$，$\forall 1\le i\le N$，如果 $A_i$ 大于 $r$，那么对答案的贡献为 $r$；如果 $A_i$ 小于 $l$，那么对答案的贡献为 $l$，否则对答案的贡献为 $A_i$。

可以发现答案跟序列的顺序没有关系，只跟 $A_i$ 与 $l$、$r$ 的大小关系有关，故使用权值线段树，每个节点 $[l,r]$ 记录 $A$ 中在 $[l,r]$ 范围内的元素的个数及其总和。由数据范围知不需要离散化，且单点修改也不用加 `tag`，相对好写（那为什么我没调出来）。

操作一直接单点修改。**注意**操作二需要**特判**，如果 $l>r$ 的话答案为 $n\times l$，否则答案为小于等于 $l$ 的数的个数乘 $l$ 加大于等于 $r$ 的数的个数乘 $r$ 加 $l$ 到 $r$ 之间的数的和。**注意**线段树在查询时一定要特判 `if (ql > qr) return 0;`。**注意** $\mathbf{0}\le y \le 5\times 10^5$，$\mathbf{0}\le l,r \le 5\times 10^5$。**注意**线段树的右边界一定要设置成 $5\times10^5$ 而不是 $\max_{i=1}^n A_i$，因为修改的时候可能会改成一个很大的数。

## 代码

```cpp
/*
 * @FilePath: \c++\ABC432E.cpp
 * @Author: WRT_Partisan
 * @Date: 2025-11-15 19:57:07
 */
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define mid ((l + r) >> 1)
constexpr int MX = 5e5;
int n, q, a[500005], op, l, r, sum[500005];
struct ST
{
    int s[2000005], c[2000005];
    void pushup(int x) { s[x] = s[x << 1] + s[x << 1 | 1], c[x] = c[x << 1] + c[x << 1 | 1]; }
    void build(int x, int l, int r)
    {
        if (l == r)
            return c[x] = sum[l], s[x] = sum[l] * l, void();
        build(x << 1, l, mid);
        build(x << 1 | 1, mid + 1, r);
        pushup(x);
    }
    int ask_num(int x, int l, int r, int ql, int qr)
    {
        if (ql > qr)
            return 0;
        if (ql <= l && r <= qr)
            return c[x];
        int res = 0;
        if (ql <= mid)
            res += ask_num(x << 1, l, mid, ql, qr);
        if (mid < qr)
            res += ask_num(x << 1 | 1, mid + 1, r, ql, qr);
        return res;
    }
    int ask_sum(int x, int l, int r, int ql, int qr)
    {
        if (ql > qr)
            return 0;
        if (ql <= l && r <= qr)
            return s[x];
        int res = 0;
        if (ql <= mid)
            res += ask_sum(x << 1, l, mid, ql, qr);
        if (mid < qr)
            res += ask_sum(x << 1 | 1, mid + 1, r, ql, qr);
        return res;
    }
    void update(int x, int l, int r, int p, int u)
    {
        if (l == r)
            return c[x] += u, s[x] += u * p, void();
        if (p <= mid)
            update(x << 1, l, mid, p, u);
        else
            update(x << 1 | 1, mid + 1, r, p, u);
        pushup(x);
    }
} tree;
signed main()
{
    cin.tie(0)->sync_with_stdio(0);
    cin >> n >> q;
    for (int i = 1; i <= n; i++)
        cin >> a[i], sum[a[i]]++;
    tree.build(1, 0, MX);
    while (q--)
    {
        cin >> op >> l >> r;
        if (op == 1)
            tree.update(1, 0, MX, a[l], -1), a[l] = r, tree.update(1, 0, MX, r, 1);
        else if (op == 2)
        {
            if (l > r)
                cout << n * l << "\n";
            else
                cout << tree.ask_num(1, 0, MX, 0, l) * l + tree.ask_sum(1, 0, MX, l + 1, r - 1) + tree.ask_num(1, 0, MX, r, MX) * r << "\n";
        }
    }
    return 0;
}
```

---

### 题解 7：题解：AT_abc432_e [ABC432E] Clamp

- 作者：#SUSPENDED#（UID 1357674）
- 发布时间：2025-11-22 15:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h5ddl8vs

操作时，对于每个 $A_i$，容易发现：

- 如果 $A_i \le l$，则这个 $A_i$ 的贡献就是 $l$；
- 如果 $l \lt A_i \lt r$，则这个 $A_i$ 的贡献就是 $A_i$；
- 如果 $A_i \ge r$，则这个 $A_i$ 的贡献就是 $r$。

因此可以使用树状数组维护值域里“值与个数的乘积”前缀和，以及数组前缀和。

但是这么做会发现是错的，因为题目没有说 $l \lt r$。思考一下就会发现这种情况下答案是 $Nl$，特判即可。

## Code

```cpp
#include<bits/stdc++.h>
#define ll long long
//#define int long long
#define ull unsigned long long
#define maxn
#define maxm
#define fi first
#define se second
#define fir first
#define sec second
#define pii pair<int,int>
#define pil pair<int,ll>
#define pli pair<ll,int>
#define pll pair<ll,ll>
#define mkp(x,y) make_pair(x,y)
#define pb push_back
#define eb emplace_back
//#define mp(x,y) make_pair(x,y)
#define rep(x,st,en) for(re int x=(st);x<=(en);++x)
#define down(x,st,en) for(re int x=(st);x>=(en);--x)
#define il inline
#define re register
using namespace std;
class FastIO{
	#define BUF_BASE 0
	char buf[1<<BUF_BASE],*p1,*p2;
	char puf[1<<BUF_BASE],*pf;
	public:
		FastIO():p1(buf),p2(buf),pf(puf){}
		~FastIO(){fwrite(puf,1,pf-puf,stdout);}
		inline char gc(){if(p1==p2)p2=(p1=buf)+fread(buf,1,1<<BUF_BASE,stdin);return p1==p2?EOF:*p1++;}
		inline bool blank(char c){return c==' '||c=='\r'||c=='\n'||c=='\t';}
		inline char read(){static char c=gc();while(blank(c))c=gc();return c;}
		template<typename T>inline T read(){T x=0;int f=0;char c=gc();while(c<'0'||c>'9')f=(c=='-'),c=gc();while(c>='0'&&c<='9')x=(x<<1)+(x<<3)+(c-'0'),c=gc();return f?-x:x;}
		inline int reads(char *s){static char c=gc(),*S=s;while(blank(c))c=gc();if(c==EOF)return *s=0;while(!blank(c))*s++=c,c=gc();return *s=0,(s-S<0?S-s:s-S);}
		inline int readline(char *s){static char c=gc(),*S=s;while(c=='\r'||c=='\n')c=gc();if(c==EOF)return *s=0;while(c!='\r'&&c!='\n')*s++=c,c=gc();return *s=0,(s-S<0?S-s:s-S);}
		inline void read(char &c){c=read();}
		template<typename T>inline void read(T &x){x=0;int f=0;char c=gc();while(c<'0'||c>'9')f=(c=='-'),c=gc();while(c>='0'&&c<='9')x=(x<<1)+(x<<3)+(c-'0'),c=gc();if(f)x=-x;}
		template<typename T,typename... Ts>inline void read(T& x,Ts&... xs){read(x),read(xs...);}
		inline void pc(const char &c){if(pf-puf==1<<BUF_BASE)fwrite(pf=puf,1,1<<BUF_BASE,stdout);*pf++=c;}
		inline void write(char c){pc(c);}
		template<typename T>inline void write(T x){static int st[41],tp=0;if(x==0){pc('0');return;}if(x<0)x=-x,pc('-');while(x)st[++tp]=x%10,x/=10;while(tp)pc(st[tp--]+'0');}
		template<typename T>inline void write(T *x){while(*x)pc(*x++);}
		template<typename T,typename... Ts>inline void write(T x,Ts... xs){write(x),write(xs...);}
		template<typename... Ts>inline void writeln(Ts... xs){write(xs...),pc('\n');}
		inline void writes(const char *s){while(*s)pc(*s++);pc('\n');}
}IO;
int n,Q;
int a[500005];
ll c[500005];//数组前缀和 
ll d[500005];//“值与个数的乘积”的前缀和 
il void add(int x,int v){
	ll tmp=x-1;//注意有0 
	for(;x<=500001;x+=x&-x){
		c[x]+=v;
		d[x]+=v*tmp;
	}
}
il ll ask(int x){
	ll ans=0;
	for(;x;x-=x&-x){
		ans+=c[x];
	}
	return ans;
}
il ll askd(int x){
	ll ans=0;
	for(;x;x-=x&-x){
		ans+=d[x];
	}
	return ans;
}
signed main(){
	scanf("%d%d",&n,&Q);
	rep(i,1,n){
		scanf("%d",a+i);
		add(a[i]+1,1);//同上，注意有0 
	}
	while(Q--){
		int op;
		scanf("%d",&op);
		if(op==1){
			int x,y;
			scanf("%d%d",&x,&y);
			add(a[x]+1,-1);
			add(y+1,1);
			a[x]=y;//记得同时修改原数组 
		}else if(op==2){
			ll l,r;
			scanf("%lld%lld",&l,&r);
			if(r<=l){//特判 
				printf("%lld\n",n*l);
				continue;
			}
			ll ans=askd(r+1)-askd(l);//区间内的答案 
			ans+=ask(l)*l+(ask(500001)-ask(r+1))*r;//加上区间外的答案 
			printf("%lld\n",ans);
		}
	}
	return 0;
}

```

[AC Submission](https://atcoder.jp/contests/abc432/submissions/70978549)

---

### 题解 8：【题解】AT_abc432_e [ABC432E] Clamp

- 作者：YuYuanPQ（UID 1029900）
- 发布时间：2025-11-16 22:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xzv25euk

一眼 ds 题。

分析一下第二个式子：\
若 $l\leq r$，此时对于每个 $a_i$，其贡献 $sum$ 一定在 $[l,r]$ 中。具体地：
$$sum=
\begin{cases}
l,\ a_i < l \\
a_i,\ l\leq a_i\leq r \\
r,\ a_i>r \\
\end{cases}$$

对于第一、三种情况，考虑使用 BIT 维护数字的出现次数。\
第二种情况也很好想：再用一个 BIT 维护数字之和。

修改操作就先撤销一个数的贡献，再加上新数的贡献。

诶到这里你可能会发现不对。\
是的，因为题目**并没有说明** $l\leq r$！！

于是思考 $l>r$ 的情况：\
就当你想与其大战一番的时候，你惊讶地发现它的答案就是 $n\times l$。\
（因为无论怎样，$\min(r,a_i)$ 都一定 $\leq r$，而 $r<l$，所以最大值恒为 $l$）

然后这道题就做完了。

注意：BIT 的 `update(x,del)` 的 $x$ 可能为 $0$。

## Code
```cpp
// no note
#include<bits/stdc++.h>

typedef int IT;
typedef long long LL;
typedef __int128 int128;
typedef double DB;
typedef long double LDB;

#define pb push_back
#define fst first
#define sec second
#define psh push
#define mkp make_pair
#define PII pair<IT,IT>
#define PLI pair<LL,IT>
#define lowbit(x) ((x)&(-x))

#define int long long

using namespace std;

const int N=5e5+10,V=5e5,DEL=2;

int n,q;
int a[N];

struct BIT{
    int t[V+12];

    void update(int x,int del){
        for(;x<=V+DEL;x+=lowbit(x)) t[x]+=del;
        return;
    }
    int query(int x){
        int res=0;
        for(;x;x-=lowbit(x)) res+=t[x];
        return res;
    }
}T1,T2;
// 个数，和

signed main(){
    scanf("%lld %lld",&n,&q);
    for(int i=1;i<=n;i++) scanf("%lld",&a[i]),T1.update(a[i]+DEL,1),T2.update(a[i]+DEL,a[i]);

    for(int i=1;i<=q;i++){
        int opt,x,y;
        scanf("%lld %lld %lld",&opt,&x,&y);
        if(opt&1){
            T1.update(a[x]+DEL,-1);
            T2.update(a[x]+DEL,-a[x]);
            a[x]=y;
            T1.update(a[x]+DEL,1);
            T2.update(a[x]+DEL,a[x]);
        }
        else{
            if(x>y){
                LL res=1ll*n*x;
                printf("%lld\n",res);
                continue;
            }
            LL res=1ll*(T1.query(x-1+DEL)-T1.query(-1+DEL))*x+1ll*(T1.query(V+DEL)-T1.query(y+DEL))*y+(T2.query(y+DEL)-T2.query(x-1+DEL));
            printf("%lld\n",res);
        }
    }
    return 0;
}
```
[link](https://atcoder.jp/contests/abc432/submissions/71017029)

---

### 题解 9：题解：AT_abc432_e [ABC432E] Clamp

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-11-15 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jgs2ocyw

## AT_abc432_e [ABC432E] 夹住 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc432_e)

### 题目大意

有一个长为 $N$ 的序列 $A$。两种操作，一种修改 $A_x$ 为 $Y$，另一种给出 $l, r$，查询 $\sum_{i=1}^{N} \max(l, \min(r, A_i))$。

**不保证 $l \le r$。**$N, A_i, Y \le 5 \times 10^5$。

### 思路及实现

考虑 $l \le r$。此时在 $[l, r]$ 范围内的数字按原值处理，小于 $l$ 的按 $l$ 处理，大于 $r$ 的按 $r$ 处理。考虑权值树状数组统计在某一范围内的数字数量，并考虑某一范围内出现的数字之和，也使用权值树状数组维护。

考虑 $l > r$。此时所有数字都相当于是 $l$，则答案是 $l \times N$。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll lowbit(ll x) { return x & -x; }
ll N, Q, A[500005], op, x, y;
ll tree[500005], treex[500005];
void add(ll x, ll k, ll *tree)
{
	while (x <= 500000 + 1)
	{
		tree[x] += k;
		x += lowbit(x);
	}
}
ll query(ll x, ll *tree)
{
	ll ans = 0;
	while (x != 0)
	{
		ans += tree[x];
		x -= lowbit(x);
	}
	return ans;
}
int main()
{
	scanf("%lld%lld", &N, &Q);
	for (int i = 1; i <= N; i++)
	{
		scanf("%lld", &A[i]);
		add(A[i] + 1, 1, tree);
		add(A[i] + 1, A[i], treex);
	}
	while (Q--)
	{
		scanf("%lld%lld%lld", &op, &x, &y);
		if (op == 1)
		{
			add(A[x] + 1, -1, tree);
			add(A[x] + 1, -A[x], treex);
			A[x] = y;
			add(A[x] + 1, 1, tree);
			add(A[x] + 1, A[x], treex);
		}
		else
		{
			ll ans;
			if (x <= y)
				ans = query(x - 1 + 1, tree) * x + query(y + 1, treex) - query(x - 1 + 1, treex) + (query(500000 + 1, tree) - query(y + 1, tree)) * y;
			else
				ans = N * x;
			printf("%lld\n", ans);
		}
	}
	return 0;
}
```

---

### 题解 10：ATABC432E：霸道求和强制爱

- 作者：Chiang_Chao（UID 549862）
- 发布时间：2025-11-15 23:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rpy8gktg

# 思路

首先可以看出这个神秘求和翻译过来就是把霸道求和强制爱：如果 $l\leq r$ 那么就强逼每个元素走进区间 $[l,r]$ 里面，放不进去就得变成边界值，然后对它们求和。**一定要注意有个特殊情况**（我猜这里会有很多晶石厚仁），如果 $l>r$ 则直接求出 $n\cdot l$ 即可，可以自己尝试。

那么我们就可以想到分类讨论：

- $x\leq l$，对答案的贡献是所有数里小于等于 $l$ 的个数乘 $l$；
- $x\in (l,r)$，区间求和；
- $x\geq r$，对答案的贡献是所有数里大于等于 $r$ 的个数乘 $r$。

这里面开闭区间互换也可以，但是要注意不要重复计算或者漏算。

# 实现

我们发现需要找小于等于大于等于这种区间，于是可以把**元素**作为**下标**放到线段树里面，这样我们就可以用普通的线段树的方法求指定区间数的个数。

具体如何求个数，我们可以把每个数动态开点放进去，小于根节点的数放在左子树，大于根节点的数放在右子树，用对数级别的优雅复杂度求个数——这不就权值线段树？

所以我们可以用一些力气和手段缝合一下求区间内满足条件数的个数和求区间和，最后分类讨论相加，这样就能用两个不同的工具拼好和。

:::info[~~天啦噜你想要只用两行就写完这道题？~~]

```cpp
#include<bits/stdc++.h>
using namespace std;const int M=2000005;typedef long long ll;struct seg_tree{ll node[M],sum[M],l[M],r[M],cnt=1;ll ls(ll x){return l[x]?l[x]:l[x]=++cnt;}/*动态开点：左儿子*/ll rs(ll x){return r[x]?r[x]:r[x]=++cnt;}/*右儿子*/void pushup(ll x){node[x]=node[ls(x)]+node[rs(x)]; sum[x]=sum[ls(x)]+sum[rs(x)];}/*更新父节点*/void modify(ll x,ll l,ll r,ll q,ll t){if(l==r){node[x]+=t;sum[x]+=q*t;return;} if(q<=((l+r)>>1)) modify(ls(x),l,((l+r)>>1),q,t); else modify(rs(x),((l+r)>>1)+1,r,q,t); pushup(x);}/*单点修改*/ll query_num(ll x,ll l,ll r,ll ql,ll qr){if(!x||ql>qr)return 0; if(ql<=l&&r<=qr)return node[x]; return (ql<=((l+r)>>1)?query_num(ls(x),l,((l+r)>>1),ql,qr):0)+(((l+r)>>1)<qr?query_num(rs(x),((l+r)>>1)+1,r,ql,qr):0);}/*查有几个数在某某区间内*/ll query_sum(ll x,ll l,ll r,ll ql,ll qr){if(!x||ql>qr)return 0; if(ql<=l&&r<=qr)return sum[x]; return (ql<=((l+r)>>1)?query_sum(ls(x),l,((l+r)>>1),ql,qr):0)+(((l+r)>>1)<qr?query_sum(rs(x),((l+r)>>1)+1,r,ql,qr):0);}/*区间元素和*/}sk;signed main(){ll n,q; cin>>n>>q; vector<ll>a(n+1);for(ll i=1;i<=n;i++) cin>>a[i], sk.modify(1,-1e9,1e9,a[i],1);/*初始化*/while(q--){ll op,l,r; cin>>op>>l>>r;if(op==1) sk.modify(1,-1e9,1e9,a[l],-1),sk.modify(1,-1e9,1e9,a[l]=r,1);/*单点更新*/if(op==2){if(l>r) cout<<n*l<<"\n";else cout<<sk.query_num(1,-1e9,1e9,-1e9,l)*l+sk.query_sum(1,-1e9,1e9,l+1,r-1)+sk.query_num(1,-1e9,1e9,r,1e9)*r<<"\n";}}/*三段式查询*/}
```
打开的时候有木有被吓鼠  
~~没想到吧我其实还非常贴心地写了注释快夸我~~
:::

:::success[AC代码 ❤ 码风良好请大胆食用]{open}
```cpp lines=39
#include<bits/stdc++.h>
using namespace std;
const int M = 2000005;
#define int long long
#define mid ((l+r)>>1)

struct seg_tree{
    int node[M], sum[M], l[M], r[M], cnt=1;
    int ls(int x){return l[x]?l[x]:l[x]=++cnt;}
    int rs(int x){return r[x]?r[x]:r[x]=++cnt;}
    void pushup(int x){node[x]=node[ls(x)]+node[rs(x)]; sum[x]=sum[ls(x)]+sum[rs(x)];}
    void modify(int x,int l,int r,int q,int t){
        if(l==r){node[x]+=t; sum[x]+=q*t; return;}
        if(q<=mid) modify(ls(x),l,mid,q,t); else modify(rs(x),mid+1,r,q,t);
        pushup(x);
    }
    int query_num(int x,int l,int r,int ql,int qr){ // 区间里面的数有多少
        if(!x||ql>qr) return 0;
        if(ql<=l&&r<=qr) return node[x];
        return (ql<=mid?query_num(ls(x),l,mid,ql,qr):0)+(mid<qr?query_num(rs(x),mid+1,r,ql,qr):0);
    }
    int query_sum(int x,int l,int r,int ql,int qr){ // 区间求和
        if(!x||ql>qr) return 0;
        if(ql<=l&&r<=qr) return sum[x];
        return (ql<=mid?query_sum(ls(x),l,mid,ql,qr):0)+(mid<qr?query_sum(rs(x),mid+1,r,ql,qr):0);
    }
} sk;

signed main(){
    int n,q; cin>>n>>q;
    vector<int> a(n+1);
    for(int i=1;i<=n;i++) cin>>a[i], sk.modify(1,-1e9,1e9,a[i],1);
    while(q--){
        int op,l,r; cin>>op>>l>>r;
        if(op==1)
            sk.modify(1,-1e9,1e9,a[l],-1);
            sk.modify(1,-1e9,1e9,a[l]=r,1);
        if(op==2){
            if(l>r) cout<<n*l<<"\n";
            else cout<<(sk.query_num(1,-1e9,1e9,-1e9,l)*l
                 +sk.query_sum(1,-1e9,1e9,l+1,r-1)
                 + sk.query_num(1,-1e9,1e9,r,1e9)*r)
                 << "\n";
        }
    }
}

```
取了对数就是可以为所欲为。
:::

---

### 题解 11：[ABC432E] Clamp 题解

- 作者：EasonCyx（UID 684354）
- 发布时间：2025-11-15 21:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/poa2ke6u

# 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc432_e)
## 思路
可以先尝试讨论 $\displaystyle \sum_{1\le i\le n} \max(l,\min(r,a_i))$ 的值。

第一种情况 $l \le r$。  
若 $a_i \le l$，此时 $\max(l,\min(r,a_i)) = \max(l,a_i) = l$。  
若 $l < a_i \le r$，此时 $\max(l,\min(r,a_i)) = \max(l,a_i) = a_i$。  
若 $a_i > r$，此时 $\max(l,\min(r,a_i)) = \max(l,r) = r$。

第二种情况 $l > r$。  
若 $a_i \le r$，此时 $\max(l,\min(r,a_i)) = \max(l,a_i) = l$。  
若 $r < a_i \le l$，此时 $\max(l,\min(r,a_i)) = \max(l,r) = l$。  
若 $a_i \ge l$，此时 $\max(l,\min(r,a_i)) = \max(l,r) = l$。  
所以此时不管 $a_i$ 取何值，结果均为 $l$，总和为 $n \times l$。

为了计算第一种情况时的总和，可以开 $2$ 个树状数组，一个计算满足 $a_i \le x$ 的 $i$ 的个数，另一个计算 $\displaystyle \sum_{a_i \le x} a_i$。

时间复杂度 $\operatorname{O}((n+q) \log A)$，其中 $A$ 为数组 $a$ 的最大值。
## AC Code
``` cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
const int N = 5e5 + 10;
int n,Q,a[N];
int bit1[N],bit2[N];
const int num = 5e5;
int f(int x) { return x & -x; }
void add1(int x,int k)
{
	x++;
	for(;x <= num + 1;x += f(x))	bit1[x] += k;
}
int query1(int x)
{
	x++;
	int ans = 0;
	for(;x;x -= f(x))	ans += bit1[x];
	return ans;
}
void add2(int x,int k)
{
	x++;
	for(;x <= num + 1;x += f(x))	bit2[x] += k;
}
int query2(int x)
{
	x++;
	int ans = 0;
	for(;x;x -= f(x))	ans += bit2[x];
	return ans;
}
signed main()
{
	n = read(); Q = read();
	int sum = 0;
	for(int i = 1;i <= n;i++)	a[i] = read();
	for(int i = 1;i <= n;i++)
	{
		add1(a[i],1);
		add2(a[i],a[i]);
		sum += a[i];
	}
	int op,x,y;
	while(Q--)
	{
		op = read(); x = read(); y = read();
		if(op == 1)
		{
			sum -= a[x];
			add1(a[x],-1);
			add2(a[x],-a[x]);
			a[x] = y;
			add1(a[x],1);
			add2(a[x],a[x]);
			sum += y; 
		}
		else
		{
			if(x > y)	writeln(n * x);
			else
			{
				int ans = x * query1(x);
				ans += query2(y) - query2(x);
				ans += y * (query1(num) - query1(y));
				writeln(ans);
			}
		}
	}
	return 0;
}
```
[Atcoder提交记录](https://atcoder.jp/contests/abc432/submissions/70977902)

---

### 题解 12：题解：AT_abc432_e [ABC432E] Clamp

- 作者：yiming1123（UID 1271837）
- 发布时间：2025-11-22 16:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gl46poxg

## 题目大意
给定一个序列 $A$ 支持两种操作：

1. 将 $A_x$ 改成 $y$。
2. 询问 $\sum_{1\le i\le n}\max(l,\min(r,A_i))$。
## 思路
先讨论查询。

当 $l\ge r$ 时。

1. 当 $r\ge A_i$ 时，$\min=A_i$，列出不等式 $l\ge r \ge A_i$，$\max=l$。
2. 当 $r<A_i$ 时，$\min=r$,$\max=l$。

所以这种情况应返回 $l\times n$。

当 $l<r$ 时。

1. 当 $l\ge A_i$ 时，$r>l\ge A_i$，$\min=A_i$, $\max=l$。
2. 当 $r\le A_i$ 时，$\min=r$,$\max=r$。
3. 当 $l<A_i<r$ 时，$\min=A_i$，$\max=A_i$。

所以这种情况应返回 $A_i\le l$ 的个数乘 $l$，加 $A_i\ge r$ 的个数乘 $r$，加求和 $l<A_i<r$ 的和。

然后思考怎么做。我们需要知道一段值域中数的**个数**和一段值域中数的**和**，想到可以用两个树状数组维护，比线段树好写。

## Code
```cpp
#include <iostream>
#include <algorithm>
#include <cmath>
#include <cstring>
using namespace std;
#define lint long long
#define line inline
#define int long long

line lint read(){
	lint x=0;int f=1;char c=getchar();
	while(c<'0' or c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0' and c<='9'){x=(x<<3)+(x<<1)+(c^48);c=getchar();}
	return x*f;
}

const int N=5e5+5;
int n,Q,A[N];

struct arraytree{
	int t[N];
	
	line int lowbit(int x){return -x&x;}
	
	line void put(int x,int val){
		for(int i=x+1;i<=N+1;i+=lowbit(i)) t[i]+=val;
		return ;
	}
	
	line int que(int x){
		int res=0;
		for(int i=x+1;i;i-=lowbit(i)) res+=t[i];
		return res;
	}
}sum,cnt;

signed main(){
	n=read(),Q=read();
	for(int i=1;i<=n;++i){
		A[i]=read();
		cnt.put(A[i],1);
		sum.put(A[i],A[i]);
	}
	while(Q--){
		int opt=read(),a=read(),b=read();
		if(opt==1){
			cnt.put(A[a],-1);
			sum.put(A[a],-A[a]);
			A[a]=b;
			cnt.put(A[a],1);
			sum.put(A[a],A[a]);
		}
		if(opt==2){
			int ans=0;
			if(b<a){
				ans=n*a;
			}
			else{
				ans+=cnt.que(a)*a;
				ans+=sum.que(b-1)-sum.que(a);
				ans+=(n-cnt.que(b-1))*b;
			}
			printf("%lld\n",ans);
		}
	}
	return 0;
}
```

---

