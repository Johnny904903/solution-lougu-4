# AT_abc470_g [ABC470G] ΣШX

- 难度：省选/NOI−（difficulty=6）
- 标签：线段树, 颜色段均摊（珂朵莉树 ODT）, 扫描线
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc470_g

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A = (A_1, \dots, A_N)$。

请你计算所有满足 $1 \leq l \leq r \leq N$ 的整数对 $(l, r)$ 的 $\mathrm{mex}(\{A_l, \cdots, A_r\})$ 之和。

其中，$\mathrm{mex}(\{A_l, \cdots, A_r\})$ 表示在 $A_l, \cdots, A_r$ 中未出现的最小非负整数。

## 输入格式

输入从标准输入读取，格式如下：

> $N$  $A_1$  $A_2$  $\cdots$  $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
1 2 0
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
6
2 1 0 2 1 4
```

### 样例输出 #2

```text
31
```

### 样例输入 #3

```text
25
2 2 1 2 2 0 2 2 2 1 2 2 2 0 2 2 2 2 1 2 2 2 2 0 2
```

### 样例输出 #3

```text
624
```

## 提示

### 样例解释 1

答案为 $5$，对应如下 $6$ 个值的和。

- $\mathrm{mex}(\{A_1\}) = \mathrm{mex}(\{1\}) = 0$
- $\mathrm{mex}(\{A_1, A_2\}) = \mathrm{mex}(\{1, 2\}) = 0$
- $\mathrm{mex}(\{A_1, A_2, A_3\}) = \mathrm{mex}(\{1, 2, 0\}) = 3$
- $\mathrm{mex}(\{A_2\}) = \mathrm{mex}(\{2\}) = 0$
- $\mathrm{mex}(\{A_2, A_3\}) = \mathrm{mex}(\{2, 0\}) = 1$
- $\mathrm{mex}(\{A_3\}) = \mathrm{mex}(\{0\}) = 1$

### 样例解释 2

答案为 $31$，对应如下 $21$ 个值的和。

- $\mathrm{mex}(\{A_1\}) = \mathrm{mex}(\{2\}) = 0$
- $\mathrm{mex}(\{A_1, A_2\}) = \mathrm{mex}(\{2, 1\}) = 0$
- $\mathrm{mex}(\{A_1, A_2, A_3\}) = \mathrm{mex}(\{2, 1, 0\}) = 3$
- $\mathrm{mex}(\{A_1, A_2, A_3, A_4\}) = \mathrm{mex}(\{2, 1, 0, 2\}) = 3$
- $\mathrm{mex}(\{A_1, A_2, A_3, A_4, A_5\}) = \mathrm{mex}(\{2, 1, 0, 2, 1\}) = 3$
- $\mathrm{mex}(\{A_1, A_2, A_3, A_4, A_5, A_6\}) = \mathrm{mex}(\{2, 1, 0, 2, 1, 4\}) = 3$
- $\mathrm{mex}(\{A_2\}) = \mathrm{mex}(\{1\}) = 0$
- $\mathrm{mex}(\{A_2, A_3\}) = \mathrm{mex}(\{1, 0\}) = 2$
- $\mathrm{mex}(\{A_2, A_3, A_4\}) = \mathrm{mex}(\{1, 0, 2\}) = 3$
- $\mathrm{mex}(\{A_2, A_3, A_4, A_5\}) = \mathrm{mex}(\{1, 0, 2, 1\}) = 3$
- $\mathrm{mex}(\{A_2, A_3, A_4, A_5, A_6\}) = \mathrm{mex}(\{1, 0, 2, 1, 4\}) = 3$
- $\mathrm{mex}(\{A_3\}) = \mathrm{mex}(\{0\}) = 1$
- $\mathrm{mex}(\{A_3, A_4\}) = \mathrm{mex}(\{0, 2\}) = 1$
- $\mathrm{mex}(\{A_3, A_4, A_5\}) = \mathrm{mex}(\{0, 2, 1\}) = 3$
- $\mathrm{mex}(\{A_3, A_4, A_5, A_6\}) = \mathrm{mex}(\{0, 2, 1, 4\}) = 3$
- $\mathrm{mex}(\{A_4\}) = \mathrm{mex}(\{2\}) = 0$
- $\mathrm{mex}(\{A_4, A_5\}) = \mathrm{mex}(\{2, 1\}) = 0$
- $\mathrm{mex}(\{A_4, A_5, A_6\}) = \mathrm{mex}(\{2, 1, 4\}) = 0$
- $\mathrm{mex}(\{A_5\}) = \mathrm{mex}(\{1\}) = 0$
- $\mathrm{mex}(\{A_5, A_6\}) = \mathrm{mex}(\{1, 4\}) = 0$
- $\mathrm{mex}(\{A_6\}) = \mathrm{mex}(\{4\}) = 0$

### 数据范围

- $1 \leq N \leq 3 \times 10^5$
- $0 \leq A_i \leq N$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：New_Void（UID 1048576）
- 发布时间：2026-08-10 11:55
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/evnxt2lx

## [AT_abc470_g [ABC470G] ΣШX](https://www.luogu.com.cn/problem/AT_abc470_g)

### 思路

有一个简单的暴力就是枚举 $l$，枚举 $r$，然后算区间 $\operatorname{mex}$，但是这样复杂度显然是不对的。

我们不妨先预处理出来当 $l$ 为 $1$ 的时候的每个 $r$ 的区间 $\operatorname{mex}$，这个显然是可以直接 $O(n)$ 求的。那么我们考虑当 $l$ 往右移时，哪些 $\operatorname{mex}$ 会变化，我们发现当一个 $r$ 与其前面元素所对应的区间在删掉 $a_l$ 这个值后仍然包含一个 $a_l$，那么 $\operatorname{mex}$ 显然是不会变化的。那么我们只需要考虑删掉 $a_l$ 后 $r$ 与其前面元素所对应的区间不包含 $a_l$ 的情况。

分类讨论一下：

- 未删掉 $a_l$ 的区间 $\operatorname{mex}$ 小于等于 $a_l$，那么这个区间 $\operatorname{mex}$ 定然不会变化。
- 未删掉 $a_l$ 的区间 $\operatorname{mex}$ 大于 $a_l$，那么这个区间 $\operatorname{mex}$ 定然会变成 $a_l$。

上述讨论都是对于删掉 $a_l$ 后区间内不包含 $a_l$ 这个值所做的讨论。

之后我们发现随着 $r$ 的递增，区间 $\operatorname{mex}$ 一定是单调不减的，所以我们不妨预处理出当前位置 $l$ 的下一个 $a_l$ 出现的位置，对于这个位置的前一个一直到 $l$ 就是我们要进行更新的 $\operatorname{mex}$，由于 $\operatorname{mex}$ 单调不减这个性质，所以我们可以使用二分来解决，然后线段树区间修改即可。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pb(x) push_back(x)
#define mp(x,y) make_pair(x,y)
#define lowbit(x) (x&(-x))
#define ls (u<<1)
#define rs (u<<1|1)
#define pii pair<int,int>
#define all(v) v.begin(),v.end()
int read(){
    int k=0,f=1;
    char c=getchar();
    while(c<'0' || c>'9'){
        if(c=='-') f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9') k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(int x){
    if(x<0) putchar('-'),x=-x;
    if(x<10) putchar(x+'0');
    else write(x/10),putchar(x%10+'0');
}
const int N=3e5+10;
int a[N],mex[N],vis[N],nxt[N],nxtV[N];
struct SegMentTree{
    int val[N<<2],tag[N<<2];
    inline void pushup(int p){val[p]=val[p<<1]+val[p<<1|1];}
    inline void apply(int p,int l,int r,int k){
        val[p]=(r-l+1)*k;
        tag[p]=k;
    }
    inline void pushdown(int p,int l,int r){
        int mid=(l+r)>>1;
        if (tag[p]!=-1){
            apply(p<<1,l,mid,tag[p]);
            apply(p<<1|1,mid+1,r,tag[p]);
            tag[p]=-1;
        }
    }
    inline void build(int p,int l,int r){
        tag[p]=-1;
        if (l==r){val[p]=mex[l];return ;}
        int mid=(l+r)>>1;
        build(p<<1,l,mid);build(p<<1|1,mid+1,r);
        pushup(p);
    }
    inline int query(int p,int l,int r,int L,int R){
        if (L<=l && r<=R) return val[p];
        int mid=(l+r)>>1;
        pushdown(p,l,r);
        int res=0;
        if (L<=mid) res+=query(p<<1,l,mid,L,R);
        if (R>mid) res+=query(p<<1|1,mid+1,r,L,R);
        return res;
    }
    inline void update(int p,int l,int r,int L,int R,int k){
        if (L>R) return ;
        if (L<=l && r<=R){val[p]=(r-l+1)*k;tag[p]=k;return ;}
        int mid=(l+r)>>1;
        pushdown(p,l,r);
        if (L<=mid) update(p<<1,l,mid,L,R,k);
        if (R>mid) update(p<<1|1,mid+1,r,L,R,k);
        pushup(p);
    }
}tr;
void solve(){
    int n=read();
    for (int i=1;i<=n;i++) a[i]=read();
    int now=0;
    for (int i=1;i<=n;i++){
        vis[a[i]]=1;
        while (vis[now]) now++;
        mex[i]=now;
    }
    tr.build(1,1,n);
    for (int i=1;i<=n;i++) nxtV[a[i]]=n+1;
    for (int i=n;i>=1;i--){
        nxt[i]=nxtV[a[i]];nxtV[a[i]]=i;
    }
    int ans=0;
    for (int l=1;l<=n;l++){
        ans+=tr.query(1,1,n,l,n);
        int L=l,R=nxt[l]-1,pos=n+1;
        while (L<=R){
            int mid=(L+R)>>1;
            if (tr.query(1,1,n,mid,mid)>a[l]) pos=mid,R=mid-1;
            else L=mid+1;
        }
        tr.update(1,1,n,pos,nxt[l]-1,a[l]);
    }
    write(ans);
}
signed main(){
    int T=1;
    while (T--) solve();
    return 0;
}
```

---

### 题解 2：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：ygwlan（UID 747917）
- 发布时间：2026-08-10 19:49
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/b6cmhza8

### 前情提要
你以飞快的速度写完了 ABCDEF。  

你看了 G。  
你发现 G 你貌似会。  
你不摆了。你开想。
## 思路
啊。是这么个东西。  
$$\sum_{1\le l\le r\le n}\operatorname{mex}(a_l,\cdots,a_r)$$  
好传奇啊。  
不过我记得 $\operatorname{mex}$ 有单调性。  
也就是说在一个区间随便加数，区间 $\operatorname{mex}$ 值单调不减。  
啊貌似可以双指针状物。  
总之先固定 $l$。  

哦等会，我记得好像如果区间每缺少一个值，若区间只有一个值，$\operatorname{mex}'=\min\{\operatorname{mex},x\}$。  
哦这很好。  

我们可以暴力算出左端点 $l=1$ 右端点随便的值。  
我们可以枚举左端点然后算出每一个右端点对应的 $\operatorname{mex}$ 值。
对于左端点每一次加一，也就是缺少了左端点的值，即 $a_l$。  
那么我们可以查一下下一个值也为 $a_l$ 的位置 $r$。  
我们可以对右端点属于 $(l,r)$ 的 $\operatorname{mex}$ 值进行与 $a_l$ 取 $\min$ 操作。  
注意是开区间。  

这是好做的。  
[类似这个题](https://www.luogu.com.cn/problem/CF671C)，并根据我之前写的[题解](https://www.luogu.com.cn/article/ah1oscqs)，我们可以写出线段树二分或线段树**上**二分。  
等会这不是我之前模拟赛的题吗。  

我赢了！  

啊我要赢了吗？！  
```cpp
#include <bits/stdc++.h>
#define SACRIFICING using
#define THE namespace
#define ROOK std
SACRIFICING THE ROOK;
typedef long long ll;
int n;
int a[300009];
vector<int>de[300009];
bool vis[300009];
int sd[300009];
int lz[1200009];
struct node{
	int maxn;
    int minn;
	ll sum;
}tr[1200009];
inline void puup(int pos){
	tr[pos].maxn=max(tr[pos<<1].maxn,tr[pos<<1|1].maxn);
    tr[pos].minn=min(tr[pos<<1].minn,tr[pos<<1|1].minn);
	tr[pos].sum=tr[pos<<1].sum+tr[pos<<1|1].sum;
}
inline void pudo(int pos,int l,int r){
	if(lz[pos]!=-1){
		int mid=(l+r)>>1;
		lz[pos<<1]=lz[pos<<1|1]=lz[pos];
		tr[pos<<1].sum=1ll*(mid-l+1)*lz[pos];
		tr[pos<<1|1].sum=1ll*(r-mid)*lz[pos];
        tr[pos<<1].minn=tr[pos<<1|1].minn=tr[pos<<1].maxn=tr[pos<<1|1].maxn=lz[pos];
		lz[pos]=-1;
	}
}
inline void build(int pos,int l,int r){
	lz[pos]=-1;
    tr[pos].maxn=0;
    tr[pos].minn=400009;
	if(l>r)return ;
	if(l==r){
		tr[pos].maxn=tr[pos].minn=tr[pos].sum=sd[l];
		return ;
	}
	build(pos<<1,l,(l+r)>>1);
	build(pos<<1|1,(l+r)/2+1,r);
	puup(pos);
}
inline ll que(int pos,int l,int r,int sl,int sr){
	if(l>r||l>sr||r<sl)return 0;
	if(l>=sl&&r<=sr){
		return tr[pos].sum;
	}
	pudo(pos,l,r);
	return que(pos<<1,l,(l+r)>>1,sl,sr)+que(pos<<1|1,(l+r)/2+1,r,sl,sr);	
}
inline void upd(int pos,int l,int r,int sl,int sr,int k){
   // cout<<tr[pos].maxn<<' '<<l<<" "<<r<<'\n';
	if(l>r||l>sr||r<sl||tr[pos].maxn<=k)return ;
    
	if(l>=sl&&r<=sr&&tr[pos].minn>=k){
		tr[pos].maxn=tr[pos].minn=k;
		tr[pos].sum=1ll*(r-l+1)*k;
        //cout<<l<<' '<<r<<' '<<k<<'\n';
		lz[pos]=k;
		return ;
	}
	pudo(pos,l,r);
	upd(pos<<1,l,(l+r)>>1,sl,sr,k);
	upd(pos<<1|1,(l+r)/2+1,r,sl,sr,k);
	puup(pos);
}
ll ans=0;
int main(){
    scanf("%d",&n);
	for(int i=1;i<=n;i++){
        scanf("%d",&a[i]);
	}
	for(int i=n;i>=1;i--){
		de[a[i]].push_back(i); 
	}
	int curans=0;
	for(int i=1;i<=n;i++){
		vis[a[i]]=1;
		for(;curans<=n;curans++){
			if(!vis[curans])break;
		}
		sd[i]=curans;
	}
	build(1,1,n);
	ans+=tr[1].sum;
	for(int i=2;i<=n;i++){
		de[a[i-1]].pop_back();
		int kf;
		if(!de[a[i-1]].empty())kf=de[a[i-1]].back();
		else kf=n+1;
        //cout<<i<<' '<<kf<<' '<<a[i-1]<<'\n';
		upd(1,1,n,i,kf-1,a[i-1]);
		ans+=que(1,1,n,i,n);
	}
    printf("%lld",ans);
	return 0;
}
```
### 后记
少年，你醒了。  
想啥呢。  

你的 [F](https://www.luogu.com.cn/article/9vtw0lhc) 都因为猎奇错误而炸了。    
然后你没看 G。  

醒醒，孩子。  
你的那个模拟赛题目的题解代码正解也写错了。  

离黄 perf 最近的一次。  
离 AK 最近的一次。  

我想哭。
![](https://cdn.luogu.com.cn/upload/image_hosting/isifcg8b.png)  
啊。我的黄 perf——  
啊啊啊啊。（撒泼打滚） 

所以求赞我的 [C](https://www.luogu.com.cn/article/hi9jlvbs)[D](https://www.luogu.com.cn/article/rmhrdniw)[E](https://www.luogu.com.cn/article/ng07hhn6)[F](https://www.luogu.com.cn/article/9vtw0lhc)[G](https://www.luogu.com.cn/article/b6cmhza8) 题解。

---

### 题解 3：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：Shellchen（UID 935896）
- 发布时间：2026-08-10 15:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/6vndum0c

我们充分发挥联想能力：

做过 P13780 和 P9970 的应该都知道：定义一个区间 $[l,r]$ 为极小 $\textup{mex}$ 区间，当且仅当不存在 $l\le l'\le r'\le r$，使得 $\textup{mex}([l',r'])=\textup{mex}([l,r])$。则：极小 $\textup{mex}$ 区间最多只有 $2n$ 个。
:::info[证明]{open}
对于一个极小 $\textup{mex}$ 区间，不妨假设 $a_l>a_r$（$a_l=a_r$ 显然不是极小因为可以删去 $a_r$，$a_l<a_r$ 翻转整个序列即可）。

我们明显有 $\textup{mex}([l,r])>a_l>a_r$。再假设有一个极小 $\textup{mex}$ 区间 $[l,r']$ 满足 $r'>r$，则又有 $\textup{mex}([l,r'])\ge\textup{mex}([l,r])>a_l>a_{r'}$。则 $a_{r'}$ 一定在 $[l,r]$ 出现过。于是对于每个 $l$，只有一个 $r$ 满足是极小 $\textup{mex}$ 区间。所以 $a_l>a_r$ 的极小 $\textup{mex}$ 区间最多 $n$ 个，$a_l<a_r$ 的同理也最多 $n$ 个，总共 $2n$ 个。
:::
接下来考虑怎么算出所有的极小 $\textup{mex}$ 区间。注意到：一个 $\textup{mex}$ 为 $x$ 的极小 $\textup{mex}$ 区间，加上一个 $x$ 就能变成 $\textup{mex}$ 更大的区间。

考虑这么一个做法：

- 对于长度为 $1$ 的区间，如果为 $0$ 则为 $\textup{mex}$ 为 $1$ 的极小 $\textup{mex}$ 区间，否则为 $\textup{mex}$ 为 $0$ 的极小 $\textup{mex}$ 区间。
- 遍历所有 $x$：
  - 遍历 $\textup{mex}$ 为 $x-1$ 的所有极小 $\textup{mex}$ 区间，找到距离左端点最近且在其左边的 $x$，以及距离右端点最近且在其右边的 $x$，扩展区间到该位置，并将其记录为对应 $\textup{mex}$ 的 $\textup{mex}$ 区间。
  - 对 $\textup{mex}$ 为 $x$ 的区间求极小。

这里需要用到在线 $O(\log n)$ 区间 $\textup{mex}$，可以用主席树求，可以参考 P4137 的题解，这里不再赘述。

又有显然的结论：一个区间的 $\textup{mex}$ 等于它包含的极小 $\textup{mex}$ 区间中最大的 $\textup{mex}$。

于是考虑扫描线，把所有的极小 $\textup{mex}$ 区间按右端点排序，插入一个区间相当于将 $[1,l]$ 对该区间的 $\textup{mex}$ 取 $\max$，查询时全局和即可。由于 $r$ 固定时，$\textup{mex}$ 是单调的，因此这个操作相当于区间赋值，可以线段树上二分找到这个区间。做完了。

复杂度 $O(n \log n)$。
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
#define pb emplace_back
const int N=3e5+10,mod=998244353;
int a[N],n,q;
vector<int>vec[N];
vector<pii>g[N];
int pre(vector<int>& v,int x)
{
	auto p=upper_bound(v.begin(),v.end(),x);
	if(p!=v.begin()) return *(--p);
	return -1;
}
int nxt(vector<int>& v,int x)
{
	auto p=lower_bound(v.begin(),v.end(),x);
	if(p!=v.end()) return *p;
	return -1;
}
struct persgt
{
	struct node
	{
		int ls,rs;
		int sum;
	}tr[N<<5];
	int rt[N],tot;
	int& operator[](int x){return rt[x];}
	int copy(int u)
	{
		tr[++tot]=tr[u];
		return tot;
	}
	void pushup(int u)
	{
		tr[u].sum=min(tr[tr[u].ls].sum,tr[tr[u].rs].sum);
	}
	void modify(int& u,int v,int l,int r,int p,int x)
	{
		u=copy(v);
		if(l==r)
		{
			tr[u].sum=x;
			return;
		}
		int mid=l+r>>1;
		if(p<=mid) modify(tr[u].ls,tr[v].ls,l,mid,p,x);
		else modify(tr[u].rs,tr[v].rs,mid+1,r,p,x);
		pushup(u);
	}
	int query(int u,int l,int r,int x)
	{
		if(l==r) return l;
		int mid=l+r>>1;
		if(tr[tr[u].ls].sum<x) return query(tr[u].ls,l,mid,x);
		else return query(tr[u].rs,mid+1,r,x);
	}
}tr;
struct sgt
{
	struct node
	{
		int sum,mn,tag;
	}tr[N<<2];
	void pushup(int u)
	{
		tr[u].sum=tr[u*2].sum+tr[u*2+1].sum;
		tr[u].mn=min(tr[u*2].mn,tr[u*2+1].mn);
	}
	void pd(int u,int l,int r)
	{
		if(tr[u].tag==0) return;
		int mid=l+r>>1;
		tr[u*2].tag=tr[u*2].mn=tr[u].tag;
		tr[u*2].sum=(mid-l+1)*tr[u].tag;
		tr[u*2+1].tag=tr[u*2+1].mn=tr[u].tag;
		tr[u*2+1].sum=(r-mid)*tr[u].tag;
		tr[u].tag=0;
	}
	int find(int u,int l,int r,int x)
	{
		if(tr[u].mn>x) return r+1;
		if(l==r) return l;
		pd(u,l,r);
		int mid=l+r>>1;
		if(tr[u*2].mn<=x) return find(u*2,l,mid,x);
		else return find(u*2+1,mid+1,r,x);
	}
	void modify(int u,int l,int r,int L,int R,int x)
	{
		if(L<=l&&r<=R)
		{
			tr[u].tag=tr[u].mn=x;
			tr[u].sum=(r-l+1)*x;
			return;
		}
		pd(u,l,r);
		int mid=l+r>>1;
		if(L<=mid) modify(u*2,l,mid,L,R,x);
		if(R>mid) modify(u*2+1,mid+1,r,L,R,x);
		pushup(u);
	}
}tr2;
vector<pii>ms[N];
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		vec[a[i]].pb(i);
		tr.modify(tr[i],tr[i-1],0,n,a[i],i); 
	}
	for(int i=1;i<=n;i++)
	{
		if(a[i]) g[0].pb(i,i);
		else g[1].pb(i,i);
	}
	for(int i=1;i<=n;i++)
	{
		for(auto v:g[i-1])
		{
			int l=v.fi,r=v.se;
			int pl=pre(vec[i-1],l),pr=nxt(vec[i-1],r);
			if(pl!=-1) g[tr.query(tr[r],0,n,pl)].pb(pl,r);
			if(pr!=-1) g[tr.query(tr[pr],0,n,l)].pb(l,pr);
		}
		sort(g[i].begin(),g[i].end(),[](pii x,pii y){return x.fi!=y.fi?x.fi>y.fi:x.se<y.se;});
		vector<pii>t;
		int ls=1e18;
		for(auto v:g[i])
		{
			if(ls>v.se) t.pb(v);
			ls=min(ls,v.se);
		}
		g[i]=move(t);
	}
	for(int i=1;i<=n;i++) for(auto v:g[i]) ms[v.se].pb(v.fi,i);
	int ans=0;
	for(int i=1;i<=n;i++)
	{
		for(auto v:ms[i])
		{
			int p=tr2.find(1,1,n,v.se);
			if(p>v.fi) continue;
			tr2.modify(1,1,n,p,v.fi,v.se);
		}
		ans+=tr2.tr[1].sum;
	}
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：__pyx__（UID 991302）
- 发布时间：2026-08-10 08:30
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/m7wb4mz2

abc 依旧原题大战。

全局所有子区间的答案的和，考虑扫描线。

考虑到 mex 的性质，删数容易但是加数困难，选择在一开始预处理出每一个 $r$ 到 $1$ 的答案，再往右做扫描线，同时维护这个答案的区间和。

发现这个就是乐子。删除集合中一个元素 $x$，如果是最后一个这种元素，需要 $\text{mex} = \min(\text{mex},x)$，否则不做任何操作。于是预处理出每个元素下一个和他相等的数的位置 $las$，删除 $a_i$，即维护的答案序列在 $[i+1,las_i-1]$ 范围内 chkmin。

区间 chkmin 与区间和，吉司机线段树模板，复杂度 $O(n \log n)$。


::::success[code]
```
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define inf -2000000000
#define mod 998244353
using namespace std;
inline int read(){
	int x=0,f=1;char ch=getchar();
	for(;ch<'0'||ch>'9';ch=getchar())if(ch=='-')f=-1;
	for(;ch>='0'&&ch<='9';ch=getchar())x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}


int a[500010];
int v[500010];
int p[500010];
int n,q;
struct STB{
	long long s[2000010];
	int mxa[2000010],mxb[2000010],se[2000010],tag1[2000010],tag2[2000010],tag3[2000010],tag4[2000010];
	int cnt[2000010];
	inline int ls(int x){return (x<<1);}
	inline int rs(int x){return (x<<1)|1;}
	inline void pushup(int x){
		int l=ls(x),r=rs(x);
		s[x]=s[l]+s[r],mxa[x]=max(mxa[l],mxa[r]),mxb[x]=max(mxb[l],mxb[r]);
		if(mxa[l]==mxa[r])se[x]=max(se[l],se[r]),cnt[x]=cnt[l]+cnt[r];
		if(mxa[l]<mxa[r])se[x]=max(se[r],mxa[l]),cnt[x]=cnt[r];
		if(mxa[l]>mxa[r])se[x]=max(se[l],mxa[r]),cnt[x]=cnt[l];
	}
	inline void build(int x,int l,int r){
		if(l==r){
			s[x]=mxa[x]=mxb[x]=p[l];
			se[x]=inf,cnt[x]=1;
			return ;
		}
		int mid=(l+r)>>1;
		build(ls(x),l,mid);build(rs(x),mid+1,r);
		pushup(x);
	}
	inline void change(int x,int k1,int k2,int k3,int k4,int l,int r){
		s[x]+=1ll*k1*cnt[x]+1ll*k3*(r-l+1-cnt[x]);
		mxb[x]=max(mxb[x],mxa[x]+k2);
		mxa[x]+=k1;
		if(se[x]!=inf)se[x]+=k3;
		tag2[x]=max(tag1[x]+k2,tag2[x]),tag1[x]+=k1;
		tag4[x]=max(tag3[x]+k4,tag4[x]),tag3[x]+=k3;
	}
	inline void pushdown(int x,int l,int r){
		int mid=(l+r)>>1;
		int mx=max(mxa[ls(x)],mxa[rs(x)]);
		if(mx==mxa[ls(x)])change(ls(x),tag1[x],tag2[x],tag3[x],tag4[x],l,mid);
		else change(ls(x),tag3[x],tag4[x],tag3[x],tag4[x],l,mid);
		if(mx==mxa[rs(x)])change(rs(x),tag1[x],tag2[x],tag3[x],tag4[x],mid+1,r);
		else change(rs(x),tag3[x],tag4[x],tag3[x],tag4[x],mid+1,r);
		tag1[x]=0,tag2[x]=0,tag3[x]=0,tag4[x]=0;
	}
	inline long long qsum(int x,int l,int r,int ql,int qr){
		if(ql>r||qr<l)return 0;
		if(ql<=l&&r<=qr)return s[x];
		pushdown(x,l,r);
		int mid=(l+r)>>1;
		return qsum(ls(x),l,mid,ql,qr)+qsum(rs(x),mid+1,r,ql,qr);
	}
	inline void chkn(int x,int l,int r,int ql,int qr,int k){
		if(ql>r||qr<l||k>=mxa[x])return ;
		if(ql<=l&&r<=qr&&se[x]<k){
			int r=mxa[x]-k;
			s[x]-=1ll*cnt[x]*r;
			mxa[x]=k,tag1[x]-=r;
			return ;
		}
		pushdown(x,l,r);
		int mid=(l+r)>>1;
		chkn(ls(x),l,mid,ql,qr,k);chkn(rs(x),mid+1,r,ql,qr,k);
		pushup(x);
	}
}T;

int ans=0;
int las[500010];

signed main(){
	
	n=read();
	for(int i=1;i<=n;i++)a[i]=read();
	int as=0;
	for(int i=1;i<=n;i++){
		v[a[i]]=1;
		while(v[as])as++;
		p[i]=as;
	}
	for(int i=0;i<=n;i++)v[i]=n+1;
	for(int i=n;i>=1;i--){
		las[i]=v[a[i]];
		v[a[i]]=i;
	}
	T.build(1,1,n);
	for(int i=1;i<=n;i++){
		ans+=T.qsum(1,1,n,i,n);
		T.chkn(1,1,n,i,las[i]-1,a[i]);
	}
	cout<<ans<<'\n';
	return 0;
}


```
::::

---

### 题解 5：AT_abc470_g 题解

- 作者：Guizy（UID 604906）
- 发布时间：2026-08-10 19:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/thylq7zw

> 求子区间 mex 之和。要求做到 $O(n\log n)$。

考虑记 $f_{i,j}$ 表示 $[i,j]$ 的 mex。考虑暴力 $O(n)$ 求出 $i=1$ 时的情况之后怎么拓展到 $i=2$。

我们发现，唯一的区别就是没有了 $a_1$。它对于 $f$ 的影响是，对于 $f_{1,j}>a_1$ 且 $[2,j]$ 内没有 $a_1$，$f_{1,j}$ 会变为 $a_1-1$。

并且这个 $f$ 肯定是递增的，所以我们只需要找到第一个 $f_j>a_1$ 的位置（二分），然后一直到 $nxt_{a_1}$，将这个区间的数改为 $a_1-1$。

对于 $i$ 更大的情况同理。每次二分和线段树都是 $\log$ 的。总时间复杂度 $O(n\log n)$。

---

### 题解 6：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：xz001（UID 674967）
- 发布时间：2026-08-10 18:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ugkuemar

我们考虑计算对于 $i\in [0,n-1]$，$mex>i$ 的区间数量，显然其和就是答案。

我们发现包含每个点的区间都是一个 $x\in [1,i],y\in [i,n]$ 的矩阵，我们可以每次把 $a_x=i$ 的区间加入，被目前所有 $i$ 的矩阵包含过的点所代表的区间就是合法的，注意到这些区间都是贴着右上角的，因此我们可以考虑维护对于每个 $y$ 维护目前覆盖到它的最小的 $x$，问题就变成了区间取 $\min$，全局和，吉斯机线段树即可。

```cpp
#include <bits/stdc++.h>

#define int long long
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)

using namespace std;

const int N = 5e5 + 5;

int n, m, a[N];

struct mat {
	int a00, a01, a11;
	inline void mul (const mat &b) {
		a01 = max(a00 + b.a01, a01 + b.a11);
		a00 += b.a00;
		a11 += b.a11;
		return;
	}
	inline void Mul (const mat &b) {
		a01 = max(a00 + b.a01, a01 + b.a11);
		a00 += b.a00;
		return;
	}
};

struct node {
	int l, r, m1, m2, cnt, add1, add2;
	int sum;
	mat a, add, tag;
	bool f1, f2;
};

node t[4 * N];

inline void push_up (const int p) {
	t[p].sum = t[ls(p)].sum + t[rs(p)].sum;
	t[p].m1 = max(t[ls(p)].m1, t[rs(p)].m1);
	t[p].m2 = max(t[ls(p)].m2, t[rs(p)].m2);
	if (t[p].m1 != t[ls(p)].m1) t[p].m2 = max(t[p].m2, t[ls(p)].m1);
	if (t[p].m1 != t[rs(p)].m1) t[p].m2 = max(t[p].m2, t[rs(p)].m1);
	t[p].cnt = 0;
	if (t[p].m1 == t[ls(p)].m1) t[p].cnt += t[ls(p)].cnt;
	if (t[p].m1 == t[rs(p)].m1) t[p].cnt += t[rs(p)].cnt;
	t[p].a.a00 = max(t[ls(p)].a.a00, t[rs(p)].a.a00);
	t[p].a.a01 = max(t[ls(p)].a.a01, t[rs(p)].a.a01); 
	return;
}

inline void build (const int l, const int r, const int p) {
	t[p].l = l, t[p].r = r;
	if (l == r) {
		t[p].sum = t[p].m1 = 1e9;
		t[p].m2 = -2e9;
		t[p].cnt = 1;
		t[p].a.a00 = t[p].a.a01 = 1e9;
		t[p].a.a11 = -2e9;
		return;
	}
	const int mid = (l + r) >> 1;
	build (l, mid, ls(p));
	build (mid + 1, r, rs(p));
	push_up(p);
	return; 
}

inline void lazy_tag1 (const int p, const int d) {
	t[p].sum += 1ll * (t[p].r - t[p].l + 1) * d;
	t[p].m1  += d;
	t[p].m2  += d;
	t[p].add1 += d;
	return;
} 

inline void lazy_tag2 (const int p, const int d) {
	t[p].sum += 1ll * t[p].cnt * d;
	t[p].m1  += d;
	t[p].add2 += d;
	return;
}

inline void lazy_tag3 (const int p, const mat &now) {
	if (t[p].f1) t[p].add.mul(now);
	else t[p].add = now, t[p].f1 = true;
	return;
}

inline void lazy_tag4 (const int p, const mat &now) {
	if (t[p].f2) t[p].tag.mul(now);
	else t[p].tag = now, t[p].f2 = true;
	return;
}

inline void push_down (const int p) {
    if (t[p].add1) {
    	lazy_tag1 (ls(p), t[p].add1);
	    lazy_tag1 (rs(p), t[p].add1);
	    t[p].add1 = 0;
	}
    const int mx = max(t[ls(p)].m1, t[rs(p)].m1);
    if (t[ls(p)].m1 == mx) {
		if (t[p].f1) {
			t[ls(p)].a.Mul(t[p].add); 
			lazy_tag3 (ls(p), t[p].add);
			if (t[p].f2) {
				lazy_tag4 (ls(p), t[p].tag);
			}
		} else if (t[p].f2) {
			lazy_tag4 (ls(p), t[p].tag);
		}
	} else {
		if (t[p].f2) {
			t[ls(p)].a.Mul(t[p].tag); 
			lazy_tag3 (ls(p), t[p].tag);
			lazy_tag4 (ls(p), t[p].tag);
		}
	}
	if (t[rs(p)].m1 == mx) {
		if (t[p].f1) {
			t[rs(p)].a.Mul(t[p].add); 
			lazy_tag3 (rs(p), t[p].add);
			if (t[p].f2) {
				lazy_tag4 (rs(p), t[p].tag);
			}
		} else if (t[p].f2) {
			lazy_tag4 (rs(p), t[p].tag);
		}
	} else {
		if (t[p].f2) {
			t[rs(p)].a.Mul(t[p].tag); 
			lazy_tag3 (rs(p), t[p].tag);
			lazy_tag4 (rs(p), t[p].tag);
		}
	}
	t[p].f1 = t[p].f2 = false;
	if (t[p].add2) {
		if (t[ls(p)].m1 == mx) lazy_tag2 (ls(p), t[p].add2);
		if (t[rs(p)].m1 == mx) lazy_tag2 (rs(p), t[p].add2);
		t[p].add2 = 0; 
	} 
	return;
}

inline void update (const int l, const int r, const int p, const int d) {
	if (l <= t[p].l && t[p].r <= r) {
	    mat now;
		now.a00 = now.a01 = d;
		now.a11 = 0;
		t[p].a.Mul(now);
		lazy_tag3 (p, now); 
		lazy_tag4 (p, now);
		lazy_tag1 (p, d);
		return;
	}
	push_down(p);
	const int mid = (t[p].l + t[p].r) >> 1;
	if (l <= mid) update (l, r, ls(p), d);
	if (r >  mid) update (l, r, rs(p), d);
	push_up(p);
	return; 
}

inline void modify (const int l, const int r, const int p, const int d) {
	if (t[p].m1 <= d) return;
	if (l <= t[p].l && t[p].r <= r && t[p].m2 < d) {
	    mat now;
		now.a00 = now.a01 = d - t[p].m1;
		now.a11 = 0;
		t[p].a.Mul(now);
		lazy_tag3 (p, now); 
		lazy_tag2 (p, d - t[p].m1);
		return;
	}
	push_down(p);
	const int mid = (t[p].l + t[p].r) >> 1;
	if (l <= mid) modify (l, r, ls(p), d);
	if (r >  mid) modify (l, r, rs(p), d);
	push_up(p);
	return; 
}

inline int query1 (const int l, const int r, const int p) {
	if (l <= t[p].l && t[p].r <= r) return t[p].sum;
	push_down(p);
	const int mid = (t[p].l + t[p].r) >> 1;
	if (l <= mid && r > mid) return query1 (l, r, ls(p)) + query1 (l, r, rs(p));
	if (l <= mid) return query1 (l, r, ls(p));
	return query1 (l, r, rs(p));
}

inline int query2 (const int l, const int r, const int p) {
	if (l <= t[p].l && t[p].r <= r) return t[p].m1;
	push_down(p);
	const int mid = (t[p].l + t[p].r) >> 1;
	if (l <= mid && r > mid) return max(query2 (l, r, ls(p)), query2 (l, r, rs(p)));
	if (l <= mid) return query2 (l, r, ls(p));
	return query2 (l, r, rs(p));
}

inline int query3 (const int l, const int r, const int p) {
	if (l <= t[p].l && t[p].r <= r) return t[p].a.a01;
	push_down(p);
	const int mid = (t[p].l + t[p].r) >> 1;
	if (l <= mid && r > mid) return max(query3 (l, r, ls(p)), query3 (l, r, rs(p)));
	if (l <= mid) return query3 (l, r, ls(p));
	return query3 (l, r, rs(p));
}

vector <int> g[N];

signed main() {
	ios :: sync_with_stdio(0), cin.tie(0), cout.tie(0);
	
	cin >> n;
	for (int i = 1; i <= n; ++ i ) cin >> a[i], g[a[i]].push_back(i);
	build(1, n, 1);
	int res = 0;
	for (int i = 0; i < n; ++ i ) {
		if (!g[i].size()) break;
		g[i].push_back(n + 1);
		if (g[i][0] > 1) {
			modify(1, g[i][0] - 1, 1, 0);
		//	cout << 1 << ' ' << g[i][0] - 1 << endl;
		} 
		for (int j = 0; j + 1 < (int)g[i].size(); ++ j ) {
			int l = g[i][j], r = g[i][j + 1] - 1;
			modify(l, r, 1, l);
		//	cout << l << ' ' << r << endl;
		}//cout << endl;
		//cout << t[1].sum << endl; 
		res += t[1].sum;
	}
	cout << res << '\n';
	
	return 0; 
}
```

---

### 题解 7：AT_abc470_g [ABC470G] ΣШX 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2026-08-10 14:08
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/i6un29cr

# AT_abc470_g [ABC470G] ΣШX 题解

第一次切 G 祭。提供搞笑做法。

[题目传送门](https://www.luogu.com.cn/problem/AT_abc470_g)。

## 题意

求区间 $\mathrm{mex}$ 和。

## 思路

考虑 $\mathrm{mex}$ 是补集的 $\min$。考虑从后往前扫描 $r$，维护一个序列，$a_l$ 表示 $l\sim r$ 的答案。

考虑 $r$ 往前一位，就是删一个数，相当于往补集里面加一个数。

所以你直接考虑区间取 $\min$，区间求和即可。

拍一个吉司机线段树就没了，复杂度是吉司机的复杂度，我也不知道是单 $\log$ 还是双 $\log$。

要维护当前颜色上一个出现的位置在哪，因为你发现是区间取 $\min$，不是前缀。

## AC 代码

很长一段，因为我直接复制的最假女选手的代码。

:::info[code]

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
int in()
{
	int k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x<10)putchar(x+'0');
	else out(x/10),putchar(x%10+'0');
}
const int N=3e5+10,inf=1e9;
int a[N];
struct Seg
{
	struct node
	{
		int l,r,sum;
		int min0,min1,mincnt;
		int max0,max1,maxcnt;
		int add,minn,maxx;
		node(){min0=min1=minn=inf,max0=max1=maxx=-inf;}
	}tr[N<<2];
	#define lc (x<<1)
	#define rc (x<<1|1)
	void ass(int &x0,int &x1,int &cntx,
			int lx,int cntlx,
			int rx,int cntrx,
			int tmp[],int op)
	{
		if(op==1)sort(tmp,tmp+4,less<int>());
		else sort(tmp,tmp+4,greater<int>());
		unique(tmp,tmp+4);
		x0=tmp[0],x1=tmp[1],cntx=0;
		if(tmp[0]==tmp[1])x1=op*inf;
		if(x0==lx)cntx+=cntlx;
		if(x0==rx)cntx+=cntrx;
	}
	void pushup(int x)
	{
		tr[x].sum=tr[lc].sum+tr[rc].sum;
		int tmp1[]={tr[lc].min0,tr[lc].min1,tr[rc].min0,tr[rc].min1};
		ass(tr[x].min0,tr[x].min1,tr[x].mincnt,
			tr[lc].min0,tr[lc].mincnt,
			tr[rc].min0,tr[rc].mincnt,
			tmp1,1);
		int tmp2[]={tr[lc].max0,tr[lc].max1,tr[rc].max0,tr[rc].max1};
		ass(tr[x].max0,tr[x].max1,tr[x].maxcnt,
			tr[lc].max0,tr[lc].maxcnt,
			tr[rc].max0,tr[rc].maxcnt,
			tmp2,-1);
	}
	void pushadd(int x,int tag)
	{
		tr[x].sum+=tag*(tr[x].r-tr[x].l+1);
		if(tr[x].min0!=inf)tr[x].min0+=tag;
		if(tr[x].min1!=inf)tr[x].min1+=tag;
		if(tr[x].max0!=-inf)tr[x].max0+=tag;
		if(tr[x].max1!=-inf)tr[x].max1+=tag;
		tr[x].add+=tag;
		if(tr[x].minn!=inf)tr[x].minn+=tag;
		if(tr[x].maxx!=-inf)tr[x].maxx+=tag;
	}
	void pushmin(int x,int tag)
	{
		if(tr[x].max0<=tag)return;
		tr[x].sum+=(tag-tr[x].max0)*tr[x].maxcnt;
		if(tr[x].min0==tr[x].max0)tr[x].min0=tag;
		if(tr[x].min1==tr[x].max0)tr[x].min1=tag;
		tr[x].max0=tag;
		tr[x].minn=min(tr[x].minn,tag);
		tr[x].maxx=min(tr[x].maxx,tag);
	}
	void pushmax(int x,int tag)
	{
		if(tr[x].min0>=tag)return;
		tr[x].sum+=(tag-tr[x].min0)*tr[x].mincnt;
		if(tr[x].max0==tr[x].min0)tr[x].max0=tag;
		if(tr[x].max1==tr[x].min0)tr[x].max1=tag;
		tr[x].min0=tag;
		tr[x].minn=max(tr[x].minn,tag);
		tr[x].maxx=max(tr[x].maxx,tag);
	}
	void pushdown(int x)
	{
		if(tr[x].add)pushadd(lc,tr[x].add),pushadd(rc,tr[x].add),tr[x].add=0;
		if(tr[x].minn!=inf)pushmin(lc,tr[x].minn),pushmin(rc,tr[x].minn),tr[x].minn=inf;
		if(tr[x].maxx!=-inf)pushmax(lc,tr[x].maxx),pushmax(rc,tr[x].maxx),tr[x].maxx=-inf;
	}
	void build(int x,int l,int r)
	{
		tr[x].l=l,tr[x].r=r;
		if(l==r)
		{
			tr[x].sum=tr[x].min0=tr[x].max0=a[l];
			tr[x].mincnt=tr[x].maxcnt=1;
			return;
		}
		int mid=(l+r)>>1;
		build(lc,l,mid),build(rc,mid+1,r),pushup(x);
	}
	void modifyadd(int x,int l,int r,int v)
	{
		if(tr[x].l>=l&&tr[x].r<=r)return pushadd(x,v);
		int mid=(tr[x].l+tr[x].r)>>1;pushdown(x);
		if(l<=mid)modifyadd(lc,l,r,v);
		if(r>mid)modifyadd(rc,l,r,v);
		pushup(x);
	}
	void modifymin(int x,int l,int r,int v)
	{
		if(tr[x].max0<=v)return;
		if(tr[x].l>=l&&tr[x].r<=r&&tr[x].max1<v)return pushmin(x,v);
		int mid=(tr[x].l+tr[x].r)>>1;pushdown(x);
		if(l<=mid)modifymin(lc,l,r,v);
		if(r>mid)modifymin(rc,l,r,v);
		pushup(x);
	}
	void modifymax(int x,int l,int r,int v)
	{
		if(tr[x].min0>=v)return;
		if(tr[x].l>=l&&tr[x].r<=r&&tr[x].min1>v)return pushmax(x,v);
		int mid=(tr[x].l+tr[x].r)>>1;pushdown(x);
		if(l<=mid)modifymax(lc,l,r,v);
		if(r>mid)modifymax(rc,l,r,v);
		pushup(x);
	}
	int querysum(int x,int l,int r)
	{
		if(tr[x].l>=l&&tr[x].r<=r)return tr[x].sum;
		int mid=(tr[x].l+tr[x].r)>>1,ans=0;pushdown(x);
		if(l<=mid)ans+=querysum(lc,l,r);
		if(r>mid)ans+=querysum(rc,l,r);
		return ans;
	}
	int querymin(int x,int l,int r)
	{
		if(tr[x].l>=l&&tr[x].r<=r)return tr[x].min0;
		int mid=(tr[x].l+tr[x].r)>>1,ans=inf;pushdown(x);
		if(l<=mid)ans=min(ans,querymin(lc,l,r));
		if(r>mid)ans=min(ans,querymin(rc,l,r));
		return ans;
	}
	int querymax(int x,int l,int r)
	{
		if(tr[x].l>=l&&tr[x].r<=r)return tr[x].max0;
		int mid=(tr[x].l+tr[x].r)>>1,ans=-inf;pushdown(x);
		if(l<=mid)ans=max(ans,querymax(lc,l,r));
		if(r>mid)ans=max(ans,querymax(rc,l,r));
		return ans;
	}
}T;
int b[N],las[N],cur[N];
int vis[N];
signed main()
{
	int n=in(),res=0;
	for(int i=1;i<=n;i++)b[i]=in(),vis[b[i]]++,las[i]=cur[b[i]],cur[b[i]]=i;
	for(int i=0;;i++)
		if(!vis[i]){res=i;break;}
	a[1]=res;
	for(int i=2;i<=n;i++)
	{
		if(--vis[b[i-1]]==0)res=min(res,b[i-1]);
		a[i]=res;
	}
	T.build(1,1,n);
//	for(int i=1;i<=n;i++)cerr<<T.querysum(1,i,i)<<" ";cerr<<" #\n";
	int sum=T.querysum(1,1,n);
	for(int i=n;i>1;i--)
	{
		T.modifymin(1,las[i]+1,i-1,b[i]);
		sum+=T.querysum(1,1,i-1);
//		for(int i=1;i<=n;i++)cerr<<T.querysum(1,i,i)<<" ";cerr<<" #\n";
	}
	out(sum);
	return 0;
}
```

:::

---

### 题解 8：I Hate ARC

- 作者：Tomwsc（UID 1418967）
- 发布时间：2026-08-10 15:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lndu2dvm

arc 太难了。abc 真简单。

从左往右扫描线，用一棵权值线段树维护每种数最后出现的位置。

考虑扫到点 $i$ 时的答案。如果 $[j, i]$ 这段区间答案为 $k$，则说明 $[0, k)$ 中的数在线段树上的值均 $\ge j$ 且 $k$ 在线段树上的值 $<j$。

我们设线段树维护的每个数 $i$ 出现的最后位置为 $p_i$。则 $p$ 中有贡献的值的一定形如单调递减子序列。对于 $i$ 的贡献，记 $j<i,p_j>p_i$ 且 $\forall k\in(j, i),p_k>p_j$，那么显然 $i$ 对答案的贡献便是 $i\times (p_j-p_i)$。

考虑到需要维护的东西是单调递减序列。于是直接楼房重建即可。

时间复杂度两只老哥。

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using uint = unsigned int;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

#define fi first
#define se second

#define rep(i, j, k) for (int i = (j); i < (k); i++)
#define rrep(i, j, k) for (int i = (j); i > (k); i--)
#define _rep(i, j, k, l) for (int i = (j); i < k; i += l)
#define _rrep(i, j, k, l) for (int i = (j); i > k; i -= l)
#define __rep(i, j, k) for (int i = (j); i <= (k); i++)
#define __rrep(i, j, k) for (int i = (j); i >= (k); i--)
#define ___rep(i, j, k, l) for (int i = (j); i <= k; i += l)
#define ___rrep(i, j, k, l) for (int i = (j); i >= k; i -= l) 

constexpr ll inf = (1ll << 62);
constexpr int N = 3e5 + 10;

template <typename T> void chkmax(T& a, T b) { a = max(a, b); }
template <typename T> void chkmin(T& a, T b) { a = min(a, b); }

int n, a[N], minn[N << 2];
ll tree[N << 2];

ll calc(int l, int r, int k, int p) {
	if (minn[p] >= k) return 0ll;
	if (l == r) return 1ll * l * (k - minn[p]);
	int mid = l + r >> 1;
	if (minn[p << 1] < k) return calc(l, mid, k, p << 1) + tree[p] - tree[p << 1];
	return calc(mid + 1, r, k, p << 1 | 1);
}

void pushup(int l, int r, int p) {
	int mid = l + r >> 1;
	minn[p] = min(minn[p << 1], minn[p << 1 | 1]);
	tree[p] = tree[p << 1] + calc(mid + 1, r, minn[p << 1], p << 1 | 1);
}

void build(int l, int r, int p) {
	if (l == r) {
		minn[p] = -1;
		return;
	}
	int mid = l + r >> 1;
	build(l, mid, p << 1);
	build(mid + 1, r, p << 1 | 1);
	pushup(l, r, p);
}

void update(int l, int r, int x, int k, int p) {
	if (l == r) {
		tree[p] = 0;
		minn[p] = k;
		return;
	}
	int mid = l + r >> 1;
	if (x <= mid) update(l, mid, x, k, p << 1);
	else update(mid + 1, r, x, k, p << 1 | 1);
	pushup(l, r, p);
}

void solve() {
	cin >> n;
	rep(i, 0, n) {
		cin >> a[i];
	}
	build(0, n, 1);
	ll ans = 0;
	rep(i, 0, n) {
		if (a[i] <= n) {
			update(0, n, a[i], i, 1);
		}
		ans += tree[1];
	}
	cout << ans << "\n";
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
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

### 题解 9：ABC470G 唐诗题解

- 作者：mysterys（UID 659165）
- 发布时间：2026-08-09 21:53
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rffnf454

你说得对，但是我场上会这个后没写完。

首先，有个东西叫做极短 $\operatorname{mex} $  区间。

对于任意区间 $[l, r]$，其 $\operatorname{mex}$ 等于所有被包含的极短 $\operatorname{mex}$ 区间的 $\operatorname{mex}$ 最大值。

我们可以先预处理所有极短 $\operatorname{mex}$ 区间，然后考虑如何计算答案。

应该有扫描线矩形并做法，但是我没细想。

下面介绍另一种做法：

考虑对右端点扫描线，每次在右端点加入一个极短 $\operatorname{mex}$ 区间 $[l,r]$，考虑它对答案的影响：所有左端点在 $l$ 左侧的区间且原本 $\operatorname{mex}$ 比现在加入的 $\operatorname{mex}$ 小的区间，答案都变为$\operatorname{mex}$，所以相当于一个前缀 chechkmax。所以我们扫描线，然后用吉司机线段树维护前缀 chechkmax 和区间求和即可。

:::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define FILE(x) freopen(x".in","r",stdin); freopen(x".out","w",stdout);
#define ll long long
#define pii pair<int, int>
#define mk make_pair
#define fi first
#define se second
const int N = 3e5 + 5, inf = 1e9;
vector<pii>g[N], add[N];
vector<int>pos[N];
int n, a[N], rt[N];
int cnt;
namespace T{
	#define ls(u) (t[u].l)
	#define rs(u) (t[u].r)
	struct node{
		int l, r, v;
	}t[N * 25];
	inline void up(int u){ 
		t[u].v = min(t[ls(u)].v, t[rs(u)].v);
	}
	inline void upd(int& u, int pre, int l, int r, int k, int v){
		t[u = ++cnt] = t[pre]; 
		if(l == r) return t[u].v = v, void();
		int mid = (l + r) >> 1;
		k <= mid ? upd(ls(u), ls(pre), l, mid, k, v) : upd(rs(u), rs(pre), mid + 1, r, k, v);
		up(u);
	}
	inline int ask(int u, int l, int r, int k){
		if(l == r) return l;
		int mid = (l + r) >> 1;
		return t[ls(u)].v < k ? ask(ls(u), l, mid, k) : ask(rs(u), mid + 1, r, k);
	}
	#undef ls
	#undef rs
}
inline int mex(int l, int r){ return T::ask(rt[r], 0, n, l); }
inline int get_pre(int x, int id){
	auto it = lower_bound(pos[id].begin(), pos[id].end(), x);
	return it == pos[id].begin() ? 0 : *prev(it);
}
inline int get_nxt(int x, int id){
	auto it = upper_bound(pos[id].begin(), pos[id].end(), x);
	return it == pos[id].end() ? n + 1  : *it;
}
namespace SGT{
	#define ls (u << 1)
	#define rs (u << 1 | 1)
	struct node{
		int mn, se, cnt, lzy;
		ll sum;
	}t[N << 2];
	inline void up(int u){
		t[u].sum = t[ls].sum + t[rs].sum;
		if(t[ls].mn == t[rs].mn) {
			t[u].mn = t[ls].mn;
			t[u].cnt = t[ls].cnt + t[rs].cnt;
			t[u].se = min(t[ls].se, t[rs].se);
		}else {
			t[u].mn = min(t[ls].mn, t[rs].mn);
			t[u].cnt = t[ls].mn < t[rs].mn ? t[ls].cnt : t[rs].cnt;
			t[u].se = t[ls].mn < t[rs].mn ? min(t[ls].se, t[rs].mn) : min(t[rs].se, t[ls].mn);
		}
	}
	inline void f(int u, int v){
		if(t[u].mn >= v) return;
		t[u].sum += 1ll * t[u].cnt * (v - t[u].mn);
		t[u].mn = t[u].lzy = v;
	}
	inline void down(int u){
		if(t[u].lzy == inf) return;
		f(ls, t[u].lzy), f(rs, t[u].lzy);
		t[u].lzy = inf;
	}
	inline void build(int u, int l, int r){
		t[u].lzy = inf;
		if(l == r) return t[u].cnt = 1, t[u].se = inf, void();
		int mid = (l + r) >> 1;
		build(ls, l, mid), build(rs, mid + 1, r);
		up(u);
	}
	inline void upd(int u, int l, int r, int ql, int qr, int v){
		if(t[u].mn >= v) return;
		if(l >= ql && r <= qr && t[u].se > v) return f(u, v), void();
		int mid = (l + r) >> 1; down(u);
		if(ql <= mid) upd(ls, l, mid, ql, qr, v);
		if(qr > mid) upd(rs, mid + 1, r, ql, qr, v);
		up(u);
	}
	inline ll ask(int u, int l, int r, int ql, int qr){
		if(l >= ql && r <= qr) return t[u].sum;
		int mid = (l + r) >> 1; ll res = 0; down(u);
		if(ql <= mid) res += ask(ls, l, mid, ql, qr);
		if(qr > mid) res += ask(rs, mid + 1, r, ql, qr);
		return res;
	}
	#undef ls 
	#undef rs
}
signed main(){
	cin.tie(nullptr) -> sync_with_stdio(false);
	cin >> n;
	for(int i=1;i<=n;i++) 
		cin >> a[i], pos[a[i]].emplace_back(i);
	for(int i=1;i<=n;i++) 
		T::upd(rt[i], rt[i - 1], 0, n, a[i], i);
	if(pos[0].empty()) return cout << 0, 0;
	for(int i=1;i<=n;i++)
		g[a[i] > 0 ? 0 : 1].emplace_back(mk(i, i));
	for(int i=1;i<=n;i++) {
		for(auto [L, R] : g[i - 1]) {
			int l = get_pre(L, i - 1), r = get_nxt(R, i - 1);
			if(l >= 1) 
				g[mex(l, R)].emplace_back(mk(l, R));
			if(r <= n) 
				g[mex(L, r)].emplace_back(mk(L, r));
		}
		stable_sort(g[i].begin(), g[i].end(), [&](pii p1, pii p2){
			return p1.fi == p2.fi ? p1.se < p2.se : p1.fi > p2.fi;
		});
		vector<pii>qwq; int lst = 1e9;
		for(auto v : g[i]) if(v.se < lst) lst = v.se, qwq.emplace_back(v);
		g[i].swap(qwq); 
	}
	// for(int i=0;i<=n;i++) {
	// 	cerr << i << ": \n";
	// 	for(auto [l, r] : g[i]) cerr << l << ' ' << r << '\n';
	// }
	for(int i=0;i<=n;i++) {
		for(auto [l, r] : g[i])
			add[r].emplace_back(mk(l, i));
	}
	SGT::build(1, 1, n); ll ans = 0;
	for(int i=1;i<=n;i++) {
		for(auto [l, w] : add[i]) 
			SGT::upd(1, 1, n, 1, l, w);
		ans += SGT::ask(1, 1, n, 1, i);
	} cout << ans;
	return 0;
}
```
:::

---

### 题解 10：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：RiverBird208（UID 770891）
- 发布时间：2026-08-11 08:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k1zs8c4x

~~不是，为什么这都有两发罚时啊……~~

先进行一步转化：$\sum\limits_{l=1}^n\sum\limits_{r=l}^n\operatorname{mex}(a_l,a_{l+1},\cdots,a_r)=\sum\limits_{x=1}^n\sum\limits_{l=1}^n\sum\limits_{r=l}^n[\operatorname{mex}(a_l,a_{l+1},\cdots,a_r)\ge x]$。

从左到右扫，考虑 $\operatorname{mex}=x$ 的贡献。令 $p_i$ 为 $i$ 最右边出现的位置。特殊的，若 $i$ 没有出现，则 $p_i=0$。

那么，$x$ 的贡献就是 $\min\limits_{i=0}^x p_i$。考虑到现在的形式是前缀最小值的和，于是单边递归线段树维护即可。

时间复杂度：$O(n\log^2n)$。

代码：https://atcoder.jp/contests/abc470/submissions/78226031。

---

### 题解 11：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：Su777（UID 785752）
- 发布时间：2026-08-10 08:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/04wf4usw

如果直接计数所有区间，或计数所有 $\operatorname{mex}$ 值为 $k$ 的区间数目（或许可以用类似于正解的包含 $0\sim k-1$ 的区间数减去包含 $0\sim k$ 的区间数来做），都是不太方便的。

考虑进行数学转化。对于一个 $\operatorname{mex}$ 值为 $k+1$ 的区间，它对于答案的贡献为 $k+1$。进行拆贡献，这个区间同时包含了 $0\sim 0,0\sim1,0\sim 2,\dots,0\sim k$，即它包含 $k+1$ 个 $0\sim i\ (0\leq i\leq k)$，与其 $\operatorname{mex}$ 值恰好相同，于是我们可以让每一个包含 $0\sim i\ (0\leq i\leq n-1)$ 的区间的贡献为 $1$（可以理解为，一个区间包含 $0\sim 0$ 得 $1$ 分，包含 $0\sim 1$ 再得 $1$ 分，以此类推，一直到包含 $0\sim k$，一共得了 $k+1$ 分），即可算出答案。形式化地，设 $S_k$ 为包含 $0\sim k$ 的区间个数，则答案为：
$$
\sum\limits_{k=0}^{n-1} S_k
$$
为了找到所有包含 $0\sim k$ 的区间，先考虑左端点固定时有多少个合法区间。

设 $nxt_{l,v}$ 表示左端点 $l$ 右侧，数值 $v$ 第一次出现的位置。那么左端点 $l$ 固定时，为了找到 $0\sim k$ 中的所有数值，区间右端点至少为 $\max\limits_{0\leq v\leq k} nxt_{l,v}$，设这个值为 $f_{l,v}$。显然只有右端点大于等于这个值的所有区间才合法，因此左端点为 $l$，包含 $0\sim k$ 的区间数为 $n-f_{l,v}+1$。

接下来既可以维护左端点 $l$ 变化后 $nxt$ 的变化，然后对所有 $v$ 求和；也可以维护 $k$ 的变化，然后对所有 $l$ 求和。这里介绍第二种方法。

当 $k\gets k+1$ 时，所有的 $l$ 都执行了 $f_{l,k+1}\gets \max(f_{l,k},nxt_{l,k+1})$，相当于区间取 $\max$ 操作。然后我们要求所有 $f_{l,k+1}$ 的总和作为包含 $0\sim k+1$ 的区间数。至此问题转化为区间取 $\max$ 与查询所有元素总和的操作。

这个东西不能直接用 ODT 维护，因为并不是区间覆盖与区间求和问题。但是考察一些性质，发现 $f_{l,k}$ 是单调不降的，因此每一次取 $\max$ 都只会覆盖一个连续的区间，这样问题就可以用 ODT 维护了。

简单介绍一下 ODT：基于 `std::set` 或 `std::map` 维护区间颜色连续段，将连续相同值的 $f_{l,k}$ 合并成一个个区间存入 `std::set` 中。初始时所有 $f_{l,-1}=l$，插入区间 $[i,i]$ 值为 $i$。每一次赋值，就把赋值区间两端的区间分裂成两个子区间，把赋值区间一整个加入 `std::set` 中，并实时维护全局总和 $sum$。赋值结束后，$n\times (n+1)-sum$ 即为包含 $0\sim k$ 的区间数量，答案加上这个数值即可。因为每次赋值都会把多个区间合并成一个，均摊下来的时间复杂度稳定在 $O(N \log N)$。

标程：<https://atcoder.jp/contests/abc470/submissions/78245547>。

---

### 题解 12：ABC470 G 题解

- 作者：BGM114514（UID 705058）
- 发布时间：2026-08-09 11:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1ew3pek1

# sol

~~本人场上不会做，思路是 deepseek 给的。~~

考虑分治，递归求出 $[l,mid]$ 和 $[mid+1,r]$ 的答案，然后处理跨越 $mid$ 的答案。

考虑枚举 $\mathrm{mex}$ 的值 $m$。

对于每个 $m$，有两个条件要满足:
1. $0\sim m-1$ 均出现。

2. $m$ 未出现。

（这应该是套路吧）设 $lstL_i$ 表示 $i$ 在左边最后一次出现的位置，没出现则为 $l-1$。同理设 $fstR_i$。

于是有 $L=lstL_m+1,R=fstR_m-1$，有贡献的区间 $[l,r]$ 必然 $\in [L,R]$。

然后维护 $G_l$ 表示在考虑 $0\sim m-1$ 都要出现的条件下，左端点为 $l$ 的区间右端点最小值是多少。

显然 $G_l$ 满足单调性，因为 $l$ 递增的时候 $0\sim m-1$ 都要出现，右端点显然不能变小。

（为了方便差分，接下来我们设 $G_l:=G_l-1$，即最后一个不满足条件的右端点）。

则当前对 $m$ 的贡献为

$$m \cdot \sum^{mid}_{l=L} \max(0,R-G_l)$$

我们考虑用线段树维护 $G_l$，得益于 $G_l$ 的单调性，统计时在线段树上做 lower_bound 找到使得求和中 $\max$ 不为 $0$ 的最大 $pos$（即最大的满足 $G_{pos}\le R$ 的 $pos$），答案就是

$$m\cdot \sum^{pos}_{l=L} (R-G_l)$$

$$= m\cdot (R\cdot (pos-L+1)-\sum^{pos}_{l=L} G_l)$$

维护区间和即可。

考虑怎么更新 $G_l$，发现这是对于所有 $L\le l\le mid$ 的 $G_l$ 对 $R=fstR_m-1$ 取 $\max$（因为要满足 $m$ 不出现），换句话说，后缀 chmax。

如果光是这样的话就要上某司机线段树了，但是我们有单调性！

于是我们依旧 lower_bound，找出最后一个 $G_{pos}<R$ 的 $pos$，然后对 $L\le l\le pos$ 的 $G_l$ 进行区间赋值即可。

列举一下线段树需要实现的操作：

- 区间求和。
- 区间赋值。
- lower_bound。

维护区间 $\max$ 和区间和，还有赋值懒标记 tag 就做完了。

直接进行区间 lower_bound 会出错，实现的时候由于线段树只维护 $[l,mid]$ 的区间，所以可以直接对 $[l,mid]$ 建树维护 $G_l$。


实现细节很多，看注释。
# code

没删调试。
::::success[屎山]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=3e5+5;
int n,a[maxn],ans=0;
int lstL[maxn],fstR[maxn];
struct seg{
#define lc (o<<1)
#define rc (o<<1|1)
#define mid ((l+r)>>1)
	int Max[maxn<<2],sum[maxn<<2],tag[maxn<<2];
	void pushup(int o){Max[o]=max(Max[lc],Max[rc]),sum[o]=sum[lc]+sum[rc];}
	void pushdown(int o,int l,int r){
		if(tag[o]==0)return;
		tag[lc]=tag[rc]=tag[o];
		sum[lc]=tag[o]*(mid-l+1);sum[rc]=tag[o]*(r-mid);
		Max[lc]=Max[rc]=tag[o];
		tag[o]=0;
	}
	void build(int o,int l,int r,int k){
		tag[o]=0;
		if(l==r){Max[o]=sum[o]=k;return;}
		build(lc,l,mid,k),build(rc,mid+1,r,k);
		pushup(o);
	}
	void assign(int o,int l,int r,int L,int R,int k){
		if(L>R)return;
		if(L<=l&&r<=R){Max[o]=k,sum[o]=(r-l+1)*k,tag[o]=k;return;}
		pushdown(o,l,r);
		if(L<=mid)assign(lc,l,mid,L,R,k);
		if(R>mid)assign(rc,mid+1,r,L,R,k);
		pushup(o);
	}
	int qsum(int o,int l,int r,int L,int R){
		if(L>R)return 0;
		if(L<=l&&r<=R)return sum[o];
		pushdown(o,l,r);
		int ans=0;
		if(L<=mid)ans+=qsum(lc,l,mid,L,R);
		if(R>mid)ans+=qsum(rc,mid+1,r,L,R);
		pushup(o);
		return ans;
	}
	int lower_bound(int o,int l,int r,int k){
		if(Max[o]<k)return r+1;
		if(l==r)return l;
		pushdown(o,l,r);// 不要漏这行
		if(Max[lc]>=k)return lower_bound(lc,l,mid,k);
		else return lower_bound(rc,mid+1,r,k);
	}
#undef lc
#undef rc
#undef mid
}T;
void calc(int l,int r){
	if(l==r){ans+=(a[l]==0);return;}
	int mid=(l+r)>>1;
	calc(l,mid),calc(mid+1,r);
//	cout<<"ST: "<<l<<" "<<r<<" "<<ans<<endl;
	for(int i=l;i<=mid;i++)lstL[a[i]]=i;
	for(int i=r;i>mid;i--)fstR[a[i]]=i;
	T.build(1,l,mid,mid);
	
	
//	bool debug=(l==1&&r==6);
	
	
	for(int m=0;m<=r-l+1;m++){
		int lst=max(lstL[m],l-1),fst=min(fstR[m],r+1);// 清空的时候无法顾及 [l,r]，这里要维护边界
//		cout<<"# "<<m<<" "<<lst<<" "<<fst<<endl;
		int L=lst+1,R=fst-1;
		int pos=T.lower_bound(1,l,mid,R)-1;
//		cout<<"$ "<<pos<<endl;
		if(pos>=L)ans+=m*((pos-L+1)*R-T.qsum(1,l,mid,L,pos))/*,cout<<"&&"<<T.qsum(1,l,mid,L,pos)<<endl*/;
		
//		if(debug)cout<<m<<" "<<((pos-L+1)*R-T.qsum(1,l,mid,L,pos))<<endl;
		
		pos=T.lower_bound(1,l,mid,fst-1)-1;
		T.assign(1,l,mid,L,pos,fst-1);
//		cout<<"G_L: \n";
//		for(int i=l;i<=mid;i++)cout<<T.qsum(1,l,mid,i,i)<<" ";
//		cout<<endl;
	}
	for(int i=l;i<=mid;i++)lstL[a[i]]=0;//清空
	for(int i=r;i>mid;i--)fstR[a[i]]=n+1;
//	cout<<"ED: "<<l<<" "<<r<<" "<<ans<<endl;
}
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=0;i<=n;i++)fstR[i]=n+1;
	calc(1,n);
	cout<<ans<<endl;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```
::::

---

### 题解 13：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-08-10 10:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ggzu8ejy

注意到 $\operatorname{mex}$ 的严格不降性质，以及当 $i$ 变成 $i+1$ 时，相当于从原序列中删去了 $a_i$，那相当于对于 $a_{p+1}$ 到 $a_{nxt_i-1}$ 这一段中的 $\operatorname{mex}$ 的值都变成 $a_i$，其中 $p$ 为第一个满足原本 $\operatorname{mex}$ 值大于 $a_i$ 的位置。证明的话考虑使用第一条严格不降性质证明即可。初始时我们就拿前缀 $\operatorname{mex}$ 建立线段树，并且维护两个信息 $s$ 和 $mx$，分别代表和与最大值。那我们做的无非就是几个问题：

$1.$ 区间推平。

$2.$ 区间求和。

$3.$ 线段树上二分求最小的 $\operatorname{mex}$ 大于 $a_i$ 的位置。

这些都是可以线段树简单实现完成的，这样我们就做完了，时间复杂度 $O(n \log n)$。

code（仅提供主要部分）：

```
int main(){
	cin>>n;
	for(ll i=1;i<=n;i++) cin>>a[i];
	ll tmp=0;
	for(ll i=1;i<=n;i++){
		mp[a[i]]++;
		while(mp[tmp]) tmp++;
		b[i]=tmp;
	}
	mp.clear();
	for(ll i=n;i>=1;i--){
		nxt[i]=(!mp[a[i]]?n+1:mp[a[i]]);
		mp[a[i]]=i;
	}
	build(1,1,n);
	for(ll i=1;i<=n;i++){
		ans+=rsq(1,i,n);
		//cout<<ans<<'\n';
		if(i!=n){
			ll x=query(1,a[i]);
			if(x<=nxt[i]-1) update(1,x,nxt[i]-1,a[i]); 
		}
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 14：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：int4399（UID 977901）
- 发布时间：2026-08-10 07:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q4fckt2f

原题大战。

题意：求所有区间的 $\text {mex}$ 之和。

经典结论就是 $\text{mex}(l,r)\le \text{mex}(l,r+1)$，我们考虑枚举左端点，维护所有右端点此时的答案。初始我们先求出 $\text{mex}(1,i)$。

考虑移动左端点会发生什么。记 $nxt_i=\min\limits_{j>i,a_i=a_j} j$，那么删掉 $l$ 对 $[nxt_i,n]$ 的数都没有影响，只会对 $[i+1,nxt_i-1]$ 的数做一些操作。

具体分析，若一个位置原本的 $\text{mex}$ 比 $a_l$ 小，那你删了 $a_l$ 根本没有影响，因此我们只需要找到 $[i+1,nxt_i-1]$ 中 $>a_i$ 的数，把他们推平为 $a_i$。又因为 $\text{mex}$ 在固定左端点时是单调的，因此满足条件的数构成一个区间，我们只需要维护：区间推平，查询区间和，树上二分即可。复杂度 $O(n\log n)$。

```
#include<bits/stdc++.h>
#define int long long
#define mid (l+r>>1)
using namespace std;
const int N=3e5+5;
long long ans;
int n,a[N],mex[N],mp[N],nxt[N],pos[N],tr[N<<2],mx[N<<2],tag[N<<2];
void pushup(int u){tr[u]=tr[u<<1]+tr[u<<1|1],mx[u]=max(mx[u<<1],mx[u<<1|1]);}
void pushdown(int u,int l,int r){if(~tag[u]) tag[u<<1]=tag[u<<1|1]=tag[u],tr[u<<1]=tag[u]*(mid-l+1),tr[u<<1|1]=tag[u]*(r-mid),mx[u<<1]=mx[u<<1|1]=tag[u],tag[u]=-1;}
void build(int u,int l,int r){tag[u]=-1;if(l==r){mx[u]=tr[u]=mex[l];return;}build(u<<1,l,mid),build(u<<1|1,mid+1,r);pushup(u);}
int query(int u,int l,int r,int L,int R){
	if(L<=l&&r<=R) return tr[u];pushdown(u,l,r);int res=0;
	if(L<=mid) res+=query(u<<1,l,mid,L,R);
	if(mid<R) res+=query(u<<1|1,mid+1,r,L,R);
	return res;
}int find(int u,int l,int r,int L,int R,int v){
	if(l>R||r<L||mx[u]<=v) return -1; 
	if(l==r) return l;pushdown(u,l,r);
	int res=find(u<<1,l,mid,L,R,v);
	return ~res?res:find(u<<1|1,mid+1,r,L,R,v);
}void modify(int u,int l,int r,int L,int R,int v){
	if(L<=l&&r<=R){mx[u]=v,tr[u]=v*(r-l+1),tag[u]=v;return;}pushdown(u,l,r);
	if(L<=mid) modify(u<<1,l,mid,L,R,v);
	if(mid<R) modify(u<<1|1,mid+1,r,L,R,v);	
	pushup(u);
}signed main(){
	cin>>n,pos[0]=pos[n+1]=n+1;
	for(int i=1;i<=n;i++) cin>>a[i],pos[i]=n+1;
	for(int i=1,ans=0;i<=n;i++){mp[a[i]]++;while(mp[ans]) ans++;mex[i]=ans;}
	build(1,1,n);
	for(int i=n;i;i--) nxt[i]=pos[a[i]],pos[a[i]]=i;
	for(int i=1;i<=n;i++){
		ans+=query(1,1,n,i,n);if(i==n) break;
		if(i+1<=nxt[i]-1){
			int p=find(1,1,n,i+1,nxt[i]-1,a[i]);
			if(p!=-1) modify(1,1,n,p,nxt[i]-1,a[i]);
		}
	}return cout<<ans,0;
}
```

---

### 题解 15：ABC470G

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-08-09 09:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g8e94fr6

这个扫描线感觉挺板的吧。

## 一些定义

定义 $g(l,r)$ 为 $A_l$ 到 $A_r$ 之间最小的未出现的自然数。

定义 $nxt_i$ 表示离 $i$ 最近的数，使得 $A_i=A_{nxt_i}$。

## 正确解法

这种对于所有区间统计的，大部分都可以往扫描线去靠。

先预处理出 $g(1,i)$，这个可以随便用一个并查集维护一下，然后考虑从 $g(l,r)$ 怎么转移到 $g(l+1,r)$。

这其实就是删掉了最开头的一个元素。实际上，我们要考虑的就是这个元素的贡献。

对于 $g(l+1,r),r \ge nxt_l$ 的部分显然没有影响，因为数集显然相同，但是在 $[l+1,nxt_l)$ 的部分，会缺少 $A_l$ 这个自然数，可能导致答案减小。

那具体的，对于哪些 $r \in [l+1,nxt_l)$ 会导致减小呢？显然是 $g(l,r) > A_l$ 的部分，因为这部分中，最小的自然数不是 $A_l$，而现在 $A_l$ 这个数不存在了，那么新的 $g(l+1,r)$ 就应该等于 $A_l$。

那做法就很明了了，其实我们刚才说的就相当于对 $r \in [l+1,nxt_l)$ 的部分进行区间对 $A_l$ 取最小值的操作，然后要查询全局和。我承认你可以吉司机线段树直接做，但是还有更简单的做法。

注意到 $g(l,r) \le g(l,r+1)$，因此实际上我们可以通过线段树二分第一个 $r$ 使得 $g(l,r) > A_l$，这样，就变成了区间覆盖，区间求和。时间复杂度 $O(n \log n)$。实现起来并没有太多的细节。

## AC Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std ;
const int MAXN = 3e5 + 7 ;
int a[MAXN] ;
int val[MAXN] ;
struct SegmentTree {
	int mx[4 * MAXN] ;
	int sum[4 * MAXN] ;
	int lan[4 * MAXN] ;
	
	void push_up(int u) {
		mx[u] = max(mx[u * 2] , mx[u * 2 + 1]) ;
		sum[u] = sum[u * 2] + sum[u * 2 + 1] ;
	}
	
	void BuildTree(int u , int l , int r) {
		lan[u] = -1 ;
		if (l == r) {
			mx[u] = sum[u] = val[l] ;
			return ;
		}
		int mid = (l + r) >> 1 ;
		BuildTree(u * 2 , l , mid) ;
		BuildTree(u * 2 + 1 , mid + 1 , r) ;
		push_up(u) ;
	}
	
	void push_down(int u , int l , int r) {
		if (lan[u] == -1)	return ;
		int mid = (l + r) >> 1 ;
		lan[u * 2] = lan[u * 2 + 1] = mx[u * 2] = mx[u * 2 + 1] = lan[u] ;
		sum[u * 2] = lan[u] * (mid - l + 1) ;
		sum[u * 2 + 1] = lan[u] * (r - mid) ;
		lan[u] = -1 ;
		return ;
	}
	
	int Binary(int u , int l , int r , int val) {
		if (l == r)	return l ;
		
		push_down(u , l , r) ;
		int mid = (l + r) >> 1 ;
		if (mx[u * 2] >= val) {
			return Binary(u * 2 , l , mid , val) ;
		}
		else {
			return Binary(u * 2 + 1 , mid + 1 , r , val) ;
		}
	}
	
	void Change(int u , int l , int r , int gl , int gr , int val) {
		if (gl <= l and r <= gr) {
			lan[u] = mx[u] = val ;
			sum[u] = val * (r - l + 1) ;
			return ;
		}
		
		push_down(u , l , r) ;
		int mid = (l + r) >> 1 ;
		if (mid >= gl)	Change(u * 2 , l , mid , gl , gr , val) ;
		if (mid + 1 <= gr)	Change(u * 2 + 1 , mid + 1 , r , gl , gr , val) ;
		push_up(u) ;
		return ;
	}
	
	int Query(int u , int l , int r , int gl , int gr) {
		if (gl <= l and r <= gr) {
			return sum[u] ;
		}
		
		push_down(u , l , r) ;
		int mid = (l + r) >> 1 ;
		int ans = 0 ;
		if (mid >= gl)	ans += Query(u * 2 , l , mid , gl , gr) ;
		if (mid + 1 <= gr)	ans += Query(u * 2 + 1 , mid + 1 , r , gl , gr) ;
		return ans ;
	}
}g;

struct DSU {
	int fa[MAXN] ;
	
	void Init(int n) {
		for (int i = 0 ; i <= n + 1 ; i ++) {
			fa[i] = i ;
		}
	}
	
	int get_fa(int u) {
		if (fa[u] == u)	return u ;
		return fa[u] = get_fa(fa[u]) ;
	}
	
	void merge(int u , int v) {
		int Fau = get_fa(u) , Fav = get_fa(v) ;
		if (Fau == Fav)	return ;
		fa[Fau] = Fav ;
		return ;
	}
}o;

int nxt[MAXN] ;
int lst[MAXN] ;
signed main()
{
//	freopen("" , "r" , stdin) ;
//	freopen("" , "w" , stdout) ;

	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	int n ;
	cin >> n ;
	o.Init(n) ;
	for (int i = 1 ; i <= n ; i ++) {
		cin >> a[i] ;
		if (lst[a[i]] != 0) {
			nxt[lst[a[i]]] = i ;
		}
		lst[a[i]] = i ;
		o.merge(a[i] , a[i] + 1) ;
		val[i] = o.get_fa(0) ;
	}
	
	for (int i = 1 ; i <= n ; i ++) {
		if (!nxt[i]) {
			nxt[i] = n + 1 ;
		}
	}
	
	g.BuildTree(1 , 1 , n) ;
	
	int ans = 0 ;
	for (int i = 1 ; i <= n ; i ++) {
		ans += g.Query(1 , 1 , n , i , n) ;
		
		int dir = g.Binary(1 , 1 , n , a[i] + 1) ;
		int val = g.Query(1 , 1 , n , dir , dir) ;
		if (val > a[i])
			g.Change(1 , 1 , n , dir , nxt[i] - 1 , a[i]) ;
	}
	
	cout << ans ;
	
	return 0 ;
}

```

---

### 题解 16：AT_abc470_g

- 作者：jojo222（UID 1046434）
- 发布时间：2026-08-08 22:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bm937999

需要多次转化。
1. 算出 $\operatorname{mex}=x$ 的方案有几种。  
2. 算出 $\operatorname{mex}\ge x\ge1$ 的方案有几种，达成条件是 $[0,x)$ 的数齐全，答案是方案数之和。
3. 枚举左端点 $l$，再枚举 $x$，第一个右端点是“$l$ 及右边第一次出现 $0\le i<x$ 的下标”的最大值。
4. 用一个数列 $b$ 维护 $[0,x]$ 的最大下标，答案是 $\sum_{i=0}^nn-b_i+1=(n+1)^2-s$（$s$ 是下标和）。

当 $l$ 增加 $1$：
1. 删除 $x=a_{l-1}$，也就是把 $b_x$ 改成下一个出现 $x$ 的位置。
2. 考虑到 $b$ 维护的是 $[0,x]$，我们还需要更新下标比 $x$ 大的位置。因为 $b$ 是单调递增的，所以可以二分出最后一个 $<v$ 的位置 $p$，然后区间推平，同步下标和。

总结一下，$b$ 需要支持区间修改、区间和、`lower_bound`，线段树即可。
```cpp
int n, s, ans, a[35n], lz[125n];
vector<int> b[35n];
pii t[125n];
void pushup(int p)
{
	t[p].g1 = max(t[ls].g1, t[rs].g1);
	t[p].g2 = t[ls].g2 + t[rs].g2; 
}
void pushdown(int p, int l, int r)
{
	if(!lz[p]) return;
	mid;
	t[ls].g1 = t[rs].g1 = lz[p];
	t[ls].g2 = lz[p] * (m-l+1), t[rs].g2 = lz[p] * (r-m);
	lz[ls] = lz[rs] = lz[p], lz[p] = 0;
}
void upd(int p, int l, int r, int tl, int tr, int v)
{
	if(tl <= l && r <= tr)
	{
		t[p].g1 = v, t[p].g2 = v * (r-l+1), lz[p] = v;
		return;
	}
	pushdown(p, l, r);
	mid;
	if(tl <= m) upd(ls, l, m, tl, tr, v);
	if(tr > m) upd(rs, m+1, r, tl, tr, v);
	pushup(p);
}
int query(int v)
{
	if(t[1].g1 < v) return n+1;
	int p = 1, l = 0, r = n;
	while(l < r)
	{
		pushdown(p, l, r);
		mid;
		if(t[ls].g1 < v) p = rs, l = m+1;
		else p = ls, r = m;
	}
	return l;
}
int sum(int p, int l, int r, int tl, int tr)
{
	if(tl <= l && r <= tr) return t[p].g2;
	pushdown(p, l, r);
	mid;
	int res = 0;
	if(tl <= m) res = sum(ls, l, m, tl, tr);
	if(tr > m) res += sum(rs, m+1, r, tl, tr);
	return res;
}
void solve(int p, int v)
{
	int x = query(v);
	if(x <= p) return;
	s -= sum(1, 0, n, p, x-1);
	upd(1, 0, n, p, x-1, v);
	s += v * (x-p);
}
signed main()
{
	read(n);
	rep(i, 1, n) read(a[i]), b[a[i]].pb(i);
	rep(i, 0, n)
	{
		b[i].pb(n+1);
		reverse(b[i].begin(), b[i].end());
		solve(i, b[i].back());
	}
	rps(i, 1, n)
	{
		ans += (n+1)*(n+1)-s;
		b[a[i]].pop_back();
		solve(a[i], b[a[i]].back());
	}
	write(ans += (n+1)*(n+1)-s);
	return 0;
}
```

---

### 题解 17：【题解】[ABC470G] ΣШX（线段树）

- 作者：Sunflower_ac（UID 341245）
- 发布时间：2026-08-10 21:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ekapi83f

# 【题解】[ABC470G] ΣШX

[博客园食用效果更佳](https://www.cnblogs.com/xrkforces/p/22380208/ABC470G)

## 题目链接

[G - ΣШX](https://atcoder.jp/contests/abc470/tasks/abc470_g)

## 题意概述

给定一个长度为 $N$ 的非负整数序列 $A = (A_1,A_2,A_3,\cdots,A_N)$，对于所有满足 $1 \le l \le r \le n$ 的整数对 $(l,r)$ 构成的子数组 $A_l,A_{l+1},\cdots,A_r$，求其 `mex` 之和，即
$$
\sum \limits_{l=1}^N \sum \limits_{r=l}^N \text{mex}(A_l,\cdots,A_r) 
$$

## 数据范围

- $1 \le N \le 3\times 10^5$
- $0 \le A_i \le N$
- 所有输入值均为整数。

## 思路分析

首先考虑 $\text{mex}$ 的含义。如果一个序列的 $\text{mex}$ 为 $m$，那么 $0,1,\cdots,m−1$ 一定都在序列中出现过。于是可以换一个角度：对于每一个 $k$，统计有多少个子数组包含 $0 \sim k$ 的所有元素，也就是统计 $\text{mex}$ **至少为** $k+1$ 的子数组数量。对于一个 $\text{mex}$ 为 $m$ 的子数组，它会在 $k=0,1,\cdots,m−1$ 时分别被统计一次，因此总共贡献 $m$ 次，恰好等于它自身的 $\text{mex}$。

接着考虑 $\text{mex}$ 问题的常用套路。我们固定右端点 $r$，设 $lst_r[x]$ 表示数 $x$ 在位置 $1 \sim r$ 中最后一次出现的位置，没有出现则记为 $0$。那么如果一个子数组 $(l,r)$ 满足其 $\text{mex} \ge k+1$，则 $0 \sim k$ 均在该子数组中出现过，则有：$l \le lst_r[0], l \le lst_r[1],\cdots ,l \le lst_r[k]$，所以有 $l \le \min \limits_{0 \le x \le k} lst_r[x]$。于是我们定义
$$
f_k[r] = \min \limits_{0 \le x \le k} lst_r[x]
$$
那么包含 $0 \sim k$ 的子数组，即 $\text{mex} \ge k+1$ 的子数组数量为 $\sum \limits_{r = 1}^N f_k[r]$。那么对于总答案，就是所有 $\text{mex}$ 的贡献求和的结果，即
$$
ans = \sum \limits_{k=0}^N \sum \limits_{r = 1}^N f_k[r]
$$

接下来考虑如何维护 $f_k[r]$。假设对于固定右端点 $r$，我们已经处理完 $f_0[r] \sim f_{k-1}[r]$，现在要求 $f_k[r]$。根据 $f_k[r]$ 的定义，我们要求的是 $0 \sim k$ 在区间 $[1,r]$ 中最后一次出现的位置中最小的那个，所以有
$$
f_k[r] \longleftarrow \min\{f_{k-1}[r],lst_r[k]\}
$$
我们观察 $lst_r[k]$ 的形式。假设数 $k$ 在原序列中出现的位置分别为 $p_1 < p_2 < \cdots < p_m$，那么随着右端点 $r$ 向右移动，$lst_r[k]$ 的值为
$$
lst_r[k]= \begin{cases} 0,&1\le r<p_1\\ p_1,&p_1\le r<p_2\\ p_2,&p_2\le r<p_3\\ \cdots\\ p_m,&p_m\le r\le N \end{cases}
$$
可以发现，对于一个固定的 $k$，$lst_r[k]$ 关于 $r$ 是一个分段常数函数。 因此从 $f_{k-1}$ 转移到 $f_k$ 时，实际上只需要进行如下若干次操作：
$$
f[r]\longleftarrow \min\{f[r],0\},\qquad r\in[1,p_1-1] \\
f[r]\longleftarrow \min\{f[r],p_1\},\qquad r \in [p_1,p_2-1]\\
\cdots \\
f[r]\leftarrow \min(f[r],p_i),\qquad r\in[p_i,p_{i+1}-1]\\
\cdots\\
f[r]\leftarrow \min(f[r],p_m),\qquad r\in[p_m,N]
$$
当我们每次按照上述操作处理完一个 $k$ 之后，当前的 $\sum \limits_{r = 1}^N f[r]$ 就是所有 $\text{mex}$ **至少** 为 $k+1$ 的子数组个数。将其计入答案即可。

---

所以现在问题转化为我们需要维护一个序列 $f$，支持：

- 区间取 $\min$。
- 实时查询整个序列的和。

普通线段树的区间加之所以可以直接打懒标记，是因为区间中的每一个数 **变化量都相同**。但是对于区间取 $\min$ 来说，不同位置的变化量可能不同，于是我们考虑 Segment Tree Beats 这种数据结构。对于线段树的每个节点维护：

- $mx$：区间最大值。
- $smx$：区间严格次大值。
- $cnt$：最大值出现次数。
- $sum$：区间和。

对于每个节点我们若要对其所表示的区间对 $v$ 取 $\min$，则分为三种情况：

- 若 $mx \le v$，那么该节点表示的整个区间均无需修改，直接 `return`。
- 若 $smx < v < mx$，则区间中只有等于 $mx$ 的位置会发生变化，且这些位置都会变成 $v$，那么直接更新 $mx\leftarrow v$ 和 $sum\leftarrow sum-(mx-v)\times cnt$，此时 $smx$ 和 $cnt$ 不会发生改变。
- 否则说明除了最大值 $mx$ 之外，还有其他值也会被 $v$ 压低，此时当前节点维护的信息不足以直接完成修改，需要继续递归左右儿子。

这也就是常见的区间 `chmin` 操作。

特别地，在往左右儿子 pushdown 的时候，如果左右儿子的 $mx$ 比当前节点大，意味着 $v$ 会把他们也压低，也需要更新 $mx$ 和 $sum$，更新方法和第二条同理。

至此，我们已经用 Segment Tree Beats 维护了这个题需要维护的最重要的序列 $f$。

---

考虑程序求解的整个过程。

在还没有对 $\text{mex}$ 加入任何限制时，对于一个固定的右端点 $r$，左端点可以任意选择 $1,2,\ldots,r$，因此初始化 $f[r]=r$。接下来依次枚举 $k=0,1,2,\ldots$，按照数字 $k$ 的所有出现位置，将 $lst_r[k]$ 拆成若干个常值区间，并对这些区间执行 `chmin`。 每处理完一个 $k$ 后，将当前线段树维护的 $sum_1=\sum_{r=1}^{N}f[r]$ 加入答案。 

如果某个 $k$ 在整个序列中从未出现，那么不存在任何子数组能够同时包含 $0\sim k$，此时 $f[r]$ 对所有 $r$ 都会变成 $0$。并且对于之后更大的 $k$，答案贡献也必然全部为 $0$，因此可以直接结束枚举。

---

考虑复杂度分析。

对于一个数字 $k$，若它出现了 $c_k$ 次，那么 $lst_r[k]$ 只会产生 $c_k+1$ 个常值区间。 而 $\sum_k c_k=N$，所以需要进行的区间 `chmin` 操作总数为 $O(N)$。 利用 Segment Tree Beats 维护区间取 $\min$ 与区间和，总时间复杂度为 $O(N\log N)$，空间复杂度为 $O(N)$。

## 代码实现

```cpp
//G
#include<iostream>
#include<cstdio>
#define int long long
#define mid ((l+r)>>1)
#define ls (now<<1)
#define rs ((now<<1)|1)
using namespace std;
const int maxn=3e5+10;

int sum[maxn<<2],mx[maxn<<2],smx[maxn<<2],cnt[maxn<<2];
int fir[maxn],lst[maxn],nxt[maxn];

inline int read()
{
	int x=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}

void pu(int now)
{
	sum[now]=sum[ls]+sum[rs];
	if(mx[ls]==mx[rs])
	{
		mx[now]=mx[ls];
		cnt[now]=cnt[ls]+cnt[rs];
		smx[now]=max(smx[ls],smx[rs]);
	}
	else if(mx[ls]>mx[rs])
	{
		mx[now]=mx[ls];
		cnt[now]=cnt[ls];
		smx[now]=max(smx[ls],mx[rs]);
	}
	else
	{
		mx[now]=mx[rs];
		cnt[now]=cnt[rs];
		smx[now]=max(mx[ls],smx[rs]);
	}
}

void tag(int now,int v)
{
	sum[now]-=(mx[now]-v)*cnt[now];
	mx[now]=v;
}

void pd(int now)
{
	if(mx[ls]>mx[now])tag(ls,mx[now]);
	if(mx[rs]>mx[now])tag(rs,mx[now]);
}

void build(int now,int l,int r)
{
	if(l==r)
	{
		sum[now]=mx[now]=l;
		smx[now]=-1;
		cnt[now]=1;
		return ;
	}
	build(ls,l,mid);
	build(rs,mid+1,r);
	pu(now);
}

void ins(int now,int l,int r,int L,int R,int v)
{
	if(mx[now]<=v)return ;
	if(L<=l&&r<=R&&smx[now]<v)
	{
		tag(now,v);
		return ;
	}
	pd(now);
	if(L<=mid)ins(ls,l,mid,L,R,v);
	if(R>mid)ins(rs,mid+1,r,L,R,v);
	pu(now);
}

signed main()
{
	int n=read();
	for(int i=1;i<=n;i++)
	{
		int x=read();
		if(!fir[x])fir[x]=i;
		else nxt[lst[x]]=i;
		lst[x]=i;
	}
	build(1,1,n);
	int ans=0;
	for(int x=0;x<n;x++)
	{
		if(!fir[x])break;
		if(fir[x]>1)ins(1,1,n,1,fir[x]-1,0);
		for(int p=fir[x];p;p=nxt[p])
		{
			int R=nxt[p]?nxt[p]-1:n;
			ins(1,1,n,p,R,p);
		}
		ans+=sum[1];
	}
	cout<<ans<<'\n';
	return 0;
}
```
如果觉得我的题解写得好，请给我的题解点个赞，谢谢！

---

### 题解 18：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：this54c（UID 1047147）
- 发布时间：2026-08-10 14:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/opu3wnfo

~~在最后三分钟场切了，但是用了一小时没时间写 EF。~~

考虑刻画。发现一个弱化版是多次询问区间 mex。处理这个问题的方法是，开一颗维护权值的线段树，扫描线右端点，维护所有值的位置的最大值然后二分。正确性显然。

思考这个过程的本质，也就是正确性从何而来。对于一个右端点，询问一个左端点可以这么想。我们从小到大扫值域，直到某个值所在位置的最大值仍小于询问的左端点，这个值就是 mex。考虑到对于值 $i$ 和 $j$，如果满足 $i<j$ 且 $pos_i<pos_j$，那么这个 $j$ 是没用的。所以这些有用的数可以通过如下操作得到：从当前位置，找到第一个小于当前值的位置，直到走到值域的上界。

考虑此时所有左端点的贡献是多少。设我们这个数列为 $p_{1\sim n}$，那么此时所有左端点的贡献可以表示为 $\sum_{i=2}^{n} p_i(pos_{p_{i-1}}-pos_{p_i})$。

现在考虑右端点挪一个位置会发生什么。有直接的 $O(n\log^2n)$ 的做法，可以出门左转[楼房重建](https://www.luogu.com.cn/problem/P4198)。但是本题的情况保证所有修改一定改大，于是有更优秀的做法。先分两种情况。

- $a$ 不在 $p$ 内。此时 $pos_a$ 的值原先就没法进入 $p$，修改之后变得更大，也一定没法进入 $p$。于是此时 $p$ 不会变化。

- $a$ 在 $p$ 内。考虑变化了什么。首先就是 $pos_a$ 变大了，可能导致被踢出 $p$。并且，由于值的变化或者被踢出了 $p$，可能会加入一些大于 $a$ 的值。

第一种情况不管，第二种情况直接模拟变化。变化对贡献的更改是 $O(1)$ 的，而**找到第一个小于当前值的位置**这个可以直接线段树二分做到一次询问 $O(\log n)$。现在的瓶颈在于，一次修改操作可能会加入东西进入 $p$ 导致超时。

考虑严谨分析时间复杂度。下文将会分析实际的操作次数。

发现一次增加操作分为两个部分。第一步是有可能删去了一个 $p$。第二步是加入了若干个数进入 $p$。发现每个值除了第一次进入 $p$ 以外，以后每次进入至少需要等到被踢出 $p$。加入 $p$ 这一操作的总量是 $O(n+q)$ 的。

于是，本题的时间复杂度可以做到 $O(n\log n)$。

闲话：为什么本场 ABC 的 C 要放一个均摊分析的题难哭小盆友。

```cpp
#include <bits/stdc++.h>
#define N 300010
#define ls nw << 1
#define rs nw << 1 | 1
#define int long long
using namespace std;
int n;
int a[N];
int nxt[N], pre[N];
bool f[N];
int mn[N << 2];
long long ans;
int res;
int lst[N];
void modify(int nw, int l, int r, int p, int v)
{
	if (l == r) return (void)(mn[nw] = v);
	int mid = (l + r) >> 1;
	if (p <= mid) modify(ls, l, mid, p, v);
	else modify(rs, mid + 1, r, p, v);
	mn[nw] = min(mn[ls], mn[rs]);
}
vector<tuple<int, int, int>> seg;
void query(int nw, int l, int r, int pl, int pr)
{
	if (pl <= l && r <= pr) return (void)seg.emplace_back(nw, l, r);
	int mid = (l + r) >> 1;
	if (pl <= mid) query(ls, l, mid, pl, pr);
	if (mid < pr) query(rs, mid + 1, r, pl, pr);
}
int bs(int nw, int l, int r, int v)
{
	if (l == r) return l;
	int mid = (l + r) >> 1;
	if (mn[ls] < v) return bs(ls, l, mid, v);
	else return bs(rs, mid + 1, r, v);
}
inline int chk(int l, int r, int v)
{
	if (l > r) return r + 1;
	seg.clear();
	query(1, 0, n, l, r);
	int p = 0;
	while (p < seg.size())
		if (mn[get<0>(seg[p])] < v) break;
		else p++;
	if (p == seg.size()) return r + 1;
	auto [nw, L, R] = seg[p];
	return bs(nw, L, R, v);
}
inline void del(int x)
{
	res += (nxt[x] - x) * (lst[pre[x]] - lst[x]), f[x] = 0;
	pre[nxt[x]] = pre[x];
	nxt[pre[x]] = nxt[x];
}
signed main()
{
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> a[i], a[i]++;
	nxt[0] = 1, pre[1] = 0;
	nxt[1] = n + 1, pre[n + 1] = 1;
	f[1] = 1;
	modify(1, 0, n, 0, 1e9), lst[0] = 1e9;
	for (int i = 1; i <= n; i++)
	{
		if (a[i] == n + 1) { ans += res; continue; }
		modify(1, 0, n, a[i], i);
		if (f[a[i]])
		{
			int p = pre[a[i]], nw, ed = nxt[a[i]];
			if (lst[pre[a[i]]] < i) del(a[i]);
			else p = a[i], res += (ed - 1) * (i - lst[a[i]]);
			lst[a[i]] = i;
			res -= (ed - 1) * (lst[p] - lst[ed]);
			while ((nw = chk(p + 1, ed - 1, lst[p])) < ed)
			{
				f[nw] = 1;
				res += (nw - 1) * (lst[p] - lst[nw]);
				nxt[p] = nw, pre[nw] = p;
				p = nw;
			}
			res += (ed - 1) * (lst[p] - lst[ed]);
			nxt[p] = ed, pre[ed] = p;
		}
		else lst[a[i]] = i;
		ans += res;
	}
	cout << ans;
	return 0;
}
```

---

### 题解 19：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：Lcm_simida（UID 1077535）
- 发布时间：2026-08-10 21:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lvunjs3c

可惜场上 E 调了半天，没看这题。

考虑将答案拆解，我们枚举一个 $k$，如果区间 $[l,r]$ 包含 $[0,k]$ 的元素，那么就将答案加 $1$。

不妨令 $f_i$ 表示 $i$ 为左端点，**最近**的一个右端点满足这个区间**包含 $[0,k]$ 的元素**这个条件，再令 $p_i$ 表示从左往右第 $i$ 个值为 $k$ 的位置。

那么对于每个 $k$ 的贡献就是 $\sum_{i=1}^nn-f_i+1=n(n+1)-\sum_{i=1}^nf_i$。

然而 $k$ 每次增加，就会对 $[p_{i-1}+1,p_i]$ 内的 $f$ 和 $p_i$ 取最大值，因为 $f$ 数组显然是单调的，只需要二分出最远的需要修改的位置，然后区间赋值即可。

需要维护的是区间和，区间赋值，区间最大值，上线段树即可。

---

### 题解 20：AT_abc470_g 题解

- 作者：tuxiaolai（UID 1771965）
- 发布时间：2026-08-08 23:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q76dy9s8

题意：给定一个序列，求全区间 Mex 的和。

我们固定 $r$，并求出每个 $l$ 时的区间 Mex，显然随着 $l$ 的减小，Mex 值是只增不减的。$r$ 初始时固定为 $n$，然后暴力求出所有区间，由于 Mex 最多增大 $n$ 次，所以这一部分的复杂度是 $O(n)$ 的，接下来我们将 $r$ 向左移，也就是删去了原来的一个值 $v$，显然，对于那些 Mex $< v$ 的区间是没有影响的，对于 $r$ 左边最后一个 $v$ 左侧的区间也是没有影响的，而中间的区间 Mex 则会统一变成 $v$，用线段树维护，我们就可以实现 $O(n \log n)$ 的优秀算法。

接下来讲讲具体如何维护，仅供参考，可能有更好的方法。

找到左边最后一个 $v$ 可以存一个桶，记录每个数字出现的位置即可。

对于 Mex $< v$ 的区间不受影响的问题，我们可以维护区间 Mex 的最小值和最大值。当一个区间的最小值 $\geq v$ 时就意味着这个区间中所有 Mex 都满足 $\geq v$，直接进行处理。当一个区间的最大值 $\geq v$ 时，说明里面有满足条件的区间，则递归进去处理。

代码如下：
```cpp
// ^_~ Accepted  
// All-Kill Automaton   RP++  
// [AC] WA CE RE TLE MLE...  
  
#include <bits/stdc++.h>  
using namespace std;  
using ll = long long;  
  
const int N = 3e5 + 10;  
  
namespace Solver {  
    int n, a[N];  
    int cnt[N], mex[N];  
    vector<int> t[N];  
  
    namespace SegTree {  
        struct Node {  
            ll sum = 0;  
            int ma = 0, mi = 0, lazy = -1;  
  
            Node operator+(const Node &rhs) const {  
                return {sum + rhs.sum, max(ma, rhs.ma), min(mi, rhs.mi), -1};  
            }  
        } tr[N << 2];  
  
        void push_down(int p, int l, int r) {  
            int lc = p << 1, rc = (p << 1) | 1, mid = (l + r) >> 1;  
            if (tr[p].lazy != -1) {  
                tr[lc].sum = static_cast<ll>(mid - l + 1) * tr[p].lazy;  
                tr[lc].ma = tr[p].lazy;  
                tr[lc].mi = tr[p].lazy;  
                tr[lc].lazy = tr[p].lazy;  
                tr[rc].sum = static_cast<ll>(r - mid) * tr[p].lazy;  
                tr[rc].ma = tr[p].lazy;  
                tr[rc].mi = tr[p].lazy;  
                tr[rc].lazy = tr[p].lazy;  
                tr[p].lazy = -1;  
            }  
        }  
  
        void build(int p, int l, int r) {  
            if (l == r) {  
                tr[p] = {mex[l], mex[l], mex[l], -1};  
                return;  
            }  
            int lc = p << 1, rc = (p << 1) | 1, mid = (l + r) >> 1;  
            build(lc, l, mid);  
            build(rc, mid + 1, r);  
            tr[p] = tr[lc] + tr[rc];  
        }  
  
        void add(int p, int l, int r, int v, int ql) {  
            if (ql <= l && tr[p].mi >= v) {  
                tr[p].sum = static_cast<ll>(r - l + 1) * v;  
                tr[p].ma = v;  
                tr[p].mi = v;  
                tr[p].lazy = v;  
                return;  
            }  
            int lc = p << 1, rc = (p << 1) | 1, mid = (l + r) >> 1;  
            push_down(p, l, r);  
            if (ql <= mid && tr[lc].ma >= v) {  
                add(lc, l, mid, v, ql);  
            }  
            if (ql <= r && tr[rc].ma >= v) {  
                add(rc, mid + 1, r, v, ql);  
            }  
            tr[p] = tr[lc] + tr[rc];  
        }  
  
        void del(int p, int l, int r, int pos) {  
            if (l == r) {  
                tr[p].sum = tr[p].ma = tr[p].mi = 0;  
                tr[p].lazy = -1;  
                return;  
            }  
            int lc = p << 1, rc = (p << 1) | 1, mid = (l + r) >> 1;  
            push_down(p, l, r);  
            if (pos <= mid) {  
                del(lc, l, mid, pos);  
            } else {  
                del(rc, mid + 1, r, pos);  
            }  
            tr[p] = tr[lc] + tr[rc];  
        }  
    }  
  
    void init() {  
        cin >> n;  
        for (int i = 0; i <= n; i++) {  
            t[i].push_back(0);  
        }  
        for (int i = 1; i <= n; i++) {  
            cin >> a[i];  
            t[a[i]].push_back(i);  
        }  
        for (int i = n; i >= 1; i--) {  
            mex[i] = mex[i + 1];  
            cnt[a[i]]++;  
            while (cnt[mex[i]]) {  
                mex[i]++;  
            }  
        }  
    }  
  
  
    void solve() {  
        init();  
        SegTree::build(1, 1, n);  
        ll ans = 0;  
        for (int i = n; i >= 1; i--) {  
            ans += SegTree::query();
            t[a[i]].pop_back();  
            SegTree::add(1, 1, n, a[i], t[a[i]].back() + 1);  
            SegTree::del(1, 1, n, i);  
        }  
        cout << ans << endl;  
    }  
}  
  
int main() {  
    ios_base::sync_with_stdio(false);  
    cin.tie(nullptr);  
    cout.tie(nullptr);  
  
    Solver::solve();  
  
    return 0;  
}
```

此外：用珂朵莉树应该也是可以维护的。

大家还可以思考这题：给 $q$ 次询问，每次给定一个区间，求这个区间中的全区间 Mex 和。具体可见[我的另一篇文章](https://www.luogu.com.cn/article/tjscumo3)。

---

### 题解 21：题解：AT_abc470_g [ABC470G] ΣШX

- 作者：KianaKaslanaCxz（UID 733341）
- 发布时间：2026-08-10 23:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w91w0uky

### 题目大意

给出一个长度为 $N$ 的非负整数序列 $A = (A_1, A_2, \dots, A_N)$。计算所有连续子数组 $A[l \dots r]$ ($1 \le l \le r \le N$) 的 $\operatorname{mex}$ 值之和。

注：$\operatorname{mex}(S)$ 定义为集合 $S$ 中未出现的最小非负整数。

---

### 解题思路

考虑固定右端点 $r$，维护以 $r$ 结尾的所有子数组 $A[l \dots r]$ 的 $\operatorname{mex}$ 值。

根据定义，$\operatorname{mex}(A[l \dots r])$ 是最小的满足 $\operatorname{last}[x] < l$ 的非负整数 $x$。即：
$$\operatorname{mex}(A[l \dots r]) = \min \{ x \ge 0 \mid \operatorname{last}[x] < l \}$$

设数组 $P[x] = \operatorname{last}[x]$ 表示数值 $x$ 在前缀 $A[1 \dots r]$ 中的最后出现位置（若从未出现则 $P[x] = 0$）。

要满足 $\operatorname{mex}(A[l \dots r]) > x$，条件是 $0, 1, \dots, x$ 在区间中均出现过，即：
$$\min_{0 \le k \le x} P[k] \ge l$$

定义前缀最小值数组：
$$M[x] = \min_{0 \le k \le x} P[k]$$

那么对于给定的左端点 $l$，满足 $M[x] \ge l$ 的最大 $x + 1$ 即为 $\operatorname{mex}(A[l \dots r])$。

注意到 $M[x]$ 是前缀最小值，因此 $M[x]$ 关于 $x$ 是**非严格单调递减**的。对于给定的 $l$，满足 $M[x] \ge l$ 的 $x$ 必构成一段从 $0$ 开始的连续区间 $[0, \text{ans}]$。

因此，$\operatorname{mex}(A[l \dots r])$ 正好等于序列 $M$ 中严格大于 $l - 1$ 的元素个数。

我们将贡献反过来统计，对所有 $l \in [1, r]$ 的 $\operatorname{mex}$ 求和，等价于对所有 $x \ge 0$，统计满足 $1 \le l \le M[x]$ 的 $l$ 的个数：

$$\sum_{l=1}^r \operatorname{mex}(A[l \dots r]) = \sum_{x \ge 0} M[x]$$

至此，问题转化为：维护数组 $P[0 \dots N]$，支持单点修改 $P[x]$，并实时维护其前缀最小值数组 $M$ 的元素和。可以使用线段树（线段树维护区间最小值、最大值与和，类似楼房重建的思想）来解决。

当合并左右子树时，右子树的前缀最小值会受到左子树最小值 $M_{\text{left}}$ 的限制，可以在线段树上递归调用 `calc` 函数动态计算右子树受限后的贡献。

---

### AC 代码

```cpp
#include <bits/stdc++.h>
#define fsh { cout.flush(); return 0; }
using namespace std;
const int inf=0x3f3f3f3f; 
namespace FastIO {
    constexpr int BUF_SIZE = 1 << 20; 
    char in_buf[BUF_SIZE], out_buf[BUF_SIZE]; 
    int in_p = 0, in_len = 0, out_p = 0; 

    inline char gc() {
        if(in_p == in_len) {
            in_p = 0; 
            in_len = static_cast<int>(fread(in_buf, 1, BUF_SIZE, stdin)); 
            if(in_len == 0) return EOF; 
        }
        return in_buf[in_p++]; 
    }

    inline void flush() {
        if(out_p > 0) {
            fwrite(out_buf, 1, out_p, stdout); 
            out_p = 0; 
        }
    }

    inline void pc(char c) {
        if(out_p == BUF_SIZE) flush(); 
        out_buf[out_p++] = c; 
    }

    struct Flusher {
        ~Flusher() { flush(); }
    } flusher; 

    template <typename T, typename = void> struct is_container : std::false_type {}; 
    template <typename T> struct is_container<T, std::void_t<decltype(std::declval<T>().begin()), decltype(std::declval<T>().end())>> : std::true_type {}; 
    template <> struct is_container<std::string> : std::false_type {}; 
    template <> struct is_container<std::string_view> : std::false_type {}; 
    template <typename T> inline constexpr bool is_container_v = is_container<T>::value; 

    inline void read(char& c) {
        c = gc(); 
        while(c <= ' ' && c != EOF) c = gc(); 
    }

    inline void read(char* s) {
        char c = gc(); 
        while(c <= ' ' && c != EOF) c = gc(); 
        while(c > ' ' && c != EOF) { *s++ = c; c = gc(); }
        *s = '\0'; 
    }

    inline void read(std::string& s) {
        s.clear(); 
        char c = gc(); 
        while(c <= ' ' && c != EOF) c = gc(); 
        while(c > ' ' && c != EOF) { s.push_back(c); c = gc(); }
    }

    inline void read(bool& x) {
        std::string s; read(s); 
        x = (s == "1" || s == "true"); 
    }

    template <typename T>
    inline std::enable_if_t<std::is_integral_v<T>> read(T& x) {
        bool sign = false; char c = gc(); 
        while(c < '0' || c > '9') {
            if constexpr (std::is_signed_v<T>) if(c == '-') sign = true; 
            c = gc(); 
        }
        std::make_unsigned_t<T> y = 0; 
        while(c >= '0' && c <= '9') { y = y * 10 + (c - '0'); c = gc(); }
        x = sign ? static_cast<T>(0 - y) : static_cast<T>(y); 
    }

    inline void read(double& x) {
        bool sign = false; char c = gc(); 
        while((c < '0' || c > '9') && c != '.') { if(c == '-') sign = true; c = gc(); }
        double y = 0; 
        if(c != '.') while(c >= '0' && c <= '9') { y = y * 10 + (c - '0'); c = gc(); }
        if(c == '.') {
            c = gc(); double dec = 1; 
            while(c >= '0' && c <= '9') { y = y * 10 + (c - '0'); dec *= 10; c = gc(); }
            y /= dec; 
        }
        x = sign ? -y : y; 
    }

    template <typename T1, typename T2> inline void read(std::pair<T1, T2>& p); 
    template <typename... Ts> inline void read(std::tuple<Ts...>& t); 
    template <typename T, size_t N> inline std::enable_if_t<!std::is_same_v<std::remove_cv_t<T>, char>> read(T (&a)[N]); 
    template <typename T> inline std::enable_if_t<is_container_v<T>> read(T& v); 

    template <typename T1, typename T2, typename... Ts>
    inline void read(T1& x, T2& y, Ts&... rest) {
        read(x); read(y); 
        if constexpr (sizeof...(rest) > 0) { ((read(rest)), ...); }
    }

    template <typename T1, typename T2> inline void read(std::pair<T1, T2>& p) { read(p.first); read(p.second); }
    template <typename... Ts> inline void read(std::tuple<Ts...>& t) { std::apply([](auto&... args) { ((read(args)), ...); }, t); }
    template <typename T, size_t N> inline std::enable_if_t<!std::is_same_v<std::remove_cv_t<T>, char>> read(T (&a)[N]) { for(auto& x : a) read(x); }
    template <typename T> inline std::enable_if_t<is_container_v<T>> read(T& v) { for(auto& x : v) read(x); }

    inline void write(char c) { pc(c); }
    inline void write(const char* s) { while(*s) pc(*s++); }
    inline void write(std::string_view s) { for(char c : s) pc(c); }
    inline void write(bool x) { write(x ? "1" : "0"); }

    template <typename T>
    inline std::enable_if_t<std::is_integral_v<T>> write(T x) {
        if(x == 0) { pc('0'); return; }
        using U = std::make_unsigned_t<T>; 
        U y = static_cast<U>(x); 
        if constexpr (std::is_signed_v<T>) if(x < 0) { pc('-'); y = 0 - y; }
        static char sta[40]; int top = 0; 
        while(y) { sta[top++] = static_cast<char>('0' + (y % 10)); y /= 10; }
        while(top) pc(sta[--top]); 
    }

    inline void write(double x) {
        if(x < 0) { pc('-'); x = -x; }
        x += 0.5e-6; 
        long long int_part = static_cast<long long>(x); 
        write(int_part); pc('.'); 
        x -= int_part; 
        for(int i = 0; i < 6; i++) {
            x *= 10; int d = static_cast<int>(x); 
            pc(static_cast<char>('0' + d)); x -= d; 
        }
    }

    template <typename T1, typename T2> inline void write(const std::pair<T1, T2>& p); 
    template <typename... Ts> inline void write(const std::tuple<Ts...>& t); 
    template <typename T, size_t N> inline std::enable_if_t<!std::is_same_v<std::remove_cv_t<T>, char>> write(const T (&a)[N]); 
    template <typename T> inline std::enable_if_t<is_container_v<T>> write(const T& v); 

    template <typename T1, typename T2, typename... Ts>
    inline void write(const T1& x, const T2& y, const Ts&... rest) {
        write(x); write(y); 
        if constexpr (sizeof...(rest) > 0) { ((write(rest)), ...); }
    }

    template <typename T1, typename T2> inline void write(const std::pair<T1, T2>& p) { write(p.first); pc(' '); write(p.second); }
    template <typename... Ts> inline void write(const std::tuple<Ts...>& t) { std::apply([](const auto&... args) { size_t idx = 0; auto print = [&idx](const auto& arg) { write(arg); if(++idx < sizeof...(Ts)) pc(' '); }; (print(args), ...); }, t); }
    template <typename T, size_t N> inline std::enable_if_t<!std::is_same_v<std::remove_cv_t<T>, char>> write(const T (&a)[N]) { for(size_t i = 0; i < N; i++) { write(a[i]); if(i + 1 < N) pc(' '); } }
    template <typename T> inline std::enable_if_t<is_container_v<T>> write(const T& v) { bool first = true; for(const auto& x : v) { if(!first) { if constexpr (is_container_v<typename T::value_type>) pc('\n'); else pc(' '); } write(x); first = false; } }
}
using FastIO::read; 
using FastIO::write; 
using FastIO::flush; 
const int N=3e5+10,mod=1e9+7; 
int n,a[N];
struct node {
    long long sum,mx,mn; 
} tr[N<<2];
long long calc(int x,long long l,long long r,long long v) {
    if(!v) return 0; 
    if (tr[x].mx<=v) return tr[x].sum;
    if (tr[x].mn>=v) return v*(r-l+1);
    int mid=(l+r)>>1; 
    return calc(x<<1,l,mid,v) + calc(x<<1|1,mid+1,r,min(v,tr[x<<1].mn));
}
void upd(int x,long long l,long long r,long long p,long long v) {
    if(l==r) { tr[x].sum=tr[x].mx=tr[x].mn=v; return; }
    int mid=(l+r)>>1;
    if (p<=mid) upd(x<<1,l,mid,p,v);
    else upd(x<<1|1,mid+1,r,p,v);
    tr[x]=tr[x<<1];
    tr[x].mn=min(tr[x].mn,tr[x<<1|1].mn);
    tr[x].mx=max(tr[x].mx,tr[x<<1|1].mx);
    if (tr[x<<1].mn) tr[x].sum+=calc(x<<1|1,mid+1,r,tr[x<<1].mn);
}
signed main() {
    read(n); 
    long long ans=0;
    for (long long i=1,x;i<=n;i++) {
        read(x); 
        upd(1,0,n,x,i);
        ans+=tr[1].sum;
    }
    write(ans,'\n'); 
    fsh; 
}

---

