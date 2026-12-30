# AT_abc468_e [ABC468E] Sum of Average

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 前缀和, 逆元
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc468_e

## 题目描述

给定一个正整数 $N$ 和一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$。

定义 $f(l,r)$ 为 $A_l,A_{l+1},\ldots,A_r$ 的算术平均值。

求
$$
\sum_{1\le l\le r\le N} f(l,r)
$$
对 $998244353$ 取模后的值。

关于模 $998244353$ 意义下的有理数定义：

在该问题的约束下，可以证明所求的有理数总可以表示为最简分数 $\frac{P}{Q}$，且满足 $Q \not\equiv 0 \pmod{998244353}$。因此，存在唯一的整数 $R$，使得
$$
R \times Q \equiv P \pmod{998244353},\quad 0 \le R < 998244353
$$
请输出这个 $R$。

## 输入格式

输入按以下格式从标准输入给出：

> $N$  
> $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2
2 3
```

### 样例输出 #1

```text
499122184
```

### 样例输入 #2

```text
6
1 2 3 4 5 6
```

### 样例输出 #2

```text
499122250
```

### 样例输入 #3

```text
9
3 1 4 1 5 9 2 6 5
```

### 样例输出 #3

```text
855638200
```

## 提示

### 样例解释 1
$$
f(1,1)=2,\quad f(1,2)=\frac{2+3}{2}=\frac{5}{2},\quad f(2,2)=3
$$
因此，
$$
\sum_{1\le l\le r\le N} f(l,r)=2+\frac{5}{2}+3=\frac{15}{2}
$$
而 $\frac{15}{2}$ 在模 $998244353$ 意义下等于 $499122184$，所以输出 $499122184$。

### 约束条件

- $1 \le N \le 5\times 10^5$
- $0 \le A_i < 998244353$
- 输入的所有值均为整数

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：Sunrise_up（UID 1368983）
- 发布时间：2026-07-28 08:54
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/gpn0hrif

求点赞 qwq！

## 思路

首先推一下式子。

$$
\sum_{1\le l\le r\le n} f(l,r)=\sum_{l=1}^n\sum_{r=l}^n\frac{\sum_{i=l}^r a_i}{r-l+1}=\sum_{l=1}^n\sum_{r=l}^n\sum_{i=l}^r\frac{ a_i}{r-l+1}
$$

好了那么每个 $a_i$ 是独立的，我们的目标是 $O(n)$，所以考虑先枚举 $a_i$。

所以：

$$
\sum_{l=1}^n\sum_{r=l}^n\sum_{i=l}^r\frac{ a_i}{r-l+1}=\sum_{i=1}^n a_i{\Large(}\sum_{l=1}^i\sum_{r=i}^n\frac{1}{r-l+1}{\Large)}
$$

那么感觉
$$
\sum_{l=1}^i\sum_{r=i}^n\frac{1}{r-l+1}
$$

是可以预处理的。

于是定义 $\displaystyle f_i=\sum_{l=1}^i\sum_{r=i}^n\frac{1}{r-l+1}$。

考虑像 dp 那样转移。

考虑由 $f_{i}$ 推出 $f_{i+1}$。

有：

$$
f_{i+1}=f_i-\sum_{j=1}^{i}\frac{1}{i-j+1}+\sum_{j=i+1}^{n}\frac{1}{n-j+1}
$$

显然 $\displaystyle\sum_{j=1}^{i}\frac{1}{i-j+1}$ 和 $\displaystyle\sum_{j=i+1}^{n}\frac{1}{n-j+1}$ 可以预处理。

定义 $\displaystyle s_i=\sum_{j=1}^{i}\frac{1}{i-j+1}$，那么有：

$$
f_{i+1}=f_i-s_i+s_{n-i}
$$

然后：

$$
\sum_{1\le l\le r\le n} f(l,r)=\sum_{i=1}^n a_i{\Large(}\sum_{l=1}^i\sum_{r=i}^n\frac{1}{r-l+1}{\Large)}=\sum_{i=1}^n a_if_i
$$

要用逆元。

## 代码

时间复杂度 $O(n)$。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+10,mod=998244353;
int n,p,a[N],inv[N],s[N],dp[N],ans;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n,inv[1]=1;
	for(int i=1;i<=n;i++)cin>>a[i]; 
	for(int i=2;i<=n;i++)inv[i]=(mod-mod/i)*inv[mod%i]%mod;
	for(int i=1;i<=n;i++)s[i]=(s[i-1]+inv[i])%mod;
	for(int i=0;i<n;i++)dp[i+1]=((dp[i]-s[i]+s[n-i])%mod+mod)%mod;
	for(int i=1;i<=n;i++)ans=(ans+dp[i]*a[i]%mod)%mod;
	cout<<ans;
}
```

---

### 题解 2：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：_j_o_k_e_r_（UID 1046145）
- 发布时间：2026-07-28 07:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2t734fjy

题意：给出一个长度为 $n$ 的序列 $a$，求这个序列所有连续子序列的算术平均值之和。

我们发现如果枚举左端点很难处理，因为平均数要除以区间长度，而如果固定左端点的话区间长度不是定值，我们很难维护。

因此我们想到枚举区间长度 $L$，这样我们只需要针对每个 $L$ 算所有连续子序列的和 $s$，然后再除以 $L$ 就行了。

我们考虑怎么算长度为 $L$ 的所有连续子序列的和，我们发现如果钦定了区间长度，那么这些连续子序列构成了滑动窗口。

怎么对滑动窗口进行计算呢？我们举例分析，当 $n=10$ 时。

当 $L=1$ 时，$s=\displaystyle\sum_{i=1}^{10} a_i$。

当 $L=2$ 时，$s=a_1+2\displaystyle\sum_{i=2}^{9}a_i+a_{10}$。

当 $L=3$ 时，$s=a_1+2a_2+3\displaystyle\sum_{i=3}^{8}a_i+2a_{9}+a_{10}$。

当 $L=4$ 时，$s=a_1+2a_2+3a_3+4\displaystyle\sum_{i=4}^{7}a_i+3a_{8}+2a_{9}+a_{10}$

……

我们发现它构成了一个金字塔形，我们需要预处理 $s_i=\displaystyle\sum_{j=1}^{i}j\times a_j,g_i=\displaystyle\sum_{j=i}^{n}(n-j+1)\times a_j$ 用来计算“金字塔”部分，再预处理一个前缀和数组计算区间和。

实现代码的时候注意边界问题，要对 $L$ 和 $n-L$ 的大小关系进行讨论

```cpp
#include<algorithm>
#include<iostream>
#include<cstring>
#include<string>
#include<vector>
#include<queue>
#include<cmath>
#include<map>
#define intt long long
#define intu unsigned long long
#define dle double
#define dlel long double
using namespace std;
const int Imax=0x7fffffff;
const long long LLmax=0x7fffffffffffffff;
namespace joker
{
#define gc getchar
template<typename T=long long>
T qread(){T r=0,b=0;char c=gc();while(c<'0'||c>'9')b|=(c=='-'),c=gc();while('0'<=c&&c<='9')r=r*10+(c^48),c=gc();return b?-r:r;}
template<typename T>void __print(T x){if(x)__print(x/10),putchar(x%10+'0');}
template<typename T>void print(T x,char _end=0){if(x<0)putchar('-'),x=-x;if(x)__print(x);else putchar('0');if(_end)putchar(_end);}
template<typename T=long long>T qpow(T a,long long b,long long P=1e9+7){T r=1;while(b){if(b&1)r=(1ll*r*a)%P;a=(1ll*a*a)%P;b>>=1;}return r;}
template<typename T>inline int popcount(T x){if(!x)return 0;int r=1;while(x-=x&-x)++r;return r;}
template<typename T,int N=100005>class BIT
{T a[N];public:void modify(int x,int n,T k){for(;x<=n;x+=x&-x)a[x]+=k;}T query(int x,T s=0){for(;x;x-=x&-x)s+=a[x];return s;}};
}
using namespace joker;
const int N=5e5+5;const int Mod=998244353;
int n;
int a[N];
int inv(int x){return qpow(x,Mod-2,Mod);}
int sum[N],suf[N],s[N];
int res;
int main()
{
	n=qread();
	for(int i=1;i<=n;i++) a[i]=qread(),s[i]=(s[i-1]+a[i])%Mod;
	for(int i=1;i<=n;i++) sum[i]=(sum[i-1]+1ll*i*a[i]%Mod)%Mod;
	for(int i=n;i>=1;i--) suf[i]=(suf[i+1]+1ll*(n-i+1)*a[i]%Mod)%Mod;
	for(int L=1;L<=n;L++)
	{
		int ans=0;
		if(n-L>=L)
		{
			ans=(ans+sum[L])%Mod;
			ans=(ans+1ll*L*(s[n-L]-s[L])%Mod)%Mod;
			ans=(ans+suf[n-L+1])%Mod;
		}
		else
		{
			ans=(ans+sum[n-L])%Mod;
			ans=(ans+1ll*(n-L+1)*(s[L]-s[n-L])%Mod)%Mod;
			ans=(ans+suf[L+1])%Mod;
		}
		res=(res+1ll*ans*inv(L))%Mod;
	}
	print(res);
	return 0;
}
```

---

### 题解 3：ABC468E

- 作者：lijinmo（UID 1369278）
- 发布时间：2026-07-26 07:23
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/z2zog5bv

请先学习[逆元](https://oi-wiki.org/math/number-theory/inverse/)。

## 题意

给定长度为 $N$ 的数组 $A_1,A_2,\ldots,A_N$，求：

$$
\sum_{l=1}^{N}\sum_{r=l}^{N} \frac{A_l+A_{l+1}+\ldots+A_r}{r-l+1} \bmod 998244353
$$

即求原序列所有子区间的平均数之和，对 $998244353$ 取模。

## 解析

不难想到可以枚举区间长度 $len$，那么我们此时需求长度为 $len$ 的所有区间的和。

可以使用扩展的思想。最开始，所有长度为 $1$ 的区间的和就是 $A_1+A_2+\ldots+A_N$。接下来，我们先把最后一个区间从当前的和里减掉，然后再把每个区间都向右扩展一个位置，就可以从长度为 $len$ 的所有区间的和推出长度为 $len+1$ 的所有区间的和。

不难发现，要减的位置最开始是空集，每次向左扩展一个，即 $A_{n-len+1}$。而要加的位置开始时包含所有 $A_i$，每次少包含最左边的，即 $A_{len}$。

把这个思想实现，就是这样：设长度为 $len$ 的所有区间的和为 $res_{len}$，使用如下方法递推：

$$
res_{len+1} = \begin{cases}
 A_1+A_2+\ldots+A_N & len=0 \\
 res_{len}-(A_{n-len+1} + A_{n-len+2} + \ldots + A_{N})+(A_{len+1}+A_{len+2}+\ldots+A_{N}) & len \ge 1
\end{cases}
$$

每次计算贡献就是 $ans \gets ans+res_{len} \times len^{-1}$，别忘了取模。（$len^{-1}$ 即为 $len$ 在模 $998244353$ 意义下的逆元。）

我写的是每次快速幂求逆元，时间复杂度 $\mathcal{O}(n \log n)$，如果使用线性递推可以做到 $\mathcal{O}(n)$。

注意要模负数，~~我才不会告诉你我因为这个吃了一发罚时~~。

[AC 记录](https://atcoder.jp/contests/abc468/submissions/77845286)

:::success[参考代码]
```cpp
#include<iostream>
#define int long long
using namespace std;
const int N=5e5+5;
const int mod=998244353;
int n;
int a[N];
int sum;
int ans;
int res;
inline int pow(int a,int b)
{
	int sum=1;
	while(b)
	{
		if(b&1) sum=sum*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return sum;
}
signed main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		sum+=a[i];
	}
	res=sum;
	int s1=sum,s2=0;
	for(int len=1;len<=n;len++)
	{
		int nn=res*pow(len,mod-2)%mod;
		ans=(ans+nn)%mod;
		s2+=a[n-len+1];
		s2%=mod;
		res-=s2;
		res%=mod;
		res=(res+mod)%mod;
		s1-=a[len];
		s1=(s1%mod+mod)%mod;
		res+=s1;
		res%=mod;
	}
	cout<<ans;
	
	return 0;
}
```
:::

---

### 题解 4：AT_abc468_e Sum of Average 题解

- 作者：AcuteYellowCat（UID 1111235）
- 发布时间：2026-07-27 15:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pngmdmp4

#### 前言
我总感觉我好像在哪里做过[这题](https://www.luogu.com.cn/problem/AT_abc468_e)，但我忘了。
## 题意重述
给定一个长度为 $n$ 的正整数数列 $\{a_n\}$，求其所有连续子串的平均数之和，即求：
$$
\sum_{1 \leq l \leq r \leq n} \frac{1}{r-l+1} \sum_{i=l}^r a_i
$$
## 分析
$1 \leq l \leq r \leq n$ 这个条件不好用，不仅无法确定顺序，还难以求最终的和。注意到，$r-l+1$ 也就是子列长度，不妨**转换求和顺序**，将长度相同的子串一起处理。同时，原式最后一个求和 $\sum_{i=l}^r a_i$ 这种形式也提醒我们，该用前缀和了。  

设：

$$
s_i=\sum_{j=1}^i a_j
$$

原式有等价形式：

$$
\begin{aligned}
{}&\sum_{1 \leq l \leq r \leq n} \frac{1}{r-l+1} \sum_{i=l}^r a_i&\\
=&\sum_{l=1}^n \sum_{r=l}^{n} \frac{1}{r-l+1} \sum_{i=l}^{r}a_i&\\
=&\sum_{l=1}^n \sum_{d=1}^{n-l+1} \frac{1}{d} \sum_{i=l}^{l+d-1}a_i&\\
=&\sum_{d=1}^n \frac{1}{d} \sum_{l=1}^{n-d+1} \sum_{i=l}^{l+d-1}a_i&\\
\end{aligned}
$$

其中，$d=r-l+1$ 为串长，$l$ 枚举串的左端点。  

用前缀和进行处理，得：

$$
\begin{aligned}
{}&\sum_{d=1}^n \frac{1}{d} \sum_{l=1}^{n-d+1}(s_{l+d-1}-s_{l-1})&\\

=&\sum_{d=1}^n \frac{1}{d}(\sum_{l=1}^{n-d+1}s_{l+d-1}-\sum_{l=1}^{n-d+1}s_{l-1})
\end{aligned}
$$

~~不得不吐槽这个 $l$ 跟 $1$ 长的太像了。~~  

再一次出现了相同的形式 $\sum_{l=1}^{n-d+1}s_{l-1}$，所以对前缀和也进行前缀和。  

记：
$$
ss_i=\sum_{j=1}^i s_j
$$
则上式化为：

$$
\begin{aligned}

{}&\sum_{d=1}^n \frac{1}{d}((ss_n-ss_{d-1})-ss_{n-d})&\\

=&\sum_{d=1}^n d_{\bmod p}^{-1}(ss_n-ss_{d-1}-ss_{n-d})\bmod p&
\end{aligned}
$$

其中，$p=998244353$。  

最后的这个式子枚举 $d$ 即可得出最终的答案。

在 $d$ 的逆元用线性递推求的前提下，算法总时间复杂度 $O(n)$，空间复杂度 $O(n)$，可以通过本题。
::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+5,mod=998244353;
long long n,a[N],inv[N],sum,ans;
int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		a[i]=(a[i]+a[i-1])%mod;
	}
	for(int i=1;i<=n;i++)
		 a[i]=(a[i]+a[i-1])%mod;
	//求二重前缀和 
	inv[0]=inv[1]=1;
	for(int i=2;i<=n;i++)
		inv[i]=(mod-mod/i)*inv[mod%i]%mod;
	//线性递推求逆元 
	for(int i=1;i<=n;i++){
		sum=a[n]-a[n-i]-a[i-1];
		sum=(sum%mod+mod)%mod;
    //此处注意负数
		ans=(ans+sum*inv[i]%mod)%mod;
	}
	cout<<ans;
	return 0;
}
```
::::
[AC 记录](https://atcoder.jp/contests/abc468/submissions/77897570)。

---

### 题解 5：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-07-28 08:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ovz71crm

枚举长度，有：

$$
\sum_{len = 1} ^ n \frac 1 {len} \sum_{l = 1} ^ {n - len + 1} \sum_{i = l} ^ {l + len - 1} a_i
$$

显然不能直接算，设 $sa_i$ 表示 $\sum_{k = 1} ^ i a_k$，那么有：

$$
\sum_{len = 1} ^ n \frac 1 {len} \sum_{l = 1} ^ {n - len + 1} sa_{l + len - 1} - sa_{l - 1}
$$

记 $ssa_i$ 为 $\sum_{k = 1} ^ i sa_k$，得：

$$
\sum_{len = 1} ^ n \frac 1 {len} \times (saa_n - saa_{len - 1} - saa_{n - len})
$$

直接算即可。

[code](https://atcoder.jp/contests/abc468/submissions/77834668)

---

### 题解 6：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：asd890123（UID 1074084）
- 发布时间：2026-07-28 08:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kc8lz0ts

首先对原数组求一个前缀和 $sum$ 数组，然后所求表达式就可以变形为：

$\sum_{len = 1}^{n} \sum_{l = 1}^{n - len + 1} \frac{sum_{l + len - 1} - sum_{l - 1}}{len}$。

然后对前缀和 $sum$ 数组再求一个前缀和 $s\_sum$ 数组，那所求表达式就可以进一步变形为：

$\sum_{len = 1}^{n} \frac{s\_sum_n - s\_sum_{len - 1} - s\_sum_{n - len}}{len}$。

然后就可以直接根据这个式子求和了，时间复杂度 $O(n\log n)$，其中的 $\log$ 来源于快速幂求逆元。

代码：
```cpp
#include"bits/stdc++.h"
typedef long long ll;
const int N = 5e5 + 5,mod = 998244353;
int qpow(int a,int b){
    int res = 1;
    for (;b;b >>= 1){
        if (b & 1) res = (ll)res * a % mod;
        a = (ll)a * a % mod;
    }
    return res;
} 
int a[N],sum[N],s_sum[N];
int main(){
    std::cin.tie(0)->sync_with_stdio(0);
    int n;std::cin >> n;
    for (int i = 1;i <= n;i++){
        std::cin >> a[i];
        sum[i] = (sum[i - 1] + a[i]) % mod;
        s_sum[i] = (s_sum[i - 1] + sum[i]) % mod;
    }
    int ans = 0;
    for (int len = 1;len <= n;len++) ans = (ans + (0ll + s_sum[n] - s_sum[len - 1] - s_sum[n - len]) % mod * qpow(len,mod - 2) % mod) % mod;
    std::cout << (ans + mod) % mod << '\n';
    return 0;
}
```

---

### 题解 7：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：Holmes_（UID 1400900）
- 发布时间：2026-07-28 07:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jr5tdboi

# 题意

对于每一对 $i, j$，满足 $1 \le i \le j \le n$，求 $a_i$ 到 $a_j$ 的算术平均数（即 $\frac{\sum_{k=i}^{j} a_k}{j-i+1}$）的和，并对 $998244353$ 取模。

# 解法

暴力的公式很简单：

$$
\sum_{1\le i\le j\le n}\frac{\sum_{k=i}^{j} a_k}{j-i+1}
$$

我们引入前缀和 $s_i$，就可以省去内层循环，时间复杂度不就从 $O(n^3)$ 优化到了 $O(n^2)$。~~显然还是过不了~~

$$
\sum_{1\le i\le j\le n}\frac{s_j-s_{i-1}}{j-i+1}
$$

我们发现分母在很多情况下是不变的，所以我们可以固定分母（即区间长度），去累加分子。

对于长度为 $l$ 的贡献为：

$$
\frac{\sum_{i=l}^{n}(s_i-s_{i-l})}{l}
$$

将其变形为：

$$
\frac{\sum_{i=l}^{n}s_i-\sum_{i=0}^{n-l}s_{i}}{l}
$$

这时如果对 $s_i$ 再做一次前缀和，不就可以再省一维吗？

让 $sum_i$ 表示 $s_i$ 的前缀和，对于长度为 $l$ 的贡献就为：

$$
\frac{sum_n-sum_{l-1}-sum_{n-l}}{l}
$$

这样枚举 $l$ 直接 $O(n)$ 即可解决。

### 模 $998244353$ 下有理数的定义

在本题的约束条件下，可以证明待求的有理数始终是一个既约分数 $\frac{P}{Q}$，且满足 $Q \not\equiv 0 \pmod{998244353}$。因此存在唯一的整数 $R$，使得 $R \times Q \equiv P \pmod{998244353}$，且 $0 \le R < 998244353$。请输出这个整数 $R$。

根据费马小定理，$Q$ 的逆元是 $Q^{md-2}$。

所以最终公式为：

$$
\sum_{l=1}^{n} (sum_n-sum_{l-1}-sum_{n-l})\times l^{md-2} \pmod{md}
$$

其中 $md=998244353$。

# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 500005;
const int md = 998244353;
int n;
ll s[N], sum[N], fz, fm = 1, ans;

ll fp(ll base, int eps){//快速幂，根据费马小定理求逆元
	ll res = 1;
	while(eps){
		if(eps & 1) res = res * base % md;
		base = base * base % md;
		eps >>= 1;
	}
	return res;
}

int main(){
	scanf("%d" ,&n);
	for(int i = 1, tmp;i <= n;i++){
		scanf("%d" ,&tmp);
		s[i] = (s[i - 1] + tmp) % md;//前缀和 
		sum[i] = (sum[i - 1] + s[i]) % md;//前缀和的前缀和QwQ 
	}
	for(int l = 1;l <= n;l++){
		ll res = ((sum[n] + md - sum[l - 1]) % md + md - sum[n - l]) % md;
		ans = (ans + res * fp(l, md - 2) % md) % md;
    //公式
	}
	printf("%lld" ,ans);
	return 0;
}
```

---

### 题解 8：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：pyz51（UID 1188369）
- 发布时间：2026-07-28 11:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rjk0jm60

[题目传送门](https://www.luogu.com.cn/problem/AT_abc468_e)

[ATcoder](https://atcoder.jp/contests/abc468/tasks/abc468_e)

[AC 记录](https://atcoder.jp/contests/abc468/submissions/77842941)

# 题意简述

求序列每个区间平均数的和。

# 题解

发现平均数式子的分母很难处理，考虑固定分母，所以枚举长度。

现在的问题是怎么统计同一长度的区间和的总和。画出每个区间的贡献（如下图），可以发现区间的贡献可以视作阶梯状的。

![](https://cdn.luogu.com.cn/upload/image_hosting/oyvpx53l.png)

进一步分析，发现贡献可以转化为大矩形减去两侧的三角形。

![](https://cdn.luogu.com.cn/upload/image_hosting/scnra6h5.png)

大矩形的贡献是序列数的总和乘上区间个数。两个三角形的构成是相似的，令前缀和为 $sum_i$，则左侧三角形的贡献为 $\sum\limits_{i=1}^{n-len-1} sum_i$。即 $sum$ 的前缀和，可以做到 $O(n)$ 预处理，右侧三角形就是后缀和的后缀和，我们就能做到 $O(1)$ 的计算区间长度固定的区间的贡献。

总时间复杂度 $O(n)$。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) (x&-x)
inline ll read(){
    ll x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
#define int ll
int n,a[N],pre[N],suf[N],inv[N],fac[N],ifac[N],sum,ans;
const int mod=998244353;
int qpow(int a,int b){
    int res=1;
    while(b){
        if(b&1) res=res*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
signed main(){
    CLOSE
    cin>>n;
    fac[0]=1;
    for(int i=1;i<=n;i++) fac[i]=fac[i-1]*i%mod;
    ifac[n]=qpow(fac[n],mod-2);
    for(int i=n-1;i>=0;i--) ifac[i]=ifac[i+1]*(i+1)%mod;
    for(int i=1;i<=n;i++) inv[i]=ifac[i]*fac[i-1]%mod;
    for(int i=1;i<=n;i++) cin>>a[i],pre[i]=(pre[i-1]+a[i])%mod,sum=(sum+a[i])%mod;
    for(int i=1;i<=n;i++) pre[i]=(pre[i-1]+pre[i])%mod;
    for(int i=n;i>=1;i--) suf[i]=(suf[i+1]+a[i])%mod;
    for(int i=n;i>=1;i--) suf[i]=(suf[i+1]+suf[i])%mod;
    //预处理前缀和的前缀和和后缀和的后缀和
    for(int len=1;len<=n;len++){//枚举区间长度
        int num=n-len;
        int x=sum*(num+1)%mod-pre[num]-suf[n-num+1];
        x%=mod;
        x=(x+mod)%mod;
        // cout<<x<<" "<<pre[num]<<' '<<suf[num]<<' '<<num<<endl;
        ans=(ans+x*inv[len]%mod)%mod;//别忘了除以区间长度
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 9：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：AC_love（UID 186472）
- 发布时间：2026-07-28 09:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1pynihar

考虑每个数对于平均数的贡献。

首先注意到：第 $i$ 个数和第 $n - i + 1$ 个数的贡献是等价的，我们可以同时处理。

对于第 $1$ 个数（或第 $n$ 个数），它被长度为 $1$ 的序列包含 $1$ 次，被长度为 $2$ 的序列包含 $1$ 次，被长度为 $3$ 的序列包含 $1$ 次……它们对平均数的贡献是：

$$(\dfrac{1}{1} + \dfrac{1}{2} + \dfrac{1}{3} + \cdots + \dfrac{1}{n}) \times (a_1 + a_n)$$

同理对于第 $2$ 个数（或第 $n - 1$ 个数），它被长度为 $1$ 的序列包含 $1$ 次，被长度为 $2$ 的序列包含 $2$ 次，被长度为 $3$ 的序列包含 $2$ 次……被长度为 $n - 1$ 的序列包含 $2$ 次，被长度为 $n$ 的序列包含 $1$ 次，它们对平均数的贡献是：

$$(\dfrac{1}{1} + \dfrac{2}{2} + \dfrac{2}{3} + \cdots + \dfrac{2}{n - 1} + \dfrac{1}{n}) \times (a_2 + a_{n - 1})$$

对于第 $3$ 个数和第 $n - 2$ 个数，它们对平均数的贡献是：

$$(\dfrac{1}{1} + \dfrac{2}{2} + \dfrac{3}{3} + \dfrac{3}{4} + \cdots + \dfrac{3}{n - 2} + \dfrac{2}{n - 1} + \dfrac{1}{n}) \times (a_3 + a_{n - 2})$$

先预处理逆元。对于每个数而言，暴力计算它们的贡献，总复杂度是 $O(n^2)$ 的，显然过不了。

不过注意到：这个贡献的分数部分可以分成不变的和变化的两部分。每次 $i+1$ 之后，本质上都是把变化的部分两侧的两项扔到不变的部分，然后再给变化的部分乘上 $\dfrac{i + 1}{i}$。所以我们可以维护这个贡献的分数部分，统计贡献的时候乘上 $a_i + a_{n - i + 1}$ 即可。

注意 $n$ 是奇数的情况，特判一下 $a_{\frac{n +1}{2}}$ 这一项的贡献即可。

---

### 题解 10：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：Death_Cai（UID 917375）
- 发布时间：2026-07-28 09:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fmuymcce

# E - Sum of Average

## 题目大意

数学题就不过多阐述了

## 思路

题目要求算算数平均值，我们可以首先得到式子：

$$
\sum_{1\le l\le r\le n} \frac{\sum_{k=l}^r a_k}{r-l+1}
$$

首先考虑暴力枚举区间肯定是不可行的，我们可以考虑算出每个 $A_i$ 产生的贡献，于是可以变成这样：

$$
\sum_{k=1}^n a_k \cdot \left(\sum_{\substack{1\le l\le k\le r\le n}} \frac{1}{r-l+1}\right)
$$

然后我们考虑化简右边的式子：

令：

$$
w_k=\sum_{\substack{1\le l\le k\le r\le n}}\frac{1}{r-l+1}
$$

则：

$$
w_k=\sum_{l=1}^k\sum_{r=k}^n\frac{1}{r-l+1}
$$

对于每一个 $k$ 我们易得包含他的区间是 $[l,k]\sim [l,n]$ 所以我们只要给他求一个前缀和 $S$ 即可，注意要求逆元，最后 $w_k$ 就变成：

$$
w_k = \sum_{l=1}^k \big(S_{n-l+1}-S_{k-l}\big)
$$

最后我们把式子化开变成

$$
w_k=\sum_{l=1}^k S_{n-l+1}-\sum_{l=1}^k S_{k-l}
$$

给 $S$ 数组求个前缀和就行了，时间复杂度最后是 $\text{O}(n)$。

::::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define PII pair<int,int>
const int N=5e5+5;
const int mod=998244353;

int n;
int a[N];
int inv[N];
void init(){
	inv[1]=1;
	for(int i=2;i<=n;i++)
		inv[i]=mod-(mod/i)*inv[mod%i]%mod; //逆元
}
int sum[N],sum1[N];
int ans;
signed main(){
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n;
	init();
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++)sum[i]=(sum[i-1]+inv[i])%mod;
	for(int i=1;i<=n;i++)sum1[i]=(sum1[i-1]+sum[i])%mod;
	for(int i=1;i<=n;i++){
		int x1=(sum1[n]-sum1[n-i]+mod)%mod;//前缀和后的求值n-i+1~n
		int x2=sum1[i-1];//前缀和后的求值：要减去的1~i-1
		ans=(ans+a[i]*(x1-x2+mod)%mod)%mod;
	}
	cout<<ans;
	return 0;
}
```
::::

感谢阅读。

---

### 题解 11：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：Firestar666（UID 1621794）
- 发布时间：2026-07-28 08:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j8p3thzg

## 题解

注意到子数组长度在$[1,n]$,所以考虑到枚举子数组长度
$$
\sum_{1\le l\le r\le N}f(l,r)
=\sum_{1\le l\le r\le N}\frac{1}{r-l+1}\sum_{i=l}^{r}A_i
=\sum_{t=1}^{N}\frac{1}{t}\sum_{\substack{1\le l\le r\le N\\r-l+1=t}}\sum_{i=l}^{r}A_i
$$

固定长度 $t$，内层和为

$$
\sum_{l=1}^{N-t+1}\sum_{i=l}^{l+t-1}A_i
=\sum_{i=1}^{N}A_i\cdot\#\{l\mid\max(1,i-t+1)\le l\le\min(i,N-t+1)\}
$$

令前缀和 $S_k=\sum_{i=1}^{k}A_i$（$S_0=0$），则

$$
\sum_{l=1}^{N-t+1}\sum_{i=l}^{l+t-1}A_i
=\sum_{l=1}^{N-t+1}(S_{l+t-1}-S_{l-1})
=\sum_{k=t}^{N}S_k-\sum_{k=0}^{N-t}S_k
=\Bigl(\sum_{k=1}^{N}S_k-\sum_{k=1}^{t-1}S_k\Bigr)-\sum_{k=1}^{N-t}S_k
$$

（这里 $S_0=0$）。再令二次前缀和 $SS_k=\sum_{i=1}^{k}S_i$（$SS_0=0$），上式化为

$$
SS_N-SS_{t-1}-SS_{N-t}
$$

因此答案为

$$
\sum_{t=1}^{N}\frac{SS_N-SS_{t-1}-SS_{N-t}}{t}\pmod{998244353}
$$

其中除法用模逆元实现。

# 参考代码
```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long
const int MOD = 998244353;
const int N = 500000;
ll a[N + 1];
ll inv[N + 2];
ll s[N + 1];
ll ss[N + 1];
ll qp(ll a, ll b) {
    ll base = a, res = 1;
    while (b) {
        if (b & 1) res = res * base % MOD;
        base = base * base % MOD;
        b >>= 1;
    }
    return res;
}

// 费马小定理预处理逆元
void pre() {
    for (int i = 1; i <= N; i++) {
        inv[i] = qp(i, MOD - 2);
    }
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    pre();
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        s[i] = (s[i - 1] + a[i]) % MOD;
        ss[i] = (ss[i - 1] + s[i]) % MOD;
    }
    ll res = 0;
    for (int t = 1; t <= n; t++) {
        ll fi = ss[n] - ss[t - 1];
        fi = ((fi % MOD) + MOD) % MOD;
        ll se = ss[n - t];
        ll up = fi - se;
        up = ((up % MOD) + MOD) % MOD;
        res = (res + up * inv[t] % MOD) % MOD;
    }
    cout << res;
    return 0;
}
```

---

### 题解 12：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：ACQaQ（UID 1489427）
- 发布时间：2026-07-28 08:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h95skssb

注意到按长度分类，原式如下：

$$
\sum_{1\le l\le r\le N}f(l,r) = \sum_{len=1}^{N} \frac{\sum_{i=len}^{N} \sum_{j=i-len+1}^{i} a_j}{len}
$$

令 $s_i = \sum_{j=1}^{i} a_i$，$S_i = \sum_{j=1}^{i} s_i$，则原式：

$$
\begin{aligned}
\sum_{1\le l\le r\le N}f(l,r) &= \sum_{len=1}^{N} \frac{\sum_{i=len}^{N} s_i-s_{i-len}}{len} \\
&=\sum_{len=1}^{N} \frac{S_n-S_{len-1}-S_{n-len}}{len} \\
&=\sum_{len=1}^{N} ( S_n-S_{len-1}-S_{n-len}) \cdot len^{-1} \bmod 998244353
\end{aligned}
$$

其中 $len^{-1}$ 表示 $len$ 在模 $998244353$ 下的逆元。

二阶前缀和加上费马小定理求逆元做完了。

时间复杂度 $O(n \log n)$。

[Submission](https://atcoder.jp/contests/abc468/submissions/77851344)

---

### 题解 13：AT_abc468_e题解

- 作者：wujiawei36（UID 945494）
- 发布时间：2026-07-26 08:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sd2qea83

[题目传送门](https://www.luogu.com.cn/problem/AT_abc468_e)

#### 题意简述

对于数列 $A$ 的每个子区间，将其平均数求和，对 $998244353$ 取模。

#### 思路

暴力复杂度 $O(n^2)$，显然不可接受。

考虑把每个数拆开计算对答案的贡献，手算一下系数寻找的规律：

|n|系数|
|:--:|:--:|
|2|$1+\frac{1}{2}$、$1+\frac{1}{2}$|
|3|$1+\frac{1}{2}+\frac{1}{3}$、$1+\frac{2}{2}+\frac{1}{3}$、$1+\frac{1}{2}+\frac{1}{3}$|
|4|$1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}$、$1+\frac{2}{2}+\frac{2}{3}+\frac{1}{4}$、$1+\frac{2}{2}+\frac{2}{3}+\frac{1}{4}$、$1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}$|
|5|$1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}+\frac{1}{5}$、$1+\frac{2}{2}+\frac{2}{3}+\frac{2}{4}+\frac{1}{5}$、$1+\frac{2}{2}+\frac{3}{3}+\frac{2}{4}+\frac{1}{5}$、$1+\frac{2}{2}+\frac{2}{3}+\frac{2}{4}+\frac{1}{5}$、$1+\frac{1}{2}+\frac{1}{3}+\frac{1}{4}+\frac{1}{5}$|

设 $i$ 的系数为 $a_i$，可以发现两个规律：

1. 系数是前后对称的（即 $\forall i\in [1,n],a_i=a_{n-i+1}$）。
2. 每项的系数可以拆分为三段：$1+\frac{2}{2}+\frac{3}{3}+\cdots+\frac{i}{i}$、$\frac{i}{i+1}+\frac{i}{i+2}+\cdots+\frac{i}{n-i}$、$\frac{i}{n-i+1}+\frac{i-1}{n-i+2}+\cdots+\frac{1}{n}$。

由此得出思路：

1. 只计算 $i\in[1,\lfloor\frac{n+1}{2}\rfloor]$ 的系数，将 $a_i$ 和 $a_{n-i+1}$ 合并当做数值，特判 $i$ 与 $n-i+1$ 相等的情况。
2. 系数分为上面所说的三段计算，第一段等于 $i$，预处理 $1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{i}$ 和 $\frac{1}{n}+\frac{2}{n-1}+\frac{3}{n-2}+\cdots+\frac{i}{n-i+1}$ 计算第二段和第三段。

时间复杂度 $O(n\log n)$，空间复杂度 $O(n)$。

#### Code

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
#define allof(o) (o).begin(),(o).end()
#define lowbit(x) ((x)&(-(x)))
using namespace std;

const int mod=998244353;

int Pow(int a,int b)
{
	int res=1;
	while(b)
	{
		if(b&1)res=1LL*res*a%mod;
		a=1LL*a*a%mod;
		b>>=1;
	}
	return res;
}

int inv[500005];
int s[500005]; // 1/1+1/2+...+1/i
int ss[500005]; // 1/n+2/(n-1)+...+i/(n-i+1)
int a[500005];
int n;

signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	for(int i=1;i<=n;i++)
	{
		inv[i]=Pow(i,mod-2);
		s[i]=(s[i-1]+inv[i])%mod;
	}
	for(int i=1;i*2<=n+1;i++)
		ss[i]=(ss[i-1]+1LL*i*inv[n-i+1]%mod)%mod;
	int ans=0;
	for(int i=1;i*2<=n+1;i++)
	{
		int val;
		if(i==n-i+1)val=a[i];
		else val=(a[i]+a[n-i+1])%mod;
		int t=0;
		t+=i;t%=mod;
		t+=1LL*i*(s[n-i]-s[i])%mod;t%=mod;
		t+=ss[i];t%=mod;
		ans=(ans+1LL*t*val%mod)%mod;
	}
	cout<<(ans+mod)%mod;
	return 0;
}
```
:::

#### 闲话

赛场上想到了这个思路，代码也写出来了，但是没发现快速幂写错了 QwQ。

---

### 题解 14：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：Cookie_King（UID 1065171）
- 发布时间：2026-07-25 21:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lnwiksyc

## Problem
给出一个长度为 $N$ 的数组 $A$，求 $\large \sum_{1 \le l \le r \le N} \frac{A_l+A_{l+1}+A_{l+2}+ \dots + A_r}{r-l+1}$ 对 $998244353$ 取模的值，除法用逆元计算。（如果不知道逆元，建议去 [OI wiki 上](https://oi-wiki.org/math/number-theory/inverse/)先学习一下。）
## Solution
遇到这种求式子的题，一定要把式子展开并尽可能用前缀和代替。下面用 $pre$ 表示数组 $A$ 的前缀和数组，$inv$ 表示逆元数组，$pi$ 表示逆元数组 $inv$ 的前缀和数组。

$$\large \sum_{1 \le l \le r \le N} \frac{A_l+A_{l+1}+A_{l+2}+ \dots + A_r}{r-l+1}$$

$$= \large \sum_{i=1}^{N}(\frac{A_i}{1}+\frac{A_i+A_{i+1}}{2}+ \dots +\frac{A_i+A{i+1}+ \dots +A_N}{N-i+1})$$

用前缀和和逆元对上式进行替换，得到下面式子：

$$\large \sum_{i=1}^{N}((pre_i-pre_{i-1}) \times inv_1+(pre_{i+1}-pre_{i-1}) \times inv_2+ \dots +(pre_N-pre_{i-1})\times inv_{N-i+1})$$

去括号，得到：

$$\large \sum_{i=1}^{N}(pre_i \times inv_1 + pre_{i+1} \times inv_2 + \dots + pre_N \times inv_{N-i+1}-pre_{i-1}\times (inv_1+inv_2+\dots + inv_{N-i+1}))$$

$$= \large \sum_{i=1}^{N}(pre_i \times inv_1 + pre_{i+1} \times inv_2 + \dots + pre_N \times inv_{N-i+1}) + \sum_{i=1}^{N}(pre_{i-1}\times pi_{N-i+1})$$

这时将前面的一部分继续展开，发现 $pre_i$ 在前 $i$ 次都参与了计算，因此用前缀和替换可得到下面的式子：

$$\large \sum_{i=1}^{N}(pre_i \times pi_i)+\sum_{i=1}{N}(pre_{i-1} \times pi_{N-i+1})$$

很显然，这时我们就可以用 $O(N)$ 的复杂度计算这个式子的结果，而预处理逆元的时间复杂度是 $O(N\log N)$，预处理前缀和是 $O(N)$，整个代码的时间复杂度是 $O(N\log N)$，在 $N \le 5 \times 10^5$ 的限制下完全可以跑完。
## Code
[AC 记录](https://atcoder.jp/contests/abc468/submissions/77853599)

```cpp
#include<iostream>
#include<cstdio>
#define ll long long
using namespace std;
const ll N=500005,MOD=998244353;
ll n,a[N],pre[N],inv[N],pi[N],ans=0;
ll fpow(ll a,ll b){ll ret=1;for(;b;b>>=1){if(b&1)ret*=a,ret%=MOD;a*=a,a%=MOD;}return ret;}
int main(){
	scanf("%lld",&n);
	inv[0]=1;
	for(int i=1;i<=n;++i){
		scanf("%lld",&a[i]);
		pre[i]=pre[i-1]+a[i],pre[i]%=MOD;//计算前缀和
		inv[i]=fpow(i,MOD-2);//计算i的逆元
		pi[i]=(pi[i-1]+inv[i])%MOD;//计算逆元的前缀和
	}
	for(int i=1;i<=n;++i){
		ans+=(pre[i]*pi[i]),ans%=MOD;//分别计算式子的两部分
		ans=(ans-((pre[i-1]*pi[n-i+1])%MOD)+MOD)%MOD;
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 15：Sum of Average

- 作者：Bu_Yuan_Cheng（UID 1411784）
- 发布时间：2026-07-26 14:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ydlb9jlk

### 题目大意
求所有长度 $L \ge 2$ 的子区间平均值之和，对 $998244353$ 取模。
### 题目分析
这道题第一眼就会发现，他这里有分数取模，所以，我们需要使用逆元来解决该题，而逆元，最核心的就是**费马小定理**：

若 $p$ 是素数，且整数 $a$ 不被 $p$ 整除，则：
$$
a^{p-1} \equiv 1 \pmod{p}
$$
转换到我们的分数，就是：
$$
a^{-1} \equiv a^{p-2} \pmod{p}
$$
但是暴力的解法是无法解决此题的，但对于一道难题而言，暴力的解法经常可以给我们一定的启发，根据正难则反思想，其实我们可以计算每一个节点的贡献：
$$
A_i \times W_i
$$
其中 $W_i$ 表示这个数的权重，定义为：

**包含 $i$ 的长度为 $len$ 的区间个数除以 $len$ 的总和**。

再定义 $cnt(i, len)$ 表示包含 $i$ 的长度为 $len$ 的区间个数。
那么 $W_i$ 的计算公式就为：
$$
W_i = \sum_{len = 2}^n \frac{cnt(i, len)}{len}
$$
然后接下来推一下 $cnt(i, len)$ 得到：
$$
cnt(i, len) = min(i, len, n - i + 1, n - len + 1)
$$
最后，因为是求总和，所以要用前缀和来解决。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod = 998244353;
int n;
int ans;
int qp(int a, int n){
	if(n == 0){
		return 1;
	}
	int res = qp(a, n / 2);
	if(n % 2 == 0){
		return (res % mod) * (res % mod) % mod;
	}else{
		return (1LL * a * res % mod) * res % mod;
	}
}
signed main() {
	ios_base::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n;
	vector<int> a(n + 1);
	vector<int> pre(n + 1);
	vector<int> nt(n + 1);
	vector<int> tn(n + 1);
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		pre[i] = pre[i - 1] + a[i];
		nt[i] = nt[i - 1] + a[i] * i;
		nt[i] %= mod;
		pre[i] %= mod;
	}
	for (int i = n; i >= 1; i--) {
		tn[i] = tn[i + 1] + (n - i + 1) * a[i];
		tn[i] %= mod;
	}
	for (int i = 1; i <= n; i++) {
		ans += (nt[i] + tn[n - i + 1] + i * (pre[n - i] - pre[i] + mod) % mod) % mod * qp(i, mod - 2);
		ans %= mod;
	}
	cout << ans;
	return 0;
}

```

---

### 题解 16：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-07-26 09:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tbgc6tu9

注意到 $[l,r]$ 是连续子序列，想到前缀和。

想要快速求和，于是观察式子后决定固定区间长度进行求和，则有

$$
\sum_{1\le l \le r \le n} f(l,r)=\sum_{len=1}^{n} \frac{1}{len} (\sum_{i=1}^{len} a_i + \sum_{i=2}^{len+1}a_i+\cdots+\sum_{i=n-len+1}^{n}a_i)
$$

对于后面那串式子，直接预处理出前缀和 $pre_i$ 的前缀和 $ppre_i$ 以及后缀和 $suf_i$ 的后缀和 $ssuf_i$，然后枚举 $len$ 时用 $pre_n\times(n-len+1)$ 减去 $ssuf_{len+1}+ppre_{n-len}$ 即可。

```cpp
#include <bits/stdc++.h>
#define int long long
#define rep(i, a, b) for(int i = (a); i <= (b); i++)
#define bck(i, a, b) for(int i = (a); i >= (b); i--)
using namespace std;
const int mod = 998244353; 
const int N = 5e5 + 5; 
int n, a[N], pre[N], suf[N], ppre[N], ssuf[N];  
inline int qpow(int base, int po) {
    int ret = 1; 
    for(; po; po >>= 1, base = base * base % mod) {
        if(po & 1) ret = ret * base % mod; 
    } return ret; 
} 
int ans;
signed main() {
    rd(n); 
    rep(i, 1, n) {
        rd(a[i]);
        pre[i] = (pre[i - 1] + a[i]) % mod;
        ppre[i] = (ppre[i - 1] + pre[i]) % mod; 
    } 
    bck(i, n, 1) {
        suf[i] = (suf[i + 1] + a[i]) % mod; 
        ssuf[i] = (ssuf[i + 1] + suf[i]) % mod; 
    }
    for(int len = 1; len <= n; len++) {
        int inv = qpow(len, mod - 2); 
        int kou = (ssuf[len + 1] + ppre[n - len]) % mod; 
        int sig = pre[n] * (n + 1 - len) % mod; 
        ans = (ans + inv * ((sig - kou + mod) % mod) % mod) % mod; 
    } 
    wt(ans); 
    return 0;
}
```

---

### 题解 17：题解：AT_abc468_e [ABC468E] Sum of Average

- 作者：huangyurui（UID 1638605）
- 发布时间：2026-07-28 08:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yy7j4f2n

# AT_abc468_e[ABC468E] Sum of Average 题解
[题目传送门](https://atcoder.jp/contests/abc468/tasks/abc468_e)
## 题意
给定一个整数序列，要求出其所有字串的平均数的和。
## 思路
如果说我们去对每一个字串去枚举是会超时的，所以可以考虑去枚举字串的长度，因为对与字串长度为 $l$ 所有字串，其贡献为所有字串长度为 $l$ 的所有数的和除以 $l$。那么问题就转化为如何求出所有长度为 $l$ 的字串的数的和。假设我们已经知道了长度为 $l-1$ 的字串的数字之和，当字串长度为 $l-1$ 时，所有字串的开头为 $1,2,\cdots,n-l+2$，由于开头为 $n-l+2$ 的字串已经不满足 $l$ 的要求，所以要删去，即在 $l-1$ 的答案上减去 $s_n-s_{n-l+1}$（$s$ 为前缀和）。但是由于每一个字串的长度更长了，所以因该要加上 $s_n-s_{l-1}$。所以若 $ans_i$ 为长度为 $i$ 的字串的数字和，那么 $ans_i=ans_{i-1}-(s_n-s_{n-i+1})+s_n-s_{i-1}$。最后答案就是 $\frac{ans_1}{1}+\frac{ans_2}{2}+\cdots+\frac{ans_n}{n}$，将分母同分后，使用费马小定理输出即可。

---
Code：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
const int mod=998244353;
inline int fast_pow(int a,int b)
{
	a%=mod;
	if(!b) return 1;
	int x=fast_pow(a,b>>1);
	if(b&1) return x*x%mod*a%mod;
	return x*x%mod;
}
int n,p,q,a[N],s[N],h[N],t[N],ans[N];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin>>n;
	for(int i=1;i<=n;++i)
	cin>>a[i],s[i]=(s[i-1]+a[i])%mod;
	for(int i=1;i<=n;++i) 
	ans[1]+=a[i],ans[1]%=mod; 
	for(int i=2;i<=n;++i)
	ans[i]=(ans[i-1]-(s[n]-s[n-i+1])+s[n]-s[i-1])%mod;
	h[0]=1;
	for(int i=1;i<=n;++i)
	h[i]=h[i-1]*i%mod;
	t[n+1]=1;
	for(int i=n;i;--i)
	t[i]=t[i+1]*i%mod;
	for(int i=1;i<=n;++i)
	p=(p+ans[i]*h[i-1]%mod*t[i+1]%mod)%mod; 
	q=h[n];
	cout<<(p*fast_pow(q,mod-2)%mod+mod)%mod;
	return 0;
}
```

---

