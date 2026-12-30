# AT_abc477_f [ABC477F] Count Cells in a Window

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 树状数组, 可持久化线段树, 扫描线, 离线处理
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc477_f

## 题目描述

给定一个 $N$ 行 $M$ 列的网格。对于从上往下第 $i$ 行，从左往右第 $L_i$ 列到第 $R_i$ 列的格子被涂成黑色，其余格子被涂成白色。

给定 $Q$ 个查询。对于每个查询，请回答以下问题：

- 给定整数 $A,B,C,D$。请求出从上往下第 $A$ 行到第 $B$ 行、从左往右第 $C$ 列到第 $D$ 列的长方形区域内包含的黑色格子数量。

## 输入格式

输入按以下形式从标准输入给出。

> $N$ $M$ $Q$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_N$ $R_N$  
> $\mathrm{query}_1$  
> $\vdots$  
> $\mathrm{query}_Q$  

每个查询 $\mathrm{query}_i ~ (1 \le i \le Q)$ 以

> $A$ $B$ $C$ $D$

的形式给出。

## 输出格式

输出 $Q$ 行。第 $i$ 行输出第 $i$ 个查询的答案。

## 样例

### 样例输入 #1

```text
3 6 3
2 4
1 1
4 6
1 2 1 4
2 3 3 6
1 1 5 6
```

### 样例输出 #1

```text
4
3
0
```

### 样例输入 #2

```text
10 20 12
3 8
1 4
12 19
5 14
2 2
9 17
1 20
6 11
16 20
7 7
2 8 4 15
6 10 1 9
3 4 1 4
1 10 1 20
4 9 10 18
5 5 1 20
1 6 8 8
8 10 13 20
2 7 1 5
6 9 6 16
3 10 18 20
7 10 7 12
```

### 样例输出 #2

```text
40
15
0
70
27
1
2
5
11
26
8
12
```

## 提示

### 样例解释 1

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc477_f/f3c2fe7111b35059fb57812e77a8217ef6f1ecd650c9702ba02fcd52efcd132f.png)

黑色格子位于上图所示范围。第 $1$ 个查询询问左上蓝色长方形，第 $2$ 个查询询问右下红色长方形，第 $3$ 个查询询问右上绿色长方形范围内的黑色格子数量。

因此，分别输出 $4,3,0$ 即可。

### 约束

- $1 \le N,M,Q \le 2\times10^5$
- $1 \le L_i \le R_i \le M$
- 每个查询满足 $1 \le A \le B \le N$
- 每个查询满足 $1 \le C \le D \le M$
- 输入值均为整数

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-09-28 15:04
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/05iiign1

扫描线太困难了，考虑主席树。

用主席树维护区间加、区间求和。每次修改时将前一个线段树的区间和与懒标记全部继承下来，然后先将两个懒标记全部下传后再进行递归。下传懒标记时直接给主席树暴力增加结点即可。区间求和时也需要下传懒标记。

这样做无疑是会用到很多结点的，不过我们开 $5\times10^7$ 个结点就可以通过，但可能需要用 `int` 卡一下空间。

:::success[AC code]

```
#include<bits/stdc++.h>
using namespace std;
inline int read(){int x;cin>>x;return x;}
const int N=200002;
int n,m,q,rt[N],lc[N<<8],rc[N<<8],lz[N<<8],cnt;
long long sum[N<<8];
inline void putlz(int id,int l,int r,int mid)noexcept
{
	if(!lc[id])lc[id]=++cnt;
	else
	{
		lc[++cnt]=lc[lc[id]],rc[cnt]=rc[lc[id]],
		sum[cnt]=sum[lc[id]],lz[cnt]=lz[lc[id]],lc[id]=cnt;
	}
	if(!rc[id])rc[id]=++cnt;
	else
	{
		lc[++cnt]=lc[rc[id]],rc[cnt]=rc[rc[id]],
		sum[cnt]=sum[rc[id]],lz[cnt]=lz[rc[id]],rc[id]=cnt;
	}
	sum[lc[id]]+=lz[id]*1ll*(mid-l+1),lz[lc[id]]+=lz[id];
	sum[rc[id]]+=lz[id]*1ll*(r-mid),lz[rc[id]]+=lz[id];
	lz[id]=0;
}
inline void build(int&id1,int id2,int l,int r,int tl,int tr)
{
	id1=++cnt,lc[id1]=lc[id2],rc[id1]=rc[id2],sum[id1]=sum[id2],lz[id1]=lz[id2];
	if(l>=tl&&r<=tr)return sum[id1]+=r-l+1,lz[id1]++,void();
	int mid=l+r>>1;
	if(lz[id1])putlz(id1,l,r,mid);
	if(lz[id2])putlz(id2,l,r,mid);
	if(mid>=tl)build(lc[id1],lc[id2],l,mid,tl,tr);
	if(mid<tr)build(rc[id1],rc[id2],mid+1,r,tl,tr);
	sum[id1]=sum[lc[id1]]+sum[rc[id1]];
}
inline long long getsum(int id1,int id2,int l,int r,int tl,int tr)
{
	if(l>=tl&&r<=tr)return sum[id2]-sum[id1];
	int mid=l+r>>1;
	if(lz[id1])putlz(id1,l,r,mid);
	if(lz[id2])putlz(id2,l,r,mid);
	if(mid>=tr)return getsum(lc[id1],lc[id2],l,mid,tl,tr);
	if(mid<tl)return getsum(rc[id1],rc[id2],mid+1,r,tl,tr);
	return getsum(lc[id1],lc[id2],l,mid,tl,tr)+getsum(rc[id1],rc[id2],mid+1,r,tl,tr);
}
signed main()
{
	n=read(),m=read(),q=read();
	for(int i=1,l,r;i<=n;i++)l=read(),r=read(),build(rt[i],rt[i-1],1,m,l,r);
	for(int i=1,a,b,c,d;i<=q;i++)
		a=read(),b=read(),c=read(),d=read(),cout<<getsum(rt[a-1],rt[b],1,m,c,d)<<'\n';
	return 0;
}
```
:::

---

### 题解 2：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：Lovya（UID 555868）
- 发布时间：2026-09-28 20:58
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/fof3fufp

:::info[题目大意]{open}

有一个 $N$ 行 $M$ 列的网格。  
第 $i$ 行，从第 $L_i$ 列到第 $R_i$ 列是黑色，其余为白色。

有 $Q$ 个询问，每个询问给出 $A, B, C, D$，求：

第 $A$ 行到第 $B$ 行，第 $C$ 列到第 $D$ 列这个矩形区域内有多少个黑色格子。

:::

注意到每一行的黑色格子是一个连续的列区间 $[L_i, R_i]$。

我们可以把问题转化为：按行扫描，动态维护每一列当前累计的黑色格子数量，然后处理询问。

具体来说，定义 $f(i,x,y)$ 表示前 $i$ 行中，第 $x$ 列到第 $y$ 列的黑格总数。

那么原询问 $(a,b,c,d)$ 的答案就是：

$$
ans=f(b,c,d)-f(a-1,c,d)
$$

这是因为前 $b$ 行减去前 $s-1$ 行，剩下的正好是第 $s$ 行到第 $b$ 行。

于是，每个询问可以拆成两个计算：

1. 在行号 $b$ 处，需要计算 $f(b,c,d)$，对答案贡献为 $+1$。

2. 在行号 $a-1$ 处，需要计算 $f(a-1,c,d)$，对答案贡献为 $-1$。  

   如果 $a=1$，则 $f(0,c,d) = 0$，直接忽略该计算即可。

将所有计算按行号挂到对应的行上。

然后从第 $1$ 行扫描到第 $N$ 行，线段树维护数组 $sum_j$，表示从 $1$ 行到当前行第 $j$ 列黑色格子的总数。

扫描到第 $i$ 行时：

1. 把第 $i$ 行的黑色区间 $[L_i,R_i]$ 加到 $sum$ 上，即对 $sum_{L_i},sum_{L_i+1},\cdots,sum_{R_i-1},sum_{R_i}$ 每个位置加 $1$。

2. 处理所有挂在第 $i$ 行的计算，查询当前 $sum_{c},sum_{c+1},\cdots,sum_{d-1},sum_{d}$ 的区间和，乘以贡献答案的符号（$+1$ 或 $-1$），累加到对应询问的答案中。

扫描完所有行后，每个询问的答案就计算完毕了。

扫描每一行，$N$ 次区间加和 $2Q$ 次区间求和，总时间复杂度是 $\Omicron((N + Q) \log M)$ 的。对于 $N, M, Q \le 2 \times 10^5$，完全足够。

:::info[code]{open}

```cpp
#include<iostream>
#include<cstdio>
#include<tuple>
#include<cmath>
#include<vector>
#define lc p<<1
#define rc p<<1|1
using namespace std;
int n,m,t,w_temp,l[200005],r[200005];
long long w_ans[200005];
vector<tuple<int,int,int,int> > a[200005];
struct node{
	int l,r;
	long long w_sum,w_tag;
}w_tree[800005];
struct Node{
	int l,r,x,y;
}w_que[200005];
void w_push_up(int p)
{
	w_tree[p].w_sum=w_tree[lc].w_sum+w_tree[rc].w_sum;
}
void w_push_down(int p)
{
	if(!w_tree[p].w_tag)
		return;
	w_tree[lc].w_sum+=(w_tree[lc].r-w_tree[lc].l+1)*w_tree[p].w_tag;
	w_tree[rc].w_sum+=(w_tree[rc].r-w_tree[rc].l+1)*w_tree[p].w_tag;
	w_tree[lc].w_tag+=w_tree[p].w_tag;
	w_tree[rc].w_tag+=w_tree[p].w_tag;
	w_tree[p].w_tag=0;
}
void w_build(int p,int x,int y)
{
	w_tree[p]={x,y,0,0};
	if(x==y)
		return;
	int w_mid=x+y>>1;
	w_build(lc,x,w_mid);
	w_build(rc,w_mid+1,y);
	w_push_up(p);
}
void w_update(int p,int x,int y,int z)
{
	if(x<=w_tree[p].l&&w_tree[p].r<=y)
	{
		w_tree[p].w_sum+=(w_tree[p].r-w_tree[p].l+1)*z;
		w_tree[p].w_tag+=z;
		return;
	}
	int w_mid=w_tree[p].l+w_tree[p].r>>1;
	w_push_down(p);
	if(x<=w_mid)
		w_update(lc,x,y,z);
	if(y>w_mid)
		w_update(rc,x,y,z);
	w_push_up(p);
}
long long w_query(int p,int x,int y)
{
	if(x<=w_tree[p].l&&w_tree[p].r<=y)
		return w_tree[p].w_sum;
	int w_mid=w_tree[p].l+w_tree[p].r>>1;
	long long w_temp=0;
	w_push_down(p);
	if(x<=w_mid)
		w_temp+=w_query(lc,x,y);
	if(y>w_mid)
		w_temp+=w_query(rc,x,y);
	return w_temp;
}
int main()
{
	scanf("%d %d %d",&n,&m,&t);
	for(int i=1;i<=n;i++)
		scanf("%d %d",&l[i],&r[i]);
	for(int i=1;i<=t;i++)
	{
		scanf("%d %d %d %d",&w_que[i].l,&w_que[i].r,&w_que[i].x,&w_que[i].y);
		if(w_que[i].l!=1)
			a[w_que[i].l-1].push_back(make_tuple(i,w_que[i].x,w_que[i].y,-1));
		a[w_que[i].r].push_back(make_tuple(i,w_que[i].x,w_que[i].y,1));
	}
	w_build(1,1,m);
	for(int i=1;i<=n;i++)
	{
		w_update(1,l[i],r[i],1);
		for(tuple<int,int,int,int> w_it:a[i])
			w_ans[get<0>(w_it)]+=w_query(1,get<1>(w_it),get<2>(w_it))*get<3>(w_it);
	}
	for(int i=1;i<=t;i++)
		printf("%lld\n",w_ans[i]);
	return 0;
}
```
:::

---

### 题解 3：AT_abc477_f [ABC477F] Count Cells in a Window题解

- 作者：zpy12345（UID 920886）
- 发布时间：2026-09-28 20:26
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/1eboaylc

- [题目](https://atcoder.jp/contests/abc477/tasks/abc477_f)。
- [我的博客](https://blog.csdn.net/weixin_46785057/article/details/166794113)。


扫描线板子题。

考虑题目要求第 $a$ 行到第 $b$ 行、第 $c$ 列到第 $d$ 列的矩阵内黑点个数，可以拆成求第 $1$ 行到第 $b$ 行、第 $c$ 列到第 $d$ 列的矩阵内黑点个数减去第 $1$ 行到第 $a-1$ 行、第 $c$ 列到第 $d$ 列的矩阵内黑点个数。考虑将询问离线，然后从小到大遍历行，用线段树维护每一列的黑点总数即可。

时间复杂度 $O((N+Q)\log {M})$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
struct node
{
	int l,r,id,op;
};
vector<node> a[N];
int n,m,q,l[N],r[N];
long long ans[N];
long long tree[N<<2],tag[N<<2];
#define ls (p<<1)
#define rs ((p<<1)|1)
#define mid ((l+r)>>1)
void push_up(int p)
{
	tree[p]=tree[ls]+tree[rs];
}
void push_down(int p,int l,int r)
{
	tag[ls]+=tag[p],tag[rs]+=tag[p];
	tree[ls]+=(mid-l+1)*tag[p],tree[rs]+=(r-mid)*tag[p]; 
	tag[p]=0;
}
void update(int p,int l,int r,int L,int R)
{
	if(L<=l&&R>=r)
	{
		tree[p]+=r-l+1,tag[p]++;
		return ;
	}
	push_down(p,l,r);
	if(L<=mid) update(ls,l,mid,L,R);
	if(R>mid) update(rs,mid+1,r,L,R);
	push_up(p);
}
long long query(int p,int l,int r,int L,int R)
{
	if(L<=l&&R>=r) return tree[p];
	push_down(p,l,r);
	long long res=0;
	if(L<=mid) res=query(ls,l,mid,L,R);
	if(R>mid) res+=query(rs,mid+1,r,L,R);
	return res;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>q;
	for(int i=1;i<=n;i++) cin>>l[i]>>r[i];
	for(int i=1;i<=q;i++)
	{
		int aa,bb,cc,dd;
		cin>>aa>>bb>>cc>>dd;
		a[bb].push_back({cc,dd,i,1});
		a[aa-1].push_back({cc,dd,i,-1});
	}
	for(int i=1;i<=n;i++)
	{
		update(1,1,m,l[i],r[i]);
		for(int j=0;j<a[i].size();j++) 
			ans[a[i][j].id]+=a[i][j].op*query(1,1,m,a[i][j].l,a[i][j].r);
	}
	for(int i=1;i<=q;i++) cout<<ans[i]<<"\n";
	return 0;
}
```

---

### 题解 4：ABC477F

- 作者：lijinmo（UID 1369278）
- 发布时间：2026-09-26 22:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/fja6l2z8

蒟蒻第一次场切 F，我还是太菜了。

话说怎么第二次用小号打就打出 F 啊。

## 解析

本题显然无法用正常的二维前缀和解决，所以我们考虑对每个询问使用二维前缀和的形式拆分。

对于一个询问 $q(a,b,x,y)$，表示求左上角为 $(a,b)$，右下角为 $(x,y)$ 的矩形中包含的黑色方格数量。

那么可以将其拆分为：

$$
q(a,b,x,y)=S(x,y)-S(a-1,y)-S(x,b-1)+S(a-1,b-1)
$$

其中，$S(x,y)$ 表示左上角为 $(1,1)$，右下角为 $x,y$ 的矩形中包含的黑色方格数量。

根据这个式子，可以考虑将每个询问分成四个部分进行计算，那么我们还需解决如何计算 $S(x,y)$。

不难想到按 $x$ 从小到大离线所有需求的 $S(x,y)$，然后从小到大扫描矩阵右下角的 $x$ 坐标，再使用线段树来快速做区间加和区间查和。

插入第 $i$ 行只需在线段树上把 $[L_i,R_i]$ 这个区间 $+1$，当前扫描到的询问 $S(x,y)$ 就是线段树上区间 $[1,y]$ 的和。

然后这题就做完了。时间复杂度 $\mathcal{O}((N+Q) \log M)$。

[AC 记录](https://atcoder.jp/contests/abc477/submissions/79550100)

:::success[参考代码]
```cpp
#include<iostream>
#include<algorithm>
#define int long long
using namespace std;
const int N=1e6+5;
int n,m,q,tot;
int l[N],r[N];
struct node
{
	int x,y;
	int id,xs;
}xw[N];
inline bool cmp(node x,node y)
{
	return x.x<y.x;
}
int ans[N];
struct edge
{
	int l,r,sum,lz,len;
}t[N*4];
inline void pushup(int x)
{
	t[x].sum=t[x<<1].sum+t[x<<1|1].sum;
}
inline void pushdown(int x)
{
	if(!t[x].lz) return ;
	t[x<<1].lz+=t[x].lz;
	t[x<<1|1].lz+=t[x].lz;
	t[x<<1].sum+=t[x<<1].len*t[x].lz;
	t[x<<1|1].sum+=t[x<<1|1].len*t[x].lz;
	t[x].lz=0;
}
inline void build(int x,int l,int r)
{
	t[x].l=l;
	t[x].r=r;
	t[x].len=r-l+1;
	if(l==r) return ;
	int mid=(l+r)>>1;
	build(x<<1,l,mid);
	build(x<<1|1,mid+1,r);
}
inline void add(int x,int l,int r,int k)
{
	if(t[x].r<l || t[x].l>r) return ;
	if(t[x].l>=l && t[x].r<=r)
	{
		t[x].sum+=t[x].len*k;
		t[x].lz+=k;
		return ;
	}
	pushdown(x);
	add(x<<1,l,r,k);
	add(x<<1|1,l,r,k);
	pushup(x);
}
inline int query(int x,int l,int r)
{
	if(t[x].r<l || t[x].l>r) return 0;
	if(t[x].l>=l && t[x].r<=r)
	{
		return t[x].sum;
	}
	pushdown(x);
	return query(x<<1,l,r)+query(x<<1|1,l,r);
}
inline int read(){int out=0,fh=1;char cc=getchar();while((cc>'9' || cc<'0') && cc!='-'){cc=getchar();}if(cc=='-'){fh=-1;}while(cc>'9' || cc<'0'){cc=getchar();}while(cc>='0' && cc<='9'){out=out*10+cc-'0';cc=getchar();}return out*fh;}
inline void write(int x){if(x<0){x=-x;putchar('-');}if(x==0){putchar('0');return ;}int num=0;char c[60];while(x){c[++num]=(x%10)+48;x/=10;}while(num){putchar(c[num--]);}}
inline string readstr(){string ans="";char cc=getchar();while(cc==' ' || cc=='\r' || cc=='\n'){cc=getchar();}while(cc!=' ' && cc!='\r' && cc!='\n' && cc!=EOF){ans+=cc;cc=getchar();}return ans;}
inline void writestr(string s){int sz=s.size();for(int i=0;i<sz;i++){putchar(s[i]);}}
inline char readchar(){char cc=getchar();while(cc==' ' || cc=='\r' || cc=='\n'){cc=getchar();}return cc;}
signed main()
{
	n=read(),m=read(),q=read();
	for(int i=1;i<=n;i++)
	{
		l[i]=read(),r[i]=read();
	}
	for(int i=1;i<=q;i++)
	{
		int a=read(),x=read(),b=read(),y=read();
		xw[++tot]={x,y,i,1};
		xw[++tot]={a-1,y,i,-1};
		xw[++tot]={x,b-1,i,-1};
		xw[++tot]={a-1,b-1,i,1};
	}
	build(1,1,2e5);
	sort(xw+1,xw+1+tot,cmp);
	int dq=0;
	for(int i=1;i<=tot;i++)
	{
		while(dq<xw[i].x)
		{
			++dq;
			add(1,l[dq],r[dq],1);
		}
		ans[xw[i].id]+=query(1,1,xw[i].y)*xw[i].xs;
	}
	for(int i=1;i<=q;i++)
	{
		write(ans[i]);
		putchar('\n');
	}
	
	return 0;
}
/*
我是cjn,补肘啦,快速补充愤怒值
*/
```
:::

---

### 题解 5：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-28 06:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/53xm5s12

设 $f(x, y)$ 表示对于第 $y$ 列，第 $1 \sim x$ 行的黑色正方形数量（以下简称为黑色数量）。设 $g(x, l, r) = \sum\limits_{y = l}^r f(x, y)$ 表示对于第 $l \sim r$ 列，第 $1 \sim x$ 行的黑色数量。

那么，询问一个矩形内部的黑色数量，可以拆成两部分：$g(B, C, D) - g(A - 1, C, D)$。

考虑从第 $0$ 行扫到第 $n$ 行，那么 $f, g$ 的定义就可以扔掉 $x$，变成目前扫过的行。

可以用线段树维护 $f(y)$，叶子节点表示目前扫过的行里，第 $y$ 列的黑色数量，那么 $g(l, r)$ 就是区间求和了，每次新扫到第 $i$ 行就是对 $[L_i, R_i]$ 区间加一。

再对每一行维护其会对哪些矩形有贡献，由于每个矩形只被拆成两部分，维护的总数量就是 $2n$。

时间复杂度 $O(n \log n)$。

```cpp
#define lnt long long
const int N = 200005;
struct segment_tree{
	lnt sum[N << 2];
	int lz[N << 2];
	#define ls (x << 1)
	#define rs (x << 1 | 1)
	inline void push_down(int x, int l, int r, int mid){
		if(lz[x]){
			sum[ls] += (lnt)(mid - l + 1) * lz[x];
			lz[ls] += lz[x];
			sum[rs] += (lnt)(r - mid) * lz[x];
			lz[rs] += lz[x];
			lz[x] = 0;
		}
	}
	void add(int x, int l, int r, int tl, int tr){
		if(tl <= l && r <= tr){
			sum[x] += r - l + 1;
			++lz[x];
			return ;
		}
		int mid = (l + r) >> 1;
		push_down(x, l, r, mid);
		if(tl <= mid) add(ls, l, mid, tl, tr);
		if(tr > mid) add(rs, mid + 1, r, tl, tr);
		sum[x] = sum[ls] + sum[rs];
	}
	lnt ask(int x, int l, int r, int tl, int tr){
		if(tl <= l && r <= tr) return sum[x];
		int mid = (l + r) >> 1;
		push_down(x, l, r, mid);
		lnt res = 0ll;
		if(tl <= mid) res += ask(ls, l, mid, tl, tr);
		if(tr > mid) res += ask(rs, mid + 1, r, tl, tr);
		return res;
	}
}tree;
int n, m, q;
int l[N], r[N];
lnt ans[N];
struct node{
	int i, c, d, val;
};
vector<node> a[N];
signed main(){
	n = read(), m = read(), q = read();
	for(int i = 1; i <= n; i++) l[i] = read(), r[i] = read();
	for(int i = 1; i <= q; i++){
        int A = read(), B = read(), C = read(), D = read();
		a[A - 1].push_back({i, C, D, -1});
		a[B].push_back({i, C, D, 1});
	}
    // i = 0 时，贡献为零，可以不计。
	for(int i = 1; i <= n; i++){
		tree.add(1, 1, m, l[i], r[i]);
		for(auto nnn : a[i]){
			lnt res = tree.ask(1, 1, m, nnn.c, nnn.d);
			ans[nnn.i] += nnn.val * res;
		}
	}
	for(int i = 1; i <= q; i++) print(ans[i]), putchar('\n');
	return 0;
}
```

---

### 题解 6：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：Moss345512（UID 1251715）
- 发布时间：2026-09-27 07:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/i6lfiuk5

分块大法好！

#### 算法分析

首先，把整个网格按行分块，分成 $\sqrt n$ 块，每块 $\sqrt n$ 行。

那么我们在查询的时候只需要考虑上下的散块和中间的整块。

> 对于散块，可以枚举其中的每一行，并计算该行中有多少黑格子在询问的范围内。
> 
> 具体地，对于第 $j$ 行，如果这一行的黑格子区间和询问区间有重合部分，那么重合部分也一定是一段区间（区间长度 $>0$），为 $[\max(l_j,c),\min(r_j,d)]$；反之，用这个式子算出的区间长度 $\le0$，由于最后贡献为 $0$，让它和 $0$ 取最大值就可以了。

> 对于整块，我们发现这一块询问的行是满的，只和列有关。因此，我们需要快速求出每一块中连续几列的黑格子数量。
> 
> 可以预处理一个前缀和数组 $f_{i,j}$ 代表第 $i$ 块内第 $1\sim j$ 列的黑格子个数：
> - 由于每行的黑格字是一个区间，所以我们可以先维护一个差分数组代表这一块内每列黑格子数量的差分；
> - 将块内每行的黑格子区间加入后对差分数组做一次前缀和，转化为这一块内每一列的黑格子数量；
> - 再做一次前缀和，维护的就是块内每一列的黑格子数量的前缀和啦！
>
> 在查询第 $j$ 块的时候可以直接利用前缀和，算出贡献为 $f_{j,d}-f_{j,c-1}$。

#### 程序实现
```
#include<cstdio>
#include<algorithm>
#include<cmath>
using namespace std;
int n,m,q,l[250005],r[250005],B; // B 为块长
long long f[450][250005],tot;
int main(){
    scanf("%d %d %d",&n,&m,&q);
    B=sqrt(n)+1; // 计算块长
    for(int i=1;i<=n;i++)scanf("%d %d",&l[i],&r[i]);
    for(int i=1;i<=B;i++){
        for(int j=1;j<=B;j++)f[i][l[(i-1)*B+j]]++,f[i][r[(i-1)*B+j]+1]--; // 差分
        for(int j=1;j<=m;j++)f[i][j]+=f[i][j-1]; // 第一次前缀和
        for(int j=1;j<=m;j++)f[i][j]+=f[i][j-1]; // 第二次前缀和
    }
    for(int i=1,a,b,c,d;i<=q;i++){
        scanf("%d %d %d %d",&a,&b,&c,&d);
        tot=0;
        if((a-1)/B==(b-1)/B)for(int j=a;j<=b;j++) // 整个区间都在同一块内
            tot+=max(0,min(r[j],d)-max(l[j],c)+1); // 暴力计算每一行
        else{
            for(int j=a;j<=(a-1)/B*B+B;j++) // 上散块
                tot+=max(0,min(r[j],d)-max(l[j],c)+1); // 暴力计算每一行
            for(int j=(a-1)/B+2;j<=(b-1)/B;j++) // 中间的整块
                tot+=f[j][d]-f[j][c-1]; // 对每一块用前缀和计算贡献
            for(int j=(b-1)/B*B+1;j<=b;j++) // 下散块
                tot+=max(0,min(r[j],d)-max(l[j],c)+1); // 暴力计算每一行
        }
        printf("%lld\n",tot);
    }
    return 0;
}
```

---

### 题解 7：Count Cells in a Window-题解

- 作者：skyx（UID 1228886）
- 发布时间：2026-09-27 17:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5syxklc6

# Count Cells in a Window-题解
神秘。
## 题目分析
我们把矩形查询拆成两个前缀查询，然后按行做扫描线，比如原题的第二个查询（大红框和大蓝框）：
![](https://cdn.luogu.com.cn/upload/image_hosting/6tyc30qt.webp)

设 $F(x,C,D)$ 表示前 $x$ 行中第 $C$ 到第 $D$ 列的黑格总数，那么查询 $[A,B]\times[C,D]$ 的答案就是 $F(B,C,D)-F(A-1,C,D)$。因此每个询问只需要在扫到第 $B$ 行和第 $A-1$ 行时各查一次，系数分别是 $+1$ 和 $-1$。

考虑用数据结构维护列。从上到下枚举行，扫到第 $i$ 行时，把该行黑色区间 $[L_i,R_i]$ 整体加 $1$。此时数据结构中第 $j$ 列的值，恰好表示前 $i$ 行第 $j$ 列一共有多少个黑格，所以列区间 $[C,D]$ 的和就是 $F(i,C,D)$。这里需要做区间加、区间查，线段树完成。

注意扫描到第 $i$ 行时，先更新 $[L_i,R_i]$，再处理所有挂在第 $i$ 行上的事件。做完了。

## 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long

const int N=2e5+10;

int n,m,q;
int L[N],R[N];
int ans[N];

struct node 
{
	int l,r;
	int s;
	int add;
}tr[N<<2];

struct Query 
{
	int c,d;
	int id;
	int sign;
};

vector<Query> at[N];
void build(int c,int l,int r)
{
	auto &t=tr[c];
	t.l=l;
	t.r=r;
	t.add=t.s=0;

	if(l==r)
	{
		return;
	}
	int mid=(l+r)/2;
	build(c*2,l,mid);
	build(c*2+1,mid+1,r);

}
void pushdown(int c)
{
	auto &t=tr[c];
	if(t.add!=0)
	{
		for(int i=0; i<2; i++)
		{
			int U=c*2+i;
			auto &u=tr[U];
			u.s=u.s+t.add*(u.r-u.l+1);
			u.add=(u.add+t.add);
		}		
	}
	t.add=0;
	
}
void update(int c, int L, int R, int v)
{
	auto &t=tr[c];
	if(R<t.l || t.r<L) return;
	if (L<=t.l && t.r<=R)
	{
		t.s=(t.s+v*(t.r-t.l+1));
		t.add=(t.add+v);
		return;
	}
	pushdown(c);
	update(c*2,L,R,v);
	update(c*2+1,L,R,v);
	t.s=(tr[c*2].s+tr[c*2+1].s);
}

int query(int c, int L, int R)
{
	auto &t=tr[c];
	if(R<t.l || t.r<L) return 0;
	if(L<=t.l && t.r<=R) return t.s;
	pushdown(c);
	return (query(c*2,L,R)+query(c*2+1,L,R));
	
}

signed main() 
{
    int sti=clock();

//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>q;
	for(int i=1;i<=n;i++)
	{
		cin>>L[i]>>R[i];
	}
    build(1,1,m);
	for(int i=1;i<=q;i++)
	{
		int a,b,c,d;
		cin>>a>>b>>c>>d;
		at[b].push_back({c,d,i,1});
		at[a-1].push_back({c,d,i,-1});
	}
	for(int i=1;i<=n;i++)
	{
		update(1,L[i],R[i],1);
		for(auto cur : at[i])
		{
			int v=query(1,cur.c,cur.d);
			ans[cur.id]+=cur.sign*v;
		}
	}
	for(int i=1;i<=q;i++)
	{
		cout<<ans[i]<<endl;
	}

    return 0;
}
```

---

### 题解 8：ABC477F

- 作者：_TwilightSnow_（UID 846041）
- 发布时间：2026-09-27 09:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/olocdkby

~~好想养一只香香软软的可持久化线段树啊。~~

对每一行 $i$ 开一个线段树，记录前 $i$ 行的每列的黑点的数量的和，可持久化一下，但是发现直接区间加加下传懒标记不可行，因为可持久化线段树共用节点，所以直接标记永久化。每次查询第 $B$ 行和第 $A-1$ 行的第 $C\sim D$ 列的和，作差即可。

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i, s, t) for (int i = s; i <= (int)t; i++)
#define pre(i, s, t) for (int i = s; i >= (int)t; i--)
namespace OI {
#ifdef _WIN32
#define getchar _getchar_nolock
#define putchar _putchar_nolock
#else 
#define getchar getchar_unlocked
#define putchar putchar_unlocked
#endif
	inline int rd() {
		int x = 0, f = 1; char c = getchar();
		while (!isdigit(c)) { if (c == '-') f = -1; c = getchar(); }
		while (isdigit(c)) x = x * 10 + c - '0', c = getchar();
		return x * f;
	}
	inline void wt(int x) {
		if (x < 0) putchar('-'), x = -x;
		if (x == 0) return putchar('0'), void();
		string str;
		while (x) str.push_back(x % 10 + '0'), x /= 10;
		reverse(begin(str), end(str));
		for (char &c : str) putchar(c);
	}
	inline void wt(string str) { for (char &c : str) putchar(c); }
}
using namespace OI;
#define mid (((l) + (r)) >> 1)
const int N = 2e5 + 2;
int n, m, q, rt[N], t[N << 6], ls[N << 6], rs[N << 6], tag[N << 6], idx;
// 可持久化线段树+标记永久化
void upd(int &u, int l, int r, int ql, int qr, int v) {
	t[++idx] = t[u], ls[idx] = ls[u], rs[idx] = rs[u], tag[idx] = tag[u], u = idx;
	if (ql <= l && r <= qr) return tag[u] += v, t[u] += (r - l + 1) * v, void();
	if (ql <= mid) upd(ls[u], l, mid, ql, qr, v);
	if (qr > mid) upd(rs[u], mid + 1, r, ql, qr, v);
	t[u] = t[ls[u]] + t[rs[u]] + (r - l + 1) * tag[u];
}
int qry(int u, int l, int r, int ql, int qr, int tot = 0) {
	if (ql <= l && r <= qr) return t[u] + tot * (r - l + 1);
	int res = 0; tot += tag[u];
	if (ql <= mid) res = qry(ls[u], l, mid, ql, qr, tot);
	if (qr > mid) res += qry(rs[u], mid + 1, r, ql, qr, tot);
	return res;
}
signed main() {
	n = rd(), m = rd(), q = rd();
	rep(i, 1, n) {
		int l = rd(), r = rd();
		upd(rt[i] = rt[i - 1], 1, m, l, r, 1);
	}
	for (int a, b, c, d; q--;) {
		a = rd(), b = rd(), c = rd(), d = rd();
		wt(qry(rt[b], 1, m, c, d) - qry(rt[a - 1], 1, m, c, d)), wt("\n");
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：WASETL（UID 1367045）
- 发布时间：2026-09-28 09:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z2kfxvzv

赛时因为 E 因为小错误调太久导致 F 没时间看了。结果发现是扫描线板子，大怒。

我们记横坐标在 $[A, B]$，纵坐标在 $[C, D]$ 的矩形为 $(A, B, C, D)$。可以把这一个矩形的答案拆成 $(1, B, C, D)$ 的答案减去 $(1, A - 1, C, D)$ 的答案。自上到下扫描线。每次区间加，区间查，使用线段树维护。

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 2e5 + 7;
struct node {
	int len;
	ll sum = 0, lasy = 0;
}tr[N << 2];
void pushdown(int p) {
	tr[p << 1].sum += tr[p].lasy * tr[p << 1].len;
	tr[p << 1 | 1].sum += tr[p].lasy * tr[p << 1 | 1].len;
	tr[p << 1].lasy += tr[p].lasy;
	tr[p << 1 | 1].lasy += tr[p].lasy;
	tr[p].lasy = 0;
}
void build(int p, int l, int r) {
	tr[p].len = r - l + 1;
	if(l == r) return ;
	int mid = l + r >> 1;
	build(p << 1, l, mid), build(p << 1 | 1, mid + 1, r);
}
void update(int p, int l, int r, int lq, int rq) {
	if(lq <= l && rq >= r) {
		tr[p].sum += tr[p].len, tr[p].lasy ++;
		return ;
	}
	pushdown(p);
	int mid = l + r >> 1;
	if(lq <= mid) update(p << 1, l, mid, lq, rq);
	if(rq > mid) update(p << 1 | 1, mid + 1, r, lq, rq);
	tr[p].sum = tr[p << 1].sum + tr[p << 1 | 1].sum;
}
ll query(int p, int l, int r, int lq, int rq) {
	if(lq <= l && rq >= r) return tr[p].sum;
	pushdown(p);
	int mid = l + r >> 1;
	ll ret = 0;
	if(lq <= mid) ret += query(p << 1, l, mid, lq, rq);
	if(rq > mid) ret += query(p << 1 | 1, mid + 1, r, lq, rq);
	return ret;
}
struct qry {
	int l, r, val, idx;
};
int n, m, q;
ll ans[N];
vector<qry> qr[N];
pair<int, int> p[N];
int main() {
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> m >> q;
	for(int i = 1; i <= n; i ++) cin >> p[i].first >> p[i].second;
	build(1, 1, m);
	for(int i = 1; i <= q; i ++) {
		int a, b, c, d; cin >> a >> b >> c >> d;
		qr[a - 1].push_back(qry{c, d, -1, i});
		qr[b].push_back(qry{c, d, 1, i});
	}
	for(int i = 1; i <= n; i ++) {
		update(1, 1, m, p[i].first, p[i].second);
		for(auto tmp : qr[i])
			ans[tmp.idx] += tmp.val * query(1, 1, m, tmp.l, tmp.r);
	}
	for(int i = 1; i <= q; i ++) cout << ans[i] << '\n';
	return 0;
}
```
::::

---

### 题解 10：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：LovelyCtj（UID 686399）
- 发布时间：2026-09-28 08:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gw9e0m9y

[F - Count Cells in a Window](https://atcoder.jp/contests/abc477/tasks/abc477_f)

## 题目大意

有一个 $N$ 行 $M$ 列的网格。第 $i$ 行第 $L_i$ 到第 $R_i$ 个格子是黑的，其他都是白的。

给你 $Q$ 个问题，每个问题四个整数 $A,B,C,D$：$(A,C)$ 到 $(B,D)$ 之间的格子中，黑色格子有几个？

### 范围

$$
1\le N,M,Q \le 2 \times 10^5
$$

## 题解

本来最开始想到的是二维前缀和，但是 $O(N^2)$ 过不了，后来感觉这个 $L,R$ 区间很适合用 $O(N\log_2 N)$ 的线段树来做。那么我们维护一个长度为 $m$ 的区间修改区间查询线段树，对于线段树的每一个元素，其值为该列的黑色格子数量。为了计算出中间某一段的答案，我们需要离线处理 $Q$ 个问题，即将 $Q$ 个问题按行号排序，当线段树处理到那一行时就计算答案。又因为每个问题只需要求出其中几行的黑色格子数量，我们用前缀和的思路，对于每个问题，添加两个离线处理的项目，即第 $(0,A-1]$ 行 $[C,D]$ 列区间中黑色格子的数量，以及第 $(0,B]$ 行 $[C,D]$ 列区间中黑色格子的数量，最后将这两个离线处理的答案相减即为最终答案。由于每个问题只用处理两次，所以总时间复杂度依然在 $O(N\log_2M+M\log_2M)$，在题目范围内。

## 代码

```cpp
#include<bits/stdc++.h>
#define ll long long
#define int long long
using namespace std;

struct node{ // 每个子问题的内容
	int l,r,c,d;
	int id;
	int ans=0;
};

const int N = 200010;
const int M = 800010;
ll n,m,a[N];
ll f[M], g[M];
ll x[N],y[N];
ll b,c,d,e,top=0;
node tp[N*2];
ll Ans[N];

bool cmp(node a,node b){
	return a.c<b.c;
}

// 线段树部分

void upd(int rt){
	f[rt] = f[rt<<1] + f[rt<<1|1];
}

void pushup(int l,int r,int rt,int mid){
	f[rt<<1] += g[rt]*(mid-l+1);
	f[rt<<1|1]+=g[rt]*(r-mid);
	g[rt<<1] += g[rt];
	g[rt<<1|1] += g[rt];
	g[rt] = 0;
}

void init(int l=1,int r=n,int rt=1){
	if(l==r){
		f[rt] = a[l];
		return ;
	}
	int mid = l+r>>1;
	init(l,mid,rt<<1);
	init(mid+1,r,rt<<1|1);
	upd(rt);
}

void add(int x,int y,int z,int l=1,int r=m,int rt=1){
	if(x<=l and r<=y){
		f[rt] += z*(r-l+1);
		g[rt] += z;
		return ;
	}
	int mid = l+r>>1;
	pushup(l,r,rt,mid);
	if(x<=mid) add(x,y,z,l,mid,rt<<1);
	if(y>mid)  add(x,y,z,mid+1,r,rt<<1|1);
	upd(rt);
}

int get(int x,int y,int l=1,int r=m,int rt=1){
	if(x<=l and r<=y){
		return f[rt];
	}
	int mid = l+r>>1;
	pushup(l,r,rt,mid);
	ll ans = 0;
	if(x<=mid) ans += get(x,y,l,mid,rt<<1);
	if(y>mid)  ans += get(x,y,mid+1,r,rt<<1|1);
	return ans;
}

// 主程序

signed main(){
	int q;
	cin >> n >> m >> q;
	for(int i=1;i<=n;i++){
		cin >> x[i] >> y[i];
	}
	for(int i=1;i<=q;i++){
		cin >> d >> e >> b >> c;
		tp[++top] = {b,c,d-1,-1,i}; // 添加两个离线任务
		tp[++top] = {b,c,e,1,i};
	}
	sort(tp+1,tp+1+top,cmp); // 按行号排序这些任务
	int j=1;
	for(int i=0;i<n;i++){
		for(;j<=top and tp[j].c==i;j++){ // 离线处理
			tp[j].ans = get(tp[j].l,tp[j].r);
		}
		add(x[i+1],y[i+1],1); // 添加一行
	}
	for(;j<=top;j++){ // 补一下最后一行
		tp[j].ans = get(tp[j].l,tp[j].r);
	}
	for(int i=1;i<=top;i++){ // 加回每个问题的答案
		Ans[tp[i].id] += tp[i].d*(tp[i].ans);
	}
	for(int i=1;i<=q;i++){ // output
		cout << Ans[i] << endl;
	}
	return 0;
}
```

---

### 题解 11：ABC477F 扫描线（BIT 二维数点）+前缀和

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-09-27 00:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jecidffk

## 背景

![](https://cdn.luogu.com.cn/upload/image_hosting/wyitax7v.webp)

吃了 BC 罚时，然后 E 想到 Dijkstra，分类讨论后却忘了可以跑最短路，于是有半个小时想偏了，还有救吗……

反正没时间看 F。

本题解适合想要保留部分独立思考的选手。这是我的折叠框写法 V3。

## 正文

::::info[Hint 1 观察]
观察题目，每次给定一个窗口，然后统计其中有多少个黑格子。

这像什么问题呢？
::::

::::success[Solution 1]
可以发现这题非常适合用扫描线解决。我们将其转换为一个类似[二维数点](https://www.luogu.com.cn/problem/P2163)的问题。

具体地，把每个查询窗口拆成四个角，分别存进结构体，并按行号排序。
::::

::::info[Hint 2 转换]
但是题目每次是把一个区间变为黑格子，这种怎么处理呢？
::::

::::success[Solution 2-1]
首先，当然可以把正常二位数点问题的差分 BIT 变为差分线段树，但是我们还有第二个办法。
::::

::::success[Solution 2-2]
观察到，如果我们只进行一次差分：若每一行 $l$ 到 $r$ 的格子涂黑，只将 BIT 的 $l$ 处 $+1$，$r+1$ 处 $-1$，那么最后进行前缀和还原，求的是**每个格子被多少行覆盖**。

而题目要求的是**前 $y$ 列的黑格总数**，这相当于对“覆盖次数”再做一次前缀和，也就是**前缀和的前缀和**。
::::

::::info[Hint 3 推导]
但是如何用树状数组维护前缀和的前缀和呢？

设差分数组 $d[k]$。

规定以下变量：

- $c$：列号，表示第 $c$ 列。
- $k$：差分数组的下标，$d[k]$ 表示第 $k$ 列处的差分值。
- $y$：查询的列边界，求的是前 $y$ 列的黑格总数。
::::

::::success[Solution 3]
非常详细的解释可以看[这里](https://www.luogu.com.cn/article/6nvvvhfw)。

一次前缀和得到每列的覆盖次数，二次前缀和才是前 $y$ 列的黑格总数。

由定义：
$$
S(y)=\sum_{c=1}^{y}\sum_{k=1}^{c}d[k]
$$

交换求和顺序：固定 $k$，看它被哪些 $c$ 累加。$d[k]$ 会出现在 $c=k,k+1,\dots,y$ 中，共 $y-k+1$ 次，所以：
$$
S(y)=\sum_{k=1}^{y}(y-k+1)d[k]
$$

把系数拆开：
$$
S(y)=(y+1)\sum_{k=1}^{y}d[k]-\sum_{k=1}^{y}k\cdot d[k]
$$

因此，我们只需要维护两个一次前缀和：

- $\sum_{k=1}^{y}d[k]$
- $\sum_{k=1}^{y}k\cdot d[k]$

分别用树状数组 $tr1$ 和 $tr2$ 维护即可。
::::

::::warning[实现细节]
在 `update` 函数中，同时修改 $tr1$ 和 $tr2$。

查询时，前 $y$ 列的黑格总数为：
```cpp
(pt[nw].y + 1) * query(tr1, pt[nw].y) - query(tr2, pt[nw].y)
```

注意点：
- 窗口四个角要按照二维前缀和的容斥拆法，而不是直接放坐标。
- 当点坐标 $x$ 为 $0$ 的时候需要跳过（此时前缀和为 $0$）。
- $tr2$ 在 `update` 函数中不能直接乘 $x$，因为 $x$ 在循环中会动态变化。应该乘传入时的原始坐标 $p$。
- 十年 OI 一场空，不开 `long long` 见祖宗。
::::

::::success[AC Code]
```cpp
#include<iostream>
#include<algorithm>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
LL ans[200005];
struct LN{
	int l,r;
}ln[200005];
struct PT{
	int x;
	int y;
	int s;
	int id;
}pt[800005];
int tot=0;
LL tr1[200005];
LL tr2[200005];
int lowbit(int x){
	return x&-x;
}
void update(int x,LL y){
	int p=x;
	while(x<=200000){
		tr1[x]+=y;
		tr2[x]+=y*p;
		x+=lowbit(x);
	}
	return;
}
LL query(LL tr[],int x){
	LL sum=0;
	while(x>0){
		sum+=tr[x];
		x-=lowbit(x);
	}
	return sum;
}
bool cmp(PT a,PT b){
	return a.x<b.x;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,m,q;
	cin>>n>>m>>q;
	F(i,1,n){
		cin>>ln[i].l>>ln[i].r;
	}
	F(i,1,q){
		int a,b,c,d;
		cin>>a>>b>>c>>d;
		--a,--c;
		pt[++tot].x=a;
		pt[tot].y=c;
		pt[tot].s=1;
		pt[tot].id=i;
		
		pt[++tot].x=a;
		pt[tot].y=d;
		pt[tot].s=-1;
		pt[tot].id=i;
		
		pt[++tot].x=b;
		pt[tot].y=c;
		pt[tot].s=-1;
		pt[tot].id=i;
		
		pt[++tot].x=b;
		pt[tot].y=d;
		pt[tot].s=1;
		pt[tot].id=i;
	}
	//cout<<"tot"<<tot<<'\n';
	sort(pt+1,pt+tot+1,cmp);
	int nw=0;
	while(nw<tot&&pt[nw+1].x==0){
		++nw;
	}
	F(i,1,n){
		update(ln[i].l,1);
		update(ln[i].r+1,-1);
		while(nw<tot&&pt[nw+1].x==i){
			++nw;
			ans[pt[nw].id]+=((pt[nw].y+1)*query(tr1,pt[nw].y)-query(tr2,pt[nw].y))*pt[nw].s;
			//cout<<"pt"<<pt[nw].x<<' '<<pt[nw].y<<' '<<query(pt[nw].y)<<' '<<query(pt[nw].y)*pt[nw].s<<'\n';
		}
	}
	F(i,1,q){
		cout<<ans[i]<<'\n';
	}
	return 0;
}
/*
3 6 3
2 4
1 1
4 6
1 2 1 4
2 3 3 6
1 1 5 6

*/
```
[提交记录](https://atcoder.jp/contests/abc477/submissions/79570569)。
::::

## 附记

预期难度：下位青（二维数点升级版）。

AI：本文部分 LaTeX 和语言经过 DeepSleep 处理。

---

### 题解 12：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：hlb44（UID 1027430）
- 发布时间：2026-09-28 22:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lfpuh4yo

问题等价于：对于每个询问 $(a, b, c, d)$，统计满足以下条件的区间位置对 $(i, x)$ 的数量：
- $a \le i \le b$
- $c \le x \le d$
- $L_i \le x \le R_i$

直接枚举所有 $(i, x)$ 对是不可行的，因为总数可能达到 $O(N^2)$。我们需要一种更高效的方法。

我们考虑将询问拆解。对于每个询问，我们希望计算：

$$\text{ans} = \sum_{i=a}^{b} \max(0, \min(R_i, d) - \max(L_i, c) + 1)$$

这个式子可以进一步拆解为几个部分。设函数 $f(i, c, d)$ 表示区间 $i$ 在位置范围 $[c, d]$ 内的覆盖长度，而我们的目标是计算 $\sum_{i=a}^{b} f(i, c, d)$。

我们进一步拆解，注意到 $f(i, c, d) = \max(0, \min(R_i, d) - \max(L_i, c) + 1)$，因此我们通过容斥原理展开。考虑使用扫描线技巧，将询问按照某个维度排序，然后使用树状数组维护信息。

具体来说，我们可以将所有询问按照 $d$ 排序，然后依次处理。对于每个询问，我们需要计算 $\sum_{i=a}^{b} \max(0, \min(R_i, d) - \max(L_i, c) + 1)$。

我们可以将其拆分为两种情况：
1. 当 $R_i \le d$ 且 $L_i \ge c$ 时：贡献为 $R_i - L_i + 1$；
2. 当 $R_i > d$ 且 $L_i < c$ 时：贡献为 $d - c + 1$；
3. 其他情况：贡献为 $0$ 或部分重叠。

更系统的方法是将每个区间 $i$ 视为一个在位置轴上的覆盖。对于固定的 $c$ 和 $d$，区间 $i$ 的贡献是它与 $[c, d]$ 的交集长度。

我们可以将每个区间 $i$ 拆分成两个事件：
- 在位置 $L_i$ 处，区间 $i$ 开始覆盖。
- 在位置 $R_i + 1$ 处，区间 $i$ 结束覆盖。

然后，对于询问 $(a, b, c, d)$，我们需要统计在位置范围 $[c, d]$ 内，编号在 $[a, b]$ 内的区间覆盖的总长度。

这可以通过扫描线和树状数组来实现。具体步骤如下：

1. 将所有区间事件和询问事件按照位置排序；
2. 使用树状数组维护当前活跃区间（即覆盖当前位置的区间）的编号信息；
3. 对于每个询问，我们需要计算在位置 $c$ 到 $d$ 之间，编号在 $[a, b]$ 内的活跃区间覆盖的总长度。

然而，直接维护每个位置上的活跃区间集合是复杂的。我们可以利用前缀和的思想，将询问转化为两个前缀查询的差。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define fo(i,begin,end) for(int i=begin;i<=end;++i)
#define ll long long
const int N=2e5+5;
int n,m,q,L[N],R[N];
ll cA[N],lA[N],lP[N],ans[N];
struct E{int x,p1,p2,id,tp,sg;};
bool cmp(const E&u,const E&v){
    if(u.x!=v.x) return u.x<v.x;
    return u.tp<v.tp;
}
void add(ll*t,int x,ll v){for(;x<=n;x+=x&-x) t[x]+=v;}
ll sum(ll*t,int x){ll s=0;for(;x>0;x-=x&-x) s+=t[x];return s;}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>m>>q;
    vector<E> e;e.reserve(2*(n+q));
    fo(i,1,n) cin>>L[i]>>R[i],e.push_back({L[i],i,0,0,0,0}),e.push_back({R[i]+1,i,R[i]-L[i]+1,0,1,0});
    fo(i,1,q){int a,b,c,d;cin>>a>>b>>c>>d,e.push_back({d,a,b,i,2,1}),e.push_back({c-1,a,b,i,2,-1});}
    sort(e.begin(),e.end(),cmp);
    for(auto t:e){
        if(t.tp==0) add(cA,t.p1,1),add(lA,t.p1,L[t.p1]);
        else if(t.tp==1) add(cA,t.p1,-1),add(lA,t.p1,-L[t.p1]),add(lP,t.p1,t.p2);
        else ans[t.id]+=t.sg*((t.x+1LL)*(sum(cA,t.p2)-sum(cA,t.p1-1))-(sum(lA,t.p2)-sum(lA,t.p1-1))+(sum(lP,t.p2)-sum(lP,t.p1-1)));
    }
    fo(i,1,q) cout<<ans[i]<<'\n';
    return 0;
}

---

### 题解 13：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-09-28 13:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yn3vuobb

简单题，为啥场切不了。注意到这个题有点像二维数点，考虑类似的做法，离线下来，每次我们注意到矩形就是很多个区间的并，于是考虑使用线段树，区间 $[L_i,R_i]$ 加，然后离线到两个问询 $A-1$ 和 $B$，并且区间查询 $C,D$，然后差不多就做完了，时间复杂度 $O(n \log n)$。

code：

```
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=200009;
ll a[N],n,m,nQ,l[N],r[N],ans[N];
struct Query{
	ll c,d,id,op;
};
vector<Query> q[N];
struct Segment{
	ll l,r,len,s,toAdd;
}tr[N*4];
void pushdown(ll u){
	ll A=tr[u].toAdd;
	tr[u].toAdd=0;
	if(!A) return;
	tr[u*2].toAdd+=A;
	tr[u*2].s+=tr[u*2].len*A;
	tr[u*2+1].toAdd+=A;
	tr[u*2+1].s+=tr[u*2+1].len*A;
}
void build(ll u,ll l,ll r){
	tr[u]=(Segment){l,r,r-l+1,0,0};
	if(l==r) return;
	ll mid=(l+r)/2;
	build(u*2,l,mid);
	build(u*2+1,mid+1,r);
}
void add(ll u,ll l,ll r,ll k){
	if(tr[u].r<l||r<tr[u].l) return;
	if(l<=tr[u].l&&tr[u].r<=r){
		tr[u].s+=tr[u].len*k;
		tr[u].toAdd+=k;
		return;
	}
	pushdown(u);
	add(u*2,l,r,k);
	add(u*2+1,l,r,k);
	tr[u].s=tr[u*2].s+tr[u*2+1].s;
}
ll rsq(ll u,ll l,ll r){
	if(tr[u].r<l||r<tr[u].l) return 0;
	if(l<=tr[u].l&&tr[u].r<=r) return tr[u].s;
	pushdown(u);
	return rsq(u*2,l,r)+rsq(u*2+1,l,r);
}
int main(){
	cin>>n>>m>>nQ;
	for(ll i=1;i<=n;i++) cin>>l[i]>>r[i];
	for(ll i=1;i<=nQ;i++){
		ll a,b,c,d;
		cin>>a>>b>>c>>d;
		q[b].push_back((Query){c,d,i,1});
		if(a>1) q[a-1].push_back((Query){c,d,i,-1});
	}
	build(1,1,m);
	for(ll i=1;i<=n;i++){
		add(1,l[i],r[i],1);
		for(auto j:q[i]) ans[j.id]+=j.op*rsq(1,j.c,j.d);
	}
	for(ll i=1;i<=nQ;i++) cout<<ans[i]<<'\n';
	return 0;
}
```

---

### 题解 14：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-09-28 13:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lgsmj9d5

## 题意简述

有一个 $n \times m$ 的方格，第 $i$ 行第 $j$ 列的格子是黑的当且仅当 $l_i \le j \le r_i$。$q$ 组询问，每组查询 $(a,c)$ 和 $(b,d)$ 围成的矩形中黑格的数量。

$n,m,q \le 2 \times 10^5$。

## 思路

如果 $l_i = r_i$ 发现这就是一个二维数点模板，所以考虑类似的做法。将答案拆成 $(1,c)$ 和 $(b,d)$ 围成的矩形的黑格数量减去 $(1,c)$ 和 $(a-1,d)$ 围成的矩形的黑格数量。

将所有询问按照下边行号从小到大排序。考虑添加第 $x$ 行对答案的贡献并处理所有下边为第 $x$ 行的询问。第 $x$ 行在位置 $[l_x,r_x]$ 均有 $1$ 的贡献，而左右端点为 $s,e$ 的询问的答案即 $[s,e]$ 区间内的贡献之和。

我们只需要一个支持快速区间加、区间求和的数据结构，写一棵线段树即可。时间复杂度 $O((n+q) \log m)$。

## 代码

需要 `long long`。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int n, m, q;
struct SegTree {
  ll tree[524295];
  ll lazy[524295];
  inline void push_up(int l, int r, int p) {
    tree[p] = tree[p << 1] + tree[(p << 1) | 1] + lazy[p] * (r - l + 1);
  }
  void range_add(int s, int e, ll d, int l = 1, int r = m, int p = 1) {
    if (s <= l && r <= e) {
      lazy[p] += d;
      tree[p] += d * (r - l + 1);
      return;
    }
    int mid = (l + r) >> 1;
    if (s <= mid)
      range_add(s, e, d, l, mid, p << 1);
    if (mid < e)
      range_add(s, e, d, mid + 1, r, (p << 1) | 1);
    push_up(l, r, p);
  }
  ll range_sum(int s, int e, int l = 1, int r = m, int p = 1) {
    if (s <= l && r <= e)
      return tree[p];
    int mid = (l + r) >> 1;
    ll ans = lazy[p] * (min(e, r) - max(s, l) + 1);
    if (s <= mid)
      ans += range_sum(s, e, l, mid, p << 1);
    if (mid < e)
      ans += range_sum(s, e, mid + 1, r, (p << 1) | 1);
    return ans;
  }
} t;
int l[200007];
int r[200007];
ll ans[400007];
struct query {
  int idx, k, l, r; // 询问编号，系数（1 / -1），左右端点
  query(int id = 0, int _k = 0, int _l = 0, int _r = 0)
      : idx(id), k(_k), l(_l), r(_r) {}
};
vector<query> qr[200007]; // 下边为 x 的所有询问
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> m >> q;
  for (int i = 1; i <= n; i++)
    cin >> l[i] >> r[i];
  for (int i = 1, a, b, c, d; i <= q; i++) {
    cin >> a >> b >> c >> d;
    qr[a - 1].emplace_back(query(i, -1, c, d));
    qr[b].emplace_back(query(i, 1, c, d));
  }
  for (int i = 1; i <= n; i++) {
    t.range_add(l[i], r[i], 1);
    for (auto x : qr[i])
      ans[x.idx] += x.k * t.range_sum(x.l, x.r);
  }
  for (int i = 1; i <= q; i++)
    cout << ans[i] << '\n';
}
```

---

### 题解 15：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：Camellia2025（UID 1039923）
- 发布时间：2026-09-28 12:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uwfvpi5y

注意到形如```a b c d```的询问可转为```1 b c d```的询问值减去```1 (a - 1) c d```的询问值，扫描线即可。

具体的，把每个询问拆成两个询问后对其排序，然后对于整个矩阵从上到下扫，每扫到一层，用线段树维护前 $i$ 层的黑格子分布情况，然后将对应的询问算贡献即可，属于是板子了。

### code

```
#include <iostream>
#include <algorithm>
 
#define ll long long
 
using namespace std;
 
const int N = 2e5 + 10;
 
int n, m, q, len;
 
int l[N], r[N];
 
ll ans[N];
 
struct SegmentTree {
    ll t[N << 2];
     
    int tag[N << 2];
     
    #define ls (p << 1)
    #define rs (p << 1 | 1)
    #define mid ((l + r) >> 1) 
     
    void spread (int p, int l, int r) {
        if (tag[p]) {
            t[ls] += 1ll * tag[p] * (mid - l + 1);
            t[rs] += 1ll * tag[p] * (r - mid);
            tag[ls] += tag[p];
            tag[rs] += tag[p];
            tag[p] = 0;
        }
    }
     
    void update (int p, int l, int r, int L, int R) {
        if (L <= l && r <= R) return t[p] += 1ll * (r - l + 1), ++ tag[p], void ();
        spread (p, l, r);
        if (L <= mid) update (ls, l, mid, L, R);
        if (R > mid) update (rs, mid + 1, r, L, R);
        t[p] = t[ls] + t[rs];
    }
     
    ll query (int p, int l, int r, int L, int R) {
        if (r < L || R < l) return 0;
        if (L <= l && r <= R) return t[p];
        spread (p, l, r);
        return query (ls, l, mid, L, R) + query (rs, mid + 1, r, L, R);
    }
} seg;
 
struct Query {
    int id, x, w, l, r;
     
    bool operator < (const Query a) const {
        return x < a.x;
    }
} qry[N << 1];
 
int main () {
    cin >> n >> m >> q;
    for (int i = 1; i <= n; ++ i) cin >> l[i] >> r[i];
    for (int i = 1; i <= q; ++ i) {
        int a, b, c, d;
        cin >> a >> b >> c >> d, -- a;
        if (a) qry[++ len] = (Query) {i, a, -1, c, d};
        qry[++ len] = (Query) {i, b, 1, c, d};
    }
    sort (qry + 1, qry + 1 + len);
    for (int i = 1, j = 1; i <= n; ++ i) {
        seg.update (1, 1, m, l[i], r[i]);
        while (j <= len && qry[j].x == i) ans[qry[j].id] += 1ll * qry[j].w * seg.query (1, 1, m, qry[j].l, qry[j].r), ++ j; 
    }
    for (int i = 1; i <= q; ++ i) cout << ans[i] << '\n';
}
```

---

### 题解 16：题解：AT_abc477_f [ABC477F] Count Cells in a Window

- 作者：NoctMote（UID 948249）
- 发布时间：2026-09-28 12:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7cl40b68

# [$\color{#ff9a9e}{\text{my}}\ \color{#a18cd1}{\text{ blog}}$](https://www.cnblogs.com/tkm2013/p/23046331)

### 简化题意

给定一个 $n$ 行 $m$ 列的网格，其中第 $i$ 行的 $[l_i,r_i]$ 被涂成黑色，有 $q$ 次询问，每次需要你回答一个矩形内有多少个黑色块。

### 题解

- 前置知识：扫描线，线段树

这是一个二维数点问题，而且每一层都是连续的区间。

首先对于一个询问，我们用二维前缀和将其拆分成四个询问。

设询问的矩形为从左上角 $(x,y)$ 到右下角 $(xx,yy)$，则二维前缀和公式为：

$$
sum_{xx,yy} - sum_{xx,y-1} - sum_{x-1,y} + sum_{x-1,y-1}
$$

然后我们将这些拆分出的询问按照行排序，从上往下扫描。当扫描到行 $i$ 时，先将区间 $[l_i,r_i]$ 的权值加 $1$，这里可以用线段树维护，然后再处理当前行的询问。由于我们已经按照行排序，所以此时线段树内的区间一定都包含在当前前缀和的范围内，根据列下标在线段树中查询即可。

一个小细节：因为我们从 $1$ 开始枚举，所以提前把行号为 $0$ 的询问去掉。

# [code](https://www.cnblogs.com/tkm2013/p/23046331)

---

### 题解 17：题解：AT_abc477_f

- 作者：xuz_true（UID 1727687）
- 发布时间：2026-09-26 21:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p2n1uwyp

什么是可差分信息，我不会啊。

上个莫队大力维护就做完了。

---

### 题意简述

给你 $n$ 行 $m$ 列的方格，其中第 $i$ 行中第 $l_i$ 至第 $r_i$ 个格子是黑色的。

有 $q$ 个询问，每次询问横坐标在 $[a,b]$ 内且纵坐标在 $[c,d]$ 内的黑色格子有多少个。

### 思路

看到这种题和 $2\times10^5$ 的数据范围就可以考虑莫队。

把 $a$ 和 $b$ 当成 $l$ 和 $r$ 做莫队，那么移动端点就变成了区间修改。\
这里原本考虑用小常数的树状数组试一下能不能冲过去的，但是看见 $2\times10^5$ 就知道大概率不行，放弃了。\
那么有什么手段消掉区间修改带来的这只 $\log$ 呢？

我们观察到修改操作最坏有 $O(n\sqrt{m})$ 次，而查询操作只有 $O(m)$ 次，考虑根号平衡，做到修改 $O(1)$，查询 $O(\sqrt{n})$。\
这个时候注意力开始发力了。从刚才想到的树状数组中得到启示。\
记得树状数组是怎么处理区间修改和区间查询的吗？\
维护一个 $x$ 和一个 $k\times x$ 的前缀和，然后查询时快速计算。\
这里也是一样的，我们对于每一块分别维护 $x$ 和 $k\times x$ 的和，查询时散块暴力累加，整块直接使用信息即可。

下面给出代码。我的码风非常抽象，能理解的话自己理解一下。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define N 200010
int n,m,Q,qsize,B,bl[N],blv[N],L[N],R[N];
long long cnt[N],ton[N],Cnt[N],Ton[N],ans[N];
struct node{
    int l,r,c,d,id;
    friend bool operator <(node x,node y){
        if(bl[x.l]!=bl[y.l])return x.l<y.l;
        if(bl[x.l]&1)return x.r<y.r;
        return x.r>y.r;
    }
}q[N];
inline void update(int x,int k){
    if(x>m)return;
    ton[x]+=k;Ton[blv[x]]+=k;
    cnt[x]+=k*x;Cnt[blv[x]]+=k*x;
}
inline void add(int x){update(L[x],1);update(R[x]+1,-1);}
inline void del(int x){update(L[x],-1);update(R[x]+1,1);}
//维护k和k*pos的和
inline long long pre(int x){
    if(x<=0)return 0;long long s=0,sk=0;
    for(int i=1;i<blv[x];i++){s+=Ton[i];sk+=Cnt[i];}
    for(int i=(blv[x]-1)*B+1;i<=x;i++){s+=ton[i];sk+=cnt[i];}
    return s*(x+1)-sk;
}//暴力计算前缀和
inline long long query(int l,int r){return pre(r)-pre(l-1);}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>m>>Q;qsize=sqrt(n);B=sqrt(m);
    for(int i=1;i<=n;i++)bl[i]=(i-1)/qsize+1;//莫队的块长
    for(int i=1;i<=m;i++)blv[i]=(i-1)/B+1;//分块的块长
    for(int i=1;i<=n;i++)cin>>L[i]>>R[i];
    for(int i=1;i<=Q;i++)cin>>q[i].l>>q[i].r>>q[i].c>>q[i].d,q[i].id=i;
    sort(q+1,q+Q+1);int l=1,r=0;
    for(int i=1;i<=Q;i++){
        while(r<q[i].r)add(++r);
        while(l>q[i].l)add(--l);
        while(r>q[i].r)del(r--);
        while(l<q[i].l)del(l++);//莫队常规移动端点
        ans[q[i].id]=query(q[i].c,q[i].d);//区间查询
    }
    for(int i=1;i<=Q;i++)cout<<ans[i]<<"\n";
    return 0;
}
```

---

