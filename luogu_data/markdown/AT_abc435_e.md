# AT_abc435_e [ABC435E] Cover query

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 并查集, 颜色段均摊（珂朵莉树 ODT）, 离散化
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc435_e

## 题目描述

有 $N$ 个格子从左到右排成一排。  
第 $i$ 个从左起的格子（$1 \leq i \leq N$）被称为格子 $i$。  
初始时，所有格子都是白色的。

依次处理 $Q$ 个操作。  
第 $i$ 个操作（$1 \leq i \leq Q$）如下：

> 给定两个整数 $(L_i, R_i)$，满足 $1 \leq L_i \leq R_i \leq N$。  
> 将第 $L_i, L_i+1, \ldots, R_i$ 个格子全部涂成黑色。  
> 此时，原本为白色的格子被涂成黑色，已经是黑色的格子保持不变。  
> 操作结束后，求 $N$ 个格子中仍为白色的格子的数量。

## 输入格式

输入通过标准输入提供，格式如下：

> $N$ $Q$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_Q$ $R_Q$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行（$1 \leq i \leq Q$）输出操作 $i$ 执行后仍为白色的格子的数量。

## 样例

### 样例输入 #1

```text
10 5
3 5
8 9
5 8
2 9
6 6
```

### 样例输出 #1

```text
7
5
3
2
2
```

### 样例输入 #2

```text
1000000000 1
1 500000000
```

### 样例输出 #2

```text
500000000
```

## 提示

### 样例解释 1

初始时，$10$ 个格子从左到右排成一排。

- 第一次操作将第 $3,4,5$ 个格子涂黑，操作后白色格子有第 $1,2,6,7,8,9,10$ 个，共 $7$ 个。
- 第二次操作将第 $8,9$ 个格子涂黑，操作后白色格子有第 $1,2,6,7,10$ 个，共 $5$ 个。
- 第三次操作将第 $5,6,7,8$ 个格子涂黑，操作后白色格子有第 $1,2,10$ 个，共 $3$ 个。
- 第四次操作将第 $2,3,\ldots,9$ 个格子涂黑，操作后白色的格子有第 $1,10$ 个，共 $2$ 个。
- 第五次操作将第 $6$ 个格子涂黑，操作后白色格子为第 $1,10$ 个，依然是 $2$ 个。

因此，输出依次为 $7, 5, 3, 2, 2$，一行一个。

### 数据范围

- $1 \leq N \leq 10^9$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq L_i \leq R_i \leq N$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_abc435_e [ABC435E] Cover query

- 作者：TH911（UID 967959）
- 发布时间：2025-12-07 09:43
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/7v1c2dg5

> [题目传送门](https://www.luogu.com.cn/problem/AT_abc435_e)
>
> [广告](https://www.cnblogs.com/TH911/p/-/ABC435#e)

# 题意分析

考虑区间推平操作（染黑），想到线段树维护。

那么线段树就可以简单地维护区间推平，之后查询白色的个数也是简单的。每个节点都维护当前区间内白色的个数即可，$[l,r]$ 对应初始值为 $r-l+1$。

推平就维护一个懒标记，表示是否推平即可。

但是 $1\leq n\leq10^9$，需要动态开点。空间限制 $\text{1GB}$，随便跑；否则也可以离散化之后做到 $\mathcal O(q\log q)$。

时间复杂度：$\mathcal O(q\log n)$。

# AC 代码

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
constexpr const int N=1e9,Q=2e5;
struct segTree{
	int size;
	struct node{
		int l,r,value;
		int lChild,rChild;
		bool tag;
		
		int size(){
			return r-l+1;
		}
	}t[Q*100];
	
	int create(node x){
		t[++size]=x;
		return size;
	}
	void build(int l,int r){
		create({l,r,r-l+1});
	}
	void up(int p){
		t[p].value=t[t[p].lChild].value+t[t[p].rChild].value;
	}
	void down(int p){
		int mid=t[p].l+t[p].r>>1;
		if(!t[p].lChild){
			t[p].lChild=create({t[p].l,mid,mid-t[p].l+1});
		}
		if(!t[p].rChild){
			t[p].rChild=create({mid+1,t[p].r,t[p].r-mid});
		}
		if(t[p].tag){
			t[t[p].lChild].value=0;
			t[t[p].lChild].tag=true;
			t[t[p].rChild].value=0;
			t[t[p].rChild].tag=true;
			t[p].tag=false;
		}
	}
	void update(int p,int l,int r){
		if(l<=t[p].l&&t[p].r<=r){
			t[p].value=0;
			t[p].tag=true;
			return;
		}
		down(p);
		if(l<=t[t[p].lChild].r){
			update(t[p].lChild,l,r);
		}
		if(t[t[p].rChild].l<=r){
			update(t[p].rChild,l,r);
		}
		up(p);
	}
	int query(int p,int l,int r){
		if(l<=t[p].l&&t[p].r<=r){
			return t[p].value;
		}
		down(p);
		int ans=0;
		if(l<=t[t[p].lChild].r){
			ans+=query(t[p].lChild,l,r);
		}
		if(t[t[p].rChild].l<=r){
			ans+=query(t[p].rChild,l,r);
		}
		return ans;
	}
}t; 
int main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	int n,q;
	cin>>n>>q;
	t.build(1,n);
	while(q--){
		int l,r;
		cin>>l>>r;
		t.update(1,l,r);
		cout<<t.query(1,1,n)<<'\n';
	}
	
	cout.flush();
	 
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 2：题解：AT_abc435_e [ABC435E] Cover query

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-12-07 10:15
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/c09sb2km

看到小 M 写了个一句话题解：

> 离散化之后做[白雪皑皑](https://www.luogu.com.cn/problem/P2391)。

应当补充对解法进一步的说明，解法应在代码外使用正常文字书写，而不应只体现在代码中。

诶好巧我也写的并查集做法，遂来补充。

---

值域这么大，考虑先离散化。

删除的点不需要遍历，我们用并查集指向后面第一个没被删除的点，然后操作的时候利用并查集跳过即可。

所以暴力扫可以是线性的。

离散化完是 $O(M)$。

实现上有些细节，每一个离散化后的点删除后所造成的贡献实际上是一段区间，这个要预处理。

然后就基本上做完了。

这不比大数据结构好写多了？

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define int long long
using namespace std;
struct fish{
    int l,r;
}Q[200005];
int fa[1000005];
int find(int x){
    return(x==fa[x]?x:fa[x]=find(fa[x]));
}
void solve(){
    int n,q;
    cin>>n>>q;
    int ans=n;
    map<int,int>mp;
    map<int,int>pm;
    for(int i=1;i<=q;i++)
    cin>>Q[i].l>>Q[i].r,Q[i].r++,mp[Q[i].l]=mp[Q[i].r]=1;
    vector<int>ve;
    map<int,int>nxt;
    for(auto i:mp){
        ve.push_back(i.first);
        mp[i.first]=ve.size();
        pm[ve.size()]=i.first;
        if(ve.size()!=1)
        nxt[ve[ve.size()-2]]=i.first;
    }
    for(int i=1;i<=ve.size();i++)
    fa[i]=i;
    for(int p=1;p<=q;p++){
        for(int i=find(mp[Q[p].l]);i<mp[Q[p].r];fa[find(i)]=find(i+1),i=find(i)){
            ans-=nxt[pm[i]]-pm[i];
        }
        cout<<ans<<'\n';
    }
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 缇亚忒瞬间想起某人的脸。某个吶喊著无法容许妖精为了其他人牺牲，结果却牺牲了自己的笨蛋。
// 那个人为了守护自己喜爱的事物，牺牲了自己讨厌的事物──特别是最讨厌的自己。他吐著血，吶喊著愤怒的言论与充满爱的谎言。

// 现在的缇亚忒能够理解他的想法。

// 但她至今仍无法肯定那个人，也决定要一直否定下去。她要无视个人喜好，持续拯救所有人。如果不这么做，她就只能一直对那个最讨厌的对象抱持著懊悔。
```

---

### 题解 3：题解：AT_abc435_e [ABC435E] Cover query

- 作者：SunsetVoice（UID 659460）
- 发布时间：2025-12-07 09:50
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/6mdb6ary

省流：离散化之后做[白雪皑皑](https://www.luogu.com.cn/problem/P2391)，另外开一个数组维护左端点。

:::info[Hint1]{}
观察例题白雪皑皑与本题的相似之处。
:::

:::success[Ans1]
同样是区间染色，只不过对于本题值域太大，并且需要动态维护。考虑根据左右端点离散化掉。

白雪皑皑做法很多，具体可以直接移步，这里介绍一个并查集做法：记 $l_i$ 为第 $i$ 个数左边第一个可以染色的数字，每次染色能染满足 $l_i=i$，染完色用并查集并到上一个。
:::
:::info[Code1]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl "\n"
#define lb(x) (x&-x)
using namespace std;
int n,q,p[500001] = {0},pn = 0,g[500001] = {0};
struct query{
	int l,r,pos;
}a[500001];
map<int,int>mp;
int f[1000001] = {0};
int find(int x){
	if(f[x]==x)return x;
	return f[x] = find(f[x]);
}
signed main(){
	cin>>n>>q;
	for(int i = 1;i<=q;i++){
		cin>>a[i].l>>a[i].r;
		a[i].pos = i;
		p[++pn] = a[i].l;
		p[++pn] = a[i].r;
	}
	sort(p+1,p+1+pn);
	pn = unique(p+1,p+1+pn)-p-1;
	for(int i = 1;i<=pn;i++){
		mp[p[i]] = i;
	}
	int ans = 0;
	for(int i = 1;i<=pn+1;i++){
		f[i] = i;
	}
	p[0] = 1;
	int cnt = 0;
	for(int i = 1;i<=q;i++){
		int j = mp[a[i].r];
		int dl = mp[a[i].l];
		while(j>dl){
			if(find(j)==j){
				ans+=p[j]-p[j-1];
				f[j] = find(j-1);
			}
			j = find(j);
		}
	}
}

```

:::
:::info[Hint2]{}
根据以上提示写出做法过不了样例，出错的是左端点的数字，这个改动是每次一个的，怎么维护？
:::

:::success[Ans2]
另开一个数组记录当前离散化区间代表的数字有没有被染色过即可。
:::

[代码。](https://atcoder.jp/contests/abc435/submissions/71508517)

---

### 题解 4：题解：AT_abc435_e [ABC435E] Cover query

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2025-12-07 12:20
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rd29xgge

这题好像做法很多。

[双倍经验](https://www.luogu.com.cn/problem/P1840)

看到只有区间推平和全局查询操作，考虑 ODT。

用一个 `set` 维护每个颜色段，修改时直接把区间内所有颜色段删除并将答案减去区间内的白颜色段总长度，然后将一个范围为 $[l,r]$ 的黑颜色段插入 `set`。然后每次修改完输出全局答案就行了。

这样先查询再对这个区间进行推平的时间复杂度是均摊 $O(Q \log Q)$，因为每次操作都会将区间内所有区间全部删除，并最多增加两个区间，这样遍历的区间数量与删除的区间数量同阶，而每次操作增加的区间数量是常数。大概就是这样的。

```cpp
#include<bits/stdc++.h>
//#define int long long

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
constexpr int N=200007;
struct node{
	int l,r;
	mutable int val;
	node(const int&il,const int&ir,const int&iv):l(il),r(ir),val(iv){}
	bool operator<(const node&rhs)const{
		return l<rhs.l;
	}
};
int n,m;int ans;
set<node>odt;
auto split(int x){
	auto it=odt.lower_bound(node(x,0,0));
	if(it!=odt.end()&&it->l==x)	return it;
	it--;
	int l=it->l,r=it->r,val=it->val;
	odt.erase(it);
	odt.insert(node(l,x-1,val));
	return odt.insert(node(x,r,val)).first;
}
void assign(int l,int r,int k){
	auto itr=split(r+1),itl=split(l);
	auto itll=itl;
	for(;itll!=itr;itll++){
		if(itll->val==0){
			ans-=(itll->r-itll->l+1);
		}
	}
	odt.erase(itl,itr);
	odt.insert(node(l,r,k));
	
}

signed main(){
	n=read(),m=read();
	ans=n;
	odt.insert(node(1,n,0));
	while(m--){
		int l=read(),r=read();
		assign(l,r,1);
		printf("%d\n",ans);
	}
	return 0;
}

```

---

### 题解 5：题解：AT_abc435_e [ABC435E] Cover query

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-12-07 11:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/gxs429ng

模板线段树。

如果 $1 \le N \le 2 \times 10^5$，是不是就是标准线段树了？

考虑到 $N$ 很大，然而 $Q$ 不是特别大，所以有很多位置是没用的。考虑离散化后用线段树维护每个区间黑点（白点）数量。时间复杂度为 $O(Q \log Q)$，与 $N$ 无关。

其实可以动态开点，时间复杂度 $O(Q \log N)$，应该会好写一点。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
#define lc p<<1
#define rc p<<1|1
using namespace std;
const int N=4e5+5;
int n,q;
int l[N],r[N];
set<int> s;
vector<int> v;
int cnt;//区间数量
int len[N<<1];//每个区间长度
int sum_len[N<<1];
map<int,int> dyl;
map<int,int> dyr;
struct node{
	int l,r;
	int sum;
	bool add;
}tr[N<<3];
void pushup(int p){
	tr[p].sum=tr[lc].sum+tr[rc].sum;
}
void pushdown(int p){
	if(tr[p].add){
		tr[lc].sum=sum_len[tr[lc].r]-sum_len[tr[lc].l-1];
		tr[lc].add=1;
		tr[rc].sum=sum_len[tr[rc].r]-sum_len[tr[rc].l-1];
		tr[rc].add=1;
	}
	return;
}
void build(int p,int l,int r){
	tr[p].l=l;
	tr[p].r=r;
	tr[p].sum=0;
	tr[p].add=0;
	if(l==r) return;
	int m=l+r>>1;
	build(lc,l,m);
	build(rc,m+1,r);
	return;
}
void update(int p,int x,int y){
	if(x<=tr[p].l&&tr[p].r<=y){
		tr[p].sum=sum_len[tr[p].r]-sum_len[tr[p].l-1];
		tr[p].add=1;
		return;
	}
	pushdown(p);
	int m=tr[p].l+tr[p].r>>1;
	if(x<=m) update(lc,x,y);
	if(m<y) update(rc,x,y);
	pushup(p);
	return;
}
int query(int p,int x,int y){
	if(x<=tr[p].l&&tr[p].r<=y){
		return tr[p].sum;
	}
	pushdown(p);
	int m=tr[p].l+tr[p].r>>1;
	int res=0;
	if(x<=m) res+=query(lc,x,y);
	if(m<y) res+=query(rc,x,y);
	return res;
}
int main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=q;i++){
		scanf("%d%d",l+i,r+i);
		s.insert(l[i]);
		s.insert(r[i]);
	}
	s.insert(1);
	s.insert(n);
	for(int i:s){
		v.push_back(i);
	}
	for(int i=0;i<v.size()-1;i++){
		if(v[i+1]-v[i]>1){
			len[++cnt]=1;
			dyl[v[i]]=cnt;
			dyr[v[i]]=cnt;
			len[++cnt]=v[i+1]-v[i]-1;
			dyl[v[i]+1]=cnt;
			dyr[v[i+1]-1]=cnt;
		}
		else{
			len[++cnt]=1;
			dyl[v[i]]=cnt;
			dyr[v[i]]=cnt;
		}
	}
	for(int i=s.size()-1;i<s.size();i++){
		len[++cnt]=1;
		dyl[v[i]]=cnt;
		dyr[v[i]]=cnt;
	}
	for(int i=1;i<=cnt;i++) sum_len[i]=sum_len[i-1]+len[i];
	build(1,1,cnt);
	for(int i=1;i<=q;i++){
		int zj=dyl[l[i]],yj=dyr[r[i]];
		update(1,zj,yj);
		printf("%d\n",n-query(1,1,cnt));
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc435/submissions/71513095)。

---

### 题解 6：题解：AT_abc435_e [ABC435E] Cover query

- 作者：MZMTab（UID 1046687）
- 发布时间：2025-12-07 08:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1v4fdrpc

### 题目大意

有 $N$ 个格子，初始全为白色。先有 $Q$ 次区间染色操作，每次把区间 $[l,r]$ 的格子染成黑色，问每次操作后有多少个格子任然是白色。\
$1 \le N \le 10^9,1\le Q \le 2 \times 10^5$

### 做法

看到区间推平，容易想到 ODT。\
赛时看到本题的操作只有区间推平，于是就写了用 set 维护连续的黑色段。\
先贴一下核心代码。

```cpp
//ss 是一个维护结构体 range(区间)的 set，range 基于 r 比较 
while(q--){
    int l,r;
    read(l),read(r);
    auto t=ss.lower_bound(range{l,l});//找到第一个会被删除的区间
    #define y (*t)
    for(;t!=ss.end();){
        if(y.l>r) break;
        cmin(l,y.l);
        cmax(r,y.r);
        //这两行的作用可以画个图，即两区间相交，最后的黑色的范围是两个区间并起来。
        ans+=y.r-y.l+1;//维护答案
        t=ss.erase(t);//erase 的返回值是下一个元素
    }
    ans-=r-l+1;
    ss.insert(t,{l,r});
    printf("%d\n",ans);
}
```

我们来尝试证明这个做法的复杂度。定义势能函数 $\phi$ 为黑色段的数量，即 `ss.size()`。每次插入操作最多使 $\phi$ 加一，且 $\phi \ge 0$，所以势能的总变化量是 $O(Q)$，即我们会调用 $O(Q)$ 次 `inesrt` 或 `erase`。而在 set 根据迭代器插入或删除都是 $O(1)$ 的，故维护 set 的总复杂度为 $O(Q)$。复杂度瓶颈在于每次查询时找区间的 `lower_bound`，整个代码复杂度为 $O(Q \log Q)$。\
不知道这算不算 ODT。完整代码可以在 [AC 记录](https://atcoder.jp/contests/abc435/submissions/71528929)查看。\
此外，本题显然存在 $O(Q \log N)$ 的动态开点线段树做法，这里不做介绍。

### 拓展

介绍一个颜色段均摊理论的小应用。\
如果本题加强为求区间 $[l,r]$ 的白色的格子数目，那么 ODT 查询时就复杂度不对了。此时只能写线段树。\
假如你不会用线段树区间推平，只会区间加。~~应该没有这样的人吧~~。我们也可以用颜色段均摊理论将区间推平转化为区间加。\
具体做法为用 set 维护区间白色连续段，对于在区间中的白色的连续段，在 set 中删除，在线段树上区间加。\
该做法在此题可能没有什么价值，但有些题目的性质可能没有这么好，这种用 ODT 来维护其他数据结构的办法有一定的作用。\
需要用的题目先咕着。

---

### 题解 7：题解：AT_abc435_e [ABC435e]

- 作者：belief_honor_CC（UID 742754）
- 发布时间：2025-12-07 15:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ej1dgsim

来一个纯线段树做法，不需要离散化。

看到 $n=10^9$，暴力肯定不行了，我们需要一个**动态开点线段树**，查询一个 $[l,r]$ 区间中**已经点亮的灯泡数**，记为 $query$。实时维护 $ans$，$ans\leftarrow ans-(r-l+1-query[l,r])$，接下来就是正常的区间修改和查询。具体地，从根节点出发一直向下遍历直到线段树区间被修改区间完全覆盖，然后将 $tag$ 标记为 $1$，`tr[u]=r-l+1`。查询类似。额外再说一下，动态开点线段树，查询或下放时，没开出来节点的给它开出来，query 时没开出来节点就直接 `return 0` 即可。

时空复杂度都是 $O(q\log n)$。

AC 代码 <https://atcoder.jp/contests/abc435/submissions/71552547>

---

### 题解 8：题解：AT_abc435_e [ABC435E] Cover query

- 作者：Ybll_（UID 1367000）
- 发布时间：2025-12-07 11:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3614ydbt

一道裸的数据结构题，赛时饭堂没想到动态开点，于是写了 ODT。

关于 ODT（Old Driver Tree，又称珂朵莉树），它是一种基于数据结构实现的**区间推平**算法优化技巧，在**随机数据**下，它的单次操作时间复杂度均摊后为 $O(\log n)$，当然，某些出题人会**故意卡** ODT。

本题要求区间覆盖和对于整个序列的查询，显然可以 ODT 做，每次在 ODT 中找到对应区间，然后删掉该区间即可，由于最多 $N$ 个区间，而且删除后不会重新添加，所以时间复杂度为 $O(N+Q\log N)$。

分裂时注意特判，不然 RE。

# 代码：

码量比线段树小很多。

```cpp
#include<bits/stdc++.h>
using namespace std;
struct ODT
{
    int l,r;
    ODT(int l,int r=0):l(l),r(r){}
    bool operator<(const ODT&ljh)const
	{
        return l<ljh.l;
    }
};
set<ODT>s;
int n,m;
auto split(int pos)
{
    auto it=s.lower_bound(ODT(pos));
    if(it!=s.end()&&it->l==pos||it==s.begin())return it;
    it--;
    int l=it->l,r=it->r;
    if(pos>r)return ++it;
    s.erase(it);
    s.insert(ODT(l,pos-1));
    return s.insert(ODT(pos,r)).first;
}
void assign(int l,int r)
{
    auto itr=split(r+1),itl=split(l);
    for(auto it=itl;it!=itr;it++)
    {
    	n-=it->r-it->l+1;
	}
   	s.erase(itl,itr);
}
signed main()
{
    cin>>n>>m;
    s.insert(ODT(1,n));
    while(m--)
    {
    	int l,r;
    	cin>>l>>r;
    	assign(l,r);
    	cout<<n<<"\n";
	}
    return 0;
}
```

---

### 题解 9：题解：AT_abc435_e [ABC435E] Cover query

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2025-12-07 09:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ymn1hbpp

第一次切 E qwq。
## 题意
 给定长度为 $n$ 的数组，开始时所有元素均为 $0$，求每次对其进行区间赋值为 $1$ 后的 $0$ 元素数量。
 ## 思路
$n$ 大 $q$ 小，可以发现是一个动态开点线段树，不会的可以看看[P13825](https://www.luogu.com.cn/problem/P13825)。  
时间和空间复杂度 $O(q\times \log n)$，理论上线段树数组要开到 $6\times 10^6$ 就可以了，但是我开到 $9\times 10^6$ 才过，~~我因为这个吃了六发罚时。~~  
## 代码
```cpp
const int N=9e6+8;//空间开足
int n,q,root,cnt;
struct node
{
	int ls,rs,sum,val;
}tree[N];
void push_down(int p,int l,int r)
{
	int mid=(l+r)>>1;
  	if(tree[p].val)
  	{
    	if(!tree[p].ls) cnt++,tree[p].ls=cnt;
    	if(!tree[p].rs) cnt++,tree[p].rs=cnt;
        //要用就开
    	tree[tree[p].ls].sum=(mid-l+1)*tree[p].val;
    	tree[tree[p].rs].sum=(r-mid)*tree[p].val;
    	tree[tree[p].ls].val=tree[p].val;
    	tree[tree[p].rs].val=tree[p].val;
    	tree[p].val=0;
  	}
}
void update(int &p,int l,int r,int x,int y)
{
	if(!p) cnt++,p=cnt;
	if(x<=l&&r<=y)
	{
		tree[p].sum=r-l+1;
		tree[p].add=1;
		return ;
	}
	push_down(p,l,r);
	int mid=(l+r)>>1;
	if(x<=mid) update(tree[p].ls,l,mid,x,y);
	if(y>mid) update(tree[p].rs,mid+1,r,x,y);
	tree[p].sum=(tree[p].ls?tree[tree[p].ls].sum:0)+(tree[p].rs?tree[tree[p].rs].sum:0);
}
signed main()
{
	cin>>n>>q;
	while(q--)
	{
		int x,y;
		cin>>x>>y;
		update(root,1,n,x,y);
		int res=n-tree[1].sum;//因为求的是白色数量，所以要n减和
		cout<<res<<'\n';
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc435_e [ABC435E] Cover query

- 作者：ZSYhaouuan（UID 1385996）
- 发布时间：2025-12-07 10:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/chwoicyv

区间推平操作，用线段树维护。

然后发现 $N\le 10^9,Q\le 2\times10^5$。$N$ 值很大无法维护，但发现 $Q$ 值比较小。

考虑对 $Q$ 次询问的 $L_i,R_i$ 做离散化，这样线段树只需要维护 $4\times 10^5$ 个点。

处理好每一个离散化后的线段树的点，对应实际维护的点数量即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
const ll MAX_Q = 200005;
const ll MAX_a = 400010;
const ll M = 4e6 + 10;
ll sum[M << 2];
bool cov[M << 2];
pair<ll, ll> ops[MAX_Q];
ll a[MAX_a], dis[MAX_a];
ll a_ptr, dis_len, m;
//线段树板
void pu(ll u) {
	sum[u] = sum[u << 1] + sum[u << 1 | 1];
}
void pd(ll u, ll l, ll r) {
	if (cov[u] && l != r) {
		ll ls = u << 1, rs = u << 1 | 1;
		cov[ls] = 1;
		sum[ls] = 0;
		cov[rs] = 1;
		sum[rs] = 0;
		cov[u] = 0;
	}
}
void bd(ll u, ll l, ll r) {
	if (l == r) {
		sum[u] = (ll)dis[l + 1] - dis[l];
		cov[u] = 0;
		return;
	}
	ll mid = (l + r) >> 1;
	bd(u << 1, l, mid);
	bd(u << 1 | 1, mid + 1, r);
	pu(u);
	cov[u] = 0;
}
void ud(ll u, ll l, ll r, ll ul, ll ur) {
	if (ul <= l && r <= ur) {
		sum[u] = 0;
		cov[u] = 1;
		return;
	}
	pd(u, l, r);
	ll mid = (l + r) >> 1;
	if (ul <= mid) ud(u << 1, l, mid, ul, ur);
	if (ur > mid) ud(u << 1 | 1, mid + 1, r, ul, ur);
	pu(u);
}
int main() {
	ll n, q;
	cin >> n >> q;
	a_ptr = 0;
	a[a_ptr++] = 1;
	a[a_ptr++] = n + 1;
	for (ll i = 0; i < q; ++i) {
		ll l, r;
		cin >> l >> r;
		ops[i] = {l, r};
		a[a_ptr++] = l;
		a[a_ptr++] = r + 1;
	}
	//离散化
	sort(a, a + a_ptr);
	dis_len = unique(a, a + a_ptr) - a;
	for (ll i = 0; i < dis_len; ++i) dis[i] = a[i];
	m = dis_len - 1;
	bd(1, 0, m - 1);
	
	for (ll i = 0; i < q; ++i) {
		ll l = ops[i].first, r = ops[i].second;
		ll ul = lower_bound(dis, dis + dis_len, l) - dis;
		ll ur = lower_bound(dis, dis + dis_len, r + 1) - dis - 1;
		if (ul <= ur) ud(1, 0, m - 1, ul, ur);
		cout << sum[1] << '\n';
	}
	return 0;
}
```

---

### 题解 11：AT_abc435_e

- 作者：jojo222（UID 1046434）
- 发布时间：2025-12-07 10:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qcrtibec

### 思路
观察到区间很大，可以先把询问读下来再离散化。  
接下来想到线段树，一个节点代表当前区间染色的大小，染色的时候只需要把大区间整体染色（类似懒标记，但是不用下放）。
### 代码
```cpp
int n, q, b[400005], t[1600005];
pii a[200005], c[400005];
bool cmp(pii x, int y) { return x.second < y; }
void upd(int p, int l, int r, int tl, int tr)
{
	if(t[p] == c[r].second - c[l].first + 1) return;
	if(tl <= l && r <= tr)
	{
		t[p] = c[r].second - c[l].first + 1;
		return;
	}
	int m = (l + r) / 2;
	if(tl <= m) upd(p << 1, l, m, tl, tr);
	if(m < tr) upd(p << 1 | 1, m+1, r, tl, tr);
	t[p] = t[p << 1] + t[p << 1 | 1];
}
int main()
{
	read(n, q), readArr(a, q);
	rep(i, 1, q) b[i] = a[i].first-1, b[i+q] = a[i].second;
	sort(Rng(b, q << 1));
	int m = q * 2 + 1;
	repS(i, 1, m) c[i] = {c[i-1].second + 1, b[i]};
	c[m] = {c[m-1].second + 1, n};
	rep(i, 1, q) upd(1, 1, m, lower_bound(Rng(c, m), pii{a[i].first, 0}) - c, lower_bound(Rng(c, m), a[i].second, cmp) - c), printf("%d\n", n - t[1]);
	return 0;
}
```

---

### 题解 12：题解：AT_abc435_e [ABC435E] Cover query

- 作者：uou203（UID 1280919）
- 发布时间：2025-12-07 10:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jw4j119e

### 题意简述
有一个长度为 $n$ 的区间。初始时，所有格子都是白色的。

接下来有 $q$ 次操作。每次给出一个闭区间，表示把这个区间的格子染成黑色。

每做完一次操作，要求输出当前的白色格子数量。

---
### 解题思路
题目要求白色格子数量，考虑对立面，即计算黑色格子数量。

因为 $1 \le n \le 10^9$，$1 \le q \le 2 \times 10^5$，所以不能直接数组存储。

那怎么办呢？先考虑一种特殊情况：所有黑色区间互不重叠。

这种很简单，答案就是总格子数减去所有区间的格子数。

延伸下去，对于一般情况，使用一个 `set`，按左端点从小到大存储所有当前黑色区间。

保证存储的区间互不重叠，互不相邻，且覆盖了所有已染黑的格子。

每次染色一个新区间时：

1. 在 `set` 中找到第一个左端点在 $l$ 右边的区间。
2. 看它的上一个区间是否与新区间重叠或相邻，如果是，则合并。
3. 再检查从它开始的后续区间，只要与新区间有交集或相邻，就合并并删除。
4. 最终得到一个新的区间，将其插入 `set`。

于是就得到了互不重叠的特殊情况，直接计算即可。

---
### AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;

int n,q;
set<pair<int,int>> st;

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	
	cin >> n >> q;
	
	int tot=0;
	while(q--){
		int l,r;
		cin >> l >> r;
		
		auto it=st.lower_bound({l,0});
		if(it!=st.begin()){
			auto prv=prev(it);
			auto lst=*prv;
			if(lst.second>=l-1){
				it=prv;
				auto now=*it;
				l=min(l,now.first);
				r=max(r,now.second);
				tot-=(now.second-now.first+1);
				st.erase(it);
			}
		}
		
		while(1){
			auto it=st.lower_bound({l,0});
			auto now=*it;
			if(it==st.end() || now.first>r+1) break;
			r=max(r,now.second);
			tot-=(now.second-now.first+1);
			st.erase(it);
		}
		
		st.insert({l,r});
		tot+=(r-l+1);
		
		cout << n-tot << "\n";
	}
	return 0;
}
```

---

### 题解 13：题解：AT_abc435_e [ABC435E] Cover query

- 作者：Tomwsc（UID 1418967）
- 发布时间：2025-12-07 10:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ngf4cysd

板子。

## 思路

有一个想法便是用线段树维护，但是空间不够，于是动态开点。

注意到操作等同于把一段区间覆盖成 $0$，所以要打个懒标记，然后每次新建节点就将其答案赋成区间长度 $r-l+1$ 即可。

时间复杂度：$O(n\log n)$。

## 代码

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

constexpr ll inf = (1ll << 62);
constexpr int N = 3e7 + 10;

ll n;
int tot, q;
struct Node {
	int l, r, tag;
	ll sum;
} tree[N];

void New(int& x, int l, int r) {
	x = ++tot;
	tree[x].tag = -1;
	tree[x].sum = (r - l + 1);
}

void pushup(int p) {
	tree[p].sum = tree[tree[p].l].sum + tree[tree[p].r].sum;
}

void pushdown(int l, int r, int mid, int p) {
	if (!tree[p].l) New(tree[p].l, l, mid);
	if (!tree[p].r) New(tree[p].r, mid + 1, r);
	if (tree[p].tag != -1) {
		tree[tree[p].l].sum = 0;
		tree[tree[p].l].tag = 0;
		tree[tree[p].r].sum = 0;
		tree[tree[p].r].tag = 0;
	} 
	tree[p].tag = -1;
}

void update(int l, int r, int x, int y, int p) {
	if (x <= l && r <= y) {
		tree[p].sum = 0;
		tree[p].tag = 0;
		return;
	}
	int mid = l + r >> 1;
	pushdown(l, r, mid, p);
	if (x <= mid) update(l, mid, x, y, tree[p].l);
	if (mid < y) update(mid + 1, r, x, y, tree[p].r);
	pushup(p);
}

void solve() {
	cin >> n >> q;
	tree[++tot].sum = n;
	tree[1].tag = -1;
	while (q--) {
		int l, r;
		cin >> l >> r;
		update(1, n, l, r, 1);
		cout << tree[1].sum << "\n";
	}
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 14：题解：AT_abc435_e [ABC435E] Cover query

- 作者：2c_s（UID 583186）
- 发布时间：2025-12-07 09:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rk2q60hs

[题目传送门](https://www.luogu.com.cn/problem/AT_abc435_e)。

[AT](https://atcoder.jp/contests/abc435/tasks/abc435_e)。 

## 题目大意

给定一个序列，初始时全为 $1$。每次操作给定一个区间 $[L,R]$，要求把这个区间内的数全部改成 $0$，之后输出这个序列所有数的和。$1\le N\le 10^9$。

## 思路

区间修改，区间查询，想到线段树。范围是 $1\le N\le 10^9$，想到离散化。但是离散化之后线段树中如果只存点，那么两个区间之间势必会漏点。所以我们考虑**左闭右开**线段树，即每个点表示 $[L,R+1)$ 这个区间。

这种特殊线段树的模板题为[线段树 1.5](https://www.luogu.com.cn/problem/P13825)。

这种和普通线段树的区别如下：

- 因为每个节点存的是 $[L,R+1)$，所以叶子节点应为 $[L,L+1)$。

- 建树的时候两段递归分别是 $[L,\frac{L+R}{2}),[\frac{L+R}{2},R)$。

- 查询和修改传参为 $[L,R+1)$。

- 查询的时候向左递归条件不应涵盖右端点的开区间，即 $Q_L<\frac{L+R}{2}$ 的时候向左递归。

- 其他部分保持不变。

时间复杂度 $\mathcal{O}(q\log q)$，足以通过此题。

- 记得把离散化的数组大小多开一倍。

## 代码

```cpp
#include<bits/stdc++.h>
#define ll long long
#define lb lower_bound
using namespace std;
ll read(){
	ll k=0;bool flag=1;char c=getchar();
	while(!isdigit(c)){if(c=='-')flag=0;c=getchar();}
	while(isdigit(c)){k=(k<<1)+(k<<3)+(c^48);c=getchar();}
	if(flag)return k;else return -k;
}
const int N=2e5+10;
int n,q,b[N<<1],cnt,l[N],r[N];
struct node{
	int l,r,sum,tag;
}tr[N<<3];
void build(int i,int l,int r){
	tr[i].l=l;tr[i].r=r;
	if(l+1==r){
		tr[i].sum=b[r]-b[l];
		return;
	}
	int mid=l+r>>1;
	build(i<<1,l,mid);
	build(i<<1|1,mid,r);
	tr[i].sum=tr[i<<1].sum+tr[i<<1|1].sum;
	return ;
}
inline void makec(int i){
	tr[i].tag=1;
	tr[i].sum=0;
	return ;
}
void pushdown(int i){
	if(tr[i].tag){
		makec(i<<1);
		makec(i<<1|1);
		tr[i].tag=0;
	}
	return ;
}
void change(int i,int l,int r){
	if(l<=tr[i].l&&tr[i].r<=r){
		makec(i);
		return ;
	}
	pushdown(i);
	int mid=tr[i].l+tr[i].r>>1;
	if(l<mid)change(i<<1,l,r);
	if(mid<r)change(i<<1|1,l,r);
	tr[i].sum=tr[i<<1].sum+tr[i<<1|1].sum;
	return ;
}
signed main(){
	cin>>n>>q;
	for(int i=1;i<=q;++i){
		l[i]=read();
		r[i]=read();
		b[++cnt]=l[i];
		b[++cnt]=r[i]+1;
	}
	sort(b+1,b+1+cnt);
	cnt=unique(b+1,b+1+cnt)-b-1;
	b[0]=1;
	b[cnt+1]=n+1;
	build(1,0,cnt+1);
	for(int i=1;i<=q;++i){
		int L=lb(b+1,b+1+cnt,l[i])-b;
		int R=lb(b+1,b+1+cnt,r[i]+1)-b;
		change(1,L,R);
		printf("%d\n",tr[1].sum);
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc435/submissions/71519173)。

---

### 题解 15：题解：AT_abc435_e [ABC435E] Cover query

- 作者：wang_changyue（UID 996296）
- 发布时间：2025-12-07 08:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x1luqnl3

赛时切出 E 题，纪念一下。

开局 5 分钟做完 ABC ，想出 E 题要用线段树，但被网卡到 70 分钟才 AC。

# 考场思路
因为 $N$ 达到了惊人的 $10^9$，因此开传统的线段树会爆空间，所以，我们要把线段树离散化一下。

一个节点的左右孩子不一定是 $s \times 2$ 和 $s \times 2 +1$，而是单独存它们的下标。如果没有用到它的左子树或右子树，则不需要为它们费空间。

# code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
/*====================*/
const int N=8e6+10;
const int M=1e6+10;
const int P=1e6+10;
/*====================*/
const int INF=0x3f3f3f3f;
const int MOD=998244353;
/*====================*/
int n,cnt=1,ans;
struct A{
	int l,r;
	int sum;
}tr[N];
int update(int l,int r,int L,int R,int w,int s){
	if(l>R||r<L)return 0;
	if(!s)s=++cnt,tr[s].sum=r-l+1;
	if(tr[s].sum==0)return s;
	if(L<=l&&r<=R){
		ans-=tr[s].sum;
		tr[s].sum=0;
		return s;
	}
	int mid=(l+r)/2;
	if(mid>=L)tr[s].l=update(l,mid,L,R,w,tr[s].l);
	if(mid<R)tr[s].r=update(mid+1,r,L,R,w,tr[s].r);
	tr[s].sum=0;
	if(tr[s].l==0)tr[s].sum+=(mid-l+1);
	if(tr[s].r==0)tr[s].sum+=(r-mid);
	tr[s].sum+=tr[tr[s].l].sum+tr[tr[s].r].sum;
	//cout<<l<<" "<<r<<" "<<s<<" "<<tr[s].sum<<'\n';
	return s;
}
/*====================*/
void Solve(){
	cin>>n;
	int q;
	cin>>q;
	ans=n;
	tr[1].sum=n;
	while(q--){
		int l,r;
		cin>>l>>r;
		update(1,n,l,r,0,1);
		cout<<ans<<'\n';
	}
}
/*====================*/
signed main(){
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int T=1;//cin>>T;
	while(T--){
		Solve();
	}
	return 0;
}
```
注意此题空间特别难存，数组开 $10^7$ 会 CE ,而开 $5 \times 10^6$ 会 RE。

---

### 题解 16：题解：AT_abc435_e [ABC435E] Cover query

- 作者：Su777（UID 785752）
- 发布时间：2025-12-07 09:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xfqxzzha

给定一个长度为 $10^9$ 的数列，一开始所有位置都是白色的，每次染黑一个区间，询问还有多少个位置是白色的。

考虑 $n=10^5$ 的时候怎么做。对于位置 $i\ (1\leq i\leq n)$，若它是在第 $t\ (1\leq t\leq q)$ 个区间染完之后**由白色**变为黑色，那么它对于 $[t,q]$ 的询问答案贡献是 $0$，对于 $[1,t-1]$ 的询问答案贡献是 $1$，这个可以差分维护。求 $t$ 也不难，开一个记录最小值的线段树，每次操作就把区间里所有的位置都与当前时间戳取 $\min$，然后单点查询。

那 $n=10^9$ 怎么办呢？发现不同的区间端点最多只有 $2\times m=4\times 10^5$ 个，那么把数据离散化之后用上面的做法做就行了。代码细节很多，写法也很多，有些巧妙的写法可读性较差，但是可以大大缩短编码时间。

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 8e5 + 10;
const int inf = 1e9;
// raw：离散化数值数组
// tim：每个区间的时间戳
// idx：某个区间端点对应的区间编号 
int n, m, q, raw[N], tim[N], idx[N], dt[N], nodecnt;
struct Node {
	int l, r;
} arr[N];
struct Query {
	int l, r;
} a[N]; 
int seg[4*N], tag[4*N];
void build(int p, int l, int r);
void pushdown(int p);
void motify(int p, int l, int r, int x, int y, int val);
int ask(int p, int l, int r, int x);

int main() {
	ios::sync_with_stdio(0); cin.tie(0);
	cin >> n >> q;
	for (int t = 1; t <= q; t ++) {
		cin >> a[t].l >> a[t].r;
		raw[++m] = a[t].l;
		raw[++m] = a[t].r;
	} 
	sort(raw + 1, raw + m + 1);
	m = unique(raw + 1, raw + m + 1) - raw - 1; // 离散化 
	// 为避免端点讨论，若有三个端点 a, b, c，就记录五个区间 [a,a], [a+1,b-1], [b,b], [b+1,c-1], [c,c]
	for (int i = 1; i <= m; i ++) {
		arr[++nodecnt] = {raw[i], raw[i]};
		idx[i] = nodecnt;
		if (i != m && raw[i + 1] != raw[i] + 1)
			arr[++nodecnt] = {raw[i] + 1, raw[i + 1] - 1};
	} // 将整个序列分成若干个区间，区间内所有元素的颜色一定全部相同 
	build(1, 1, nodecnt);
	for (int t = 1; t <= q; t ++) {
		// 找到新序列上的对应区间端点 
		a[t].l = idx[lower_bound(raw + 1, raw + m + 1, a[t].l) - raw];
		a[t].r = idx[lower_bound(raw + 1, raw + m + 1, a[t].r) - raw];
		motify(1, 1, nodecnt, a[t].l, a[t].r, t); // 区间取 min 
	}
	int pre = 1;
	for (int i = 1; i <= nodecnt; i ++) {
		tim[i] = ask(1, 1, nodecnt, i); // 单点查询 
		if (i > 1 && tim[i] != tim[i - 1]) {
			dt[tim[i - 1]] -= arr[i - 1].r - arr[pre].l + 1; // 差分操作 
			pre = i;
		}
	}
	dt[tim[nodecnt]] -= arr[nodecnt].r - arr[pre].l + 1; // 最后一个区间不要漏 
	int ans = n;
	for (int i = 1; i <= q; i ++) {
		ans += dt[i]; // 处理询问，累加差分数值 
		cout << ans << "\n";
	}
	return 0;
}

// 普普通通的线段树 
void build(int p, int l, int r) {
	tag[p] = inf;
	if (l == r) {
		seg[p] = q + 1;
		return;
	}
	int mid = (l + r) >> 1;
	build(p * 2, l, mid);
	build(p*2+1, mid+1, r);
}
void pushdown(int p) {
	if (tag[p] == inf) return;
	seg[p * 2] = min(seg[p * 2], tag[p]);
	tag[p * 2] = min(tag[p * 2], tag[p]);
	seg[p*2+1] = min(seg[p*2+1], tag[p]);
	tag[p*2+1] = min(tag[p*2+1], tag[p]);
	tag[p] = inf;
}
void motify(int p, int l, int r, int x, int y, int val) {
	if (x <= l && r <= y) {
		seg[p] = min(seg[p], val);
		tag[p] = min(tag[p], val);
		return;
	}
	pushdown(p);
	int mid = (l + r) >> 1;
	if (x <= mid) motify(p * 2, l, mid, x, y, val);
	if (y > mid) motify(p*2+1, mid+1, r, x, y, val);
	seg[p] = min(seg[p * 2], seg[p*2+1]);
}
int ask(int p, int l, int r, int x) {
	if (l == r) return seg[p];
	pushdown(p);
	int mid = (l + r) >> 1;
	if (x <= mid) return ask(p * 2, l, mid, x);
	else return ask(p*2+1, mid+1, r, x);
}
```

---

### 题解 17：题解：AT_abc435_e [ABC435E] Cover query

- 作者：Small_Label_First（UID 1643834）
- 发布时间：2025-12-07 10:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lhcylykn

话说这题既然有查询与修改操作，第一反应就是线段树。

然而注意到 $N\le 10^9$，不能直接暴力建树，而是选择动态开点 ~~（而本题只是一个阉割版的板子）~~ 。

每次正常更改操作，查询时只需输出 `t[1].dat` 即可。

代码：

::::warning[小心棕名] 

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, q, tot = 1;
struct node{
	int l, r, lc, rc, dat, ch;
}t[10000005];
int newnode(int l, int r){
	t[++tot] = {l, r, 0, 0, r - l + 1, 0};
	return tot;
}
void down(int p){
	if(t[p].ch){
		t[t[p].lc].dat = t[t[p].rc].dat = 0;
		t[t[p].lc].ch = t[t[p].rc].ch = 1;
		t[p].ch = 0;
	}
}
void change(int p, int l, int r){
	if(l<=t[p].l&&t[p].r<=r){
		t[p].dat = 0;
		t[p].ch = 1;
		return;
	} 
	int mid = (t[p].l + t[p].r) >> 1;
	if(!t[p].lc){
		t[p].lc = newnode(t[p].l, mid);
	}
	if(!t[p].rc){
		t[p].rc = newnode(mid + 1, t[p].r);
	}
	down(p);
	if(l<=mid){
		change(t[p].lc, l, r);
	}
	if(r>mid){
		change(t[p].rc, l, r);
	}
	t[p].dat = t[t[p].lc].dat + t[t[p].rc].dat;
}
int main(){
	scanf("%d %d", &n, &q);
	t[1] = {1, n, 0, 0, n, 0};
	while(q--){
		int g, h;
		scanf("%d %d", &g, &h);
		change(1, g, h);
		printf("%d\n", t[1].dat);
	}
	return 0;
}
```
::::
这种题，怎么说呢，场切。

---

### 题解 18：题解：AT_abc435_e [ABC435E] Cover query

- 作者：Muyangmiku（UID 933074）
- 发布时间：2025-12-07 10:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nnc6cric

线段树裸题。$0$ 表示白，$1$ 表示黑，线段树维护区间内 $1$ 的个数，每次区间修改，输出答案为 $n-query()$。

值域较大，动态开点或者离散化都可。太板了……
### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=1e7+5;
struct SegTree{
    int tr[N],lson[N],rson[N],cnt=1,tag[N];
    inline int ls(int o){return (lson[o]?lson[o]:lson[o]=++cnt);}
    inline int rs(int o){return (rson[o]?rson[o]:rson[o]=++cnt);}
    void pushdown(int o,int l,int r){
        if(tag[o]==0) return;
        int mid=l+r>>1;
        tag[ls(o)]=tag[rs(o)]=1;
        tr[ls(o)]=mid-l+1;
        tr[rs(o)]=r-mid;
        tag[o]=0;
    }
    void update(int o,int l,int r,int L,int R){
        if(l>=L&&r<=R){
            tr[o]=r-l+1;
            tag[o]=1;
            return;
        }
        pushdown(o,l,r);
        int mid=l+r>>1;
        if(L<=mid) update(ls(o),l,mid,L,R);
        if(R>mid) update(rs(o),mid+1,r,L,R);
        tr[o]=tr[ls(o)]+tr[rs(o)];
    }
    int query(){
        return tr[1];
    }
}mk;
int n,q;
int main(){
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n>>q;
    int l,r;
    while(q--){
        cin>>l>>r;
        mk.update(1,1,n,l,r);
        cout<<n-mk.query()<<'\n';
    }
    return 0;
}
/*g++ -O2 -std=c++17 test.cpp -o test && .\test< in.txt > out.txt*/
```

---

### 题解 19：题解：AT_abc435_e [ABC435E] Cover query

- 作者：SClan_Official（UID 911054）
- 发布时间：2025-12-07 11:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kuidd4s2

板子。ABC 什么时候这样了。绿吧。

区间推平，还只能赋值为 $1$，还有区间求和。

显然是线段树，还需要动态开点。

在每个节点记录什么信息？显然要记录它的和。同时，为了不遍历整个子树（又会 TLE 又会 MLE），看似我们要记录每个节点对应的区间是否已经完全涂黑。但实际上不需要（你这样做也没问题，也能过），我们只需要判断这个子树的和是否等于这个节点所在区间的长度。

怎么做区间覆盖？有一个问题是，你不知道覆盖之后区间的和是多少。但这也简单，你把两棵子树的和的增量加起来就是自己的增量，这样就可以处理了。而如果这个节点对应的区间就是要覆盖的区间，增量也是容易求的。

怎么做区间查询？都给你节点的和了，直接做就完事了。

::::info[代码&提交记录]

:::info[赛时代码&提交记录（记录是否被覆盖）]

[submission](https://atcoder.jp/contests/abc435/submissions/71492030)。

```cpp
// 笑点解析：全是四字函数名。
#include <cstdio>
#include <algorithm>
#include <vector>
#include <cstring>
#include <iostream>

using namespace std;

class info
{
public:
	bool colored;
	int sum;
} ifs[6000005];
int lid[6000005], rid[6000005];
int lrg[6000005], rrg[6000005];
int cur = 1;

void init(int n)
{
	lid[1] = rid[1] = -1;
	lrg[1] = 1;
	rrg[1] = n;
	ifs[1] = { false, 0 };
}
int getl(int x)
{
	if (lrg[x] == rrg[x]) return -1;
	if (lid[x] != -1) return lid[x];
	else
	{
		int id = ++cur;
		lid[x] = id;
		lid[id] = rid[id] = -1;
		lrg[id] = lrg[x];
		rrg[id] = (lrg[x] + rrg[x]) / 2;
		return id;
	}
}
int getr(int x)
{
	if (lrg[x] == rrg[x]) return -1;
	if (rid[x] != -1) return rid[x];
	else
	{
		int id = ++cur;
		rid[x] = id;
		lid[id] = rid[id] = -1;
		lrg[id] = (lrg[x] + rrg[x]) / 2 + 1;
		rrg[id] = rrg[x];
		return id;
	}
}
int qfil(int id, int x, int y)
{
	if (ifs[id].colored) return 0;
	if (lrg[id] == x && rrg[id] == y)
	{
		ifs[id].colored = true;
		int res = y - x + 1 - ifs[id].sum;
		ifs[id].sum = y - x + 1;
		return res;
	}
	int res = 0;
	if (x <= (lrg[id] + rrg[id]) / 2) res += qfil(getl(id), x, min(y, (lrg[id] + rrg[id]) / 2));
	if (y > (lrg[id] + rrg[id]) / 2) res += qfil(getr(id), max(x, (lrg[id] + rrg[id]) / 2 + 1), y);
	ifs[id].sum += res;
	return res;
}
int qsum(int id, int x, int y)
{
	if (lrg[id] == x && rrg[id] == y) return ifs[id].sum;
	int sum = 0;
	if (x <= (lrg[id] + rrg[id]) / 2) sum += qsum(getl(id), x, min(y, (lrg[id] + rrg[id]) / 2));
	if (y > (lrg[id] + rrg[id]) / 2) sum += qsum(getr(id), max(x, (lrg[id] + rrg[id]) / 2 + 1), y);
	return sum;
}

int main()
{
	int n, q;
	scanf("%d%d", &n, &q);
	init(n);
	while (q--)
	{
		int l, r;
		scanf("%d%d", &l, &r);
		qfil(1, l, r);
		printf("%d\n", n - qsum(1, 1, n));
	}
	return 0;
}
```

:::

:::info[赛后代码&提交记录（通过和判断是否被覆盖）]

在赛时代码上加了点小改动。

[submission](https://atcoder.jp/contests/abc435/submissions/71531761)。

```cpp
// 笑点解析：全是四字函数名。
#include <cstdio>
#include <algorithm>
#include <vector>
#include <cstring>
#include <iostream>

using namespace std;

int sum[6000005];
int lid[6000005], rid[6000005];
int lrg[6000005], rrg[6000005];
int cur = 1;

void init(int n)
{
	lid[1] = rid[1] = -1;
	lrg[1] = 1;
	rrg[1] = n;
	sum[1] = 0;
}
int getl(int x)
{
	if (lrg[x] == rrg[x]) return -1;
	if (lid[x] != -1) return lid[x];
	else
	{
		int id = ++cur;
		lid[x] = id;
		lid[id] = rid[id] = -1;
		lrg[id] = lrg[x];
		rrg[id] = (lrg[x] + rrg[x]) / 2;
		return id;
	}
}
int getr(int x)
{
	if (lrg[x] == rrg[x]) return -1;
	if (rid[x] != -1) return rid[x];
	else
	{
		int id = ++cur;
		rid[x] = id;
		lid[id] = rid[id] = -1;
		lrg[id] = (lrg[x] + rrg[x]) / 2 + 1;
		rrg[id] = rrg[x];
		return id;
	}
}
int qfil(int id, int x, int y)
{
	if (sum[id] == rrg[id] - lrg[id] + 1) return 0;
	if (lrg[id] == x && rrg[id] == y)
	{
		int res = y - x + 1 - sum[id];
		sum[id] = y - x + 1;
		return res;
	}
	int res = 0;
	if (x <= (lrg[id] + rrg[id]) / 2) res += qfil(getl(id), x, min(y, (lrg[id] + rrg[id]) / 2));
	if (y > (lrg[id] + rrg[id]) / 2) res += qfil(getr(id), max(x, (lrg[id] + rrg[id]) / 2 + 1), y);
	sum[id] += res;
	return res;
}
int qsum(int id, int x, int y)
{
	if (lrg[id] == x && rrg[id] == y) return sum[id];
	int sum = 0;
	if (x <= (lrg[id] + rrg[id]) / 2) sum += qsum(getl(id), x, min(y, (lrg[id] + rrg[id]) / 2));
	if (y > (lrg[id] + rrg[id]) / 2) sum += qsum(getr(id), max(x, (lrg[id] + rrg[id]) / 2 + 1), y);
	return sum;
}

int main()
{
	int n, q;
	scanf("%d%d", &n, &q);
	init(n);
	while (q--)
	{
		int l, r;
		scanf("%d%d", &l, &r);
		qfil(1, l, r);
		printf("%d\n", n - qsum(1, 1, n));
	}
	return 0;
}
```

:::

::::

---

### 题解 20：abc435e线段树&优化实录

- 作者：Liyunze123（UID 816821）
- 发布时间：2025-12-07 09:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1pxxr76z

本质就是区间赋值，区间查询问题。

线段树开不下怎么办？用 `unordered_map` 维护。

显然[时间超限](https://atcoder.jp/contests/abc435/submissions/71485827)。

注意到我们只需要求整体，一些区间答案具体是多少我们不关注。[优化代码](https://atcoder.jp/contests/abc435/submissions/71497582)，时间超限一个点。

下一步的优化至关重要：动态开点线段树。

一次修改访问到的点数并不多，使用动态开点，将时间复杂度降为 $O(q \log n)$。

动态开点的核心在于，一个点的两个子节点不再是传统的乘二和乘二加一了，更节省空间。时间复杂度方面，节省了 `unordered_map` 所带来的 $O(\log n)$，所以能过。

放个[AC 链接](https://atcoder.jp/contests/abc435/submissions/71509909)。

---

### 题解 21：题解：AT_abc435_e [ABC435E] Cover query

- 作者：hyc1207（UID 1429472）
- 发布时间：2025-12-07 10:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1t56ewd8

## 题意
有 $N(1\le N\le10^9)$ 个节点，初始每个节点均为白色。给出 $Q(1\le Q\le2\times10^5)$ 个修改，每个修改给出 $L_i$ 和 $R_i$，表示将第 $L_i$ 至第 $R_i$ 个节点涂为黑色，涂色后输出白色节点的个数。

## 思路
由于 $N$ 很大，所以不能暴力模拟。  
所以可以用一种数据结构储存目前已经变为黑色的节点区间，这些区间已排序且不相交，通过不断地改变区间来统计数量。这个数据结构要便利地二分查找，删除某元素，在中间插入某元素。有什么数据结构可以实现以上功能呢？就是集合 set。

具体来说，操作方法如下：用一个集合 $s$ 储存目前变为黑色节点的区间，$s$ 中的每一个元素为 pair 类型，分别为区间左端点和右端点，用 $cnt$ 表示此时黑色节点的数量，令 $\operatorname{len}(i)$ 表示 $s$ 中第 $i$ 项的区间长度，$cur$ 表示 $s$ 的长度。  
对于每次操作，首先二分查找最后一个左端点小于等于 $L_i$ 的区间 $posl$ 和第一个右端点大于等于 $R_i$ 的区间 $posr$，此时有以下几种情况，图解中黑色线条表示此时 $s$ 中的区间，蓝色线条表示新添加的区间，红色线段表示添加后 $s$ 中的区间：  
1. 若添加的线段两端都不在其余线段上，则将 $cnt$ 更新为 $\sum_{i=1}^{posl}\operatorname{len}(i)+\sum_{i=posr}^{cur}\operatorname{len}(i)+R_i-L_i+1$，如图所示合并区间。![](https://cdn.luogu.com.cn/upload/image_hosting/fpommttl.png?x-oss-process=image/resize,m_lfit,h_170,w_225)
2. 若添加的线段左端点不在其余线段上，但右端点在线段上，则将 $cnt$ 更改为 $\sum_{i=1}^{posl}\operatorname{len}(i)+s_{posr,r}-L_i+1$，如图所示合并区间。![](https://cdn.luogu.com.cn/upload/image_hosting/0daujkb8.png?x-oss-process=image/resize,m_lfit,h_170,w_225)
3. 若添加的线段左端点在其余线段上，右端点不在其余线段上，则将 $cnt$ 更改为 $\sum_{i=posr}^{cur}\operatorname{len}(i)+R_i-s_{posl,l}+1$，如图所示合并区间。![](https://cdn.luogu.com.cn/upload/image_hosting/lcmolw9s.png?x-oss-process=image/resize,m_lfit,h_170,w_225)
4. 若添加的线段两端都在其余线段上，则将 $cnt$ 更改为 $\sum_{i=1}^{posl-1}\operatorname{len}(i)+\sum_{i=posr+1}^{cur}\operatorname{len}(i)+s_{posr,r}-s_{posl,l}+1$，如图所示合并区间。![](https://cdn.luogu.com.cn/upload/image_hosting/pnxi79fu.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

为了便于操作，可以使用 STL 中的 set，以下是一些在本题中会用到的函数：  
1. `s.lower_bound(tar)` 用于查找第一个不小于 $tar$ 的迭代器。
2. `s.upper_bound(tar)` 用于查找第一个大于 $tar$ 的迭代器。
3. `s.erase(l,r);` 用于删除从 $l$ 到 $r$ 的迭代器。
4. `s.insert({l,r});` 用于插入元素，插入后会自动排序。

---

