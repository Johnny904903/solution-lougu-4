# AT_abc466_e [ABC466E] Range Flip

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心, 线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc466_e

## 题目描述

有 $N$ 张卡片排成一列，卡片的编号分别为 $1,2,\ldots,N$。

第 $i$ 张卡片的正面写有整数 $A_i$，背面写有整数 $B_i$。初始时，所有卡片均为正面朝上。

你最多可以进行 $K$ 次以下操作：

* 选择满足 $1\le l\le r\le N$ 的整数 $l,r$；
* 对于所有满足 $l\le i\le r$ 的整数 $i$，将第 $i$ 张卡片翻面。

翻面是指：将操作前朝下的一面翻到朝上。

请你求出所有操作结束后，各张卡片朝上的一面所写整数之和的最大值。

## 输入格式

输入从标准输入读入，格式如下：

> $ N $   $ K $   $ A_1 $   $ B_1 $   $ A_2 $   $ B_2 $   $ \vdots $   $ A_N $   $ B_N $

## 输出格式

输出能够得到的最大总和。

## 样例

### 样例输入 #1

```text
7 2
2 1
6 9
3 5
9 2
4 8
7 4
5 6
```

### 样例输出 #1

```text
45
```

### 样例输入 #2

```text
5 6
9 6
3 2
8 1
7 5
8 4
```

### 样例输出 #2

```text
35
```

### 样例输入 #3

```text
9 1
2 7
9 4
1 1
6 1
3 4
8 9
1 2
7 5
3 9
```

### 样例输出 #3

```text
47
```

## 提示

### 样例解释 1

第一次操作选择 $l=2,r=5$，第二次操作选择 $l=4,r=4$。

操作结束后，按照卡片编号顺序，各张卡片朝上的数分别为：

$$
2,9,5,9,8,7,5
$$

它们的总和为：

$$
2+9+5+9+8+7+5=45
$$

### 样例解释 2

可以一次操作也不进行。

此时所有卡片仍然正面朝上，总和为：

$$
9+3+8+7+8=35
$$

## 数据范围

* $1\le N\le 2\times 10^5$
* $1\le K\le 10$
* $1\le A_i,B_i\le 10^9$
* 输入的所有数均为整数

By GPT-5.6

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：kongliheng（UID 1425185）
- 发布时间：2026-07-12 11:15
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/dxe6qsg9

### 题意
给你 $n$ 张卡牌，每张卡牌有正面数值 $A_i$ 和反面数值 $B_i$。你可以选择两个整数 $l$ 和 $r$（$1 \le l \le r \le n$），将区间 $[l, r]$ 内的所有卡牌翻转（正面变反面，反面变正面）。这种操作最多执行 $k$ 次。初始时所有卡牌均正面朝上，显示数值 $A_i$；翻转后显示反面数值 $B_i$。目标是最大化最终显示的数值之和。

### 分析
- $1 \le n \le 2 \times 10^5$
- $1 \le k \le 10$

根据题目性质，容易想到使用动态规划（DP）。由于 $n$ 的范围较大，可以排除区间 DP 的做法。注意到 $k$ 很小，可以初步设定 DP 状态。

$dp_{i,j}$ 表示考虑到第 $i$ 张卡牌，已经执行了 $j$ 次翻转操作时的最大值。但这种状态无法体现区间翻转的特性，因为它只能处理单点操作。由于区间 DP 不可行，我们考虑在原状态基础上增加一维，表示当前位置是否被翻转操作覆盖。

$dp_{i,j,k}$ 表示考虑到第 $i$ 张卡牌，已经执行了 $j$ 次操作，且 $k=0$ 表示第 $i$ 张卡牌未被翻转（显示正面），$k=1$ 表示被翻转（显示反面）。

设定状态后，考虑状态转移，可分为以下两种情况：

- 当 $k=0$ 时，表示第 $i$ 张卡牌未被翻转。此时可以从上一张卡牌未被翻转或已被翻转的状态转移而来，转移方程为：  
  $dp_{i,j,0} = \max(dp_{i-1,j,0}, dp_{i-1,j,1}) + A_i$。  
  由于当前卡牌显示正面，故加上 $A_i$。

- 当 $k=1$ 时，表示第 $i$ 张卡牌被翻转。转移时有两种可能：
  1. 和上一张卡牌属于同一次翻转区间，此时 $j$ 不变，从 $dp_{i-1,j,1}$ 转移；
  2. 新开一个翻转区间，此时操作次数增加 $1$，从 $dp_{i-1,j-1,0}$ 转移。
  转移方程为：$dp_{i,j,1} = \max(dp_{i-1,j,1}, dp_{i-1,j-1,0}) + B_i$。
  由于当前卡牌显示反面，故加上 $B_i$。

需要注意，不可达状态应设为极小值，避免对后续转移产生影响。

:::success[最后代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
// #define int __int128
// #define int unsigned long long
const int N = 2e5 + 10, K = 15;
int n, k;
int a[N], b[N], dp[N][K][2]; // dp[i][j][k]  表示到了第i个，一共翻了j个，k=0不翻，k=1翻
signed main () {
	ios::sync_with_stdio (false);
	cin.tie (0), cout.tie (0);
	cin >> n >> k;
	for (int i = 1; i <= n; i++) cin >> a[i] >> b[i];
	memset (dp, 0, sizeof dp);
	dp[0][0][0] = 0;
	for (int i = 1; i <= n; i++) {
		dp[i][0][0] = dp[i - 1][0][0] + a[i]; // 特判一下j=0，因为j=0是k!=1
		for (int j = 1; j <= k; j++) {
			dp[i][j][0] = max ({dp[i - 1][j][0], dp[i - 1][j][1]}) + a[i];
			dp[i][j][1] = max ({dp[i - 1][j - 1][0], dp[i - 1][j][1]}) + b[i];
		}
	}
	int ans = 0;
	for (int j = 0; j <= k; j++) {
		ans = max ({ans, dp[n][j][0], dp[n][j][1]});
	}
	cout << ans << "\n";
	return 0;
}
```
:::

最后如果有错误请大家能指出，谢谢了各位。

---

### 题解 2：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：zwenqiyu（UID 1435024）
- 发布时间：2026-07-13 07:53
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/fnkewdab

## E - Range Flip

提供一个好想、好写的 DP 做法。

### 题目描述

给你 $N$ 张有正反两面的卡牌排成一排，卡牌正反面写有不同的权值，初始均是正面。你有 $K$ 次机会，可以区间翻转卡牌。问你做若干次翻转之后，所有卡牌朝上那一面权值之和最大是多少？

### 题目分析

首先，当选择的区间有交集时，就会对一个位置进行多次翻转，而这种情况我们可以把他转化成区间无交集的形式，因为两次翻转是可以互相抵消的，所以我们就可以用一个布尔变量记录这个位置是否在一个翻转区间里。

然后我们就能发现这个事情可以 DP，设 $f_{i,j,0/1}$ 表示考虑到第 $i$ 位，此时已经用了 $j$ 次翻转机会，以及此时是否处于翻转区间里面。

转移方程即为

$$f_{i,j,0}\gets\max{f_{i-1,j,0},f_{i-1,j,1}}+a_i$$

$$f_{i,j,1}\gets\max{f_{i-1,j,1},f_{i-1,j-1,0}}+b_i$$

意思分别是当前位置不在翻转区间内，就可以继承前一个的答案（这个不论前一个是否在翻转区间内都是可以转移的）并加上卡牌正面的权值。

以及这个位置在翻转区间内部时，可以跟在上一个的翻转区间后面或者使用一次翻转机会翻转这个位置并加上卡牌反面的权值。

初值设 $f_{0,0,0}\gets0$，答案取最大值即可。

时间复杂度是 $O(NK)$。

### 代码

代码非常简短。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define int long long
#define db(x) do{ cerr<<x<<' '; }while(0)
// #define linux
using namespace std;
#ifdef linux
	#define getchar getchar_unlocked
#endif
inline ll read(){
	ll x=0;int f=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-') f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9'){
		x=x*10+c-'0';
		c=getchar();
	}
	return x*f;
}
void fre(){
	freopen("a.in","r",stdin);
	freopen("a.out","w",stdout);
}
const int N=200010;
int n,k,a[N],b[N];
ll f[N][13][2];
signed main(){
//	fre();
	n=read(),k=read();
	for(int i=1;i<=n;i++) a[i]=read(),b[i]=read();
	memset(f,0xef,sizeof(f));
	f[0][0][0]=0;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=k;j++){
			f[i][j][0]=max({f[i-1][j][0],f[i-1][j][1]})+a[i];
			if(j) f[i][j][1]=max({f[i-1][j][1],f[i-1][j-1][0]})+b[i];
		}
	}
	ll ans=-1e18;
	for(int j=0;j<=k;j++) ans=max({ans,f[n][j][0],f[n][j][1]});
	cout<<ans;
	return 0;
}
```

---

### 题解 3：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：Nova_Kite（UID 1064195）
- 发布时间：2026-07-13 08:09
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/3eyr6kpm

# E - Range Flip

### 前言

本题做法还是挺多的，这里提供一种经典贪心求最大子段和做法。

### 题目思路

我们发现对于每次对区间 $l,r$ 区间反转操作后，新得到的贡献本质上就是 $ \sum \limits _{i=l} ^r b_i - \sum \limits _{i=l} ^r a_i$，通过手推几个样例后，我们发现最优策略都可以转变为反转几个完全不交的区间，这启发我们对于每次的反转操作，放在当前情况下，同样也是局部最优的，这里符合贪心的性质，所以我们预处理出来一个 $c_i=b_i-a_i$，那么问题就转变为了求 $c$ 的最大子段和，我在处理最大子段和的时候，记录了一个 $d_i$ 表示如果钦定必须选第 $i$ 个反转，那么反转贡献最大时对应的反转区间，那么转移如下：

```c++
if(dp[i-1]>0) {
    dp[i]=dp[i-1]+c[i];
    d[i]=d[i-1],d[i].second++;
}else d[i]={i,i},dp[i]=c[i];
```

翻转过后，除了更新答案，记得交换 $a_i,b_i$，并记得再次处理一遍 $c$，为下一次的反转做贡献。由于本题不强制翻转 $k$ 次，所以当发现没有任何子段可以使答案更大时，直接退出即可，时间复杂度 $O(nk)$，空间复杂度 $O(n)$。

```c++
#include<bits/stdc++.h>
#define int long long
#define pir pair<int,int>
using namespace std;
typedef long long ll;
const int N=5e5+5;

inline ll read()
{
    ll x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-'0';c=getchar();}
    return x*f;
}

int n,b[N],a[N],c[N],sum,k;
pir d[N];
ll dp[N];

signed main(){
    n=read(),k=read();
    for(int i=1;i<=n;i++) a[i]=read(),b[i]=read(),c[i]=b[i]-a[i],sum+=a[i];
        
    for(int i=1;i<=k;i++) {
        int maxx=0,l=0,r=0;
        for(int i=1;i<=n;i++) {
            if(i==1) {
                dp[i]=c[i];
                d[i]={1,1};
            }
            else {
                if(c[i]<dp[i-1]+c[i]) {
                    dp[i]=max(c[i],dp[i-1]+c[i]);
                    d[i]=d[i-1];
                    d[i].second++;
                }
                else d[i]={i,i},dp[i]=c[i];
            }
            if(maxx<dp[i]) {
                maxx=max(dp[i],maxx);
                l=d[i].first,r=d[i].second;
            }
        }
        if(!l && !r) break;
        for(int i=l;i<=r;i++) {
            sum-=a[i];
            sum+=b[i];
            swap(a[i],b[i]);
        }
        for(int i=1;i<=n;i++) c[i]=b[i]-a[i],dp[i]=0;
    }
    printf("%lld",sum);
    return 0;
}
//code submission time--- 7.11 --- E - Range Flip
```

如有问题请指出，感谢阅读，谢谢喵\~\~\~

---

### 题解 4：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：Kethle_Vin（UID 1431410）
- 发布时间：2026-07-11 21:41
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/j4g1zk33

因为我暗恋线段树，所以搞了一个能 $O(n)$ 做的线段树做法。依旧理论复杂度最优解。
# 题意
$n$ 张牌，$i$ 号牌正面有一个数 $a_i$，背面有一个数 $b_i$，可以进行至多 $k$ 次操作，每次任选一对 $l$ 和 $r$，将此牌翻转，得点为最终朝上的数字之和，初始正面向上。
# 解题
似乎是反悔贪心或动态规划，但我的反悔贪心技术太菜了，又发现 $k$ 很小，可以搞一个 $O(kn\log n)$ 或 $O(n)$ 复杂度的东西，于是考虑线段树。

根据贪心的思想，令 $c_i=a_i-b_i$，那么为了收益最大化，翻转 $\sum_l^r c_i < 0$ 且 $\sum_l^r c_i$ 最小的区间 $[l,r]$ 一定是最优的，那么可以利用线段树维护 $c$ 数组求出 $l$ 和 $r$。

## 实现
仿照[小白逛公园](https://www.luogu.com.cn/problem/P4513)的思路对于线段树上的一个节点，存储 $lmin$，$rmin$，$lc$，$lmin$，$rc$，$lp$，$rp$，$dat$，$sum$，$lmin$ 表示包含左端点的最小子段和，$lp$ 表示 $lmin$ 的右端点，$dat$ 表示该节点代表的区间的最小子段和，$sum$ 表示该节点代表的区间的区间和，$lc$ 表示 $dat$ 的左端点，同理可以设出 $rmin$ 和 $rp$ 以及 $rc$。

那么修改、询问就都很好写了。

那么操作 $k$ 次，每次令 $l$ 等于询问出来的 $lc$，令 $r$ 等于询问出来的 $rc$，暴力翻转 $l$ 到 $r$ 的卡牌，记录一下当前牌朝上的一面是正面还是反面就行了，这里其实可以写个翻转函数再加个懒标记，这样就能让 $k$ 次操作的复杂度变成 $O(k \log n)$ 的。对于判断最终每张牌的朝向，设 $T_i$ 表示 $i$ 号牌的翻转次数，令 $T_i$ 为偶数时正面朝上，反之则反面朝上，每次操作相当于再 $T$ 数组上区间加 $1$，可以搞个差分数组最后对 $2$ 取模判断翻转次数的奇偶性。此时复杂度瓶颈在 $O(n)$ 的建树上，就搞出了线性做法，不过会有点麻烦，所以我赛时打的暴力。暴力也能过，只不过 $k$ 次操作复杂度变为 $O(kn \log n)$ 的了。当询问到的最小子段和非负时，就没必要继续了，因为此时已经达到最优状态了，继续操作只会更劣。

操作完之后，答案就是此时所有卡牌朝上的一面的权值和。

## 复杂度
懒标记修改的话瓶颈在读入和建树上，复杂度 $O(n+k \log n)$，因为这题中 $k \log n$ 远小于 $n$，可看作 $O(n)$ 复杂度，理论复杂度比反悔贪心或动态规划更优。这样的话即使把 $k$ 加强到 $10^5$ 级别也能做，而此时 $O(kn)$ 的动态规划就死了。暴力改的话瓶颈在操作上，复杂度 $O(kn \log n)$。
# 代码
这里写的是 $O(kn \log n)$ 的暴力代码。
:::success[代码]
```cpp
#include<bits/stdc++.h>
#define re ree()
#define ls(x) (x<<1)
#define rs(x) ((x<<1)|1)
#define LL long long
#define pii pair<int,int>
#define pll pair<long long,long long>
#define debug(x) cout<<'\n'<<#x<<':'<<x<<'\n';
using namespace std;
long long ree()																										{long long x=0,f=1;char c=0;while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}while(c>='0'&&c<='9'){x=(x<<3)+(x<<1)+(c-'0');c=getchar();}return x*f;}
const long long maxn=2e5+7;
long long a[maxn],c[maxn],b[maxn],n,m,k,ans,bo[maxn];
struct Segment{
	long long l,r,dat,lmax,rmax,lc,rc,lp,rp,sum;//lp:r of lmax,rp:l of rmax
}t[maxn<<2];
void chall(int x)
{
	t[x].sum=t[ls(x)].sum+t[rs(x)].sum;
	if(t[ls(x)].lmax>t[rs(x)].lmax+t[ls(x)].sum){
		t[x].lmax=t[rs(x)].lmax+t[ls(x)].sum;
		t[x].lp=t[rs(x)].lp;
	}
	else{
		t[x].lmax=t[ls(x)].lmax;
		t[x].lp=t[ls(x)].lp;
	}
	if(t[rs(x)].rmax>t[ls(x)].rmax+t[rs(x)].sum){
		t[x].rmax=t[ls(x)].rmax+t[rs(x)].sum;
		t[x].rp=t[ls(x)].rp;
	}
	else{
		t[x].rmax=t[rs(x)].rmax;
		t[x].rp=t[rs(x)].rp;
	}
    t[x].dat=t[x*2].dat;
    t[x].lc=t[x<<1].lc;
    t[x].rc=t[x<<1].rc;
    if(t[x].dat>t[x*2+1].dat){
    	t[x].dat=t[rs(x)].dat;
    	t[x].lc=t[rs(x)].lc;
    	t[x].rc=t[rs(x)].rc;
	}
	if(t[x].dat>t[x*2].rmax+t[x*2+1].lmax){
		t[x].dat=t[x*2].rmax+t[x*2+1].lmax;
		t[x].lc=t[ls(x)].rp;
		t[x].rc=t[rs(x)].lp;
	}
}
void build(int p,int lft,int rgt){
	t[p].l=lft;
	t[p].r=rgt;
	if(lft==rgt){
		t[p].dat=a[lft];
		t[p].lmax=a[lft];
		t[p].rmax=a[lft];
		t[p].sum=a[lft];
		t[p].lc=lft;
		t[p].rc=lft;
		t[p].lp=lft;
		t[p].rp=lft;
		return ;
	}
	int mid=(lft+rgt)>>1;
	build(p<<1,lft,mid);
	build((p<<1)+1,mid+1,rgt);
	chall(p);
	return ;
}
void change(int p,int x,long long v){
	if(t[p].l==t[p].r){
		t[p].dat=v;
		t[p].sum=v;
		t[p].lmax=v;
		t[p].rmax=v;
		t[p].lc=t[p].l;
		t[p].rc=t[p].r;
		t[p].lp=t[p].l;
		t[p].rp=t[p].r;
		return ;
	}
	int mid=(t[p].l+t[p].r)>>1;
	if(x<=mid){
		change(p<<1,x,v);
	}
	else{
		change((p<<1)+1,x,v);
	}
	chall(p);
	return ;
}
Segment ask(int p,int lft,int rgt){
	if(lft<=t[p].l&&rgt>=t[p].r){
		return t[p];
	}
	long long mid=(t[p].l+t[p].r)>>1,val=0;
	if(rgt<=mid){
		return ask(p<<1,lft,rgt);
	}
	else if(lft>mid){
		return ask((p<<1)+1,lft,rgt);
	}
	else{
        Segment res,x,y;
		x=ask(p*2,lft,rgt);
		y=ask(p*2+1,lft,rgt);
		res.sum=x.sum+y.sum;
		if(x.lmax<x.sum+y.lmax){
			res.lp=x.lp;
			res.lmax=x.lmax;
		}
		else{
			res.lp=y.lp;
			res.lmax=x.sum+y.lmax;
		}
		if(y.rmax<x.rmax+y.sum){
			res.rmax=y.rmax;
			res.rp=y.rp;
		}
		else{
			res.rmax=x.rmax+y.sum;
			res.rp=x.rp;
		}
		res.dat=x.dat;
		res.lc=x.lc;
		res.rc=x.rc;
		if(y.dat<res.dat){
			res.dat=y.dat;
			res.lc=y.lc;
			res.rc=y.rc;
		}
		if(x.rmax+y.lmax<res.dat){
			res.dat=x.rmax+y.lmax;
			res.lc=x.rp;
			res.rc=y.lp;
		}
        return res;
    }
}
int main(){
	n=re,k=re;
	for(int i=1;i<=n;i++){
		c[i]=re;
		b[i]=re;
		a[i]=c[i]-b[i];
	}
	build(1,1,n);
	for(int i=1;i<=k;i++){
		int l,r;
		Segment tmp=ask(1,1,n);
		l=tmp.lc;
		r=tmp.rc;
		if(tmp.dat>0){
			break;
		}
		for(int j=l;j<=r;j++){
			change(1,j,-a[j]);
			a[j]=-a[j];
			bo[j]^=1;
		}
	}
	for(int i=1;i<=n;i++){
		if(bo[i]){
			ans+=b[i];
		}
		else{
			ans+=c[i];
		}
	}
	cout<<ans;
	return 0;
}
```

:::

---

### 题解 5：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：Gary0（UID 1202669）
- 发布时间：2026-07-13 08:48
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/39x4ip6f

因为这是一道 dp 练手题，所以骗你的我们应该使用贪心来解决这个问题。

**正经贪心，~~不是反悔贪心~~（真的吗？）。**

先说一下贪心策略，非常符合直觉。只要模拟 $K$ 次操作，每次选择一对使得对答案的贡献 $\sum_{i = l}^r (B_i - A_i)$ 最大的一对 $l, r$。然后只要这次操作会对答案产出正贡献就交换 $l \sim r$ 这段区间所有位置的 $A_i$ 和 $B_i$。

接下来进行一下简单证明。

首先证明一下贪心策略中选的区间之间一定不会出现**相交但不包含**的情况。假设贪心策略先选了区间 $p = [l_1, r_1]$，后来又选了区间 $q = [l_2, r_2]$。

如果它们相交但不包含，我们可以把它们交迭后的区域切成三段：

- $x$：属于 $p$ 但不属于 $q$ 的部分。
- $y$：$p$ 和 $q$ 的公共部分。
- $z$：属于 $q$ 但不属于 $p$ 的部分。

设这三段在选 $p$ 之前序列中的贡献分别为 $u, v, w$。

贪心策略先选中了 $p$，意味着区间 $p$ 的贡献 $u + v$ 必须是全局最大的。既然它是全局最大的，那么它的左边或者右边再多加一点点，贡献都必须变小。因此把右边的 $z$ 加进来，贡献一定会变小，所以 $w < 0$。如果把左边的 $x$ 抠掉，剩下的部分贡献也一定会变小，所以 $u > 0$。

现在整个区间 $p$ 被取反了。此时 $x, y, z$ 的当前贡献分别变成了 $-u, -v, w$。

现在要选区间 $q$，意味着 $q$ 是当前场上的最大子段和。易知此时区间 $q$ 的总贡献是 $-v + w$，然而，我们在前面说了 $w < 0$，所以 $-v + w < -v$，那我们在这次操作中为什么不直接选 $y$ 呢？

与假设矛盾，证毕。

于是，我们贪心策略选的区间之间要么不相交，要么相包含。

再回到原题中，我们选取的 $K$ 个段共有 $2K$ 个端点，而选重偶数次的部分就相当于没选，所以这 $K$ 个段就一定可以把端点重新分配，转化成互不相交的 $K$ 个段。

举个例子，假如我们选了这样的两个段：

```
1 2 3 4 5 6 7 8
-------------
      -----
```

就等价于选了：

```
1 2 3 4 5 6 7 8
-----       -
```

又因为贪心策略选的区间之间要么不相交，要么相包含。如果选到了不相交的区间，就是正确策略的选法转化成互不相交的段中的某些。如果选到了包含的区间，小区间把大区间刨掉一部分后还是正确策略的选法转化成互不相交的段中的某些。

然后还可以发现个非常有意思的事情，直接贪心，它小区间刨大区间就相当于反悔了。所以这算什么……

**不行了我写不下去了，先到这里感性理解吧。**

~~反正这玩意的正确性我对拍验证过了。~~

如果谁有更好的证明可以给我贴上去，我会十分感激的……

:::info[代码]
```cpp
// Copyright 2026 (C) Gary0
// All rights reserved
#define debug
#include <bits/stdc++.h>
#define inf 0x3f3f3f3f3f3f3f3fLL
typedef long long LL;
using namespace std;

int n, k;
int a[200005], b[200005];
LL as[200005], bs[200005];

int main()
{
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n >> k;
	LL ans = 0;
	for (int i = 1; i <= n; i++) cin >> a[i] >> b[i], ans += a[i];
	for (int i = 1; i <= k; i++)
	{
		LL nans = -inf, l = 0, r = 0, x = 1;
		for (int j = 1; j <= n; j++) as[j] = as[j - 1] + a[j], bs[j] = bs[j - 1] + b[j];
		for (int j = 1; j <= n; j++)
		{
			if (bs[x - 1] - as[x - 1] > bs[j - 1] - as[j - 1]) x = j;
			if ((bs[j] - as[j]) - (bs[x - 1] - as[x - 1]) > nans)
				nans = (bs[j] - as[j]) - (bs[x - 1] - as[x - 1]), l = x, r = j;
		}
		if (nans > 0)
		{
			ans += nans;
			for (int j = l; j <= r; j++) swap(a[j], b[j]);
		}
		else break;
	}
	cout << ans;
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：Sixty_Kun（UID 1225844）
- 发布时间：2026-07-13 10:28
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hyrnpii5

## 题目描述

有 $n$ 张卡牌，卡牌的两面的分数组成了序列 $a$ 与 $b$，初始均处于 $a$ 面（即正面）。每次操作可以反转一连续区间内的卡牌，求至多 $k$ 次操作可以得到的最大序列元素和。

## 解题思路

容易发现对一个元素反转两次和没反转没有区别，所以每张卡牌只会反转 $0$ 次或 $1$ 次。

我们可以先预处理出每一张卡牌翻转一次后的贡献序列 $s$，然后就可以惊奇地发现问题转化成了：**选择 $k$ 个不相交连续区间，可以得到的最大子段和** 这个经典 DP 模型。

于是就对序列 $s$ 跑一遍 DP 就好了。

### 状态定义

$f[i][j][k]$ 表示前 $i$ 张卡牌，选了 $j$ 个连续区间，当前数是否单开一个区间（$k$ 为 $1$ 或 $0$）时的最大贡献。

### 状态转移

$$
f[i][j][0]=\max(f[i-1][j][0],f[i-1][j][1])
$$

$$
f[i][j][1]=\max(f[i-1][j-1][0]+s[i],f[i-1][j][1]+s[i])
$$

### 记录答案

这里要注意我们 DP 算出来的只是贡献，真正的答案还要再加上卡牌的初始状态（也就是序列 $a$）。

## 示例代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+5;
ll dp[N][20][2],a[N],b[N],s[N];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int n,k;
	cin>>n>>k;
	ll sum=0; 
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		s[i]=b[i]-a[i];
		sum+=a[i];
	}
	memset(dp,-0x3f,sizeof(dp));
	dp[0][0][0]=0;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=min(k,i);j++){
			dp[i][j][0]=max(dp[i-1][j][0],dp[i-1][j][1]);
			if(j){
				dp[i][j][1]=max(dp[i-1][j-1][0]+s[i],dp[i-1][j][1]+s[i]);
			}
		}
	}
	ll ans=0;
	for(int j=0;j<=k;j++){
		ans=max({ans,dp[n][j][0],dp[n][j][1]});
	}
	cout<<sum+ans;
	return 0;
}
```

---

本题解使用了 deepseek-v4-pro 进行润色以保证格式的正确。

---

### 题解 7：abc466e题解

- 作者：jinbaohan（UID 676470）
- 发布时间：2026-07-12 18:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/coho331j

比较有套路的一道动态规划题。

两个翻转区间如果相交，则相交部分相当于没翻转，故只需要翻转不相交的区间。

考虑dp，首先我们发现 $k$ 很小，于是直接设入状态，设 $dp[i][j]$ 为前 $i$ 张卡片，翻转 $j$ 次，能得到的最大分数。可以列出转移方程 $dp[i][j] = max(dp[i - 1][j] + a[i],dp[x][j - 1] + sum[i] - sum[x])$，其中 $sum$ 为 $b$ 数组的前缀和数组。

思考如何优化，发现 $sum[i]$ 为定值，只用维护 $dp[x][j - 1] - sum[x]$ 的最大值即可。设 $f[j]$ 维护当前的 $i > x$ 的 $dp[x][j] - sum[x]$ 的最大值，然后本题就做完了。具体看代码（超简洁）。

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5 + 5,K = 15;
int n,k,a[N],b[N],dp[N][K],sum[N],f[K],ans;
signed main(){
	cin >> n >> k;
	for(int i = 1; i <= n; i++) cin >> a[i] >> b[i];
	for(int i = 1; i <= n; i++) sum[i] = sum[i - 1] + b[i];
	for(int i = 1; i <= n; i++){
		for(int j = 0; j <= k; j++){//注意从0开始 
			dp[i][j] = dp[i - 1][j] + a[i];//不翻转 
			if(j > 0) dp[i][j] = max(dp[i][j],sum[i] + f[j - 1]);//翻转，直接转移 
			f[j] = max(f[j],dp[i][j] - sum[i]);//动态维护
		}
	}
	for(int i = 0; i <= k; i++) ans = max(ans,dp[n][i]);
	cout << ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-13 10:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2pfyduwl

$K$ 这么小那就直接考虑 dp 啊。

至多反转 $K$ 个区间可以等价的看成有 $2K$ 次反转后缀的机会，那么定义 $dp_{i,j}$ 表示处理了前 $i$ 位反转了 $j$ 次的最大结果。

反转偶数次获得贡献 $A_i$，反转奇数次获得贡献 $B_i$，分类转移一下即可。

要么是从上一位不反转转移，要么是从上一位反转转移，随便做了。

时间复杂度 $O(nK)$。

```cpp
int dp[200005][35];
inline void solve(){
    int n,k;
    cin>>n>>k,k*=2;
    int ans=0;
    for(int i=1;i<=n;i++){
        int a,b;
        cin>>a>>b;
        for(int j=0;j<=k;j++){
            if(j&1)ans=max(ans,dp[i][j]=max(dp[i-1][j]+b,(j!=0?dp[i-1][j-1]+b:0)));
            else ans=max(ans,dp[i][j]=max(dp[i-1][j]+a,(j!=0?dp[i-1][j-1]+a:0)));
        }
    }
    cout<<ans;
}
//「接下来应该会慢慢改变吧。」
// 你不是很擅长等待吗？我看了他一眼说。

// 他呆呆看著烤肉架嘀咕：
//「慢慢吗……」

// 是的，没错。
//「就跟烤肉一样，慢慢的。」
```

---

### 题解 9：[ABC466E] Range Flip

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-07-11 22:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/svwjn1la

# 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc466_e)

## 思路

可以先对序列随便翻转，设翻转了 $n$ 次。  
可以发现翻转后有一些位置会抵消，并且抵消后最多形成 $n$ 段两两不相交的区间。  
~~这个貌似能用数学归纳法证明，但是我不会。~~

先记 $sa_i$ 为 $a$ 的前缀和，$sc_i$ 为 $a+b$ 的前缀和，$s_i=sc_i-sa_i$。  
考虑 dp，记 $f_{i,j}$ 表示前 $i$ 个数中翻转 $j$ 个区间。  
所以 $f_{i,j}=\max\{\max_{k=0}^{i-1} f_{k,j-1}+s_i-s_k,\max_{k=0}^{i-1}f_{k,j}+sa_i-sa_k\}$。

考虑将两种情况分开来看。  
对于第一种情况，记 $g_{i,j}=f_{i,j}-s_i$，于是第一种转移就变成了 $g_{i,j}=\max_{k=0}^{i-1}g_{k,j-1}$，显然可以记录前缀最大值转移。  
对于第二种情况，记 $h_{i,j}=f_{i,j}-sa_i$，同理可以得到转移 $h_{i,j}=\max_{k=0}^{i-1}h_{k,j}$。  
初始状态 $f_{i,0}=sa_i$。  
答案为 $\max_{j=0}^k f_{n,k}$。  
注意要边转移边计算前缀最大值。

时间复杂度 $\operatorname{O}(nk)$。

## AC Code

原来的代码过于混乱，所以重新写了一份代码。

```cpp
#define int long long
const int N = 2e5 + 10;
const int inf = 1e18;
int n,k,a[N],b[N],c[N],sa[N],sc[N],s[N],f[N][11],g[N][11],h[N][11],preg[N][11],preh[N][11];
signed main()
{
	n = read(); k = read();
	for(int i = 1;i <= n;i++)	a[i] = read(),b[i] = read(),c[i] = a[i] + b[i];
	for(int i = 1;i <= n;i++)	sa[i] = sa[i - 1] + a[i],sc[i] = sc[i - 1] + c[i];
	for(int i = 1;i <= n;i++)	s[i] = sc[i] - sa[i];
	for(int i = 1;i <= n;i++)	f[i][0] = sa[i];
	for(int i = 1;i <= n;i++)	g[i][0] = f[i][0] - s[i];
	for(int i = 1;i <= n;i++)	h[i][0] = f[i][0] - sa[i];
	for(int i = 1;i <= n;i++)	preg[i][0] = max(preg[i - 1][0],g[i][0]);
	for(int i = 1;i <= n;i++)	preh[i][0] = max(preh[i - 1][0],h[i][0]);
	for(int j = 1;j <= k;j++)
		for(int i = 1;i <= n;i++)
		{
			g[i][j] = preg[i - 1][j - 1]; h[i][j] = preh[i - 1][j];
			f[i][j] = max(g[i][j] + s[i],h[i][j] + sa[i]);
			g[i][j] = f[i][j] - s[i]; h[i][j] = f[i][j] - sa[i];
			preg[i][j] = max(preg[i - 1][j],g[i][j]); preh[i][j] = max(preh[i - 1][j],h[i][j]);
		}
	int ans = 0;
	for(int j = 0;j <= k;j++)	ans = max(ans,f[n][j]);
	writeln(ans);
	return 0;
}
```

[Atcoder 提交记录](https://atcoder.jp/contests/abc466/submissions/77413429)

---

### 题解 10：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：do_homework（UID 1039058）
- 发布时间：2026-07-13 09:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/u7pd2dv8

题目要求找到一些区间，令其中所有点的集和为 $S$，使得 $\sum_{i\in S} B_i-A_i$ 最大。对于每一张卡牌，只有有奇数个选中区间包含他才会产生贡献，但是每张卡牌是不会对答案有 **多次** 贡献的，所以我们可以只找 **没有重叠部分** 的区间。  

问题变成了最大 $k$ 子段和，使用动态规划即可，可以借鉴 [P2331](https://www.luogu.com.cn/problem/P2331) 中 $m=1$ 的情况的解法。  
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5,INF=1145141919810;
int n,k;
int a[N],b[N];
int dp[N][11],maxx[N][11];
//dp_i_j表示已i为结尾，选j个区间的最大值，maxx_i_j表示在1-i中选j个区间的最大值。
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		b[i]-=a[i];
	}
	for(int i=0;i<=n;i++)
		for(int j=0;j<=k;j++)dp[i][j]=maxx[i][j]=-INF;
	maxx[0][0]=0;
	for(int i=1;i<=n;i++){
		maxx[i][0]=0;
		for(int j=1;j<=min(i,k);j++){
			dp[i][j]=max(dp[i-1][j]+b[i],maxx[i-1][j-1]+b[i]);//通过选或不选转移
			maxx[i][j]=max(maxx[i-1][j],dp[i][j]);//更新maxx
		}
	}
	int ans=0,maxt=0;
	for(int i=0;i<=k;i++)maxt=max(maxt,maxx[n][i]);
	for(int i=1;i<=n;i++)ans+=a[i];
	cout<<ans+maxt;//记的加上最初的值
	return 0;
}
```

---

### 题解 11：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：xcb__fhuHGFgf56454（UID 1971739）
- 发布时间：2026-07-13 13:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4nl5japv

题目传送门：[![](https://cdn.luogu.com.cn/upload/image_hosting/kewapzyy.png?x-oss-process=image/resize,h_50,m_lfit)](https://atcoder.jp/contests/abc466/tasks/abc466_e)[![](https://cdn.luogu.com.cn/upload/image\_hosting/5ducjce9.png?x-oss-process=image/resize,h_50,m_lfit)](https://www.luogu.com.cn/problem/AT_abc466_e)

---
对于每一个 $i$，若选择翻折，则会贡献 $b_i-a_i$。因此我们可以先对每一位进行差分，算出最大贡献后加上 $sum_a$ 即可。

接着考虑转移。我们令 $dp_{i,j,k}$ 表示此时是第 $i$ 位，已经用了 $j$ 次翻折，这一位翻还是不翻，$d_i$ 为每一位的差分数组。可知转移方程为：
- 若这一位不翻折，那么可以从上一位的翻与不翻转移过来，即 $dp_{i,j,0}=\max(dp_{i,j,0},dp_{i-1,j,0},dp_{i-1,j,1})$；
- 若这一位翻折，
  - 接着上一次的区间一起翻，即 $dp_{i,j,1}=\max(dp_{i,j,1},dp_{i-1,j,1}+d_i)$；
  - 重新开一个区间翻，即 $dp_{i,j+1,1}=\max(dp_{i,j+1,1},dp_{i-1,j,0}+d_i)$。

初始化 $dp_{0,0,0}=0$，最后统计答案时应统计 $\displaystyle\max_{i=1}^n(dp_{n,i,1},dp_{n,i,0})$（因为不需要用完 $k$ 个区间）。

时间复杂度 $O(nk)$。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
#define For(a,b,c) for(int (a)=(b);(a)<=(c);(a)++)
#define For_(a,b,c) for(int (a)=(b);(a)>=(c);(a)--)
using namespace std;
int n,k,a,b,d[200010],qzh[200010],suma,maxn;
int dp[200010][15][2]; // 第 i 位，已用 j 次翻折，这一位翻/不翻
signed main(){
	cin>>n>>k;
	For(i,1,n){
		cin>>a>>b;
		suma+=a;
		d[i]=b-a;
		qzh[i]=qzh[i-1]+d[i];
	}
	memset(dp,-0x3f,sizeof(dp));
	dp[0][0][0]=0;
	For(i,1,n){
		For(j,0,k){
			dp[i][j][0]=max(dp[i][j][0],dp[i-1][j][0]);
			dp[i][j+1][1]=max(dp[i][j+1][1],dp[i-1][j][0]+d[i]);
			dp[i][j][1]=max(dp[i][j][1],dp[i-1][j][1]+d[i]);
			dp[i][j][0]=max(dp[i][j][0],dp[i-1][j][1]);
		}
	}
	For(i,0,k){
		maxn=max(maxn,max(dp[n][i][0],dp[n][i][1]));
	}
	cout<<maxn+suma<<'\n';
	return !"I'm xcb";
}
```
:::

---

### 题解 12：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：yangshengyue（UID 1720478）
- 发布时间：2026-07-13 11:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q7rzpx8p

很明显的 dp。

:::info[先行转化]
我们可以先求出所有 $a$ 的和 $suma$，若要翻面，就在 dp 中加上 $b-a$，统计答案时用 $suma$ 加上 dp 答案即可。
:::

:::info[状态定义]
$dp_{i,j,0/1}$ 表示当前计算到第 $i$ 张牌，用了 $j$ 次翻转机会，这一张牌翻（$0$）或不翻（$1$），所能达到的最大值与 $suma$ 相差多少。
:::

:::info[转移公式]
对于 $dp_{i,j,0}$，有很明显的 $dp_{i,j,0}=\max(dp_{i-1,j,0},dp_{i-1,j,1})$。

对于 $dp_{i,j,1}$，考虑前一张翻不翻。

很明显，前一张翻的话，$dp_{i,j,1}=\max(dp_{i,j,1},dp_{i-1,j,1}+b_i-a_i)$。
不翻就要用一次翻转机会，如果 $j-1$ 大于等于 $0$ 的话，$dp_{i,j,1}=\max(dp_{i,j,1},dp_{i-1,j-1,0}+b_i-a_i)$。
:::

:::info[答案统计]
将 $0\le j\le k$ 的每个 $dp_{n,j,0}$ 和 $dp_{n,j,1}$ 取最大值，若最大值为 $ans$，输出 $suma+ans$。
:::

:::info
你可以滚动数组。请务必把极小值开的极小。
:::

:::success[AC code]
```cpp
#include<bits/stdc++.h>
#define ll long long
#define re register
using namespace std;
const int N=2e5+5;
ll n,a[N],f=1,b[N];char ch[5];ll ans=-1e8-5,k;
ll d[200005],pre[18][2],now[18][2],suma;
int main(){
	cin>>n>>k;
	for(re int i=1;i<=n;i++){
		ll a,b;
		cin>>a>>b;
		d[i]=b-a;
		suma+=a;
	}
	for(re int i=0;i<=k;i++){
		pre[i][0]=pre[i][1]=-1e13-5; 
	}
	pre[0][0]=0;
	for(re int i=1;i<=n;i++){
		for(int j=0;j<=k;j++) {
            now[j][0]=now[j][1]=-1e13-5;
        }
        for(int j=0;j<=k;j++) {
            now[j][0]=max(pre[j][0],pre[j][1]);
            now[j][1]=max(now[j][1],pre[j][1]+d[i]);
            if(j>=1)
            now[j][1]=max(now[j][1],pre[j-1][0]+d[i]);
        }
        for(int j=0;j<=k;j++) {
            pre[j][0]=now[j][0];
            pre[j][1]=now[j][1];
        }
	}
	for(re int i=0;i<=k;i++){
		ans=max(ans,max(pre[i][0],pre[i][1]));
	}
	cout<<suma+ans<<endl;
	return 0;
}

```
:::

---

### 题解 13：题解：[ABC466E] Range Flip

- 作者：shunshun111029（UID 1304702）
- 发布时间：2026-07-13 10:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4mf67xhk

## 题目概述
有 $N$ 张卡片，正面写有整数 $A_i$，反面写有整数 $B_i$。初始时卡片正面朝上，你最多可以翻转 $K$ 次，每次可以翻转区间 $[l,r]$。求朝上的数字之和的最大值。
## 做法
注意到对于任意几次有重叠的翻转，都可以视为等次数不重叠的翻转。  
设 $dp_{i,j}$ 表示前 $i$ 个翻转了 $j$ 次的最大可能值。则 
$$
dp_{i,j}=\max \{\max_{0\le k<i}\{dp_{k,j}+\sum_{k+1\le p\le i}A_i\},\max_{0\le k<i}\{dp_{k,j-1}+\sum_{k+1\le p\le i}B_i\} \}
$$
用 $s_1$ 和 $s_2$ 分别维护 $A$ 和 $B$ 的前缀和，则
$$
dp_{i,j}=\max \{\max_{0\le k<i}\{dp_{k,j}+s_{1,i}-s_{1,k}\},\max_{0\le k<i}\{dp_{k,j-1}+s_{2,i}-s_{2,k} \}\}
$$
这时候直接做是 $O(N^2K)$ 的。考虑优化，将式子变形为
$$
dp_{i,j}=\max \{\max_{0\le k<i}\{dp_{k,j}-s_{1,k}\}+s_{1,i},\max_{0\le k<i}\{dp_{k,j-1}-s_{2,k} \}+s_{2,i}\}
$$
用 $mx_1$ 和 $mx_2$ 分别维护前缀最大值，令
$$
mx_{1,j}=\max_{0\le k<i}\{dp_{k,j}-s_{1,k}\},mx_{2,j}=\max_{0\le k<i}\{dp_{k,j}-s_{2,k} \}
$$
则
$$
dp_{i,j}=\max \{mx_{1,j}+s_{1,i},mx_{2,j-1}+s_{2,i}\}
$$
时间复杂度$O(NK)$，可以通过此题。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define per(i,a,b) for(int i=a;i>=b;--i)
#define ll long long
const int N=2e5+5;
int n,K;
ll a[N],b[N],f[N][11],sum1[N],sum2[N],mx1[11],mx2[11];
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>K;
    rep(i,1,n) {
        cin>>a[i]>>b[i];
        sum1[i]=sum1[i-1]+a[i];
        sum2[i]=sum2[i-1]+b[i];
    }
    rep(i,1,n) {
        rep(k,0,K){
            f[i][k]=max(f[i][k],sum1[i]+mx1[k]);
            if(k>0) f[i][k]=max(f[i][k],sum2[i]+mx2[k-1]);
            mx1[k]=max(mx1[k],f[i][k]-sum1[i]);
            mx2[k]=max(mx2[k],f[i][k]-sum2[i]);
         }
    }
    ll ans=0;
    rep(k,0,10) ans=max(f[n][k],ans);
    cout<<ans; 
    return 0;
}
```

---

### 题解 14：题解：abc466_e Range Flip

- 作者：catlizi（UID 1827630）
- 发布时间：2026-07-12 15:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oqp8mdqx

# 题解：Range Flip

题目链接：[E - Range Flip](https://atcoder.jp/contests/abc466/tasks/abc466_e)

我的博客：https://ctlizi.github.io/article.html?id=1

## 题意

给定两个 $n$ 项的数组 $A_1, A_2, A_3, ..., A_n$ 和 $B_1, B_2, B_3, ..., B_n$，需要最大化 $A$ 数组的和。

可以进行至多 $k$ 轮的操作，每一轮的操作规则如下：

- 选取一个区间 $[l, r]$，满足 $1 \le l \le r \le n$。
- 分别交换 $A_l, A_{l+1}, A_{l+2}, ..., A_r$ 与 $B_l, B_{l+1}, B_{l+2}, ..., B_r$ 的值。

#### 输入格式

第 $1$ 行，输入两个整数 $n$ 和 $k$。

接下来 $n$ 行，每行输入两个整数 $A_i$ 和 $B_i$。

#### 输出格式

输出一个整数，即 $A$ 数组和的最大值。

#### 数据范围

- $1 \le N \le 2 \times 10^5$
- $1 \le K \le 10$
- $1 \le A_i, B_i \le 10^9$

## 分析

如果选择交换的两个区间中存在重叠部分，那么这两个区间的重叠部分相当于没交换，即只交换了没有重叠的部分。

所以，我们可以只选择没有重叠的 $k$ 个区间进行操作。

此时，每个元素只有交换和不交换两种状态。

初始，我们有 $\sum_{i=1}^n A_i$ 的价值。

对于第 $i$ 个元素，如果交换了，将带来 $B_i - A_i$ 的收益。

我们计算每个元素的收益，记 $dif_i$ 为第 $i$ 个元素的收益，即 $dif_i = B_i - A_i$。

此时，题目变成了：在 $dif$ 数组中，选取不重叠的 $k$ 的区间，使得这 $k$ 个区间的和最大。

很容易联想到 **最大子段和** 的 dp。

类比设计如下状态：

- $dp[i][k][0]$ 表示在 $dif$ 前 $i$ 个元素中，选取**恰好** $k$ 个区间，最后一个区间不一定以 $dif_i$ 结尾的 $k$ 个区间和的最大值。
- $dp[i][k][1]$ 表示在 $dif$ 前 $i$ 个元素中，选取**恰好** $k$ 个区间，最后一个区间必须以 $dif_i$ 结尾的 $k$ 个区间和的最大值。

转移方程如下：
$$
dp[i][j][1] = max(dp[i - 1][j][1], dp[i - 1][j - 1][0]) + dif[i]
$$

$$
dp[i][j][0] = max(dp[i][j][1], dp[i - 1][j][0])
$$

最后的答案就是 $\sum_{i=1}^n A_i + \max_{i=1}^k dp[n][i][0]$。

## 代码复杂度

时间复杂度：$O(N \times K)$。

空间复杂度：$O(N \times K)$。

$N$ 最大 $2 \times 10^5$，$K$ 最大 $10$。因此可以轻松通过本题。

## 实现细节

- 注意数据范围，需要开 `long long` 。
- 推 $dp[i][j][0]$ 和 $dp[i][j][1]$ 时，如果 $j > i$ 直接设成极小值。因为最终需要的答案用不到 $j > i$ 的情况，并且在转移过程中，$dp[i][j][0]$ 和 $dp[i][j][1]$ 只有在 $i = j$ 时，才会用到 $j > i$ 的情况，但是在 $i = j$ 时，区间选取方案只有每个点都当作一个区间选取这一种，正好对应转移方程的 $dp[i - 1][j - 1][0]$ 和 $dp[i][j][1]$，因此，将 $j > i$ 时的情况覆盖成极小值就行了。

## 代码

```c++
#include <cstdio>
#define max(x, y) ((x) > (y) ? (x) : (y))
#define isd(k) (48 <= (k) && (k) <= 57)
#define getc getchar
#define putc putchar

inline int read() {
	bool f = false; int x = 0; char k = getc();
	for (; !isd(k); k = getc()) if (k == '-') f = true;
	for (; isd(k); k = getc()) x = x * 10 + (k ^ 48);
	return f ? -x : x;
}

char pt[32], len;
inline void write(long long x) {
	if (x < 0) { x = -x; putc('-'); }
	if (x < 10) { putc(x + '0'); return; }
	for (len = -1; x; x /= 10) pt[++len] = x % 10;
	for (; len >= 0; len--) putc(pt[len] ^ 48);
}

inline void write(long long x, char c) { write(x); putc(c); }

const int N = 2e5 + 1;
const int K = 11;
const int INF = 1e9;

int n, k, dif[N];
long long ans, sum, dp[N][K][2];

int main() {
	n = read(), k = read();
	for (int i = 1; i <= n; i++) {
		int a = read(), b = read();
		sum += a; dif[i] = b - a;
	} for (int i = 1; i <= n; i++) for (int j = 1; j <= k; j++) {
		if (j > i) { dp[i][j][0] = dp[i][j][1] = -INF; break; }
		dp[i][j][1] = max(dp[i - 1][j][1], dp[i - 1][j - 1][0]) + dif[i];
		dp[i][j][0] = max(dp[i][j][1], dp[i - 1][j][0]);
		if (i == n) ans = max(ans, dp[n][j][0]);
	}
	write(ans + sum);
	return 0;
}
```

AC 记录：[Submission #77448865 - AtCoder Beginner Contest 466](https://atcoder.jp/contests/abc466/submissions/77448865)。

---

### 题解 15：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-07-13 08:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9f40gfpo

考虑令 $dp_{i,j,0/1}$ 表示前 $i$ 个，共开始反转 $j$ 次，第 $i$ 个是否反转时的最大收益，那么我们可以大力分讨去转移。  
时间复杂度 $O(nk)$。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
#define sort stable_sort
ll read()
{
    ll k=0,f=1;
    char c=getchar();
    while(c<'0'||c>'9')
    {
        if(c=='-')f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
int n,k;
ll a[200010],b[200010];
ll dp[200010][20][2];
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    n=read(),k=read();
    for(int i=1;i<=n;++i)a[i]=read(),b[i]=read();
    memset(dp,-0x3f,sizeof(dp));
    dp[0][0][0]=0;
    for(int i=1;i<=n;++i)
    {
        for(int j=0;j<=k;++j)
        {
            dp[i][j][0]=max(dp[i-1][j][0],dp[i-1][j][1])+a[i];
            dp[i][j][1]=dp[i-1][j][1]+b[i];
            if(j!=0)dp[i][j][1]=max(dp[i][j][1],dp[i-1][j-1][0]+b[i]);
        }
    }
    ll ans=0;
    for(int i=0;i<=k;++i)ans=max({ans,dp[n][i][1],dp[n][i][0]});
    cout<<ans;
    return 0;
}
```

---

### 题解 16：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-07-13 08:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/km9dtm40

注意到如果有两个操作区间有交集，那这两个操作可以化为两次没有交集的操作，所以没必要考虑有交集的操作。

![1](https://www.boximchat.com/file/box-im/image/20260711/2075950256985522176.png)

那么如果有一个操作覆盖了 $i$，对答案的贡献就是 $B_i-A_i$。

那么问题转化为有一个序列，第 $i$ 个位置上数为 $B_i-A_i$，选出至多 $k$ 段，使得对答案的贡献最大。

设 $dp[i][j][0/1]$ 表示 $1\sim i$ 中选出 $k$ 段，选或未选 $i$ 的最大贡献。则：

$$
dp[i][j][0]=\max(dp[i-1][j][0],dp[i-1][j][1])\\
dp[i][j][1]=\max(dp[i-1][j][1]+B_i-A_i,dp[i-1][j-1][0]+B_i-A_i)
$$

最终答案为 $\sum A_i+\max_{0\le i\le k}\{dp[n][i][0/1]\}$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long

using namespace std;

const int N=200005;

ll a[N],b[N],c[N];
ll dp[N][15][2];
int main(){
	int n,k;
	ll ans=0;
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		ans+=a[i];
	}
	memset(dp,0xcf,sizeof(dp));
	dp[0][0][0]=0;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=k;j++){
			dp[i][j][0]=max(dp[i-1][j][0],dp[i-1][j][1]);
			dp[i][j][1]=dp[i-1][j][1]+b[i]-a[i];
			if(j>0)dp[i][j][1]=max(dp[i][j][1],dp[i-1][j-1][0]+b[i]-a[i]);
		}
	}
	ll maxn=-1e9;
	for(int i=0;i<=k;i++){
		maxn=max(maxn,ans+max(dp[n][i][0],dp[n][i][1]));
	}
	printf("%lld",maxn);
	return 0;
}
```

---

### 题解 17：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-07-13 08:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4qnlahyu

发现两个有交的选择的区间一定可以等效为两个无交的选择区间。比如同时选择区间 $[1,5]$ 和 $[3,3]$ 等效于同时选择区间 $[1,2]$ 和 $[4,5]$，同时选择区间 $[1,4]$ 和 $[2,5]$ 等效于同时选择区间 $[1,1]$ 和 $[5,5]$。

所以直接对用了几个无交区间 DP 即可。设 $f_{i,j,0/1}$ 为考虑到第 $i$ 个卡片，至多用了 $j$ 个无交区间，第 $i$ 个卡片是否翻转的最大总和。枚举 $i$，枚举 $j$，分类讨论转移即可。

转移方程看代码。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5;
int n, m;
int f[maxn][11][2], a[maxn], b[maxn];
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        cin >> a[i] >> b[i];
        f[i][0][0] = f[i - 1][0][0] + a[i];
        for (int j = 1; j <= m; j++) {
            f[i][j][0] = max(f[i - 1][j][0], f[i - 1][j][1]) + a[i];
            f[i][j][1] = max(f[i - 1][j][1], f[i - 1][j - 1][0]) + b[i];
        }
    }
    cout << max(f[n][m][0], f[n][m][1]);
    return 0;
}
```

:::

---

### 题解 18：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：_Wild_pointer_（UID 1073741）
- 发布时间：2026-07-13 12:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5n9y7ct0

这道[题](https://www.luogu.com.cn/problem/AT_abc466_e)是不需要 DP 的。

首先，我们可以注意到，本题 $1 \le K \le 10$。

考虑一个 $O(nk)$ 的贪心。

显然，我们可以先累加 $a_i$ 至答案，然后令 $w_i=b_i-a_i$。

随后，对于每次操作，我们 $O(n)$ 找到 $w_i$ 的最大子段和，如果为负就直接停止操作（因为此时已经达成最优）。否则，我们把这个和加到答案上并对这一段 $w_i$ 取相反数。

至此本题做完了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005;
int n,k;
int a[N],b[N];
int w[N];
int ans=0;
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++){
        cin>>a[i]>>b[i];
        w[i]=b[i]-a[i];
        ans+=a[i];
    }
    //cout<<ans<<"\n";
    for(int i=1;i<=k;i++){
        int l=1,r=0,ms=-1,ml=0,mr=0,ds=0;
        for(;r<=n;){
            ds+=w[++r];
            if(ds>ms){
                ms=ds,ml=l,mr=r;
            }
            if(ds<0){
                ds=0,l=r+1;
            }
        }
        if(ms<0)break;
        ans+=ms;
        l=ml,r=mr;
        //cout<<l<<" "<<r<<" "<<ans<<"\n";
        for(int i=l;i<=r;i++){
            w[i]=-w[i];
        }
    }
    cout<<ans;
    return 0;
}

```

---

### 题解 19：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-07-13 11:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/af7e51y3

# 题意
给定 $n$ 张卡片，第 $i$ 张正面为 $a_i$，反面为 $b_i$。初始所有卡片均为正面，进行最多 $k$ 次**区间翻转**操作，求所有卡片之和的最大值。

# 做法
为了方便，先用最终结果减去初始状态，即每张卡片可取 $0$ 或 $c_i=b_i-a_i$。

注意到 $k$ 最多为 $10$，$n$ 最多为 $3\times 10^5$。考虑 $O(nk)$ 或 $O(nk^2)$ 动态规划。

由于区间翻转最多只能进行 $k$ 次，肯定需要有一维是还能进行多少次操作。其次，还要记录当前点被几个区间覆盖。最后还要记录当前是翻转还是不翻转（其实也可以不用记，用覆盖次数的奇偶性即可）。

于是状态定义如下：$f_{i,j,k,p}$。表示考虑到第 $i$ 个，被覆盖 $j$ 次，还能进行 $k$ 次操作，当前是否翻转。

转移时有三种情况：啥也不做、开始区间和结束区间，详见代码。

时间复杂度 $O(nk^2)$，可过。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=200005,M=15;
int n,z,a[N],s,f[N][M][M][2],r;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>z;
	for(int i=1;i<=n;i++){
		int x,y;
		cin>>x>>y;
		s+=x;
		a[i]=y-x;
	}
	memset(f,0xc0,sizeof(f)); // 初始化
	f[0][0][z][0]=0;
	for(int i=0;i<=n;i++){
		for(int j=0;j<=z;j++){
			for(int k=0;k<=z;k++){
				for(int p=0;p<2;p++){
					f[i+1][j][k][p]=max(f[i+1][j][k][p],f[i][j][k][p]+a[i+1]*p); // 啥也不做
					if(k)f[i+1][j+1][k-1][!p]=max(f[i+1][j+1][k-1][!p],f[i][j][k][p]+a[i+1]*!p); // 区间开始
					if(j)f[i+1][j-1][k][!p]=max(f[i+1][j-1][k][!p],f[i][j][k][p]+a[i+1]*!p); // 区间结束
				}
			}
		}
	}
	for(int i=0;i<=z;i++){
		for(int j=0;j<=z;j++){
			for(int k=0;k<2;k++){
				r=max(r,f[n][i][j][k]);
			}
		}
	}
	cout<<r+s;
	return 0;
}
```
:::

---

### 题解 20：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：ryan_yao（UID 1028795）
- 发布时间：2026-07-13 11:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p5j7q6dh

# ABC466E Range Flip 题解

## 思路

把每张牌的翻转收益记为 $c_i=B_i-A_i$，则

$$\text{答案}=\sum_{i=1}^{n}A_i+\max\Big(\sum_{i\in S}c_i\Big).$$

其中 $S$ 是被翻的位置集合，$S$ 由**至多 $K$ 个互不相邻的连续段**构成。

这就是经典的**最多选 $K$ 段不相交子段，最大化元素和**。

## DP

注意到 $K$ 只有 $10$，$O(nK)$ 的 DP 随便过。

设 $f_{j,i,0/1}$ 表示前 $i$ 个位置、已经用了 $j$ 段、第 $i$ 个位置**在 / 不在**某段里时，$c$ 的最大和。

- $f_{j,i,0}=\max(f_{j,i-1,0},\;f_{j,i-1,1})$。
  第 $i$ 位不翻，前一位翻不翻都行。
- $f_{j,i,1}=c_i+\max(f_{j,i-1,1},\;f_{j-1,i-1,0})$。
  第 $i$ 位翻，要么接在前一位的段后面（段数不变），要么在这里新开一段（段数 $+1$，且前一位必须不翻，否则两段就贴在一起了）。

边界 $f_{j,0,0}=0$，$f_{j,0,1}=-\infty$（第 $0$ 个位置不可能在段里）。

答案就是 $\sum A_i+\max\limits_{0\le j\le K}\max(f_{j,n,0},f_{j,n,1})$。

## 代码

```cpp
#include <iostream>
#include <algorithm>
#include <cstdio>

using namespace std;

typedef long long LL;

const int N = 200010;
const LL INF = 1e18;

int n, k, c[N];
LL f[N][2], g[N][2], sum, ans;

int main() {
    scanf("%d%d", &n, &k);
    for (int i = 1, a, b; i <= n; ++i) {
        scanf("%d%d", &a, &b);
        sum += a;
        c[i] = b - a;
    }

    for (int i = 0; i <= n; ++i) {
        f[i][0] = 0, f[i][1] = -INF;
    }
    for (int j = 1; j <= k; ++j) {
        for (int i = 0; i <= n; ++i) {
            g[i][0] = f[i][0], g[i][1] = f[i][1];
        }
        f[0][0] = 0, f[0][1] = -INF;
        for (int i = 1; i <= n; ++i) {
            f[i][0] = max(f[i - 1][0], f[i - 1][1]);
            f[i][1] = c[i] + max(f[i - 1][1], g[i - 1][0]);
        }
        ans = max(ans, max(f[n][0], f[n][1]));
    }

    printf("%lld\n", sum + ans);

    return 0;
}
```

---

### 题解 21：题解：AT_abc466_e [ABC466E] Range Flip

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-07-13 11:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sjpx4mmx

## 题意简述
$n$ 张牌排成一行，第 $i$ 张牌正反面分别写着 $a_i$ 和 $b_i$。初始全部正面朝上。你可以进行最多 $k$ 次操作：

- 选定 $1 \le l \le r \le n$。
- 将 $[l,r]$ 区间内的所有牌翻面。

求最后正面朝上的数的和的最大可能值。

## 思路
我们先证明一个引理：必然存在一种最优解，使得没有一张牌被翻过两次及以上。

::::info[证明]{open}
假设有两次选择的区间 $[l_1,r_1]$ 和 $[l_2,r_2]$（$l_1 \le l_2$）有交，即 $r_1 \ge l_2$。

- 若 $r_1 \le r_2$，则我们可以将两个区间同时删去重叠部分 $[l_2,r_1]$，每张牌的最后状态不会变。
- 若 $r_1 > r_2$，则我们可以将这两个区间替换为 $[l_1,l_2]$ 和 $[r_2,r_1]$，每张牌的最后状态不会变。

故区间不重叠一定不劣，即没有一张牌被翻过两次即以上。
::::

由于前面是否翻面和后面的操作无关，考虑 DP。设 $dp_{i,j,k}$ 表示前 $i$ 张牌，已经选择了 $j$ 个区间所得的最大值。其中 $k = 0$ 表示第 $i$ 张不翻面，$k = 1$ 反之。

- 若第 $i_0$ 张选择不翻面，可以停止一个区间，也可以延续之前的不翻面，均不会产生新的区间贡献，答案增加 $a_i$。故 $dp_{i_0,j_0,0} = \max \{dp_{i_0-1,j_0,0},dp_{i_0-1,j_0,1}\} + a_i$。
- 若第 $i_0$ 张选择翻面，可以开始一个新区间并贡献一个区间数，也可以延续前面的区间，答案增加 $b_i$。故 $dp_{i_0,j_0,1} = \max \{dp_{i_0-1,j_0-1,0},dp_{i_0-1,j_0,1}\} + b_i$。

最后答案就是 $\max_{i = 0}^k \max_{j=0}^1 dp_{n,i,j}$。

时间复杂度为 $O(nk)$，空间复杂度可以通过滚动数组、边读入边处理等方式做到 $O(k)$。

## 代码
注意转移时判断 $j = 0$ 的情况。
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int n, k;
ll a, b;
ll dp[2][11][2];
ll ans = -0x3f3f3f3f3f3f3f3f;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  memset(dp, -0x3f, sizeof(dp));
  dp[0][0][0] = 0;
  cin >> n >> k;
  for (int i = 1; i <= n; i++) {
    cin >> a >> b;
    for (int j = 0; j <= k; j++) {
      dp[i & 1][j][0] = max(dp[!(i & 1)][j][0], dp[!(i & 1)][j][1]) + a;
      dp[i & 1][j][1] = dp[!(i & 1)][j][1] + b;
      if (j > 0)
        dp[i & 1][j][1] = max(dp[i & 1][j][1], dp[!(i & 1)][j - 1][0] + b);
    }
  }
  for (int i = 0; i <= k; i++)
    ans = max(ans, max(dp[n & 1][i][0], dp[n & 1][i][1]));
  cout << ans << '\n';
}
```

---

### 题解 22：AT_abc466_e sol

- 作者：Su777（UID 785752）
- 发布时间：2026-07-11 22:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0hp1ixyp

### 题意

有 $n$ 张卡牌，第 $i$ 张卡牌的正面数字为 $a_i$，反面数字为 $b_i$，所有卡牌初始均为正面。可以进行**至多** $k$ 次区间翻转操作，询问最终所有卡牌上的数字之和最大是多少。数据范围：$1\leq n\leq 2\times 10^5,1\leq k\leq 10$。

### 思路

一张卡牌被翻转后，对答案的贡献由 $a_i$ 变为了 $b_i$。那么它对于答案贡献的**前后差值** $dt_i$ 为 $b_i-a_i$（注意这个值可能为负）。答案初始值为 $\sum a_i$ 固定不变，那么只需要维护前后差值即可。

决策较为复杂，考虑 DP。

1. 状态设计：设 $f(i,j)$ 表示前 $i$ 张卡牌，共使用了 $j$ 次区间翻转操作，且第 $j$ 次区间翻转操作包含了第 $i$ 张卡牌，答案最大的**前后差值**。
2. 状态转移：对于第 $i$ 张卡牌，要么它跟着前面的区间翻转操作一起翻转，此时答案为 $f(i-1,j)+dt_i$；要么它属于一个新的区间翻转操作，此时答案为 $\max\limits_{1\leq k\leq i-2} f(k,j-1)+dt_i$。
3. 转移优化：直接这样转移是 $O(n^2k)$ 的，需要记录一个 $premax(i,j)=\max\limits_{1\leq k\leq i}f(k,j)$，那么最终的转移方程：
$$f(i,j)=\max(f(i-1,j)+dt_i,premax(i-2,j-1)+dt_i)$$
4. 答案统计：最终答案为 $\sum a_i+\max(0,\max\limits_{1\leq i\leq n,1\leq j\leq k} f(i,j))$。

状态空间大小为 $O(nk)$，可以通过。需要注意判断 $i-2$ 是否大于等于 $0$，避免数组越界。

```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int N = 2e5 + 10;
int n, k, a[N], b[N];
ll dt[N], dp[N][15];
ll premax[N][15];

int main() {
    ios::sync_with_stdio(0); cin.tie(0);
    cin >> n >> k;
    ll sum = 0;
    for (int i = 1; i <= n; i ++) {
        cin >> a[i] >> b[i];
        sum += a[i];
        dt[i] = b[i] - a[i];
    }
    ll mxdt = 0;
    for (int i = 1; i <= n; i ++) {
        for (int j = 1; j <= k; j ++) {
            dp[i][j] = dp[i - 1][j] + dt[i];
            if (i - 2 >= 0)
                dp[i][j] = max(dp[i][j], premax[i - 2][j - 1] + dt[i]);
            mxdt = max(mxdt, dp[i][j]);
            premax[i][j] = max(premax[i - 1][j], dp[i][j]);
        }
    }
    cout << sum + mxdt << "\n";
    return 0;
}
```

---

### 题解 23：ABC466 E

- 作者：Damon77（UID 981592）
- 发布时间：2026-07-11 21:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/een45yjp

# 前言

本题解使用折叠框写法，适合希望部分独立思考的读者。

# 解题方法

:::info[Hint 1—— 操作转化]
把区间翻转操作转换为区间加 $1$ 操作。我们能发现如果某张牌最后翻转偶数次，则正面朝上，否则反面朝上。
:::

:::info[Hint 2—— 操作限制]
经过观察发现，所有位置一定不会被重复翻转，重复翻转相当于没有翻转，比如一个例子：

- 重复翻转

```
1 为正面朝上，2 为反面朝上
11111 全部翻转
22222 中间翻转
21112
```

- 分别翻转

```
1 为正面朝上，2 为反面朝上
11111 左边翻转
21111 右边翻转
21112

```

操作次数相同，所以翻转区间可以认为是不相交的。
:::

:::info[Hint 3—— 答案计算]
对牌 $i$ 进行翻转会导致答案增加 $b_i-a_i$。

把所有的 $b_i-a_i$ 放到一个序列里，我们发现问题变成了求 $k$ 段不交子段之和最大值为多少，这可以用动态规划解决。
:::

:::info[Hint 4—— 答案计算]
设计状态 $dp_{i,j}$ 为第 $i$ 张牌必须翻转，当前是第 $j$ 个子段。
:::

:::info[Hint 5—— 答案计算]
转移可以从 $dp_{i-1,j}$（原本的段）与 $\max dp_{t,j-1}$ 转移过来，其中 $t<i$。

前半部分直接做，后半部分可以使用最大值数组。

**注意更新顺序。**
:::

:::success[AC code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ls p<<1
#define rs p<<1|1
#define pb push_back

const ll N=4e5+10;
const ll M=2e3+10;
const ll inf=1e16;
const ll mod=1e9+7;

inline ll lowbit(ll x){
    return x&(-x);
}
ll n,k;
ll a[N],b[N],c[N];
ll ans=0;
ll dp[N][15];
ll maxx[N];
int main(){
    //ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++){
        cin>>a[i]>>b[i];
        c[i]=b[i]-a[i];
    }

    for(int i=1;i<=n;i++){
        for(int j=0;j<=k;j++){
            dp[i][j]=-inf;
            maxx[j]=-inf;
        }
    }
    dp[0][0]=0;
    maxx[0]=0;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=k;j++){
            dp[i][j]=max(dp[i-1][j]+c[i],maxx[j-1]+c[i]);
            
            ans=max(ans,dp[i][j]);
        }
        for(int j=1;j<=k;j++) maxx[j]=max(maxx[j],dp[i][j]);
    }
    for(int i=1;i<=n;i++){
        ans+=a[i];
    }
    cout<<ans<<'\n';
    return 0;
} 
```
:::

---

