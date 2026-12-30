# AT_abc326_e [ABC326E] Revenge of "The Salary of AtCoder Inc."

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc326_e

## 题目描述

青木是 AtCoder 公司的员工，他本月的工资通过一个整数 $N$ 和一个长度为 $N$ 的数列 $A$ 按如下方式决定。

首先，青木会得到一个有 $N$ 个面的骰子（每个面上分别标有 $1$ 到 $N$ 的整数，掷出每个面的概率相等），以及一个变量 $x=0$。

然后，重复以下步骤直到结束：

- 掷一次骰子，掷出的点数记为 $y$。
  - 如果 $x < y$，则发放 $A_y$ 日元，并将 $x$ 更新为 $y$。
  - 否则，流程结束。

青木本月的工资为通过上述流程累计发放的金额之和。

请计算青木本月工资的期望值，并对 $998244353$ 取模后输出。

期望值 $\bmod{998244353}$ 的定义  
本题中要求的期望值一定是有理数。在本题的约束下，设期望值为最简分数 $\frac{y}{x}$，保证 $x$ 不会被 $998244353$ 整除。此时，存在唯一的 $0 \leq z < 998244353$ 满足 $y \equiv xz \pmod{998244353}$，请输出 $z$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3
3 2 6
```

### 样例输出 #1

```text
776412280
```

### 样例输入 #2

```text
1
998244352
```

### 样例输出 #2

```text
998244352
```

### 样例输入 #3

```text
9
3 14 159 2653 58979 323846 2643383 27950288 419716939
```

### 样例输出 #3

```text
545252774
```

## 提示

### 数据范围

- 输入均为整数。
- $1 \leq N \leq 3 \times 10^5$
- $0 \leq A_i < 998244353$

### 样例解释 1

一种流程如下：

- 初始时，$x=0$。
- 掷一次骰子，结果为 $1$。由于 $0 < 1$，发放 $A_1=3$ 日元，$x$ 更新为 $1$。
- 再掷一次骰子，结果为 $3$。由于 $1 < 3$，发放 $A_3=6$ 日元，$x$ 更新为 $3$。
- 再掷一次骰子，结果为 $1$。由于 $3 \geq 1$，流程结束。

在这个例子中，青木本月的工资为 $9$ 日元。  
本月工资的期望值可以计算为 $\frac{49}{9}$ 日元，模 $998244353$ 意义下为 $776412280$。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：ABC326E 题解

- 作者：Binary_Lee（UID 241485）
- 发布时间：2023-11-01 20:13
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/zxh0pbcz

## [题面传送门](https://www.luogu.com.cn/problem/AT_abc326_e)

### 解决思路

套路地，我们讨论每个数字对于最终答案的贡献。

以四个数 `1 2 3 4` 为例：

首先是他们第一次就被选到的概率，显然都为 $\frac14$。

|   | 1 | 2 | 3 | 4 |
| ------------: | ------------: | ------------: | ------------: | ------------: |
| 第 1 次 | $\frac14$ | $\frac14$ |$\frac14$ | $\frac14$ |

然后考虑第二次的贡献：

- $1$ 不可能被选到
- $2$ 产生贡献前提是上一次选到了 $1$，然后这次选到 $2$。故概率是 $\frac14\times\frac14=\frac{1}{4^2}$ 
- $3$ 产生贡献前提是上一次选到了 $1$ 或 $2$，然后这次选到 $3$。故概率是 $(\frac14+\frac14)\times\frac14=\frac{2}{4^2}$ 
- $4$ 产生贡献前提是上一次选到了 $1$ 或 $2$ 或 $3$，然后这次选到 $4$。故概率是 $(\frac14+\frac14+\frac14)\times\frac14=\frac{3}{4^2}$ 

|   | 1 | 2 | 3 | 4 |
| ------------: | ------------: | ------------: | ------------: | ------------: |
| 第 1 次 | $\frac14$ | $\frac14$ |$\frac14$ | $\frac14$ |
| 第 2 次 | $0$ | $\frac{1}{4^2}$ |$\frac{2}{4^2}$ | $\frac{3}{4^2}$ |

同理考虑第三次的贡献：

- $1$ 和 $2$ 不可能被选到
- $3$ 产生贡献前提是上一次选到了 $1$ 或 $2$，然后这次选到 $3$。故概率是 $(0+\frac{1}{4^2})\times\frac14=\frac{1}{4^3}$ 
- $4$ 产生贡献前提是上一次选到了 $1$ 或 $2$ 或 $3$，然后这次选到 $4$。故概率是 $(0+\frac{1}{4^2}+\frac{2}{4^2})\times\frac14=\frac{3}{4^3}$ 

第四次概率也同理。

所以我们得到最终表格：

|   | 1 | 2 | 3 | 4 |
| ------------: | ------------: | ------------: | ------------: | ------------: |
| 第 1 次 | $\frac14$ | $\frac14$ |$\frac14$ | $\frac14$ |
| 第 2 次 | $0$ | $\frac{1}{4^2}$ |$\frac{2}{4^2}$ | $\frac{3}{4^2}$ |
| 第 3 次 | $0$ | 0 |$\frac{1}{4^3}$ | $\frac{3}{4^3}$ |
| 第 4 次 | $0$ | 0 |0 | $\frac{1}{4^4}$ |

发现了什么？第 $j$ 次贡献的分母是 $n^j$，而对于每个数 $i$ 来说，其分子依次为杨辉三角的第 $i$ 横排。所以最终所求答案即为：

$$\sum _ {i = 1} ^ n \sum _ {j = 1} ^ i \frac{C_{i-1}^{j-1}}{n^j}\times a_i$$

我们设第 $i$ 个数的贡献为 $f_i$，然后根据杨辉三角的优秀性质，就可以得到递推式：

$$f_i=f_{i-1}+f_{i-1}\times\frac1n$$

然后问题就解决了。

### AC Code


```cpp
//If, one day, I finally manage to make my dreams a reality...
//I wonder, will you still be there by my side?
#include<bits/stdc++.h>
#define IOS ios::sync_with_stdio(false)
#define TIE cin.tie(0),cout.tie(0)
#define int long long
#define y1 cyy
#define fi first
#define se second
#define cnt1(x) __builtin_popcount(x)
#define mk make_pair
#define pb push_back
#define pii pair<int,int>
#define ls(x) (x<<1)
#define rs(x) (x<<1|1)
#define lbt(x) (x&(-x))
#define mod 998244353
using namespace std;
int n,a[300005],p,ans,f[300005];
int ksm(int x,int b){
	int ans=1;
	while(b){
		if(b&1) ans=ans*x%mod;
		x=x*x%mod,b>>=1;
	}
	return ans;
}
signed main(){
	IOS;TIE;
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	int INV=ksm(n,mod-2);
	f[1]=INV;
	ans+=f[1]*a[1]%mod;
	for(int i=2;i<=n;i++){
		f[i]=f[i-1]+f[i-1]*INV%mod,f[i]%=mod;
		ans+=a[i]*f[i]%mod;
		ans%=mod;
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 2：题解 ABC326E【Revenge of "The Salary of AtCoder Inc."】

- 作者：rui_er（UID 122461）
- 发布时间：2023-10-31 16:17
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/q3dufvut

根据期望的线性性，总工资的期望等于在每一个 $i$ 处获得的工资的期望之和，而在 $i$ 处获得的工资的期望 $E(i)=A_i\times p(i)$，其中 $p(i)$ 表示掷骰子掷到 $i$ 且有效的概率。

初始 $p(0)=1$，则只有从 $0\sim i-1$ 掷骰子掷到 $i$ 时才有效，显然每一种情况掷到 $i$ 的概率均为 $\frac{1}{n}$，因此有转移方程：

$$
p(i)=\frac{1}{n}\sum_{j=0}^{i-1}p(j)
$$

使用前缀和优化即可做到 $O(n)$。

```cpp
// Problem: E - Revenge of "The Salary of AtCoder Inc."
// Contest: AtCoder - Panasonic Programming Contest 2023（AtCoder Beginner Contest 326）
// URL: https://atcoder.jp/contests/abc326/tasks/abc326_e
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

//By: OIer rui_er
#include <bits/stdc++.h>
#define rep(x, y, z) for(ll x = (y); x <= (z); ++x)
#define per(x, y, z) for(ll x = (y); x >= (z); --x)
#define debug(format...) fprintf(stderr, format)
#define fileIO(s) do {freopen(s".in", "r", stdin); freopen(s".out", "w", stdout);} while(false)
#define endl '\n'
using namespace std;
typedef long long ll;

mt19937 rnd(std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::system_clock::now().time_since_epoch()).count());
ll randint(ll L, ll R) {
    uniform_int_distribution<ll> dist(L, R);
    return dist(rnd);
}

template<typename T> void chkmin(T& x, T y) {if(x > y) x = y;}
template<typename T> void chkmax(T& x, T y) {if(x < y) x = y;}

const ll N = 3e5 + 5, mod = 998244353;

ll n, a[N], inv[N], p[N], Sp[N], ans;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    cin >> n;
    rep(i, 1, n) cin >> a[i];
    inv[0] = inv[1] = 1;
    rep(i, 2, n) inv[i] = (mod - mod / i) * inv[mod % i] % mod;
    p[0] = Sp[0] = 1;
    rep(i, 1, n) {
        p[i] = Sp[i - 1] * inv[n] % mod;
        Sp[i] = (Sp[i - 1] + p[i]) % mod;
        ans = (ans + p[i] * a[i] % mod) % mod;
    }
    cout << ans << endl;
    return 0;
}
```

---

### 题解 3：ABC326E

- 作者：Flying_Eagle（UID 757409）
- 发布时间：2023-10-30 17:05
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/svqvmc4g

[E](https://atcoder.jp/contests/abc326/tasks/abc326_e)

不难。

其实就是每一个数取到的概率乘上每一个数的值即可。

设取到 $a_i$ 的概率为 $p_i$，则有 $p_i = \dfrac{1}{n} \sum^{i-1}_{j=0} p_j$。

为什么呢？

因为 $\dfrac{1}{n} p_j$ 表示 $x=j$ 时骰子显示 $i$ 的概率。

所以就可以在 $O(n)$ 的时间内求出来。

```cpp
#include<iostream>
#define int long long
using namespace std;

const int mod = 998244353;
int n;//rmj让我过

int qpow(int a,int b)
{
    int res = 1;
    while(b)
    {
        if(b & 1)
        {
            res = res * a % mod;
        }
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

signed main()
{
    cin >> n;
    int ans = 0,p = qpow(n,mod - 2);
    for(int i = 1;i <= n;i++)
    {
        int a;
        cin >> a;
        ans = (p * a % mod + ans) % mod;
        p = (p + p * qpow(n,mod - 2) % mod) % mod;
    }
    cout << ans << '\n';
    return 0;
}


```

---

### 题解 4：[ABC326 E] Revenge of "The Salary of AtCoder Inc." 题解

- 作者：Genius_Star（UID 979266）
- 发布时间：2023-10-28 22:47
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/1j6m50ic

### 题意：

Aoki 是 AtCoder 公司的一名员工，他这个月的工资由整数 $N$ 和长度为 $N$ 的序列 $A$ 确定，如下所示。

首先，给他一个 $N$ 面骰子，显示从 $1$ 到 $N$ 等概率的整数，以及一个变量 $x=0$。

然后，重复以下步骤，直到终止。

- 如果 $x<y$，给他 $A_y$ 日元，让 $x=y$。

- 否则，终止进程。

掷一次骰子，让 $y$ 赋值为这次骰出的值。

青木这个月的工资就是通过这个流程支付的总金额。

求青木这个月的工资期望值，答案对 $998244353$ 取模。

### 思路：

一道很简单的题，建议评黄。

我们考虑每一个 $A_i$ 在每一轮中被取的概率，肯定是 $(\frac{1}{n})^i$。

那么 $A_i$ 被取的总概率为 $p=(\frac{1}{n})^1 + (\frac{1}{n})^2 + \cdots+(\frac{1}{n})^i$，那么期望钱数自然就是 $A_i \times p$。

所以我们可以直接扫一遍，用前缀和求出每一个 $A_i$ 被选中的总概率。

时间复杂度：$O(N)$。

### 思路：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef double db;
const ll N=300300;
const ll mod=998244353;
inline ll read(){
    ll x=0,f=1;
    char c=getchar();
    while(c<'0'||c>'9'){
        if(c=='-')
          f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9'){
        x=(x<<1)+(x<<3)+(c^48);
        c=getchar();
    }
    return x*f;
}
inline void write(ll x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9)
	  write(x/10);
	putchar(x%10+'0');
}
ll n,x,ans,p;
ll qpow(ll a,ll b){
	ll res=1;
	while(b){
		if(b&1)
		  res=(res*a)%mod;
		a=(a*a)%mod;
		b>>=1;
	}
	return res;
}
int main(){
	n=read(),p=qpow(n,mod-2);
	for(int i=1;i<=n;i++){
		x=read();
        ans=(ans+p*x)%mod;
    	p=(p+(p*qpow(n,mod-2))%mod)%mod;
	}
	write(ans);
	return 0;
}
```

---

### 题解 5：ABC326E Revenge of "The Salary of AtCoder Inc." 题解

- 作者：ReeChee（UID 398746）
- 发布时间：2023-10-31 19:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sto7lcjb

## Problem

有一个 $n$ 面的骰子，设当前的数为 $x$，那么一直投掷这个骰子，若投出的数 $y$ 严格大于当前的数，则将当前的数变为投出的数，且获得 $A_y$ 的工资，反之则终止投掷。

求获得工资总和的期望对 $998244353$ 取模后的结果。

$1\leq n\leq 3\times 10^5$

## Solution

设 $f_i$ 为**当前在第 $i$ 个数且已经领完了第 $i$ 个数的工资**，加上之后工资总和的期望，显然对于一个点来说，只有它后面的数是有用的，所以倒着做 DP，所以就有：

$$
f_i=a_i+\sum_{j=i+1}^{n}\frac{1}{n}f_j
$$

稍加转化：

$$
f_i=a_i+\frac{\sum_{j=i+1}^{n}f_j}{n}
$$

由于我们是倒着做的 DP，所以后面的东西可以后缀和优化，设 $sum_i$ 为 $f_i$ 的后缀和，则有：

$$
f_i=a_i+\frac{sum_{i+1}}{n}
$$

最后由于从哪个数开始是不确定的，所以答案为 $f_0$。

至于初始值，因为在第 $n$ 天时已经无法再投掷，所以设初值 $f_n=a_n\bmod p$。

时间复杂度 $\mathcal{O}(n)$。

## Code

```cpp
const int N = 3e5+5,p=998244353;
int n,a[N],f[N],sum[N],inv;
signed main(){
    n=read();
    F(i,1,n) a[i]=read();
    f[n]=a[n]%p,sum[n]=f[n];
    inv=ksm(n,p-2,p);
    FJ(i,n-1,0)
        f[i]=(a[i]+inv*sum[i+1]%p)%p,sum[i]=(sum[i+1]+f[i])%p;
    return 0;
}
```

---

### 题解 6：[ABC326E] Revenge of "The Salary of AtCoder Inc."

- 作者：qianxinyu（UID 715225）
- 发布时间：2023-11-01 19:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/klz1yj1i

# [[ABC326E] Revenge of "The Salary of AtCoder Inc." ](https://www.luogu.com.cn/problem/AT_abc326_e)
~~很长的标题，很水的题目~~
### 题目大意
```cpp
n=read();
for(int i=1;i<=n;i++)a[i]=read();
now=0;
for(int i=1;i<=n;i++)
{
	to=rand(1,n);//仅代表1~n的随机数
	if(to>now)ans+=a[now];
	else break;
}
//求ans的期望值
//自行理解
```
### 思路
考虑逆推。

设 $f_i$ 为在 $i$ 格到结束的期望。
- 如果 $now=n$ 那么就无路可走了，所以以 $n$ 为起点，得分期望为 $a_n$。
- 如果 $now=n-1$ 那么下一步只有 $\frac{1}{n}$ 的概率可以获得 $a[n]$，其它就没有了，所以以 $n-1$ 为起点，得分期望为 $\frac{a_n}{n}+a_{n-1}$。
- 如果 $now=y$ 那么下一步可以有 $\frac{1}{n}$ 的概率可以走到后面的任意值，而到那个值再走直到结束可以得到的分数期望为 $\frac{1}{n} \times f_i $，即 $f_y=a_y+\frac{1}{n} \times \sum_{i\in (y,n]} f_i$

于是，加一个后缀和，线性解决。

注意，虽然要求逆元，但是只要用一个 $n$ 的就可以了，可以放预处理里。
### 代码
```
#include<cstdio>
#define ll long long
const ll M=998244353;
const int N=300100;
ll ksm(ll a,ll b)
{
	ll s=1;
	while(b)
	{
		if(b&1)s=s*a%M;
		a=a*a%M;
		b/=2;
	}
	return s;
}//快速幂
ll ny(ll x)
{
	return ksm(x,M-2);
}//逆元
ll n,nn,a[N],sum;
int main()
{
	scanf("%lld",&n);nn=ny(n);
	for(int i=1;i<=n;i++)scanf("%lld",&a[i]);
	for(int i=n;i>=1;i--)
	{
		sum=(sum+(a[i]+sum*nn%M)%M)%M;
        //f[i]可以去掉，原理与滚存类似，省下空间。
	}
	printf("%lld",sum*nn%M);
	return 0;
}
```

---

### 题解 7：AT_abc326_e [ABC326E] Revenge of "The Salary of AtCoder Inc." 题解

- 作者：Rain_zyl（UID 565742）
- 发布时间：2023-10-30 19:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/647gjz48

## 题目大意

有一个长度为 $n$ 序列 $a$。不断扔一个骰子，等概论地掷出 $1\sim n$ 之间的整数。设当前的位置为 $x$，初始 $x=0$。如果掷出的数 $y>x$，则获得 $a_y$ 的贡献，并将 $y$ 赋值给 $x$。否则直接结束。求期望贡献。

## 题目分析

显然一轮每个数顶多被投出一次。只需要计算被投出的贡献就行。对于 $x$，无非就两种情况，第一次就投中 $x$，或者在前面的任何一个位置时投中 $x$。前者直接算，后者前缀和，复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define int ll
#define rep(x,y,z) for(int x=(y);x<=(z);x++)
inline int read(){int s=0,w=1;char c=getchar();while(c<48||c>57) {if(c=='-') w=-1;c=getchar();}while(c>=48&&c<=57)s=(s<<1)+(s<<3)+c-48,c=getchar();return s*w;}
const int N =3e5+5,M=5e5+5;
const ll mod=998244353;
using namespace std;
int n=read(),a[N];
inline ll qp(ll a,ll b){
	if(!b)return 1;
	ll c=qp(a,b>>1);
	c=c*c%mod;
	if(b&1)c=c*a%mod;
	return c;
}
ll ans;
signed main(){
	rep(i,1,n)a[i]=read();
	ll nw=0;
	int inv=qp(n,mod-2);
	rep(i,1,n){
		(ans+=a[i]*(inv+nw*inv%mod)%mod)%=mod;
		nw=nw+nw*inv%mod+inv,nw%=mod;
	}
	cout <<ans;
    return 0;
}
```

---

### 题解 8：AT_abc326_e 题解

- 作者：lmlnl（UID 775549）
- 发布时间：2023-10-31 22:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/042ly5dd

# Part 0. 题意

给定一个 $n$ 个数的数列 $a$ 和一个 $n$ 面等概率骰子。初始有一个 $cnt = 0$ 和一个 $x = 0$。

投掷这个 $n$ 面骰子，设掷出的点数为 $y$ 点。如果 $y > x$，那么让 $cnt$ 加上 $a_y$，$x \gets y$，并继续投掷。否则结束投掷。

输出 $cnt$ 在结束投掷时的期望值对 $998244353$ 取模。

完整题目移步 [传送门](https://www.luogu.com.cn/problem/AT_abc326_e)。

# Part 1. 思路

根据期望值的概念，可以推出要求的答案其实就等于 $\sum_{i=1}^{n} p_i \times a_i$，其中 $p_i$ 表示第 $i$ 个数会被取到的概率。那么，怎么算出 $p_i$ 呢？不难发现，$i$ 被选中的概率等于上一次选 $0 \sim i - 1$  的概率乘上 $i$ 被投掷出的概率。也就是说，$p_i = \frac{1}{n} \sum_{j=1}^{i-1}p_j$  且 $p_1 = \frac{1}{n}$。然后，我们直接按照通项公式递推即可。

由于只用到了 $n$ 的逆元，所以复杂度为 $O(n)$。

# Part 2. 代码

```c++
#include<bits/stdc++.h>
using namespace std;
const int P = 998244353;
int Inv(int x)
{
	int y = P - 2;
	int res = 1;
	while(y > 0)
	{
		if(y & 1) res = (1ll * res * x % P);
		x = (1ll * x * x % P);
		y >>= 1;
	}
	return res;
}
int main()
{
	int n;
	scanf("%d", &n);
	int res = 0;
	int inv = Inv(n);
	int p = inv;
	while(n--)
	{
		int a;
		scanf("%d", &a);
		res = (res + a * 1ll * p) % P;
		p = (p + 1ll * p * inv) % P;
	}
	printf("%d", res);
	return 0;
}
```

---

### 题解 9：ABC326E

- 作者：qejwdi（UID 1008635）
- 发布时间：2023-10-31 19:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/avz6vpux

设 $dp_i$ 表示最开始 $x=i$ 的答案。

首先有初始状态 $dp_n = 0$，因为显然此时不管扔出来是多少，都会终止，啥懂无法获得。

接着考虑转移，枚举下一个扔出来的数字，设其为 $j$，那么显然有 $j>i$。那么其对于 $dp_i$ 的贡献就是其掷出来的概率在乘上他可以获得的收益，即：

$\frac{dp_j+a_j}{n}$

可以把这个 $\frac{1}{n}$ 提出来，就是 $(\sum dp_j+a_j) \times \frac{1}{n}$，所以就可以倒着推这个 $dp$，在过程中记录一下这个 $\sum dp_j+a_j$ 就行了。

# 代码：

```cpp
#include <iostream>
#include <cstdio>
#include <vector>
#include <cstring>
#include <utility>
using namespace std;
#define rep(i,l,r) for (int i = (l); i <= (r); i++)
#define per(i,r,l) for (int i = (r); i >= (l); i--)
#define debug(x) cout << #x << '=' << x << '\n'
#define pb push_back
#define all(x) (x).begin(), (x).end()
#define fi first
#define se second
#define SZ(x) ((int)(x).size())
typedef vector<int> VI;
typedef long long ll;
typedef pair<int, int> PII;
typedef double db;
void tomax(int& a, int b) {a = max(a, b);}
void tomin(int& a, int b) {a = min(a, b);}
const int N = 3e5 + 5, mod = 998244353;
int n, a[N];
ll dp[N];
ll qmi(ll a, ll b, ll p) {
    ll res = 1;
    while (b) {
        if (b & 1)
            res = res * a % p;
        a = a * a % p;
        b >>= 1;
    }
    return res;
}
int main() {
    scanf("%d", &n);
    for (int i = 1; i <= n; i ++ )
        scanf("%d", &a[i]);
    ll V = qmi(n, mod - 2, mod);
    dp[n] = 0;
    ll s = a[n];
    for (int i = n - 1; i >= 0; i -- ) {
        dp[i] = s * V % mod;
        s += dp[i] + a[i];
        s %= mod;
    }
    printf("%lld\n", dp[0]);
    return 0;
}
```

---

### 题解 10：ABC326E 题解

- 作者：KυρωVixen（UID 765382）
- 发布时间：2023-10-30 19:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jvbjghzo

# ABC326E 题解
评价：比较易的期望 DP 好题。

## 解法：

首先我们很容易可以想到令 $f_i$ 表示当变量 $x$ 恰好为 $i$ 时期望赚到的钱数。

那么倒着扫一遍（因为只要过程不结束 $x$ 一定在增加），有朴素转移方程：$f_i=\sum_{j=i+1}^{N} \frac{f_j}{N}$。当过程没结束时新的 $x$ 可以是大于 $i$ 的任意一个数，而掷骰子得到每一个数的可能性都是 $\frac{1}{N}$，故有此式。

因为第一次掷骰子得到的数只可能是 $1\sim N$ 所以求一下 $\sum_{i=1}^n f_i$ 即为答案。

但是这样做复杂度是 $O(N^2+\log P)$ 的，明显过不去。

考虑优化。前面那个式子转移很像前缀和，所以维护一个 $f$ 的前缀和 $g$ 即可。

时间复杂度 $O(N+\log P)$，别忘了要预处理一下逆元。

## 代码：
```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define repr(i,a,b) for(int i=a;i>=b;i--)
#define endl '\n'
#define int long long
using namespace std;
const int N=3e5+5,P=998244353;
int n,a[N],inv,f[N],g[N],ans;
int qpow(int a,int b){
	if(b==0) return 1;
	int c=qpow(a,b/2);
	if(b&1) return a*c%P*c%P;
	return c*c%P;
}
signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    cin>>n;
	rep(i,1,n) cin>>a[i];
	inv=qpow(n,P-2);
	repr(i,n,1){
		f[i]=a[i];
		f[i]=(f[i]+g[i+1])%P; g[i]=(g[i+1]+f[i]*inv)%P;
	}
	rep(i,1,n) (ans+=inv*f[i]%P)%=P;
	cout<<ans<<endl;
}

```

---

### 题解 11：[ABC326E]期望DP

- 作者：moonky128（UID 177000）
- 发布时间：2023-10-30 15:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d0w45w6t

[一个比较弱智的易错点](https://www.luogu.com.cn/discuss/721307)。

------------
期望 DP。

设 $dp_i$ 为初始状态为 $x=i$ 的最终期望工资。

对于每个状态都有 $n$ 种后继状态 $dp_j$，其中 $j\leq i$ 的后继状态对工资的贡献为 $0$，$j>i$ 的后继状态对期望工资的贡献为 $\frac{dp_j+a_j}n$。

状态转移方程为 $dp_i=\sum\limits_{j\in(i,n]}\dfrac{dp_j+a_j}n$，其中 $dp_n=0$。

此时的时间复杂度为 $O(n^2)$，不可接受，但用后缀和优化一下就是 $O(n)$ 的了。

------------

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define N 300005
#define int long long
using namespace std;
int n,a[N],dp[N],ksm(int,int);
signed main(){
    scanf("%lld",&n);
    for(int i=1;i<=n;++i) scanf("%lld",&a[i]);
    int inv=ksm(n,mod-2),sum=a[n]*inv%mod;
    for(int i=n-1;i>=0;--i)
        dp[i]=sum,sum=(sum+dp[i]*inv+a[i]*inv%mod)%mod;
    printf("%lld",dp[0]);
    return 0;
}
int ksm(int a,int b){
    int ans=1;
    while(b){
        if(b&1) ans=ans*a%mod;
        a=a*a%mod,b>>=1;
    }
    return ans;
}
```

---

### 题解 12：[ABC326E] Revenge of "The Salary of AtCoder Inc.

- 作者：LastDate（UID 1013955）
- 发布时间：2023-10-30 15:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2fqjaiek

首先考虑 $O(n^2)$ 的 DP。

令 $f_i$ 表示当前抛到 $i$ 这个面**之后**的期望收益，也就是说，抛 $i$ 面获得的 $i$ 的收益不包括在内。

那么显然有初始条件 $f_n=0$，答案为 $f_0$（一开始可以看作是已经抛过一次 $0$ 面的骰子）。

转移枚举每一个 $j$ 满足 $j\in \textbf{N}$ 且 $i<j\le n$，令 $f_j$ 转移给 $f_i$ 即可。

具体的，对于每一个 $0\le i<n$ 的正整数 $i$：

$$
f_i=\frac{\sum_{j=i+1}^n (f_j+a_j)}{n}
$$

预处理出 $n$ 的 $\texttt{inv}$ 即可。

------

考虑优化。

容易发现，对于每一个满足条件的 $i$，它都会计算 $i+1\sim n$ 的每一个 $f_j$ 值并进行一次转移。

转移过程中，从 $i$ 推导到 $i-1$ 位置的时候，都会重复计算一遍完全相同的 $f_{i+1}\sim f_n$ 对答案产生的贡献。

维护一个后缀和数组 $s$，其中 $s_i$ 表示 $i+1\sim n$ 中所有符合条件的转移对答案产生的贡献。那么显然有 $f_i=s_i$。

这样一遍倒推即可。

时间复杂度优化至 $O(n)$。

核心代码：

$O(n)$ 求解：

```cpp
inv[n] = ksm(n, mod - 2, mod);
f[n] = 0;
for (int i = n - 1; ~i; i--) {
        s[i] = s[i + 1] + (f[i + 1] + a[i + 1]) * inv[n] % mod, s[i] %= mod;
        f[i] = s[i];
}
```

------

$O(n^2)$ 求解：

```cpp
inv[n] = ksm(n, mod - 2, mod);
f[n] = 0;
for (int i = n - 1; ~i; i--) {
        for (int j = i + 1; j <= n; j++) {
            f[i] = (f[i] + (f[j] + a[j]) * ksm(n, mod - 2, mod) % mod) % mod;
        }
}
```

---

### 题解 13：AT_abc326_e Revenge of "The Salary of AtCoder Inc." 题解

- 作者：RainPPR（UID 371511）
- 发布时间：2023-10-30 13:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wq7rj1dr

一道简单的概率论+动态规划题目（然而我赛时没看这道题

## 题意

有一个长度为 $n$ 的序列 $A$、一个 $n$ 面骰子，掷若干次骰子，如果这一次掷骰子的点数小于等于上一次的点数，则结束。

定义这若干次掷骰子的总的结果为，每次掷出的点数 $x$ 对答案的贡献为 $A_x$。

求最终结果的期望值对 $998244353$ 取模。

## 分析

回忆高中数学（数学期望的公式

$E(X)=\sum\limits_{k=1}^\infty x_kp_x$，其中 $x_k$ 为 $X$ 的一个取值，$p_k$ 为此取值对应的概率。

而在本题中，显然的 $A_x$ 即为取值，而我们要求的则是其对应的概率 $p_k$。

考虑动态规划解决，显然的：

对于一个下标 $x$，它可能从小于它的任意一个转移过来，即取值一定严格递增。

于是有转移式：$p_i=\sum\limits_{j=0}^{i-1}(\frac{1}{n}p_j)$，其中 $\frac{1}{n}p_j$ 表示计入 $(j\to i)$ 的贡献。

整理一下就是：$p_i=\frac{1}{n}\sum\limits_{j=0}^{i-1}p_i$，可以使用一个变量滚动解决。

## 代码

评测记录：<https://atcoder.jp/contests/abc326/submissions/47082411>

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;

const int MOD = 998244353;

#define rr read()
inline int read() {
    int num = 0, flag = 0, ch = getchar();
    for (; !isdigit(ch); ch = getchar()) flag |= ch == '-';
    for (; isdigit(ch); ch = getchar()) num = (num << 1) + (num << 3) + ch - '0';
    return flag ? -num : num;
}

inline ll qpow(ll a, int b, ll p) {
    ll r = 1;
    for (; b; b >>= 1, a = a * a % p) if (b & 1) r = r * a % p;
    return r;
}

signed main() {
    int n = rr, inv = qpow(n, MOD - 2, MOD);
    ll r = 0, p = inv; while (n--)
        r = (r + rr * p) % MOD, p = (p + p * inv) % MOD;
    printf("%lld\n", r);
    return 0;
}
```

---

### 题解 14：[ABC326E] Revenge of ... 题解

- 作者：lottle1212（UID 765958）
- 发布时间：2023-10-29 19:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p9xvnxja

# [Revenge of "The Salary of AtCoder Inc."](https://www.luogu.com.cn/problem/AT_abc326_e) 题解

## 题目大意

有一个色子，且有一个变量 $x$，$x$ 最初为 $0$。

每一次投色子，得数 $y$ 等概率从 $1 \leq y \leq n$ 中选择。

此时，若 $y \leq x$，终止操作；否则，将分数加上 $A_y$，且将 $x = y$。

要求输出分数和的期望对 $998244353$ 取模的结果。

## 解题思路

我们很容易想到一种 $O(n ^ 2)$ 的做法，即对于每一个位置，加上其之后的所有位置的答案乘上选择到他的概率。即： $dp_i = a_i + \sum_{j = i + 1}^{n} dp_j \times \frac{1}{n}$。 具体实现从后往前做一遍即可。

观察上式，容易发现原做法可以用后缀和进行优化，如果设 $sum_i$ 表示 $\sum_{j = i + 1}^{n} dp_j$，则 $dp_i = a_i + sum_{i + 1} \times \frac{1}{n}$，而 $sum_i = dp_i + sum_{i + 1}$。

[具体实现](https://atcoder.jp/contests/abc326/submissions/47024435) 时可以省略 $sum$ 数组，直接用 $dp$ 数组进行后缀亦可。

---

### 题解 15：ABC326E 题解

- 作者：Hooch（UID 377787）
- 发布时间：2023-10-31 21:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mhf9g9x9

赛时写了一种复杂的做法，看完官方题解之后发现我是小丑。。

### 做法 #1

这是官方题解的做法。

根据期望的可加性，我们设 $p_i$ 为 $A_i$ 出现的概率。答案为 $\sum\limits_{i = 1} p_i \times A_i$。

考虑求出 $p_i$，我们有：

$$p_i=\frac{1}{n}\sum\limits_{j = 0}^{i - 1} p_j$$

转移的意义是从 $j$ 有 $1 \over n$ 的概率扔骰子扔到 $i$。

然后代码两行就可以写完。

### 做法 #2

这是我的赛时做法。

考虑答案可以是所有状态的权值乘上概率。

可以用一个 $n$ 位二进制数 $state$ 来表示一种情况，$state$ 的第 $i$ 位为 $1$ 表示这个状态的某一时刻，骰子的点数为 $i$。那么这种情况出现的概率是 $\left(\frac{1}{n}\right)^\textrm{popcount(state)} \times \frac{x}{n}$，其中 $\textrm{popcount}(state)$ 表示 $state$ 二进制下 $1$ 的个数，$x$ 表示 $state$ 中最后一个 $1$ 的位置。

于是考虑 dp，$f_i$ 表示最后一个 $1$ 在 $i$ 的所有状态的期望，那么列出状态转移方程：

$$
f_{i} = \sum\limits_{j = 0}^{i - 1} \left( f_{j} \times \frac{1}{n} + a_i \times S(j) \right)
$$

答案是 $\sum\limits_{i = 1}^n f_{i} \times \left(\frac{i}{n}\right)$。

上面的 $S(j)$ 的值是：对于所有最后一个 $1$ 在 $j$ 的状态 $state$，$S(j)=\sum\limits_{state}\left(\frac{1}{n}\right)^\textrm{popcount(state) + 1}$。

发现 $a_i$ 与 $f_j$ 可以分开计算。

于是重新列出方程：

$$
f_{i} = \left(\frac{\sum\limits_{j = 0}^{i - 1}f_j}{n}\right) + \sum\limits_{state = 0}^{2^{i - 1}} \left(\frac{1}{n}\right)^{\textrm{popcount}(state)} \times a_i
$$

考虑优化后面的那坨式子，于是枚举 $\textrm{popcount}(state)$，设为 $d$，现在就是求 $\textrm{popcount}(state)=d$ 的 $state$ 的数量。相当于在 $i - 1$ 个位置中选 $d$ 个位置放 $1$，其余放 $0$，方案数为 $\binom{i - 1}{d}$。

于是方程：

$$
\begin{aligned}
f_{i} &= \left(\frac{\sum\limits_{j = 0}^{i - 1}f_j}{n}\right) + \sum\limits_{d = 0}^{i - 1} \binom{i - 1}{d} \times \left(\frac{1}{n}\right)^{d + 1} \times a_i\\
&= \frac{1}{n} \times \left( \sum\limits_{j = 0}^{i - 1} f_j + \sum\limits_{d = 0}^{i - 1} \binom{i - 1}{d} \times \left(\frac{1}{n}\right)^{d} \times a_i\right)
\end{aligned}
$$

可以发现转换出来的式子就可以计算了，前面的东西可以用前缀和优化，后面的东西可以用二项式定理。

复杂度 $O(n \log n)$。

code:

```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
#define int i64
const int mod = 998244353;
int power(int a, int b) {
	int res = 1;
	for (; b; b >>= 1, (a *= a) %= mod) {
		if (b & 1) {
			(res *= a) %= mod;
		}
	}
	return res;
}
int inv(int x) {return power(x, mod - 2);}
signed main(void) {
	int n; cin >> n;
	vector <int> a(n + 1);
	for (int i = 1; i <= n; ++i) {
		cin >> a[i];
	}
	vector <int> f(n + 1);
	f[0] = 0;
	int sum = 0, ans = 0;
	for (int i = 1; i <= n; ++i) {
		(sum += f[i - 1]) %= mod;
		f[i] = (sum * inv(n) % mod + power(inv(n) + 1, i - 1) * inv(n) % mod * a[i] % mod) % mod;
		(ans += (f[i] * i % mod * inv(n) % mod)) %= mod;
	}
	cout << ans << '\n';
}
```

---

