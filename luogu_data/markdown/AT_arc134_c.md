# AT_arc134_c [ARC134C] The Majority

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc134_c

## 题目描述

有从 $1$ 到 $K$ 编号的 $K$ 个箱子。最初，这些箱子都是空的。

すぬけ君拥有一些写有 $1$ 到 $N$ 之间整数的球。在这些球中，写有数字 $i$ 的球有 $a_i$ 个。写有相同数字的球彼此之间不区分个体（即视为**相同**的球）。

すぬけ君打算把他拥有的所有球都放进这 $K$ 个箱子中。  
他希望做到以下要求：  
> 对于**每一个箱子**，数字为 $1$ 的球必须占据**过半数**。

所谓“占据过半数”是指：  
> 数字为 $1$ 的球的个数 **严格大于** 其他所有球的总数。

请计算，满足上述条件的放球方式有多少种。答案对 $998244353$ 取模。

两个放法被认为是不同的，当且仅当存在满足 $1\ \leq\ i\ \leq\ K,\ 1\ \leq\ j\ \leq\ N$ 的整数对 $(i,j)$ 时，第 $i$ 个箱子中写有数字 $j$ 的球的数量不同。

## 输入格式

> $ N $ $ K $ $ a_1 $ $ \cdots $ $ a_N $

## 输出格式

输出满足条件的放球方式的总数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
2 2
3 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2 1
1 100
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20 100
1073813 90585 41323 52293 62633 28788 1925 56222 54989 2772 36456 64841 26551 92115 63191 3603 82120 94450 71667 9325
```

### 样例输出 #3

```text
313918676
```

## 提示

### 数据范围

- 所有输入均为整数
- $1 \leq N \leq 10^5$
- $1 \leq K \leq 200$
- $1 \leq a_i < 998244353$

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：ARC134C The Majority

- 作者：binbin_200811（UID 539280）
- 发布时间：2024-01-05 07:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6shvbed5

# ARC134C The Majority

link：[【ARC134C】 The Majority](https://www.luogu.com.cn/problem/AT_arc134_c)

小清新数学题。（反正我做不出来）

#### 简要题意

有 $K$ 个箱子，编号为 $1$ 到 $K$ 的箱子。起初，所有箱子都是空的。

史努克有一些球，球上写着 $1$ 到 $N$ 的整数。在这些球中，有 $a_i$ 个球上写着数字 $i$。带有相同数字的球无法区分。

史努克决定把他所有的球都放进箱子里。他希望每个箱子里写着数字 $1$ 的球都是多数。换句话说，每个箱子里，写着数字 $1$ 的球的数量应该多于其他球的数量，即占到一半以上。

找出这样放置球的方法数，结果对 $998244353$ 取模。

当存在一对整数 $(i,j)$ 满足 $1\leq i\leq K,1\leq j\leq N$，并且在第 $i$ 个箱子中，写着数字 $j$ 的球的数量不同时，两种方式被认为是不同的。

#### 思路

把每个 $1$ 号球先和每个不是 $1$ 号球配对一下，再在每个盒子里都放 $1$ 个 $1$ 号球。

这样子剩下了 $a_1-\sum\limits_{i=2}^na_i-k$ 个 $1$ 号球。

同时保证了 $1$ 号球是多数的条件。

现在使 $a_1-\sum\limits_{i=2}^na_i-k \to a_1$。

接下来球都可以任意放，对于单个种类的球看做有 $a_i$ 个球，放到 $k$ 个盒子里，允许空放的问题。

这个经典问题的答案是 $C_{a_i+k-1}^{k-1}$。

最终答案是
$$
\prod_{i=1}^n C_{a_i+k-1}^{k-1}
$$

#### CODE

```cpp
#include<bits/stdc++.h>
using namespace std;

#define ll long long
#define mod 998244353

const int maxn=1e5+5;

ll n,k,sum,ans;
ll a[maxn],fac[maxn],inv[maxn];

ll ksm(ll x,ll y)
{
    ll sum=1;
    for(;y;y/=2,x=x*x%mod) if(y&1) sum=sum*x%mod;
    return sum;
}
ll C(ll n,ll m)
{
    if(n<=m) return 1;
    ll sum=inv[m];
    for(ll i=n-m+1;i<=n;i++) sum=sum*i%mod;
    return sum;
}

int main()
{
    scanf("%lld%lld",&n,&k);

    fac[0]=1;
    for(int i=1;i<=k;i++) fac[i]=fac[i-1]*i%mod;
    inv[k]=ksm(fac[k],mod-2);
    for(int i=k-1;i>=0;i--) inv[i]=inv[i+1]*(i+1)%mod;

    for(int i=1;i<=n;i++) scanf("%lld",&a[i]);
    for(int i=2;i<=n;i++) sum+=a[i];

    a[1]=a[1]-sum-k;
    if(a[1]<0)
    {
        printf("0");
        return 0;
    }

    ans=1;
    for(int i=1;i<=n;i++)
        ans=ans*C(a[i]+k-1,k-1)%mod;
    printf("%lld",ans);
}
```

---

### 题解 2：题解：[ARC134C] The Majority

- 作者：ln001（UID 644963）
- 发布时间：2024-11-01 07:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/onmbayid

## 题意
$n$ 种小球，每种有 $a_i$ 个，同种小球本质相同。

有 $k$ 个本质不同的盒子，现在要将所有的小球都放到盒子里，并要求**在每个盒子中**，种类为 $1$ 的小球出现次数**超过**该盒子中小球个数的一半。

求方案数，结果对 $998244353$ 取模。

## 做法
设第 $ i $ 个盒子中装有 $ b_i $ 个编号不是 $ 1 $ 的小球。要使方案合法当且仅当该盒子放**至少** $ b_i + 1 $ 个编号为 $ 1 $ 的小球。

有 $ \sum\limits_{j = 1}^k (b_j + 1) = \sum\limits_{j = 1}^k b_j + \sum\limits_{j = 1}^k 1 = \sum\limits_{i = 2}^n a_i + k $。即对于任意一种放置方案，有 $\sum\limits_{i = 2}^n a_i + k$ 个编号为 $ 1 $ 的小球放置位置与方案的合法性有关，不可被移动。其余编号为 $ 1 $ 的小球与其他小球可随意放置。

利用[隔板法](https://zhuanlan.zhihu.com/p/106135565#:~:text=%E7%94%B1%E4%BA%8E%E9%9A%94%E6%9D%BF%E6%B3%95,%E4%B9%9F%E5%B0%B1%E8%BF%8E%E5%88%83%E8%80%8C%E8%A7%A3%E4%BA%86%E3%80%82)对每个小球计算方案数即可。

[Code](https://vjudge.net/solution/55592613/mFsr0FQbTdK5j8iNgx26)

---

### 题解 3：[ARC134C] The Majority 题解

- 作者：Pretharp（UID 612663）
- 发布时间：2023-03-07 18:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nnl2rzrs

upd on 2024.1.5：将之前写反的、写错的式子更正了。

## 思路

我们不妨先将所有编号为 $1$ 的和编号为其它一一配对。我们将配对好的球按对放入盒子中，方案数为：

$$
\prod\limits^N_{i=2}\binom{a_i+K-1}{K-1}
$$

这里可以用插板法理解，其中 $a_i+K-1$ 可以理解为板子不必插满 $K-1$ 个。

此时，我们已经做到每个盒子之中编号为 $1$ 的球的数量等于编号不为 $1$ 的球的数量。我们只要再将剩下的（即之前没有配对的）编号为 $1$ 的球放入盒子中（其中每个盒子至少放入一个），方案数为：

$$
\binom{(a_1-\sum\limits^N_{i=2}a_i)-1}{K-1}
$$

同样可以用插板法理解。

所以最终答案为：

$$
\binom{(a_1-\sum\limits^N_{i=2}a_i)-1}{K-1}\prod\limits^N_{i=2}\binom{a_i+K-1}{K-1}
$$

时间复杂度 $O(NK)$。

## 代码：

```cpp
#pragma GCC optimize("Ofast")
#include<bits/stdc++.h>
#define ll long long
#define int long long
#define db long double
#define endl '\n'
#define pii pair<int,int>
#define fir first
#define sec second
#define pb push_back
#define mijacs using
#define so namespace
#define lovely std
mijacs so lovely;
const int INF2=0x3f3f3f3f;
const int mod1=998244353;
const int mod2=1e9+7;
const ll INF1=1e18;
const int N=1e5+5,K=205;
int n,k,a[N],sum,f[K],ans=1;
int qmi(int a,int k)
{
	int res=1;
	while(k){
		if(k&1) (res*=a)%=mod1;
		(a*=a)%=mod1;
		k>>=1;
	}
	return res;
}
int C(int x,int y)
{
	int res=1;
	for(int i=x-y+1;i<=x;i++){
		(res*=i)%=mod1;
	}
	(res*=qmi(f[y],mod1-2))%=mod1;
	return res;
}
signed main()
{
	//freopen("input.in","r",stdin);
	//freopen("output.out","w",stdout);
	cin.tie(0),cout.tie(0);
	ios_base::sync_with_stdio(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		sum=sum+a[i];
	}
	sum=a[1]-(sum-a[1]);
	if(sum<k) return cout<<0<<endl,0;
	f[0]=1;
	for(int i=1;i<=k;i++){
		f[i]=f[i-1]*i%mod1;
	}
	ans=C(sum-1,k-1)%mod1;
	for(int i=2;i<=n;i++){
		ans=(ans*C(a[i]+k-1,k-1))%mod1;
	} 
	return cout<<ans<<endl,0;
}
```

---

### 题解 4：题解：AT_arc134_c [ARC134C] The Majority

- 作者：zhengpie（UID 677078）
- 发布时间：2026-09-04 16:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4zv2l7k4

### 思路

首先，每个箱子里都必须有至少一个 $1$ 号球，否则因为 $0$ 不大于 $0$，直接与题意矛盾了。此时，所有的箱子都是满足要求的。

然后，我们不难发现把球放进去后再判断这种方法是否满足要求是非常麻烦的，因此我们换一种思路：考虑把所有的非 $1$ 号球都跟一个 $1$ 号球**绑定**，这样一个非 $1$ 号球被放入时，一个 $1$ 号球也随之被放入了，这样显然是不会打破原本满足要求的性质的。

接着，对于每种颜色的球，我们只需求解把这些球放入 $k$ 个盒子里，且允许有合理放 $0$ 个球的问题。这个问题的解决方案就是著名的[插板法](https://baike.baidu.com/item/%E6%8F%92%E7%A9%BA%E6%B3%95/4862293?fr=aladdin)，对于该颜色的球的方案数即为 $\operatorname{C}_{a_i+k-1}^{k-1}$。

最后将所有颜色的球的方案数相乘即可，注意捆绑后剩下的 $1$ 号球也要参与统计。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
int n,k,a[114514],sum,fac[114514],inv[114514],ans = 1;
const int mod = 998244353;
int qpow(int a,int b)
{
	if(b == 0) return 1;
	if(b == 1) return a;
	int res = qpow(a,b / 2);
	if(b & 1) return res * res % mod * a % mod;
	return res * res % mod;
}
void init()
{
	fac[0] = inv[0] = fac[1] = inv[1] = 1;
	for(int i = 2;i <= 100000;i++) fac[i] = fac[i - 1] * i % mod,inv[i] = qpow(fac[i],mod - 2); 
}
int C(int nn,int m)
{
	int res = 1;
	for(int i = nn;i >= nn - m + 1;i--) res = res * i % mod;
	res = res * inv[m] % mod;
	return res;
}
signed main()
{
	ioimprove();
	cin>>n>>k>>a[1];
	for(int i = 2;i <= n;i++) cin>>a[i],sum += a[i];
	a[1] -= (sum + k);
	if(a[1] < 0) return cout<<0,0;
	init();
	for(int i = 1;i <= n;i++) ans = ans * C(a[i] + k - 1,k - 1) % mod;
	cout<<ans;
	
	return 0;
}
```

---

### 题解 5：题解：AT_arc134_c [ARC134C] The Majority

- 作者：DX3906_ourstar（UID 1268524）
- 发布时间：2025-07-16 07:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xwv83am7

[博客园](https://www.cnblogs.com/D3906-ourstar/articles/18986769)。

## 前置知识：插板法

考虑如下问题。

> 现有 $n$ 个球和 $k$ 个盒子，将球全部放入盒子中并要求每个盒子里至少有一个球，求方案数。

我们可以把问题看作将 $(k-1)$ 个插板插入到 $n$ 个元素间的 $(n-1)$ 个空中。

这等价于在 $(n-1)$ 个东西中选出 $(k-1)$ 个来。由组合数公式，此时答案为 $C_{n-1}^{k-1}$。

进一步地，如果允许一部分盒子空着，我们又应该怎么做呢？

我们原来的问题，实际上等价于求 $\sum\limits_{i=1}^{k}x_i=n$ 的正整数解。那么，我们的新问题就是求这个方程的非负整数解。

考虑二者间的转换。不难发现，对于后者，将等号左边的每个 $x_i$ 加上 $1$，再在等号右边加上 $k$，就转化成了前一种问题，即求 $\sum\limits_{i=1}^{k}x_i+1=n+k$ 的正整数解。

还是由一样的思想，答案为 $C_{n+k-1}^{k-1}$。

这是一个基本结论，后面有用。

## 分析

简明题意：有 $k$ 个盒子，$n$ 种球，颜色为 $i$ 的球有 $a_i$ 个；将球全部放入盒子中，要求每个盒子中颜色为 $1$ 的球必须严格多余其余颜色的球的个数之和；求方案数。

设第 $i$ 个盒子里，颜色为 $1$ 的球有 $b_i$ 个，其他颜色的球共有 $c_i$ 个。再约定，“$1$ 号球”指颜色为 $1$ 的球，“其他球”指颜色不为 $1$ 的球。那么再形式化一点，就可以得到如下的约束条件：

* $(\sum\limits_{i=1}^{n}a_i)$ 个球应全部放入 $k$ 个盒子中（称为约束条件 $1$）；

* 对于 $\forall i\in[1,n]\cap\mathbb{Z}$，必有 $b_i>c_i$，即 ${b_i}_{\min}=c_i+1$（称为约束条件 $2$）。


约束条件 $2$ 不太好直接处理，考虑推一波式子。

## 推导

由约束条件 $2$，若要保证合法，则有

$$
\begin{align*}
(\sum\limits_{i=1}^{k}b_i)_{\min}&=\sum\limits^k_{i=1}{b_i}_{\min} \\
&= \sum\limits^k_{i=1}{c_i+1}\\
&=k+\sum\limits_{i=1}^{k}c_i
\end{align*}
$$

联系实际意义，$(\sum\limits_{i=1}^{k}b_i)_{\min}$ 是 $1$ 号球的最少数量，$\sum\limits_{i=1}^{k}c_i$ 即为其他球的总数量。又由我们的约定，其他球的总数也可以表示为 $\sum\limits_{i=2}^{n}a_i$。那么，$1$ 号球的总数最少应为 $(k+\sum\limits_{i=2}^{n}a_i)$。这一部分的球不可以随意安排，否则情况不合法。

此时若 $k+\sum\limits_{i=2}^{n}a_i>a_1$，则 $1$ 号球不够多，不存在合法的方案，答案直接为 $0$。

不难想到，剩余的 $1$ 号球是可以自由安排的，也就是说，可以自由安排的 $1$ 号球至多有 $(a_1-k-\sum\limits_{i=2}^{n}a_i)$ 个。这个式子比较长，为直观起见，我们记为 $tmp$。那么，现在要考虑的，就是把 $tmp$ 个 $1$ 号球放入 $k$ 个盒子中的方案数。

有没有觉得眼熟？由插板法，$1$ 号球的放法有 $C_{tmp+k-1}^{k-1}$ 种。

接着考虑其他球。对于第 $i$ 种球，我们要求的就是 $a_i$ 个球放入 $k$ 个盒子的方案数。还是由插板法，第 $i$ 种球的放法有 $C_{a_i+k-1}^{k-1}$ 种。由乘法原理，其他球的总方案数应为每一个其他球的方案数相乘，即有 $\prod\limits_{i=2}^{n}C_{a_i+k-1}^{k-1}$ 种。

还是由乘法原理，所有球的方案总数为 $1$ 号球的方案数乘上其他球的方案数，那么我们的答案就是：

$$
C_{tmp+k-1}^{k-1}\cdot\prod\limits_{i=2}^{n}C_{a_i+k-1}^{k-1}
$$

其中 $tmp=a_1-k-\sum\limits_{i=2}^{n}a_i$。

## 代码

数据规模不是很大，因此我们可以预处理逆元。

但是没有取模，因此对于组合数的运算，我们应将式子的分子、分母逐步化简以避免溢出。

```
#include<iostream>
#include<cstring>
#define ll long long
#define INF 1e18
using namespace std;

const int N=1e6+5;
const ll mod=998244353; 

namespace OIfast{
	
	char buf[1<<21],*p1,*p2,*top, buffer[1<<21];
	#define getchar() (p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?0:*p1++)
	
	inline ll read(){
		register ll n=0;
		register ll f=1;
		register char c=getchar();
		while(c<'0'||c>'9'){
			if(c=='-')f=-1;
			c=getchar();
		}
		while(c>='0'&&c<='9'){
			n=(n<<1)+(n<<3)+(c^48);
			c=getchar();
		}
		return n*f;
	}
	
	inline void print(register ll n){
		register short sta[40];
		register short top=0;
		if(n<0)n=~n+1,putchar('-');
		do{
			sta[top++]=n%10;
			n/=10;
		}while(n);
		while(top)putchar(sta[--top]^48);
		return ;
	}
	
	inline void write(register ll n,register char c){
		print(n),putchar(c);
		return ;
	}
	
}using namespace OIfast;

int n,k;
ll a[N],mem[N];

namespace Math{
	
	inline ll mul(ll a,ll b){
		return ((a%mod)*(b%mod))%mod;
	}
	
	inline ll qpow(ll a,ll b){
		ll res=1;
		while(b){
			if(b&1)res=mul(res,a);
			a=mul(a,a),b>>=1;
		}
		return res;
	}
	
	inline ll ny(ll a){
		return qpow(a,mod-2);
	}
	
	inline void init(){
		for(int i=1;i<N;++i){
			mem[i]=ny(i);
//			if(mem[i]==0)write(543543543543,'\n');
		}
		return ;
	}
	
	inline ll C(ll n,ll m){
		if(m>n)return 0;
		ll res=1;
		for(int i=n;i>=n-m+1;--i)res*=i,res%=mod;
		for(int i=m;i>=1;--i)res*=mem[i],res%=mod;
		return res; 
	}
	
}using namespace Math;

signed main(){
//	ios::sync_with_stdio(false);
//	cin.tie(0),cout.tie(0);
	init();
	n=read(),k=read();
	for(int i=1;i<=n;++i)a[i]=read();
	ll sum=0;
	for(int i=2;i<=n;++i)sum+=a[i];
	ll tmp=a[1]-sum-k;
	if(tmp<0)return write(0,'\n'),0;
	ll sol1=C(tmp+k-1,k-1);
	ll sol2=1;
	for(int i=2;i<=n;++i)sol2=mul(sol2,C(a[i]+k-1,k-1));
//	write(sol1,' '),write(sol2,'\n');
	write(mul(sol1,sol2),'\n');
	return 0;
}

#undef ll
#undef INF

/*
k 个盒子，n 种球，第 i 种球有 a[i] 个
将球全部放入盒子中，要求每个盒子里种类为 1 的球不少于其余种类的球的个数之和
求方案数
*/
```

---

### 题解 6：AT_arc134_c [ARC134C] The Majority

- 作者：shiziyu111（UID 615607）
- 发布时间：2025-07-15 20:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ktr7jkl2

# 题目大意

给定你 $N$ 种角色，第 $i$ 种角色的数量为 $a_i$，以及 $K$ 个副本，要求每个副本中第 $1$ 种角色的数量大于其它种类角色数量之和（不是大于等于，别被题目翻译坑了），求方案数。
# 分析

我们将问题略微简化，去掉第 $1$ 种角色大于其它种类角色数量之和的限制，问题就变成了：将所有角色放入 $K$ 个副本中，求方案数。

很显然，我们只需要枚举 $i$，将每一次的 $a_i$ 分配进 $K$ 个副本里，因为副本里可以没有角色（之后每一个房间要加上一个 $1$ 号角色），所以此时方案数为 $\binom{a_i+K-1}{K-1}$，最后的答案也就是：
$$\sum_{i=1}^N\binom{a_i+K-1}{K-1} $$

我们现在再来考虑第 $1$ 种角色大于其它种类角色数量之和的情况。

我们不妨给每一个其它角色都配上一个第 $1$ 种角色，这样能保证每个房间中第 $1$ 种角色的数量不小于其他角色的数量，我们再为每一个房间都配上一个 $1$ 号角色，这样就能丢弃等号，由不小于变为大于。

因此，$a_1$ 需要减去 $\sum_{i=2}^Na_i$，并额外减去每个副本的“钦差大臣”，也就是 $K$，再按照上述方法求解，就可以解决此问题了。
# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+5,mod=998244353;
int a[N];	
int n,k;
int qpow(int a,int b)
{
	int res=1,base=a;
	while(b)
	{
		if(b%2==1) res=(res*base)%mod;
		base=base*base%mod;
		b/=2; 
	}
	return res;
}
int fact[N];
int Cal(int n,int k) 
{
	int res=1;
    for(int i=n-k+1;i<=n;i++)
    {
    	res*=i;
    	res%=mod; 
	}
	res*=qpow(fact[k]%mod,mod-2);
	res%=mod;
    return res;
}
signed main()
{

	cin>>n>>k;
	fact[0]=1;
	fact[1]=1;
    for (int i=2;i<=1e6;i++) 
	{
        fact[i]=fact[i-1]*i%mod;
    }
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		if(i!=1)
		{
			a[1]-=a[i];
		}
	}
	a[1]-=k;
	if(a[1]<0)
	{
		cout<<0;
		exit(0);
	}
	int ans=1;
	for(int i=1;i<=n;i++)
	{
		ans*=Cal(a[i]+k-1,k-1);
		ans%=mod;
	}
	cout<<ans;
	return 0;
} 
```

---

### 题解 7：题解：AT_arc134_c [ARC134C] The Majority

- 作者：AstaVenti_（UID 764773）
- 发布时间：2024-10-03 16:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/55xm9vjr

# $\mathbf{0x00}$ 启

蒟蒻的第 $\color{red}\mathbf{40}$ 篇题解。

# $\mathbf{0x01}$ 承

有 $n$ 种角色，分别为 $a_1,a_2,a_3\cdots a_n$，还有 $k$ 个副本，记第 $i$ 每种角色使用数量为 $c_i$，每个副本需要的角色中，$c_{a_1}>c_{a_2}+c_{a_3}+\cdots +c_{a_n}$，要用完全部角色，有多少种方式？

# $\mathbf{0x02}$ 转

一道非常好的组合计算题（以下简称 $a_1$ 种角色为主 C，其余角色为辅助）。

很显然当一个副本里面 $c_{a_1}=c_{a_2}+c_{a_3}+\cdots +c_{a_n}$ 时可以认为这个副本没有人，还需要一个主 C 才能满足条件；而如果我们连上面情况都不能满足，即 $c_{a_1}<k+c_{a_2}+\cdots c_{a_n}$ 时（加 $k$ 是因为每个副本在主 C 数与辅助数量相等时还要有一个主 C），就没有方案可行，输出 $0$；否则对于主 C 和辅助配对完之后的结果，剩余的主 C 数量 $c_{a_1}-c_{a_2}-c_{a_3}-\cdots c_{a_n}$ 可以放到 $k$ 个副本里面且每个副本至少有一个主 C，这一点可以用隔板法解决，答案为：$\prod_{i = 2}^{n}C^{k-1}_{a_i+k-1}$。

# $\mathbf{0x03}$ 合

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod=998244353;
ll n,k,tmp,x=0,y=0,a[100005];
ll ksm(ll b,ll e=mod-2) {
	ll a=1;
	while(e) {
		if(e%2)(a*=b)%=mod;
		(b*=b)%=mod,e/=2;
	}
	return a;
}
ll C(ll n,ll m) {
	if(m>n/2)m=n-m;
	if(n<m)return 0;
	ll r1=1,r2=1;
	for(ll i=0; i<m; i++)(r1*=(n-i))%=mod,(r2*=(i+1))%=mod;
	return r1*ksm(r2,mod-2)%mod;
}
int main() {
	cin>>n>>k;	
	for(ll i=1;i<=n;i++){
		if(i==1)cin>>a[i];
		if(i>=2){
			cin>>a[i];
			y+=a[i];
		}
	}
	if(a[1]<y+k) {
		cout<<0;
		return 0;
	}
	a[1]-=(y+k);
	//put x balls into k boxes
	ll ans=1;
	for(ll i=1; i<=n; i++) {
		ans=ans*(C(a[i]+k-1,k-1)%mod)%mod;
	}
	cout<<(ans%mod+mod)%mod;
}
```

---

### 题解 8：题解：AT_arc134_c [ARC134C] The Majority

- 作者：zhangjiahe__（UID 739120）
- 发布时间：2024-10-03 17:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hdzg1vvn

# 思路：

除第一种角色外，都可以视作一种角色，所以把他们的数量相加。

考虑将第一种角色和其余角色如何配对，可以利用插板法进行思考。公式为：

 $\prod_{i=2}^{n} \binom {a_i+K-1} {K-1}$

已经将辅助角色配完，还有一些待配的一角色，也可以用插板法解决，配对方案数为：

 $\binom {({a_1 - \sum_{i=2}^{n} a_i)-1}} {K-1}$

综上，将两种方案数相乘，即为最终答案。

设 $p$ 为模数 $=998244353$，

计算时间复杂度为 $O(\log p \times Kn)$。

# 代码：


```cpp
#include <bits/stdc++.h>
using namespace std;
long long n, k, a[100005], p = 998244353, dp[305], els, ans;
long long fastpow(long long a, long long b)
{
	if(b == 1) return a;
	if(b == 0) return 1;
	if(b % 2 == 0)
	{
		long long t = fastpow(a, b / 2) % p;
		return (t % p) * (t % p) % p;
	}
	else
	{
		long long t = fastpow(a, b / 2) % p;
		return (t % p) * (t % p) % p * (a % p) % p;
	}
}
long long C(long long n, long long m)
{
    long long res = 1;
    for(int i = n-m+1; i <= n; i++)
    {
        res *= i;
        res %= p;
    }
    res *= fastpow(dp[m], p-2);
    return res % p;
}
int main()
{
    cin >> n >> k;
    for(int i = 1; i <= n; i++)
    {
        cin >> a[i];
        els += a[i]; //els为
    }
    if(2*a[1]-k < els) //配不开
    {
        cout << 0;
        return 0;
    }
    els = 2*a[1]-els;
    dp[0] = 1;
    for(int i = 1; i <= k; i++)
        dp[i] = dp[i-1]*i%p;
    ans = C(els-1, k-1) % p;
    for(int i = 2 ; i<= n; i++)
    {
        ans *= C(a[i]+k-1, k-1);
        ans %= p;
    }
    cout << ans;
}
```

---

