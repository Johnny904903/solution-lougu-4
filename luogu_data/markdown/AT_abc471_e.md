# AT_abc471_e [ABC471E] Sum of Square of Sum

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 组合数学, 逆元
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc471_e

## 题目描述

现有编号为 $1$ 到 $N$ 的 $N$ 个球，第 $i$ 个球上面写着一个整数 $A_i$。

现在从这 $N$ 个球中选取若干个球，其得分定义为所选球上的数字之和的平方。

$N$ 个球里恰好选取 $K$ 个球有 $\binom{N}{K}$ 种方案，请计算每一种方案的答案的总和，结果对 $998244353$ 取模。

## 输入格式

第一行两个整数 $N,K$。

第二行 $N$ 个整数 $A_1,A_2,A_3,\cdots,A_N$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 2
1 10 100
```

### 样例输出 #1

```text
22422
```

### 样例输入 #2

```text
5 2
10 10 20 20 20
```

### 样例输出 #2

```text
10600
```

### 样例输入 #3

```text
2 1
998244353 998244353
```

### 样例输出 #3

```text
0
```

## 提示

### 样例解释一

从 $3$ 个球中选取 $2$ 个球的方案总共有 $3$ 种。

- 选取球 $1,2$ 时，得分为 $(1+10)^2=121$。

- 选取球 $1,3$ 时，得分为 $(1+100)^2=10201$。

- 选取球 $2,3$ 时，得分为 $(10+100)^2=12100$。

所求答案为得分之和：$121+10201+12100=22422$。

### 样例解释二

多个球上可能写着相同的数。

### 样例解释三

请输出对 $998244353$ 取模后的结果。

### 数据范围

- $1 \le K \le N \le 2 \times 10^5$
- $1 \le A_i \le 10^9$
- 输入均为整数

## 题解（共 25 篇，已抓取 25 篇）

### 题解 1：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-08-16 08:19
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/ykzd0pyc

非常水题，为什么是 E。

拆一下贡献，不难发现 

$$\left( \sum_{i=1}^{K} x_i \right)^2=\sum_{i=1}^{K} x_i^2+2\sum_{i=1}^{K}\sum_{j=i+1}^{K} x_ix_j$$

所以我们可以对每个 $x_i^2$ 和 $x_ix_j(i<j)$ 单独计算贡献。

对于一个 $x_i^2$，有 $\binom{N-1}{K-1}$ 种选数方法使其出现。

对于一个 $x_ix_j$，有 $\binom{N-2}{K-2}$ 种选数方法使其出现。

综上答案为

$$\binom{N-1}{K-1}\sum_{i=1}^{N} x_i^2+2\binom{N-2}{K-2}\sum_{i=1}^{N}\sum_{j=i+1}^{N} x_ix_j$$

你问我 $2\sum_{i=1}^{N}\sum_{j=i+1}^{N} x_ix_j$ 怎么算？可以直接 $\left( \sum_{i=1}^{N} x_i \right)^2-\sum_{i=1}^{N} x_i^2$。

时间复杂度 $O(N)$。

[Submisson](https://atcoder.jp/contests/abc471/submissions/78405161)

---

### 题解 2：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-16 08:09
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/4ddpaerp

update：修改了笔误。
***

非常简单。思维难度橙左右。

拆贡献 $(a+b+c+\cdots)^2=a^2+b^2+c^2+\cdots+a(b+c+\cdots)+b(a+c+\cdots)$。

考虑钦定 $i$ 必须选。对于 $a_i^2$ 部分，那么剩下还要选择 $\displaystyle \binom {n-1}{k-1}$ 个。贡献 $\displaystyle a_i^2\binom{n-1}{k-1}$。还有 $a_i\cdot o$ 部分。

考虑 $f_i$ 表示除了 $i$ 之外选择在 $n-1$ 个里面选择 $k-1$ 个的 $a_i$ 和。那么还是钦定 $j$ 选择，那么就是 $a_j\displaystyle \binom{n-2}{k-2}$。也就是 $f_i=\displaystyle \sum_{\substack{j=1\\j\neq i}}^{n}a_j\binom{n-2}{k-2}=\sum_{j=1}^na_j\binom{n-2}{k-2}-a_i\binom{n-2}{k-2}$ 很好计算。

那么 $o =f_i$。

直接计算即可。


复杂度 $O(n\log n)$。也可以使用预处理阶乘逆元做到线性。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=2e5+10,mod=998244353;
int a[maxn],fac[maxn],out[maxn],g[maxn];//out 就是 f
void init(){
    fac[0]=1;
    for(int i=1;i<maxn;i++){
        fac[i]=fac[i-1]*i%mod;
    }
}
int qpow(int a,int b){
    if(b==0)return 1;
    if(b==1)return a;
    int h=qpow(a,b>>1);
    return h*h%mod*(b&1?a:1)%mod;
}
int binom(int a,int b){
    return fac[a]*qpow(fac[b],mod-2)%mod*qpow(fac[a-b],mod-2)%mod;
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int n,k;
    cin>>n>>k;
    for(int i=1;i<=n;i++)cin>>a[i];
    int sum=0;
    init();
    //sum^2=a[i]^2 * 
    int mt=0;
    for(int i=1;i<=n;i++){
        g[i]=a[i]*binom(n-2,k-2)%mod;
        mt+=g[i];
        mt%=mod;
    }
    for(int i=1;i<=n;i++){
        out[i]=(mt+mod-g[i])%mod;
    }
    for(int i=1;i<=n;i++){
        sum+=a[i]*a[i]%mod*binom(n-1,k-1)%mod+a[i]*out[i]%mod;
        sum%=mod;
    }
    cout<<sum<<endl;
    return 0;
}
```

---

### 题解 3：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：LovevoL（UID 1477642）
- 发布时间：2026-08-16 08:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zgo1mf2d

~~E 题咋这么水~~

# Solution

首先有式子：

$$
  {\left(\sum_{i=1}^n a_i\right)}^2 =\sum_{i=1}^n a_{i}^2+\sum_{i=1}^n \sum_{j=i+1}^n 2a_ia_j
$$

用类似拆贡献的计算方法，考虑每个 ${a_i}^2$ 和 ${2a_ia_j}$ 被计算了多少次：

- 对于前者，钦定 $a_i$ 一定被选，则剩下 $\binom{N-1}{K-1}$ 种方案，所以每个 ${a_i}^2$ 被计算了 $\binom{N-1}{K-1}$ 次，贡献为 $\sum_{i=1}^n \binom{N-1}{K-1}{a_i}^2$。
- 对于后者，钦定 $a_j,a_i$ 都一定被选，则剩下 $\binom{N-2}{K-2}$ 种方案，所以每个 $2a_ia_j$ 被计算了 $\binom{N-2}{K-2}$ 次，贡献为 $\sum_{i=1}^n \sum_{j=i+1}^n \binom{N-2}{K-2} 2a_ia_j$。


对于后者的计算，先用 ${(\sum_{i=1}^n a_i)}^2-\sum_{i=1}^n {a_i}^2$ 求出 $\sum_{i=1}^n \sum_{j=i+1}^n 2a_ia_j$，再整体乘上系数即可。

# Code

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long 
#define YUANSHEN ios_base::sync_with_stdio(0);
#define QIDONG cin.tie(0);
#define inf 1e18
#define endl '\n'
#define mod 998244353
#define frein freopen(".in","r",stdin);
#define freout freopen(".out","w",stdout);
using namespace std;
const int maxn=1e6+10;

int n,a[maxn],fac[maxn],inv[maxn],k,ans=0; int sum=0,s=0;

int qpow(int a,int x){
	int res=1;
	for(;x;x>>=1,a=(a*a)%mod)if(x&1)res=(res*a)%mod;
	return res;
}

void init(){
	fac[0]=inv[0]=1;
	for(int i=1;i<=n;i++)fac[i]=fac[i-1]*i%mod;
	inv[n]=qpow(fac[n],mod-2);
	for(int i=n-1;i;i--)inv[i]=inv[i+1]*(i+1)%mod;
}

int C(int n,int m){return fac[n]*inv[n-m]%mod*inv[m]%mod;}

signed main(){
	YUANSHEN QIDONG
//	frein freout
	cin>>n>>k; init();
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++)sum=(sum+a[i])%mod,s=(s+a[i]*a[i]%mod)%mod;
	(ans+=s*C(n-1,k-1)%mod)%=mod;
	if(k>1)sum=sum*sum%mod,sum=(sum-s+mod)%mod,(ans+=C(n-2,k-2)*sum%mod)%=mod;
	cout<<ans%mod;
	return 0;
}
```

---

### 题解 4：ABC471E

- 作者：Damon77（UID 981592）
- 发布时间：2026-08-16 10:02
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/q5kxq0ut

# 前言

本题解使用折叠框写法，适合希望部分独立思考的读者。

文中 $A_i$ 会写成 $a_i$。

# 思路

:::info[Hint 1—— 展开]
考虑展开 $(a_1+a_2+\cdots +a_k)^2$。

展开后我们发现形式是 $\sum_{i=1}^k a_i^2+2\sum_{1\le i<j\le k} a_i a_j$

也就是各项平方和加上所有**不同**两项乘积的 $2$ 倍。
:::

:::info[Hint 2—— 贡献计算]
分别考虑展开后的两部分。

考虑每一个 $a_i$ 最终会产生多少贡献，按照前文展开后的形式，分为两部分考虑。

- $a_i^2$：只需要选择的某个区间含有 $a_i$，其他位置随意选择即可，所以对于 $\binom{n-1}{k-1}$ 种选择有贡献。

- $a_i\cdot a_j$：这一部分需要某个区间同时含有两个元素，其他位置随意选择，所以对于 $\binom{n-2}{k-2}$ 种选择有贡献。
:::

:::info[Hint 3—— 加速计算]
第一部分总共仅需 $O(n)$，对于第二部分的计算，我们可以对于同一个 $a_i$ 直接计算完所有 $a_j$ 与其能产生的贡献，这里可以记录 $\sum_{j=1}^n a_j$，然后再减去 $a_i$ 快速计算。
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
const ll inf=1e12;
const ll mod=998244353;

inline ll lowbit(ll x){
    return x&(-x);
}
ll n,k;
ll a[N];
ll ans=0;
inline ll qpow(ll a,ll b){
    ll ans=1;
    while(b){
        if(b&1){
            ans*=a;
            ans%=mod;
        }
        a*=a;
        a%=mod;
        b>>=1;
    }
    return ans;
}
ll fac[N],inv[N];
inline ll C(ll n,ll m){
    if(n<m||n<0||m<0) return 0;
    ll res=fac[n];
    res*=inv[m];res%=mod;
    res*=inv[n-m];
    res%=mod;
    return res;
}
int main(){
    //ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>k;
    ll sm=0;
    fac[0]=1;
    for(int i=1;i<=n;i++){
        fac[i]=fac[i-1]*i;
        fac[i]%=mod;
    }
    inv[n]=qpow(fac[n],mod-2);
    for(int i=n-1;i>=0;i--){
        inv[i]=inv[i+1]*(i+1);
        inv[i]%=mod;
    }
    for(int i=1;i<=n;i++){
        cin>>a[i];
        sm+=a[i];
        sm%=mod;
    }
    for(int i=1;i<=n;i++){
        ll tmp1=a[i]*a[i];tmp1%=mod;
        ans+=tmp1*C(n-1,k-1);
        ans%=mod;
        tmp1=a[i]*(sm+mod-a[i]);tmp1%=mod;
        ans+=tmp1*C(n-2,k-2);
        ans%=mod;
    }
    cout<<ans<<'\n';
    return 0;
} 
```
:::

---

### 题解 5：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：shieldsun（UID 1126200）
- 发布时间：2026-08-16 08:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7i25fwtv

非常简单的拆贡献。

由于 $(x_1+x_2+\cdots +x_n)^2=x_1\times(x_1+x_2+\cdots +x_n)+x_2\times(x_1+x_2+\cdots +x_n)+\cdots+x_n\times(x_1+x_2+\cdots +x_n)$。

所以我们考虑对于每个 $i$，计算选它的所有情况的总贡献。由于上式，很明显贡献为 $x_i\times(k\times x_i+z\times(\sum \limits_{j=1}^{n} x_j-x_i))$。

此时我们再来算 $k$ 和 $z$ 的值。

很明显，$k=\binom{n-1}{k-1}$，$z=\binom{n-2}{k-2}$。

代码见下，记得及时取模。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
#define int long long
int n,k,a[N],ans,jc[N];
const int mod=998244353;
int ksm(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=(res*a)%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int C(int n,int m){
	return (jc[n]*ksm(jc[m],mod-2)%mod*ksm(jc[n-m],mod-2))%mod;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k;
	jc[0]=1;
	for(int i=1;i<=n;++i){
		jc[i]=(jc[i-1]*i)%mod;
	}
	int sum=0;
	for(int i=1;i<=n;++i){
		cin>>a[i];
		sum+=a[i];
	}
	sum%=mod;
	for(int i=1;i<=n;++i){
		ans=((ans+(sum-a[i]+mod)*a[i]%mod*C(n-2,k-2)%mod)%mod+C(n-1,k-1)*a[i]%mod*a[i]%mod)%mod;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 6：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-08-16 08:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zpfhv3ls

组合数学基础题。

题目要求求如下状物：

$$\left(\sum_{x\in S}x\right)^2$$

这个式子乍一看不好做，考虑拆开，把里面的每一项 $x$ 展开两两相乘得到：

$$\begin{aligned}\sum_{x\in S}\sum_{y\in S}xy\end{aligned}$$

为了处理方便，将 $x=y$ 的部分分开考虑：

$$\begin{aligned}\sum_{x\in S}\sum_{y\in S\land y\neq x}xy+\sum_{x\in S}x^2\end{aligned}$$

前面一半的式子直接做是 $O(n^2)$ 的，为了加速计算，记 $k=\sum_{x\in S}x$，然后代回去得到：

$$\begin{aligned}&\sum_{x\in S}x\sum_{y\in S\land y\neq x}y+\sum_{x\in S}x^2\\=&\sum_{x\in S}x(k-x)+\sum_{x\in S}x^2\end{aligned}$$

那么对于选取的单个序列的计算已经被化简到了足够简单的形式。接着我们考虑组合计数，两边各有多少种情况？

左边一半，是要求满足 $x, y$ 都被选择，那么其余的 $k-2$ 个可以在剩下的 $n-2$ 个数字中选择，方案数是 $\binom{n-2}{k-2}$。右边一半，只需要 $x$ 被选择，其余 $n-1$ 个数中任意选出 $k-1$ 个数，那么方案数是 $\binom{n-1}{k-1}$。

整合一下（$k$ 为全序列之和），答案为：

$$\binom{n-2}{k-2}\sum^{N}_{i=1}A_i(K-A_i)+\binom{n-1}{k-1}\sum^{N}_{i=1}A_i^2$$

代码很好写了。

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;

const int N = 2e5 + 5;
const int MOD = 998244353;
int n, k, a[N], sa, jc[N], ivjc[N], ans;

int qpow(int x, int b = MOD - 2) {
	int res = 1;
	for(; b; b >>= 1, x = (x * x) % MOD) if(b & 1) res = res * x % MOD;
	return res;
}

void init() {
	jc[0] = ivjc[0] = 1;
	for(int i = 1; i <= n; i ++ ) {
		jc[i] = jc[i - 1] * i % MOD;
		ivjc[i] = qpow(jc[i]);
	}
}

int C(int n, int m) {
	if(n < m) return 0;
	return jc[n] * ivjc[n - m] % MOD * ivjc[m] % MOD;
}

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> k;
	init();
	for(int i = 1; i <= n; i ++ ) cin >> a[i], sa = (sa + a[i]) % MOD;
	for(int i = 1; i <= n; i ++ ) {
		ans += a[i] * a[i] % MOD * C(n - 1, k - 1) % MOD;
	}
	for(int i = 1; i <= n; i ++ ) {
		ans += a[i] * (sa - a[i] + MOD) % MOD * C(n - 2, k - 2) % MOD;
	}
	cout << ans % MOD << endl;
	return 0;
}
```

---

### 题解 7：AT_abc471_e 题解

- 作者：albertting（UID 1024213）
- 发布时间：2026-08-15 22:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/qpu344vu

和官解不太一样的推导~

但是也肥肠简单呢~

### 推导

每个元素拆贡献的想法是自然的。

首先我们知道和的平方的展开主要分为平方部分和二倍乘积部分。

对于平方部分容易发现在所有情况中，这个元素会被选 $C_{n-1}^{k-1}$ 次，于是在平方部分产生 $\sum\limits_{i=1}^nC_{n-1}^{k-1}\cdot a_i^2$ 的总贡献。

对于二倍乘积部分，我们发现每个数都和别的所有数产生两次“无向”的配对乘积，于是可以拆成两个方向分别算一次（防止重复），这部分的贡献就是 $\sum\limits_{i=1}^n\sum\limits_{j=1,j\ne i}^nC_{n-2}^{k-2}\cdot a_i\cdot a_j$。其中，$C_{n-2}^{k-2}$ 是指定元素 $j$ 和 $i$ 会一起被选多少次。

然后我们把这个式子化一下：

$$
\sum\limits_{i=1}^n\sum\limits_{j=1,j\ne i}^nC_{n-2}^{k-2}\cdot a_i\cdot a_j=\sum\limits_{i=1}^n(\sum\limits_{j=1,j\ne i}^nC_{n-2}^{k-2}\cdot a_j)\cdot a_i
$$

发现可以把里面的部分变成：

$$
\sum\limits_{\textcolor{red}{j=1}}^nC_{n-2}^{k-2}\cdot a_j-C_{n-2}^{k-2}\cdot a_i
$$

于是前面的部分可以预处理，后面的部分容易计算，至此这道题就做完了。

### Code

```cpp
// Author: albertting
// Time: 2026/08/15 20:17:26
#include <bits/stdc++.h>
#define __Made return
#define in 0
#define China__ ;
#define ll long long
#define ld long double
#define lll __int128
#define pb push_back
#define uset unordered_set
#define umap unordered_map
using namespace std;

const ll P = 998244353;
ll fact[200005], inv[200005];

ll qpow(ll a, ll b) {
    if(b == 0) return 1;
    ll res = qpow(a, b >> 1);
    res = res * res % P;
    if(b & 1) res = res * a % P;
    return res;
}

ll C(ll n, ll m) {
    if(n < 0 || m < 0) return 0;
    return fact[n] * inv[m] % P * inv[n - m] % P;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);
    
    fact[0] = inv[0] = 1;
    for(ll i = 1; i <= 200000; i++) {
        fact[i] = fact[i - 1] * i % P;
        inv[i] = qpow(fact[i], P - 2);
    }
    ll k, n;
    cin >> n >> k;
    ll p = C(n - 1, k - 1), q = C(n - 2, k - 2);
    vector<ll> a(n + 1);
    ll sum = 0;
    for(int i = 1; i <= n; i++) {
        cin >> a[i];
        sum = (sum + q * a[i] % P) % P;
    }
    ll ans = 0;
    for(int i = 1; i <= n; i++) {
        ans = (ans + p * a[i] % P * a[i] % P) % P;
        ans = (ans + (sum - q * a[i] % P + P) % P * a[i] % P) % P;
    }
    cout << ans;
    __Made in China__
}

```

### 后记

其实推出来的一坨东西和官解是等价的 ~~，读者自证不难。~~

---

### 题解 8：ABC471_E Sum of Square of Sum 题解

- 作者：xianggua154（UID 1462028）
- 发布时间：2026-08-15 21:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nfjzkjgk

蒟蒻第一次场切 $E$ 题，于是写下了这篇题解。

宣传一波[博客](https://www.cnblogs.com/xianggua154/p/22498383)。

## 思路

我们要选一个长度为 $k$ 的序列，求序列和的平方。

有一个公式：

$$(\sum a_i)^2=\sum a_i^2+2 \times \sum_{i=1}^n \sum_{j=i+1}^n \ a_i \times a_j$$

于是，我们只需要算出 $a_i^2$ 和 $a_i \times a_j$ 出现的次数，然后全部相加就行了。

假设我们定下了序列中的一个数，那么这个序列就有 $C_{n-1}^{k-1}$ 种可能。

同理，如果定下了序列中的两个数，那么这个序列就有 $C_{n-2}^{k-2}$ 种可能。在这里要注意特判 $n=1$ 和 $k=1$ 的情况。

由于计算 $a_i \times a_j$ 还是 $O(n^2)$ 的，所以可以通过前缀和优化，转换成 $a_i \times \sum_{j=i+1}^n a_j$ 的形式。

由于在计算组合数时需要求逆元，代码的时间复杂度 $O(n \log mod)$，其中 $mod$ 是模数。

## 代码

```cpp
#include<bits/stdc++.h>
#define f(i,a,n) for(int i=a;i<=n;i++)
using namespace std;
#define int long long
const int mod=998244353;
int n,k,ans,a[200005];
int fpow(int x,int y){ // 快速幂计算逆元
    int ans=1;
    while(y){
        if(y&1)ans=ans*x%mod;
        y>>=1;
        x=x*x%mod;
    }
    return ans;
}
int C(int n,int m){ // 计算组合数
    int ans=1;
    f(i,1,m)ans=ans*(n-m+i)%mod*fpow(i,mod-2)%mod;
    return ans;
}
signed main(){
    cin>>n>>k;
    f(i,1,n)cin>>a[i];

    int ckn=C(n-1,k-1);
    f(i,1,n)ans+=a[i]*a[i]%mod*ckn%mod,ans%=mod;
    if(k==1||n==1){cout<<ans;return 0;} // 注意特判

    ckn=C(n-2,k-2);
    f(i,1,n)a[i]+=a[i-1],a[i]%=mod; // 前缀和优化
    f(i,1,n)ans+=ckn*2*(a[i]-a[i-1]+mod)%mod*(a[n]-a[i]+mod)%mod,ans%=mod; // +mod防止负数溢出

    cout<<ans;
    return 0;
}
```

[提交记录](https://atcoder.jp/contests/abc471/submissions/78429789)

---

### 题解 9：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：_Wild_pointer_（UID 1073741）
- 发布时间：2026-08-16 10:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0w5uf893

虽然这道题出的很好，但是珂朵莉不喜欢吃罚时。  
首先算和平方有点麻烦，但是珂朵莉丢给你一个公式：
$$(\sum\limits_{i=1}^{n} a_i)^2=\sum\limits_{i=1}^{n}\sum\limits_{j=1}^{n} a_ia_j=\sum\limits_{i=1}^{n}a_i^2+2\sum\limits_{i=1}^{n}\sum\limits_{j=1}^{i-1}a_ia_j$$
接下来我们就可以开心使用贡献法了，感谢珂朵莉。  
首先我们可以得到，对于每一个元素 $a_i$，在每个包含 $a_i$ 的组合里都会贡献一个 $a_i^2$，一共就是贡献了 $\binom{n-1}{k-1}$ 次。  
接下来计算交叉项的贡献（只有 $k>1$ 时要算这个）。  
我们固定一对 $i,j$，可以得出结论：有 $\binom{n-2}{k-2}$ 个组合包含这对 $i,j$，所以交叉项总贡献就是 $2 \times \binom{n-2}{k-2}\sum\limits_{i=1}^{n}\sum\limits_{j=1}^{i-1}a_ia_j$。  
随后我们注意到有
$$\sum\limits_{i=1}^{n}\sum\limits_{j=1}^{i-1}a_ia_j=\dfrac{(\sum\limits_{i=1}^{n} a_i)^2-\sum\limits_{i=1}^{n}a_i^2}{2}$$
至此本题做完，最终答案是 $\binom{n-1}{k-1}\sum\limits_{i=1}^{n}a_i^2+\binom{n-2}{k-2}[(\sum\limits_{i=1}^{n} a_i)^2-\sum\limits_{i=1}^{n}a_i^2]$。

我的代码时间复杂度是 $O(n\log P)$，瓶颈在于求逆元，用递推求逆元可以降到 $O(n)$。  
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005,p=998244353;
int n,k;
int a[N];
int inv[N],fac[N],finv[N];
int qp(int a,int b=998244351){
	int res=1;
	while(b){
		if(b&1){
			res*=a;
			res%=p;
		}
		a=a*a%p;
		b>>=1;
	}
	return res;
}
void init(){
	fac[0]=finv[0]=1;
	for(int i=1;i<=n;i++){
		inv[i]=qp(i);
		fac[i]=fac[i-1]*i%p;
		finv[i]=finv[i-1]*inv[i]%p;
	}
}
int c(int n,int m){
	return fac[n]*finv[m]%p*finv[n-m]%p;
}
int sum;
int ssq;
signed main(){
	ios::sync_with_stdio(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		sum+=a[i];
		sum%=p;
		ssq+=a[i]*a[i]%p;
		ssq%=p;
	}
	init();
	if(k==1){
		cout<<ssq;
		return 0;
	}
	int ans=0;
	for(int i=1;i<=n;i++){
		ans+=qp(a[i],2)*c(n-1,k-1)%p;
		ans%=p;
	}
	sum=(sum*sum%p-ssq+p)%p;
	ans+=sum*c(n-2,k-2)%p;
	ans%=p;
	cout<<ans;
	return 0;
}
```

---

### 题解 10：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：_Fireflies_（UID 918478）
- 发布时间：2026-08-16 09:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zfo20gds

ABCDEF，$\color{gold}\text{perf 2058},\color{green} +196$。

应该是很经典的式子题了。

$$\because (\sum_{i \in S} a_i)^2 = \sum_{i\in S} a_i^2 + 2 \sum_{\substack {i<j \\ i,j \in S}} a_ia_j$$

$$\therefore ANS=\sum_{S,|S|=k} \sum_{i \in S} a_i^2 + \sum_{S,|S|=k} \sum_{\substack {i<j \\ i,j \in S}} a_ia_j$$

$$= C_{k-1}^{n-1} \sum_{i=1}^n a_i^2 + 2 C_{k-2}^{n-2} \sum_{1 \le i < j \le n} a_ia_j$$

$$= C_{k-1}^{n-1} \sum_{i=1}^n a_i^2 + C_{k-2}^{n-2} [(\sum_{i=1}^n a_i)^2 -  \sum_{i=1}^n a_i^2]$$

到这里就可以 $O(n)$ 直接算了，代码也没什么细节，不放了。

---

### 题解 11：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：Bestart（UID 1062290）
- 发布时间：2026-08-16 08:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/32nyboy4

取模一定要规范。

---

考虑把每个数贡献拆开算，对于每个数，计算有多少方案能够统计到它。

因为答案求的是选出的 $K$ 个球价值和的平方，所以还需要拆一下式子。

记 $B_i$ 表示选出来的球中第 $i$ 个球的价值。

$$
\left(\sum_{i=1}^K B_i\right)^2=\sum_{i=1}^K {B_i}^2 + 2\sum_{i<j}B_iB_j
$$

前面的贡献可以拆成每个数对方案的贡献，得到：

$$
\sum_{i=1}^N {A_i}^2\binom{N-1}{K-1}
$$

后面的式子转化一下，变成：

$$
2\sum_{i<j}B_iB_j=\sum_{i=1}^K B_i\sum_{j\neq i} B_j
$$

此时每个数对 $(A_i,A_j)$ 能贡献到的方案数为 $\binom{N-2}{K-2}$，因为 $B_i$ 也是需要选择的。

也就是说：

$$
\sum_B\sum_{i=1}^K B_i\sum_{j\neq i} B_j=\sum_{i=1}^N A_i\sum_{j\neq i}A_j\binom{N-2}{K-2}
$$

其中 $\binom{N-2}{K-2}$ 为常数，而 $\sum_{j\neq i} A_j$ 可以用整个序列的和差掉 $A_i$ 得到。

于是代码就很好写了。

:::info[压行代码]

```cpp
#include <bits/stdc++.h>
using namespace std ;
using ll    = long long ;
const size_t MN = 1e6 + 10 ;
inline int qpow (ll a , ll b = mod-2 , int p = mod) 
{
	int res = 1 ;
	while(b) 
	{
		if(b&1)  res = 1ll * res * a % p ;
		a = 1ll * a * a % p , b >>= 1 ;
	}
	return res ;
}
int ji[MN] , nji[MN] , sji[MN] , nsji[MN] ;
inline void init (int n = MN-1) 
{
	ji[0] = nji[0] = sji[0] = nsji[0] = 1 ;
	for(int i = 1 ; i <= n ; ++ i)  ji[i] = 1ll * ji[i-1] * i % mod ;
	for(int i = 1 ; i <= n ; ++ i)  sji[i] = 1ll * sji[i-1] * ji[i] % mod ;
	nsji[n] = qpow(sji[n]) ;
	for(int i = n ; i >= 1 ; -- i)  nsji[i-1] = 1ll * nsji[i] * ji[i] % mod ;
	for(int i = 1 ; i <= n ; ++ i)  nji[i] = 1ll * nsji[i] * sji[i-1] % mod ;
}
inline int binom (int n , int m) 
{
	if(m < 0 || n < m)  return 0 ;
	return 1ll * ji[n] * nji[m] % mod * nji[n-m] % mod ;
}
int n , k , ans , res , a[MN] ;
signed main()
{
	cin .tie(0) -> sync_with_stdio(0) ;
	init() , cin >> n >> k ;
	for(int i = 1 ; i <= n ; ++ i)  cin >> a[i] ;
	for(int i = 1 ; i <= n ; ++ i)  res = (res+1ll*a[i]*binom(n-2,k-2)%mod)%mod ;
	for(int i = 1 ; i <= n ; ++ i)  ans = (ans+1ll*a[i]*a[i]%mod*binom(n-1,k-1)%mod)%mod ;
	for(int i = 1 ; i <= n ; ++ i)  ans = (ans+1ll*(res+mod-1ll*a[i]%mod*binom(n-2,k-2)%mod)%mod*a[i]%mod)%mod ;
	cout << ans << '\n' ;
	return 0 ;
}
```

:::

:::success[代码]

[AtCoder 提交记录](https://atcoder.jp/contests/abc471/submissions/78423781)。

```cpp
/*

Start Code At 2026/8/15 20:44:22 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, fread_cnt, stdin), p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db    = double ;
using ll    = long long ;
using ldb   = long double ;
using uint  = unsigned int ;
using ull   = unsigned long long ;

#define inline
//#define int long long

mt19937_64 rnd(chrono :: system_clock :: now() .time_since_epoch() .count()) ;
const size_t fread_cnt = 1<<20 ;
const size_t MN = 1e6 + 10 ;
const int mod = 998244353 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template<typename T=int>
inline T read()
{
	T x = 0 ;  bool f = 0 ;  char ch = gc() ;
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	return f ? -x : x ;
}

inline int qpow (ll a , ll b = mod-2 , int p = mod) 
{
	int res = 1 ;
	while(b) 
	{
		if(b&1)  res = 1ll * res * a % p ;
		a = 1ll * a * a % p , b >>= 1 ;
	}
	return res ;
}

int ji[MN] , nji[MN] , sji[MN] , nsji[MN] ;
inline void init (int n = MN-1) 
{
	ji[0] = nji[0] = sji[0] = nsji[0] = 1 ;
	for(int i = 1 ; i <= n ; ++ i)  ji[i] = 1ll * ji[i-1] * i % mod ;
	for(int i = 1 ; i <= n ; ++ i)  sji[i] = 1ll * sji[i-1] * ji[i] % mod ;
	nsji[n] = qpow(sji[n]) ;
	for(int i = n ; i >= 1 ; -- i)  nsji[i-1] = 1ll * nsji[i] * ji[i] % mod ;
	for(int i = 1 ; i <= n ; ++ i)  nji[i] = 1ll * nsji[i] * sji[i-1] % mod ;
}

inline int binom (int n , int m) 
{
	if(m < 0 || n < m)  return 0 ;
	return 1ll * ji[n] * nji[m] % mod * nji[n-m] % mod ;
}

inline int part (int n , int m) {return binom(n-1,m-1) ;}


int n , k , ans , res , a[MN] ;

inline bool solve()
{
	
	init() , cin >> n >> k ;
	for(int i = 1 ; i <= n ; ++ i)  cin >> a[i] ;
	for(int i = 1 ; i <= n ; ++ i)  res = (res+1ll*a[i]*binom(n-2,k-2)%mod)%mod ;
	for(int i = 1 ; i <= n ; ++ i)  ans = (ans+1ll*a[i]*a[i]%mod*binom(n-1,k-1)%mod)%mod ;
	for(int i = 1 ; i <= n ; ++ i)  ans = (ans+1ll*(res+mod-1ll*a[i]%mod*binom(n-2,k-2)%mod)%mod*a[i]%mod)%mod ;
	cout << ans << '\n' ;
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin .tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int t = 0 ;  cin >> t ;  while(t --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}
```

:::

---

### 题解 12：ABC471E

- 作者：wwwidk1234（UID 728483）
- 发布时间：2026-08-15 23:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mrzusfy5

博客园地址：[ABC471](https://www.cnblogs.com/wwwidk1234/p/22498762)

感觉这个 Trick 非常像[联合权值](https://www.luogu.com.cn/problem/P1351)。

题目要求

$$\sum_{|T|=k} \left(\sum_{i\in T} a_i\right)^2$$

首先考虑到一个式子：

$$\left(\sum_{i=1}^{n}a_{i}\right)^2=
\sum_{i=1}^{n}a_i^2+2\sum_{1\le i<j\le n}a_i a_j$$

考虑全部 $\binom nk$ 种情况：

- 每一个 $a_i^2$ 出现的次数为 $\binom{n-1}{k-1}$，因为相当于在 $(a_1+a_2+\cdots+a_i)^2$ 这个括号中固定了 $a_i$，剩下还需要从 $n-1$ 个元素中选择 $k-1$ 个元素；
- 每一个 $a_i a_j$ 出现的次数为 $\binom{n-2}{k-2}$，因为相当于在 $(a_1+a_2+\cdots+a_i+a_j)$ 这个括号中固定了 $a_i$ 和 $a_j$，剩下还需要从 $n-2$ 个元素中选择 $k-2$ 个元素。

所以就可以注意到以下式子：

$$\sum_{|T|=k} \left(\sum_{i\in T} a_i\right)^2 = \binom{n-1}{k-1}{\color{red}\sum_{i=1}^n a_i^2} + 2\binom{n-2}{k-2}{\color{blue}\sum_{1\le i<j\le n} a_i a_j}$$

红色部分显然直接计算，蓝色部分使用一个前缀和即可。

第一次场切 E，纪念一下（

<https://atcoder.jp/contests/abc471/submissions/78430309>

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
constexpr int N=2e5+17;
constexpr int mod=998244353;
int n,k;
ll a[N],f[N],s[N],invf[N];
ll ksm(ll a,ll b)
{
    ll res=1;
    while(b)
    {
        if(b&1) res=res*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
ll getsum(int l,int r)
{
    return (s[r]+mod-s[l-1])%mod;
}
ll C(int n0,int k0)
{
    if(n0<k0) return 0;
    return f[n0]*invf[k0]%mod*invf[n0-k0]%mod;
}
int main()
{
    // freopen("neuvillette.in","r",stdin);
    // freopen("neuvillette.out","w",stdout);
    cin>>n>>k;
    f[0]=invf[0]=1;
    for(int i=1;i<=n+5;i++) f[i]=(f[i-1]*i)%mod;
    for(int i=1;i<=n+5;i++) invf[i]=ksm(f[i],mod-2);
    // cerr<<C(1,0)<<'\n';
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<=n;i++) s[i]=(s[i-1]+a[i])%mod;
    ll ans=0;
    for(int i=1;i<=n;i++) ans=(ans+a[i]*a[i]%mod*C(n-1,k-1)%mod)%mod;
    // cerr<<ans<<'\n';
    for(int i=1;i<n;i++)
    {
        ans=(ans+2*C(n-2,k-2)*getsum(i+1,n)%mod*a[i]%mod)%mod;
        // cerr<<i<<' '<<getsum(i+1,n)<<'\n';
    }
    cout<<ans%mod;
    return 0;
}
/*
- 标题 『E - Sum of Square of Sum』 
- 链接 『https://atcoder.jp/contests/abc471/tasks/abc471_e』
- 时限 『2000 ms』
- 用时 『h min』
- 思路：
考虑(a[1]+a[2]+...+a[n])^2=a[1]^2+a[2]^2+...+a[n]^2 + 2a[1]a[2]+2a[1]a[3]+...+2a[n-1]a[n]
对于每一种组合：
前面那一大坨的平方，a[i]^2出现次数一共有C(n-1,k-1)
后面2a[i]a[j]，一共有C(k,2)项，显然直接暴力O(k^2)不可能，所以考虑拆

注意到
\sum_{|T|=k} \left(\sum_{i\in T} a_i\right)^2 = \binom{n-1}{k-1}\sum_{i=1}^n a_i^2 + 2\binom{n-2}{k-2}\sum_{1\le i<j\le n} a_i a_j

要求这个东西\sum_{1\le i<j\le n} a_i a_j

这不是直接前缀和吗？？？
*/
```

---

### 题解 13：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：Kcjhdsq（UID 812424）
- 发布时间：2026-08-16 08:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n7ak25so

式子题。

首先枚举一下样例。

答案是 $(a_1+a_2)^2+(a_1+a_3)^2+(a_2+a_3)^2$。

拆开后得到 $(2a_1^2+2a_2^2+2a_3^2+4a_1a_2+4a_1a_3+4a_2a_3)$。

然后就强烈感觉要把 $4a_1a_2$ 拆成 $2a_1a_2+2a_1a_2$。

然后将 $2a_1^2+2a_1a_2+2a_1a_3$ 合并。

就有了 $2a_1^2+2a_1(a_2+a_3)$。

通过这一步猜测答案是 $a_i^2$ 和 $sum-a_i$ 分别乘上某个系数相加而得。

然后 $a_1^2$ 的系数比较好知道，是在 $n$ 个中选确定一个，然后在剩下的 $n-1$ 里选 $k-1$ 个方案数。

然后对于 $a_i$ 和 $a_j$ 怎么做，这不就是确定两个数然后在剩下的 $n-2$ 个点里选择 $k-2$ 的方案数。

注意，这里因为是 $a_i$ 时可以统计 $a_j$，$a_j$ 是也可以统计 $a_i$，所以这里没有乘 $2$。

所以答案就是 $ans=\sum^n_{i=1}C^{k-1}_{n-1}\times a_i^2+C^{k-2}_{n-2}\times a_i(sum-a_i)$。

观察到式子中有 $k-2$，如果 $k<2$ 则需要特判，也就是 $k=1$ 的情况，那你直接 $\sum^n_{i=1}a_i^2$。

```
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=2e5+5;
ll jc[N];
ll n,k;
const ll mod=998244353;
ll poww(ll a,ll b){// 费马小定理即快速幂求逆元
	ll an=1;
	while(b){
		if(b&1)an=an*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return an;
}
ll inv[N];
ll sum;
ll a[N];
ll C(ll a,ll b){// 组合数
	return jc[a]*inv[b]%mod*inv[a-b]%mod;
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>k;
	for(ll i=1;i<=n;i++)cin>>a[i];
	if(k==1){// 对于k=的特判
		ll ans=0;
		for(ll i=1;i<=n;i++)ans=(ans+a[i]*a[i]%mod)%mod;
		cout<<ans<<"\n";
		return 0;
	}
	jc[1]=1;
	inv[0]=1;
	for(ll i=2;i<=n;i++)jc[i]=jc[i-1]*i%mod;//预处理阶乘
	for(ll i=1;i<=n;i++)inv[i]=poww(jc[i],mod-2);//预处理逆元
	for(ll i=1;i<=n;i++)sum=(sum+a[i])%mod;//sum
	ll ans=0;
	for(ll i=1;i<=n;i++){
		//记得%mod
		ans=(ans+a[i]*C(n-2,k-2)%mod*((sum-a[i]+mod)%mod)%mod+C(n-1,k-1)*(a[i]*a[i]%mod)%mod)%mod;
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 14：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：W_C_B_H（UID 527300）
- 发布时间：2026-08-16 10:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/52vb7xt3

设一种方案选择了下标 $i_1,i_2,\dots,i_K$，则其得分为 $(\sum_{j=1}^KA_{i_j})^2=(\sum_{j=1}^KA_{i_j}^2)+(\sum_{j=1}^K\sum_{l=j+1}^K2A_{i_j}A_{i_l})$。考虑把拆开后的两部分分开来算贡献：

- 对于前半部分，每个选中了 $A_i$ 的方案都会贡献 $A_i^2$ 的得分，由于选中 $A_i$ 后还要再选 $K-1$ 个元素，这样的方案有 $\binom{N-1}{K-1}$ 种；
- 对于后半部分，每个同时选中了 $A_i,A_j$ 的方案都会贡献 $2A_iA_j$ 的得分（这里钦定 $i<j$），由于选中 $A_i,A_j$ 后还要再选 $K-2$ 个元素，这样的方案有 $\binom{N-2}{K-2}$ 种。

所以答案为：

$$\begin{aligned}
ans&=\sum_{i=1}^N\binom{N-1}{K-1}\cdot A_i^2+\sum_{i=1}^N\sum_{j=i+1}^N\binom{N-2}{K-2}\cdot2A_iA_j\\
&=\sum_{i=1}^N\binom{N-1}{K-1}\cdot A_i^2+\sum_{i=1}^N\binom{N-2}{K-2}\cdot2A_i\cdot\sum_{j=i+1}^NA_j\\
\end{aligned}$$

只需要预处理阶乘、阶乘逆元、$A$ 序列的前缀和即可 $O(n)$ 计算。

[Submission](https://atcoder.jp/contests/abc471/submissions/78450412) & Code：

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 200005, mod = 998244353;
int n, k, a[N], fac[N] = {1}, inv[N], ans = 0;
int qpow(int x, int y) {
    int ret = 1;
    for (; y; y >>= 1) {
        if (y & 1) ret = ret * x % mod;
        x = x * x % mod;
    }
    return ret;
}
int C(int x, int y) {
    if (x < y || y < 0) return 0;
    return fac[x] * inv[y] % mod * inv[x - y] % mod;
}
signed main() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) fac[i] = fac[i - 1] * i % mod;
    inv[n] = qpow(fac[n], mod - 2);
    for (int i = n; i; i--) inv[i - 1] = inv[i] * i % mod;
    for (int i = 1, sum = 0; i <= n; i++) {
        cin >> a[i];
        ans = (ans + C(n - 1, k - 1) * a[i] % mod * a[i] % mod) % mod;
        ans = (ans + C(n - 2, k - 2) * a[i] % mod * sum % mod * 2 % mod) % mod;
        sum = (sum + a[i]) % mod;
    }
    cout << ans << '\n';
    return 0;
}
```

---

### 题解 15：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：Subway_hub（UID 1032797）
- 发布时间：2026-08-16 09:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ituxc7v3

纯数学题。。。

由题意得，设选出的 $k$ 个数集合为 $S$，则可以列出式子：

$$(\sum_{i\in S}{A_i})^2=\sum_{i \in S}{A_i^2}+\sum_{i,j\in S,i\not=j}A_iA_j$$

我们知道，从 $n$ 个数选出 $k$ 个数，且含有指定元素 $i$，则有 $\binom{n-1}{k-1}$ 种情况。

同理，从 $n$ 个数选出 $k$ 个数，且含有指定元素 $i$ 和 $j$，则有 $\binom{n-2}{k-2}$ 种情况。

所以我们可以将上面式子转化为（前面有系数 $2$ 是因为 $i<j$）：

$$\binom{n-1}{k-1}\sum_{i=1}^{n}A_i^2+\binom{n-2}{k-2}\times 2\sum_{1\le i<j \le n}A_iA_j$$

观察后面的式子，根据完全平方公式：

$$2\sum_{1\le i<j \le n}A_iA_j=(\sum_{i=1}^{n}A_i)^2-\sum_{i=1}^{n}A_i^2$$

令 $S_1=\sum_{i=1}^{n}A_i$，$S_2=\sum_{i=1}^{n}A_i^2$，这些预处理，显然答案就非常简单了！

$$Ans = \binom{n-1}{k-1}S_2+\binom{n-2}{k-2}(S_1^2-S_2)$$

这样就做完了（格式化完有点奇怪，但意思就是那个意思）。

```cpp
#include <algorithm>
#include <cmath>
#include <cstring>
#include <functional>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <set>
#include <unordered_map>
#include <vector>

using namespace std;
namespace CZW {
#define endl "\n"
#define vec std::vector
#define pb push_back
#define eb emplace_back
    using ll = long long;
    using ull = unsigned long long;
    using i128 = __int128;
    using lb = long double;
    constexpr ll mod = 998244353, N = 2e5 + 5;
    
    ll fact[N], inv[N];
    ll fpow(ll a, ll b) {
        ll res = 1;
        a %= mod;
        while (b) {
            if (b & 1)
                res = res * a % mod;
            a = a * a % mod;
            b >>= 1;
        }
        return res;
    }
    void init() {
        //      freopen("1.in","r",stdin);
        //      freopen("my.out","w",stdout);
        ios::sync_with_stdio(false);
        cin.tie(nullptr);
        cout.tie(nullptr);
        fact[0] = 1;
        for (int i = 1; i < N; ++i)
            fact[i] = fact[i - 1] * i % mod;
        inv[N - 1] = fpow(fact[N - 1], mod - 2);
        for (int i = N - 2; i >= 0; --i)
            inv[i] = inv[i + 1] * (i + 1) % mod;
    }
    ll C(int n, int k) {
        if (k > n || k < 0)
            return 0;
        return fact[n] * inv[k] % mod * inv[n - k] % mod;
    }
    void Main() {
        int n, k;
        cin >> n >> k;
        vec<ll> a(n + 1, 0);
        ll sum1 = 0, sum2 = 0;
        for (int i = 1; i <= n; ++i)
            cin >> a[i], (sum1 += a[i]) %= mod,
                (sum2 += a[i] * a[i] % mod) %= mod;
        cout << (C(n - 1, k - 1) * sum2 % mod +
                 C(n - 2, k - 2) * ((sum1 * sum1 % mod - sum2) % mod + mod) %
                     mod) %
                    mod;
    }
} // namespace CZW
int main() {
    CZW::init();
    int Test = 1;
    // cin >> Test;
    while (Test--)
        CZW::Main();
    return 0;
}

```

---

### 题解 16：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：ltl0825（UID 901379）
- 发布时间：2026-08-16 09:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mo0bad9q

## 思路：
经典和平方拆开算贡献。  
首先对于二次项：假设当前要算的数字为 $a$，那么先选一下 $a$，剩下还有 $n-1$ 个数，要选 $k-1$ 个数，有 $C_{n-1}^{k-1}$ 种方案。  
对于一次项：注意到一次项本来就有一个 $2$ 的系数，所以可以 $a$ 算 $b$ 一次，$b$ 算 $a$ 一次来计算。  
然后也是一样的，一次项要再选一个 $b$，选 $b$ 后还有 $n-2$ 个数，还要选 $k-2$ 个数，所以 $b$ 在那 $n-1$ 个数中被选的方案为 $C_{n-2}^{k-2}$。所以一次项系数总贡献为：$a_i\sum_{j=1}^n [j\ne i](a_j\times C_{n-2}^{k-2})$。  
然后就做完了。
## 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define IN_ONLINE 0
#define file ""
#define DEBUG "LINE: "<<__LINE__<<" FUNCION: "<<__FUNCTION__<<" INFO: "
using namespace std;
const int mod=998244353;
int fact[200010];
int inv[200010];
int n,m;
int ksm(int x,int y)
{
    int ans=1;
    while(y)
    {
        if(y&1)
        {
            ans=ans*x%mod;
        }
        x=x*x%mod;
        y>>=1;
    }
    return ans;
}
int C(int x,int y)
{
    if(y<0)
    {
        return 0;
    }
    if(x<y)
    {
        return 0;
    }
    return fact[x]*inv[y]%mod*inv[x-y]%mod;
}
int a[200010];
int sum;
signed main()
{
#if IN_ONLINE
    freopen(file".in","r",stdin);
    freopen(file".out","w",stdout);
#endif
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
    }
    fact[0]=1;
    for(int i=1;i<=n;i++)
    {
        fact[i]=fact[i-1]*i%mod;
    }
    inv[n]=ksm(fact[n],mod-2);
    for(int i=n-1;i>=0;i--)
    {
        inv[i]=inv[i+1]*(i+1)%mod;
    }
    for(int i=1;i<=n;i++)
    {
        sum+=C(n-2,m-2)*a[i]%mod;
        sum%=mod;
    }
    int ans=0;
    for(int i=1;i<=n;i++)
    {
        ans+=C(n-1,m-1)*a[i]%mod*a[i];
        ans%=mod;
        ans+=a[i]*(sum-a[i]*C(n-2,m-2)%mod+mod)%mod;
        ans%=mod;
    }
    cout<<ans<<'\n';
    return 0;
}
```

---

### 题解 17：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：__yhz（UID 781428）
- 发布时间：2026-08-16 09:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/buqpwbqh

由于题目要算 $(\sum_{i\in S}a_i)^2$，可以拆成若干 $a_i^2$ 和 $a_ia_j$：
$$\left(\sum_{i\in S}a_i\right)^2=\sum_{i\in S}a_i^2+\sum_{i,j\in S,i\not=j}a_ia_j$$
考虑每个 $a_i^2$ 和 $a_ia_j$ 的贡献次数，分别为 $$\begin{pmatrix}N-1\\K-1\end{pmatrix},\begin{pmatrix}N-2\\K-2\end{pmatrix}$$，所以答案为：
$$\sum_{i=1}^N\begin{pmatrix}N-1\\K-1\end{pmatrix}a_i^2+\sum_{i\not=j}\begin{pmatrix}N-2\\K-2\end{pmatrix}a_ia_j$$
而 $\sum_{i\not=j}a_ia_j=(\sum_{i\in S}a_i)^2-\sum_{i\in S}a_i^2$，所以答案为：
$$\begin{pmatrix}N-1\\K-1\end{pmatrix}\sum_{i=1}^Na_i^2+\begin{pmatrix}N-2\\K-2\end{pmatrix}\left(\left(\sum_{i\in S}a_i\right)^2-\sum_{i\in S}a_i^2\right)$$
记 $u=(\sum_{i=1}^Na_i)^2,v=\sum_{i=1}^Na_i^2$，简化为：
$$\begin{pmatrix}N-1\\K-1\end{pmatrix}v+\begin{pmatrix}N-2\\K-2\end{pmatrix}(u-v)$$
复杂度 $O(N)$ 或 $O(N\log N)$ 都可以通过。
```cpp
const ll _=998244353;
ll n,m,a[200005],u,v,jc[200005],ny[200005];
ll qp(ll a,ll b){a%=_;ll s=1;
	while(b){if(b&1)s=s*a%_;b>>=1,a=a*a%_;}return s;}
ll C(ll x,ll y){return jc[x]*ny[y]%_*ny[x-y]%_;}
int main(){
	jc[0]=ny[0]=1;
	F(i,1,2e5)jc[i]=jc[i-1]*i%_,ny[i]=qp(jc[i],_-2);
	n=rd(),m=rd();
	F(i,1,n)a[i]=rd(),u=(u+a[i]*a[i])%_,v=(v+a[i])%_;
	cout<<(C(n-1,m-1)*u%_+C(n-2,m-2)*(v*v%_-u+_))%_;
	return 0;
}
```

---

### 题解 18：ABC471E题解

- 作者：good163（UID 1236589）
- 发布时间：2026-08-16 09:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x9vyvh0h

对于 $k=1$，此时答案为：
$$
\sum_{i=1}^n a_i^2
$$

对于 $k>1$，我们先考虑 $1$ 种情况的贡献。假设选择的数的下标从小到大依次为 $id_1,id_2,\ldots,id_k$，则这种选择方案的贡献为 $(a_{id_1} + a_{id_2} + \ldots + a_{id_k})^2$。

考虑拆贡献。注意到以下式子：
$$
\begin{aligned}
(\sum_{i=1}^k a_{id_i})^2 &= (\sum_{i=1}^{k-1} a_{id_i}+ a_{id_k})^2 \\
                          &= (\sum_{i=1}^{k-1} a_{id_i})^2 + a_{id_k}^2 + a_{id_k} \times \sum_{i=1}^{k-1} a_{id_i} 
\end{aligned}
$$

通过观察这个式子，我们发现可以拆解贡献为：
$$
\sum_{i=1}^k a_{id_i}^2 + \sum_{i=1}^{k-1} \sum_{j=i+1}^k 2 \times a_{id_i} \times a_{id_j}
$$

观察到这个式子只与单个 $a_i$ 和 一对 $a_i \times a_j$ 有关。考虑继续拆解为单点贡献。对于一个数 $a_i$，它对答案的贡献为 $a_i^2 \times C_{n-1}^{k-1}$，对于一对 $a_i,a_j (i<j)$，贡献为 $2 \times a_i \times a_j \times C_{n-2}^{k-2}$。

因此，我们得到答案为：
$$
\sum_{i=1}^n a_i^2 \times C_{n-1}^{k-1} \times + \sum_{i=1}^{n-1} \sum_{j=i+1}^n 2 \times a_i \times a_j \times C_{n-2}^{k-2}
$$

发现求这个式子的值的时间是 $O(n^2)$ 的，我们希望能更快求解。考虑将第二项进行运用乘法分配律，得到：
$$
\sum_{i=1}^n a_i^2 \times C_{n-1}^{k-1} + \sum_{i=1}^{n-1} 2 \times a_i\times C_{n-2}^{k-2} \times \sum_{j=i+1}^n a_j
$$

我们敏锐的注意到 $\sum_{j=i+1}^n a_j$ 可以提前预处理后缀和，组合数也可以用递推公式预处理，于是我们就可以 $O(n)$ 求解。

代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5;
const int mod=998244353;
ll n,k,fact[N+5],ny[N+5],a[N+5],ans,h[N+5];
void Init()
{
	fact[0]=fact[1]=ny[0]=ny[1]=1;
	for(ll i=2;i<=N;i++) fact[i]=fact[i-1]*i%mod,ny[i]=(mod-mod/i)*ny[mod%i]%mod;
	for(int i=2;i<=N;i++) ny[i]=ny[i-1]*ny[i]%mod;
}
ll C(ll n,ll m)
{
	return (fact[n]*ny[m]%mod)*ny[n-m]%mod;
}
void solve()
{
	Init();
	cin>>n>>k;
	for(int i=1;i<=n;i++) cin>>a[i],ans=ans+a[i]*a[i]%mod,ans%=mod;
	if(k==1){cout<<ans<<'\n';return;
	}
	ans=ans*C(n-1,k-1);
	for(int i=n;i>=1;i--) h[i]=h[i+1]+a[i],h[i]%=mod;
	for(int i=1;i<n;i++)
	{
		ans=ans+(2ll*a[i]*C(n-2,k-2)%mod)*h[i+1]%mod;
		ans%=mod;
	}
	cout<<ans;
}
int main()
{
    ios::sync_with_stdio(0);
	cin.tie(0);
	int _=1;//cin>>_;
	while(_--) solve();
	return 0;
}
```

---

### 题解 19：AT_abc471_e [ABC471E] Sum of Square of Sum 题解

- 作者：freeHackerJava（UID 1049868）
- 发布时间：2026-08-16 08:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fdtxiu05

假设选择的 $K$ 个数的值为 $b_1,b_2,\dots,b_K$，则它的价值为

$$
\left(\sum_{i=1}^Kb_i\right)^2
$$

拆括号，得

$$
\sum_{i=1}^Kb_i^2+2\sum_{1\leq i<j\leq K}b_ib_j
$$

考虑对于两个加数分别求总和。

对于 $\sum_{i=1}^Kb_i^2$，考虑每个数会被选中多少次。选中 $a_p$，即在剩下的 $N-1$ 个数中选剩下的 $K-1$ 个，方案数为 $\binom{N-1}{K-1}$。

对于 $\sum_{1\leq i<j\leq K}b_ib_j$，考虑每个无序对会被选中多少次。这等价于在剩下的 $N-2$ 个数中选剩下的 $K-2$ 个，方案数为 $\binom{N-2}{K-2}$。

于是答案为

$$
\binom{N-1}{K-1}\sum_{i=1}^NA_i^2+2\binom{N-2}{K-2}\sum_{1\leq i<j\leq N}A_iA_j
$$

对于 $\sum_{1\leq i<j\leq N}A_iA_j$，令

$$
S=\sum_{i=1}^NA_i
$$

$$
Q=\sum_{i=1}^NA_i^2
$$

则

$$
\begin{align*}
&2\sum_{1\leq i<j\leq N}A_iA_j \\
=&\sum_{i\neq j}A_iA_j \\
=&\sum_{i\neq j}A_iA_j+\sum_{i=j}A_iA_j-Q \\
=&\sum_{1\leq i,j\leq N}A_iA_j-Q \\
=&\sum_{i=1}^NA_i\sum_{j=1}^NA_j-Q \\
=&S^2-Q
\end{align*}
$$

于是原式化为

$$
\binom{N-1}{K-1}Q+\binom{N-2}{K-2}\bigl(S^2-Q\bigr)
$$

可以线性计算。本题时间复杂度 $O(N)$。

---

### 题解 20：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：CASCwty（UID 761444）
- 发布时间：2026-08-16 08:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/55tze7lj

## sol

首先知道多项完全平方公式：

$$
(\sum\limits_{i=1}^{n}a_i)^2 = \sum\limits_{i=1}^{n}a_i^2 + 2(\sum\limits_{i=1}^{n-1}\sum\limits_{j=i+1}^{n}a_ia_j)
$$

考虑将所有的 $\dbinom{n}{k}$ 种情况全部打开，显然会涵盖所有的 $a_i^2$ 项和 $2a_ia_j$ 项。而且所有 $a_i^2$ 系数相等，而 $2a_ia_j$ 同样系数相等。

于是考虑求出系数。

对于 $a_i^2$ 我们已经知道选出的 $k$ 项一定包含第 $i$ 项，则系数一定是剩余 $n-1$ 项选 $k-1$ 项，即 $\dbinom{n-1}{k-1}$。同理可得所有 $a_ia_j$ 系数就是 $2\dbinom{n-2}{k-2}$。

于是可以列式。

$$
\dbinom{n-1}{k-1}\sum\limits_{i=1}^{n} a_i^2 + 2\dbinom{n-2}{k-2}(\sum\limits_{i=1}^{n-1}\sum\limits_{j=i+1}^{n}a_ia_j) 
$$

但是 $a_ia_j$ 依旧不好做，我们发现可以拆分出一个系数为 $\dbinom{n-2}{k-2}$ 的 $n$ 项完全平方和，将答案转变。

$$
ans=\left[\dbinom{n-1}{k-1}-\dbinom{n-2}{k-2}\right]\sum\limits_{i=1}^n a_i^2 + \dbinom{n-2}{k-2}(\sum\limits_{i=1}^n a_i)^2
$$

随便维护都能过，注意开 `long long` 就可以了。

## ac code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N(2e5+5);
int n,k;
ll a[N];
const ll mod(998244353);
ll s1,s2;
ll fac[N],inv[N];
inline ll ksm(ll a,ll b){
    ll res(1);
    for(;b;b>>=1,a=a*a%mod) if(b&1) res=res*a%mod;
    return res;
}
inline void init(){
    fac[0]=1;
    for(int i(1);i<=n;++i) fac[i]=fac[i-1]*i%mod;
    inv[n]=ksm(fac[n],mod-2);
    for(int i(n);i;--i) inv[i-1]=inv[i]*i%mod;
}
inline ll C(int a,int b){
    if(a<b) return 0;
    return fac[a]*inv[b]%mod*inv[a-b]%mod;
}
ll ans(0);
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>k;
    init();
    for(int i(1);i<=n;++i){
        cin>>a[i];
        a[i]%=mod;
        s1=(s1+a[i])%mod;
        s2=(s2+a[i]*a[i]%mod)%mod;
    }
    s1=(s1*s1)%mod;
    ans=C(n-2,k-2)*s1%mod;
    ans=(ans+((C(n-1,k-1)-C(n-2,k-2)+mod)%mod)*s2%mod)%mod;
    cout<<ans;
    return 0;
}
```

---

### 题解 21：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：Leicx（UID 536322）
- 发布时间：2026-08-16 08:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yjluf01g

### 解题思路

对于一个数列 $\{a_n\}$，求 $(\sum \limits_{i = 1}^ {n}a_i) ^ 2$，有：
$$(\sum \limits_{i = 1}^ {n}a_i) ^ 2 = \sum \limits_{i = 1} ^ {n} \sum \limits_{j = 1} ^{n} a_ia_j = \sum \limits_{i = 1} ^ {n} a_i ^ 2 + \sum \limits_{i, j \le n, i \ne j} a_ia_j$$

考虑对每个 $i$ 计算 $\sum a_i ^ 2$ 的贡献，等价于计算包含 $a_i$ 的方案数，钦定 $a_i$ 被选，也就是要在剩下 $n - 1$ 个里面选 $k - 1$ 个数，方案数为 $\binom{n - 1}{k - 1}$，所以总贡献为：
$$\binom{n - 1}{k - 1} \sum \limits_{i = 1} ^ {n} a_i ^ 2$$

考虑对每个 $i, j$ 计算 $\sum a_ia_j$ 的贡献，等价于包含计算 $a_i, a_j$ 的方案数，钦定 $a_i, a_j$ 被选，也就是在剩下 $n - 2$ 个里面选 $k - 2$ 个数，方案数为 $\binom{n - 2}{k - 2}$，所以总贡献为：
$$\binom{n - 2}{k - 2}\sum \limits_{i, j \le n, i \ne j} a_ia_j = \binom{n - 2}{k - 2} ((\sum \limits_{i = 1} ^ {n}a_i) ^ 2 - \sum \limits_{i = 1}{n} a_i ^ 2)$$

因此答案为：

$$\binom{n - 1}{k - 1} \sum \limits_{i = 1} ^ {n} a_i ^ 2 +\binom{n - 2}{k - 2} ((\sum \limits_{i = 1} ^ {n}a_i) ^ 2 - \sum \limits_{i = 1} ^ {n} a_i ^ 2)$$

遍历一遍计算出 $\sum a_i$ 和 $\sum a_i ^ 2$ 即可。

---

### 题解 22：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：dairuize（UID 1214221）
- 发布时间：2026-08-16 08:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sfhtb7tu

## 题目分析
::::info[ $n$ 项和的平方的公式]
$$(a_1 + a_2 + \cdots + a_n)^2 = \sum_{i = 1}^n a_i^2  + 2\sum_{1 \le i < j \le n} a_ia_j$$

怎么证明呢？我们用数学归纳法可以证明。
::::

::::info[Hint 1]
我们先想想，从 $n$ 项中取 $k$ 项求和，所有 $\dbinom{n}{k}$ 种选法的和怎么求。
::::

::::success[Answer 1]
对于每一项 $a_i$，假定选它，那么还有 $\dbinom{n - 1}{k - 1}$ 种选择，因为还有 $k - 1$ 项可以在剩下的 $n - 1$ 项里面选择。

所以答案为
$$\sum_{i = 1}^n \binom{n - 1}{k - 1} a_i$$
::::

::::info[Hint 2]
能否将这个方法扩展到求和的平方？
::::

::::success[Solution]
首先考虑每一项的系数。对于一个 $a_i^2$，系数为 $\dbinom{n - 1}{k - 1}$。对于一个 $a_ia_j$ 系数为 $\dbinom{n - 2}{k - 2}$。

我们把 $n$ 项和的平方的公式换个写法，把第二项的求和符号交换一下。

$$\begin{aligned} (a_1^2 + a_2^2 + \cdots + a_n^2) &= \sum_{i = 1}^n a_i^2 + 2\sum_{i = 1}^n a_i \sum_{j = i + 1}^na_j \\&= \sum_{i = 1}^n a_i^2 + 2\sum_{i = 1}^n a_i (\sum_{j = 1}^na_j - \sum_{j = 1}^ia_j) \end{aligned}$$

这样我们就把它拆成了可以对每一项 $a_i$ 进行计算的公式。

那么代码中我们只用求出 $n$ 项的平方和、$a$ 的前缀和就可以愉快切掉 E 题了。

时间复杂度 $O(n)$。
::::

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;

const int N = 2e5 + 9;
const ll mod = 998244353;
ll fac[N], ifac[N], pre[N];
ll s1, s2, ans;
int a[N];
int n, k;

ll fp(ll a, ll n){
	ll res = 1ll;
	while(n){
		if(n & 1) res = res * a % mod;
		a = a * a % mod;
		n >>= 1;
	}
	return res;
}

ll binom(int n, int m){
	return fac[n] * ifac[n - m] % mod * ifac[m] % mod;
}

int main(){
	cin >> n >> k;
	for(int i = 1; i <= n; i++){
		cin >> a[i];
		(s1 += 1ll * a[i] * a[i] % mod) %= mod;
		pre[i] = (pre[i - 1] + a[i]) % mod;
	}
	fac[0] = 1ll;
	for(int i = 1; i <= n; i++)
		fac[i] = fac[i - 1] * i % mod;
	ifac[n] = fp(fac[n], mod - 2); ifac[0] = 1ll;
	for(int i = n - 1; i > 0; i--)
		ifac[i] = ifac[i + 1] * (i + 1) % mod;

	ans = binom(n - 1, k - 1) * s1 % mod;
	for(int i = 1; i <= n; i++){
		(s2 += a[i] * (pre[n] - pre[i] + mod) % mod) %= mod;
	}
	if(k >= 2) (ans += 2 * binom(n - 2, k - 2) * s2 % mod) %= mod;
	cout << ans;
	return 0;
}
```

---

### 题解 23：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：N1tr0us_Acid（UID 780514）
- 发布时间：2026-08-16 08:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7sfean7y

拆式子好题。


# $\texttt{Solution}$
考虑把平方拆开，令 $S$ 表示我们选的 $k$ 个数的下标集合。则该种选择的贡献为：


$$\sum_{i = 1}^k \left[a_{S_i} \cdot \left(\sum_{j = 1}^k a_{S_j}\right)\right]$$


打括号是为了更清楚展现拆贡献的思路。


现在，我们已经把它拆成了一些乘和一些加了。我们可以枚举每个 $a_i$，并钦定它一定被选在 $k$ 个数中。对于这个 $a_i$，令 $T=\{1,2,3,...,n\}$，它对于答案的贡献形如：


$$\left(\sum_{T' \subseteq \ T, \ |T'| = k} \sum_{i = 1}^k a_{T'_i}\right) \cdot a_i$$


设 $x =\left(\sum_{T' \subseteq \ T, \ |T'| = k} \sum_{i = 1}^k a_{T'_i}\right) $，考虑对于所有的 $j \in [1, n]$，$a_j$ 会被算进 $x$ 几次。


- $j = i$，由于钦定了 $a_i$ 必定在选择的 $k$ 个数中，其他的 $k - 1$ 个数共有 $\binom{n - 1}{k - 1}$ 种情况，对 $x$ 的贡献是 $\binom{n - 1}{k - 1} \cdot a_j$。


- $j \neq i$，这类数是在钦定完 $a_i$ 之外的 $k - 1$ 个数里的，如果该数被选择，其方案数就是剩下 $k - 2$ 个数的选择方案数，即 $\binom{n - 2}{k - 2}$，贡献为 $\binom{n - 2}{k - 2} \cdot a_j$。


所以预处理出 $sum = \sum_{i = 1}^n a_i$ 以及阶乘和逆元即可。


可以选择特判 $k = 1$ 的情况，我直接写在求组合数里了，详见代码。


时间复杂度 $O(n + \log n)$。


# $\texttt{Code}$
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define endl '\n'
int n, k;
const int N = 2e5 + 10, mod = 998244353;
int fac[N], a[N];
int inv[N];
int qpow(int x, int a) {
	int res = 1;
	while (a) {
		if(a & 1) res = res * x % mod;
		x = x * x % mod;
		a >>= 1;
	}
	return res % mod;
}
int sum;
int C(int x, int y) {
	if(y < 0) return 0; //k = 1 的时候 y < 0，直接返回 0。
	return fac[x] * inv[y] % mod * inv[x - y] % mod;
}
signed main(void) {
    ios :: sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> k;
    fac[0] = 1;
    for (int i = 1; i <= n; i ++) cin >> a[i], fac[i] = fac[i - 1] * i % mod, sum = (sum + a[i]) % mod;
    inv[n] = qpow(fac[n], mod - 2);
	for (int i = n - 1; i >= 0; i --) inv[i] = inv[i + 1] * (i + 1) % mod;
    int ans = 0;
    for (int i = 1; i <= n; i ++) {
    	int g = (sum - a[i] + mod) % mod * C(n - 2, k - 2) % mod;
    	ans = (ans + g * a[i] % mod + a[i] * a[i] % mod * C(n - 1, k - 1) % mod) % mod;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 24：题解：AT_abc471_e [ABC471E] Sum of Square of Sum

- 作者：snowQAQ（UID 964469）
- 发布时间：2026-08-16 08:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x5hkyer3

发现将 $a_1,a_2\cdots a_k$ 拆开之后只有两种值，$a_i^2$ 和 $2a_ia_j$。

我们各考虑出现了几次。很显然 $a_i^2$ 出现的次数就是 $\sum_{i=1}^n a_i^2$ 出现的次数，$2a_ia_j$ 出现的次数就是 $\sum_{i=1}^n\sum_{j=i+1}^n a_ia_j$ 出现的次数。

$a_i^2$ 已经选定了，那要从剩下的 $n-1$ 个数里选 $k-1$ 个。所以第一部分答案是 $C_{n-1}^{k-1}\sum_{i=1}^n a_i^2$。

$2a_ia_j$ 已经选定了，那要从剩下 $n-2$ 个数里选 $k-2$ 个。所以第二部分答案是 $C_{n-2}^{k-2}\sum_{i=1}^n\sum_{j=i+1}^n a_ia_j$。

最后考虑怎么算 $\sum_{i=1}^n\sum_{j=i+1}^n a_ia_j$。发现可以转化成 $\sum_{i=1}^na_i\sum_{j=i+1}^n a_j$。后面这个 $\sum_{j=i+1}^n a_j$ 可以用后缀和表示。预处理一下，复杂度 $O(n)$。

---

### 题解 25：ABC471E 贡献法+组合数学

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-08-15 22:50
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/sfcrx6vj

## 背景 ###
作者不会 $\left(\sum_{i=1}^K x_i\right)^2 = \sum_{i=1}^K x_i^2 + 2\sum_{i=1}^K \sum_{j=i+1}^K x_i x_j$……为啥其他人都会呢？

经验不足，都没做过这种类型的题，所以觉得并不是很板……那只能硬试了……

~~传送门不想放了，自己去看。~~
## 正文 ##

::::info[观察]
观察到 $n$ 很大，所以肯定有啥特殊性质。

大家应该都学过代数吧。

我们假设现在 $n$ 为 $4$，数分别是 $a$，$b$，$c$，$d$。

现在我们要在其中每次选 $2$ 个数，计算平方和。

列出式子：
$$
S=(a+b)^2+(a+c)^2+(a+d)^2+(b+c)^2+(b+d)^2+(c+d)^2
$$
暴力展开：
$$
S=3(a^2+b^2+c^2+d^2)+2(ab+ac+ad+bc+bd+cd)
$$

现在我们要在其中每次选 $3$ 个数，计算平方和。

列出式子：
$$
S=(a+b+c)^2+(a+b+d)^2+(a+c+d)^2+(b+c+d)^2
$$
暴力展开：
$$
S=3(a^2+b^2+c^2+d^2)+4(ab+ac+ad+bc+bd+cd)
$$

发现：
- 只有平方项和交叉项。
- 式子[轮换对称](https://baike.baidu.com/item/%E8%BD%AE%E6%8D%A2%E5%BC%8F/5656585?fromtitle=%E8%BD%AE%E6%8D%A2%E5%AF%B9%E7%A7%B0%E5%BC%8F&fromid=613623&fr=aladdin)！

~~为啥要列式才看的出来，不是一眼吗。~~
::::
::::info[分析]
轮换对称说明包含每个数的项数相等，算出每个类型项总量后平均分即可。

平方项系数看着更好算一点，令它为 $bs1$。

观察得 $bs1=\frac{k\binom{n}{k}}{n}$。

交叉项系数令它为 $bs2$，先算出总项数，再减去平方项的总量就是交叉项总量。

观察得 $bs2=\frac{k^2\binom{n}{k}-k\binom{n}{k}}{\binom{n}{2}}$。

要化简也行，但没啥必要，放着好了。
::::
::::info[实现]
最后可能就是交叉项怎么求的问题，注意到可以用前缀和。

$$
S=ab+bc+ca
$$
转换：
$$
S=ab+(a+b)c
$$

最后套一个组合数学就行了。
::::
::::success[AC Code]
```cpp
#include<iostream>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
const int MOD=998244353;
LL a[200005];
LL C[200005];
LL pw[200005];
LL inv[200005];
LL fpow(LL x,LL y){
	LL ans=1;
	while(y>0){
		if(y&1){
			(ans*=x)%=MOD;
		}
		y>>=1;
		(x*=x)%=MOD;
	}
	return ans;
}
void init(int n){
	pw[0]=1;
	F(i,1,n){
		pw[i]=pw[i-1]*i%MOD;
	}
	inv[n]=fpow(pw[n],MOD-2);
	RF(i,n-1,0){
		inv[i]=inv[i+1]*(i+1)%MOD;
	}
	/*F(i,0,n){
		cout<<pw[i]<<' '<<inv[i]<<'\n';
	}*/
	return;
}
LL c(int a,int b){
	return pw[a]*inv[a-b]%MOD*inv[b]%MOD;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	LL n,k;
	cin>>n>>k;
	init(n);
	const LL bs1=k*c(n,k)%MOD*fpow(n,MOD-2)%MOD;
	const LL bs2=(k*k%MOD*c(n,k)%MOD-k*c(n,k)%MOD)%MOD
	*fpow(c(n,2),MOD-2)%MOD;
	LL qzh=0;
	LL ans=0;
	F(i,1,n){
		cin>>a[i];
		(ans+=a[i]*a[i]%MOD*bs1%MOD)%=MOD;
		(ans+=qzh*a[i]%MOD*bs2%MOD)%=MOD;
		(qzh+=a[i])%=MOD;
	}
	cout<<(ans%MOD+MOD)%MOD;
	return 0;
}

/*
3 2
1 10 100

22422
*/
```

[评测记录](https://atcoder.jp/contests/abc471/submissions/78437533)。
::::
## 附记 ##

本文观察部分列出式子和暴力展开我真的不想写，让 DeepSick 写了喵。

---

