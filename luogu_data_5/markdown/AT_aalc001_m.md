# AT_aalc001_m NAND

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 位运算
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_m

## 题目描述

对于满足 $0 \leq a, b < 2^{30}$ 的整数 $a,b$，定义 $a$ 与 $b$ 的 **NAND** 操作为如下过程：

- 分别将 $a$ 和 $b$ 表示为 $30$ 位的二进制数（若不够 $30$ 位需补前导 $0$）。对于每一位，如果两数对应位均为 $1$，则结果对应位为 $0$，否则为 $1$。这样得到的 $30$ 位二进制数所对应的整数即为 $a$ 与 $b$ 的 NAND 值。

给定一个长度为 $N$ 的整数序列 $A=(A_1, A_2, \ldots, A_N)$，其中 $0 \leq A_i < 2^{30}$。

需要处理 $Q$ 个操作。每个操作有以下两种类型之一：

- `1 p x`：将 $A_p$ 修改为整数 $x$（$0 \leq x < 2^{30}$）。
- `2 l r`：令 $B_l = A_l$，然后对于 $i=l+1,l+2, \ldots, r$，依次定义 $B_i$ 为 $B_{i-1}$ 与 $A_i$ 的 NAND 值。输出 $B_r$。

## 输入格式

输入格式如下：

> $N$ $Q$  
> $A_1$ $A_2$ $\ldots$ $A_N$  
> 第1条操作  
> 第2条操作  
> $\vdots$  
> 第$Q$条操作

每条操作格式为：

> $1$ $p$ $x$

或

> $2$ $l$ $r$

## 输出格式

假设有 $q$ 条类型为 $2$ 的操作。输出共 $q$ 行，第 $j$ 行输出第 $j$ 个查询的答案。

## 样例

### 样例输入 #1

```text
4 3
5 3 12 10
2 1 4
2 2 3
2 3 3
```

### 样例输出 #1

```text
1073741821
1073741823
12
```

### 样例输入 #2

```text
5 6
7 10 12 3 5
2 2 4
1 3 6
2 1 5
2 3 3
1 1 1073741823
2 1 2
```

### 样例输出 #2

```text
1073741820
1073741819
6
1073741813
```

### 样例输入 #3

```text
3 5
1073741823 0 536870912
2 1 2
2 1 3
1 2 1073741823
2 1 3
2 2 2
```

### 样例输出 #3

```text
1073741823
536870911
1073741823
1073741823
```

## 提示

### 样例解释 1

对第 1 条类型 2 查询，计算如下：

1. $B_1=A_1=5$。
2. $B_1$（$=5$）与 $A_2$（$=3$）的 NAND 为 $1073741822$，所以 $B_2=1073741822$。
3. $B_2$（$=1073741822$）与 $A_3$（$=12$）的 NAND 为 $1073741811$，所以 $B_3=1073741811$。
4. $B_3$（$=1073741811$）与 $A_4$（$=10$）的 NAND 为 $1073741821$，所以 $B_4=1073741821$。输出此值。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i < 2^{30}$
- 类型 $1$ 操作：$1 \leq p \leq N$，$0 \leq x < 2^{30}$
- 类型 $2$ 操作：$1 \leq l \leq r \leq N$
- 输入中的所有值均为整数。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_aalc001_m NAND

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-14 07:20
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/95qckub8

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_m)。

位运算题，先拆位，下面均只考虑在某一位上的情况。

观察到 非与 运算不满足结合律，因此不能维护 非与 的前缀和。

进一步观察到，对于每个区间，我们可以维护一个函数 $f(x)$ 表示映射规律。  
就是说如果把一个初值为 $x$ 的值代入，那么经过这一个区间的连续 非与 运算得出的答案为 $f(x)$。

这个信息是好维护的，计算复合函数即可：$rt(x) = r(l(u))$。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int unsigned long long

const int N = 200010;

bool a[N];
struct Segment_Tree
{
	struct Info { array <bool, 2> op; };
	inline Info push_up (const Info &a, const Info &b)
	{
		Info T;
		T.op[0] = b.op[a.op[0]]; T.op[1] = b.op[a.op[1]];
		return T;
	}
	
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Sgt { int l, r; Info w; } sgt[N * 4];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u].l = l, sgt[u].r = r;
		if (l == r)
		{
			a[l] == 0 ? sgt[u].w.op = {1, 1} : sgt[u].w.op = {1, 0};
			return ;
		}
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r)
		{
			k == 0 ? sgt[u].w.op = {1, 1} : sgt[u].w.op = {1, 0};
			return ;
		}
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (x <= mid) update(ls, x, k);
		else		  update(rs, x, k);
		push_up(u);
	}
	inline Info query(const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u].l && sgt[u].r <= r) return sgt[u].w;
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (r <= mid) return query(ls, l, r);
		if (l > mid)  return query(rs, l, r);
		return push_up(query(ls, l, r), query(rs, l, r));
	}
} segtree[35];

int c[N];
int n, q;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld %lld", &n, &q);
	for (int i = 1; i <= n; i++) scanf("%lld", &c[i]);
	
	for (int i = 0; i < 30; i++)
	{
		for (int j = 1; j <= n; j++) a[j] = (c[j] >> i) & 1;
		segtree[i].build(1, 1, n);
	}
	
	while (q--)
	{
		int opt; scanf("%lld", &opt);
		if (opt == 1)
		{
			int p, x; scanf("%lld %lld", &p, &x); c[p] = x;
			for (int i = 0; i < 30; i++) segtree[i].update(1, p, (x >> i) & 1);
		}
		else if (opt == 2)
		{
			int l, r; scanf("%lld %lld", &l, &r);
			if (l == r) printf("%lld\n", c[l]);
			else
			{
				int Ans = 0;
				for (int i = 0; i < 30; i++) Ans += (int) segtree[i].query(1, l + 1, r).op[(c[l] >> i) & 1] << i;
				printf("%lld\n", Ans);
			}
			
		}
	}
	return 0;
}
```

:::

[zifeiwoye](https://www.luogu.com.cn/user/1387250) 有一种写法可以少一只 $\log$，据说是把上面的 $30$ 棵线段树压位压成一棵了。

---

### 题解 2：题解：AT_aalc001_m NAND

- 作者：zifeiwoye（UID 1387250）
- 发布时间：2026-10-13 22:05
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/r9ay75ad

一道比较好的线段树题，其中的思想是值得学习的。

注意到 $\operatorname{nand}$ 没有结合律，不好做，于是我们将位拆开处理。

考虑到 $x\operatorname{nand}1=\operatorname{not} x$，$x\operatorname{nand}0=1$。所以考虑对于每一个 $a_i$ 的每一位它描述的是一个函数 $f_i$ 从 $\{0,1\}$ 向 $\{0,1\}$ 的映射，那么 $a_l,\dots,a_r$ 的 $\operatorname{nand}$ 运算描述的就是 $f_r\circ\dots\circ f_l$。

于是线段树上的每一个节点维护的是区间内函数的复合，维护每一位是 $0$ 和 $1$ 分别的结果即可。对于左节点和右节点的复合 $g\circ f(0)$ 就是 $g(f(0))$。不难发现这个对于每一位，如果 $f(0)$ 是 $1$ 就是 $g(1)$ 的对应位，如果 $f(0)$ 是 $0$ 就是 $g(0)$ 的对应位。所以合并的式子是 $g\circ f(0)=(g(0)\operatorname{and}(\operatorname{not}f(0)))\operatorname{or}(g(1)\operatorname{and}f(0))$。另一侧同理。

其余的式子也是不难推出的。

:::success[code]
```cpp
/**
 * @file std.cpp
 * @author: zifeiwoye
 * @date: 2026-10-13 10:30:00
 * 
 **/
#include<bits/stdc++.h>
using namespace std;

#ifdef ONLINE_JUDGE
#define inline __attribute__((always_inline)) inline
#define debug(x)
#else
#define debug(x) cerr<<#x<<" = "<<(x)<<"\n";
#endif
#define ll long long
#define PII pair<int,int>
#define PLL pair<ll,ll>
#define vct vector
#define pb push_back 
#define int long long
#define ls(p) ((p)<<1)
#define rs(p) ((p)<<1|1)

int n,q,a[200010];

struct node
{
	int cnt0,cnt1;
}tree[200010<<2];

node merge(node x,node y)
{
	node res;
	res.cnt0=(x.cnt0&y.cnt1)|((((1ll<<30)-1)^x.cnt0)&y.cnt0);
	res.cnt1=(x.cnt1&y.cnt1)|((((1ll<<30)-1)^x.cnt1)&y.cnt0);
	return res;
}

void build(int p,int l,int r)
{
	if(l==r)
	{
		tree[p].cnt0=((1ll<<30)-1);
		tree[p].cnt1=((1ll<<30)-1)^a[l];
		return;
	}
	int mid=l+r>>1;
	build(ls(p),l,mid);
	build(rs(p),mid+1,r);
	tree[p]=merge(tree[ls(p)],tree[rs(p)]);
}

void upd(int p,int pos,int L,int R)
{
	if(L==R)
	{
		tree[p].cnt0=((1ll<<30)-1);
		tree[p].cnt1=((1ll<<30)-1)^a[L];
		return;
	}
	int mid=L+R>>1;
	if(pos<=mid)
	{
		upd(ls(p),pos,L,mid);
	}
	else
	{
		upd(rs(p),pos,mid+1,R);
	}
	tree[p]=merge(tree[ls(p)],tree[rs(p)]);
}

node query(int p,int ql,int qr,int L,int R)
{
	if(ql<=L&&R<=qr)
	{
		return tree[p];
	}
	int mid=L+R>>1;
	if(qr<=mid)
	{
		return query(ls(p),ql,qr,L,mid);
	}
	if(ql>mid)
	{
		return query(rs(p),ql,qr,mid+1,R);
	}
	node left=query(ls(p),ql,qr,L,mid);
	node right=query(rs(p),ql,qr,mid+1,R);
	return merge(left,right);
}

signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
	}
	build(1,1,n);
	while(q--)
	{
		int op,l,r=0,x=0;
		cin>>op;
		if(op==1)
		{
			cin>>l>>x;
			a[l]=x;
			upd(1,l,1,n);
		}
		else
		{
			cin>>l>>r;
			if(l==r)
			{
				cout<<a[l]<<'\n';
			}
			else
			{
				node res=query(1,l+1,r,1,n);
				int ans=(a[l]&res.cnt1)|((((1ll<<30)-1)^a[l])&res.cnt0);
				cout<<ans<<'\n';
			}
		}
	}
	return 0;
}
``````
:::

---

### 题解 3：题解：AT_aalc001_m NAND

- 作者：_Alyx（UID 751367）
- 发布时间：2026-10-14 16:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r8qmqog3

先把位拆开，考虑每一位。发现题目这个运算没有结合律，所以线段树节点不能维护区间 NAND。那怎么计算？考虑一个函数 $f(x)$，表示一个二进制位在经过一段 NAND 运算后会变成 $0$ 或 $1$。这样线段树每个节点就维护区间对应的 $f(x)$，合并则是 $f_{fa}(x)=f_r(f_l(x))$。
::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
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
const int N=2e5+10;
inline pr calc(pr x,pr y){
	pr res;
	if(x.first==0) res.first=y.first;
	else res.first=y.second;
	if(x.second==0) res.second=y.first;
	else res.second=y.second;
	return res;
}
inline array<pr,30> chg(int x){
	array<pr,30> res;
	for(int i=0;i<30;i++){
		if(x&1) res[i]={1,0};
		else res[i]={1,1};
		x>>=1;
	}
	return res;
}
array<pr,30> merge(array<pr,30> p,array<pr,30> q){
	array<pr,30> res;
	for(int i=0;i<30;i++) res[i]=calc(p[i],q[i]);
	return res;
}
int get(int x,array<pr,30> f){
	int res=0;
	for(int i=0;i<30;i++){
		if(x&1) res+=f[i].second*(1<<i);
		else res+=f[i].first*(1<<i);
		x>>=1;
	}return res;
}
int a[N];
struct Sgt{
	array<pr,30> g[N<<2];
	void psu(int k){g[k]=merge(g[k<<1],g[k<<1|1]);}
	void build(int k,int l,int r){
		if(l==r){g[k]=chg(a[l]);return;}
		int mid=(l+r)>>1;build(k<<1,l,mid),build(k<<1|1,mid+1,r),psu(k);
	}
	void upd(int l,int r,int pos,int k,int s){
		if(l==r){g[k]=chg(s);return;}
		int mid=(l+r)>>1;
		if(pos<=mid) upd(l,mid,pos,k<<1,s);
		else upd(mid+1,r,pos,k<<1|1,s);psu(k);
	}
	array<pair<int,int>,30> qry(int l,int r,int x,int y,int k){
		if(x<=l&&r<=y){return g[k];}
		int mid=(l+r)>>1;array<pair<int,int>,30> ans;
		if(x<=mid) ans=qry(l,mid,x,y,k<<1);
		if(y>mid){
			if(x<=mid) return merge(ans,qry(mid+1,r,x,y,k<<1|1));
			else return qry(mid+1,r,x,y,k<<1|1);
		}return ans;
	}
}sgt;
signed main(){
	int n=read(),q=read();
	for(int i=1;i<=n;i++) a[i]=read();
	sgt.build(1,1,n);
	for(int _=1;_<=q;_++){
		int op=read();
		if(op==1){
			int p=read(),x=read();
			sgt.upd(1,n,p,1,x),a[p]=x;
		}else{
			int l=read(),r=read();
			if(l==r){print(a[l]),putchar('\n');continue;}
			auto tmp=sgt.qry(1,n,l+1,r,1);
			print(get(a[l],tmp)),putchar('\n');
		}
	}
	return 0;
}
```
::::

---

### 题解 4：题解：AT_aalc001_m NAND

- 作者：Sakument_tree（UID 786914）
- 发布时间：2026-12-19 21:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gc5z1tfk

trick 好题。

## 分析

首先考虑一个弱化版，假设要求的不是按位与非，而是逻辑与非。

我们考虑不能直接把各段的结果用线段树合并的本质原因，其实就是与非运算不满足结合律，这意味着，如果我们把“与非 $A_i$”这个操作看作一个函数 $f_i$，计算本质上是下面的函数嵌套的形式，有严格的先后顺序，每一步的结果都严格依赖前一步的结果：

$$
\mathrm{Answer}=f_{r}(f_{r-1}(f_{r-2}(\cdots f_{l+1}(A_l))\cdots))
$$


但是，在这个弱化版中，我们发现这个函数的定义域和值域都非常小，每个函数都是布尔函数。因此可以“做两手准备”，考虑参数是 $0$ 和是 $1$ 两种情况，也就是预处理出 $f_i$ 的真值表。单个函数的真值表是容易求出的：

$$
f_i(0)=1\\
f_i(1)=\lnot A_i
$$

此时我们惊喜地发现，合并两个函数是容易的，如果我们想要求 $F(\cdot)=f_2(f_1(\cdot))$ 的真值表，直接把 $0$ 和 $1$ 分别代入就行了。于是我们完成了线段树的 `push_up` 部分。

通过线段树，我们可以很容易地求出 $f_{r}(f_{r-1}(f_{r-2}(\cdots f_{l}(\cdot))\cdots))$ 的等价函数 $f_{l\dots r}(\cdot)$，于是就得出了弱化版的解法：首先特判掉 $l=r$；对函数建线段树，每次在线段树上查询 $f_{l+1\dots r}$ 的真值表，把 $A_l$ 代入即可。

但是这题要求的是按位与非。位运算的一个特点就是各个位互不干涉，我们直接暴力地建 $30$ 棵线段树，复杂度为 $O(N\log V+Q\log N \log V)$，已经足以通过本题。

但是其实还可以继续优化。直接考虑完整问题，此时的函数 $f_i$ 的意义变成了按位与非 $A_i$。依旧利用位运算的特点和真值表的思想，预先处理出 $f_i(0)$ 和 $f_i(I)$ 的值，其中 $I=2^{30}-1$，即输入全为 $0$ 和输入全为 $1$ 的结果。考虑通过这两个值怎么求出 $f_i$ 对任意输入的结果，对于输入的每一位，如果这一位是 $0$，则结果中该位与 $f_i(0)$ 相同，否则与 $f_i(I)$ 相同。动用位运算知识，得到对于任意输入 $X$ 的 $f_i(X)$ 的公式：

```cpp
ans = (val0 & ~X) | (val1 & X);
```

其中要注意所有的位运算都是 **$30$ 位整数意义下的**，尤其要注意的是按位取反，总位数会影响结果。于是 $30$ 棵线段树就可以压成一棵了。复杂度降到了 $O(N+Q\log N)$。

恭喜你发明了复合位运算的常用 trick。复合位运算就是一个函数 $F$，其对于每一位独立地做一个布尔函数，但每一位内部只取决于该位的输入。这种做法显然可以带修，且只要可以写出每一位的真值表，这种做法对于任何复合位运算都适用，读者可以自行思考。

## 代码

通过此题后可以继续尝试 [P18378](https://www.luogu.com.cn/problem/P18378)、[P2114](https://www.luogu.com.cn/problem/P2114) 和 [P5354](https://www.luogu.com.cn/problem/P5354)。

:::success[核心代码]
```cpp
using uns=unsigned;
const int MXN=2e5+5;
int n,q;
uns a[MXN];
// 30 位按位取反
uns inv(uns x){
    return (~x)&((1u<<30)-1);
}
struct Bitwise{
    // 默认初始化为恒等函数
    uns v0=0,v1=inv(0);
    // 对任意参数求值
    uns eval(uns x)const{
        return (v1&x)|(v0&inv(x));
    }
    // 封装复合操作
    Bitwise operator*(const Bitwise &rhs)const{
        return {rhs.eval(v0),rhs.eval(v1)};
    }
    Bitwise& operator*=(const Bitwise &rhs){
        return *this=*this*rhs;
    }
}b[MXN*4];
Bitwise NAND(uns val){
    return {inv(0),inv(val)};
}
// 把结点信息封装进一个结构体里
// 实际上就是普通的线段树模板
struct Node{
    int l,r,id;
    int mid()const{
        return (l+r)>>1;
    }
    bool is_leaf()const{
        return l==r;
    }
    Node lc()const{
        return {l,mid(),id<<1};
    }
    Node rc()const{
        return {mid()+1,r,id<<1|1};
    }
};
void push_up(const Node &u){
    b[u.id]=b[u.lc().id]*b[u.rc().id];
}
void build(const Node &u){
    if(u.is_leaf()){
        b[u.id]=NAND(a[u.l]);
        return;
    }
    build(u.lc());
    build(u.rc());
    push_up(u);
}
void update(int pos,const Node &u={1,n,1}){
    if(u.is_leaf()){
        b[u.id]=NAND(a[pos]);
        return;
    }
    update(pos,pos<=u.mid()?u.lc():u.rc());
    push_up(u);
}
uns query(int l,int r,uns val,const Node &u={1,n,1}){
    if(l<=u.l&&r>=u.r)
        return b[u.id].eval(val);
    if(l<=u.mid())
        val=query(l,r,val,u.lc());
    if(r>u.mid())
        val=query(l,r,val,u.rc());
    return val;
}
int main(){
    cin>>n>>q;
    for(int i=1;i<=n;i++)
        cin>>a[i];
    build({1,n,1});
    while(q--){
        int op;
        cin>>op;
        if(op==1){
            int pos;
            uns val;
            cin>>pos>>val;
            a[pos]=val;
            update(pos);
        }else{
            int l,r;
            cin>>l>>r;
            if(l==r)cout<<a[l]<<'\n';
            else cout<<query(l+1,r,a[l])<<'\n';
        }
    }
}
```

:::

---

### 题解 5：题解：AT_aalc001_m NAND

- 作者：MZMTab（UID 1046687）
- 发布时间：2026-10-14 16:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0cyvhv98

需要注意，与非是没有结合律的。如

$$
\begin{align*}
0 \operatorname{NAND} (0 \operatorname{NAND} 1) = 0 \operatorname{NAND} 1 = 1 \\
(0 \operatorname{NAND} 0) \operatorname{NAND} 1 = 1 \operatorname{NAND} 1 = 0 
\end{align*}
$$

有一个显然的 $\mathcal O(n \log V + q \log n \log V)$ 做法：拆位，每位开一个线段树，线段树结点维护 $f_{0/1}$ 表示 $0/1$ 通过改区间的 $\operatorname{NAND}$ 后的答案。

叶子结点为 

$$
f_0=1,f_1=\begin{cases}
1, a_i=0\\
0, a_i=1
\end{cases}
$$

合并的时候则有：

$$
f_{p,0}=f_{r,f_{l,0}},f_{p,1}=f_{r,f_{l,1}}
$$

代码也很好写，放个 [AC 记录](https://atcoder.jp/contests/aalc001/submissions/80031756)。

不过很快发现每个线段树结点的值仅仅为 $2$ 比特，太浪费了，不妨考虑并行化。

注意到，$\operatorname{NAND} 1$ 等价于取反，$\operatorname{NAND} 0$ 等价于赋值为 $1$，视为先赋值为 $0$ 然后再取反。考虑最后一次赋值为 $1$ 后的取反次数。那么我们需要知道区间内是否赋值过和最后一次赋值后的取反次数的奇偶性两个信息，记为 $\{x,y\},x,y \in \{0,1\}$。$a \oplus b$ 表示左边信息为 $a$ 右边信息为 $b$ 合并出来的结果。

有 $\{x_p,y_p\} =\{x_l,y_l\}\oplus\{x_r,y_r\}$，那么 $x_p = x_l \operatorname{OR} x_r$。如果 $y_r=1$，$y_p=y_r$；否则 $y_p=y_r \operatorname{XOR} y_l$。写成位运算则是 $y_p = ((\operatorname{NOT} x_r) \operatorname{AND} y_l) \operatorname{XOR} y_r$。

这样就可以用位运算并行化了，复杂度 $\mathcal O(n+q\log n)$。

最后放过 [AC 记录](https://atcoder.jp/contests/aalc001/submissions/80034445)。

---

