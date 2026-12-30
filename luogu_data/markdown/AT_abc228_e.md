# AT_abc228_e [ABC228E] Integer Sequence Fair

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc228_e

## 题目描述

将所有整数列集中在一起，进行优劣评定的“整数列品评会”正在举行。在品评会上，所有由 $1$ 到 $K$ 之间的整数构成、长度为 $N$ 的整数列都将作为评审对象。对于每一个评审对象的数列，都要赋予一个 $1$ 到 $M$ 之间的整数分数。

请输出“对于每一个评审对象的数列赋予 $1$ 到 $M$ 之间的整数分数的方法数”，对 $998244353$ 取模后的结果。

这里，两种方法不同，是指“存在某个作为评审对象的数列 $A = (A_1, A_2, \ldots, A_N)$，对于 $A$ 所赋予的分数在两种方法下不同”。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $K$ $M$

## 输出格式

请输出“对于每一个评审对象的数列赋予 $1$ 到 $M$ 之间的整数分数的方法数”，对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
2 2 2
```

### 样例输出 #1

```text
16
```

### 样例输入 #2

```text
3 14 15926535
```

### 样例输出 #2

```text
109718301
```

## 提示

## 限制条件

- $1 \leq N, K, M \leq 10^{18}$
- $N, K, M$ 均为整数

## 样例解释 1

作为评审对象的数列有 $(1, 1), (1, 2), (2, 1), (2, 2)$ 共 $4$ 个。“对于每一个评审对象的数列赋予 $1$ 到 $2$ 之间的整数分数的方法”共有如下 $16$ 种。
- 给 $(1, 1)$ 赋 $1$ 分，$(1, 2)$ 赋 $1$ 分，$(2, 1)$ 赋 $1$ 分，$(2, 2)$ 赋 $1$ 分的方法
- 给 $(1, 1)$ 赋 $1$ 分，$(1, 2)$ 赋 $1$ 分，$(2, 1)$ 赋 $1$ 分，$(2, 2)$ 赋 $2$ 分的方法
- 给 $(1, 1)$ 赋 $1$ 分，$(1, 2)$ 赋 $1$ 分，$(2, 1)$ 赋 $2$ 分，$(2, 2)$ 赋 $1$ 分的方法
- 给 $(1, 1)$ 赋 $1$ 分，$(1, 2)$ 赋 $1$ 分，$(2, 1)$ 赋 $2$ 分，$(2, 2)$ 赋 $2$ 分的方法
- $\cdots$
- 给 $(1, 1)$ 赋 $2$ 分，$(1, 2)$ 赋 $2$ 分，$(2, 1)$ 赋 $2$ 分，$(2, 2)$ 赋 $2$ 分的方法

因此，输出 $16$。

## 样例解释 2

请注意要对 $998244353$ 取模后输出。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：[ABC228E] Integer Sequence Fair 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2022-10-21 21:47
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/v3l6g484

首先，根据乘法原理，很显然这道题的答案是 $M^{\left(K^N\right)}$。

本题的难点在于——如何计算这个式子。

这时，我们就需要用到著名的**费马小定理**：

对于一个质数 $P$，如果 $M$ 不是 $P$ 的倍数，那么 $M^{P-1}\equiv 1\pmod P$。

由上面的定理，易得：

$$M^{\left(K^N\right)}\equiv M^{\left(K^N\bmod (P-1)\right)}\pmod P$$

所以，本题可以使用快速幂解决。注意特判 $M$ 是 $P$ 的倍数的情况。

放代码：

```cpp
#include<bits/stdc++.h>
#include<atcoder/all>
#define int long long
using namespace std;
const int P=998244353;
main(){
  ios::sync_with_stdio(false);
  int n,k,m; cin>>n>>k>>m;
  cout<<(m%P?atcoder::pow_mod(m,atcoder::pow_mod(k,n,P-1),P):0)<<endl; // 使用 ACL pow_mod
  return 0;
}
```

---

### 题解 2：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：zenith_once（UID 1125242）
- 发布时间：2025-07-14 15:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i36meezq

### 思路
根据乘法原理，答案是 $M^{(K^N)}$，但是数据太大了，要想办法取模。  
观察到模数为质数，由扩展欧拉定理或费马小定理可得：
$$M^{(K^N)} \equiv M^{(K^N) \bmod (P-1)} \pmod P$$
用快速幂这道题就解决了。
### Code
`十年OI一场空，不开龙龙见祖宗`。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int Mod=998244353,phi=998244352;
LL n,k,m;
LL get_zhi(LL a,LL b)
{
	a%=phi;
	LL res=1;
	bool l=0;
	while(b)
	{
		if(res>=phi) l=1;
		if(b&1) res=res*a%phi;
		b>>=1,a=a*a%phi;
	}
	if(l) res+=phi;
	return res;
}
LL qpow(LL a,LL b)
{
	a%=Mod;
    LL res = 1;
    while(b)
	{
      if(b&1) res=res*a%Mod;
      a=a*a%Mod,b>>=1;
    }
    return res;
}
int main()
{
	cin>>n>>k>>m;
	if(m%Mod==0) {puts("0");return 0;}
	LL zhi=get_zhi(k,n);
	cout<<qpow(m,zhi);
	return 0;
}
```

---

### 题解 3：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-07-14 14:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/oxevlnqe

因为每个元素值在 $[1,k]$ 内，长度为 $n$，所以有 $k^n$ 种序列。又因为对于每一个满足条件的序列，都有一个值在 $[1,m]$ 之间的得分。所以有 $m^{(k^n)}$ 种方案。

介绍一下费马小定理：如果 $p$ 是一个质数，而整数 $a$ 不是 $p$ 的倍数，则有 $a^{p-1} ≡ 1 (\mod p)$。所以，我们分类讨论。

此题的 $p$ 为 $998244353$。如果 $a$ 是 $998244353$ 的倍数，显然，答案为 $0$。如果 $a$ 不是 $998244353$ 的倍数，那么套用费马小定理，则 $k^n$ 可以模 $p-1$，即 $998244352$，解决了指数太大的问题。然后套个快速幂即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
long long m,k,n,l;
__int128 qpow(long long a,__int128 b,__int128 mod){
	__int128 t=1,r=1,c=a;
	while(t<=b){
		if(t&b){
			r*=c;
			r%=mod;
		}
		c*=c;
		c%=mod;
		t<<=1;
	}
	return r;
}
int main(){
	scanf("%lld%lld%lld",&n,&k,&m);
	if(m%998244353==0){
		puts("0");
		return 0;
	}
	l=qpow(k,n,998244352);
	printf("%d\n",(int)qpow(m,l,998244353));
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc228/submissions/67595832)

---

### 题解 4：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：Meickol（UID 729895）
- 发布时间：2024-10-28 10:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rf8616px

一道不错的数论题，不过题解区讲的都不是很清楚，于是来写一个详细清晰的版本。



先对构成的序列考虑，显然每个位置有 $k$ 种选择，而我们序列长度为 $n$，即 $n$ 个位置，共 $k^n$ 种选择。

接下来考虑每个序列可以得多少分，因为每个序列可以有 $m$ 种选择，所以是 $\large m^{k^n}$ 种选择。

接下来就是考虑如何计算这个值了。



一开始我的做法是直接两个快速幂，代码如下，但是 WA 了。

当时以为是乘法爆 long long 了。但是尝试改用 int128 甚至使用快速乘依然 WA。

```cpp
typedef long long LL;
const int MOD=998244353;
LL n,k,m;
LL fastpow(LL a,LL n,LL mod){
	LL res=1;
	while(n){
		if(n&1) res=res*a%mod;
		a=a*a%mod;
		n>>=1;
	}
	return res;
}
void solve(){
	cin>>n>>k>>m;
	cout<<fastpow(m,fastpow(k,n,MOD),MOD);
}
```





后来才想起来其实是因为**幂指数取模**和**结果取模**是**不一样**的。

即 $\large (m^{k^n} \bmod p) \neq (m^{k^n \bmod p} \bmod p)$。

也就是你不能对指数部分直接用快速幂处理，否则结果就变了。

那么你应该想到费马小定理，当 $p$ 为质数时，且 $a$ 与 $p$ 互质时，有 $\large a^{p-1} \equiv 1 \pmod p$。

而 $998244353$ 显然是一个质数，满足使用条件。

接着考虑对 $\large m^{k^n}$ 进行变形，考虑借助费马小定理将原式等价替换，即考虑将 $k^n$ 转化为含有 $p-1$ 的式子。

根据带余数除法我们知道一个数 $A$ 必然可以用 $B \ (B \neq 0)$ 表示出来，即：$A=q \times B +r \ (0 \le r <B)$。

因而，我们的 $k^n$ 必然可以用 $p-1$ 表示出来，即 $k^n = q \times (p-1) +r$。

故 $\large m^{k^n} \bmod p$ 等价于 $\large m^{q \times (p-1)+r} \bmod p$。

又根据指数运算法则，$\large m^{q \times (p-1)+r} \bmod p$ 可转化为 $\large (m^{q \times (p-1)} \times m^r)\bmod p$。

又因为 $m^{p-1} \equiv 1 \pmod p$，故实际上我们需要计算的是 $m^r \bmod p$ 的值。

而 $k^n \equiv r \pmod{ p-1}$，因此我们最终计算 $\large m^{k^{n} \bmod (p-1)} \bmod p$ 即可。



不过注意上述使用了费马小定理，是基于 $m$ 与 $p$ 互质的前提下。

我们需要注意特判 $m$ 与 $p$ 不互质的情况。不互质那么最后取模 $p$ 显然就是 $0$ 了。



然后你写出了下面这份代码，以为大功告成时，还是 WA 了。

```cpp
typedef long long LL;
const int MOD=998244353;
LL n,k,m;
LL fastpow(LL a,LL n,LL mod){
	LL res=1;
	while(n){
		if(n&1) res=res*a%mod;
		a=a*a%mod;
		n>>=1;
	}
	return res;
}
void solve(){
	cin>>n>>k>>m;
	if(m%MOD==0) cout<<0;
	else cout<<fastpow(m,fastpow(k,n,MOD-1),MOD);
}
```





注意到快速幂计算时，由于底数很大，乘法可能会爆 long long，因而在快速幂函数中注意对底数取模一下，这样就能 AC 了，代码如下。

```cpp
typedef long long LL;
const int MOD=998244353;
LL n,k,m;
LL fastpow(LL a,LL n,LL mod){
	a%=mod;
	LL res=1;
	while(n){
		if(n&1) res=res*a%mod;
		a=a*a%mod;
		n>>=1;
	}
	return res;
}
void solve(){
	cin>>n>>k>>m;
	if(m%MOD==0) cout<<0;
	else cout<<fastpow(m,fastpow(k,n,MOD-1),MOD);
}
```

当然你也可以一开始就对底数取模，代码如下。

```cpp
typedef long long LL;
const int MOD=998244353;
LL n,k,m;
LL fastpow(LL a,LL n,LL mod){
	LL res=1;
	while(n){
		if(n&1) res=res*a%mod;
		a=a*a%mod;
		n>>=1;
	}
	return res;
}
void solve(){
	cin>>n>>k>>m;
	m%=MOD,k%=(MOD-1);
	if(!m) cout<<0;
	else cout<<fastpow(m,fastpow(k,n,MOD-1),MOD);
}
```

---

### 题解 5：【T026】ABC228E 题解

- 作者：zeekliu（UID 474925）
- 发布时间：2023-01-02 10:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mppo2e2b

首先观察样例或者用~~深奥的~~乘法原理可得，答案就是

$M^{K^N} \bmod 998244353$。

但考虑到 $N,K,M \le 10^{18}$，所以正常的快速幂肯定会挂。

所以，最好能把 $K^N$ 取模，使其变小，那样就变成常规快速幂了。

显然，看到 $998244353$，你就会想到那是一个 ~~坑~~ 素数，所以使用**费马小定理**。

先复习一下：

对于一个素数 $p$，若 $p \nmid n$，则 $n^{p-1} \equiv 1 \, (\bmod \, p)$。

所以，$M^{K^N} \equiv M^{(K^N \bmod (p-1))} \, (\bmod \, p)$。

然后就简单了，先处理 $K^N \bmod (p-1)$，然后记录结果，再算以 $M$ 为底数的就可以了。

代码：

```cpp
//ABC228E 23.01.02
#include <bits/stdc++.h>
using namespace std;
long long n,k,m;
long long MOD=998244353;

inline long long qpow(long long a,long long b,long long c)
{
    if (a==0) return 0;
    long long ans=1;
    while (b)
    {
        if (b&1) ans=ans*a%c;
        a=a*a%c;
        b>>=1;
    }
    return ans;
}

int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    cin>>n>>k>>m;
    k%=(MOD-1),m%=MOD;
    long long _=qpow(k,n,MOD-1);
    cout<<qpow(m,_,MOD)<<endl;
    exit(0);
}
```

---

### 题解 6：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：Percyyy（UID 1064189）
- 发布时间：2026-07-16 09:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yrwdxztc

### [题目链接](https://www.luogu.com.cn/problem/AT_abc228_e)
## 分析：
序列个数为 $K^N$ ，每个序列可以独立选择 $M$ 种分数，所以答案为：

:::align{center}
${M^K}^N$ $\mathrm{mod}$ $998244353$.
:::

记 $P=998244353$.若 $M\equiv0$ $(\mathrm{mod}$ $P)$，答案为 $0$.否则用费马小定理：

:::align{center}
$M^{P-1}\equiv1$ $(\mathrm{mod}$ $P)$.
:::

因此只需求：

:::align{center}
$e=K^N$ $\mathrm{mod}$ $(P-1)$.  
$\mathrm{ans}=M^e$ $\mathrm{mod}$ $P$.
:::

两次快速幂即可。时间复杂度 $\varTheta(\log{N}+\log{P})$.

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;//十年OI一场空，不开long long见祖宗。
const int p=998244353;
ll n,k,m; 
ll ksm(ll a,ll b,ll mod){
	ll res=1;
	a%=mod;//a的值很大，需要提前取模。
	while(b!=0){
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int main(){
    cin>>n>>k>>m;//注意输入顺序 
    if(m%p==0){
		cout<<0;
		return 0;
	}
    ll e=ksm(k,n,p-1);
    cout<<ksm(m,e,p);
    return 0;
}
```

---

### 题解 7：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：Beacon_wolf（UID 690669）
- 发布时间：2026-06-25 16:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yf51ciwx

根据乘法原理，总的方法数是 $M^{K^N}$。

所以我们的目标是求 $M^{K^N} \pmod{998244353}$。

显然直接计算不可行，根据费马小定理，当 $p$ 为质数且 $\gcd(a, p) = 1$ 时，有 $a^{p-1} \equiv 1 \pmod p$。

由此可以推出，在对底数取模 $p$ 的情况下，指数应当对 $p-1$ 取模：

$$A^B \pmod p = A^{B \bmod{p-1}} \pmod p$$

[AC Code](https://atcoder.jp/contests/abc228/submissions/76946460)

---

### 题解 8：AT_abc228_e

- 作者：cosf（UID 516725）
- 发布时间：2024-07-16 13:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xuuca54w

依题意，答案为 $M^{K^N}$。

计算的几个要点（令 $p=998244353$）：

- $M^{K^N} \equiv M^{K^N \bmod (p-1)} \pmod p$。
- 计算快速幂时先对底数取模。
- 不特判 $M$ 是 $p$ 的倍数会挂，我也不知道为什么。

```cpp
#include <iostream>
using namespace std;

#define MOD 998244353

using ll = long long;

ll pow(ll b, ll p, ll m)
{
    b %= m;
    ll r = 1;
    while (p)
    {
        if (p & 1)
        {
            r = r * b % m;
        }
        b = b * b % m;
        p >>= 1;
    }
    return r;
}

int main()
{
    ll n, k, m;
    cin >> n >> k >> m;
    if (m % MOD < 2)
    {
        cout << m % MOD << endl;
        return 0;
    }
    cout << pow(m, pow(k, n, MOD - 1), MOD) << endl;
    return 0;
}

```

---

### 题解 9：AT_abc228_e

- 作者：lmy_2011（UID 662413）
- 发布时间：2023-11-12 18:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wxyhneq1

### 方法
题范围 $[1,k]$，值位于 $[1,m]$，序列长度 $n$，与乘法原理的例题大同小异。

乘法原理例题：
一个事情，分为 $n$ 步，做第 $1$ 步有 $a_1$ 种不同的方法，做第 $2$ 步有 $a_2$ 种不同的方法，$\cdots$，做第 $n$ 步有 $a_n$ 种不同的方法，那么完成这件事的方法数 $ans$ 可以得解：$ans=a_1\times a_2\times a_3\times \cdots \times a_{n-2}\times a_{n-1}\times a_{n}$。

将本题带入进去，则答案为 $m^{k^n}\bmod 998244353$。
### 解法
本题解法需要用费马小定理，费马小定理如下：

如果 $p$ 是一个质数，而整数 $a$ 与 $p$ 没有倍数与因数关系，则有解 $a^{p-1}≡1(\bmod\ p)$。

在带入到题目里：
$$m^{k^n}≡m^{k^n\bmod (p-1)}(\bmod\ p)$$

当然 $p$ 要求出来。

---

### 题解 10：AT_abc228_e的题解：

- 作者：SpSilverWolf（UID 956492）
- 发布时间：2026-07-16 10:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0x16p2nq

# 题意分析

$\because$ 所有由 $1$ 到 $K$ 之间的整数构成、长度为 $N$ 的整数列都将作为评审对象，  
$\therefore$ 序列个数为 $K^N$。  
$\because$ 对于每一个评审对象的数列，都要赋予一个 $1$ 到 $M$ 之间的整数分数，  
$\therefore$ 答案为 $M^{K^N}$。

## 思路

显然不能直接求 $\operatorname{pow}(m, \operatorname{pow}(k, n))$，不然数据太大，所以要手写快速幂边乘边取模。  
那么就会得到这样的快速幂函数：

```cpp
#define int long long //不开龙龙见祖宗
int qpow(int a,int b,int p){
	int r=1;
	a%=p;
	while(b){
		if(b&1)r=r*a%p;
		a=a*a%p;
		b>>=1;}
	return r;}
```

但是如果用 $\operatorname{qpow}(m, \operatorname{qpow}(k, n, 998244353), 998244353)$ 那就是不对的，因为 $x^{y \bmod p} \neq x^y \bmod p$，所以我们要使用费马小定理：$M^{p-1} \equiv 1 \pmod{p}$。在这道题里就是：

1. 当 $M \bmod p = 0$ 时：即 $M$ 是 $p$ 的倍数，那么 $M^{K^N}$ 显然也是 $p$ 的倍数（因为 $K^N \ge 1$），所以答案直接为 $0$。
2. 当 $M \bmod p \neq 0$ 时：则 $M$ 与质数 $p$ 互质，费马小定理适用。此时我们可以将指数 $K^N$ 对 $p-1$ 取模，即计算 $e = K^N \bmod (p-1)$，然后求 $M^e \bmod p$ 即可。

因此只需求：$e = \operatorname{qpow}(K, N, p-1)$，即答案 $= \operatorname{qpow}(M, e, p)$。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int sz=1<<14;
int qpow(int a,int b,int p){
	int r=1;
	a%=p;
	while(b){
		if(b&1)r=r*a%p;
		a=a*a%p;
		b>>=1;}
	return r;}
char getc(){
	static char buf[sz],*bg=buf,*ed=buf;
	if(bg==ed)bg=buf,ed=buf+fread(buf,1,sz,stdin);
	return *bg++;}
int read(){
	int ret=0,sgn=0,ch=getc();
	while(!isdigit(ch))sgn|=ch=='-',ch=getc();
	while(isdigit(ch))ret=ret*10+ch-'0',ch=getc();
	return sgn?-ret:ret;}
signed main(){
	int n=read(),k=read(),m=read(),ans=1;
	if(m%998244353==0){
		cout<<0;
		return 0;}
	cout<<qpow(m,qpow(k,n,998244352),998244353);
	return 0;}
```

---

### 题解 11：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：cyntmeay（UID 836804）
- 发布时间：2025-07-28 22:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7rn8u5ba

题目意思非常简单这里就不说了，如果用暴力枚举 $n \le 10^{18}$ 肯定会超时，第一反应就是数学问题，运用乘法原理可以轻易得出答案是 $M^{(K^N)}$。

只要求出这个式子的结果就可以求出答案，但是怎么求出来呢？需要运用到数论中的[费马小定理](http://oi-wiki.com/math/number-theory/fermat/)，我们将上面得到的公式用费马小定理进行转换可得：
$$
M^{(K^N)} \equiv M^{(K^N \bmod (P-1))} \bmod(P)
$$

得到公式之后可以使用快速幂优化计算答案的时间解决问题。

## 给出代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long//记得开longlong
const int mod=998244353;//要求对答案取模
const int Mod=998244352;
int n,k,m;
int ans;
int check(int x,int y){//快速幂1
	x%=Mod;
	int s=1;
	bool flag=false;
	while(y!=0){
		if(s>=Mod){
			flag=true;
		}
		if(y&1){
			s*=x;
			s%=Mod;
		}
		y/=2;
		x*=x;
		x%=Mod;
	}
	if(flag==true){
		s+=Mod;
	}
	return s;
}
int cmp(int x,int y){//快速幂2
	x%=mod;
	int s=1;
	while(y!=0){
		if(y&1){
			s*=x;
			s%=mod;
		}
		y/=2;
		x*=x;
		x%=mod;
	}
	return s;
}
signed main(){
    scanf("%lld%lld%lld",&n,&k,&m);
    if(m%mod==0){
		printf("0\n");
		return 0;
	}
	ans=check(k,n);
	printf("%lld\n",cmp(m,ans));
    return 0;
}
```

---

### 题解 12：题解：AT_abc228_e [ABC228E] Integer Sequence Fair

- 作者：Gardenia_Scent（UID 1063928）
- 发布时间：2025-07-14 15:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8bofdoug

首先观察样例或者用深奥的乘法原理可得， 

$ ans=M ^ {( K ^N)} $ 

但考虑到 $ 1\ \leq\ N,\ K,\ M\ \leq\ 10^{18} $，所以正常的快速幂肯定会挂。这时，我们就需要用到著名的费马小定理,所以答案就是 

$M ^ {( K ^N)} \equiv M^{K ^ N \bmod P - 1}  (\pmod P)$ 

所以，本题可以使用快速幂解决。注意特判 $M$ 是 $P$ 的倍数的情况。

上代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MOD=998244353;
int n,k,m;
int fastpow(int a,int n,int mod){
	int res=1;
	while(n){
		if(n&1) res=res*a%mod;
		a=a*a%mod;
		n>>=1;
	}
	return res;
}
signed main(){
	cin>>n>>k>>m;
	k%=(MOD-1);
	m%=MOD;
	if(m%MOD==0) cout<<0;
	else cout<<fastpow(m,fastpow(k,n,MOD-1),MOD);
}```

---

### 题解 13：AT_abc228_e题解

- 作者：xd244（UID 1153793）
- 发布时间：2024-02-27 22:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n6g985v7

题目描述：有一个长度为 $n$ 的整数序列，它里面的每一个元素的值都在 $[1,k]$ 范围内。对于每一个满足条件的序列，都给出一个值在 $[1,m]$ 之间的得分。请求出有多少种不同的方法满足题目要求？答案对 $998244353$ 取模。

经过~~高深莫测的~~乘法原理可知，答案为 $M^{K^N}\bmod 998244353$。所以第一个想到的是快速幂。

研究之后发现（用 $p$ 来代替 $998244353$），$M^{K^N}\bmod p=(M^K)^N \bmod p=(M^K\bmod p)^N$。

所以我敲出了下面的代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define mod 998244353
long quick_pow(long a,long b,long p){//快速幂
    long ans=1;
    long ansa=a;long ansb=b;
    while(b>0){
        if(b&1)ans=ans*a%p;
        a=a*a%p;
        b=b>>1;
    }return ans%p;
}int main(){
    long m,k,n;cin>>n>>k>>m;
    long a=quick_pow(k%(mod-1),n,mod-1),ans=quick_pow(m%mod,a,mod);
    cout<<ans<<"\n";
}
```
结果......
WA on #17

于是我开始思考，想到了有一个东西叫做**费马小定理**：

当 $p$ 是质数且 $p∤n$ 时，$n^{p-1}≡1(\bmod p)$。

所以 $M^{K^N}=M^{K^N\bmod(p-1)}(\bmod p)$。

只需要先求 $a=K^N\bmod(p-1)$，再求出 $M^a\bmod p$ 即可。

时间复杂度为 $O(\log n)$，其中 $n=\max(a,b,c)$。

AC Code：
```cpp
#include<iostream>
using namespace std;
#define mod 998244353
long quick_pow(long a,long b,long p){//快速幂模板
    if(a==0)return 0;//先特判 a==0 的情况（虽然没什么用）
    long ans=1;
    while(b){
        if(b&1)ans=ans*a%p;
        a=a*a%p;
        b=b>>1;//不要用 /2 否则速度很慢
    }return ans%p;
}int main(){
    long m,k,n;cin>>n>>k>>m;
    k%=(mod-1);m%=mod;//预先求模否则会 WA
    long a=quick_pow(k,n,mod-1),ans=quick_pow(m,a,mod);//费马小定理求值
    cout<<ans<<"\n";//换行！！！
}
```

---

