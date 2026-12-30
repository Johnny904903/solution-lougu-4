# AT_abc265_g [ABC265G] 012 Inversion

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc265_g

## 题目描述

给定一个长度为 $N$ 的数列 $A=(A_1,\ldots,A_N)$，其中每个元素都是 $0,1,2$ 之一。  
请依次处理 $Q$ 个查询。每个查询有以下两种类型之一：

- `1 L R`：输出数列 $(A_L,\ldots,A_R)$ 的逆序对数。
- `2 L R S T U`：对于满足 $L\leq i\leq R$ 的每个 $i$，如果 $A_i=0$ 则替换为 $S$，如果 $A_i=1$ 则替换为 $T$，如果 $A_i=2$ 则替换为 $U$。

逆序对数的定义如下：数列 $B=(B_1,\ldots,B_M)$ 的逆序对数是满足 $1\leq i<j\leq M$ 且 $B_i>B_j$ 的整数对 $(i,j)$ 的个数。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $Q$ $A_1$ $A_2$ $\ldots$ $A_N$ $\rm Query_1$ $\rm Query_2$ $\vdots$ $\rm Query_Q$

其中，第 $i$ 个查询 $\rm Query_i$ 按以下两种格式之一给出。

> $1$ $L$ $R$

> $2$ $L$ $R$ $S$ $T$ $U$

## 输出格式

请按顺序输出每个第 $1$ 类查询的答案，每个答案占一行。

## 样例

### 样例输入 #1

```text
5 3
2 0 2 1 0
1 2 5
2 2 4 2 1 0
1 2 5
```

### 样例输出 #1

```text
3
4
```

### 样例输入 #2

```text
3 3
0 1 2
1 1 1
2 1 3 0 0 0
1 1 3
```

### 样例输出 #2

```text
0
0
```

## 提示

### 数据范围

- $1\leq N\leq 10^5$
- $0\leq A_i\leq 2$
- $1\leq Q\leq 10^5$
- 对于每个查询，$1\leq L\leq R\leq N$
- 对于第 $2$ 类查询，$0\leq S,T,U\leq 2$
- 输入中的所有值均为整数

### 样例说明 1

初始时 $A=(2,0,2,1,0)$。
- 第 $1$ 个查询时，$(A_2,A_3,A_4,A_5)=(0,2,1,0)$ 的逆序对数为 $3$。
- 处理第 $2$ 个查询后，$A=(2,2,0,1,0)$。
- 第 $3$ 个查询时，$(A_2,A_3,A_4,A_5)=(2,0,1,0)$ 的逆序对数为 $4$。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：ABC265G 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2023-01-23 22:58
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/9ljjugnk

# ABC265G 题解



## 思路分析

思路比较简单，区间修改区间查询的数据结构第一时间想到线段树。

考虑对于线段树上的每一个节点，维护 $cnt_x$ 表示每个 $x$ 在对应区间里出现的个数，维护 $inv_{x,y}$ 表示区间中出现 $a_i=x,a_j=y$ 且 $i<j$ 的数对数量。

每次修改维护一个关于 $\{0,1,2\}$ 的置换（这里的置换定义不太严谨，不一定是 $0,1,2$ 的一个排列，只是表示 $0,1,2$ 最后欧分别会变成什么元素）的 Lazy Tag，打标记的时候只需要暴力置换 ${0,1,2}$ 的值。

每次回答答案的时候输出所有 $x>y$ 的 $inv_{x,y}$ 的和即可。

时间复杂度 $\Theta(nw^2\log n)$，$w$ 为 $\{a_i\}$ 的值域。

## 代码呈现

下面具体分析一下如何让代码更加清晰：

首先，我们对 Lazy Tag 设立一个结构体 `Record`，用数组 `p[3]` 维护置换 $\{0,1,2\}\gets \{p_0,p_1,p_2\}$：

```cpp
struct Record {
	int p[3]
};
```

接下来，我们要实现一个 `Record` 的构造函数，其中默认的构造函数应该是 $\{p_i\}=\{0,1,2\}$，并且支持构造一个题目中给出的 $\{p_i\}=\{s,t,u\}$ 的标记：

```cpp
struct Record {
	/* Funciton Before */
	Record() { p[0]=0,p[1]=1,p[2]=2; }
	Record(int s,int t,int u) { p[0]=s,p[1]=t,p[2]=u; }
};
```

为了调用方便，我们可以重载 `[]` 运算符，用 `tag[i]` 代替 `tag.p[i]`，从而减少码量：

```cpp
struct Record {
	/* Funciton Before */
	inline int& operator [](const int &i) { return p[i]; }
};
```

由于我们要支持在一轮置换的基础上再进行一轮置换，因此我们可以重载 `+` 运算符，用 `tag1+tag2` 表示先进行 `tag1` 代表的置换，然后再进行 `tag2` 代表的置换：

```cpp
struct Record {
	/* Funciton Before */
	inline friend Record operator +(Record org,Record add) {
		return Record(add[org[0]],add[org[1]],add[org[2]]);
	}
};
```



接下来，我们实现维护每个线段树信息的 `Node` 结构体。

首先，一个 `Node` 结构体要维护 `inv[3][3]` 和 `cnt[3]` 的信息，代表的含义如题所示，同时维护一个 `Record` 结构体表示当前区间对应的 Lazy Tag：

```cpp
struct Node {
	int inv[3][3],cnt[3];
	Record tag; 
};
```

接下来实现构造函数，除了默认的空区间外，我们要在线段树建立的过程中求叶子结点的值，即区间 $[x,x]$，此时 $inv_{x,y}$ 全为 $0$，而  $cnt_{a_x}$ 为 $1$ 其余为 $0$：

```cpp
struct Node {
	/* Funciton Before */
	Node() { memset(inv,0,sizeof(inv)),memset(cnt,0,sizeof(cnt)); }
	Node(int k) { memset(inv,0,sizeof(inv)),memset(cnt,0,sizeof(cnt));++cnt[k];	}
};
```

由于线段树在维护过程中要不断进行 Push Up，因此我们可以重载 `+` 运算符来维护合并左右区间后得到的结果。

此时 $cnt_x$ 直接是左右区间的 $cnt_x$ 之和。

$inv_{x,y}$ 统计的满足 $a_i=x,a_j=y$ 的数对 $(a_i,a_j)$ 数量有三种：

- $a_i,a_j$ 都在左区间，贡献为左区间 $inv_{x,y}$ 的值。
- $a_i$ 在左区间，$a_j$ 在右区间，贡献为左区间 $cnt_x$ 的值乘上右区间 $cnt_y$ 的值。
- $a_i,a_j$ 都在右区间，贡献为右区间 $inv_{x,y}$ 的值。

按照上述过程维护合并操作即可：

```cpp
struct Node {
	/* Funciton Before */
	inline friend Node operator +(Node L,Node R) {
		Node A;
		for(int i:{0,1,2}) A.cnt[i]=L.cnt[i]+R.cnt[i];
		for(int i:{0,1,2}) {
			for(int j:{0,1,2}) {
				if(i==j) continue;
				A.inv[i][j]=L.inv[i][j]+L.cnt[i]*R.cnt[j]+R.inv[i][j];
			}
		}
		return A;
	}
};
```

接下来，在修改操作和线段树 Push Down 的时候，需要不断在一个原有的 `Node` 节点上进行一次置换，暴力执行一个由 `Record` 维护的置换即可：

```cpp
struct Node {
	/* Funciton Before */
	inline void add(Record op) {
		Node ret;
		tag=tag+op;
		for(int i:{0,1,2}) for(int j:{0,1,2}) ret.inv[op[i]][op[j]]+=inv[i][j];
		for(int i:{0,1,2}) for(int j:{0,1,2}) inv[i][j]=(i==j)?0:ret.inv[i][j];
		for(int i:{0,1,2}) ret.cnt[op[i]]+=cnt[i];
		for(int i:{0,1,2}) cnt[i]=ret.cnt[i];
	}
};
```

最后还要统计一个区间对应的 `Node` 节点的答案，实现一个成员函数维护即可：

```cpp
struct Node {
	/* Funciton Before */
	inline int calc() {
		int ret=0;
		for(int i:{0,1,2}) for(int j:{0,1,2}) if(i>j) ret+=inv[i][j];
		return ret;
	}
};
```

最后就是线段树模板和主函数了，这部分的实现比较简单，各位自行完成即可，完整代码如下：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=2e5+1;
struct Record {
	int p[3];
	Record() { p[0]=0,p[1]=1,p[2]=2; }
	Record(int s,int t,int u) { p[0]=s,p[1]=t,p[2]=u; }
	inline int& operator [](const int &i) { return p[i]; }
	inline friend Record operator +(Record org,Record add) {
		return Record(add[org[0]],add[org[1]],add[org[2]]);
	}
};
struct Node {
	int inv[3][3],cnt[3];
	Record tag; 
	Node() { memset(inv,0,sizeof(inv)),memset(cnt,0,sizeof(cnt)); }
	Node(int k) { memset(inv,0,sizeof(inv)),memset(cnt,0,sizeof(cnt));++cnt[k];	}
	inline friend Node operator +(Node L,Node R) {
		Node A;
		for(int i:{0,1,2}) A.cnt[i]=L.cnt[i]+R.cnt[i];
		for(int i:{0,1,2}) {
			for(int j:{0,1,2}) {
				if(i==j) continue;
				A.inv[i][j]=L.inv[i][j]+L.cnt[i]*R.cnt[j]+R.inv[i][j];
			}
		}
		return A;
	}
	inline void add(Record op) {
		Node ret;
		tag=tag+op;
		for(int i:{0,1,2}) for(int j:{0,1,2}) ret.inv[op[i]][op[j]]+=inv[i][j];
		for(int i:{0,1,2}) for(int j:{0,1,2}) inv[i][j]=(i==j)?0:ret.inv[i][j];
		for(int i:{0,1,2}) ret.cnt[op[i]]+=cnt[i];
		for(int i:{0,1,2}) cnt[i]=ret.cnt[i];
	}
	inline int calc() {
		int ret=0;
		for(int i:{0,1,2}) for(int j:{0,1,2}) if(i>j) ret+=inv[i][j];
		return ret;
	}
};
int n,q,a[MAXN];
class SegmentTree {
	private:
		Node tree[MAXN<<2];
		inline int left(int x) { return x<<1; }
		inline int right(int x) { return x<<1|1; }
		inline void pushup(int pos) { tree[pos]=tree[left(pos)]+tree[right(pos)]; }
		inline void pushdown(int pos) {
			tree[left(pos)].add(tree[pos].tag);
			tree[right(pos)].add(tree[pos].tag);
			tree[pos].tag=Record();
		}
	public:
		inline void Build(int l=1,int r=n,int pos=1) {
			if(l==r) {
				tree[pos]=Node(a[l]);
				return ;
			}
			int mid=(l+r)>>1;
			Build(l,mid,left(pos));
			Build(mid+1,r,right(pos));
			pushup(pos);
			return ;
		}
		inline void Modify(int ul,int ur,Record k,int l=1,int r=n,int pos=1) {
			if(ul<=l&&r<=ur) {
				tree[pos].add(k);
				return ;
			}
			pushdown(pos);
			int mid=(l+r)>>1;
			if(ul<=mid) Modify(ul,ur,k,l,mid,left(pos));
			if(mid<ur) Modify(ul,ur,k,mid+1,r,right(pos));
			pushup(pos);
		}
		inline Node Query(int ul,int ur,int l=1,int r=n,int pos=1) {
			if(ul<=l&&r<=ur) return tree[pos];
			pushdown(pos);
			int mid=(l+r)>>1;
			if(ur<=mid) return Query(ul,ur,l,mid,left(pos));
			if(mid<ul) return Query(ul,ur,mid+1,r,right(pos));
			return Query(ul,ur,l,mid,left(pos))+Query(ul,ur,mid+1,r,right(pos));
		}
}	S;
signed main() {
	scanf("%lld%lld",&n,&q);
	for(int i=1;i<=n;++i) scanf("%lld",&a[i]);
	S.Build();
	while(q--) {
		int op;
		scanf("%lld",&op);
		if(op==1) {
			int l,r;
			scanf("%lld%lld",&l,&r);
			printf("%lld\n",S.Query(l,r).calc());
		}
		if(op==2) {
			int l,r,s,t,u;
			scanf("%lld%lld%lld%lld%lld",&l,&r,&s,&t,&u);
			S.Modify(l,r,Record(s,t,u));
		}
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc265_g [ABC265G] 012 Inversion

- 作者：MaiJingYao666（UID 736024）
- 发布时间：2025-08-19 14:40
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/g3qetnl3

# AT_abc265_g [ABC265G] 012 Inversion 题解  
线段树太难了，有没有不用脑子的做法。有的，包有的，我们直接分块。  
### 解题思路  
我们考虑要怎么维护逆序对数量，可以对于一个块，将其贡献拆成两部分：块内的和块外的。  
***
先想想在块内的，我们可以直接维护在块中 $(0,1)$，$(0,2)$，$(1,0)$，$(1,2)$，$(2,0)$，$(2,1)$ 的有序数对的个数。一个块中的逆序对数量就是 $(2,0)$ 和 $(2,1)$ 和 $(1,0)$ 的总数。  

那么它在操作二中怎么维护呢？首先在两端不完整的块，直接暴力修改重建。  

对于中间的比较抽象：我们考虑原来的数对对修改后数对的贡献。比如 $s,t,u$ 如果对应 $2,0,0$，那么新的 $(2,0)$ 数对就是原来的 $(0,1)$ 加上 $(0,2)$ 的数量；同理，如果对应 $0,1,1$ 那么新的 $(2,0)$ 的数量就是 $0$。大力枚举即可 ~~（18 种情况）~~。  

但是我们别忘了前面的有“暴力修改”这一操作，所以我们还要记录一个懒标记，记录**原来为某个值**的现在是哪个值，容易维护，不作细说。  
***
接下来考虑维护不同块内的逆序对。这个更简单。  

我们接下来维护一个块内 $0$，$1$，$2$ 的个数，非常容易维护，不做细说。  

然后在每次操作一的时候，从右往左枚举每个块，设在这个块右边 $0,1,2$ 的个数为 $cnt_0,cnt_1,cnt_2$，块内 $0,1,2$ 的个数为 $c_0,c_1,c_2$，那么这块贡献的逆序对数量就是 $c_2\times(cnt_0+cnt_1)+c_1\times cnt_0$。然后加上去就行。  

然后就搞定了。  

### AC 代码  
学校比赛赛时写的，两百多行，老师说虽然不是好做法，能写出来很厉害了。  
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+50,M=550;
typedef long long ll;
int n,q,maxn,ks;
int a[N],pos[N];
int L[M],R[M];
struct node{
	ll cnt[3];
	short bt[3];
	ll back[3][3]; 
}p[M];
inline ll check(int l,int r){
	int x=pos[l],y=pos[r];
	ll res=0,cnt0=0,cnt1=0;
	if(x==y){
		for(int i=r;i>=l;i--){
			if(p[y].bt[a[i]]==2) res+=cnt0+cnt1;
			else if(p[y].bt[a[i]]==1) res+=cnt0,cnt1++;
			else cnt0++;
		}
		return res;
	}
	for(int i=r;i>=L[y];i--){
		if(p[y].bt[a[i]]==2) res+=cnt0+cnt1;
		else if(p[y].bt[a[i]]==1) res+=cnt0,cnt1++;
		else cnt0++;
	}
	for(int i=y-1;i>x;i--){
		res+=p[i].back[2][0]+p[i].back[2][1]+p[i].back[1][0];
		res+=p[i].cnt[2]*(cnt0+cnt1);
		res+=p[i].cnt[1]*cnt0;
		cnt0+=p[i].cnt[0];
		cnt1+=p[i].cnt[1];
	}
	for(int i=R[x];i>=l;i--){
		if(p[x].bt[a[i]]==2) res+=cnt0+cnt1;
		else if(p[x].bt[a[i]]==1) res+=cnt0,cnt1++;
		else cnt0++;
	}
	return res;
}
inline void sett(int l,int r,int u,int v,int w){
	int x=pos[l],y=pos[r];
	if(x==y){
		for(int i=L[x];i<=R[x];i++) a[i]=p[x].bt[a[i]];
		for(int i=l;i<=r;i++){
			if(a[i]==0) a[i]=u;
			else if(a[i]==1) a[i]=v;
			else a[i]=w;
		}
		p[x].bt[0]=0,p[x].bt[1]=1,p[x].bt[2]=2;
		p[x].back[0][1]=p[x].back[0][2]=p[x].back[1][0]=p[x].back[1][2]=p[x].back[2][0]=p[x].back[2][1]=0;
		int cnt0=0,cnt1=0,cnt2=0;
		for(int i=R[x];i>=L[x];i--){
			if(a[i]==0){
				p[x].back[0][1]+=cnt1;
				p[x].back[0][2]+=cnt2;
				cnt0++;
			}
			if(a[i]==1){
				p[x].back[1][0]+=cnt0;
				p[x].back[1][2]+=cnt2;
				cnt1++;
			}
			if(a[i]==2){
				p[x].back[2][0]+=cnt0;
				p[x].back[2][1]+=cnt1;
				cnt2++;
			}
		}
		p[x].cnt[0]=cnt0,p[x].cnt[1]=cnt1,p[x].cnt[2]=cnt2;
		return;
	}
	for(int i=L[y];i<=R[y];i++) a[i]=p[y].bt[a[i]];
	for(int i=L[y];i<=r;i++){
		if(a[i]==0) a[i]=u;
		else if(a[i]==1) a[i]=v;
		else a[i]=w;
	}
	p[y].back[0][1]=p[y].back[0][2]=p[y].back[1][0]=p[y].back[1][2]=p[y].back[2][0]=p[y].back[2][1]=0;
	p[y].bt[0]=0,p[y].bt[1]=1,p[y].bt[2]=2;
	int cnt0=0,cnt1=0,cnt2=0;
	for(int i=R[y];i>=L[y];i--){
		if(a[i]==0){
			p[y].back[0][1]+=cnt1;
			p[y].back[0][2]+=cnt2;
			cnt0++;
		}
		if(a[i]==1){
			p[y].back[1][0]+=cnt0;
			p[y].back[1][2]+=cnt2;
			cnt1++;
		}
		if(a[i]==2){
			p[y].back[2][0]+=cnt0;
			p[y].back[2][1]+=cnt1;
			cnt2++;
		}
	}
	p[y].cnt[0]=cnt0,p[y].cnt[1]=cnt1,p[y].cnt[2]=cnt2;
	for(int i=y-1;i>x;i--){
		int t01=0,t02=0,t10=0,t12=0,t20=0,t21=0;
		if(u==0 && v==1) t01+=p[i].back[0][1],t10+=p[i].back[1][0];
		if(u==0 && v==2) t02+=p[i].back[0][1],t20+=p[i].back[1][0];
		if(u==0 && w==1) t01+=p[i].back[0][2],t10+=p[i].back[2][0];
		if(u==0 && w==2) t02+=p[i].back[0][2],t20+=p[i].back[2][0];
		if(u==1 && v==0) t10+=p[i].back[0][1],t01+=p[i].back[1][0];
		if(u==1 && v==2) t12+=p[i].back[0][1],t21+=p[i].back[1][0];
		if(u==1 && w==0) t10+=p[i].back[0][2],t01+=p[i].back[2][0];
		if(u==1 && w==2) t12+=p[i].back[0][2],t21+=p[i].back[2][0];
		if(u==2 && v==0) t20+=p[i].back[0][1],t02+=p[i].back[1][0];
		if(u==2 && v==1) t21+=p[i].back[0][1],t12+=p[i].back[1][0];
		if(u==2 && w==0) t20+=p[i].back[0][2],t02+=p[i].back[2][0];
		if(u==2 && w==1) t21+=p[i].back[0][2],t12+=p[i].back[2][0];
		if(v==0 && w==1) t01+=p[i].back[1][2],t10+=p[i].back[2][1];
		if(v==0 && w==2) t02+=p[i].back[1][2],t20+=p[i].back[2][1];
		if(v==1 && w==0) t10+=p[i].back[1][2],t01+=p[i].back[2][1];
		if(v==1 && w==2) t12+=p[i].back[1][2],t21+=p[i].back[2][1];
		if(v==2 && w==0) t20+=p[i].back[1][2],t02+=p[i].back[2][1];
		if(v==2 && w==1) t21+=p[i].back[1][2],t12+=p[i].back[2][1];
		p[i].back[0][1]=t01,p[i].back[0][2]=t02;
		p[i].back[1][0]=t10,p[i].back[1][2]=t12;
		p[i].back[2][0]=t20,p[i].back[2][1]=t21;
		int cct[5]={0,0,0,0};
		cct[u]+=p[i].cnt[0];
		cct[v]+=p[i].cnt[1];
		cct[w]+=p[i].cnt[2];
		p[i].cnt[0]=cct[0],p[i].cnt[1]=cct[1],p[i].cnt[2]=cct[2];
		if(p[i].bt[0]==0) p[i].bt[0]=u;
		else if(p[i].bt[0]==1) p[i].bt[0]=v;
		else p[i].bt[0]=w;
		if(p[i].bt[1]==0) p[i].bt[1]=u;
		else if(p[i].bt[1]==1) p[i].bt[1]=v;
		else p[i].bt[1]=w;
		if(p[i].bt[2]==0) p[i].bt[2]=u;
		else if(p[i].bt[2]==1) p[i].bt[2]=v;
		else p[i].bt[2]=w;
	}
	for(int i=L[x];i<=R[x];i++) a[i]=p[x].bt[a[i]];
	for(int i=l;i<=R[x];i++){
		if(a[i]==0) a[i]=u;
		else if(a[i]==1) a[i]=v;
		else a[i]=w;
	}
	p[x].bt[0]=0,p[x].bt[1]=1,p[x].bt[2]=2;
	cnt0=0,cnt1=0,cnt2=0;
	p[x].back[0][1]=p[x].back[0][2]=p[x].back[1][0]=p[x].back[1][2]=p[x].back[2][0]=p[x].back[2][1]=0;
	for(int i=R[x];i>=L[x];i--){
		if(a[i]==0){
			p[x].back[0][1]+=cnt1;
			p[x].back[0][2]+=cnt2;
			cnt0++;
		}
		if(a[i]==1){
			p[x].back[1][0]+=cnt0;
			p[x].back[1][2]+=cnt2;
			cnt1++;
		}
		if(a[i]==2){
			p[x].back[2][0]+=cnt0;
			p[x].back[2][1]+=cnt1;
			cnt2++;
		}
	}
	p[x].cnt[0]=cnt0,p[x].cnt[1]=cnt1,p[x].cnt[2]=cnt2;
}
inline void build(){
	for(int i=1;i<=ks;i++){
		p[i].cnt[0]=p[i].cnt[1]=p[i].cnt[2]=0;
		p[i].bt[0]=0,p[i].bt[1]=1,p[i].bt[2]=2;
		p[i].back[0][1]=p[i].back[0][2]=p[i].back[1][0]=p[i].back[1][2]=p[i].back[2][0]=p[i].back[2][1]=0;
		for(int j=R[i];j>=L[i];j--){
			if(a[j]==0){
				p[i].back[0][1]+=p[i].cnt[1];
				p[i].back[0][2]+=p[i].cnt[2];
				p[i].cnt[0]++;
			}
			else if(a[j]==1){
				p[i].back[1][0]+=p[i].cnt[0];
				p[i].back[1][2]+=p[i].cnt[2];
				p[i].cnt[1]++;
			}
			else{
				p[i].back[2][0]+=p[i].cnt[0];
				p[i].back[2][1]+=p[i].cnt[1];
				p[i].cnt[2]++;
			}
		}
	}
}
int main(){
	scanf("%d%d",&n,&q);
	maxn=sqrt(n);
	ks=(n+maxn-1)/maxn;
	for(int i=1;i<=ks;i++){
		L[i]=(i-1)*maxn+1;
		R[i]=i*maxn;
	}
	R[ks]=n;
	for(int i=1;i<=n;i++){
		scanf("%d",a+i);
		pos[i]=(i-1)/maxn+1;
	}
	build();
	for(int i=1;i<=q;i++){
		int op,l,r,s,t,u;
		scanf("%d%d%d",&op,&l,&r);
		if(op==1) printf("%lld\n",check(l,r));
		else{
			scanf("%d%d%d",&s,&t,&u);
			if(s==0 && t==1 && u==2) continue;
			sett(l,r,s,t,u);
		}
	}
}
```

---

### 题解 3：ABC265G

- 作者：Epoch_L（UID 415256）
- 发布时间：2023-01-13 13:24
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/s0mbl9xf

## Solution
区间修改和区间查询，考虑线段树。

由于所有数 $\in\{0,1,2\}$，对于一个区间，维护以下信息：

+ $ans(i,j)$ 表示形如 $(i,j)$ 这样的逆序对。

+ $sum(i)$ 表示数字 $i$ 出现的个数。

+ $s,t,u$ 的 $tag$ 标记。

上传标记很简单，$sum$ 就直接加，$ans(i,j)$ 就是左区间 $ans$ 和右区间 $ans$ 和左区间 $sum(i)$ 乘右区间 $sum(j)$。

```cpp
void pushup(int p){
  for(int i=0;i<3;i++)sum[p][i]=sum[ls[p]][i]+sum[rs[p]][i];
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)
    ans[p][i][j]=ans[ls[p]][i][j]+ans[rs[p]][i][j]+1ll*sum[ls[p]][i]*sum[rs[p]][j];
}
```

主要是怎么处理标记，注意到原序列 $0\to s,1\to t,2\to u$，仅仅涉及到一个交换的问题，只需要开一个临时变量，然后将其赋回来即可。

```cpp
tmp[0]=s;tmp[1]=t;tmp[2]=u;
for(int i=0;i<3;i++){
  a[tmp[i]]+=sum[p][i];//注意是+，因为没有保证 s,t,u 互不相等
  for(int j=0;j<3;j++)res[tmp[i]][tmp[j]]+=ans[p][i][j];
}
for(int i=0;i<3;i++)sum[p][i]=a[i];
for(int i=0;i<3;i++)for(int j=0;j<3;j++)ans[p][i][j]=res[i][j];
```

下传标记要注意，并非直接覆盖，例如原来有 $tags=1$，现在多一个 $tagt=2$，等价于 $tags=2$。也就是说我们得看上一次变成了什么，结合代码理解。

```cpp
tags[p]=tmp[tags[p]];
tagt[p]=tmp[tagt[p]];
tagu[p]=tmp[tagu[p]];//tmp 的定义同上一段代码
```

查询就是将多个区间合并，区间内的直接加 $ans$，跨区间的需要记一下前面的区间出现了多少个 $1,2$，然后将能产生贡献的数乘起来加入答案即可。

## Code
细节多，有点难写，2.78KB 成功压到了 99 行。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define pb push_back
#define mkp make_pair
#define fi first
#define se second
using ll=long long;
using pii=pair<int,int>;
using pll=pair<ll,ll>;
using ull=unsigned long long;
inline void read(int &x){
  char ch=getchar();
  int r=0,w=1;
  while(!isdigit(ch))w=ch=='-'?-1:1,ch=getchar();
  while(isdigit(ch))r=(r<<1)+(r<<3)+(ch^48),ch=getchar();
  x=r*w;
}
const int N=1e5+7;
int n,q,x,lst1,lst2;
ll ss;
struct seg_tree{
  int root,tot,sum[N*4][3],tags[N*4],tagt[N*4],tagu[N*4],ls[N*4],rs[N*4];
  ll ans[N*4][3][3];
  void pushup(int p){
    for(int i=0;i<3;i++)sum[p][i]=sum[ls[p]][i]+sum[rs[p]][i];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)
      ans[p][i][j]=ans[ls[p]][i][j]+ans[rs[p]][i][j]+1ll*sum[ls[p]][i]*sum[rs[p]][j];
  }
  void update(int p,int s,int t,int u){
    int a[3],tmp[3];
    ll res[3][3];
    for(int i=0;i<3;i++)a[i]=0;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)res[i][j]=0;
    tmp[0]=s;tmp[1]=t;tmp[2]=u;
    for(int i=0;i<3;i++){
      a[tmp[i]]+=sum[p][i];
      for(int j=0;j<3;j++)res[tmp[i]][tmp[j]]+=ans[p][i][j];
    }
    for(int i=0;i<3;i++)sum[p][i]=a[i];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)ans[p][i][j]=res[i][j];
    if(tags[p]==-1)tags[p]=s,tagt[p]=t,tagu[p]=u;
    else{
      tags[p]=tmp[tags[p]];
      tagt[p]=tmp[tagt[p]];
      tagu[p]=tmp[tagu[p]];
    }
  }
  void pushdown(int p){
    update(ls[p],tags[p],tagt[p],tagu[p]);
    update(rs[p],tags[p],tagt[p],tagu[p]);
    tags[p]=tagt[p]=tagu[p]=-1;
  }
  void pre(int &p,int l=1,int r=n){
    if(!p)p=++tot;
    if(l==r){read(x),sum[p][x]++;return;}
    int mid=l+r>>1;
    pre(ls[p],l,mid);pre(rs[p],mid+1,r);
    pushup(p);tags[p]=tagt[p]=tagu[p]=-1;
  }
  void modify(int &p,int ql,int qr,int s,int t,int u,int l=1,int r=n){
    if(!p)p=++tot;
    if(ql<=l&&r<=qr){
      update(p,s,t,u);
      return;
    }
    if(tags[p]!=-1)pushdown(p);
    int mid=l+r>>1;
    if(ql<=mid)modify(ls[p],ql,qr,s,t,u,l,mid);
    if(qr>mid)modify(rs[p],ql,qr,s,t,u,mid+1,r);
    pushup(p);
  }
  ll query(int &p,int ql,int qr,int l=1,int r=n){
    if(!p)p=++tot;
    if(ql<=l&&r<=qr){
      ss+=lst2*(sum[p][0]+sum[p][1]);
      ss+=lst1*sum[p][0];
      lst1+=sum[p][1];lst2+=sum[p][2];
      return ans[p][2][0]+ans[p][2][1]+ans[p][1][0];
    }
    if(tags[p]!=-1)pushdown(p);
    int mid=l+r>>1;
    ll tmp=0;
    if(ql<=mid)tmp+=query(ls[p],ql,qr,l,mid);
    if(qr>mid)tmp+=query(rs[p],ql,qr,mid+1,r);
    return tmp;
  }
}tr;
int main(){
  read(n);read(q);tr.pre(tr.root);
  while(q--){
    int op,l,r,s,t,u;read(op);read(l);read(r);
    if(op==1){
      ss=lst1=lst2=0;
      printf("%lld\n",tr.query(tr.root,l,r)+ss);
    }
    else read(s),read(t),read(u),tr.modify(tr.root,l,r,s,t,u);
  }
  return 0;
}
```

---

### 题解 4：题解：AT_abc265_g [ABC265G] 012 Inversion

- 作者：_recollector_（UID 795344）
- 发布时间：2025-07-18 15:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rofl6xxs

## 思路

我们考虑对于每一个节点维护两个值：每个数出现的次数和每个有序数对出现的次数，不难发现这个很容易合并。

考虑如何打上标记，也很简单，只需要记录一下每个数的新位置置换一下即可。

时间复杂度 $O(n+m\log n)$。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
int a[N];
struct node{
	int ans[3][3],cnt[3];
}tr[N<<2];
int tag[N<<2][3];
node pushup(node ls,node rs)
{
	node res;
	memset(res.ans,0,sizeof res.ans);
	memset(res.cnt,0,sizeof res.cnt);
	for(int i=0;i<3;++i)
		res.cnt[i]+=ls.cnt[i]+rs.cnt[i];
	for(int i=0;i<3;++i)
		for(int j=0;j<3;++j)
			res.ans[i][j]+=ls.ans[i][j]+rs.ans[i][j]+ls.cnt[i]*rs.cnt[j];
	return res;
}
void addtag(int p,int pl,int pr,int f[])
{
	node res;
	int nt[3];
	memset(res.ans,0,sizeof res.ans);
	memset(res.cnt,0,sizeof res.cnt);
	memset(nt,0,sizeof nt);
	for(int i=0;i<3;++i)
	{
		nt[i]=f[tag[p][i]];
		res.cnt[f[i]]+=tr[p].cnt[i];
		for(int j=0;j<3;++j)
			res.ans[f[i]][f[j]]+=tr[p].ans[i][j];
	}
	tr[p]=res;
	for(int i=0;i<3;++i)
		tag[p][i]=nt[i];
}
void pushdown(int p,int pl,int pr)
{
	int mid=(pl+pr)>>1;
	addtag(p<<1,pl,mid,tag[p]);
	addtag(p<<1|1,mid+1,pr,tag[p]);
	for(int i=0;i<3;++i)
		tag[p][i]=i;
}
void build(int p,int pl,int pr)
{
	for(int i=0;i<3;++i)
		tag[p][i]=i;
	if(pl==pr)
	{
		memset(tr[p].ans,0,sizeof tr[p].ans);
		memset(tr[p].cnt,0,sizeof tr[p].cnt);
		++tr[p].cnt[a[pl]];
		return ;
	}
	int mid=(pl+pr)>>1;
	build(p<<1,pl,mid);
	build(p<<1|1,mid+1,pr);
	tr[p]=pushup(tr[p<<1],tr[p<<1|1]);
}
void update(int p,int pl,int pr,int L,int R,int s,int t,int u)
{
	if(R<pl||pr<L)
		return ;
	if(L<=pl&&pr<=R)
	{
		int f[3];f[0]=s,f[1]=t,f[2]=u;
		addtag(p,pl,pr,f);
		return ;
	}
	int mid=(pl+pr)>>1;
	pushdown(p,pl,pr);
	update(p<<1,pl,mid,L,R,s,t,u);
	update(p<<1|1,mid+1,pr,L,R,s,t,u);
	tr[p]=pushup(tr[p<<1],tr[p<<1|1]);
}
node query(int p,int pl,int pr,int L,int R)
{
	if(L<=pl&&pr<=R)return tr[p];
	int mid=(pl+pr)>>1;
	pushdown(p,pl,pr);
	if(R<=mid)return query(p<<1,pl,mid,L,R);
	if(L>mid)return query(p<<1|1,mid+1,pr,L,R);
	return pushup(query(p<<1,pl,mid,L,R),query(p<<1|1,mid+1,pr,L,R));
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;++i)
		cin>>a[i];
	build(1,1,n);
	for(int op,l,r,s,t,u;m--;)
	{
		cin>>op>>l>>r;
		if(op==1)
		{
			node res=query(1,1,n,l,r);
			cout<<res.ans[1][0]+res.ans[2][0]+res.ans[2][1]<<'\n';
		}
		else
		{
			cin>>s>>t>>u;
			update(1,1,n,l,r,s,t,u);
		}
	}
}
```

---

### 题解 5：ABC265G 题解

- 作者：LinkWish（UID 408180）
- 发布时间：2022-12-27 08:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yl0wzwkt

因为值只有 $0,1,2$，所以可以直接使用线段树维护一个区间内的信息 $cnt_i$ 和  $c_{i,j}(i\ne j)$ 分别代表区间内 $i$ 的个数和区间内满足 $a_x=i,a_y=j,x<y$ 的二元组 $(x,y)$ 的数量。

区间合并时，设左区间为 $lc$，右区间为 $rc$，结果为 $x$。

显然，

$x_{num_i}=lc_{num_i}+rc_{num_i}$

$x_{c_{i,j}}=lc_{c_{i,j}}+rc_{c_{i,j}}+lc_{num_i}\times rc_{num_j}$

对于题目中的 $0,1,2$ 之间的相互转换，我们可以对于每个节点维护一个 $f_i$ 表示 $i$ 变成了 $f_i$。所以每次更改的时候我们需要重新计算一下。设原先节点信息为 $x$，计算后的信息为 $y$，则

$y_{num_i}=\sum\limits_{j=0}^2 [f_j=i]\times x_{num_j}$

$y_{c_{i,j}}=\sum\limits_{k=0}^2\sum\limits_{l=0}^2[k\ne l]\times[f_k\ne f_l]\times[f_k=i]\times[f_l=j]\times x_{c_{i,j}}$

$y_{f_i}=f_{y_{f_i}}$

标记的下传直接用上述的三个式子即可，在下传后记得 $x_{f_i}:=i(0\leq i \leq 2)$。

程序只给出主体部分，主要是前面一部分的模板有一些影响观感，而且给出主体已经能够辅助理解。

```cpp
//Linkwish's code
const int N=100005;
struct node{
	int pos[3];
	int num[3];
	int c[3][3];
	inline node(){
		for(int i=0;i<3;i++)pos[i]=i;
		memset(num,0,sizeof num);
		memset(c,0,sizeof c);
	}
}t[N<<2];
int n,m;
int a[N];
inline int ls(int x){return x<<1;}
inline int rs(int x){return x<<1|1;}
inline node merge(node x,node y){
	node res;
	for(int i=0;i<3;i++)res.num[i]=x.num[i]+y.num[i];
	for(int i=0;i<3;i++){
		for(int j=0;j<3;j++){
			if(i==j)continue;
			res.c[i][j]=x.c[i][j]+y.c[i][j]+x.num[i]*y.num[j];
		}
	}
	return res;
}
inline void trans(node &x,int *f){
	node tmp;
	for(int i=0;i<3;i++){
		tmp.num[f[i]]+=x.num[i];
		tmp.pos[i]=f[x.pos[i]];
	}
	for(int i=0;i<3;i++){
		for(int j=0;j<3;j++){
			if(i==j||f[i]==f[j])continue;
			tmp.c[f[i]][f[j]]+=x.c[i][j];
		}
	}
	x=tmp;
}
inline void push_down(int x){
	trans(t[ls(x)],t[x].pos);
	trans(t[rs(x)],t[x].pos);
	for(int i=0;i<3;i++)t[x].pos[i]=i;
}
void build(int x,int l,int r){
	if(l==r){
		t[x].num[a[l]]=1;
		return ;
	}
	int mid=(l+r)>>1;
	build(ls(x),l,mid);
	build(rs(x),mid+1,r);
	t[x]=merge(t[ls(x)],t[rs(x)]);
}
void modify(int x,int l,int r,int L,int R,int *f){
	if(l>=L&&r<=R){
		trans(t[x],f);
		return ;
	}
	push_down(x);
	int mid=(l+r)>>1;
	if(L<=mid)modify(ls(x),l,mid,L,R,f);
	if(R>mid)modify(rs(x),mid+1,r,L,R,f);
	t[x]=merge(t[ls(x)],t[rs(x)]);
}
node ask(int x,int l,int r,int L,int R){
	if(l>=L&&r<=R)return t[x];
	push_down(x);
	int mid=(l+r)>>1;
	node res;
	if(L<=mid)res=ask(ls(x),l,mid,L,R);
	if(R>mid)res=merge(res,ask(rs(x),mid+1,r,L,R));
	return res;
}
signed main(){
	read(n),read(m);
	for(int i=1;i<=n;i++)read(a[i]);
	build(1,1,n);
	int op,x,y;
	int g[3],ans;
	node res;
	while(m--){
		read(op),read(x),read(y);
		if(op==1){
			res=ask(1,1,n,x,y),ans=0;
			for(int i=1;i<3;i++)
				for(int j=i-1;~j;j--)
					ans+=res.c[i][j];
			writeln(ans);
		}
		else{
			for(int i=0;i<3;i++)read(g[i]);
			modify(1,1,n,x,y,g);
		}
	}
	return 0;
}
```

---

### 题解 6：AT_abc265_g

- 作者：Nygglatho（UID 322620）
- 发布时间：2025-07-12 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kzh2dhoa

考虑不带修改怎么做。

令 $f_{l,r,x,y}$ 表示 $[l,r]$ 区间内满足 $i<j,a_i=x,a_j=y$ 的 $(i,j)$ 数量，$t_{l,r,x}$ 表示 $[l,r]$ 区间内满足 $a_i=x$ 的 $i$ 的数量。

假如你知道了 $[l,mid]$ 区间和 $(mid,r]$ 区间的 $f$ 和 $t$ 信息，显然有转移：

- $t_{l,r,x}=t_{l,mid,x}+t_{mid+1,r,x}$
- $f_{l,r,x,y}=f_{l,mid,x,y}+f_{mid+1,r,x,y}+t_{l,mid,x}\cdot t_{mid+1,r,y}$。

然后就可以线段树维护了。

---

考虑 $\forall i\in [l,r],a_i\gets v_{a_i}$ 这个操作会对 $f_{l,r,x,y}$ 和 $t_{l,r,x}$ 造成什么影响。

令 $f'_{l,r,x,y}$ 和 $t'_{l,r,x}$ 表示修改后 $f$ 和 $t$ 的值，有：
- $t'_{l,r,x}= \sum\limits_{i\mid v_i=x}t_{l,r,i}$。
- $f'_{l,r,x,y}=\sum\limits_{i,j\mid v_i=x,v_j=y}f_{l,r,i,j}$。

这样就可以维护修改了。

---

考虑区间修改怎么维护 lazytag。

你发现如果一个区间 $[l,r]$ 的数先使 $a_i\gets x_{a_i}$ 再使 $a_i\gets y_{a_i}$ 等价于先使 $x_i\gets y_{x_i}$ 再使 $a_i\gets x_{a_i}$。

然后有了这个性质你就可以维护 lazytag 了。令 $b_i$ 为每次区间修改时的 lazytag，只需要让 $b_i\gets v_{b_i}$ 即可，$v$ 是原题面中的 $S,T,U$。下传同理。

[Submission](https://atcoder.jp/contests/abc265/submissions/67498765)

---

### 题解 7：AT_abc265_g [ABC265G] 012 Inversion 题解

- 作者：yqr123YQR（UID 554886）
- 发布时间：2024-03-16 22:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jeezng8j

板板题。
### 题意
维护值域为 $\{0,1,2\}$ 的序列，支持操作：
- 修改：将给定区间 $[l,r]$ 内的 $0,1,2$ 分别替换为给定的 $s,t,u$；
- 查询：求给定区间 $[l,r]$ 的逆序对数。

### 思路
值域很小，所以完全可以维护出 $\forall i,j\in\{0,1,2\}$ 的 $(i,j)$ 数对出现的数量 $p_{i,j}$（前一个数出现的位置比后一个数出现的位置更靠前），以及 $0/1/2$ 各自出现的次数 $cnt_{0/1/2}$。

——这不直接线段树？

- 维护

考虑数对 $(i,j)$ 的数量，只能由 $3$ 种累积而成：
1. 左区间原有的：就是左儿子维护的 $(i,j)$ 数量；
2. 右区间原有的：就是右儿子维护的 $(i,j)$ 数量；
3. 一左一右的：因为数对中的 $i$ 在左区间，$j$ 在右区间，互不影响。由乘法原理，可以直接算左儿子记录的 $cnt_i$ 乘右儿子记录的 $cnt_j$，即为该情况的方案。

$cnt$ 的修改较简单，不加叙述。
- 修改

可以直接在节点上维护 $tag_{0/1/2}$，分别表示 $0/1/2$ 会被替换成什么值。`pushdown` 时将每种数对 $(i,j)$ 的数量累积进新的 $p_{tag_i,tag_j}$ 就行，$cnt$ 同理。

~~只要不像蠢猪笨牛一样，`pushdown` 时把左右儿子节点的标记给覆盖了就行。~~
### 代码
```cpp
#include<stdio.h>
#include<ctype.h>
#include<memory.h> 
typedef long long ll;
typedef unsigned long long ull;
const int maxn = 100000;
namespace IO {
	const int bufsize = 230005;
	static char obuf[bufsize], *p3 = obuf, *p4 = obuf + bufsize;
	char gtchar()
	{
		static char buf[bufsize], *p1 = buf, *p2 = buf;
		return p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, bufsize, stdin), p1 == p2)? EOF: *p1++;
	}
	void flush() {fwrite(obuf, 1, p3 - obuf, stdout), p3 = obuf;}
	void ptchar(char ch)
	{
		if(p3 == p4) flush();
		*p3++ = ch;
	}
	void write(ll x)
	{
		if(x < 0) ptchar('-'), x = -x;
		if(x > 9) write(x / 10);
		ptchar(x - x / 10 * 10 ^ 48);
	}
	ll read()
	{
		ll ret = 0;
		char ch = gtchar();
		bool f = false;
		while(!isdigit(ch)) f = ch == '-', ch = gtchar();
		while(isdigit(ch)) ret = (ret << 3) + (ret << 1) + (ch ^ 48), ch = gtchar();
		return f? -ret: ret;
	}
}
using IO::read;
using IO::write;
int n, m, a[maxn + 5];
struct segment_tree {
	struct node {
		ll p[3][3];
		int cnt[3], tag[3];
		void init() {
			for(int i = 0; i <= 2; i++)
			{
				cnt[i] = 0, tag[i] = i;
				for(int j = 0; j <= 2; j++) p[i][j] = 0;
			}
		}
		friend node operator + (node a, node b) {
			node ret;
			for(int i = 0; i <= 2; i++)
			{
				ret.cnt[i] = a.cnt[i] + b.cnt[i], ret.tag[i] = i;
				for(int j = 0; j <= 2; j++) ret.p[i][j] = a.p[i][j] + b.p[i][j] + (ll) a.cnt[i] * b.cnt[j];//每种数对，要么由左右区间自己提供，要么就是横跨左右区间。
			}
			return ret;
		}
	}tr[maxn * 4 + 5];
	#define l(k) k << 1
	#define r(k) k << 1 | 1
	void build(int k, int sl, int sr) {
		tr[k].init();
//		for(int i = 0; i <= 2; i++) tr[k].tag[i] = i;
		if(sl == sr) return tr[k].cnt[a[sl]] = 1, void();
		int mid = sl + sr >> 1;
		build(l(k), sl, mid), build(r(k), mid + 1, sr);
		pushup(k);
	}
	void change(int k, int s, int t, int u) {
		int ncnt[3], to[3] = {s, t, u};
		ll np[3][3];
		memset(ncnt, 0, sizeof ncnt);
		memset(np, 0, sizeof np);
		for(int i = 0; i <= 2; i++)
		{
			ncnt[to[i]] += tr[k].cnt[i];
			for(int j = 0; j <= 2; j++) np[to[i]][to[j]] += tr[k].p[i][j];
		}
		memcpy(tr[k].cnt, ncnt, sizeof ncnt);
		memcpy(tr[k].p, np, sizeof np);
		for(int i = 0; i <= 2; i++) tr[k].tag[i] = to[tr[k].tag[i]];
	}
	void pushdown(int k) {
		int s = tr[k].tag[0], t = tr[k].tag[1], u = tr[k].tag[2];
		change(l(k), s, t, u), change(r(k), s, t, u);
		for(int i = 0; i <= 2; i++) tr[k].tag[i] = i; 
	}
	void pushup(int k) {tr[k] = tr[l(k)] + tr[r(k)];}
	void modify(int k, int sl, int sr, int ql, int qr, int s, int t, int u) {
		if(ql <= sl && sr <= qr) return change(k, s, t, u);
		int mid = sl + sr >> 1;
		pushdown(k);
		if(ql <= mid) modify(l(k), sl, mid, ql, qr, s, t, u);
		if(qr > mid) modify(r(k), mid + 1, sr, ql, qr, s, t, u);
		pushup(k);
	}
	node query(int k, int sl, int sr, int ql, int qr) {
		if(ql <= sl && sr <= qr) return tr[k];
		int mid = sl + sr >> 1;
		node ret;
		ret.init();
		pushdown(k);
		if(ql <= mid) ret = query(l(k), sl, mid, ql, qr);
		if(qr > mid) ret = ret + query(r(k), mid + 1, sr, ql, qr);
		return ret;
	}

	void print(int k, int sl, int sr) {
		if(sl == sr)
		{
			for(int i = 0; i <= 2; i++) if(tr[k].cnt[i]) printf("%d(%d)", i, tr[k].cnt[i]);
			printf(" ");
			return;
		}
		int mid = sl + sr >> 1;
		pushdown(k);
		print(l(k), sl, mid), print(r(k), mid + 1, sr);
	}
	#undef l
	#undef r
}tree;
ll solve(segment_tree::node t)
{
	ll ret = t.p[1][0] + t.p[2][1] + t.p[2][0];
//	for(int i = 1; i <= 2; i++) for(int j = 0; j < i; j++) ret += t.p[i][j];
	return ret;
}
int main()
{
// 	freopen("array.in", "r", stdin);
// 	freopen("array.out", "w", stdout);
	n = read(), m = read();
	for(int i = 1; i <= n; i++) a[i] = read();
	tree.build(1, 1, n);
	for(int i = 1, op, l, r, s, t, u; i <= m; i++)
	{
		op = read(), l = read(), r = read();
		if(op == 1) write(solve(tree.query(1, 1, n, l, r))), IO::ptchar('\n');
		else s = read(), t = read(), u = read(), tree.modify(1, 1, n, l, r, s, t, u);
//		tree.print(1, 1, n), puts("====");
	}
	IO::flush();
	return 0;
}
/*
5 5
2 1 0 2 1
1 2 4
1 1 5
2 1 4 1 1 1
1 2 4
1 1 5
*/
```

---

