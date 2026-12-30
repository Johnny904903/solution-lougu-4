# AT_joisc2013_koala コアラ (Koala)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2013_koala

## 题目描述

有一条数轴，你需要从点 $K$ 走到点 $M$。数轴上有 $N$ 个关键点，第 $i$ 个关键点是 $T_i$，当你**首次**走到这个位置的时候，愉悦度会增加 $B_i$。若你在点 $x$，那么你可以消耗 $A$ 的愉悦度，走到任意距离点 $x$ 不超过 $D$ 的点。求最终走到 $M$ 后的愉悦度最大值。

## 输入格式

第一行五个非负整数 $K,M,D,A,N$。

接下来 $N$ 行每行两个正整数 $T_i,B_i$。

## 输出格式

输出一行一个整数表示答案。

## 提示

- $1\leq N\leq 10^5$；

- $0\leq K<T_1<T_2<\dots<T_n<M\leq 10^9$；

- $1\leq D,A,B_i\leq 10^9$。

## 输入输出样例

### 输入 #1
```
0 10 4 10 2
3 10
8 5
```

### 输出 #1

```
-20
```

### 输入 #2
```
3 42 9 10 8
10 5
12 9
26 7
27 2
30 8
34 6
36 8
40 1
```

### 输出 #2

```
-25
```

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_joisc2013_koala コアラ (Koala)

- 作者：Fire_flys（UID 803348）
- 发布时间：2025-11-23 22:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zkhx1cmn

日本神题，真的牛逼，推出来的时候超级激动。

首先对于这个题，肯定是要用动态规划的，我们先设计出转移方程。

设 $dp_i$ 表示到达第 $i$ 个导师家里并休息后，体力的最大值，由于要走到前理事长的家，且走到那里不会回复体力，所以我们可以把前理事长的家视作第 $n+1$ 个导师的家，然后回复的体力为 $0$；由于初始坐标也不一定在 $0$，所以我们还要把初始坐标也加进去，视作第 $0$ 个导师的家，回复的体力也为 $0$。

那么对于这个暴力的转移方程，是很好想的。对于某个导师 $i$，它的位置可以从前面的导师的位置的最大体力值转移过来，然后我们取最大值，即：

$$\begin{aligned}dp_i=\max(dp_i,dp_j- \lceil \frac{t_i-t_j}{d} \rceil\times a +b_i )   \end{aligned}$$

上面的式子满足 $0\le j<i$，意思是，从前面那个导师走过来要消耗 $dp_j- \lceil \frac{t_i-t_j}{d} \rceil\times a$ 的体力，因为你要刚好走到那个位置所以你要向上取整。

但是这样转移是 $O(n^2)$ 的，考虑优化。

我们知道：

$$\begin{aligned}\lceil \frac{x-y}{d} \rceil=\lfloor \frac{x-y+d-1}{d} \rfloor   \end{aligned}$$

并且：
$$\begin{aligned}\lfloor \frac{x-y+d-1}{d} \rfloor=\lfloor \frac{x}{d} \rfloor-\lfloor \frac{y}{d} \rfloor+(x \bmod d>y\bmod d)    \end{aligned}$$

所以上面那个转移式子的第二项就可以写成：

$$\begin{aligned}dp_j- \lfloor \frac{t_i}{d} \rfloor\times a +\lfloor \frac{t_j}{d} \rfloor\times a-(t_i\bmod d>t_j\bmod d)\times a +b_i    \end{aligned}$$

然后我们把跟 $j$ 有关的项拿出来放到前面，变成：

$$\begin{aligned}dp_j +\lfloor \frac{t_j}{d} \rfloor\times a-(t_i\bmod d>t_j\bmod d)\times a- \lfloor \frac{t_i}{d} \rfloor\times a +b_i    \end{aligned}$$

好的现在如果没有那个余数的限制，那么这个题就是一个非常基础的线段树优化的板子，只需要把前面的那一部分记下来然后放到线段树上后直接转移即可。

但是这个玩意有一个取模的限制，所以我们还得再讨论一下。

我们把那个余数的限制拆开，变成：

$$\begin{aligned}dp_j +\lfloor \frac{t_j}{d} \rfloor\times a-a- \lfloor \frac{t_i}{d} \rfloor\times a +b_i,(t_i\bmod d >t_j\bmod d)   \end{aligned}$$

$$\begin{aligned}dp_j +\lfloor \frac{t_j}{d} \rfloor\times a- \lfloor \frac{t_i}{d} \rfloor\times a +b_i,(t_i\bmod d \le t_j\bmod d)   \end{aligned}$$

那么变成了这个形式后，我们发现转移跟余数有关，且每次转移要从前面余数比当前大的**或比当前小的**转移过来（当然也可能有从相等的情况转移过来）。

所以我们有了一个想法：**按余数为下标来存**。但是模数 $d$ 太大了怎么办？离散化呗，我们先把所有的余数预处理出来，然后把余数离散化，存的时候按照余数离散化后的大小来存。

到了这里，这道题就差不多做完了，只需套上一个线段树板子，然后对于每个 $i$ 去维护 $dp_i +\lfloor \frac{t_i}{d} \rfloor\times a$ 的值即可，转移的时候从前面的最大值转移过来。

还要注意一些细节，比如前面提到的，边界的第 $0$ 个导师家和第 $n+1$ 个导师家别忘了也把余数给处理了。还有一点是初始化要赋一个极小值，这个答案好像最小能去到 $-10^{18}$。

::::success[AC code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10,inf=-8e18;
int k,m,d,a,n,stx,enx;
int dp[N],t[N],b[N];//dp[i]表示到第i个导师家里歇息的最大体力值
//(x-y+d-1)/d=x/d-y/d+(x%d>y%d) 
int f[N]; 
struct BIT{
	int t[N<<2];//存距离取模的余数为r的dp最大值 
	inline void push_up(int x){
		t[x]=max(t[x*2],t[x*2+1]);
		return;
	}
	inline void build(int l,int r,int x){
		t[x]=inf;
		if(l==r)return;
		int mid=l+r>>1;
		build(l,mid,x*2);
		build(mid+1,r,x*2+1);
		return;
	}
	void update(int pos,int l,int r,int x,int k){
		if(l==r){
			t[x]=max(t[x],k);
			//if(k==0)cout<<"pos="<<pos<<" l="<<l<<" r="<<r<<" t[x]="<<t[x]<<" x="<<x<<"\n";
			return;
		}
		int mid=l+r>>1;
		if(pos<=mid)update(pos,l,mid,x*2,k);
		else update(pos,mid+1,r,x*2+1,k);
		push_up(x);
	}
	inline int ask(int L,int R,int l,int r,int x){
		//if(L==R&&R==3)cout<<"x="<<x<<" l="<<l<<" r="<<r<<"\n";
		if(L<=l&&r<=R)return t[x];
		int mid=l+r>>1,res=inf;
		if(L<=mid)res=max(res,ask(L,R,l,mid,x*2));
		if(R>mid)res=max(res,ask(L,R,mid+1,r,x*2+1));
		return res; 
	}
}tree; 
vector<int> g;
int r[N],mp[N];//表示第i个坐标对d取模的余数（离散化后）,mp映射原来余数 
//dp[i]=dp[j]-(t[i]-t[j]+d-1)/d*a+b[i] = dp[j]+a* (t[j]/d) -a *(t[i]%d>t[j]%d) -a*(t[i]/d)+b[i] 
void lisanhua(){
	r[0]=stx%d,r[n]=enx%d;
	g.push_back(r[0]);g.push_back(r[n]);
	sort(g.begin(),g.end());
	g.erase(unique(g.begin(),g.end()),g.end());
	for(int i=0;i<=n;i++){
		int rr=r[i];
		r[i]=lower_bound(g.begin(),g.end(),r[i])-g.begin()+1;
		mp[r[i]]=rr;
	}
	return;
} 
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>stx>>enx>>d>>a>>n;
	for(int i=1;i<=n;i++){
		cin>>t[i]>>b[i],dp[i]=inf;
		r[i]=t[i]%d;
		g.push_back(r[i]);
	}
	t[0]=stx;b[0]=0;
	n++;t[n]=enx;b[n]=0;
	lisanhua();dp[0]=0;
	int maxn=n+5;
	tree.build(1,maxn,1);
	//cout<<"maxn="<<maxn<<"\n";
	//cout<<"r[0]="<<r[0]<<"\n";
	tree.update(r[0],1,maxn,1,a*(t[0]/d));
	for(int i=1;i<=n;i++){
		int res1=tree.ask(1,r[i],1,maxn,1);//余数小于t[i]%d的部分 
		int res2=tree.ask(r[i],maxn,1,maxn,1);//余数大于等于它的部分 
		dp[i]=max(res1-a*(t[i]/d)-a+b[i],res2-a*(t[i]/d)+b[i]);
		tree.update(r[i],1,maxn,1,dp[i]+a*(t[i]/d));//修改 
	//	cout<<"res1="<<res1<<" res2="<<res2<<" dp["<<i<<"]="<<dp[i]<<" r["<<i<<"]="<<r[i]<<"\n";
	}
	cout<<dp[n]<<"\n";
	return 0;
}
```

::::

---

### 题解 2：题解：AT_joisc2013_koala コアラ (Koala)

- 作者：forever516（UID 808773）
- 发布时间：2025-11-22 14:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rmqtseza

挺猎奇的一道题，确实难想。

# 题意
起点为 $K$，终点为 $M$，保证 $K < M$。

中间有 $N$ 个导师家，坐标 $T_1 < T_2 < \dots < T_N$，且 $K < T_1 < \dots < T_N < M$。
每次跳跃距离 $d$ 满足 $1 \le d \le D$，且只能向终点方向跳。

每跳一次，体力减少 $A$。

如果跳到一个位置正好是某个导师家，可以选择住宿一次，体力增加 $B_i$（每个导师家只能住一次），我们希望到终点时体力尽可能大。

# 解法
先考虑暴力解法，因为这题其他值都很大，考虑从 $n$ 入手。考虑设 $f_i$ 表示到第 $i$ 个导师家并住宿的最大体力值。

不难得到转移式：
$$f_i = \max_{j=0}^{i-1} \left( f_i, f_j - A \times \left\lceil \frac{t_i - t_j}{D} \right\rceil + b_i \right)$$
当然，不难得到二十分代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define F(i,a,b) for(int i=(a);i<=(b);i++)
const int N=1e5+10,inf=-1e18;
int k,m,d,a,n,t[N],b[N],f[N],vis[N];
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>k>>m>>d>>a>>n;
	t[0]=k,t[n+1]=m;
	fill(f,f+n+10,inf);f[0]=0;
	F(i,1,n)cin>>t[i]>>b[i];
	F(i,1,n+1)F(j,0,i-1)f[i]=max(f[i],f[j]-a*((t[i]-t[j]+d-1)/d)+b[i]);
	cout<<f[n+1]<<"\n";
	return 0;
}
```
然后，我们就要考虑优化了。上述转移式显然是 $O(n^2)$ 的，会超时。我们此时仔细想，从一个出发点 $x$ 到一个导师家 $t$，会出现两种情况：
1. $(t - x) \bmod D = 0$，则表示我们可以一直前进，每次长度都为 $D$。
2. $(t - x) \bmod D > 0$，则表示我们走了若干步，每次步长为 $D$ 后，还需要再走一步，处理残余距离。

此时可以发现，转移的瓶颈在于不同转移点的残余距离不同，无法高效处理。

观察可得，所有到 $T_i$ 的距离模 $D$ 同余的转移点，是否需要额外增加跳跃是一致的（即要么都加，要么都不加）。

注意，这个性质非常重要，是后面使用线段树优化的关键！

::::info[细节]
设 $\Delta d = T_i - T_{i-1}$，$l = \Delta d \bmod D$，$k = \left\lfloor \frac{\Delta d}{D} \right\rfloor$，则：
$$\Delta d = k \times D + l$$
我们设 $md_x = x \bmod D$，$md_y = y \bmod D$，则可以分类讨论：
1. 若 $md_x \ge l$：则证明可以将残余距离拼起来，不用额外走一步。
2. 若 $md_x < l$：则证明不可以将残余距离拼起来，需要额外走一步。

从这里可以发现，不额外跳跃的转移点在余数上是一段连续的区间。那么具体是什么样？

### 情况一
如果 $r = 0$，那么 $T_i - x$ 正好是 $D$ 的整数倍，需要 $q$ 次跳跃。
$$\text{jumps}_1 = q$$

### 情况二
如果 $r > 0$，那么需要 $q$ 次完整跳跃（每次 $D$ 距离），再加上 $1$ 次跳跃来覆盖剩下的 $r$ 距离。
$$\text{jumps}_1 = q + 1$$

所以：
$$\text{jumps}_1 = q + [r > 0]$$
其中 $[r > 0]$ 是指示函数（$r > 0$ 时为一，否则为零）。

当我们考虑从 $x$ 跳到 $T_{i+1}$ 时：
$$T_{i+1} - x = (T_i - x) + \Delta d = qD + r + kD + l = (q + k)D + (r + l)$$
其中 $k = \left\lfloor \frac{\Delta d}{D} \right\rfloor$，$l = \Delta d \bmod D$。

然后根据 $r + l$ 与 $D$ 的大小关系，判断是否需要额外跳跃：
- 如果 $r + l < D$：跳跃次数 $= q + k + [r + l > 0]$
- 如果 $r + l \ge D$：跳跃次数 $= q + k + 1 + [r + l - D > 0]$

此时又可以发现，$q$ 是可以不用管的，因为只要知道距离就一定可以算出来，问题是怎么高效处理余数 $r$。
::::

此时，我们直接考虑对于余数建立线段树，用线段树维护每个余数对应的最大 $f$ 值。

当然，因为这题 $D$ 非常大，需要考虑对余数离散化（确实猎奇，但就是这样），然后再在余数上建线段树。

每次转移时，只需要考虑查询 $[l, D-1]$ 区间的最大值（对应不需要额外跳跃）和 $[0, l-1]$ 区间的最大值（对应需要额外跳跃）最后用当前值，更新当前关键点的最优值。

注意，最后我们使用线段树转移的值是基于余数的，最后还需要加上整除部分！

代码不难得到，具体如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define F(i,a,b) for(int i=(a);i<=(b);i++)
#define pt array<int,2> 
const int N=1e5+10,inf=-1e18;
int k,m,d,a,n,cc,t[N<<2];
struct home{int t,b;}h[N];
#define ls p<<1
#define rs p<<1|1
#define pp(p) t[p]=max(t[ls],t[rs])
void build(int p,int l,int r){
	t[p]=inf;
	if(l==r)return;
	int mid=(l+r)>>1;
	build(ls,l,mid),build(rs,mid+1,r);
	pp(p);
}
void update(int p,int l,int r,int pos,int k){
	if(l==r)return t[p]=max(t[p],k),void();
	int mid=(l+r)>>1;
	if(pos<=mid)update(ls,l,mid,pos,k);
	else update(rs,mid+1,r,pos,k);
	pp(p); 
}
int query(int p,int l,int r,int ql,int qr){
	if(ql>r||qr<l)return inf;
	if(ql<=l&&r<=qr)return t[p];
	int mid=(l+r)>>1;
	return max(query(ls,l,mid,ql,qr),query(rs,mid+1,r,ql,qr));
}
int move(int x,int y){
	x%=y;
	if(x==0)x+=y;
	return x;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>k>>m>>d>>a>>n;m-=k;
	set<int>pos;map<int,int>mp; 
	F(i,1,n)cin>>h[i].t>>h[i].b,h[i].t-=k,pos.insert(move(h[i].t,d));
	k=0;pos.insert(move(m,d));pos.insert(d);h[n+1]={m,0};
	for(int x:pos)mp[x]=++cc;
	int nd=mp[d];
	build(1,1,cc);update(1,1,cc,nd,0);
	F(i,1,n+1){
		int x=move(h[i].t,d),ps=mp[x];
		int small=query(1,1,cc,1,ps-1),big=query(1,1,cc,ps,cc),res=max(big,small-a)+h[i].b;
		update(1,1,cc,ps,res);
	}
	int final=mp[move(m,d)],cnt=m/d+(m%d?1:0);
	cout<<(query(1,1,cc,final,cc)-cnt*a)<<"\n";
	return 0;
}
```

---

### 题解 3：题解：AT_joisc2013_koala コアラ (Koala)

- 作者：是青白呀（UID 359270）
- 发布时间：2024-08-13 20:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3plrg4qm

## Translation

有一条数轴，你需要从点 $K$ 走到点 $M$。数轴上有 $N$ 个关键点，第 $i$ 个关键点是 $T_i$，你走到这个位置的时候，愉悦度会增加 $B_i$。当你在点 $x$ 的时候，你可以消耗 $A$ 的愉悦度，走到任意距离 $x$ 不超过 $D$ 的点。求最终走到 $M$ 后的愉悦度最大值。$N\leq 10^5$，$0\leq K<T_1<T_2<\dots<T_n<M\leq 10^9$，$1\leq B_i\leq 10^9$。

## Solution

不难发现，全过程中只会向数轴的正方向跳。

首先有一个朴素的暴力 dp：将 $K$ 看作第 $0$ 个关键点，$M$ 看作第 $N+1$ 个关键点，设 $dp_i$ 表示走到第 $i$ 个关键点的最大愉悦度，转移时枚举上一个经过的点，然后计算中间的距离需要跳几次即可。由于 $B_i$ 为正，不合法一定不优，故不用考虑跳的途中踩到了其它关键点的情况。

不妨套路地考虑线段树维护转移点。当当前考虑的关键点从 $i$ 变为 $i+1$ 时，前面所有的转移点需要跳的距离都会增加 $\Delta d=T_{i+1}-T_i$，因此跳跃次数会整体增加 $\lfloor \frac{\Delta d}{D}\rfloor$。但对于剩下的残余距离 $l=\Delta d\bmod D$，有的转移点需要额外增加一次跳跃，有的可以和跳到 $i$ 处的残余距离拼合到一起，不用额外增加跳跃次数。这是不好处理的。

进一步观察可以发现，所有到 $T_i$ 距离模 $D$ 同余的转移点，是否增加那一次跳跃是一致的，且不增加那一次跳跃的转移点在余数上是一段连续的区间：$[0+[l\bmod D\neq 0],d-l\bmod D]$。因此，若设 $md_i=T_i\bmod D$，则不增加那一次跳跃的转移点在 $md$ 上是 $O(1)$ 段连续的区间。我们求出 $O(n)$ 个有效的 $md$ 值，将每个转移点挂在其对应的 $md$ 值处，用线段树维护每个 $md$ 值对应的实际转移点的最大 $dp$ 值即可。

线段树上需要支持区间加、单点取 $\max$、全局求最大值。这是朴素的。总时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define rep(i,j,k) for(int i=j;i<=k;i++)
#define repp(i,j,k) for(int i=j;i>=k;i--)
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define mp make_pair
#define sec second
#define fir first
#define pii pair<int,int>
#define lowbit(i) i&-i
#define int long long
#define qingbai 666
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int N=1e5+10,M=6,S=(1<<15)+5,inf=(ll)4e18+7,mo=1e9+7;
const double eps=1e-8;
void read(int &p){
	int x=0,w=1;
	char ch=0;
	while(!isdigit(ch)){
		if(ch=='-')w=-1;
		ch=getchar();
	}
	while(isdigit(ch)){
		x=(x<<1)+(x<<3)+ch-'0';
		ch=getchar();
	}
	p=x*w;
}
int k,m,d,del,n;
int pos[N],mod[N],val[N];
int dp[N];
struct seg{
    int t[4*N],tag[4*N];
    void pushup(int x){
        t[x]=max(t[ls(x)],t[rs(x)]);
    }
    void pushdown(int x){
        t[ls(x)]+=tag[x],t[rs(x)]+=tag[x],tag[ls(x)]+=tag[x],tag[rs(x)]+=tag[x],tag[x]=0;
    }
    void build(int x,int le,int ri){
        if(le==ri){
            t[x]=-inf;
            return ;
        }
        int mid=(le+ri)>>1;
        build(ls(x),le,mid),build(rs(x),mid+1,ri);
        pushup(x);
    }
    void add(int x,int le,int ri,int ql,int qr,int v){
        if(ql>qr)return;
        if(ql<=le&&qr>=ri){
            t[x]+=v;
            tag[x]+=v;
            return;
        }
        pushdown(x);
        int mid=(le+ri)>>1;
        if(ql<=mid)add(ls(x),le,mid,ql,qr,v);
        if(qr>mid)add(rs(x),mid+1,ri,ql,qr,v);
        pushup(x);
    }
    void modify(int x,int le,int ri,int p,int v){
        if(le==ri){
            t[x]=max(t[x],v);
            return;
        }
        pushdown(x);
        int mid=(le+ri)>>1;
        if(p<=mid)modify(ls(x),le,mid,p,v);
        else modify(rs(x),mid+1,ri,p,v);
        pushup(x);
    }
}T;
int lsh[N],cntl=0;
void addrg(int le,int ri,int v){
    if(le>ri)return;
    le=lower_bound(lsh+1,lsh+cntl+1,le)-lsh;
    ri=upper_bound(lsh+1,lsh+cntl+1,ri)-lsh-1;
    T.add(1,1,cntl,le,ri,v);
}
signed main(){
    freopen("a.in","r",stdin);
    freopen("a.out","w",stdout);
    read(k),read(m),read(d),read(del),read(n);
    int ans=0;
    rep(i,1,n)
        read(pos[i]),read(val[i]),ans+=val[i];
    pos[0]=k,pos[n+1]=m;
    rep(i,0,n+1)
        mod[i]=pos[i]%d,lsh[++cntl]=mod[i];
    sort(lsh+1,lsh+cntl+1),cntl=unique(lsh+1,lsh+cntl+1)-lsh-1;
    rep(i,0,n+1)
        mod[i]=lower_bound(lsh+1,lsh+cntl+1,mod[i])-lsh;
    T.build(1,1,cntl);
    rep(i,1,n+1)
        dp[i]=-inf;
    T.modify(1,1,cntl,mod[0],0);
    rep(i,1,n+1){
        //1.modify the value.
        int ddel=pos[i]-pos[i-1],num=ddel/d,lst=ddel%d;
        T.add(1,1,cntl,1,cntl,-(num+1)*del);
        int le=lst?1:0,ri=min(d-lst,d-1),nl,nr;
        nl=max(0ll,lsh[mod[i-1]]-ri),nr=lsh[mod[i-1]]-le;
        addrg(nl,nr,del);
        nl=max(lsh[mod[i-1]]+1,lsh[mod[i-1]]-ri+d),nr=min(d-1,lsh[mod[i-1]]-le+d);
        addrg(nl,nr,del);
        //2.get the answer
        dp[i]=max(dp[i],T.t[1]+val[i]);
        //3.update the value.
        T.modify(1,1,cntl,mod[i],dp[i]);
    }
    printf("%lld\n",dp[n+1]);
    return 0;
}
```

---

