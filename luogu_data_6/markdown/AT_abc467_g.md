# AT_abc467_g [ABC467G] Many Sweets Problem

- 难度：省选/NOI−（difficulty=6）
- 标签：莫队, 线段树, 二分, 平衡树, 树状数组, 树套树, 可持久化线段树, 分块
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc467_g

## 题目描述

有一个长度为 $N$ 的正整数序列 $A=(A_1,A_2,\dots,A_N)$。请你处理以下操作 $Q$ 次。

- `c x l r k` ：将 $A_c$ 的值更新为 $x$。然后，解决如下子问题并输出答案。

> 有 $r-l+1$ 颗糖果。第 $i$ 颗糖果的美味度为 $A_{l+i-1}$。  
> 你决定吃若干糖果，直到所吃的糖果美味度总和达到 $k$ 或以上为止。  
> 如果你可以任意选择吃哪些糖果，最少需要吃多少颗糖果才能让美味度总和达到 $k$？请输出答案。  
> 如果无论如何选择都不能让糖果美味度总和达到 $k$，则输出 $-1$。

## 输入格式

输入按以下格式由标准输入给出：

> $N$ $Q$ $A_1$ $A_2$ $\dots$ $A_N$ $\mathrm{query}_1$ $\mathrm{query}_2$ $\vdots$ $\mathrm{query}_Q$

每个查询 $\mathrm{query}_q$ 格式如下：

> $c$ $x$ $l$ $r$ $k$

## 输出格式

输出共 $Q$ 行。你需要输出每个查询的答案，第 $q$ 行对应第 $q$ 次查询的答案。

## 样例

### 样例输入 #1

```text
7 5
8 2 4 1 7 3 6
1 1 4 7 9
5 2 1 3 8
6 4 1 5 9
6 5 3 5 1
7 9 4 6 4
```

### 样例输出 #1

```text
2
-1
4
1
1
```

### 样例输入 #2

```text
15 10
993115119 576136368 21553212 219853538 853822501 687675302 281611653 844033520 423210108 339630584 780395612 207907746 285523486 359061085 14767613
6 13801767 1 3 667406485
7 672229269 5 7 855399219
11 2367096 1 10 4016308479
6 5951398 8 8 413598120
6 196639646 5 11 2483790193
14 105322777 6 7 610670157
7 416730828 2 14 1236755516
9 838827476 5 14 4350335977
1 894919681 3 7 1132967029
6 932707551 6 15 1694677398
```

### 样例输出 #2

```text
1
2
6
1
4
1
2
-1
2
2
```

## 提示

### 样例解释 1

解释第一个查询。  
首先，将 $A_1$ 更新为 $1$。此时 $A=(1,2,4,1,7,3,6)$。现在解决子问题。  
在子问题中，有四颗糖果，美味度依次为 $1,7,3,6$。  
为了让吃过的糖果美味度和最小的数量达到 $k=9$，最优的吃法是吃第 2 和第 4 颗糖果。因此，子问题答案为 $2$。

### 数据范围

- $1 \leq N \leq 10^5$
- $1 \leq Q \leq 10^5$
- $1 \leq A_i \leq 10^9$
- $1 \leq c \leq N$
- $1 \leq x \leq 10^9$
- $1 \leq l \leq r \leq N$
- $1 \leq k \leq 10^{15}$
- 输入中的所有值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：Red_river（UID 930268）
- 发布时间：2026-07-19 07:27
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/4xs5mn9m

### 题目大意
需要你维护单点修改的操作以及求一段区间内至少选多少点才能满足 $k\le \sum\limits_{i} a_i$。

显然你要求出最小的点数的话，一定是贪心选最大的，只要你很喜欢主席树并且了解，打过带修的树状数组套权值线段树的话，你应该能发现可以把这个操作放到权值线段树上面。

这道题实际上就是板子题了，在这里推荐两道很相似的题目：

1. [带修改的区间第 8 大](https://www.luogu.com.cn/problem/P8701)。
2. [带修改的区间第 k 小](https://www.luogu.com.cn/problem/P2617)。

首先普通的主席树是使用数组维护的，这样修改的话肯定会时间超限，于是我们考虑树套树，原本的主席树内部其实就是一堆权值线段树而已，于是我们在权值线段树外面再套上一层树状数组，它就变的可以支持单点修改了，这种题目还是挺多的，推荐先看一下上面两道题。

假设你已经会了带修主席树，应该不能这么说，它应该就叫树套树。之后你考虑维护每颗权值线段树的每个子树内的点的个数以及代表的点的权职和。考虑每次向下的时候，记录 $sum$ 和 $ans$ 分别表示这一段个数以及权职和，如果满足 $x\le ans$ 时，也就是当前你还需要的值小于右儿子的值的话，就向右儿子走，否则向左儿子走，并且加上右儿子的贡献即可，具体可以参考代码理解，注释还是比较全的。

最后就是细节问题，记得离散化一下就行。虽然看起来有点长，可能是我的码风问题吧，其实打久了就无感了。

### CODE
这道板子题还是很好改的，打了这么久也是终于加过一次分了……

赛时还真没想到还能出个板子题让我水一下的。也可以看出有多水和板子了……

![](https://cdn.luogu.com.cn/upload/image_hosting/2lsrt81f.png)

```cpp
#include<bits/stdc++.h>
#define wk(x) write(x)，putchar(' ')
#define wh(x) write(x)，putchar('\n')
#define int long long
#define N 200005
#define L T[p].l
#define R T[p].r
#define MID ((l+r)>>1)

using namespace std;char st;
int n，m，k，jk，ans，sum，num，cnt，tot，p1，p2;
int RT[N]，dis[N]，vis[N]，X[N]，Y[N]，wis[N*10];
map<int，int> kis;

void read(int &x){
	x=0;int ff=1;char ty;ty=getchar();
	while(!(ty>='0'&&ty<='9')){if(ty=='-') ff=-1;ty=getchar();}
	while(ty>='0'&&ty<='9') x=(x<<3)+(x<<1)+ty-'0'，ty=getchar();x*=ff;return;
}

void write(int x){
	if(x==0){putchar('0');return;}if(x<0){x=-x;putchar('-');}
	char asd[201];int ip=0;while(x) asd[++ip]=x%10+'0'，x/=10;
	for(int i=ip;i>=1;i--) putchar(asd[i]);return;
}

struct T{int l，r，ans，sum;}T[N*100];
struct G{
	void insert(int &p，int l，int r，int x，int z){
		if(num==0&&!p) T[++cnt]=T[p]，p=cnt;
		else if(!p) T[wis[num]]=T[p]，p=wis[num]，num--;
		if(l==r) {T[p].ans+=kis[l]*z;T[p].sum+=z;return;}//离散化过了，要记得是取 kis[l] 的值来更新
		if(MID>=x) insert(T[p].l，l，MID，x，z);
		else insert(T[p].r，MID+1，r，x，z);
		T[p].ans=T[L].ans+T[R].ans;
		T[p].sum=T[L].sum+T[R].sum;
		if(T[L].ans==0&&L) wis[++num]=L，L=0;
		if(T[R].ans==0&&R) wis[++num]=R，R=0;
		return;
	}
	
	int qry(int l，int r，int x，int z){
		if(l==r){
			int G=0，GG=0;//记得这个点本身也是有值的
			for(int i=1;i<=p2;i++) G+=T[Y[i]].ans;
			for(int i=1;i<=p1;i++) G-=T[X[i]].ans;
			for(int i=1;i<=p2;i++) GG+=T[Y[i]].sum;
			for(int i=1;i<=p1;i++) GG-=T[X[i]].sum;
      //这里是离散化过后的区间，所以不应该是 l 而是 kis[l]，赛时调了一会
			return x>G?-1:(z+(x+kis[l]-1)/kis[l]);
		}
		int G=0，GG=0;
		for(int i=1;i<=p2;i++) G+=T[T[Y[i]].r].ans;
		for(int i=1;i<=p1;i++) G-=T[T[X[i]].r].ans;
		for(int i=1;i<=p2;i++) GG+=T[T[Y[i]].r].sum;
		for(int i=1;i<=p1;i++) GG-=T[T[X[i]].r].sum;
		if(G>=x){
			for(int i=1;i<=p1;i++) X[i]=T[X[i]].r;
			for(int i=1;i<=p2;i++) Y[i]=T[Y[i]].r;
			return qry(MID+1，r，x，z);
		}
		else{
			for(int i=1;i<=p1;i++) X[i]=T[X[i]].l;
			for(int i=1;i<=p2;i++) Y[i]=T[Y[i]].l;
			return qry(l，MID，x-G，z+GG);//取上贡献
		}
	}
	
	int lowbit(int x){return x&-x;}
	
	void Get(int l，int r){//在树状数组上求出当前查询区间
		p1=p2=0;l--;
		while(r) Y[++p2]=RT[r]，r-=lowbit(r);
		while(l) X[++p1]=RT[l]，l-=lowbit(l);
		return;
	}
	
	void Get1(int r，int G，int x){//更新
		while(r<=n) insert(RT[r]，1，sum，G，x)，r+=lowbit(r);
		return;
	}
}GT;

struct GY{
	int c，x，l，r，z;
}Q[N];

signed main(){
	read(n)，read(m);
	for(int i=1;i<=n;i++) read(dis[i])，vis[++tot]=dis[i];
	for(int i=1，l，r，x;i<=m;i++){
		read(Q[i].c)，read(Q[i].x)，read(Q[i].l)，read(Q[i].r)，read(Q[i].z);
		vis[++tot]=Q[i].x;
	}//离散化其实似乎打的有点繁琐了？
	sort(1+vis，1+vis+tot);
	sum=unique(1+vis，1+vis+tot)-vis-1;
	for(int i=1;i<=n;i++) kis[lower_bound(1+vis，1+vis+sum，dis[i])-vis]=dis[i];
	for(int i=1;i<=m;i++) kis[lower_bound(1+vis，1+vis+sum，Q[i].x)-vis]=Q[i].x;
	for(int i=1;i<=n;i++) GT.Get1(i，lower_bound(1+vis，1+vis+sum，dis[i])-vis，1);
	for(int i=1;i<=m;i++){
		int G=lower_bound(1+vis，1+vis+sum，Q[i].x)-vis;
		GT.Get1(Q[i].c，lower_bound(1+vis，1+vis+sum，dis[Q[i].c])-vis，-1);//修改操作
		dis[Q[i].c]=Q[i].x;GT.Get1(Q[i].c，G，1);GT.Get(Q[i].l，Q[i].r);//查询
		wh(GT.qry(1，sum，Q[i].z，0));
	}
	return 0;
}
```
赛时代码，码风有可能不符个人习惯，仅供参考。

---

### 题解 2：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：TH911（UID 967959）
- 发布时间：2026-07-19 08:36
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/aujw8red

> [神秘链接](https://www.cnblogs.com/TH911/p/-/ABC467)

据说是主席树板子题，然而我并不会。

观察数据范围 $10^5$，可以思考一个根号做法，考虑带修莫队。

但是这样离散化之后还是会有 $M\leq3\times10^5$ 个数，暴力统计答案会 TLE。考虑分块，然后可以做到 $\mathcal O\left(\sqrt M\right)$ 查询。

时间复杂度就带修莫队拼上 $q$ 次查询，$n,q$ 同阶，即 $\mathcal O\left(n^{\frac53}+n^{\frac32}\right)$。

然后几乎就是板子题，赛后写个奇偶化排序就过了，赛时没写奇偶化排序 T 飞了。

```cpp
//#include<bits/stdc++.h>
#include<algorithm>
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
using namespace std;
typedef long long ll;
constexpr const int N=2e5,Q=2e5,V=5e5;
int n,m,sizeQ,sizeOp,init[N+1],a[N+1],real[N+1];
ll value[V+1];
int M,Bv,bc;
int bid[V+1],bl[N+1],br[N+1],cv[V+1],cb[N+1];
ll sv[V+1],sb[N+1];
ll tot;
void build(){
	Bv=sqrt(M)+1;
	bc=(M+Bv-1)/Bv;
	for(int b=1;b<=bc;b++){
		bl[b]=(b-1)*Bv+1;
		br[b]=min(b*Bv,M);
		for(int v=bl[b];v<=br[b];v++)
			bid[v]=b;
	}
}
struct question{
	int l,r;
	ll k;
	int t,id;
}q[Q+1];
struct operation{
	int pos,color,backup;
}op[Q+1];
int ans[Q+1];
int B,size,pos[N+1],edgeL[N+1],edgeR[N+1];
void pre(){
	B=pow(n,2/3.0);
	for(int i=1;edgeR[i-1]+1<=n;i++){
		edgeL[i]=edgeR[i-1]+1;
		edgeR[i]=min(edgeL[i]+B-1,n);
		for(int j=edgeL[i];j<=edgeR[i];j++)
			pos[j]=i;
	}
	sort(q+1,q+sizeQ+1,[](question a,question b){
		if(pos[a.l]!=pos[b.l]){
			return pos[a.l]<pos[b.l]; 
		}else if(pos[a.r]!=pos[b.r]){
			if(pos[a.l]&1){
				return pos[a.r]<pos[b.r];
			}else{
				return pos[a.r]>pos[b.r];
			}
		}else{
			if(pos[a.r]&1){
				return a.t<b.t;
			}else{
				return a.t>b.t;
			}
		}
	});
}
void addLeft(int &l,int &r,int &t){
	l--;
	int v=a[l];
	cv[v]++;
	sv[v]+=value[v];
	tot+=value[v];
	int b=bid[v];
	cb[b]++;
	sb[b]+=value[v];
}
void addRight(int &l,int &r,int &t){
	r++;
	int v=a[r];
	cv[v]++;
	sv[v]+=value[v];
	tot+=value[v];
	int b=bid[v];
	cb[b]++;
	sb[b]+=value[v];
}
void delLeft(int &l,int &r,int &t){
	int v=a[l];
	cv[v]--;
	sv[v]-=value[v];
	tot-=value[v];
	int b=bid[v];
	cb[b]--;
	sb[b]-=value[v];
	l++;
}
void delRight(int &l,int &r,int &t){
	int v=a[r];
	cv[v]--;
	sv[v]-=value[v];
	tot-=value[v];
	int b=bid[v];
	cb[b]--;
	sb[b]-=value[v];
	r--;
}
void moveUp(int &l,int &r,int &t){
	t++;
	int p=op[t].pos;
	if(l<=p&&p<=r){
		int old=a[p];
		cv[old]--;
		sv[old]-=value[old];
		tot-=value[old];
		int b=bid[old];
		cb[b]--;
		sb[b]-=value[old];
	}
	a[p]=op[t].color;
	if(l<=p&&p<=r){
		int nw=a[p];
		cv[nw]++;
		sv[nw]+=value[nw];
		tot+=value[nw];
		int b=bid[nw];
		cb[b]++;
		sb[b]+=value[nw];
	}
}
void moveDown(int &l,int &r,int &t){
	int p=op[t].pos;
	if(l<=p&&p<=r){
		int nw=a[p];
		cv[nw]--;
		sv[nw]-=value[nw];
		tot-=value[nw];
		int b=bid[nw];
		cb[b]--;
		sb[b]-=value[nw];
	}
	a[p]=op[t].backup;
	if(l<=p&&p<=r){
		int old=a[p];
		cv[old]++;
		sv[old]+=value[old];
		tot+=value[old];
		int b=bid[old];
		cb[b]++;
		sb[b]+=value[old];
	}
	t--;
}
int calc(ll k){
	if(tot<k)return -1;
	ll rem=k;
	int ans=0;
	for(int b=bc;b>=1;b--){
		if(rem<=0)break;
		if(sb[b]==0)continue;
		if(sb[b]>=rem){
			for(int v=br[b];v>=bl[b];v--){
				if(rem<=0)break;
				if(cv[v]==0)continue;
				ll s=sv[v];
				if(s>=rem){
					ans+=(rem+value[v]-1)/value[v];
					rem=0;
					break;
				}else{
					rem-=s;
					ans+=cv[v];
				}
			}
			break;
		}else{
			rem-=sb[b];
			ans+=cb[b];
		}
	}
	return ans;
}
void discist(){
	static int tmp[V+1];
	M=0;
	for(int i=1;i<=n;i++){
		tmp[++M]=init[i];
	}
	for(int i=1;i<=sizeOp;i++){
		tmp[++M]=op[i].color;
		tmp[++M]=op[i].backup;
	}
	sort(tmp+1,tmp+M+1);
	M=unique(tmp+1,tmp+M+1)-tmp-1;
	for(int i=1;i<=M;i++){
		value[i]=tmp[i];
	}
	for(int i=1;i<=n;i++){
		a[i]=lower_bound(tmp+1,tmp+M+1,init[i])-tmp;
	}
	for(int i=1;i<=sizeOp;i++){
		op[i].color=lower_bound(tmp+1,tmp+M+1,op[i].color)-tmp;
		op[i].backup=lower_bound(tmp+1,tmp+M+1,op[i].backup)-tmp;
	}
}
main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>init[i];
		real[i]=init[i];
	}
	sizeQ=sizeOp=0;
	for(int i=1;i<=m;i++){
		int c,x,l,r;ll k;
		cin>>c>>x>>l>>r>>k;
		op[++sizeOp]={c,x,real[c]};
		real[c]=x;
		sizeQ++;
		q[sizeQ]={l,r,k,sizeOp,sizeQ};
	}
	discist();
	build();
	pre();
	int l=1,r=0,t=0;
	tot=0;
	for(int i=1;i<=sizeQ;i++){
		while(l>q[i].l){
			addLeft(l,r,t);
		} 
		while(r<q[i].r){
			addRight(l,r,t);
		} 
		while(l<q[i].l){
			delLeft(l,r,t);
		} 
		while(r>q[i].r){
			delRight(l,r,t);
		} 
		while(t<q[i].t){
			moveUp(l,r,t);
		} 
		while(t>q[i].t){
			moveDown(l,r,t);
		} 
		ans[q[i].id]=calc(q[i].k);
	}
	for(int i=1;i<=sizeQ;i++){
		cout<<ans[i]<<'\n';
	}

	cout.flush(); 
	
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 3：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：DrearySun（UID 1279413）
- 发布时间：2026-07-19 10:22
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/u53m8muh

### 题目大意
对一个长度为 $n$ 的序列 $A$ 进行 $q$ 次操作。每次操作将 $a_c$ 的值改为 $x$，然后问在区间 $[l,r]$ 内选若干个数，使其和为 $k$，最少选几个数？若没有这样的方案则输出 `-1`。

### 思路
修改操作的格式十分类似于线段树或树状数组，由于这里只包含单点修改，所以使用树状数组。既然使用树状数组进行修改操作，那么我们就要想办法把查询操作使用树状数组解决。

> 贪心思想没有证明过，赛时交上去是对的，[AC link](https://atcoder.jp/contests/abc467/submissions/77647962)。

这里因为求的最少选的数，所以按照贪心的思想，可以将 $[l,r]$ 这个区间的数从大到小排序，选取，所以问题就可以转化为在 $[l,r]$ 这个区间内找一个最小的 $c$，使前 $c$ 大的数和大于等于 $k$。

这里选用整体二分法，可以少些很多毒瘤的数据结构，仅需树状数组。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define PII pair<int,int>
const int N=1e5+10,M=4e5+10;
int n,q,m,v,A[N],ans[N],bsum[N],bcnt[N];
vector<int> val;
struct Event{
	int type,pos,r,val,id,sum,cnt;
	bool f;
}ev[M],tmp[M];
void upd1(int p,int d){
	for(;p<=n;p+=p&-p)
		bcnt[p]+=d;
}
void upd2(int p,int d){
	for(;p<=n;p+=p&-p)
		bsum[p]+=d;
}
int query1(int p){
	int res=0;
	for(;p>0;p-=p&-p)
		res+=bcnt[p];
	return res;
}
int query2(int p){
	int res=0;
	for(;p>0;p-=p&-p)
		res+=bsum[p];
	return res;
}
void apply(Event &e){
	upd1(e.pos,e.type);
	upd2(e.pos,e.type*e.val);
}
void revert(Event &e){
	upd1(e.pos,-e.type);
	upd2(e.pos,-e.type*e.val);
}
void solve(int lv,int rv,int L,int R);
void init();
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>A[i];
		val.push_back(A[i]);
	}
	m=0;
	for(int i=1;i<=n;i++)
		ev[m++]={1,i,0,A[i],0,0,0,0};
	for(int i=1;i<=q;i++){
		int c,l,r,x,k;
		cin>>c>>x>>l>>r>>k;
		val.push_back(x);
		ev[m++]={-1,c,0,A[c],0,0,0,0};
		ev[m++]={1,c,0,x,0,0,0,0};
		A[c]=x;
		ev[m++]={0,l,r,k,i,0,0,0};
	}
	sort(val.begin(),val.end());
	val.erase(unique(val.begin(),val.end()),val.end());
	v=val.size();
	val.insert(val.begin(),0);
	solve(1,v,0,m-1);
	for(int i=1;i<=q;i++)
		cout<<ans[i]<<'\n';
	return 0;
}
void solve(int lv,int rv,int L,int R){
	if(L>R)
		return ;
	if(lv==rv){
		int v=val[lv];
		vector<int> applied;
		for(int i=L;i<=R;i++){
			if(ev[i].type!=0){
				apply(ev[i]);
				applied.push_back(i);
			}else{
				if(ev[i].val<=0){
					ans[ev[i].id]=ev[i].cnt;
				}else{
					int s=query2(ev[i].r)-query2(ev[i].pos-1);
					int c=query1(ev[i].r)-query1(ev[i].pos-1);
					if(s<ev[i].val){
						ans[ev[i].id]=-1;
					}else{
						int extra=(ev[i].val+v-1)/v;
						ans[ev[i].id]=ev[i].cnt+extra;
					}
				}
			}
		}
		for(int idx:applied)
			revert(ev[idx]);
		return ;
	}
	int mid=(lv+rv)/2;
	int midv=val[mid];
	vector<int> applied;
	for(int i=L;i<=R;i++){
		if(ev[i].type!=0){
			if(ev[i].val>midv){
				apply(ev[i]);
				applied.push_back(i);
				ev[i].f=1;
			}else{
				ev[i].f=0;
			}
		}else{
			int s=query2(ev[i].r)-query2(ev[i].pos-1);
			int c=query1(ev[i].r)-query1(ev[i].pos-1);
			if(s>=ev[i].val){
				ev[i].f=1;
			}else{
				ev[i].sum+=s;
				ev[i].cnt+=c;
				ev[i].val-=s;
				ev[i].f=0;
			}
		}
	}
	for(int idx:applied)
		revert(ev[idx]);
	int p=L;
	for(int i=L;i<=R;i++){
		if(!ev[i].f)
			tmp[p++]=ev[i];
	}
	int mididx=p-1;
	for(int i=L;i<=R;i++){
		if(ev[i].f)
			tmp[p++]=ev[i];
	}
	for(int i=L;i<=R;i++)
		ev[i]=tmp[i];
	solve(mid+1,rv,mididx+1,R);
	solve(lv,mid,L,mididx);
}
void init(){
	return ;
}
```

---

### 题解 4：树套树神力！

- 作者：haoran150（UID 1284081）
- 发布时间：2026-07-19 09:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/oe5lvxg3

upd on 2026/07/19：修复了数学公式没有使用 $\LaTeX$ 的问题。

前言：个人认为本场 AT 题目难度 F>E>G，但是 E、F 题耗太久，G 题考场上 10min 极速写完树套树没时间调了 qwq。

---
~~主包主包~~，题解的做法太吃操作了，有没有简单做法？  
有的兄弟，有的。树套树秒了它！

---
前置知识：[树套树](https://www.luogu.com.cn/problem/P3380)、[主席树（了解思想即可）](https://www.luogu.com.cn/problem/P3834)。

不知道大家是怎么理解树套树的，我的理解就是主席树的动态升级版，因为主席树只支持静态区间可差分问题，但是树套树支持修改，这道题用到这里就够了。

---

回到这道题，如果给你一个静态区间，让你选择最少的元素，使得选择元素的和大于 $k$，这不就是一个橙题贪心吗？直接从大到小选即可。

如果有多次询问，阁下应该如何应对呢？我会主席树！二分需要选几个元素，主席树维护值域 $l$ 到 $r$ 的元素个数个元素总和，检查选出来的元素和有没有大于 $k$。这样就算是静态的一次询问也是 $\log V\log n$ 的，因为最外层有一个二分。

当然二分可以优化掉：由于线段树是二叉树，我们在线段树上二分就可以减少一只 $\log$。具体的，就是在当前节点判断右子树的元素和是否大于 $k$，如果小于等于 $k$，说明整个右子树选完都不够，答案加上右子树元素个数，往左子树搜。否则说明右子树的元素不用全选，所以往右子树搜即可。

现在，你一定已经学会了在静态区间上 $q\log V$ 查询了，我们把询问放在动态区间上。

主席树就不能胜任这个任务了，我们可以搬上树状数组套值域线段树了。思想仍然类似主席树，我们在树状数组把对应位置的根节点取出来，通过差分将这个区间的真实元素情况还原出来，树套树上二分即可实现查询。

修改也类似，就是修改树状数组的对应位置的线段树即可。时间复杂度 $\mathcal O((n+q)\log V\log n)$，我的实现比较粗糙，最慢点也只跑了 1500ms+，完全不用担心时间。但是空间如果不回收是 $\mathcal O((n+q)\log n\log V)$，在全开 `long long` 的情况下会 MLE。可以选择回收节点，空间减少到 $\mathcal O(n\log V\log n)$，`long long` 就可以放心开了。

~~这道题的树套树的代码不长哦~~。

:::success[code]
```cpp
#define int long long
#define lc(x) tr[x].son[0]
#define rc(x) tr[x].son[1]
#define mid ((l+r)>>1)
int n,q,a[N];
int addnode[N],addcnt = 0,delnode[N],delcnt = 0,b[N];
struct Segment_Tree{
	int son[2];
	int cnt,sum;
}tr[N<<6];
int stcnt = 0,pool[N],top = 0;
int Newnode(){
	return top?pool[top--]:++stcnt;
}
void del(int x){
	lc(x) = rc(x) = tr[x].cnt = tr[x].sum = 0;
	pool[++top] = x;
	return ;
}
void add(int &x,int l,int r,int v){
	if(!x) x = Newnode();
	tr[x].sum += v;
	tr[x].cnt += 1; 
	if(l==r) return ;
	if(v<=mid) add(lc(x),l,mid,v);
	else add(rc(x),mid+1,r,v);
	return ;
}
void del(int &x,int l,int r,int v){
	tr[x].sum -= v;
	tr[x].cnt -= 1; 
	if(l==r){
		if(!tr[x].cnt) del(x),x = 0;
		return ;
	}
	if(v<=mid) del(lc(x),l,mid,v);
	else del(rc(x),mid+1,r,v);
	if(!tr[x].cnt) del(x),x = 0;
	return ;
}
void add(int x,int v){
	for(;x<=n;x+=x&-x) add(b[x],1,1e9,v);
	return ;
}
void del(int x,int v){
	for(;x<=n;x+=x&-x) del(b[x],1,1e9,v);
}
int query_t(int l,int r,int k){
	if(l==r) return (k+l-1)/l;
	int cnt = 0,sum = 0;
	for(int i=1;i<=addcnt;++i) if(addnode[i]) sum += tr[rc(addnode[i])].sum,cnt += tr[rc(addnode[i])].cnt;
	for(int i=1;i<=delcnt;++i) if(delnode[i]) sum -= tr[rc(delnode[i])].sum,cnt -= tr[rc(delnode[i])].cnt;
	if(sum>=k){
		for(int i=1;i<=addcnt;++i) if(addnode[i]) addnode[i] = rc(addnode[i]);
		for(int i=1;i<=delcnt;++i) if(delnode[i]) delnode[i] = rc(delnode[i]);
		return query_t(mid+1,r,k);
	}
	for(int i=1;i<=addcnt;++i) if(addnode[i]) addnode[i] = lc(addnode[i]);
	for(int i=1;i<=delcnt;++i) if(delnode[i]) delnode[i] = lc(delnode[i]);
//	if(cnt)printf("choose %d~%d sum:%lld,cnt:%lld,remain:%lld\n",mid+1,r,sum,cnt,k-sum);
	return cnt + query_t(l,mid,k-sum);
}
int query(int l,int r,int k){
	addcnt = 0,delcnt = 0;
	int tot = 0;
	for(int i=r;i;i-=i&-i) if(b[i]) addnode[++addcnt] = b[i],tot += tr[b[i]].sum;
	for(int i=l-1;i;i-=i&-i) if(b[i]) delnode[++delcnt] = b[i],tot -= tr[b[i]].sum;
	if(tot<k) return -1;
	return query_t(1,1e9,k);
}
signed main(){
	read(n,q);
	for(int i=1;i<=n;++i){
		read(a[i]);
		add(i,a[i]);
	}
	while(q--){
		int c,x,l,r,k;
		read(c,x,l,r,k);
		del(c,a[c]);
		a[c] = x;
		add(c,a[c]);
		write(query(l,r,k),'\n');
	}
    return 0;
}
```
:::
如果有我写的有问题的地方，欢迎大犇在评论区指正。

---

### 题解 5：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：Trent900（UID 1145280）
- 发布时间：2026-07-20 13:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/im4bz66y

[树套树做法](https://www.luogu.com.cn/article/o7gpe7dq)太慢了，这里给出一种整体二分的做法。

因为带修，所以最好不要排序。我们尝试对每个询问在线地进行二分：我们二分最大的阈值 $mid$，使得 $[l_i,r_i]$ 中所有不小于 $mid$ 的数之和不小于 $k$。一次二分是 $\mathcal{O}(m \log V)$ 的。

我们都知道二分是一种分治，我们可以将它看成在线段树上遍历一条由根到叶子的路径。如果直接在线进行二分的话，有很多点会被重复遍历。一个点被计算的这好几次，其实可以被合并到一次进行计算的。

具体地，我们将每一个值的出现和消失看作单点 $+x$ 和单点 $-x$，原因见[此处](https://www.luogu.com.cn/discuss/1328601)。于是我们便可以把这些操作和询问放到一起然后跑整体二分。

我们递归地解决这个问题：$solve(l,r,E)$ 负责答案在 $[l,r]$ 内的询问，以及绝对值值域在 $[l,r]$ 中的操作。这些询问和操作都存储在 $E$ 里面。

我们依次遍历这些事件，并使用一个轻量的 BIT 维护目前序列中所有**处于 $(mid,r]$ 中的数的和**：

- 如果我们遇到修改操作，若它的绝对值是在 $(mid,r]$ 中，那么我们在 BIT 上进行对应的操作，把它放到 $E_r$ 里；否则直接放入 $E_l$。

- 遇到查询，我们直接查询该区间和 $S$，$S$ 的意义上面已经说了。如果 $S \ge k_i$，那么说明对于这个询问，答案在 $(mid,r]$ 之间，放入 $E_r$；否则，答案在 $[l,mid]$ 之间。因为我们不会把 $(mid,r]$ 里的操作放入 $E_l$，因此，我们先在 $k_i$ 上把这些操作的贡献减去，即 $k_i \leftarrow k_i - S$，然后把该操作放入 $E_l$。

接着递归 $solve(l,mid,E_l)$，$solve(mid+1,r,E_r)$。

对于最终答案的统计，我们另开一个 BIT 维护目前有多少个 $(mid,r]$ 的数，在遍历的顺便统计就好了。

结束条件就是 $l = r$，无解的处理就是 $l = r = 0$。

我们发现，树套树的两个维度分别对应了权值和区间。**整体二分，不像树套树对第二维（区间）进行维护，而是直接实时计算，把所有调用通过一次计算搞定。所以空间小了，但是失去了在线功能**。因为每个操作在每一层被处理了一次，时间为 $\log n$，因此总复杂度是 $\mathcal{O}(m \log V \log n)$。除此之外，整体二分拥有常数小，实现方便的优势。

```cpp
// Problem: G - Many Sweets Problem
// Contest: AtCoder - AtCoder Beginner Contest 467
// Memory Limit: 1024 MB
// Time Limit: 3000 ms

#include <bits/stdc++.h>
#define int long long
#define Misaka namespace
#define Network std
using Misaka Network;

/*
if(s[i].id == 31) 
if(l == 0 && r == 250000000) 
*/

const int N = 1e5 + 7;
int n, q, a[N], m;
struct Event{
	int opt, id, ans;
	int c, x;
	int l, r, k;
} s[N << 2], t[N << 2];
int to[N << 2];

struct BIT{
	int val[N];
	#define lb(x) (x & (-x))
	stack<tuple<int, int>> q;
	void add(int x, int k){
		for(int i = x; i <= n; i += lb(i)) val[i] += k;
		q.push({x, k});
	}
	int qur(int x){
		int res = 0;
		for(int i = x; i; i -= lb(i)) res += val[i];
		return res;
	}
	int sum(int l, int r){
		return qur(r) - qur(l - 1);
	}
	void init(){
		while(q.size()){
			auto [x, vv] = q.top(); q.pop();
			for(int i = x; i <= n; i += lb(i)) val[i] -= vv;
		}
	}
} bit, cnt;

void solve(int l, int r, int ql, int qr){
	
	if(l == r){
		for(int i = ql; i <= qr; i ++){
			if(l == 0) s[i].ans = -1;
			else s[i].ans += s[i].k / l + (s[i].k % l > 0);
		}
		return;
	}
	
	int mid = (l + r) >> 1;
	
	bit.init();
	cnt.init();
	
	int cl = 0, cr = 0;
	for(int i = ql; i <= qr; i ++){
		if(s[i].opt == 1){
			if(abs(s[i].x) > mid){
				bit.add(s[i].c, s[i].x), cr ++, to[i] = 2;
				cnt.add(s[i].c, s[i].x / abs(s[i].x));
			}
			else cl ++, to[i] = 1;
		}
		else{
			int S = bit.sum(s[i].l, s[i].r);
			if(S >= s[i].k) cr ++, to[i] = 2;
			else cl ++, to[i] = 1, s[i].k -= S, s[i].ans += cnt.sum(s[i].l, s[i].r);
		}
		
	}
	
	int u = ql, v = ql + cl;
	for(int i = ql; i <= qr; i ++){
		if(to[i] == 1) t[u ++] = s[i];
		else t[v ++] = s[i];
	}
	for(int i = ql; i <= qr; i ++) s[i] = t[i];
	
	if(cl) solve(l, mid, ql, ql + cl - 1);
	if(cr) solve(mid + 1, r, ql + cl, qr);
	
}

signed main(){
	ios::sync_with_stdio(0), cin.tie(0);
	
	cin >> n >> q;
	for(int i = 1; i <= n; i ++){
		cin >> a[i]; m ++;
		s[m] = {1, m, 0, i, a[i], 0, 0, 0};
	}
	for(int i = 1; i <= q; i ++){
		int c, x, l, r, k;
		cin >> c >> x >> l >> r >> k;
		m ++; s[m] = {1, m, 0, c, -a[c], 0, 0, 0};
		a[c] = x;
		m ++; s[m] = {1, m, 0, c, a[c], 0, 0, 0};
		m ++; s[m] = {2, m, 0, 0, 0, l, r, k};
	}
	
	solve(0, 1e9, 1, m);
	sort(s + 1, s + m + 1, [](Event a, Event b){
		return a.id < b.id;
	});
	for(int i = 1; i <= m; i ++){
		if(s[i].opt == 2) cout << s[i].ans << "\n";
	}
	
	return 0;
}
```

---

### 题解 6：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：zhoujunchen（UID 991587）
- 发布时间：2026-07-19 21:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/86txsiuo

题意：从区间 $[L,R]$ 选取最少的元素使得和不小于 $k$，带单点修改。

显然贪心优先都选大的。

问题转化为：区间 $[L,R]$ 前 $m$ 大元素之和不小于 $k$ 的最小 $m$。

考虑使用树套树。

外层 BIT 维护位置前缀。

内层权值线段树维护值域上的元素个数以及和。

离散化修改啥的都是板子这里就不写了。

直接写查询。

首先我们要提取区间内对应的线段树的根节点。

```cpp
lenr = lenl = 0;
    for (int i = r; i; i -= i & -i) rlst[lenr++] = root[i];
    for (int i = l - 1; i; i -= i & -i) llst[lenl++] = root[i];
    ll tot = 0;
```

然后要判一个无解，就是整段区间内和都小于 $k$，就返回 $-1$。

然后开始二分加贪心。

优先检查右子树：如果右子树和大于等于 $k$，说明只要在右子树里面选元素，直接进入。  
如果不行那么就要把整个右子树都拿走，然后剩余的进入左子树。

如果到达了叶子节点，那么直接计算，需要 $\lceil \frac{k}{v}\rceil$ 个元素。

不明白的看代码，马蜂比较正常。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int MAXN = 5e5+10, MAXV = 5e5+10, SEGN = 5e7+5;
struct Node {
    int lc, rc, cnt;
    ll sum;
} tree[SEGN];
int tot;
int n, q, M, V;
ll a[MAXN];
ll vl[MAXV];
int root[MAXN];
int ca[MAXN], xa[MAXN], la[MAXN], ra[MAXN];
ll ka[MAXN];
int rlst[35], llst[35], lenr, lenl, tmpr[35], tmpl[35];
int new_node() {
    ++tot;
    tree[tot] = {0, 0, 0, 0};
    return tot;
}
void seg_add(int &rt, int l, int r, int pos, int d, ll val) {
    if (!rt) rt = new_node();
    tree[rt].cnt += d;
    tree[rt].sum += d * val;
    if (l == r) return;
    int mid = l + r >> 1;
    if (pos <= mid)
        seg_add(tree[rt].lc, l, mid, pos, d, val);
    else
        seg_add(tree[rt].rc, mid + 1, r, pos, d, val);
}
void bit_add(int idx, int pos, int d, ll val) {
    for (int i = idx; i <= n; i += i & -i)
        seg_add(root[i], 1, M, pos, d, val);
}

//以上为树套树板子 


int query(int l, int r, ll k) {
    lenr = lenl = 0;
    for (int i = r; i; i -= i & -i) rlst[lenr++] = root[i];
    for (int i = l - 1; i; i -= i & -i) llst[lenl++] = root[i];//提取根编号
    ll tot = 0;
    for (int i = 0; i < lenr; i++) tot += tree[rlst[i]].sum;
    for (int i = 0; i < lenl; i++) tot -= tree[llst[i]].sum;//计算和
    if (tot < k) return -1;
    int ans = 0, vL = 1, vR = M;
    while (vL < vR) {
        int mid = (vL + vR) >> 1;
        ll rsum = 0;
        int rcnt = 0;
        for (int i = 0; i < lenr; i++) {
            int rc = tree[rlst[i]].rc;
            if (rc) rsum += tree[rc].sum, rcnt += tree[rc].cnt; 
        }
        for (int i = 0; i < lenl; i++) {
            int rc = tree[llst[i]].rc;
            if (rc) rsum -= tree[rc].sum, rcnt -= tree[rc].cnt; 
        }
        if (rsum >= k) {//右子树大于等于 k 
            int tR = 0, tL = 0;
            for (int i = 0; i < lenr; i++) {
                int rc = tree[rlst[i]].rc;
                if (rc) tmpr[tR++] = rc;
            }
            for (int i = 0; i < lenl; i++) {
                int rc = tree[llst[i]].rc;
                if (rc) tmpl[tL++] = rc;
            }
            copy(tmpr, tmpr + tR, rlst), lenr = tR;
            copy(tmpl, tmpl + tL, llst), lenl = tL;
            vL = mid + 1;//通过复制线段树根编号进入右子树 
        } else {//需要左子树 
            k -= rsum;//注意要减去右子树 
            ans += rcnt;
            int tR = 0, tL = 0;
            for (int i = 0; i < lenr; i++) {
                int lc = tree[rlst[i]].lc;
                if (lc) tmpr[tR++] = lc;
            }
            for (int i = 0; i < lenl; i++) {
                int lc = tree[llst[i]].lc;
                if (lc) tmpl[tL++] = lc;
            }
            copy(tmpr, tmpr + tR, rlst), lenr = tR;
            copy(tmpl, tmpl + tL, llst), lenl = tL;
            vR = mid;//同右子树
        }
    }
    ll lvl = vl[vL];
    ans += (k + lvl - 1) / lvl;//叶子节点 
    return ans;
}


int main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> q;
    V = 0;
    for (int i = 1; i <= n; i++) cin >> a[i], vl[++V] = a[i];
    for (int i = 1; i <= q; i++) cin >> ca[i] >> xa[i] >> la[i] >> ra[i] >> ka[i], vl[++V] = xa[i];
    
    //离散化&添加节点 
    sort(vl + 1, vl + V + 1);
    M = unique(vl + 1, vl + V + 1) - vl - 1;
    for (int i = 1; i <= n; i++) {
        int pos = lower_bound(vl + 1, vl + M + 1, a[i]) - vl;
        bit_add(i, pos, 1, a[i]);
	}
	
	
    for (int i = 1; i <= q; i++) {
        int c = ca[i], x = xa[i], l = la[i], r = ra[i];
        ll k = ka[i];
        int opos = lower_bound(vl + 1, vl + M + 1, a[c]) - vl;
        bit_add(c, opos, -1, a[c]);//删除原来的 
        a[c] = x;
        int npos = lower_bound(vl + 1, vl + M + 1, x) - vl;//添加 
        bit_add(c, npos, 1, x);
        cout << query(l, r, k) << "\n";//查询 
    }
    return 0;
}
```

---

### 题解 7：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：OIerYang（UID 1007801）
- 发布时间：2026-07-20 15:40
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7uwv9ga3

G 是一个整体二分，由于不是很熟，我在赛后 5 分钟才写完。(就差 5 分钟就冲进前 50 了啊)

我们把操作全部转化为加减和询问的问题之后，我们要在 $a_l,...,a_r$ 中选最小个数使得它加起来总和 $\geq k$。这时我们可以整体二分它选的数中的最小值。

具体怎么实现？对于当前二分的最小值 $mid$，
- 如果这个询问的 $a_l,\ldots,a_r$ 中 $\geq mid$ 的数加起来 $<k$，则这些数都要选上，然后还要降低 $mid$ 二分。
- 如果这个询问的 $a_l,\ldots,a_r$ 中 $\geq mid$ 的数加起来 $\geq k$，则继续调高 $mid$ 二分。

但是主席树是怎么做的我不知道，于是我就用树状数组维护了一下，具体实现我就不说了。

:::success[Code]
```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const int N = 1e5 + 10;
struct SGT {
	ll tr[N], n;
	void add(int k, ll x) {
		while(k <= n) tr[k] += x, k += k & -k;
	}
	ll query(int k) {
		ll ans = 0;
		while(k) ans += tr[k], k -= k & -k;
		return ans;
	}
}T;
// 用于判断总美味度能否超过 k
struct SGT2 {
	ll tr1[N], tr2[N], n;
	void add(int k, int c, ll x) {
		while(k <= n) tr1[k] += c, tr2[k] += x, k += k & -k;
	}
	void query(int k, int &c, ll &v) {
		c = v = 0;
		while(k) c += tr1[k], v += tr2[k], k -= k & -k;
	}
}T2;
// 整体二分中维护 [l, r] 内 >= mid 的所有元素的总个数 C 和总和 S
int n, m, q, ans[N];
ll a[N];
struct Q {int op, id, l, r, cnt; ll val;} qs[N << 2], tmp1[N << 2], tmp2[N << 2];
void solve(int ql, int qr, ll L, ll R) {
	if(ql > qr) return ;
	if(L == R) {
		for(int i = ql; i <= qr; i++) {
			if(qs[i].op == 1) ans[qs[i].id] += (qs[i].val + L - 1) / L;
		}
		return;
	}
	ll mid = L + R >> 1;
	int c1 = 0, c2 = 0;
	for(int i = ql; i <= qr; i++) {
		if(qs[i].op == 0) {
			if(qs[i].val > mid) {
				T2.add(qs[i].id, qs[i].cnt, qs[i].cnt * qs[i].val);
				tmp2[++c2] = qs[i];
			}
			else tmp1[++c1] = qs[i];
		}
		else {
			int cntl, cntr; ll suml, sumr;
			T2.query(qs[i].l - 1, cntl, suml);
			T2.query(qs[i].r, cntr, sumr);
			ll S = sumr - suml; int C = cntr - cntl;
			if(S >= qs[i].val) tmp2[++c2] = qs[i]; // 在 >= mid 的太多了的时候，向上
			else qs[i].val -= S, ans[qs[i].id] += C, tmp1[++c1] = qs[i];// 在 >= mid 的不够的时候，向下
		}
	}
	for(int i = 1; i <= c2; i++) {
		if(tmp2[i].op == 0) T2.add(tmp2[i].id, -tmp2[i].cnt, -tmp2[i].cnt * tmp2[i].val); 
	}// 撤销操作
	for (int i = 1; i <= c1; ++i) qs[ql + i - 1] = tmp1[i];
    for (int i = 1; i <= c2; ++i) qs[ql + c1 + i - 1] = tmp2[i];
    int mid_pos = ql + c1;
    solve(ql, mid_pos - 1, L, mid);
    solve(mid_pos, qr, mid + 1, R);
}
int main() {
	scanf("%d%d", &n, &q);
	ll mmx = 0;
	T.n = T2.n = n;
	for(int i = 1; i <= n; i++)
		scanf("%lld", &a[i]), qs[++m] = {0, i, 0, 0, 1, a[i]}, T.add(i, a[i]), mmx = max(mmx, a[i]);
	for(int i = 1; i <= q; i++) {
		int c, l, r; ll x, k;
		scanf("%d%lld%d%d%lld", &c, &x, &l, &r, &k);
		qs[++m] = {0, c, 0, 0, -1, a[c]};
		qs[++m] = {0, c, 0, 0, 1, x};
		T.add(c, x - a[c]); a[c] = x;
		mmx = max(mmx, x);
		ll S = T.query(r) - T.query(l - 1);
		if(S < k) ans[i] = -1;
		else qs[++m] = {1, i, l, r, 0, k};
	}
	solve(1, m, 1, mmx + 1);
	for(int i = 1; i <= q; i++) printf("%d\n", ans[i]);
	return 0;
}
```
:::

---

### 题解 8：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：Shellchen（UID 935896）
- 发布时间：2026-07-19 21:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nisqrkmf

第一次 $2400$ perf！

题目说人话就是：每次操作进行一次单点修改，然后指定一个区间，找到最小的 $t$ 使得区间前 $t$ 大之和大于等于 $k$。

等会等会这不是树套树板子吗？上树状数组套线段树即可。

具体地，线段树上维护值域区间有多少个数，以及区间内所有数的和。每次查询时线段树上二分：

- 如果右半区间所有数的和大于等于 $k$，递归右半区间即可。
- 否则，令答案加上右半区间数的个数，$k$ 减去右半区间所有数的和，递归左半区间即可。

注意特判 $-1$，因为我懒所以又写了个常规树状数组特判。当然在树套树里整也是可以的。

复杂度 $O(N \log N \log V)$，其中 $V$ 是值域。可能会稍微有点卡空间。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define vct basic_string
const int N=1e5+10,mod=998244353;
const int inf=1e9;
struct tree
{
	signed lc,rc,sum;
	int ss;
}tr[N<<9];
signed tot,rt[N];
int a[N];
int n,q;
struct bit
{
	int c[N];
	void add(int x,int v)
	{
		for(;x<=n;x+=lowbit(x)) c[x]+=v;
	}
	int _sum(int x)
	{
		int s=0;
		for(;x;x-=lowbit(x)) s+=c[x];
		return s;
	}
	int sum(int l,int r)
	{
		return _sum(r)-_sum(l-1);
	}
}bit;
void pushup(int u)
{
	tr[u].sum=tr[tr[u].lc].sum+tr[tr[u].rc].sum;
	tr[u].ss=tr[tr[u].lc].ss+tr[tr[u].rc].ss;
}
void _add(signed& u,int l,int r,int x,int k)
{
	if(!u) u=++tot;
	if(l==r)
	{
		tr[u].sum+=k;
		tr[u].ss+=l*k;
		return;
	}
	int mid=l+r>>1;
	if(x<=mid) _add(tr[u].lc,l,mid,x,k);
	else _add(tr[u].rc,mid+1,r,x,k); 
	pushup(u);
}
void add(int x,int v,int k)
{
	for(;x<=n;x+=lowbit(x)) _add(rt[x],0,inf,v,k);
}
int c0,c1,q0[N],q1[N];
void push(int l,int r)
{
	c0=c1=0;
	l--;
	for(;r;r-=lowbit(r)) q0[++c0]=rt[r];
	for(;l;l-=lowbit(l)) q1[++c1]=rt[l];
}
int _sum()
{
	int s=0;
	for(int i=1;i<=c0;i++) s+=tr[tr[q0[i]].rc].sum;
	for(int i=1;i<=c1;i++) s-=tr[tr[q1[i]].rc].sum;
	return s;
}
int _ss()
{
	int s=0;
	for(int i=1;i<=c0;i++) s+=tr[tr[q0[i]].rc].ss;
	for(int i=1;i<=c1;i++) s-=tr[tr[q1[i]].rc].ss;
	return s;
}
void fl()
{
	for(int i=1;i<=c0;i++) q0[i]=tr[q0[i]].lc;
	for(int i=1;i<=c1;i++) q1[i]=tr[q1[i]].lc;
}
void fr()
{
	for(int i=1;i<=c0;i++) q0[i]=tr[q0[i]].rc;
	for(int i=1;i<=c1;i++) q1[i]=tr[q1[i]].rc;
}
int kth(int l,int r,int k)
{
	if(l==r) return (k+l-1)/l;
	int mid=l+r>>1;
	int s=_sum(),t=_ss();
	if(k<=t)
	{
		fr();
		return kth(mid+1,r,k);
	}
	else
	{
		fl();
		return s+kth(l,mid,k-t);
	}
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i],add(i,a[i],1),bit.add(i,a[i]);
	while(q--)
	{
		int c,x,l,r,k;
		cin>>c>>x>>l>>r>>k;
		bit.add(c,x-a[c]);
		add(c,a[c],-1);
		a[c]=x;
		add(c,x,1);
		if(bit.sum(l,r)<k)
		{
			cout<<-1<<'\n';
			continue;
		}
		push(l,r);
		cout<<kth(0,inf,k)<<'\n';
	}
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：Fractured_Angel（UID 1523218）
- 发布时间：2026-07-19 14:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5lpbhmt0

以下认为 $n,q$ 同阶。

很容易想到这个 $O(n \log ^3 n)$ 的算法：外层二分答案，转化为前 $k$ 大的和是否大于等于 $mid$，可以用树状数组套权值线段树解决，但是这过不了。

我们发现外层的二分可以放到线段树上二分。具体地说，在内层的权值线段树上二分，每次看右子树的和是否大于等于 $k$，满足的话就查询右子树，否则加上右子树答案查询左子树。

这样就优化掉了一个 $\log$，时空复杂度都是 $O(n\log ^2 n)$。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
#define fr for
#define cntinue continue
#define vd void
#define flt float
#define duble double
#define lg long
#define vct vector
#define pq priority_queue
#define cut cout
#define ppp pop
#define ump unordered_map
#define uset unordered_set
#define tp top
#define frt front
#define ppb pop_back
#define iis ios
#define sws sync_with_stdio
using namespace std;
void debug(int u){
	cerr<<u<<"-\n";
}
inline int read(){
	int x=0,f=0;char ch=getchar();
	while(ch<'0'||ch>'9'){
		f|=ch=='-';
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return f?-x:x;
}
constexpr int NN=20000007,N=200007;
int a[N],b[N],val[N],len,n,q;
namespace ds{
	int lc[NN],rc[NN],cnt[NN],sum[NN],tt=0;
	#define lb(x) (x&(-x))
	int rt[N],addrt[N],subrt[N],addlc[N],sublc[N],addrc[N],subrc[N];
	int lenaddrt=0,lensubrt=0,lenaddlc=0,lensublc=0,lenaddrc=0,lensubrc=0;
	vd upd(int&u,int l,int r,int x,int k,int kk){
		if(!u)u=++tt;
		if(l==r){
			cnt[u]+=k;sum[u]+=kk;return;
		}
		#define mid ((l+r)>>1)
		
		if(x<=mid)upd(lc[u],l,mid,x,k,kk);
		else upd(rc[u],mid+1,r,x,k,kk);
		cnt[u]=cnt[lc[u]]+cnt[rc[u]];
		sum[u]=sum[lc[u]]+sum[rc[u]];
	}
	vd add(int u,int x,int k){
		while(u<=n){
			upd(rt[u],1,len,x,k,k*val[x]);u+=lb(u);
		}
	}
	int qry(int l,int r,int k){
		if(l==r)return (k+val[l]-1)/val[l];
		int sumr=0,cntr=0;
lenaddrc=lensubrc=0;		fr(int i=1;i<=lenaddrt;i++){
			if(rc[addrt[i]]){
				sumr+=sum[rc[addrt[i]]];
				cntr+=cnt[rc[addrt[i]]];
				addrc[++lenaddrc]=rc[addrt[i]];
			}
		}
		fr(int i=1;i<=lensubrt;i++){
			if(rc[subrt[i]]){
				sumr-=sum[rc[subrt[i]]];
				cntr-=cnt[rc[subrt[i]]];
				subrc[++lensubrc]=rc[subrt[i]];
			}
		}
		if(sumr>=k){
			fr(int i=1;i<=lenaddrc;i++)addrt[i]=addrc[i];
			fr(int i=1;i<=lensubrc;i++)subrt[i]=subrc[i];
			lenaddrt=lenaddrc;
			lensubrt=lensubrc;
			return qry(mid+1,r,k);
		}
		else{
			lenaddlc=lensublc=0;
			fr(int i=1;i<=lenaddrt;i++){
				if(lc[addrt[i]])addlc[++lenaddlc]=lc[addrt[i]];
			}
			fr(int i=1;i<=lensubrt;i++){
				if(lc[subrt[i]])sublc[++lensublc]=lc[subrt[i]];
			}
			fr(int i=1;i<=lenaddlc;i++)addrt[i]=addlc[i];
			fr(int i=1;i<=lensublc;i++)subrt[i]=sublc[i];
			lenaddrt=lenaddlc;
			lensubrt=lensublc;
			return cntr+qry(l,mid,k-sumr);
		}
	}
	int qrymin(int l,int r,int k){
		lenaddrt=lensubrt=0;
		fr(int i=r;i;i-=lb(i))addrt[++lenaddrt]=rt[i];
		fr(int i=l-1;i;i-=lb(i))subrt[++lensubrt]=rt[i];
		int ssum=0;
		fr(int i=1;i<=lenaddrt;i++)ssum+=sum[addrt[i]];
		fr(int i=1;i<=lensubrt;i++)ssum-=sum[subrt[i]];
		if(ssum<k)return -1;
		else return qry(1,len,k);
	}
} 
struct qs{
	int c,x,l,r,k;
}qz[N];
signed main(){
//	freopen("T.in","r",stdin);
//	freopen("T.out","w",stdout);
	n=read(),q=read();
	fr(int i=1;i<=n;i++){
		a[i]=read();
		val[++len]=a[i];
	}
	fr(int i=1;i<=q;i++){
		qz[i].c=read(),qz[i].x=read(),qz[i].l=read(),qz[i].r=read(),qz[i].k=read();
		val[++len]=qz[i].x;
	}
	sort(val+1,val+1+len);
	len=unique(val+1,val+1+len)-val-1;
	fr(int i=1;i<=n;i++){
		b[i]=a[i];a[i]=lower_bound(val+1,val+1+len,a[i])-val;
		ds::add(i,a[i],1);
	}
	fr(int i=1;i<=q;i++){
		int c=qz[i].c,x=qz[i].x,l=qz[i].l,r=qz[i].r,k=qz[i].k;
		int rk=lower_bound(val+1,val+1+len,x)-val;
		ds::add(c,a[c],-1);
		a[c]=rk;
		ds::add(c,a[c],1);
		printf("%lld\n",ds::qrymin(l,r,k));
	}
	return 0;
}

```

:::

---

### 题解 10：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：wjx_awa（UID 1863611）
- 发布时间：2026-07-19 14:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hirrsdmd

主席树板子题。

我们发现如果想要选得尽可能地小的糖果来换取更多的美味度，只能是选取前 $k$ 大的糖果。

然后如果我们发现蛮选取前 $i$ 大的糖果使得总价值要大于等于 $k$ 是符合单调性的，所以我们考虑二分，将区间 $[l,r]$ 中所有大于等于 $V$ 的值都选上，然后判断一下综合大小就行了。

这个可以用值域动态开点主席树来做出来，两个版本相减就是区间的值域树了，然后单修就是用树套树来做，如果不会自己去搜模版。

然后就做完了，单次查询 $O(\log^2 V)$，单次修改 $O(\log N\log V)$，如果再优化的话就是在查询的时候可以做线段树上二分，具体的模版里也有。

做完了。

:::success[]
```cpp
#include<iostream>
#define ll long long
using namespace std;
const int N = 100005;
const int V = 200005;
const int S = 20000000;
int n,q;
ll a[N],b[N];
ll qx[N],ql[N],qr[N],qc[N];
ll qk[V],v[V],w[V];
int m,rt[N],lc[S],rc[S],cc[S]; ll ss[S];
int tot,la[30],ra[30],pa[30],pb[30];
int ln,rn;

int lb(int x){ return x & -x; }
int gid(ll x){
    int l = 1,r = m;
    while (l <= r){
        int mid = l + r >> 1;
        if (v[mid] == x) return mid;
        if (v[mid] < x) l = mid + 1; else r = mid - 1;
    } return l;
} int update(int rt,int l,int r,int x,int y,ll z){
    if (!rt){ rt = ++tot; lc[rt] = rc[rt] = cc[rt] = ss[rt] = 0;}
    cc[rt] += y; ss[rt] += z;
    if (l == r) return rt;
    int mid = l + r >> 1;
    if (x <= mid) lc[rt] = update(lc[rt],l,mid,x,y,z);
    else rc[rt] = update(rc[rt],mid + 1,r,x,y,z);
    return rt;
}

signed main(){
    cin.tie(0) -> ios::sync_with_stdio(0);
    cin >> n >> q; for (int i = 1;i <= n;++i) cin >> a[i];
    int wn = 0; for (int i = 1;i <= n;++i) w[++wn] = a[i];
    for (int i = 1;i <= q;++i)
        cin >> qc[i] >> qx[i] >> ql[i] >> qr[i] >> qk[i], w[++wn] = qx[i];
    sort(w + 1,w + wn + 1); m = 0;
    for (int i = 1;i <= wn;++i) if (i == 1 || w[i] != w[i - 1])
        v[++m] = w[i];
    for (int i = 1;i <= n;++i) rt[i] = 0; tot = 0;
    for (int i = 1;i <= n;++i){
        int id = gid(a[i]);
        for (int j = i;j <= n;j += j & -j)
            rt[j] = update(rt[j],1,m,id,1,a[i]);
        b[i] = a[i];
    }
    for (int i = 1;i <= q;++i){
        ll c = qc[i],x = qx[i],l = ql[i],r = qr[i],k = qk[i];
        if (b[c] != x){
            int ov = gid(b[c]),nv = gid(x);
            for (int j = c;j <= n;j += j & -j)
                rt[j] = update(rt[j],1,m,ov,-1,-b[c]);
            for (int j = c;j <= n;j += j & -j)
                rt[j] = update(rt[j],1,m,nv,1,x);
            b[c] = x;
        }
        ll ts = 0; for (int j = r;j > 0;j -= j & -j) ts += ss[rt[j]];
        for (int j = l - 1;j > 0;j -= j & -j) ts -= ss[rt[j]];
        if (ts < k){ cout << "-1\n"; continue; }
        ln = 0, rn = 0;
        for (int j = l - 1;j > 0;j -= j & -j) la[++ln] = rt[j];
        for (int j = r;j > 0;j -= j & -j) ra[++rn] = rt[j];
        for (int j = 1;j <= ln;++j) pa[j] = la[j]; for (int j = 1;j <= rn;++j) pb[j] = ra[j];
        int vl = 1,vr = m;
        ll ck = k,ans = 0;
        while (vl != vr){
            int mid = vl + vr >> 1;
            ll sr = 0,cr = 0;
            for (int j = 1;j <= rn;++j) if (pb[j]) if (rc[pb[j]])
                sr += ss[rc[pb[j]]], cr += cc[rc[pb[j]]];
            for (int j = 1;j <= ln;++j) if (pa[j]) if (rc[pa[j]])
                sr -= ss[rc[pa[j]]], cr -= cc[rc[pa[j]]];
            if (sr >= ck){
                for (int j = 1;j <= rn;++j) pb[j] = pb[j] ? rc[pb[j]] : 0;
                for (int j = 1;j <= ln;++j) pa[j] = pa[j] ? rc[pa[j]] : 0;
                vl = mid + 1;
            } else{
                ans += cr; ck -= sr;
                for (int j = 1;j <= rn;++j) pb[j] = pb[j] ? lc[pb[j]] : 0;
                for (int j = 1;j <= ln;++j) pa[j] = pa[j] ? lc[pa[j]] : 0;
                vr = mid;
            }
        }
        ans += (ck + v[vl] - 1) / v[vl];
        cout << ans << '\n';
    }
 return 0;
}
```
:::

---

### 题解 11：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：Trent900（UID 1145280）
- 发布时间：2026-07-19 11:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o7gpe7dq

考虑，如果这个查询是静态的，那么我们可以在线段树上套 vector，存储每个节点代表的区间里面的所有数，然后二分最小值。

但是这题带修，于是我们可以树套树，具体地，在外层的权值线段树上套内层的树，内层维护表达在某一个范围的数在哪些位置出现，以及它们贡献的区间和，查询直接在外层的线段树上二分糖的最小值即可，可以顺便统计吃了多少糖。

修改和查询均是 $\mathcal{O}(\log ^ 2 n)$ 的。

---

### 题解 12：题解：AT_abc467_g [ABC467G] Many Sweets Problem

- 作者：lw393（UID 1033990）
- 发布时间：2026-07-20 11:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l2y4udju

考虑一个归并树上问题。但是带修。

所以我们用在线的，用一个线段树代替归并树上的 `vector`。这就是树套树了。选一个喜欢的，我就用树状数组套线段树。

然后考虑修改，就是正常操作。重点在查询。

考虑线段树每个节点子树内的所有数的和以及所有数出现次数的和，利用这两个信息不难写出树上二分。

做到 $O(n\log^2n)$。

---

