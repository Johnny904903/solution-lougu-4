# AT_abc476_e [ABC476E] Min-Max Swap

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟, 线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc476_e

## 题目描述

给定 $(1,2,\ldots,N)$ 的一个排列 $P=(P_1,P_2,\ldots,P_N)$，以及两个长度均为 $M$ 的整数序列 $L=(L_1,L_2,\ldots,L_M)$ 和 $R=(R_1,R_2,\ldots,R_M)$。

按照 $i=1,2,\ldots,M$ 的顺序，对排列 $P$ 执行以下操作：

- 在 $P_{L_i},P_{L_i+1},\ldots,P_{R_i}$ 中，交换最小元素与最大元素的位置。

求完成 $M$ 次操作后排列 $P$ 中的各个元素。

## 输入格式

输入从标准输入按以下格式给出：

> $N$ $M$  
> $P_1$ $P_2$ $\ldots$ $P_N$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_M$ $R_M$

## 输出格式

从前到后输出完成 $M$ 次操作后排列 $P$ 中的所有元素，相邻元素之间用空格分隔。

## 样例

### 样例输入 #1

```text
5 3
3 1 4 2 5
1 3
1 5
1 4
```

### 样例输出 #1

```text
3 4 2 5 1
```

### 样例输入 #2

```text
6 7
3 6 5 2 4 1
4 5
2 3
3 5
4 6
3 4
1 6
3 5
```

### 样例输出 #2

```text
3 5 4 6 2 1
```

## 提示

### 样例 1 解释

初始时，$P=(3,1,4,2,5)$。

- 当 $i=1$ 时，在 $P_1,P_2,P_3$ 中，最小元素是 $P_2$，最大元素是 $P_3$。交换 $P_2$ 和 $P_3$ 后，得到 $P=(3,4,1,2,5)$。
- 当 $i=2$ 时，在 $P_1,P_2,P_3,P_4,P_5$ 中，最小元素是 $P_3$，最大元素是 $P_5$。交换 $P_3$ 和 $P_5$ 后，得到 $P=(3,4,5,2,1)$。
- 当 $i=3$ 时，在 $P_1,P_2,P_3,P_4$ 中，最小元素是 $P_4$，最大元素是 $P_3$。交换 $P_3$ 和 $P_4$ 后，得到 $P=(3,4,2,5,1)$。

完成三次操作后，$P=(3,4,2,5,1)$。

### 数据范围

- $2\le N\le 2\times 10^5$。
- $1\le M\le 2\times 10^5$。
- $P$ 是 $(1,2,\ldots,N)$ 的一个排列。
- $1\le L_i < R_i\le N$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：NoctMote（UID 948249）
- 发布时间：2026-09-22 08:02
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/e87d8fdo

# [$\color{#ff9a9e}{\text{my}}\ \color{#a18cd1}{\text{ blog}}$](https://www.cnblogs.com/tkm2013/p/23046331)

## 简化题意
给你一个长度位 $n$ 的数组 $a$，每一次操作给定一个区间 $l,r$，交换其中的最大值和最小值。

## 题解

可以直接按照题意模拟，求出最小值和最大值的位置，然后交换。

求位置的过程可以用线段树优化，交换后再修改线段树即可。

这里详细讲一下寻找位置的过程：如果当前的 $[l,r]$ 完全在查询区间之内，则判断最小值在左子树还是右子树，然后递归寻找。

如果不完全在查询区间内，则判断左右子树是否与查询区间有交集，若有则递归寻找，最后取两者返回值中位置较小的那个。

## [code](https://www.cnblogs.com/tkm2013/p/23046331)

如果对你有帮助的话请点个赞🙏🙏🙏

---

### 题解 2：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：Gardener2015（UID 2044409）
- 发布时间：2026-09-22 17:49
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/p44tqta7

### 思路
最大值和最小值比较好维护，可以使用线段树，难点就在于要交换最大值和最小值所在的位置，我们发现线段树很难维护最大值和最小值的位置，于是不妨换一个角度想，注意到 $P$ 是一个 $1$ 到 $N$ 的排列，这是一个很重要的性质，这就说明 $P$ 中的每个数都是唯一的，且值域不超过 $N$，那么我们就很自然的想到了一个思路：定义 $id_i$ 表示值为 $i$ 的元素所在的位置，在输入时提前处理好 $id$ 数组的值，然后对 $P$ 建一颗线段树，维护区间最大值和最小值，每次操作时先求出区间内的最大值和最小值，然后通过 $id$ 数组将最大值和最小值的位置求出来，直接在线段树上进行交换，然后同时交换 $id$ 数组，最后输出每个元素的值即可。
### 代码
```cpp
#include<bits/stdc++.h>
#define maxn 200001
using namespace std;
int n,m,a[maxn],tree[maxn*4],tree1[maxn*4],id[maxn];
void pushup(int u){
	tree[u]=max(tree[u*2],tree[u*2+1]);
	tree1[u]=min(tree1[u*2],tree1[u*2+1]);
	return;
}
void build(int u,int l,int r){
	if(l==r){
		tree[u]=tree1[u]=a[l];
		return;
	}
	int mid=(l+r)/2;
	build(u*2,l,mid);
	build(u*2+1,mid+1,r);
	pushup(u);
	return;
}
void update(int u,int l,int r,int p,int x){
	if(l==r){
		tree[u]=x;
		tree1[u]=x;
        return;
    }
	else{
		int mid=(l+r)/2;
		if(mid>=p)
			update(u*2,l,mid,p,x);
		else
			update(u*2+1,mid+1,r,p,x);
	}
	pushup(u);
	return;
}
int query(int u,int L,int R,int l,int r){
	if(l<=L&&R<=r)
		return tree[u];
	int mid=(L+R)/2,ans=-2147483648;
	if(l<=mid)
		ans=max(ans,query(u*2,L,mid,l,r));
	if(r>mid)
		ans=max(ans,query(u*2+1,mid+1,R,l,r));
	return ans;
}
int query1(int u,int L,int R,int l,int r){
	if(l<=L&&R<=r)
		return tree1[u];
	int mid=(L+R)/2,ans=214748364;
	if(l<=mid)
		ans=min(ans,query1(u*2,L,mid,l,r));
	if(r>mid)
		ans=min(ans,query1(u*2+1,mid+1,R,l,r));
	return ans;
}
int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		id[a[i]]=i;
	}
	build(1,1,n);
	for(int i=1;i<=m;i++){
		int x,y,maxx,minn;
		cin>>x>>y;
		maxx=query(1,1,n,x,y);
		minn=query1(1,1,n,x,y);
		update(1,1,n,id[maxx],minn);
		update(1,1,n,id[minn],maxx);
		swap(id[maxx],id[minn]);
	}
	for(int i=1;i<=n;i++)
		cout<<query(1,1,n,i,i)<<' ';
	return 0;
}
```
[AC 记录](https://atcoder.jp/contests/abc476/submissions/79377008)。

---

### 题解 3：ABC476E

- 作者：lijinmo（UID 1369278）
- 发布时间：2026-09-20 13:03
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dt1cqz8h

E 放个模拟是何意味啊。出题人你在干什么。

## 解析

纯模拟。

由于这个序列是一个排列，所以直接用一个数组来存每个数的位置，然后用线段树来维护区间最小值和最大值。

每次操作用线段树查出最小和最大的数的值，然后再进行两次单点修改，最后别忘了交换两个数在位置数组中的位置。

时间复杂度 $\mathcal{O((n+m) \log n)}$。

[AC 记录](https://atcoder.jp/contests/abc476/submissions/79371296)

:::success[参考代码]
```cpp
#include<iostream>
#define int long long
using namespace std;
const int N=2e5+5;
int n,m;
int p[N];
int wz[N];
int l,r;
struct node
{
	int l,r,mn,mx;
}t[N*4];
inline void pushup(int x)
{
	t[x].mn=min(t[x<<1].mn,t[x<<1|1].mn);
	t[x].mx=max(t[x<<1].mx,t[x<<1|1].mx);
}
inline void build(int x,int l,int r)
{
	t[x].l=l;
	t[x].r=r;
	if(l==r)
	{
		t[x].mn=t[x].mx=p[l];
		return ;
	}
	int mid=(l+r)>>1;
	build(x<<1,l,mid);
	build(x<<1|1,mid+1,r);
	pushup(x);
}
inline void change(int x,int d,int k)
{
	if(t[x].l==t[x].r)
	{
		t[x].mn=t[x].mx=k;
		p[d]=k;
		return ;
	}
	if(d<=t[x<<1].r) change(x<<1,d,k);
	else change(x<<1|1,d,k);
	pushup(x);
}
inline int qmn(int x,int l,int r)
{
	if(t[x].r<l || t[x].l>r) return 1e9;
	if(t[x].l>=l && t[x].r<=r)
	{
		return t[x].mn;
	}
	return min(qmn(x<<1,l,r),qmn(x<<1|1,l,r));
}
inline int qmx(int x,int l,int r)
{
	if(t[x].r<l || t[x].l>r) return 0;
	if(t[x].l>=l && t[x].r<=r)
	{
		return t[x].mx;
	}
	return max(qmx(x<<1,l,r),qmx(x<<1|1,l,r));
}
inline int read(){int out=0,fh=1;char cc=getchar();while((cc>'9' || cc<'0') && cc!='-'){cc=getchar();}if(cc=='-'){fh=-1;}while(cc>'9' || cc<'0'){cc=getchar();}while(cc>='0' && cc<='9'){out=out*10+cc-'0';cc=getchar();}return out*fh;}
inline void write(int x){if(x<0){x=-x;putchar('-');}if(x==0){putchar('0');return ;}int num=0;char c[60];while(x){c[++num]=(x%10)+48;x/=10;}while(num){putchar(c[num--]);}}
inline string readstr(){string ans="";char cc=getchar();while(cc==' ' || cc=='\r' || cc=='\n'){cc=getchar();}while(cc!=' ' && cc!='\r' && cc!='\n' && cc!=EOF){ans+=cc;cc=getchar();}return ans;}
inline void writestr(string s){int sz=s.size();for(int i=0;i<sz;i++){putchar(s[i]);}}
inline char readchar(){char cc=getchar();while(cc==' ' || cc=='\r' || cc=='\n'){cc=getchar();}return cc;}
signed main()
{
	n=read(),m=read();
	for(int i=1;i<=n;i++)
	{
		p[i]=read();
		wz[p[i]]=i;
	}
	build(1,1,n);
	for(int i=1;i<=m;i++)
	{
		l=read(),r=read();
		int mn=qmn(1,l,r);
		int mx=qmx(1,l,r);
		int wn=wz[mn];
		int wx=wz[mx];
		change(1,wn,mx);
		change(1,wx,mn);
		swap(wz[mn],wz[mx]);
//		cout<<mn<<' '<<mx<<"-=-\n";
	}
	for(int i=1;i<=n;i++)
	{
		write(qmn(1,i,i));
		putchar(' ');
	}
	
	return 0;
}
/*
我是cjn,补肘啦,快速补充愤怒值
*/
```
:::

---

### 题解 4：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：wangyichen_0711（UID 1011779）
- 发布时间：2026-09-22 16:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6lx452cw

题面很好理解就不讲了。

注意到求区间极值并动态维护，考虑使用线段树。

此时线段树如果存值可能会很难维护，于是我们可以存储下标。

最后交换后两个单点修改即可。

代码见下：

```cpp
//今夜は月が綺麗ですね
#include <bits/stdc++.h>
using namespace std;
const int N=400100;
int maf[N<<2],mif[N<<2],a[N],n,m;
void pushupmi(int x){
	if(a[mif[x<<1]]<a[mif[x<<1|1]])mif[x]=mif[x<<1];
	else mif[x]=mif[x<<1|1];
}
void pushupma(int x){
	if(a[maf[x<<1]]>a[maf[x<<1|1]])maf[x]=maf[x<<1];
	else maf[x]=maf[x<<1|1];
}
void build(int x,int l,int r){
	if(l==r){
		maf[x]=mif[x]=l;
		return ;
	}
	int mid=(l+r)>>1;
	build(x<<1,l,mid),build(x<<1|1,mid+1,r);
	pushupmi(x),pushupma(x);
}
int querymi(int x,int l,int r,int st,int ed){
	if(st<=l&&r<=ed){
		return mif[x];
	}
	int mid=(l+r)>>1;
	int s=0,t=0;
	if(st<=mid)s=querymi(x<<1,l,mid,st,ed);
	if(mid<ed)t=querymi(x<<1|1,mid+1,r,st,ed);
	if(!s)s=t;if(!t)t=s;
	if(a[s]<a[t])return s;
	else return t;
}
int queryma(int x,int l,int r,int st,int ed){
	if(st<=l&&r<=ed){
		return maf[x];
	}
	int mid=(l+r)>>1;
	int s=0,t=0;
	if(st<=mid)s=queryma(x<<1,l,mid,st,ed);
	if(mid<ed)t=queryma(x<<1|1,mid+1,r,st,ed);
	if(!s)s=t;if(!t)t=s;
	if(a[s]>a[t])return s;
	else return t;
}
int stt,edd;
void updatami(int x,int l,int r,int q){
	if(l==q&&r==q){
		mif[x]=q;
		return ;
	}
	int mid=(l+r)>>1;
	if(q<=mid)updatami(x<<1,l,mid,q);
	else updatami(x<<1|1,mid+1,r,q);
	pushupmi(x);
	pushupma(x);//务必注意，修改后可能二者都有所改变，两个都要pushup
}
void updatama(int x,int l,int r,int q){
	if(l==q&&r==q){
		maf[x]=q;
		return ;
	}
	int mid=(l+r)>>1;
	if(q<=mid)updatama(x<<1,l,mid,q);
	else updatama(x<<1|1,mid+1,r,q);
	pushupmi(x);
	pushupma(x);//赛后想了想这个可能可以和上面的合并在一起，希望读者证明优化
}
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i];
	build(1,1,n);
	for(int i=1;i<=m;i++){
		int l,r;cin>>l>>r;
		stt=querymi(1,1,n,l,r);
		edd=queryma(1,1,n,l,r);
		swap(a[stt],a[edd]);
		updatami(1,1,n,edd);
		updatama(1,1,n,stt);
	}
	for(int i=1;i<=n;i++)cout<<a[i]<<" ";
	return 0-0;
}
```

---

### 题解 5：题解：AT_abc476_e Min-Max Swap

- 作者：lonys（UID 1629089）
- 发布时间：2026-09-21 17:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wis65xt8

## AT_abc476_e 题解

### 前言

没学过**提高**的别看了，快划走。

### 分析

首先，我们注意到，$p$ 是一个 $1\sim n$ 的排列。

这意味着位置是确定的，只要确定值，就能找到**唯一位置**。

区间带修改**最值**，我们一下子就能想到——**线段树**。

我们需要维护这些东西：

- 区间最值查询
- 下标映射

显然，第一个操作使用线段树即可解决，但是，最好看一看修改怎么办。

令这两个位置的值是 $a$ 和 $b$。

令 $d=a-b$，交换 $a$ 和 $b$ 就相当于 $a$ 减去 $d$，$b$ 加上 $d$。

每次会交换下标映射中的两个元素。

最后，输出每一个位置的值就可以了。

### 代码实现

由于我区间修改写多了，所以写的区间修改（反正万能）线段树。

::::success[[参考代码](https://atcoder.jp/contests/abc476/submissions/79419042)]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
constexpr int N=2e5+10;
int n,m;
int p[N];
int rev[N];
struct node{
	int l,r;
	int minn,maxn;
	int tag=0;
}tr[N<<2];
inline void merge(int id){
	tr[id].minn=min(tr[id<<1].minn,tr[id<<1|1].minn);
	tr[id].maxn=max(tr[id<<1].maxn,tr[id<<1|1].maxn);
}
inline void update(int id){
	tr[id<<1].minn+=tr[id].tag;
	tr[id<<1].maxn+=tr[id].tag;
	tr[id<<1].tag+=tr[id].tag;
	tr[id<<1|1].minn+=tr[id].tag;
	tr[id<<1|1].maxn+=tr[id].tag;
	tr[id<<1|1].tag+=tr[id].tag;
	tr[id].tag=0;
}
void modify(int id,int l,int r,int v){
	if(l<=tr[id].l && tr[id].r<=r){
		tr[id].minn+=v;
		tr[id].maxn+=v;
		tr[id].tag+=v;
		return;
	}
	int mid=(tr[id].l+tr[id].r)>>1;
	update(id);
	if(l<=mid)modify(id<<1,l,r,v);
	if(r>mid)modify(id<<1|1,l,r,v);
	merge(id);
}
node query(int id,int l,int r){
	if(l<=tr[id].l && tr[id].r<=r)return tr[id];
	node res={l,r,N,0,0};
	int mid=(tr[id].l+tr[id].r)>>1;
	update(id);
	if(l<=mid){
		node k=query(id<<1,l,r);
		res.minn=min(res.minn,k.minn);
		res.maxn=max(res.maxn,k.maxn);
	}
	if(r>mid){
		node k=query(id<<1|1,l,r);
		res.minn=min(res.minn,k.minn);
		res.maxn=max(res.maxn,k.maxn);
	}
	return res;
}
void build(int id,int l,int r){
	if(l==r){
		tr[id]={l,r,p[l],p[r],0};
		return;
	}
	tr[id]={l,r,N,0,0};
	int mid=(tr[id].l+tr[id].r)>>1;
	build(id<<1,l,mid);
	build(id<<1|1,mid+1,r);
	merge(id);
}
signed main(){
	cin.tie(0)->sync_with_stdio(false);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>p[i];
		rev[p[i]]=i;
	}
	build(1,1,n);
	while(m--){
		int l,r;
		cin>>l>>r;
		node res=query(1,l,r);
		int lp=rev[res.minn],rp=rev[res.maxn];
		int d=query(1,lp,lp).minn-query(1,rp,rp).minn;
		modify(1,lp,lp,-d);
		modify(1,rp,rp,d);
		swap(rev[res.minn],rev[res.maxn]);
	}
	for(int i=1;i<=n;i++){
		cout<<query(1,i,i).minn<<' ';
	}
	return 0;
}
```
::::

---

### 题解 6：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：AC_borten_qwq（UID 1750607）
- 发布时间：2026-09-22 13:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9abltw1e

## 思路

我们发现每次需要交换区间的最大值和最小值，但是暴力求最大最小值的位置肯定不可以，我们考虑如何快速求。

我们可以用个分块，存储一下每 $\sqrt n$ 个位置的最小值，最大值，以及它们的位置。最后可能不足 $\sqrt n$ 个，但也要记录。

这样，我们每一个 $l$ 到 $r$ 的区间，都可以把完全覆盖的块用已有的记录快速求出。未完全覆盖的左右两个端点暴力求即可。两部分复杂度都是 $O(\sqrt n)$，找到最小最大值后交换即可。

修改完之后，我们把最小值对应的块和最大值对应的块里的最小值，最大值，以及它们的位置都重新算一遍就可以了。

## 代码

```cpp
//code by AC_borten_qwq(1750607)
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,a[200005],l,r,lef[1005],rig[1005],ks,kc,b[1005][4],c[4];
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	cin>>a[i];
	kc=sqrtl(n),ks=(n-1)/kc+1;
	for(int i=1;i<=ks;i++){
		lef[i]=(i-1)*kc+1;
		rig[i]=min(n,i*kc);
		b[i][0]=1e18,b[i][1]=-1e18;
		for(int j=lef[i];j<=rig[i];j++){
			if(b[i][0]>a[j])b[i][0]=a[j],b[i][2]=j;
			if(b[i][1]<a[j])b[i][1]=a[j],b[i][3]=j;
		}
	}
	while(m--){
		cin>>l>>r;
		int jl=(l-1)/kc+1,jl2=(r-1)/kc+1;
		c[0]=1e18,c[1]=-1e18;
		if(jl==jl2){
			for(int i=l;i<=r;i++){
				if(c[0]>a[i])c[0]=a[i],c[2]=i;
				if(c[1]<a[i])c[1]=a[i],c[3]=i;
			}
			swap(a[c[2]],a[c[3]]);
			b[jl][0]=1e18,b[jl][1]=-1e18;
			for(int j=lef[jl];j<=rig[jl];j++){
				if(b[jl][0]>a[j])b[jl][0]=a[j],b[jl][2]=j;
				if(b[jl][1]<a[j])b[jl][1]=a[j],b[jl][3]=j;
			}
		}
		else{
			for(int i=l;i<=rig[jl];i++){
				if(c[0]>a[i])c[0]=a[i],c[2]=i;
				if(c[1]<a[i])c[1]=a[i],c[3]=i;
			}
			for(int i=jl+1;i<jl2;i++){
				if(c[0]>b[i][0])c[0]=b[i][0],c[2]=b[i][2];
				if(c[1]<b[i][1])c[1]=b[i][1],c[3]=b[i][3];
			}
			for(int i=lef[jl2];i<=r;i++){
				if(c[0]>a[i])c[0]=a[i],c[2]=i;
				if(c[1]<a[i])c[1]=a[i],c[3]=i;
			}
			swap(a[c[2]],a[c[3]]);
			int jl3=(c[2]-1)/kc+1,jl4=(c[3]-1)/kc+1;
			b[jl3][0]=1e18,b[jl3][1]=-1e18;
			b[jl4][0]=1e18,b[jl4][1]=-1e18;
			for(int j=lef[jl3];j<=rig[jl3];j++){
				if(b[jl3][0]>a[j])b[jl3][0]=a[j],b[jl3][2]=j;
				if(b[jl3][1]<a[j])b[jl3][1]=a[j],b[jl3][3]=j;
			}
			for(int j=lef[jl4];j<=rig[jl4];j++){
				if(b[jl4][0]>a[j])b[jl4][0]=a[j],b[jl4][2]=j;
				if(b[jl4][1]<a[j])b[jl4][1]=a[j],b[jl4][3]=j;
			}
		}
	}
	for(int i=1;i<=n;i++)
	cout<<a[i]<<' ';
}
```

[AC 记录](https://atcoder.jp/contests/abc476/submissions/79405571)

---

### 题解 7：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：Cookie_King（UID 1065171）
- 发布时间：2026-09-19 21:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4h6ctuie

介绍暴力分块做法。
## Problem
给你一个长度为 $N$ 的数列，该数列为 $1$ 到 $N$ 的一个排列，要求进行 $M$ 次操作，每次将 $l$ 到 $r$ 区间内的最大值和最小值交换位置。输出 $M$ 次操作之后的序列。$N,M \le 2 \times 10^5$。
## Solution
题目保证数列是一个 $1$ 到 $N$ 的排列，但这个性质貌似并没有什么用（至少我在赛时没看出来）。但是看到 $N \le 2 \times 10^5$，这简直就是为分块准备的呀！分块管你什么 $O(NM)$，全都给你优化成 $O(M \sqrt N)$。

那么很容易就能写出代码了，可以说是分块板子题。先预处理出每个块的最大值最小值在原数组位置，修改时每次找 $l$ 到 $r$ 区间的最大值最小值，交换之后再把两边的块暴力重新找最大值最小值位置。640ms 通过。其他细节见代码。
## Code
代码里的 `mxx` 表示最大值对应原数组下标，`mnx` 表示最小值对应原数组下标。

[AC 记录](https://atcoder.jp/contests/abc476/submissions/79376704)

```cpp line-numbers
#include<iostream>
#include<cstdio>
#include<cmath>
using namespace std;
const int N=200002,M=450;
int n,m,a[N],l,r,id[N];
struct blk{
	int l,r,mxx,mnx;
}b[M];
int main(){
	scanf("%d%d",&n,&m);
	int siz=sqrt(n);
	for(int i=1;i<=n;++i){
		scanf("%d",&a[i]);
		id[i]=(i-1)/siz+1;
	}
	for(int i=1;i<=id[n];++i){
		b[i].l=(i-1)*siz+1;
		b[i].r=min(i*siz,n);
		b[i].mnx=b[i].l,b[i].mxx=b[i].l;
		for(int j=b[i].l;j<=b[i].r;++j){
			if(a[j]>a[b[i].mxx])
				b[i].mxx=j;
			if(a[j]<a[b[i].mnx])
				b[i].mnx=j;
		}
	}
	while(m--){
		scanf("%d%d",&l,&r);
		if(id[l]==id[r]){
			int mxx=l,mnx=l;
			for(int i=l;i<=r;++i){
				if(a[i]>a[mxx])
					mxx=i;
				if(a[i]<a[mnx])
					mnx=i;
			}
			swap(a[mnx],a[mxx]);
			for(int i=b[id[l]].l;i<=b[id[l]].r;++i){//重新找该块的最大值最小值位置
				if(a[i]>a[b[id[l]].mxx])
					b[id[l]].mxx=i;
				if(a[i]<a[b[id[l]].mnx])
					b[id[l]].mnx=i;
			}
		}
		else{
			int mxx=l,mnx=l;
			for(int i=l;i<=b[id[l]].r;++i){
				if(a[i]>a[mxx])
					mxx=i;
				if(a[i]<a[mnx])
					mnx=i;
			}
			for(int i=id[l]+1;i<id[r];++i){
				if(a[b[i].mxx]>a[mxx])
					mxx=b[i].mxx;
				if(a[b[i].mnx]<a[mnx])
					mnx=b[i].mnx;
			}
			for(int i=b[id[r]].l;i<=r;++i){
				if(a[i]>a[mxx])
					mxx=i;
				if(a[i]<a[mnx])
					mnx=i;
			}
			swap(a[mnx],a[mxx]);
			for(int i=b[id[mnx]].l;i<=b[id[mnx]].r;++i){//重新找该块的最大值最小值位置
				if(a[i]>a[b[id[mnx]].mxx])
					b[id[mnx]].mxx=i;
				if(a[i]<a[b[id[mnx]].mnx])
					b[id[mnx]].mnx=i;
			}
			for(int i=b[id[mxx]].l;i<=b[id[mxx]].r;++i){
				if(a[i]>a[b[id[mxx]].mxx])
					b[id[mxx]].mxx=i;
				if(a[i]<a[b[id[mxx]].mnx])
					b[id[mxx]].mnx=i;
			}
		}
	}
	for(int i=1;i<=n;++i)
		printf("%d ",a[i]);
	return 0;
}
```

---

### 题解 8：ABC476E 线段树

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-09-21 11:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l49t1ghu

## 背景

从未见过这么板的题。

其他背景可以看[这里](https://www.luogu.com.cn/article/vn6pal58)。

本题解适合想要保留部分独立思考的选手。

## 正文

::::info[观察]
题目给定一个序列 $p$，每次给出一个区间，要求交换该区间内最大值与最小值所在的位置。

显然是一道线段树板子题。
::::

::::info[实现]
正常题解里这本来不用多说，但如果这里也不说，这篇题解就太水了。

线段树上直接维护最大值和最小值所在的位置。

注意，因为 $p$ 是一个排列，所以不会出现相等的值。

每次取出两个位置后，把最大值位置的值改为最小值，把最小值位置的值改为最大值即可。

具体见代码，板题。
::::

::::success[AC Code]
```cpp
#include<iostream>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
#define ls (p<<1)
#define rs (p<<1)|1
using namespace std;
struct node{
	int l;
	int r;
	int maxx;
	int minn;
}tr[800005];
int ip[200005];
void push_up(int p){
	if(ip[tr[ls].maxx]>ip[tr[rs].maxx]){
		tr[p].maxx=tr[ls].maxx;
	}else{
		tr[p].maxx=tr[rs].maxx;
	}
	if(ip[tr[ls].minn]<ip[tr[rs].minn]){
		tr[p].minn=tr[ls].minn;
	}else{
		tr[p].minn=tr[rs].minn;
	}
	return;
}
void build(int l,int r,int p=1){
	tr[p].l=l;
	tr[p].r=r;
	if(l==r){
		tr[p].maxx=l;
		tr[p].minn=l;
		return;
	}
	int mid=l+r>>1;
	build(l,mid,ls);
	build(mid+1,r,rs);
	push_up(p);
}
void update(int x,int y,int p=1){
	if(tr[p].l==tr[p].r){
		ip[x]+=y;
        return;
	}
	if(x<=tr[ls].r){
		update(x,y,ls);
	}else{
		update(x,y,rs);
	}
	push_up(p);
	return;
}
int qi(int l,int r,int p=1){
	if(l<=tr[p].l&&tr[p].r<=r){
		return tr[p].minn;
	}
	int q1=-1,q2=-1;
	if(l<=tr[ls].r){
		q1=qi(l,r,ls);
	}
	if(tr[rs].l<=r){
		q2=qi(l,r,rs);
	}
	if(q1==-1)
		return q2;
	if(q2==-1)
		return q1;
	if(ip[q1]<ip[q2])
		return q1;
	else 
        return q2;
}
int qa(int l,int r,int p=1){
	if(l<=tr[p].l&&tr[p].r<=r){
		return tr[p].maxx;
	}
	int q1=-1,q2=-1;
	if(l<=tr[ls].r){
		q1=qa(l,r,ls);
	}
	if(tr[rs].l<=r){
		q2=qa(l,r,rs);
	}
	if(q1==-1)
		return q2;
	if(q2==-1)
		return q1;
	if(ip[q1]>ip[q2])
		return q1;
	else 
        return q2;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
	F(i,1,n){
		cin>>ip[i];
	}
	build(1,n);
	while(m--){
		int l,r;
		cin>>l>>r;
		int minn=qi(l,r);
		int maxx=qa(l,r);
		int mizh=ip[minn];
		int mazh=ip[maxx];
		update(minn,mazh-mizh);
		update(maxx,mizh-mazh);
	}
	F(i,1,n){
		cout<<ip[i]<<' ';
	}
	return 0;
}
```
[评测记录](https://atcoder.jp/contests/abc476/submissions/79407923)。
::::

## 附记

预期难度：下位绿。

本题解使用算法：线段树。

AI：本题解经过 DeepSleep 语言润色。

---

### 题解 9：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：_硕学鸿儒_（UID 1373513）
- 发布时间：2026-09-19 21:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/306ncmde

## 思路

可以使用线段树维护区间最大、最小值和单点（或区间）修改，每次操作用线段树找 $[l, r]$ 区间里的最大值和最小值，用提前排序好的数组（同时存储值和原数组中的下标）查找最大值和最小值对应的原数组下标，用线段树修改原数组最大值位置的值为最小值，原数组最小值位置的值为最大值，最后更新提前排序好的数组的下标。

## *Code*

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long

const int maxn = 8e5 + 5;

int mx[maxn], a[maxn], tg[maxn], L[maxn], R[maxn], mn[maxn];
int n, m;

void update(int p)
{
    mx[p] = max(mx[p * 2], mx[p * 2 + 1]) + tg[p];
    mn[p] = min(mn[p * 2], mn[p * 2 + 1]) + tg[p];
}

void build(int p, int ll, int rr)
{
    L[p] = ll;
    R[p] = rr;
    if(ll == rr)
    {
        mx[p] = a[ll];
        mn[p] = a[ll];
        return ;
    }
    int mid = (ll + rr) >> 1;
    build(p * 2, ll, mid);
    build(p * 2 + 1, mid + 1, rr);
    update(p);
}

void modify(int p, int l, int r,  int v, int L, int R)
{
    if(l <= L && R <= r)
    {
        tg[p] += v;
        mx[p] += v;
        mn[p] += v;
        return ;
    }
    if(l > R || r < L) return ;
    int mid = (L + R) >> 1;
    modify(p * 2, l, r, v, L, mid);
    modify(p * 2 + 1, l, r, v, mid + 1, R);
    update(p);
}

int query(int p, int l, int r, int L, int R, int tag)
{
    if(l <= L && R <= r) return mx[p] + tag;
    if(l > R || r < L) return LLONG_MIN;
    tag += tg[p];
    int mid = (L + R) >> 1, ans = LLONG_MIN;
    ans = max(query(p * 2, l, r, L, mid, tag), ans);
    ans = max(query(p * 2 + 1, l, r, mid + 1, R, tag), ans);
    return ans;
}

int query2(int p, int l, int r, int L, int R, int tag)
{
    if(l <= L && R <= r) return mn[p] + tag;
    if(l > R || r < L) return LLONG_MAX;
    tag += tg[p];
    int mid = (L + R) >> 1, ans = LLONG_MAX;
    ans = min(query2(p * 2, l, r, L, mid, tag), ans);
    ans = min(query2(p * 2 + 1, l, r, mid + 1, R, tag), ans);
    return ans;
}

pair<int, int> tmp[maxn];

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    cin >> n >> m;
    for(int i = 1; i <= n; i++)
        cin >> a[i], tmp[i].first = a[i], tmp[i].second = i;
    sort(tmp + 1, tmp + n + 1);
    build(1, 1, n);
    while(m--)
    {
        int l, r;
        cin >> l >> r;
        int minv = query2(1, l, r, 1, n, 0), maxv = query(1, l, r, 1, n, 0);
        int pmin = lower_bound(tmp + 1, tmp + n + 1, make_pair(minv, l)) - tmp;
        int pmax = lower_bound(tmp + 1, tmp + n + 1, make_pair(maxv, l)) - tmp;
        int posmin = tmp[pmin].second, posmax = tmp[pmax].second;
        modify(1, posmin, posmin, maxv - minv, 1, n);
        modify(1, posmax, posmax, minv - maxv, 1, n);
        swap(tmp[pmin].second, tmp[pmax].second);
    }
    for(int i = 1; i <= n; i++)
        cout << query(1, i, i, 1, n, 0) << ' ';
    return 0;
}
```

---

### 题解 10：ABC476E ！？板板？！2

- 作者：hlw7902（UID 970712）
- 发布时间：2026-09-23 09:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8btd73t2

会[线段树](https://oi-wiki.org/ds/seg/)就会做。

注意到题目给的是排列，而排列的位置和值是**一一对应**的。所以区间交换操作可以变成：

- 求出区间的最大值和最小值。
- 把这两个值的位置交换（静态数组和线段树都交换）。

两个操作分别对应区间查询最值和单点修改，很明显用线段树。复杂度 $\Omicron(N\log N)$。

:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=2e5+10;
int n,m,a[N],po[N],mn[N<<2],q,mx[N<<2];
void pushup(int x){
	mn[x]=min(mn[x<<1],mn[x<<1|1]);
	mx[x]=max(mx[x<<1],mx[x<<1|1]);
}
void build(int l,int r,int x){
	if(l==r){
		mn[x]=mx[x]=a[l];
		return;
	}
	int mid=(l+r)>>1;
	build(l,mid,x<<1);build(mid+1,r,x<<1|1);
	pushup(x);
}
void modify(int l,int r,int x,int pos,int val){
	if(l==r){
		mn[x]=mx[x]=val;
		return;
	}
	int mid=(l+r)>>1;
	if(pos<=mid)modify(l,mid,x<<1,pos,val);
	else modify(mid+1,r,x<<1|1,pos,val);
	pushup(x);
}
int find(int l,int r,int x,int L,int R,bool ismn){
	if(l>=L&&r<=R){
		if(ismn)return mn[x];
		else return mx[x];
	}
	int mid=(l+r)>>1,res;
	if(ismn){
		res=1e9;
		if(mid>=L)res=min(res,find(l,mid,x<<1,L,R,ismn));
		if(mid<R)res=min(res,find(mid+1,r,x<<1|1,L,R,ismn));
	}
	else{
		res=-1e9;
		if(mid>=L)res=max(res,find(l,mid,x<<1,L,R,ismn));
		if(mid<R)res=max(res,find(mid+1,r,x<<1|1,L,R,ismn));
	}
	return res;
}
void finale(int l,int r,int x){
	if(l==r){
		cout<<mn[x]<<" ";
		return;
	}
	int mid=(l+r)>>1;
	finale(l,mid,x<<1);finale(mid+1,r,x<<1|1);
}
signed main(){
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		po[a[i]]=i;
	}
	build(1,n,1);
	while(q--){
		int l,r;cin>>l>>r;
		int minn=find(1,n,1,l,r,1),maxx=find(1,n,1,l,r,0);
		modify(1,n,1,po[maxx],minn);
		modify(1,n,1,po[minn],maxx);
		swap(po[maxx],po[minn]);
	}
	finale(1,n,1);
	return 0;
}


```
:::

---

### 题解 11：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-09-22 22:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8nvtgm5v

### 题目大意

有一个排列。每次给出一个区间，交换区间内最小值和最大值的位置。操作结束后，从左到右输出每一个数。

### 题目解法

看到带更新的最大值最小值，考虑线段树。

由于还要换位，不妨在线段树上再存最大值最小值所在位置。

那么交换位置的操作就变为：查询该区间内最大值、最小值及它们所在位置。然后将最大值所在位置的数赋值为最小值，将最小值所在位置的数赋值为最大值。

于是就做完了。时间复杂度 $\mathcal{O}((N+M)\log N)$。

### 代码实现

```cpp
#include <bits/stdc++.h>
#define int long long 
#define N 200005
using namespace std;
#define mid ((l+r)>>1)
#define ls(x) ((x)<<1)
#define rs(x) ((x)<<1|1)
const int inf=9e18;
int n,m;
int a[N];
struct sgt{int mx,mn,pmx,pmn;} s[N<<2];
sgt push_up(sgt l,sgt r){
	sgt ans;
	if (l.mx>r.mx) ans.pmx=l.pmx,ans.mx=l.mx;
	else ans.pmx=r.pmx,ans.mx=r.mx;
	if (l.mn<r.mn) ans.pmn=l.pmn,ans.mn=l.mn;
	else ans.pmn=r.pmn,ans.mn=r.mn;
	return ans;
}
void build(int x,int l,int r){
	if (l==r){
		s[x].mx=s[x].mn=a[l];
		s[x].pmx=s[x].pmn=l;
		return ;
	}
	build(ls(x),l,mid);
	build(rs(x),mid+1,r);
	s[x]=push_up(s[ls(x)],s[rs(x)]);
}
void update(int x,int l,int r,int L,int R,int k){
	if (R<l || r<L) return ;
	if (L<=l && r<=R){
		s[x].mx=s[x].mn=k;
		s[x].pmx=s[x].pmn=l;
		return ;
	}
	update(ls(x),l,mid,L,R,k);
	update(rs(x),mid+1,r,L,R,k);
	s[x]=push_up(s[ls(x)],s[rs(x)]);
}
sgt query(int x,int l,int r,int L,int R){
	if (R<l || r<L) return sgt{0,inf,0,0};
	if (L<=l && r<=R) return s[x];
	return push_up(query(ls(x),l,mid,L,R),query(rs(x),mid+1,r,L,R));
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	
	cin>>n>>m;
	for (int i=1;i<=n;i++) cin>>a[i];
	build(1,1,n);
	for (int i=1;i<=m;i++){
		int x,y;
		cin>>x>>y;
		sgt ans=query(1,1,n,x,y);
		update(1,1,n,ans.pmn,ans.pmn,ans.mx);
		update(1,1,n,ans.pmx,ans.pmx,ans.mn);
	}
	for (int i=1;i<=n;i++) cout<<query(1,1,n,i,i).mx<<" ";
	return 0;
}
```

---

### 题解 12：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：NO_TLE_WA（UID 2012243）
- 发布时间：2026-09-22 21:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gzi3117j

~~E 绝对比 D 简单~~

题目给我们一个长度为 $N$ 的排列 $P$，进行 $M$ 次操作，每次操作给定区间 $[L_i,R_i]$，在这个区间内找到最小值和最大值，并交换它们所在的位置。

输出 $M$ 次操作后的序列 $P$。

我们可以使用线段树维护每个区间的最大值、最小值、最大值的位置、最小值的位置。

每次操作返回区间 $[L,R]$ 的最大值、最小值、最大值的位置、最小值的位置，并交换这两个位置的值。

时间复杂度：
- 建树 $O(N)$。
- 每次操作 $2$ 个查询与 $2$ 个更改，每次 $O(\log N)$。
- 输出 $O(N\log N)$。

总时间复杂度 $O((N+M)\log N)$。

:::success[AC 代码]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define double long double
const int N=2e5+5;
int a[N];
struct bbb{
	int x,y;//每次查询返回两个数
};
struct ddd{
	struct Tree{
		int mn,mx,mn_pos,mx_pos;
	}t[N*4];
	inline void up(int u){
		if(t[u*2].mn<=t[u*2+1].mn){
			t[u].mn=t[u*2].mn;
			t[u].mn_pos=t[u*2].mn_pos;
		}
		else{
			t[u].mn=t[u*2+1].mn;
			t[u].mn_pos=t[u*2+1].mn_pos;
		}
		if(t[u*2].mx>=t[u*2+1].mx){
			t[u].mx=t[u*2].mx;
			t[u].mx_pos=t[u*2].mx_pos;
		}
		else{
			t[u].mx=t[u*2+1].mx;
			t[u].mx_pos=t[u*2+1].mx_pos;
		}
	}
	inline void build(int u,int l,int r){
		if(l==r){
			t[u].mn=t[u].mx=a[l];
			t[u].mn_pos=t[u].mx_pos=l;
			return;
		}
		int mid=(l+r)/2;
		build(u*2,l,mid);
		build(u*2+1,mid+1,r);
		up(u);
	}//建树 
	inline bbb find_mn(int u,int l,int r,int x,int y){
		if(l>=x&&r<=y){
			return {t[u].mn,t[u].mn_pos};
		}
		int mid=(l+r)/2;
		int mn=LLONG_MAX;
		int pos=0;
		if(mid>=x){
			bbb f=find_mn(u*2,l,mid,x,y);
			if(mn>=f.x){
				mn=f.x;
				pos=f.y;
			}
		}
		if(mid<y){
			bbb f=find_mn(u*2+1,mid+1,r,x,y);
			if(mn>=f.x){
				mn=f.x;
				pos=f.y;
			}
		}
		return {mn,pos};
	}//寻找最小值和最小值的位置 
	inline bbb find_mx(int u,int l,int r,int x,int y){
		if(l>=x&&r<=y){
			return {t[u].mx,t[u].mx_pos};
		}
		int mid=(l+r)/2;
		int mx=LLONG_MIN;
		int pos=0;
		if(mid>=x){
			bbb f=find_mx(u*2,l,mid,x,y);
			if(mx<=f.x){
				mx=f.x;
				pos=f.y;
			}
		}
		if(mid<y){
			bbb f=find_mx(u*2+1,mid+1,r,x,y);
			if(mx<=f.x){
				mx=f.x;
				pos=f.y;
			}
		}
		return {mx,pos};
	}//寻找最大值和最大值的位置 
	inline void change(int u,int l,int r,int x,int k){
		if(l==r){
			t[u].mn=k;
			t[u].mx=k;
			return;
		}
		int mid=(l+r)/2;
		if(mid>=x)change(u*2,l,mid,x,k);
		else change(u*2+1,mid+1,r,x,k);
		up(u);
	}//更改 
}tree;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int n,_;
	cin>>n>>_;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	tree.build(1,1,n);
	while(_--){
		int l,r;
		cin>>l>>r;
		bbb mn=tree.find_mn(1,1,n,l,r);
		//mn.x就是最小值，mn.y就是最小值的位置 
		bbb mx=tree.find_mx(1,1,n,l,r);
		//mx.x就是最大值，mx.y就是最大值的位置 
		tree.change(1,1,n,mn.y,mx.x);
		tree.change(1,1,n,mx.y,mn.x);//交换这两个位置的值
	}
	for(int i=1;i<=n;i++){
		bbb x=tree.find_mn(1,1,n,i,i);
		cout<<x.x<<" ";//输出这个序列 
	}
    return 0;
}

```
:::

---

### 题解 13：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-09-22 20:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hkcvlq4

？！板子子板！？

管他什么排列不排列，管他这个操作什么性质。

求出 $\min,\max$ 位置并支持单点修改就行了。

线段树吧。

一个减少代码长度的好方法：`pair <int, int>` 或 `array <int, 2>` 维护最小值和最小值位置。最大值同理。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 2e5 + 10;
struct node{
    int l, r;
    array <int, 2> mi, ma;
}t[maxn * 4];
int p[maxn];
#define ls id << 1
#define rs id << 1 | 1
void up(int id){
    t[id].mi = min(t[ls].mi, t[rs].mi);
    t[id].ma = max(t[ls].ma, t[rs].ma);
}
void build(int id, int l, int r){
    t[id] = {l, r, {INT_MAX, 0}, {INT_MIN, 0}};
    if(l == r) return t[id].mi = t[id].ma = {p[l], l}, void() ;
    int mid = (l + r) >> 1;
    build(ls, l, mid);
    build(rs, mid + 1, r);
    up(id);
}
void update(int id, int x, int v){
    if(t[id].l > x || x > t[id].r) return ;
    if(t[id].l == t[id].r){
        t[id].mi = t[id].ma = {v, t[id].l};
        return ;
    }
    update(ls, x, v);
    update(rs, x, v);
    up(id);
}
pair <array <int, 2>, array <int, 2>> query(int id, int l, int r){
    if(t[id].l > r || l > t[id].r) return {{INT_MAX, 0}, {INT_MIN, 0}};
    if(l <= t[id].l && t[id].r <= r) return {t[id].mi, t[id].ma};
    auto [mil, mal] = query(ls, l, r);
    auto [mir, mar] = query(rs, l, r);
    return {min(mil, mir), max(mal, mar)};
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    int n, m;
    cin >> n >> m;
    for(int i = 1; i <= n; i++) cin >> p[i];
    build(1, 1, n);
    while(m--){
        int l, r;
        cin >> l >> r;
        auto [mi, ma] = query(1, l, r);
        int x = mi[1], y = ma[1];
        int u = p[x], v = p[y];
        p[x] = v, p[y] = u;
        update(1, x, v);
        update(1, y, u);
    }
    for(int i = 1; i <= n; i++) cout << p[i] << ' ';
    return 0;
}

```

---

### 题解 14：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：_xguagua_Firefly_（UID 905636）
- 发布时间：2026-09-22 19:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qnumk73g

### 分析

~~叽里咕噜说什么呢，跟我分块说去吧。~~

$n,m$ 都只有 $2 \times 10 ^ 5$ 的范围，可以考虑一个 $\Omicron(n \sqrt{n})$ 的算法。

可以考虑分块，每块维护最大值与其位置，最小值与其位置。每次操作就找出 $[l,r]$ 内的最大值与其位置，最小值与其位置，整块拿记录的信息更新，散块暴力找。

找出位置后交换 $P$ 中对应的值，然后暴力更新两个交换点所在的块的信息。

最后能做到一个 $\Omicron(m \sqrt{n})$ 的复杂度。

### 代码

没有大力卡常，但跑的还是比较快的。

```cpp
#include <bits/extc++.h>
#define int unsigned int
#define ll unsigned long long
using namespace std;

constexpr int MAXN = 2e5 + 5,MAXQ = 450;
constexpr ll inf = 0x3f3f3f3f;
int n,m,p[MAXN],bel[MAXN],len,num,L[MAXQ],R[MAXQ];
ll mxp[MAXQ],mip[MAXQ];
inline ll Pair(int x,int y)
{return ((ll)x << 32) | y;}
inline int getFirst(ll x)
{return x >> 32;}
inline int getSecond(ll x)
{return x & 0xffffffff;}
inline void update(int x)
{
    mxp[x] = 0,mip[x] = inf << 32;
    for(int i = L[x];i <= R[x];i++)
        mxp[x] = max(mxp[x],Pair(p[i],i)),mip[x] = min(mip[x],Pair(p[i],i));
}
inline void perform(int l,int r)
{
    int bl = bel[l],br = bel[r];
    ll mx = 0,mi = inf << 32;
    if(bl == br)
    {
        for(int i = l;i <= r;i++)
            mx = max(mx,Pair(p[i],i)),mi = min(mi,Pair(p[i],i));
        swap(p[getSecond(mx)],p[getSecond(mi)]);
        return update(bl);
    }
    for(int i = l;i <= R[bl];i++)
        mx = max(mx,Pair(p[i],i)),mi = min(mi,Pair(p[i],i));
    for(int i = L[br];i <= r;i++)
        mx = max(mx,Pair(p[i],i)),mi = min(mi,Pair(p[i],i));
    for(int i = bl + 1;i <= br - 1;i++)
        mx = max(mx,mxp[i]),mi = min(mi,mip[i]);
    swap(p[getSecond(mx)],p[getSecond(mi)]);
    update(bel[getSecond(mx)]),update(bel[getSecond(mi)]);
}
signed main()
{
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin >> n >> m;
    len = sqrt(n),num = (n - 1) / len + 1;
    for(int i = 1;i <= n;i++)
        cin >> p[i];
    for(int i = 1;i <= num;i++)
    {
        mip[i] = inf << 32,L[i] = (i - 1) * len + 1,R[i] = min(i * len,n);
        for(int j = L[i];j <= R[i];j++)
            bel[j] = i,mxp[i] = max(mxp[i],Pair(p[j],j)),mip[i] = min(mip[i],Pair(p[j],j));
    }
    for(int i = 1,l,r;i <= m;i++)
    {
        cin >> l >> r;
        perform(l,r);
    }
    for(int i = 1;i <= n;i++)
        cout << p[i] << ' ';
}
```

---

### 题解 15：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：Sum_Fpy（UID 1436148）
- 发布时间：2026-09-22 18:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ybe9zhig

给你一个排列，每次将区间内的最大值和最小值的位置互换，求最终的数组。

由于这是排列，所以最大值只有一个，同样最小值只有一个，直接拿线段树去维护区间最大值，区间最小值，以及它们所处的下标即可。每次用找到的下标去更新即可，都是常规操作。

[线段树模板](https://www.luogu.com.cn/problem/P3372)

[提交记录](https://atcoder.jp/contests/abc476/submissions/79374432)

---

### 题解 16：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：_Wild_pointer_（UID 1073741）
- 发布时间：2026-09-19 22:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wtwrujzi

感觉这题线段树板，难度远小于 D。  

直接建立一棵线段树，维护区间最大值位置，最小值位置。  
注意到每个单点区间的最大值位置和最小值位置永远是自己，所以更新操作比较特殊，需要递归到修改的点，然后一路往上 `pushup`。  
接下来就没啥难点了，为了写代码方便最好自定义一个 `min/max`（代码中的 `miv/mav`）来判断两个位置里面哪个对应的值更小。
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005;
int n,m;
int p[N];
int v[N<<2],w[N<<2];
inline int ls(int u){return u<<1;}
inline int rs(int u){return u<<1|1;}
inline int miv(int a,int b){return p[a]<p[b]?a:b;}
inline int mav(int a,int b){return p[a]>p[b]?a:b;}
void pushup(int u){
	v[u]=miv(v[ls(u)],v[rs(u)]);
	w[u]=mav(w[ls(u)],w[rs(u)]);
}
void build(int u,int l,int r){
	if(l==r){
		v[u]=w[u]=l;
		return;
	}
	int mid=(l+r)>>1;
	build(ls(u),l,mid);
	build(rs(u),mid+1,r);
	pushup(u);
}
void update(int u,int l,int r,int p){
	if(l==r){
		return;
	}
	int mid=(l+r)>>1;
	if(p<=mid)update(ls(u),l,mid,p);
	else update(rs(u),mid+1,r,p);
	pushup(u);
}
int querv(int u,int l,int r,int L,int R){
	if(L<=l&&r<=R){
		return v[u];
	}
	int mid=(l+r)>>1;
	int res=n+1;
	if(L<=mid)res=miv(res,querv(ls(u),l,mid,L,R));
	if(mid<R)res=miv(res,querv(rs(u),mid+1,r,L,R));
	return res;
}
int querw(int u,int l,int r,int L,int R){
	if(L<=l&&r<=R){
		return w[u];
	}
	int mid=(l+r)>>1;
	int res=0;
	if(L<=mid)res=mav(res,querw(ls(u),l,mid,L,R));
	if(mid<R)res=mav(res,querw(rs(u),mid+1,r,L,R));
	return res;
}
void debug(){
	for(int i=1;i<=n;i++){
		cout<<p[i]<<" ";
	}
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>p[i];
	}
	p[n+1]=n+1;
	build(1,1,n);
	while(m--){
		int l,r;
		cin>>l>>r;
		int mi=querv(1,1,n,l,r),ma=querw(1,1,n,l,r);
		swap(p[mi],p[ma]);
		update(1,1,n,mi);update(1,1,n,ma);
		//debug();cout<<"\n";
	}
	debug();
	return 0;
}
```

---

### 题解 17：abc476_e题解

- 作者：william1118（UID 850808）
- 发布时间：2026-09-22 14:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eqcivipr

## 思路
注意到交换操作相当于两次单点赋值，$P$ 又是个排列，所以元素值和下标一一对应，我们只需要用线段树来维护区间 $[L,R]$ 的最大值，用桶记录元素对应的下标，每次操作更新一下桶即可，时间复杂度 $O(N \log N)$。
## 代码
::::success[Code]
```cpp line-numbers
#include <iostream>
#include <algorithm>
const int N = 2e5 + 10;
int n, m, a[N], b[N];
struct SGT {
    #define ls (p << 1)
    #define rs (p << 1 | 1)
    #define mid ((l + r) >> 1)
    struct Node {
        int l, r, v = 0, minn = 1e9, maxx = -1e9;
    } t[N << 2];
    void up(int p, int l, int r) {
        t[p].minn = std::min(t[ls].minn, t[rs].minn);
        t[p].maxx = std::max(t[ls].maxx, t[rs].maxx);
    }
    void build(int p, int l, int r) {
        if (l == r) {
            t[p].minn = t[p].maxx = t[p].v = a[l];
            return ;
        }
        build(ls, l, mid);
        build(rs, mid + 1, r);
        up(p, l, r);
    }
    void modify(int p, int l, int r, int x, int v) {
        if (l == r) {
            t[p].minn = t[p].maxx = t[p].v = v;
            return ;
        }
        if (x <= mid) modify(ls, l, mid, x, v);
        else modify(rs, mid + 1, r, x, v);
        up(p, l, r);
    }
    int queryMax(int p, int l, int r, int L, int R) {
        if (L <= l && r <= R) 
            return t[p].maxx;
        int res = -1e9;
        if (L <= mid) 
            res = std::max(res, queryMax(ls, l, mid, L, R));
        if (R > mid) 
            res = std::max(res, queryMax(rs, mid + 1, r, L, R));
        return res;
    }
    int queryMin(int p, int l, int r, int L, int R) {
        if (L <= l && r <= R) 
            return t[p].minn;
        int res = 1e9;
        if (L <= mid) 
            res = std::min(res, queryMin(ls, l, mid, L, R));
        if (R > mid) 
            res = std::min(res, queryMin(rs, mid + 1, r, L, R));
        return res;
    }
    int queryVal(int p, int l, int r, int x) {
        if (l == r) 
            return t[p].v;
        if (x <= mid) 
            return queryVal(ls, l, mid, x);
        else 
            return queryVal(rs, mid + 1, r, x);
    }
} T;
int main() {
    std::cin.tie(0)->sync_with_stdio(false);
    std::cin >> n >> m;
    for (int i = 1; i <= n; i++) 
        std::cin >> a[i], b[a[i]] = i;;
    T.build(1, 1, n);
    for (int i = 1, l, r; i <= m; i++) {
        std::cin >> l >> r;
        int maxx = T.queryMax(1, 1, n, l, r);
        int minn = T.queryMin(1, 1, n, l, r);
        int x = b[maxx], y = b[minn];
        T.modify(1, 1, n, x, minn);
        T.modify(1, 1, n, y, maxx);
        b[maxx] = y, b[minn] = x;
    }
    for (int i = 1; i <= n; i++) 
        std::cout << T.queryVal(1, 1, n, i) << " ";
    return 0;
}
::::

---

### 题解 18：题解 AT_abc476_e [ABC476E] Min-Max Swap

- 作者：user_s（UID 2156325）
- 发布时间：2026-09-20 06:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cepaokq1

考虑怎么维护这个交换操作。

先建两棵线段树，分别维护区间 $\min$ 和 $\max$，然后再维护按 [ABC470D 题解](https://www.luogu.com.cn/article/cti00ajr) 所述变换后的排列 $p'$。

那我们在初始化的过程中可以同时建线段树。每一次交换操作呢？**它是让你将区间最大最小值所在的位置交换**。区间最值就是线段树的查询问题，交换呢？我们由于不知道这两个最值的具体位置，所以我们利用 $p'$ 查找这个位置。注意 $p'$ 存的是实质上的下标。然后同时维护两个线段树，单点更新。

最后通过 $p'$ 还原原排列 $p$ 即可。

时间复杂度 $O((n + m) \log n)$。

```cpp
#include <bits/stdc++.h>
#include <atcoder/segtree>
using namespace std;
using namespace atcoder;
int e1() { return 1e9; }
int e2() { return 0; }
int mn(int a, int b) { return a < b ? a : b; }
int mx(int a, int b) { return a > b ? a : b; }
int main() {
  int n, m;
  cin >> n >> m;
  int prd[n + 1];
  segtree<int, mn, e1> s1(n + 1);
  segtree<int, mx, e2> s2(n + 1);
  for (int i = 1; i <= n; i++) {
    int a;
    cin >> a;
    s1.set(i, a);
    s2.set(i, a);
    prd[a] = i;
  }
  for (int i = 0; i < m; i++) {
    //for (int i : prd) cout << i << " "; cout << endl;
    int l, r;
    cin >> l >> r;
    int p1 = s1.prod(l, r + 1), p2 = s2.prod(l, r + 1);
    swap(prd[p1], prd[p2]);
    s1.set(prd[p1], p1);
    s1.set(prd[p2], p2);
    s2.set(prd[p1], p1);
    s2.set(prd[p2], p2);
    
  }
  int a[n + 1];
  for (int i = 1; i <= n; i++) {
    a[prd[i]] = i;
  }
  for (int i : a) if (i) cout << i << " ";
}
```

---

### 题解 19：ABC476 E - Min-Max Swap

- 作者：rxr2018360074（UID 1176168）
- 发布时间：2026-09-20 11:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0qd7q6ep

## ABC476 E - Min-Max Swap 题解

区间查最大最小，单点修改，考虑线段树，没了。

当然，线段树的实现也是有讲究的：首先要交换，所以维护的应当是下标；既然这样，上传时的逻辑也要改一下（当然你也可以像我一样写重载运算符）。

还有最最重要的一点：`change` 不要真的去改对应的值！因为维护的是下标，所以交换完之后只用  `up` 就能正确修改每个区间的值。
```cpp
#include<bits/stdc++.h>
#define ls(p) p<<1
#define rs(p) p<<1|1
using namespace std;
int p[200005],n,q;
struct node{
	int mi,mx;
	node operator +(const node &ano)const{
		node ans;
		if(p[mi]<p[ano.mi])ans.mi=mi;
		else ans.mi=ano.mi;
		if(p[mx]>p[ano.mx])ans.mx=mx;
		else ans.mx=ano.mx;
		return ans;
	}
};
node tr[1000005];
void up(int root){
	tr[root]=tr[ls(root)]+tr[rs(root)];
} 
void build(int root,int l,int r){
	if(l==r){tr[root].mi=tr[root].mx=l;return;}
	int mid=(l+r)>>1;
	build(ls(root),l,mid);
	build(rs(root),mid+1,r);
	up(root);
}
void change(int root,int l,int r,int x){
	if(l==r)return;//注意！！！！！！
	int mid=(l+r)>>1;
	if(x<=mid)change(ls(root),l,mid,x);
	else change(rs(root),mid+1,r,x);
	up(root);
}
node query(int root,int l,int r,int x,int y){
	if(x<=l && r<=y)return tr[root];
	int mid=(l+r)>>1;
	node ans={0,n+1};
	if(x<=mid)ans=ans+query(ls(root),l,mid,x,y);
	if(y>mid)ans=ans+query(rs(root),mid+1,r,x,y);
	return ans;
}
int main(){
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>p[i];
	}
	p[0]=1e9,p[n+1]=-1e9;
	build(1,1,n);
	while(q--){
		int l,r;
		cin>>l>>r;
		node ans=query(1,1,n,l,r);
		int a=ans.mi,b=ans.mx;
		swap(p[a],p[b]);
		change(1,1,n,a);
		change(1,1,n,b);
	}
	for(int i=1;i<=n;i++){
		cout<<p[i]<<" ";
	}
	return 0;
}
``````

---

### 题解 20：题解：AT_abc476_e [ABC476E] Min-Max Swap

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-22 06:55
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/rdn0wxzz

线段树模板题。线段树支持单点修改、区间修改、单点查询、区间查询。对于本题，每次询问区间 $[l, r]$ 的最小值的位置 $x$ 和最大值的位置 $y$，然后交换 $p_x, p_y$，再单点修改 $x$ 处的值为 $p_x$，$y$ 处的值为 $p_y$。

线段树如何求位置呢？以最小值为例，每个节点存储最小值和其位置即可。`push_up` 的时候，比较左右儿子大小并更新。

```cpp
const int N = 200005;
int n, m;
int p[N];
struct segment_tree{
	int minn[N << 2], mini[N << 2], maxn[N << 2], maxi[N << 2];
	#define ls x << 1
	#define rs x << 1 | 1
	inline void push_up(int x){
		if(minn[ls] < minn[rs]) minn[x] = minn[ls], mini[x] = mini[ls];
		else minn[x] = minn[rs], mini[x] = mini[rs];
		if(maxn[ls] > maxn[rs]) maxn[x] = maxn[ls], maxi[x] = maxi[ls];
		else maxn[x] = maxn[rs], maxi[x] = maxi[rs];
	}
	void build(int x, int l, int r){
		if(l == r){
			minn[x] = maxn[x] = p[l];
			mini[x] = maxi[x] = l;
			return ;
		}
		int mid = (l + r) >> 1;
		build(ls, l, mid);
		build(rs, mid + 1, r);
		push_up(x);
	}
	void change(int x, int l, int r, int t, int val){
		if(l == r){
			minn[x] = maxn[x] = val;
			mini[x] = maxi[x] = l;
			return ;
		}
		int mid = (l + r) >> 1;
		if(t <= mid) change(ls, l, mid, t, val);
		else change(rs, mid + 1, r, t, val);
		push_up(x);
	}
	int askmini(int x, int l, int r, int tl, int tr){
		if(tl <= l && r <= tr) return mini[x];
		int mid = (l + r) >> 1;
		if(tr <= mid) return askmini(ls, l, mid, tl, tr);
		if(tl > mid) return askmini(rs, mid + 1, r, tl, tr);
		int minil = askmini(ls, l, mid, tl, tr), minir = askmini(rs, mid + 1, r, tl, tr);
		if(p[minil] < p[minir]) return minil;
		else return minir;
	}
	int askmaxi(int x, int l, int r, int tl, int tr){
		if(tl <= l && r <= tr) return maxi[x];
		int mid = (l + r) >> 1;
		if(tr <= mid) return askmaxi(ls, l, mid, tl, tr);
		if(tl > mid) return askmaxi(rs, mid + 1, r, tl, tr);
		int maxil = askmaxi(ls, l, mid, tl, tr), maxir = askmaxi(rs, mid + 1, r, tl, tr);
		if(p[maxil] > p[maxir]) return maxil;
		else return maxir;
	}
}tree;
signed main(){
	n = read(), m = read();
	for(int i = 1; i <= n; i++) p[i] = read();
	tree.build(1, 1, n);
	for(int i = 1; i <= m; i++){
		int l = read(), r = read();
		int mini = tree.askmini(1, 1, n, l, r);
		int maxi = tree.askmaxi(1, 1, n, l, r);
		swap(p[mini], p[maxi]);
		tree.change(1, 1, n, mini, p[mini]);
		tree.change(1, 1, n, maxi, p[maxi]);
	}
	for(int i = 1; i <= n; i++) print(p[i]), _S_;
	return 0;
}
```

---

### 题解 21：abc476E

- 作者：ygwlan（UID 747917）
- 发布时间：2026-09-21 00:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sb8k2fyy

:::info[前情提要]
你写完了 ABC。   
D 是个 425 分的，你瞪了一眼没啥结果直接看 E。
:::
## 思路
啊读懂题了。   

我们可以直接模拟这个操作。   
即我们需要处理最小值对应坐标，最大值对应坐标，然后还要单点修改。   
诶线段树不就完了吗。  
记录最小值**及其**对应坐标和最大值**及其**对应坐标。   
然后合并好了，然后单点修改也就是正常修改。   
？？这不做完了咋那么简单。

---
啊啊终于写完了线段树真感觉挺长的。
```cpp
#include <bits/stdc++.h>
#define SACRIFICING using
#define THE namespace
#define ROOK std
SACRIFICING THE ROOK;
typedef long long ll;
int n,m,a[200009];
struct node{
	int maxn,minn;
	int ji1,ji2;
}tr[800009];
void puup(int pos){
	if(tr[pos<<1].maxn>tr[pos<<1|1].maxn){
		tr[pos].maxn=tr[pos<<1].maxn;
		tr[pos].ji1=tr[pos<<1].ji1;
	}else{
		tr[pos].maxn=tr[pos<<1|1].maxn;
		tr[pos].ji1=tr[pos<<1|1].ji1;
	}
	if(tr[pos<<1].minn<tr[pos<<1|1].minn){
		tr[pos].minn=tr[pos<<1].minn;
		tr[pos].ji2=tr[pos<<1].ji2;
	}else{
		tr[pos].minn=tr[pos<<1|1].minn;
		tr[pos].ji2=tr[pos<<1|1].ji2;
	}
}
void build(int pos,int l,int r){
	if(l==r){
		tr[pos]={a[l],a[l],l,l};
		return ;
	}
	build(pos<<1,l,(l+r)>>1);
	build(pos<<1|1,(l+r)/2+1,r);
	puup(pos);
}
void cg(int pos,int l,int r,int sl,int x){
	if(l>r||l>sl||r<sl)return ;
	if(l==r&&l==sl){
		tr[pos]={x,x,l,l};
		return ;
	}
	cg(pos<<1,l,(l+r)>>1,sl,x);
	cg(pos<<1|1,(l+r)/2+1,r,sl,x);
	puup(pos);
}
pair<int,int> que1(int pos,int l,int r,int sl,int sr){
	if(l>r||l>sr||r<sl)return {0,0};
	if(l>=sl&&r<=sr){
		return {tr[pos].maxn,tr[pos].ji1};
	}
	pair<int,int>x=que1(pos<<1,l,(l+r)>>1,sl,sr);
	pair<int,int>y=que1(pos<<1|1,(l+r)/2+1,r,sl,sr);
	return {max(x.first,y.first),((x.first>y.first)?x.second:y.second)};
}
pair<int,int> que2(int pos,int l,int r,int sl,int sr){
	if(l>r||l>sr||r<sl)return {2147483600,0};
	if(l>=sl&&r<=sr){
		return {tr[pos].minn,tr[pos].ji2};
	}
	pair<int,int>x=que2(pos<<1,l,(l+r)>>1,sl,sr);
	pair<int,int>y=que2(pos<<1|1,(l+r)/2+1,r,sl,sr);
	return {min(x.first,y.first),((x.first<y.first)?x.second:y.second)};
}
int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i];
	build(1,1,n);
	while(m--){
		int l,r;
		cin>>l>>r;
		pair<int,int>x=que1(1,1,n,l,r);
		pair<int,int>y=que2(1,1,n,l,r);
		swap(a[x.second],a[y.second]);
		cg(1,1,n,x.second,a[x.second]);
		cg(1,1,n,y.second,a[y.second]);
	}
	for(int i=1;i<=n;i++)cout<<a[i]<<' ';
	return 0;
}

```
首先这是第一次我得到了黄 perf。   
纪念一下。
:::info[后记]
题解：
> [C](https://www.luogu.com.cn/article/qe34303p)[D](https://www.luogu.com.cn/article/enjaqqin)[E](https://www.luogu.com.cn/article/sb8k2fyy)[F](https://www.luogu.com.cn/article/re8tqe53)。

![](https://cdn.luogu.com.cn/upload/image_hosting/h3iocb0u.webp)
笑点解析：人生第一次黄 perf，之[前](https://www.luogu.com.cn/article/b6cmhza8)[三](https://www.luogu.com.cn/article/2jz05apu)次接近黄 perf 的遗憾，目前也是没有了。   
哦哦注意到“三”的那个声称蓝 perf 实际 ABCEF 就已经黄 perf 了。  
你问第三次？哦就是上一次因为物理课然后没打成 ABC 然后 vp 黄 perf 并且有概率 2100 然后一步上蓝。

---
绷点解析：注意到第二名和第四名是跟我一个市的，难绷。   
然后不难发现我跟第二名差 2 秒 1 名，跟后面差 39 秒 6 名。   
羁绊这一块。

---
fun facts：当时比赛结束时我发现我离第 314 名就差两名然后求你了踢作弊者给我放到吧然后踢太多了。   
314 是圆周率的近似也是我**合奏**认识的朋友的生日。   
也算是一种[弥补](https://www.luogu.com.cn/article/2jz05apu)。（
:::

---

