# AT_keyence2019_f Paper Cutting

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_keyence2019_f

## 题目描述

有一张纵向长度为 $H+1$、横向长度为 $W+1$ 的长方形纸张放在桌子上。我们定义 $xy$ 坐标系，使得纸张的四个角的坐标分别为 $(0, 0)$、$(W+1, 0)$、$(0, H+1)$、$(W+1, H+1)$。

这张纸可以沿着直线 $x=1,2,\ldots,W$ 和直线 $y=1,2,\ldots,H$ 进行切割。从这 $H+W$ 条直线中选择 $K$ 条，按照某种顺序依次沿这些直线切割纸张，形成一个长度为 $K$ 的操作序列。

每次切割的得分定义为切割后此时存在的纸片数量。操作序列的得分为 $K$ 次切割得分的总和。

请计算所有可能的长度为 $K$ 的操作序列的得分之和。由于答案可能非常大，请输出其对 $10^9+7$ 取模的结果。

## 输入格式

输入通过标准输入按以下格式给出。

> $H$ $W$ $K$

## 输出格式

请输出所有可能的操作序列得分之和对 $10^9+7$ 取模的结果。

## 样例

### 样例输入 #1

```text
2 1 2
```

### 样例输出 #1

```text
34
```

### 样例输入 #2

```text
30 40 50
```

### 样例输出 #2

```text
616365902
```

## 提示

## 限制条件

- $1 \leq H, W \leq 10^7$
- $1 \leq K \leq H+W$
- $H, W, K$ 均为整数

## 样例解释 1

将沿直线 $x=1$ 的切割记为 $x_1$，沿直线 $y=1$ 的切割记为 $y_1$，沿直线 $y=2$ 的切割记为 $y_2$。所有 $6$ 种可能的操作序列及其得分如下：

- $y_1, y_2$：$2+3=5$
- $y_2, y_1$：$2+3=5$
- $y_1, x_1$：$2+4=6$
- $y_2, x_1$：$2+4=6$
- $x_1, y_1$：$2+4=6$
- $x_1, y_2$：$2+4=6$

这些得分的总和为 $34$。

## 样例解释 2

不要忘记输出得分之和对 $10^9+7$ 取模的结果。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT keyence2019 F Paper Cutting 题解

- 作者：stntn（UID 251324）
- 发布时间：2023-05-18 15:34
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/nhnc01b9

神仙题，留作纪念，~~虽然我没做出来。~~

## 题意

一张大小为 $(H+1,W+1)$ 的网格纸，你需要进行 $K$ 次操作，每次横向或纵向沿着格线切一刀，并获得当前纸片数量的得分，问所有方案的总得分。

## 计数转期望

下面令 $n=H+W$。

如果我们能计算出所有方案的期望得分，那么乘上方案数即为答案。方案总数为 $n(n-1)(n-2)\cdots(n-k-1)$。

对于其中一个以网格 $(i,j)$ 为左下角的矩形，我们令其期望得分为 $f(i,j)$，那么 $\sum_{i=0}^H \sum_{j=0}^W f(i,j)$ 即为所求。

一个以 $(i,j)$ 作为最下角的矩形要做贡献当且仅当存在操作 $x=i,y=j$，之后每次操作该矩形对答案的贡献为 $1$。

那么上述操作存在的概率为：$\frac{\binom{K}{2}}{\binom{n}{2}}$，即共 $\binom{n}{2}$ 对，这一对需要出现在 $\binom{K}{2}$ 对中。

此后若存在另一刀位于这两刀之后会造成 $1$ 的贡献，那么对于每额外一刀，形成这样的三次操作的概率为 $\frac{\binom{K}{3}}{\binom{n}{3}} \times \frac{1}{3}$，其中 $\frac{1}{3}$ 保证第三刀位于最后。

把二者加起来，因为权值都为 $1$，故 $f(i,j)=\frac{\binom{K}{2}}{\binom{n}{2}} + \frac{\binom{K}{3}}{\binom{n}{3}} \times \frac{1}{3} \times (n-2)$，其中 $n-2$ 为除开两刀外每一刀都可能做贡献。

但是存在特殊情况 $i=0$ 或 $j=0$，这样的话两刀中已经存在部分，同理算一下就行了。

复杂度瓶颈在于算方案总数，复杂度 $O(H+W)$。

## CODE

```cpp
#include<bits/stdc++.h>
#define N 10000010
#define int long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define per(i,a,b) for(int i=a;i>=b;i--)
#define mod 1000000007
using namespace std;
template <typename T> inline void read(T &a)
{
	a=0;T w=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')w=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){a=(a<<3)+(a<<1)+(ch^48);ch=getchar();}
	a*=w;
}
template <typename T,typename ...Args> inline
void read(T &x,Args &...args){read(x);read(args...);}
const int inv2=500000004ll,inv3=333333336ll,inv6=166666668ll;
int H,W,n,k,ans=1,CK2,CK3,CN2,CN3;
inline int inv(int a,int b=mod-2)
{
	int res=1;
	for(;b;b>>=1,(a*=a)%=mod) if(b&1) (res*=a)%=mod;
	return res;
}
inline int f(){return (CK2*inv(CN2)%mod+CK3*inv(CN3)%mod*inv3%mod*(n-2)%mod)%mod;}//(i>0,j>0)
inline int g(){return (k*inv(n)%mod+CK2*inv(CN2)%mod*inv2%mod*(n-1)%mod)%mod;}//(i=0||j=0)
inline int h(){return k;}//(0,0)
signed main()
{
	read(H,W,k);n=H+W;
	CK2=k*(k-1)%mod*inv2%mod;
	CK3=k*(k-1)%mod*(k-2)%mod*inv6%mod;
	CN2=n*(n-1)%mod*inv2%mod;
	CN3=n*(n-1)%mod*(n-2)%mod*inv6%mod;
	rep(i,0,k-1) (ans*=(n-i))%=mod;
	printf("%lld\n",ans*((H*W)%mod*f()%mod+(H+W)%mod*g()%mod+h())%mod);
	return 0;
}
```

---

### 题解 2：题解：AT_keyence2019_f Paper Cutting

- 作者：thousands_of_years（UID 907667）
- 发布时间：2026-05-08 20:51
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ow6b2a2e

## solution
推式子。答案是：
$$
ans = \sum_{i=0}^n \sum_{j=0}^m [1 \leq i + j \leq k](i+1)(j+1) \binom{n}{i} \binom{m}{j} (i+j)!  \binom{n+m-i-j}{k-i-j} (k-i-j)! 
$$
意思是，我们先确定一个贡献 $(i+1)(j+1)$，满足此贡献时应当切割了 $i$ 条水平线，$j$ 条竖直线，$i$ 条水平线在 $n$ 条总水平线中选择，$j$ 条竖直线在 $m$ 条总竖直线中选择,然后这前面 $i+j$ 条线任意排列，又在剩下的当中选择没选完的 $k-i-j$ 条线，也是任意排列。

考虑枚举 $i+j$ 之和 $s$，那么式子为：
$$
ans = \sum_{s=1}^k \sum_{i+j=s} (i+1)(j+1) \binom{n}{i} \binom{m}{j} s!  \binom{n+m-s}{k-s} (k-s)! 
$$
把后面不与 $i,j$ 相关的拉出来，我们目标是求 
$$
\sum_{i+j=s} (i+1)(j+1) \binom{n}{i} \binom{m}{j}
$$
拆出来
$$
\sum_{i+j=s} i j \binom{n}{i} \binom{m}{j}+i \binom{n}{i} \binom{m}{j}+ j \binom{n}{i} \binom{m}{j}+\binom{n}{i} \binom{m}{j}
$$
考虑使用吸收恒等式，得到
$$
\sum_{i+j=s} m n \binom{n-1}{i-1} \binom{m-1}{j-1}+n \binom{n-1}{i-1} \binom{m}{j}+ m \binom{n}{i} \binom{m-1}{j-1}+\binom{n}{i} \binom{m}{j}
$$
这样子各部分就可以进行范德蒙德卷积，得到
$$
m n \binom{n+m-2}{s-2}+(n+m) \binom{n+m-1}{s-1} +\binom{n+m}{s}
$$
那答案就是
$$
ans = \sum_{s=1}^k s!  \binom{n+m-s}{k-s} (k-s)! (m n \binom{n+m-2}{s-2}+(n+m) \binom{n+m-1}{s-1} +\binom{n+m}{s})
$$
## code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e7+9,mod=1e9+7;
#define int long long
namespace zuhe{
	int inc[N],inv[N];
	int qpow(int a,int b)
	{
		int res=1;
		while(b)
		{
			if(b&1) res=res*a%mod;
			a=a*a%mod;
			b>>=1;
		}
		return res;
	}
	void prework(int num)
	{
		inc[0]=inv[0]=1;
		for(int i=1;i<=num;i++)
		{
			inc[i]=inc[i-1]*i%mod;
		}
		inv[num]=qpow(inc[num],mod-2);
		for(int i=num-1;i>=1;i--)
			inv[i]=inv[i+1]*(i+1)%mod;
	}
	int C(int n,int m)
	{
		if(n<0 || m<0 || m-n<0) return 0;
		return inc[m]*inv[n]%mod*inv[m-n]%mod;
	}
}
using namespace zuhe;
#define endl "\n"
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n,m,k;
	cin>>n>>m>>k;
	zuhe::prework(n+m);
	int ans=0;
	for(int s=1;s<=k;s++)
	{
		int res=(C(s,n+m)+(n+m)*C(s-1,n+m-1)%mod+n*m%mod*C(s-2,n+m-2)%mod)%mod;
		res=res*inc[s]%mod*C(k-s,n+m-s)%mod*inc[k-s]%mod;
		ans=(ans+res)%mod;
	}
	cout<<ans;
	return 0;
}
/*
*/
```

---

### 题解 3：题解：AT_keyence2019_f Paper Cutting

- 作者：q1uple（UID 539133）
- 发布时间：2026-05-08 21:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qnse8u5u

~~这也不难啊。孩子们我能秒黑题了真的假的。~~



直接大力枚举每一次操作的贡献，设第 $p$ 次操作的贡献为 $f(p)$。枚举横的线的大小，贡献显然是 $(i+1)(p-i+1)$，然后直接列出式子。

$$
f(p)= p!(K-p)! {H+W-p \choose K-p} \sum_{i=0}^{p} {H \choose i} {W \choose p-i} (i+1)(p-i+1)
$$

然后对后面的直接大力 GF。

$$
\begin{aligned}
F(x) &=\sum_{i} {H \choose i} x^i + \sum_{i} i {H \choose i} x^i = (1+x)^{H-1} (1+(H+1)x) \\
G(x) &=\sum_{i} {W \choose i} x^i + \sum_{i} i {W \choose i} x^i = (1+x)^{W-1} (1+(W+1)x) \\ 
\end{aligned}
$$

$$
H(x)=F(x)G(x)=(1+x)^{H+W-2} \left[(H+1)(W+1)x^2 +(H+W+2)x +1 \right]
$$

$$
\begin{aligned}
[x^p]H(x) &= [x^p] F(x)G(x) \\
&= [x^p] (1+x)^{H+W-2} \left[(H+1)(W+1)x^2 +(H+W+2)x +1 \right] \\
&= [x^p] (H+1)(W+1){H+W-2\choose p-2} + (H+W+2){H+W-2\choose p-1} + {H+W-2\choose p} \\ 
\end{aligned}
$$

所以答案是

$$
\sum_{p=1}^{K} p!(K-p)! {H+W-p \choose K-p} \left[(H+1)(W+1){H+W-2\choose p-2} + (H+W+2){H+W-2\choose p-1} + {H+W-2\choose p}\right]
$$

```cpp
int H,W,K;
cin>>H>>W>>K;
fac[0]=1;
rep(i,1,H+W)  fac[i]=(fac[i-1]*i)%mod;
infac[H+W]=qp(fac[H+W],mod-2,mod);
atrep(i,0,H+W-1)    infac[i]=(infac[i+1]*(i+1))%mod;
int res=0;
rep(p,1,K){
  int tmp=fac[p]%mod*fac[K-p]%mod*C(H+W-p,K-p)%mod;
  int fi=(H+1)*(W+1)%mod*C(H+W-2,p-2)%mod;
  int se=(H+W+2)%mod*C(H+W-2,p-1)%mod;
  int th=C(H+W-2,p);
  fi=(fi+se+th)%mod;
  res=(res+tmp*fi%mod)%mod;
}
cout<<res<<endl;
```

---

### 题解 4：Paper Cutting 题解

- 作者：喵仔牛奶（UID 560516）
- 发布时间：2024-02-02 12:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wjze87o4

# Preface

对着题解看了好久才看懂 /kk

# Solution

由于要求和的和，考虑算贡献。

考虑算所有长度为 $K$ 的操作序列中，第 $p$ 次操作的权值和。

枚举横向切的刀数，假设横向切了 $i$ 刀，这次的权值就是 $(i+1)(p-i+1)$。

先选 $i$ 行和 $p-i$ 列来切，方案 $\displaystyle\binom{H}{i}\binom{W}{p-i}$。

然后从剩下的 $H+W-p$ 个可以切的地方选 $K-p$ 刀来补足长度为 $K$ 的操作序列，这些刀可以随意排序，方案 $\displaystyle\binom{H+W-p}{K-p}\times(K-p)!$。

最后可以给前面的 $p$ 刀的随意排序，方案 $p!$。

所以，所有长度为 $K$ 的操作序列中，第 $p$ 次操作的权值和为：
$$p!(K-p)!\binom{H+W-p}{K-p}\sum_{i=0}^{p}\binom{H}{i}\binom{W}{p-i}(i+1)(p-i+1)$$

考虑快速求后面的 $\sum$：
$$
\begin{aligned}
& \sum_{i=0}^{p}\binom{H}{i}\binom{W}{p-i}(i+1)(p-i+1) \\
= & \sum_{i=0}^{p}\binom{H}{i}\binom{W}{p-i}(ip-i^2+p+1) \\
= & (p+1)\sum_{i=0}^{p}\binom{H}{i}\binom{W}{p-i}+\sum_{i=0}^{p}i(p-i)\binom{H}{i}\binom{W}{p-i} \\
= & (p+1)\sum_{i=0}^{p}\binom{H}{i}\binom{W}{p-i}+\sum_{i=0}^{p}HW\binom{H-1}{i-1}\binom{W-1}{p-i-1} \\
= & (p+1)\binom{H+W}{p}+HW\binom{H+W-2}{p-2}
\end{aligned}
$$

然后答案就出来了：
$$\sum_{p=1}^{K}p!(K-p)!\binom{H+W-p}{K-p}\times\left((p+1)\binom{H+W}{p}+HW\binom{H+W-2}{p-2}\right)$$

# Code
```cpp
LL H, W, k; MI ans;
Combinations<MI> C;
int main() {
	cin >> H >> W >> k, C.init(H + W);
	REP(p, 1, k)
		ans += C.fac[p] * C.fac[k - p] * C(H + W - p, k - p) * (C(H + W, p) * (p + 1) + C(H + W - 2, p - 2) * H * W);
	cout << ans << '\n';
    return 0;
}
```

---

### 题解 5：题解：AT_keyence2019_f Paper Cutting

- 作者：zhiyin123（UID 1033717）
- 发布时间：2024-12-26 11:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i9i1mj7i

支持 $Q$ 次询问的 $O(V+Q)$ 做法（其中 $V$ 为 $K$ 的值域）。

# 约定

在本文中，将体面里的字母替换成了其他字母：

- $n$：题面中的 $H$（水平线条数）。
- $m$：题面中的 $W$（竖直线条数）。
- $k$：题面中的 $K$（操作次数）。
- $ans$：答案。

# 一

首先，拆贡献，枚举 $i,j$ 表示当已经切割了 $i$ 条水平线，$j$ 条竖直线时，对答案造成的贡献。如下：

$$
ans=\sum_{i=0}^n\sum_{j=0}^m[1\leq i+j\leq k](i+1)(j+1)\binom{n}{i}\binom{m}{j}(i+j)!\binom{n+m}{k-i-j}(k-i-j)!
$$

稍微化简一下可得：

$$
ans=\frac{(n+m)!}{(n+m-k)!}\sum_{i=0}^n\sum_{j=0}^m[1\leq i+j\leq k]\frac{\displaystyle(i+1)(j+1)\binom{n}{i}\binom{m}{j}}{\displaystyle\binom{n+m}{i+j}}
$$

发现 $i+j$ 经常出现在令人讨厌的位置，所以不妨设 $s=i+j$，然后枚举 $s$，可得：


$$
ans=\frac{(n+m)!}{(n+m-k)!}\sum_{s=1}^k\frac{\displaystyle\sum_{i+j=s}(i+1)(j+1)\binom{n}{i}\binom{m}{j}}{\displaystyle\binom{n+m}{s}}
$$

观察 $\displaystyle\sum_{i+j=s}ij\binom{n}{i}\binom{m}{j}$ 的组合意义，发现他的组合意义如下：

有两个集合 $A,B$ 满足 $|A|=n,|B|=m$，并且 $A$ 和 $B$ **不交**，现在，要从 $A\cup B$ 中选出大小为 $s$ 的**子集** $S$，并在集合 $S\cap A$ 中选出**一个元素** $a$，然后在集合 $S\cap B$ 中选出一个元素 $b$，有多少种方案（每种方案都用**有序三元组** $(S,a,b)$ 表示，**两个方案不同当且仅当三元组不同**）。

而式子中的 $\displaystyle\sum_{i+j=s}(i+1)(j+1)\binom{n}{i}\binom{m}{j}$ 可以拆成：

$$
\sum_{i+j=s}\left(ij\binom{n}{i}\binom{m}{j}+i\binom{n}{i}\binom{m}{j}+j\binom{n}{i}\binom{m}{j}+\binom{n}{i}\binom{m}{j}\right)
$$

可以由组合意义化简为：

$$
\sum_{i+j=s}(i+1)(j+1)\binom{n}{i}\binom{m}{j}=
\binom{n+m}{s}+(n+m)\binom{n+m-1}{s-1}+nm\binom{n+m-2}{s-2}
$$

所以答案可以化简为：

$$
ans=\frac{(n+m)!}{(n+m-k)!}\sum_{s=1}^k\frac{\displaystyle\binom{n+m}{s}+(n+m)\binom{n+m-1}{s-1}+nm\binom{n+m-2}{s-2}}{\displaystyle\binom{n+m}{s}}
$$

此时，已经可以 $O(k)$ 计算了（要线性预处理*逆元*、*阶乘*、*阶乘逆元*）。

# 二

不过，我们还可以继续优化。我们将 $ans$ 式子中的组合数暴力拆开并化简，可得：

$$
ans=ans=\frac{(n+m)!}{(n+m-k)!}
\sum_{s=1}^k
\left(
1+s+\frac{nm}{(n+m)(n+m-1)}s(s-1)
\right)
$$

由公式

$$
\begin{gathered}
1+2+\cdots+t=\frac{t(t+1)}{2}\\
1^2+2^2+\cdots+t^2=\frac{t(t+1)(2t+1)}{6}
\end{gathered}
$$

可以去掉求和符号：

$$
ans=\frac{(n+m)!}{(n+m-k)!}
\left(
k+\frac{k(k+1)}{2}+\frac{nm}{(n+m)(n+m-1)}
	\left(
	\frac{k(k+1)(2k+1)}{6}-\frac{k(k+1)}{2}
	\right)
\right)
$$

这样就可以做到 $Q$ 次询问时，$O(k+Q)$ 的复杂度了（也要线性预处理*逆元*、*阶乘*、*阶乘逆元*）。

# 代码

~~可能有点乱。~~

```cpp
#include<bits/stdc++.h>
using std::cerr; using std::setw; using std::endl;
auto &fin=std::cin; auto &fout=std::cout;
template<typename Tp>
bool tomax(Tp &x,const Tp &y){if(x<y){x=y; return 1;} return 0;}
template<typename Tp>
bool tomin(Tp &x,const Tp &y){if(y<x){x=y; return 1;} return 0;}
using ll=long long;
constexpr ll MO=1e9+7,V=2e7;
ll mo(ll x){return x>=MO?x-MO:x;}
void n_add(ll &x,ll y){x=mo(x+y); return ;}
ll qpow(ll x,ll u){
	ll y=1;
	while(u){
		if(u&1) y=y*x%MO;
		x=x*x%MO;
		u>>=1;
	}
	return y;
}
ll inv(ll x){return qpow(x,MO-2);}
ll prod(ll l,ll r){
	ll y=1ll;
	for(ll i=l;i<=r;i++) y=y*i%MO;
	return y;
}
ll N=0,M=0,K=0;
ll S1(ll k){
	return k*(k+1)%MO*inv(2)%MO;
}
ll S2(ll k){
	return k*(k+1)%MO*((k<<1)+1)%MO*inv(6)%MO;
}
namespace std{
	ll ans=0;
	int main(){
		ans=prod(N+M-K+1,N+M)%MO
			*((K+S1(K)+N*M%MO*inv(N+M)%MO*inv(N+M-1)%MO*mo(S2(K)+MO-S1(K)))%MO)%MO;
		fout<<ans<<'\n';
		return 0;
	}
}
int main(){
    std::ios::sync_with_stdio(0); std::cin.tie(0); std::cout.tie(0);
	fin>>N>>M>>K;
	std::main();
	return 0;
}
```

---

### 题解 6：[Keyence2019F] Paper Cutting

- 作者：Hanx16Kira（UID 345225）
- 发布时间：2024-01-13 16:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1nm3n6gj

# Paper Cutting

[Luogu AT_keyence2019_f](https://www.luogu.com.cn/problem/AT_keyence2019_f)

## 题面翻译

有一个 $(H+1)\times(W+1)$ 的网格，网格中有 $H$ 条水平线和 $W$ 条竖直线。

你需要执行 $K$ 次操作，每次沿一条水平线或竖直线将网格切开。定义一次操作的权值为切割后网格被切分的块数。

定义一个操作序列的权值为 $K$ 次操作的权值和。

求所有操作序列的权值之和，答案对 $10^9+7$ 取模。

其中 $1\leq H,W\leq 10^7$，$1\leq K \leq H+W$，且 $H,W,K$ 为整数。

## Solution

考虑单次操作的贡献是什么，假设当前为第 $t$ 次操作。考虑第 $t$ 次操作为当前操作的操作序列个数，容易算出为：

$$
t!(k-t)!\binom{H+W-t}{K-t}
$$

而这次操作的贡献为：

$$
\sum\limits_{i=0}^t\binom{H}{i}\binom{W}{t-i}(i+1)(t-i+1)
$$

那么贡献即为：

$$
t!(K-t)!\binom{H+W-t}{K-t}\sum\limits_{i=0}^t\binom{H}{i}\binom{W}{t-i}(i+1)(t-i+1)
$$

序列个数不难 $\mathcal O(n)-\mathcal O(1)$ 计算，而贡献为 $\mathcal O(n)$ 计算，考虑优化。

化式子：

$$
\begin{array}{rll}
&&\displaystyle\sum\limits_{i=0}^t\binom{H}{i}\binom{W}{t-i}(i+1)(t-i+1)\\
&=&\displaystyle(t+1)\left(\sum\limits_{i=0}^t\binom{H}{i}\binom{W}{t-i}\right)+i(t-i)\left(\sum\limits_{i=0}^t\binom{H}{i}\binom{W}{t-i}\right)\\
\end{array}
$$

前半部分直接使用范德蒙德卷积，后半部分拆一下组合数：

$$
\begin{array}{rll}
&=&\displaystyle(t+1)\binom{H+W}{t}+\sum\limits_{i=0}^t\dfrac{H!W!}{(i-1)!(H-i)!(t-i-1)!(W-t+1)!}\\
&=&\displaystyle(t+1)\binom{H+W}{t}+\sum\limits_{i=0}^t\dfrac{HW(H-1)!(W-1)!}{(i-1)!(H-i)!(t-i-1)!(W-t+1)!}\\
&=&\displaystyle(t+1)\binom{H+W}{t}+HW\sum\limits_{i=0}^t\binom{H-1}{i-1}\binom{W-1}{t-i-1}
\end{array}
$$

同样使用范德蒙德卷积可以得到：

$$
\begin{array}{rll}
&=&\displaystyle(t+1)\binom{H+W}{t}+HW\binom{H+W-2}{t-2}
\end{array}
$$

显然可以 $\mathcal O(n)-\mathcal O(1)$ 计算。

时间复杂度 $\mathcal O(n)$。

```cpp
int N, M, K;
mint fac[_N], ifac[_N];
void init(int n) {
    fac[0] = 1; For(i, 1, n) fac[i] = fac[i-1] * i;
    ifac[n] = 1 / fac[n]; Rof(i, n, 1) ifac[i-1] = ifac[i] * i;
}
mint binom(int x, int y) {
    if (x < y || y < 0) return 0;
    return fac[x] * ifac[y] * ifac[x-y];
}
void _() {
    cin >> N >> M >> K; init(N + M);
    mint ans = 0;
    For(k, 1, K) {
        mint tmp = fac[k] * fac[K - k] * binom(N + M - k, K - k);
        tmp *= (k + 1) * binom(N + M, k) + binom(N + M - 2, k - 2) * N * M;
        ans += tmp;
    }
    cout << ans << '\n';
}
```

---

