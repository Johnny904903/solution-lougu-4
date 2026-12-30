# AT_abc239_h [ABC239Ex] Dice Product 2

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 整除分块
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc239_h

## 题目描述

すぬけ君有一个能等概率掷出 $1$ 到 $N$ 的骰子，以及一个整数 $1$。  
只要他手中的数不超过 $M$，他就会重复以下操作：

- 掷骰子，记掷出的点数为 $x$，然后将手中的数乘以 $x$。

请你求出，在操作结束前，すぬけ君掷骰子的次数的期望值，并对 $10^9+7$ 取模。

期望值 $\pmod{10^9+7}$ 的定义  
可以证明，所求的期望值一定是有理数。在本题的约束下，将其表示为最简分数 $\frac{P}{Q}$ 时，$Q \not\equiv 0 \pmod{10^9+7}$ 也成立。因此，存在唯一的整数 $R$ 满足 $R \times Q \equiv P \pmod{10^9+7},\ 0 \leq R < 10^9+7$。请输出这个 $R$。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
2 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2 39
```

### 样例输出 #2

```text
12
```

### 样例输入 #3

```text
3 2
```

### 样例输出 #3

```text
250000004
```

### 样例输入 #4

```text
2392 39239
```

### 样例输出 #4

```text
984914531
```

### 样例输入 #5

```text
1000000000 1000000000
```

### 样例输出 #5

```text
776759630
```

## 提示

## 约束

- $2 \leq N \leq 10^9$
- $1 \leq M \leq 10^9$

## 样例解释 1

答案是掷出 $2$ 之前掷骰子的期望次数。因此输出 $2$。

## 样例解释 2

答案是掷出 $2$ 共 $6$ 次之前掷骰子的期望次数。因此输出 $12$。

## 样例解释 3

答案是 $\frac{9}{4}$。$4 \times 250000004 \equiv 9 \pmod{10^9+7}$，所以输出 $250000004$。  
请注意需要对 $10^9+7=1000000007$ 取模。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：ABC239Ex 题解

- 作者：猫猬兽（UID 87318）
- 发布时间：2023-02-07 09:33
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/vpldmbwf

纪念第一道场切的 Ex。

一眼期望 DP。

令 $f(x)$ 表示当前值达到至少 $x$ 的期望次数。

先列一个暴力的转移方程：

$f(x)=1+\frac{1}{N} \sum_{i=1}^{N}f(\lceil\frac{x}{i}\rceil)$。

化一下式子，可得：

$f(x)=\frac{N}{N-1}+\frac{1}{N-1} \sum_{i=2}^{N}f(\lceil\frac{x}{i}\rceil)$。

$f(M+1)$ 即为问题答案。

暴力实现时空复杂度均为 $O(M)$。

记忆化，整除分块，unordered_map 优化时空复杂度后，总时空复杂度为 $O(M^{\frac{3}{4}})$。

代码如下：


```cpp
#include<iostream>
#include<cstdio>
#include<unordered_map>
using namespace std;
long long n,m,s,i;
unordered_map<int,int>f;
long long q(long long a){long long r=1,k=1000000005;while(k>0){if(k%2==1)r=a*r%1000000007;k=k/2;a=a*a%1000000007;}return r;}
long long p(long long x)
{
	if(x==1)return 0;
	if(f[x]!=0)return f[x];
	long long s=0;
	for(long long l=2,r;l<=n;l=r+1)
	{
		if((x-1)/l==0)r=n;
		else r=(x-1)/((x-1)/l);
		r=min(r,n);
		s=s+(r-l+1)*p((x-1)/l+1);
	}
	s=(s%1000000007*q(n)%1000000007+1)%1000000007;
	return f[x]=s%1000000007*n%1000000007*q(n-1)%1000000007;
}
int main()
{
	cin>>n>>m;m=m+1;
	f[2]=n*q(n-1)%1000000007;
	cout<<p(m);
	return 0;
}
```

---

### 题解 2：ABC239Ex Dice Product 2 题解

- 作者：Pengzt（UID 678877）
- 发布时间：2023-10-04 19:31
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/dfmhch2l

[ABC239H](https://www.luogu.com.cn/problem/AT_abc239_h)

简单题。

令 $f_i$ 表示乘到 $\ge i$ 的期望。

容易得到 $f_i=\dfrac{\sum\limits_{j=1}^{n}f_{\lceil\frac{i}{j}\rceil}}{n}$。

将 $f_i$ 移到同一边，去掉系数，有 $f_i=\dfrac{n\sum\limits_{j=2}^{n}f_{\lceil\frac{i}{j}\rceil}}{n-1}$。

提出 $\frac{n-1}{n}$ 后显然可以使用数论分块计算后面的一部分。由于有很多 $f$ 的值并不会用到，采用记忆化搜索即可，注意实现的细节。

使用 umap 后，时间复杂度为 $\mathcal{O}(n^{\frac{3}{4}})$，空间复杂度 $\mathcal{O}(n^{\frac{1}{2}})$。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;

const int mod=1e9+7;
int n,m;
unordered_map<int,int> f;

int power(int a,int b){
	int res=1;
	for(;b>0;a=1ll*a*a%mod,b>>=1)if(b&1)res=1ll*res*a%mod;
	return res;
}
int dfs(int x){
	if(x==1)return 0;
	if(f[x])return f[x];
	for(int l=2,r;l<=n;l=r+1){
		if((x-1)/l==0)r=n;
		else r=min(n,(x-1)/((x-1)/l));
		f[x]=(f[x]+(r-l+1)*1ll*dfs((x-1)/l+1)%mod)%mod;
	}
	f[x]=(1ll*f[x]%mod+n)*power(n-1,mod-2)%mod;
	return f[x];
}

int main(){
	cin>>n>>m;
	cout<<dfs(m+1)<<"\n";
	return 0;
}
```

---

### 题解 3：ABC239Ex

- 作者：Kryptonite（UID 486001）
- 发布时间：2024-02-27 16:14
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/9e4nfy88

$$
\text{令 }f(x)\text{ 为 选到至少为 }x\text{ 的最小期望步数。}
$$

$$
\begin{aligned}
f(x) & =1+\frac{1}{n}\sum_{i=1}^{n}f(\lceil \frac{x}{i} \rceil)
\\ &=1+\frac{1}{n}f(x)+\frac{1}{n}\sum_{i=2}^{n}f(\lceil \frac{x}{i} \rceil)
\\
\frac{n-1}{n}f(x)&=1+\frac{1}{n}\sum_{i=2}^{n}f(\lceil \frac{x}{i} \rceil)
\\
f(x)&=\frac{n}{n-1}+\frac{1}{n-1}\sum_{i=2}^{n}f(\lceil \frac{x}{i} \rceil)
\end{aligned}
$$
然后就可以数论分块了。
时间复杂度为 $O(n^\frac{3}{4})$。

```cpp
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/hash_policy.hpp>

using namespace std;
using namespace __gnu_pbds;
using ll = long long;

const int mod = 1e9 + 7;

ll qPow(ll a, ll b) {
	ll res = 1;
	while (b) {
		if (b & 1) res = res * a % mod;
		b >>= 1;
		a = a * a % mod;
	}
	return res;
}

cc_hash_table<int, ll> f;
int n;
ll inv;

ll get(int x) {
	if (f.find(x) != f.end()) return f[x];
	ll res = 0;
	for (int d = n, last; d > 1; d = last - 1) {
		last = ceil(1.0 * x / ceil(1.0 * x / d));
		last = max(last, 2);
		ll val = get((int) ceil(1.0 * x / d));
		res = (res + val * (d - last + 1) % mod) % mod;
	}
	res = res * inv % mod;
	res = (res + n * inv % mod) % mod;
	return f[x] = res;
}

int main() {
	ios_base::sync_with_stdio(false);
	cin.tie(nullptr);

	int m;
	cin >> n >> m;
	f[1] = 0;
	inv = qPow(n - 1, mod - 2);
	cout << get(m + 1);

    return 0;
}
```

---

### 题解 4：题解：AT_abc239_h [ABC239Ex] Dice Product 2

- 作者：fede（UID 782458）
- 发布时间：2025-10-04 16:23
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tc8u7dan

# 正文

## 分析

先来简化一下题意：

> 初始拥有一个数 $M=1$，   
> 每次从 $[1,N]$ 中**随机选择**一个整数 $i$ 出来然后让 $M$ 变为 $M\times i$，   
> 直到 $M>m$ 时停止操作。   
> 求期望进行的操作次数，答案对 $998244353$ 取模。

很显然，当最初就已经满足 $M>m$ 时，答案固然为 $0$，因为不用操作。 

让我们以样例为例：   
- 我们尝试正着推...
- 本着“正难则反”的原则，我们倒着推：
   > 我们设 $E(x)$ 为投到 $M\ge x$ 的期望步数，那么我们就可以得到
   > $$
   > E(x)=1+\frac{\sum^n_{i=1}E(\lceil \frac{x}{i}\rceil)}{n}
   > $$
   > 这是怎么理解的呢？
   > 
   > 我们看这一部分
   > $$
   > E(\lceil \frac{x}{i}\rceil)
   > $$
   > 如果这一次投骰子为得到的数 $i$，为了让 $M\times i\ge x$，可以得到只有 $M\ge \lceil\frac{x}{i}\rceil$ 的情况，而得到 $M\ge \lceil\frac{x}{i}\rceil$ 的期望步数即为 $E(\lceil\frac{x}{i}\rceil)$。
   > 
   > 所以
   > $$
   > \frac{\sum^n_{i=1}E(\lceil \frac{x}{i}\rceil)}{n}
   > $$
   > 也就好理解了，每次投骰子都有 $n$ 种可能。
   >
   > 因此
   > $$
   > E(x)=1+\frac{\sum^n_{i=1}E(\lceil \frac{x}{i}\rceil)}{n}
   > $$
   > 不就显而易见了吗？

## 思路

式子右部分还有 $E(x)$，改造一下。

$$
E(x)=\frac{n+\sum^n_{i=2}E(\lceil \frac{x}{i}\rceil)+E(x)}{n}
$$
然后
$$
E(x)=\frac{n+\sum^n_{i=2}E(\lceil \frac{x}{i}\rceil)}{n-1}
$$

可以发现 $\sum^n_{i=2}E(\lceil \frac{x}{i}\rceil)$ 直接用分块思想（整数分块）来做，再配上美妙的记忆化，时间复杂度就可以接受了，近似为 $O(n^\frac{3}{4})$。

另外，不会有理数取余的同学可以左转[P2613](https://www.luogu.com.cn/problem/P2613)。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
typedef pair<int,int> pii;
const int N=1e6+10;
const int mod=998244353;
const int inf=1e17;
inline int ksm(int a,int b,int M=mod){
	if(b==1){
		return a%M;
	}
	if(b%2==0){
		int P=ksm(a,b/2)%M;
		return P*P%M;
	}else{
		int P=ksm(a,b/2)%M;
		return P*P%M*a%M;
	}
}
inline int cel(int a,int b){
	if(a%b==0){
		return a/b;
	}else{
		return a/b+1;
	}
}
int n,m;
int inv_n;
unordered_map<int,int> f;
int dfs(int x){
	if(f[x]){
		return f[x];
	}
	if(x==1){
		return 0;
	}
	int ans=0;
	for(int l=2,r;l<=n;l=r+1){
		if(cel(x,l)==1){
			r=n;
		}else{
			r=min(n,(x-1)/((x-1)/l));
		}
		ans+=(r-l+1)*dfs(cel(x,l));
		ans%=mod;
	}
	ans=(ans+n)%mod*inv_n%mod;
	return f[x]=ans;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	inv_n=ksm(n-1,mod-2);
	int ans=dfs(m+1);
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 5：题解：AT_abc239_h [ABC239Ex] Dice Product 2

- 作者：yhylivedream（UID 778022）
- 发布时间：2024-08-31 15:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zk1g4skx

[弱化版链接](https://www.luogu.com.cn/problem/AT_abc350_e)。


设状态 $f_i$ 表示将 $x$ 乘到大于等于 $i$ 的期望操作次数。


暴力转移方程：
$f_i=\dfrac{\sum_{j=1}^n f_{\lceil \frac{i}{j}\rceil}}{n}$。


化简得：$f_i=\dfrac{n}{n-1}+\dfrac{\sum_{j=2}^n f_{\lceil \frac{i}{j}\rceil}}{n-1}$。


注意到 $\dfrac{\sum_{j=2}^n f_{\lceil \frac{i}{j}\rceil}}{n-1}$ 的分子是整除分块的形式可以直接 $O
(\sqrt{n})$ 做。


合法的状态显然很少，直接记搜用 umap 存状态，细节就是题目要求 $x$ 乘到大于 $m$ 所以答案是 $f_{m+1}$。


```cpp
#include <bits/stdc++.h>

using namespace std;
using LL = long long;

const LL M = 1e9 + 7;

LL n, m, t;
unordered_map<LL, LL> mp;

LL qpow(LL a, LL n) {
  LL r = 1, w = a;
  for (LL i = 1; i <= n; i <<= 1, w = w * w % M) {
    n & i && (r = r * w % M);
  }
  return r;
}

LL dfs(LL x) {
  if (x == 1) {
    return mp[x] = 0;
  }
  if (mp[x]) {
    return mp[x];
  }
  LL sum = 0;
  for (LL l = 2, r; l <= n; l = r + 1) {
    r = (x - 1) / l ? min(n, (x - 1) / ((x - 1) / l)) : n;
    sum = (sum + dfs((x - 1) / l + 1) * (r - l + 1) % M) % M;
  }
  sum = (1LL * sum % M + n) * t % M;
  return mp[x] = sum;
}

signed main() {
  cin >> n >> m, t = qpow(n - 1, M - 2);
  cout << dfs(m + 1);
}
```

---

### 题解 6：题解：AT_abc239_h [ABC239Ex] Dice Product 2

- 作者：WorldMachine（UID 879904）
- 发布时间：2025-02-06 20:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/l0gkmfjh

简单期望 dp + 整除分块。

设 $f(x)$ 表示至少乘到 $x$ 的期望次数，有：
$$
f(x)=\dfrac 1n\sum_{i=1}^nf\left(\left\lceil\dfrac{x}{i}\right\rceil\right)+1
$$
将 $i=1$ 单独提出来移到左边去：
$$
\dfrac{n-1}{n}f(n)=\dfrac1n\sum_{i=2}^nf\left(\left\lceil\dfrac{x}{i}\right\rceil\right)+1
$$
即：
$$
f(n)=\dfrac{n}{n-1}+\dfrac{1}{n-1}\sum_{i=2}^nf\left(\left\lceil\dfrac{x}{i}\right\rceil\right)
$$
类比杜教筛，整除分块+记忆化即可，时间复杂度为 $\mathcal O(n^{\frac 34})$。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int p = 1e9 + 7;
int n, m, invn_1;
unordered_map<int, int> f;
int qpow(int a, int b) {
	int c = 1;
	while (b) { if (b & 1) c = (ll)c * a % p; a = (ll)a * a % p, b >>= 1; }
	return c;
}
int dp(int x) {
	if (x == 1) return 0;
	if (f[x]) return f[x];
	int sum = 0, x_1 = x - 1;
	for (int l = 2, r, k; l <= n; l = r + 1) {
		k = x_1 / l, r = k ? min(n, x_1 / k) : n;
		sum = (sum + ll(r - l + 1) * dp(k + 1)) % p;
	}
	return f[x] = ((ll)sum * invn_1 + (ll)n * invn_1) % p;
}
int main() {
	cin >> n >> m, invn_1 = qpow(n - 1, p - 2);
	cout << dp(m + 1);
}
```

---

### 题解 7：[ABC239Ex] Dice Product 2 题解

- 作者：Creeper_l（UID 436107）
- 发布时间：2023-10-04 16:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ia46rsas

原题链接：[ABC239Ex](https://www.luogu.com.cn/problem/AT_abc239_h)。

题意不多赘述。

看到求期望值，我们想到可以用期望 DP。

设 $dp_{i}$ 表示最终结果大于等于 $i$ 时的操作次数的期望值。

那么我们可以得到一个基本的状态转移方程：$dp_{i}=\frac{1}{n} \times \sum_{j=1}^{n}dp_{\left \lceil \frac{i}{j} \right \rceil} + 1$。

方程表示的意义是，这次骰子的点数 $j$ 可能是 $1$ 到 $n$，所以每一种的概率为 $\frac{1}{n}$，因为乘积为 $i$，所以分别对应之前的 $\left \lceil \frac{i}{j} \right \rceil$，加上 $1$ 表示当前需要骰一次。

但是因为当 $j=1$ 时 $\left \lceil \frac{i}{j} \right \rceil=i$，整个方程不好转移，所以我们可以考虑把转移方程变一下，变成：$dp_{i}=\frac{1}{n-1} \times \sum_{j=2}^{n}dp_{\left \lceil \frac{i}{j} \right \rceil} + \frac{n}{n-1}$。这里就相当于是把 $j=1$ 的情况去掉了，但是总数就变成了 $n-1$ 个，于是整体乘上了一个 $\frac{n}{n-1}$。

显然最终我们要去求的答案就是 $dp_{m+1}$，注意不是 $dp_m$，因为要求严格大于。

如果纯暴力的话时间复杂度是 $O(nm)$ 的，加上记忆化会优化到 $O(m)$，再加上整除分块就可以过了。（```1000000000 1000000000``` 的数据本地要跑 $5$ 秒，开 O2 的话 $1.4$ 秒，但是在 Atcoder 上跑得很快）。

[评测记录](https://atcoder.jp/contests/abc239/submissions/46208086)。

---

### 题解 8：题解：AT_abc239_h [ABC239Ex] Dice Product 2

- 作者：ZHR100102（UID 947153）
- 发布时间：2026-07-02 00:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8waas6kw

定义 $\mathrm{dp}_i$ 表示初始状态为 $i$，跳到 $>m$ 的点的期望时间。容易写出一个 $O(m\log m)$ 的转移方程式：

$$\mathrm{dp}_i \gets 1 + \sum_{1\le j \le n} \dfrac{\mathrm{dp}_{ij}}{n}$$

移项后得到递推式：

$$\mathrm{dp_i}\gets \dfrac{n}{n-1} + \sum_{2\le j \le n} \dfrac{\mathrm{dp}_{ij}}{n-1}$$

然后分别有两个方面的优化：
- 状态优化：若两个不同的正整数 $i, j$ 满足 $\lfloor \dfrac{m}{i}\rfloor = \lfloor \dfrac{m}{j}\rfloor$，那么它们跳到 $>m$ 所需要的时间是相同的，因为约束条件都是后续乘积 $> \lfloor \dfrac{m}{i}\rfloor$。
- 复杂度优化：现在新的 DP 状态是：$f_i$ 表示所有 $i = \lfloor \dfrac{m}{x}\rfloor$ 的 $\mathrm{dp}_x$。有转移：

$$f_i \gets \dfrac{n}{n-1} + \sum_{2\le j \le n} \dfrac{f_{\lfloor \frac{i}{j}\rfloor}}{n-1}$$

该转移的正确性基于恒等式 $\lfloor \dfrac{m}{xy}\rfloor = \lfloor \dfrac{\lfloor \dfrac{m}{x}\rfloor}{y}\rfloor$。此时 $\mathrm{dp}$ 中 $i\gets ij$ 的转移，被变成了 $f$ 中 $\lfloor \dfrac{m}{i}\rfloor \gets \lfloor \dfrac{m}{ij}\rfloor = \lfloor \dfrac{\lfloor\dfrac{m}{i}\rfloor}{j}\rfloor$ 的转移，因此是正确的。

因为这个 DP 值不好预处理 $i$ 小的情况，所以这个复杂度形式是在不预处理前缀 $B$ 时杜教筛的复杂度 $O(n^{\frac{3}{4}})$。

```cpp
#include <bits/stdc++.h>
#include <bits/extc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
using namespace __gnu_pbds;
typedef long long ll;
typedef unsigned long long ull;
typedef unsigned int uint;
typedef long double ldb;
typedef __int128 i128;
using pi = pair<int, int>;
const ll mod = 1e9 + 7;
const int N = 1e5 + 10;
ll n, m, inv, dp1[N], dp2[N];

ll qpow(ll a, ll b) {
    ll res = 1;
    while(b) {
        if(b & 1) res = (res * a) % mod;
        b >>= 1;
        a = (a * a) % mod;
    }
    return res;
}

void add(ll &x, ll val) {
    x += val;
    if(x >= mod) x -= mod;
}

ll dfs(ll p) {
    if(p < N) {
        if(dp1[p] != -1) {
            return dp1[p];
        }
    }
    else {
        if(dp2[m / p] != -1) return dp2[m / p];
    }

    ll res = n * inv % mod;
    for(ll l = 2, r; l <= n && (p / l) > 0; l = r + 1) {
        r = min(n, p / (p / l));
        add(res, dfs(p / l) * inv % mod * (r - l + 1) % mod);
    }
    if(p < N) {
        dp1[p] = res;
    }
    else {
        dp2[m / p] = res;
    }    
    return res;
}

int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    inv = qpow(n - 1, mod - 2);
    memset(dp1, -1, sizeof(dp1));
    memset(dp2, -1, sizeof(dp2));
    dp1[1] = n * inv % mod;
    dp1[0] = 0;
    cout << dfs(m);
    return 0;
}
```

---

### 题解 9：题解：AT_abc239_h [ABC239Ex] Dice Product 2

- 作者：Purslane（UID 120947）
- 发布时间：2025-05-09 14:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b4o5j5d9

# Solution

问题可以转化为：维护一个变量 $M$。每次在 $1$ 到 $N$ 中随一个数 $x$ 出来，$M \leftarrow \lfloor \frac{M}{x} \rfloor$。问期望进行多少次操作后 $M$ 变为 $0$。

显然 $M$ 一定可以写成 $\lfloor \frac{M_0}{n} \rfloor$ 的形式，而这样的值只有 $O(\sqrt {M_0})$ 个，可以直接拉出来 DP。容易写出转移：

$$
dp_i = 1 + \frac{1}{n}\sum_{j=1}^n dp_{\lfloor \frac{i}{j} \rfloor}
$$

整除分块优化即可。

这个 DP 可以直接用线性数组存储。设立一个阈值 $B$，当 $i \le B$ 的时候存在一个数组的 $i$ 位置；否则存在另一个数组的 $\lfloor \frac{M_0}{i} \rfloor$ 位置。

时间复杂度为 $O(n^{0.75})$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define ffor(i,a,b) for(int i=(a);i<=(b);i++)
#define roff(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int MAXN=1e9+10,MAXM=1e5+10,MOD=1e9+7;
int n,m,dp1[MAXM],dp2[MAXM];
int qpow(int base,int p) {
	int ans=1;
	while(p) {
		if(p&1) ans=ans*base%MOD;
		base=base*base%MOD,p>>=1;
	}
	return ans;
}
int calc_dp(int pos) {
	if(pos<=100000) return dp1[pos];
	return dp2[m/pos];	
}
void solve(int pos) {
	int dp=0;
	int l=2;
	while(l<=pos) {
		int r=pos/(pos/l);
		int L=l,R=min(r,n);
		if(L<=R) dp=(dp+calc_dp(pos/l)*(R-L+1))%MOD;
		l=r+1;
	}
	dp=(dp+n)%MOD;
	dp=dp*qpow(n-1,MOD-2)%MOD;
	if(pos<=100000) dp1[pos]=dp;
	else dp2[m/pos]=dp;
	return ;
}
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	vector<int> pos;
	int l=1;
	while(l<=m) pos.push_back(m/l),l=m/(m/l)+1;
	reverse(pos.begin(),pos.end());
	for(auto id:pos) solve(id);
	cout<<(calc_dp(m))%MOD;
	return 0;
}
```

---

### 题解 10：AT_abc239_h [ABC239Ex] Dice Product 2 题解

- 作者：skyskyCCC（UID 541739）
- 发布时间：2023-11-25 15:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ft4tgzxe

## 前言。
可算是找到了一个期望概率 DP 好题。

这个的算法灵感是题目中的“期望”和“骰子”的启发。
## 分析。
考虑 DP 方程。我们令 $dp_i$ 为当前 $M=i$ 的期望剩余步数，则考虑每一步填什么，不难推出如下的式子：
$$dp_i=\frac{n}{n-1}\left(1+\frac{1}{n}\sum\limits_{j=1}^{n}dp_{i\ j}\right)$$

其中对于 $>m$ 的 $dp_{i\ j}$ 不妨令为 $0$ 则可以写出代码。时间复杂度为 $O\left(m\log m\right)$ 显然通过本题有一定的难度，所以考虑优化。

第一步，考虑缩小 $dp_i$ 的空间。考虑将 $\left\lfloor\dfrac{m}{i}\right\rfloor$ 作为下标。为什么？我们可以从 $m$ 下手，如果我们去计算 $\left\lfloor\dfrac{m}{i}\right\rfloor$ 时，肯定会出现某几个 $i$ 使得这个式子的结果一样。考虑到乘的数是 $1$ 到 $N$ 的整数，所以显然通过它们对应的 $i$ 所求得的 $dp_i$ 都是相等的。那么我们就可以缩小范围。此时遍历整个 $i$ 的所求的的 $dp_i$ 中，我们就可以进行删减操作，即有 $\sqrt{m}$ 段对答案有贡献的值。

当我们将它作为下标后，该式分子分母同除 $i$ 即可将分母去除，然后得到 $\left\lfloor\dfrac{m}{i\times A}\right\rfloor=\left\lfloor\dfrac{\left\lfloor m/i\right\rfloor}{A}\right\rfloor$ 其中 $A$ 是一个值。重新套到原来的转移式中，令 $y=\left\lfloor\dfrac{i}{j}\right\rfloor$ 可以得到：
$$dp_i=\frac{n}{n-1}\left(1+\frac{1}{n}\sum\limits_{j=2}^{n}dp_{y}\right)$$

显然这个玩意可以用记忆化搜索解决。套上记忆化搜索这个东西的时间复杂度，然后加上快速幂，时间复杂度大约为 $\int_{2}^{\sqrt{m}}\left(\sqrt{x},\sqrt{\dfrac{m}{x}}\right)\,dx=O\left(m^{0.75}\right)$ 的样子。

进行一个小小的优化，就是判断边界情况。当然，出题人很好，如果您不判断，它会因为越界而判错。

注意用 ```map``` 会死的很惨。

代码如下，仅供参考：
```
#include<iostream>
#include<algorithm>
#include<cmath>
#include<map>
#include<unordered_map>
using namespace std;
const int mod=1e9+7;
int n,m;
unordered_map<int,int> ma;
int ksm(int a,int b){
    int res=1;
    while(b){
        if(b&1){
            res=1ll*res*a%mod;
        }
        a=1ll*a*a%mod;
        b>>=1;
    }
    return res;
}
int dfs(int x){
	if(x==1){
		return 0;
	}
	if(ma[x]){
		return ma[x];
	}
	for (int l=2,r;l<=n;l=r+1){
		((x-1)/l==0)?(r=n) : (r=min(n,(x-1)/((x-1)/l)));
		ma[x]=(ma[x]+(r-l+1)*1ll*dfs((x-1)/l+1)%mod)%mod;
	}
	ma[x]=(1ll*ma[x]%mod+n)*ksm(n-1,mod-2)%mod;
	return ma[x];
}
int main(){
    cin>>n>>m;
    int ans=dfs(m+1);
    cout<<ans<<"\n";
    return 0;
}
```
## 后记。
实际检测后，最慢的一个点跑了 $722$ 分秒，绰绰有余。

大家如有疑问，可以在评论区提出，我会尽力解答的。

---

### 题解 11：ABC239H 题解

- 作者：船酱魔王（UID 420998）
- 发布时间：2024-11-08 17:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vub2hgux

## 题意回顾

有初始值为 $ 1 $ 的变量 $ X $，每秒发生以下事件：

* 等概率随机取 $ [1,n] $ 的整数 $ r $，然后 $ X \leftarrow X \times r $。
* 若 $ X>m $，结束过程。

求结束时期望的秒数，对质数取模。

## 分析

考虑拆环，我们有结论

> 对于概率为 $ p $ 成功的操作，期望进行 $ \frac{1}{p} $ 次才能成功一次。

证明：考虑不断操作直到成功，在第 $ i $ 次成功的概率为 $ (1-p)^{i-1} \times p $，期望次数为 $ \sum_{i=1}^{+\infty}(1-p)^{i-1} \times p \times i $，设 $ S=\sum_{i=1}^{+\infty}(1-p)^{i-1}i $，$ (1-p)S=\sum_{i=2}^{+\infty}(1-p)^{i-1}(i-1) $，故次数为 $ pS=S-(1-p)S=1+\sum_{i=1}^{+\infty}(1-p)^i=1+\frac{1-p}{p}=\frac{1}{p} $。

因此我们可以将题意转化为，每次取 $ [2,n] $ 之间的整数，将次数乘 $ \frac{n}{n-1} $，因为有 $ \frac{n-1}{n} $ 的概率取到 $ [2,n] $ 之间的整数。

我们可以设计 DP 在 $ O(nm) $ 的时间复杂度内解决本问题，转移方程式为 $ dp_i=\frac{\sum_{u=2}^n dp_{iu}}{n-1}+1 $，$ dp_i $ 表示初始时 $ X=i $ 时的期望次数。

考虑优化状态转移，记 $ dp_i $ 为 $ X $ 满足 $ i $ 为最大的 $ iX \le m $，此时的期望次数。我们可以发现此时状态量为 $ O(\sqrt{n}) $。

还是不行，我们发现因为转移时转移到 $ dp_{\frac{i}{u}} $，而 $ \frac{i}{u} $ 的取值有 $ O(\sqrt{i}) $ 种。

故时间消耗为 $ \sum_{i=1}^{\sqrt{n}} \sqrt i + \sum_{i=1}^{\sqrt{n}} \sqrt {\frac{n}{i}} = O(n^{0.75}) $。

## AC 代码

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <map>
#include <cmath>
#include <unordered_map>
using namespace std;
const int mod = 1e9 + 7;
int n, m;
int ks = 0;
int ksm(int p, int q) {
    int res = 1;
    int mul = p;
    while(q) {
        if(q & 1) res = (long long)res * mul % mod;
        mul = (long long)mul * mul % mod, q >>= 1;
    }
    return res;
}
unordered_map<int, int> dp;
int solve(int u) {
    if(dp[u] > 0) return dp[u];
    if(u == 0) return 0;
    int sq = (int)sqrt(u);
    dp[u] = 0;
    for(int i = 2; i <= min(n, sq); i++) {
        dp[u] = (dp[u] + solve(u / i) + 1) % mod;
    }
    int dq = sq;
    if(sq * sq == u) sq--;
    for(int i = 0; i <= sq; i++) {
        dp[u] = (dp[u] + (long long)(solve(i) + 1) * max(0, min(n, (i == 0) ? n : (u / i)) -
                                                         max(u / (i + 1), dq))) % mod;
    }
    dp[u] = (long long)dp[u] * ks % mod;
    return dp[u];
}
int main() {
    cin >> n >> m;
    ks = ksm(n - 1, mod - 2);
    solve(m);
    printf("%d\n", (int)((long long)dp[m] * n % mod * ks % mod));
    return 0;
}

```

---

### 题解 12：ABC239Ex Solution

- 作者：nullptr_qwq_（UID 605313）
- 发布时间：2023-10-29 10:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dhk1mowq

期望 dp 好题。

题意：给定正整数 $n,m$。你有一个正整数 $M$，初始 $M=1$。你将进行若干次操作，每次在 $[1,n]$ 中均匀随机选取一个整数 $x$ ，并令 $M:=M\times x$。当 $M>m$ 时停止操作。求期望进行多少次操作。$1\leq m\leq 10^9,2\leq n\leq 10^9$。

求期望的这种题怎么着都要往**期望 dp** 上去想。

设 $f_i$ 表示使得 $x\ge i$ 的期望时间。初始有 $f_1=0$。考虑转移，从最后一次选择入手，由期望的性质 $E(xy)=E(x)E(y)$，容易得到
$$f_i=1+\dfrac{\sum_{j=1}^n f_{\lceil \frac{i}{j}\rceil}}{n}$$
然而直接暴力这样做会寄，因为这样的复杂度是 $O(nm)$ 的。

两边都有 $f_i$ 的系数，考虑整理到一边，得：

 $$f_i=\dfrac{n}{n-1}+\dfrac{\sum_{j=2}^n f_{\lceil \frac{i}{j}\rceil}}{n-1}$$
 
 

能看出什么了吗？由整除分块的性质，对于给定的 $i$，$f_{\lceil \frac{i}{j}\rceil}$ 的值是只有 $O(\sqrt i)$ 的级别。对于 $m+1$，有很多状态是没有贡献的，可以直接记忆化搜索。用 ```unordered_map``` 存就好了。注意用 ```map``` 会被卡常。

---

### 题解 13：题解：AT_abc239_h [ABC239Ex] Dice Product 2

- 作者：liujiaxi123456（UID 638148）
- 发布时间：2025-02-10 11:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ham572zb

#### 一眼概率期望 DP，两种思路：

- 概率 DP：枚举权值求概率。

  - 这里的权值是步数，没有很好的范围，无法枚举。
 
- 期望 DP：直接做。

  - 先想的是 $f_x $ 表示**恰好**到 $x$ 的方案数，但是这样最后不好统计答案（要枚举大于等于 $m+1$ 的所有 $x$）。
 
  - 于是启发我们把 $f$ 改成**至少**到 $x$ 的方案数。
 
#### 考虑转移：

- 基本式子很好列：$f_x = 1 + \dfrac{1}{n}\cdot \sum_{i=1}^n f_{\left \lceil \frac xi \right \rceil } $。

- 注意到有 $i=1$ 影响转移，把它提出来后得到：$f_x = \dfrac{n}{n-1} + \dfrac {1}{n-1}\cdot \sum_{i=2}^n f_{\left \lceil \frac xi \right \rceil } $。

#### 计算 f：

- 显然不能直接枚举 $x$ 转移。

- 先考虑矩阵快速幂，显然不行。

- 注意到只需要求一次 $f_{m+1}$ 即可，使用记忆化搜索 + 整除分块处理即可。

#### Code：
```cpp
#include<bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#define ll long long
using namespace std;
using namespace __gnu_pbds;

const int MOD = 1e9+7;

namespace Josh_zmf {
	
	int N, M; ll inv;
	gp_hash_table <int, ll> f;

	inline ll pow(ll a, int b) {
		ll c = 1;
		while(b) {
			if(b&1)	c = c*a %MOD;
			a = a*a %MOD, b >>= 1;
		}
		return c;
	}

	inline ll F(int x) {
		if(f[x] || x==1)	return f[x];
		ll res = 0; 
		x--;
		for(int i=2, r; i<=N; i=r+1) {
			r = (x/i ?x/(x/i) :N);
			r = min(r, N);
			res += F(x/i+1)*(r-i+1) %MOD;
		}
		x++;
		return f[x] = (N*inv + res%MOD*inv) %MOD;
	}

	inline int main() {
		cin>> N>> M, inv = pow(N-1, MOD-2);
		cout<< F(M+1)<< '\n';
		return 0;
	}

}

int main() {
	Josh_zmf::main();
	return 0;
}
```

---

### 题解 14：题解 ABC239Ex【Dice Product 2】

- 作者：0x3F（UID 153422）
- 发布时间：2024-05-30 20:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bbkfiyz1

记 $f(v)$ 表示第一次 $x>v$ 期望需要扔骰子的期望次数，则有以下转移方程：

$$f(v)=1+\frac{1}{n}\sum_{i=1}^{n}f(\lfloor\frac{v}{i}\rfloor)$$

化简得：

$$f(v)=\frac{n}{n-1}+\frac{1}{n-1}\sum_{i=2}^{n}f(\lfloor\frac{v}{i}\rfloor)$$

初始值为 $f(0)=0$，答案为 $f(m)$。

我们只对所有可以表示为 $v=\lfloor\frac{m}{k}\rfloor(k\in\mathbb{Z})$ 的 $v$ 求出 $f(v)$ 的值，转移整除分块即可。

分析一下复杂度：

当 $k\le\sqrt{m}$ 时，所需时间为：

$$\sum_{k=1}^{\lfloor\sqrt{m}\rfloor}\sqrt{\lfloor\frac{m}{k}\rfloor}\approx\int_{1}^{\sqrt{m}}\sqrt{\frac{m}{x}}\mathrm{d}x=[2\sqrt{mx}]_{1}^{\sqrt{m}}=\mathcal{O}(m^{\frac{3}{4}})$$

当 $k>\sqrt{m}$ 时，$v<\sqrt{m}$，所需时间为：

$$\sum_{v=1}^{\lceil\sqrt{m}\rceil-1}\sqrt{v}\approx\int_{1}^{\sqrt{m}}\sqrt{x}\mathrm{d}x=[\frac{2}{3}x^{\frac{3}{2}}]_{1}^{\sqrt{m}}=\mathcal{O}(m^{\frac{3}{4}})$$

综上，时间复杂度为 $\mathcal{O}(m^{\frac{3}{4}})$。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 1e9 + 7;
inline int qpow(int a, int b) {
    int s = 1;
    while (b) {
        if (b & 1) s = (long long) s * a % mod;
        a = (long long) a * a % mod;
        (b >>= 1);
    }
    return s;
}
int n, m, s, dp[100000];
inline int rnk(int x) {
    if (x <= s) {
        return x;
    } else {
        return s + (m / x);
    }
}
int main() {
    cin >> n >> m;
    s = sqrt(m);
    int inv = qpow(n - 1, mod - 2);
    for (int i = 1, j = 0; i <= m; i = j + 1) {
        j = m / (m / i);
        int r = rnk(j);
        int sum = n;
        for (int l = 2, r = 0; l <= j; l = r + 1) {
            int d = j / l;
            r = j / d;
            int t = rnk(d);
            if (r >= n) {
                sum = (sum + (long long) (n - l + 1) * dp[t]) % mod;
                break;
            } else {
                sum = (sum + (long long) (r - l + 1) * dp[t]) % mod;
            }
        }
        int res = (long long) sum * inv % mod;
        dp[r] = res;
        if (j == m) {
            cout << res << endl;
        }
    }
    return 0;
}
```

---

### 题解 15：[ABC239Ex] Dice Product 2

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-09-29 18:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cgx5xpg4

奶龙题，5min 场切。

### 思路：

考虑设 $f_x$ 表示大于等于 $x$ 的期望步数，那么有转移：

$$f_x = \frac{n - x + 1}{n} + \frac{1}{n}\sum_{1 \le i < x} (f_{\lceil \frac{x}{i} \rceil} + 1)$$

后面有 $f_x$ 相关项，提出来，那么有：

$$f_x = \frac{1}{n - 1}(n - x + 1 + \sum_{2 \le i < x} (f_{\lceil \frac{x}{i} \rceil} + 1) + 1)$$

于是直接向上取整的整除分块直接做即可，开个 umap 来记忆化。

这不杜教筛复杂度吗，于是是 $O(n^{\frac{3}{4}})$ 的，可以通过。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
#define lowbit(x) (x) & (-(x))
using namespace std;
typedef long long ll;
const int mod = 998244353;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
    if(x < 0){
        putchar('-');
        x = -x;
    }
    if(x > 9)
      write(x / 10);
    putchar(x % 10 + '0');
}
inline void getadd(int &x, int y){
    x = (x + y >= mod) ? (x + y - mod) : (x + y);
}
inline int qpow(int a, int b){
    int ans = 1;
    while(b){
        if(b & 1)
          ans = 1ll * ans * a % mod;
        a = 1ll * a * a % mod;
        b >>= 1;
    }
    return ans;
}
int n, m, invn;
unordered_map<int, int> f;
inline int getf(int m){
    if(m == 1)
      return 1;
    if(f.count(m))
      return f[m];
    int sum = 1, lim = min(n, m - 1);
    for(int r = 0, l = 2; l <= lim; l = r + 1){
        int k = (m + l - 1) / l;
        // assert(k != 1);
        r = min(lim, (m + k - 2) / (k - 1) - 1);
        getadd(sum, 1ll * (getf(k) + 1) * (r - l + 1) % mod);
    }
    // for(int x = 2; x <= lim; ++x)
    //   getadd(sum, getf((m + x - 1) / x) + 1);
    if(n >= m)
      getadd(sum, (n - m + 1));
    sum = 1ll * sum * invn % mod;
    return f[m] = sum;
}
int main(){
    n = read(), m = read() + 1;
    invn = qpow(n - 1, mod - 2);
    write(getf(m));
    return 0;
}
```

---

