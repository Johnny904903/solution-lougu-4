# AT_ndpc2026_l 最小公倍数

- 难度：提高+/省选−（difficulty=5）
- 标签：莫比乌斯反演
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_l

## 题目描述

给定一个正整数 $N$，以及一个长度为 $N$ 的排列 $A = (A_1, A_2, \dots, A_N)$，该排列是 $(1, 2, \dots, N)$ 的一种排列方式。

现在构建一个有 $N$ 个顶点，编号为 $1$ 到 $N$ 的有向图 $G$。对于每一对整数 $(i, j)$，满足 $1 \leq i < j \leq N$，在顶点 $i$ 和 $j$ 之间从 $i$ 指向 $j$ 连有 $\mathrm{LCM}(A_i, A_j)$ 条有向边（其中 $\mathrm{LCM}$ 表示最小公倍数）。图中没有其他的边。

对于每一个 $v = 2, 3, \dots, N$，请你求出从顶点 $1$ 到顶点 $v$ 的路径数，结果对 $998244353$ 取模。这里两条路径不同当且仅当它们经过的边集不同。

## 输入格式

输入一行，包含 $N$ 个整数，依次为 $N$、$A_1$、$A_2$、$\dots$、$A_N$。

## 输出格式

输出共 $N-1$ 行，第 $i$ 行输出 $v = i+1$ 时的答案。

## 样例

### 样例输入 #1

```text
4
3 2 1 4
```

### 样例输出 #1

```text
6
15
96
```

### 样例输入 #2

```text
13
12 3 2 4 10 9 5 8 1 6 11 7 13
```

### 样例输出 #2

```text
12
84
492
11100
1018368
45948480
913466263
559040529
720204824
935993195
339767199
889449065
```

## 提示

### 样例解释 1

有向图 $G$ 的边如下：

- 从顶点 $1$ 到顶点 $2$：$6$ 条边
- 从顶点 $1$ 到顶点 $3$：$3$ 条边
- 从顶点 $1$ 到顶点 $4$：$12$ 条边
- 从顶点 $2$ 到顶点 $3$：$2$ 条边
- 从顶点 $2$ 到顶点 $4$：$4$ 条边
- 从顶点 $3$ 到顶点 $4$：$4$ 条边

### 数据范围

- $2 \leq N \leq 2 \times 10^5$
- $(A_1, A_2, \dots, A_N)$ 是 $(1, 2, \dots, N)$ 的一个排列
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_ndpc2026_l 最小公倍数

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-09 07:30
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/2zqlyd01

概述来说，$\operatorname{lcm}$ 可以转化为 $\gcd$，然后使用莫比乌斯反演。

具体来说，$\operatorname{lcm}\left(a,b\right)=\frac{a\cdot b}{\gcd\left(a,b\right)}$，则：

$$\begin{aligned}f_v&=\sum\limits_{k=1}^{v-1}f_k\cdot\operatorname{lcm}\left(A_k,A_v\right)\\&=\sum\limits_{k=1}^{v-1}f_k\cdot\frac{A_k\cdot A_v}{\gcd\left(A_k,A_v\right)}\\&=A_v\cdot\sum\limits_{k=1}^{v-1}f_k\cdot A_k\cdot\frac{1}{\gcd\left(A_k,A_v\right)}\end{aligned}$$

$f_k\cdot A_k$ 可以捆绑处理，考虑后面的 $\frac{1}{\gcd\left(A_k,A_v\right)}$ 怎么处理。

:::info[积性函数]{open}

若函数 $f\left(n\right)$ 满足 $f\left(1\right)=1$，且对于其定义域内的任意互质的 $x,y\in\mathbb{N}^*$，都有 $f\left(x\cdot y\right)=f\left(x\right)\cdot f\left(y\right)$，则称函数为积性函数。

本文还会用到几个结论：

- 积性函数除以积性函数，得到的还是积性函数。

- 积性函数的狄利克雷卷积还是积性函数。

:::

设 $\phi\left(n\right)=\prod_{p\mid n}\left(1-p\right)$，其中 $p$ 为**质数**，则 $\phi\left(n\right)$ 表示 $n$ 的全体**质因数**的 $1-p$ 的乘积。同时钦定 $\phi\left(1\right)=1$。

显然，它是积性函数，因为 $x$ 与 $y$ 互质时，$x$ 的质因数集合和 $y$ 的质因数集合不相交，且 $x\cdot y$ 的质因数集合是 $x$ 和 $y$ 的质因数集合的并集。

那么，$\frac{\phi\left(n\right)}{n}$ 也是积性函数，因为积性函数除以积性函数还是积性函数。

设 $F_n=\sum\limits_{d\mid n}\frac{\phi\left(d\right)}{d}$ 表示 $n$ 的全体**因子**的 $\frac{\phi\left(n\right)}{n}$ 之和，也是积性函数，因为它是两个积性函数的狄利克雷卷积。

- 当 $n$ 是质数的幂次，也就是存在 $p^a=n$ 且 $p$ 为质数时，$F_n=\frac{1}{n}$，因为：

$$\begin{aligned}F_n&=\sum_{d\mid n}\frac{\phi\left(d\right)}{d}\\&=\sum\limits_{i=0}^{a}\frac{\phi\left(p^i\right)}{p^i}\\&=1+\sum_{i=1}^a\frac{1-p}{p^i}\\&=1+\sum_{i=1}^a\left(\frac{1}{p^i}-\frac{1}{p^{i-1}}\right)\\&=1+\sum_{i=1}^a\frac{1}{p^i}-\sum_{i=0}^{a-1}\frac{1}{p^i}\\&=1+\frac{1}{p^a}-\frac{1}{p^0}\\&=\frac{1}{p^a}\\&=\frac{1}{n}\end{aligned}$$

- 当 $n$ 不是质数的幂次时，也可以通过积性函数的性质推得 $F_n=\frac{1}{n}$。

于是将 $\frac{1}{\gcd(A_k, A_v)}=F_{\gcd(A_k, A_v)}$ 用定义式展开：$f_v=A_v\cdot\sum\limits_{k=1}^{v-1}f_k\cdot A_k\cdot\sum\limits_{d\mid\gcd\left(A_k,A_v\right)}\frac{\phi\left(d\right)}{d}$。

设 $g_d=\sum\limits_{k\in\left[1,v\right),d\mid A_k} f_k\cdot A_k$，交换求和顺序：$f_v=A_v\cdot\sum\limits_{d\mid A_v}\frac{\phi\left(d\right)}{d}\cdot g_d$

所以枚举 $A_v$ 的因子 $d$，累加 $\frac{\phi\left(d\right)}{d}\cdot g_d$ 即可求出 $f_v$，并将 $f_v\times A_v$ 加入到 $g_{d\mid A_v}$ 中。

根据调和级数，可以证明时间复杂度为 $O\left(n\log\left(n\right)\right)$。

代码如下：

```c++
const int mod=998244353;
inline int ksm(int a,int b)
{
	int res=1;
	while(b)
	{
		if(b&1) res=(ll)res*a%mod;
		a=(ll)a*a%mod,b>>=1;
	}
	return res;
}
const int N=200001;
int n,phi[N],a[N],k[N],f[N],g[N];
vector<int> ys[N];
int main()
{
	n=read(),phi[1]=1;
	for(int i=1;i<=n;i++) a[i]=read();
	for(int i=1;i<=n;i++) for(int j=i;j<=n;j+=i) ys[j].push_back(i);  //存储每个数的非1因数 
	for(int i=2,minp=0;i<=n;i++)
	{
	    minp=ys[i][1];  //取最小因数，此时必然是质因数 
	    if(i/minp%minp==0) phi[i]=phi[i/minp];  //不造成新贡献 
	    else phi[i]=(ll)phi[i/minp]*(1ll-minp+mod)%mod;  //造成新贡献1-minp 
	}
	for(int i=1;i<=n;i++) k[i]=(ll)phi[i]*ksm(i,mod-2)%mod;  //phi(d)/d 
	f[1]=1ll;
	for(auto j:ys[a[1]]) g[j]=a[1];
	for(int i=2;i<=n;i++)
	{
	    for(auto j:ys[a[i]]) f[i]=(f[i]+(ll)g[j]*k[j]%mod)%mod;
	    f[i]=(ll)f[i]*a[i]%mod;
	    for(auto j:ys[a[i]]) g[j]=(g[j]+(ll)f[i]*a[i]%mod)%mod;
	    print(f[i]),putchar('\n');
	}
	return 0;
}
```

参考文献：[积性函数](https://www.cnblogs.com/Wuweizheng/p/8640319.html)。

---

### 题解 2：题解：AT_ndpc2026_l 最小公倍数

- 作者：dyc2022（UID 504093）
- 发布时间：2026-05-11 17:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nq5gp0z6

[更好的阅读体验](https://www.cnblogs.com/dyc2022/p/20015519)
***
一个非常简单的 $O(n \sqrt n)$ 做法。
***
假设 $f_i$ 表示 $1 \to i$ 的方案数。

$$
\begin{align}
f_i &= \sum_{j=1}^{i-1} f_j \cdot \operatorname{lcm}(a_i, a_j) \nonumber \\
&= a_i \sum_{j=1}^{i-1} \frac{f_j \cdot a_j}{\gcd(a_i, a_j)} \nonumber \\
&= a_i \sum_{g} \frac{1}{g} \sum_{j=1}^{i-1} [\gcd(a_i, a_j) = g] f_j \cdot a_j \nonumber \\
&= a_i \sum_{g} \frac{1}{g} \sum_{j=1}^{i-1} \left[\gcd\left(\frac{a_i}{g}, \frac{a_j}{g}\right) = 1 \right] f_j \cdot a_j \nonumber \\
&= a_i \sum_g \frac{1}{g} \sum_{j=1}^{i-1} \left(\sum_d [dg \mid a_i][dg \mid a_j] \mu(d)\right) f_j \cdot a_j \nonumber \\
&= a_i \sum_g \frac{1}{g} \sum_d [dg \mid a_i] \mu(d) \sum_{j=1}^{i-1}[dg \mid a_j] f_j \cdot a_j \nonumber \\
&=a_i \sum_s [s \mid a_i] \left(\sum_{j=1}^{i-1}[s \mid a_j] f_j \cdot a_j\right) \left(\sum_{g} [g \mid s] \frac{1}{g} \cdot \mu \left(\frac{s}{g}\right)\right) \nonumber
\end{align}
$$

我们对于每个 $s$，分别预处理 $\sum\limits_{g} [g \mid s] \frac{1}{g} \cdot \mu \left(\frac{s}{g}\right)$ 和 $\sum\limits_{j=1}^{i-1}[s \mid a_j] f_j \cdot a_j$ 两项即可做到 $O(n \sqrt n)$ 的复杂度。

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define N 200006
#define MOD 998244353
using namespace std;
inline void add(int &x,int y) {x+=y,x-=x>=MOD?MOD:0;}
int n,a[N],f[N],inv[N],coef[N],sum[N];
int mu[N],vis[N],tot,prime[N];
int qpow(int x,int y=MOD-2)
{
	int ret=1;
	for(;y;y>>=1,x=1ll*x*x%MOD)if(y&1)ret=1ll*ret*x%MOD;
	return ret;
}
vector<int> get(int x)
{
	vector<int> ret;
	for(int i=1;i*i<=x;i++)if(x%i==0)
	{
		ret.push_back(i);
		if(i*i!=x)ret.push_back(x/i);
	}
	return ret;
}
void sieve()
{
	mu[1]=1;
	for(int i=2;i<N;i++)
	{
		if(!vis[i])prime[++tot]=i,mu[i]=MOD-1;
		for(int j=1;j<=tot&&i*prime[j]<N;j++)
		{
			vis[i*prime[j]]=1;
			if(i%prime[j]==0) {mu[i*prime[j]]=0; break;}
			mu[i*prime[j]]=(MOD-mu[i])%MOD;
		}
	}
}
void update(int i)
{
	vector<int> d=get(a[i]);
	for(int j:d)add(sum[j],1ll*f[i]*a[i]%MOD);
}
main()
{
	scanf("%d",&n),sieve();
	for(int i=1;i<=n;i++)scanf("%d",&a[i]);
	for(int i=1;i<N;i++)
	{
		inv[i]=qpow(i);
		vector<int> d=get(i);
		for(int j:d)add(coef[i],1ll*inv[j]*mu[i/j]%MOD);
	}
	f[1]=1,update(1);
	for(int i=2;i<=n;i++)
	{
		vector<int> d=get(a[i]);
		for(int j:d)add(f[i],1ll*sum[j]*coef[j]%MOD);
		f[i]=1ll*f[i]*a[i]%MOD;
		update(i),printf("%d\n",f[i]);
	}
	return 0;
}
```

---

### 题解 3：AT_ndpc2026_l 最小公倍数 题解

- 作者：So_noSlack（UID 692287）
- 发布时间：2026-05-11 14:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r7lx785t

有一些对 [这篇题解](https://www.luogu.com.cn/article/bnvbbdtk) 的补充说明。

首先朴素的转移是容易的，令 $f_i$ 表示 $1 \to i$ 的路径数，那么有：

$$
f_i = \sum_{j<i} f_j \text{lcm} (a_i, a_j)
$$

可以接近 $O(n^2)$ 转移，考虑优化。

$$
\begin{align}
f_i &= \sum_{j<i} f_j \frac{a_ia_j}{\gcd(a_i, a_j)} \\
&= a_i \sum_{j<i} \frac{f_j a_j}{\gcd(a_i, a_j)} \\
\end{align}
$$

这里有一个经典 trick，把 $\gcd$ 拆成若干个因子贡献和，即 $\frac{1}{\gcd(x,y)} = \sum\limits_{d \mid x \land d \mid y} \mu(d)$。

考虑 $\mu(x)$ 怎么算，因为这个函数满足 $\sum\limits_{d \mid x} \mu(d) = \frac{1}{x}$，可以推一下式子：

$$
\begin{align}
\sum_{d \mid x} \mu(d) &= \frac{1}{x} \\
\mu(x) &= \frac{1}{x} - \sum_{d \mid x \land d \ne x} \mu(d)
\end{align}
$$

预处理每个数的因子，就可以 $O(n \log n)$ 递推，于是就有：

$$
\begin{align}
f_i &= a_i \sum_{j<i} \frac{f_j a_j}{\gcd(a_i, a_j)} \\
&= a_i \sum_{j<i} \left(f_j a_j \sum_{d \mid a_i \land d \mid a_j} \mu(d)\right) \\
&= a_i \sum_{j<i} \sum_{d \mid a_i \land d \mid a_j} f_j a_j \mu(d) \\
&= a_i \sum_{d \mid a_i} \sum_{j < i \land d \mid a_j} f_j a_j \mu(d) \\
\end{align}
$$

然后这里还有一个小 trick，我们记录每个 $d$ 对于 $f_i$ 的贡献函数 $g_{i,d}$，即：

$$
g_{i,d} = \sum_{j<i \land d \mid a_j} f_j a_j \mu(d) \\
f_i = a_i \sum_{d \mid a_i} g_{i,d}
$$

把 $g_{i,d}$ 改成递推式：

$$
g_{i,d} = 
\left\{\begin{matrix}
 g_{i-1,d} + f_i a_i \mu(d) & d \mid a_i \\
 g_{i-1,d} & d \nmid a_i
\end{matrix}\right.
$$

发现 $g_{i,d}$ 是逐层转移的，可以省去第一维，每次更新完 $f_i$ 之后更新每个 $g_d$，自然就满足 $j<i$ 的限制。

另外记得预处理每个数的所有因子，不然时间复杂度是 $O(n \sqrt n)$，由于所有数的因子个数是 $O(n \log n)$ 级别的，所以预处理完总的时间复杂度就是 $O(n \log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define N 200005
#define MOD 998244353

ll n, inv[N], a[N], u[N], g[N], f[N];
vector<ll> v[N];

int main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n; u[1] = f[1] = 1, inv[1] = 1;
	for(int i = 2; i <= n; i ++) 
		inv[i] = (MOD - MOD / i * inv[MOD % i] % MOD) % MOD;
	for(int i = 1; i <= n; i ++) cin >> a[i];
	for(int i = 1; i <= n; i ++) for(int j = i; j <= n; j += i) v[j].push_back(i);
	for(int i = 1; i <= n; i ++) {
		ll res = inv[i];
		for(auto d : v[i]) if(d != i) res = (res - u[d] + MOD) % MOD;
		u[i] = res;
	}
	for(auto d : v[a[1]]) g[d] = (g[d] + u[d] * f[1] % MOD * a[1] % MOD) % MOD;
	for(int i = 2; i <= n; i ++) {
		for(auto d : v[a[i]]) f[i] = (f[i] + g[d]) % MOD;
		f[i] = f[i] * a[i] % MOD;
		for(auto d : v[a[i]]) g[d] = (g[d] + u[d] * f[i] % MOD * a[i] % MOD) % MOD;
	}
	for(int i = 2; i <= n; i ++) cout << f[i] << "\n";
	return 0;
}
```

---

### 题解 4：AT ndpc L

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wh017wkf

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## L

这个题有非常显然的 $dp$：$dp_v$ 表示 $1$ 到 $v$ 的方案总数。但是时间复杂度是 $O(n^2)$ 的，考虑优化。

运用 $\operatorname{lcm}(x,y) = \frac{x \cdot y}{\gcd(x,y)}$，令 $w_u=a_u\times dp_u$，有 $dp_v=a_v\times \sum\limits_{u=1}^{v-1} \frac{w_u}{\gcd(a_u,a_v)}$。

记函数 $g$，使得 $\frac{1}{k}=\sum\limits_{d|k} g(d)$。得到 $g(n)=\frac{1}{n}\sum\limits_{d|n}\mu(d)\times d$。

所以 $\frac{1}{\gcd(a_u,a_v)}=\sum\limits_{\substack{d|a_u \\ d|a_v}} g(d)$。

可以得到：
$$
\begin{aligned}
dp_v&=a_v\sum\limits_{u<v}w_u\sum\limits_{\substack{d|a_u \\ d|a_v}} g(d) \\
&=A_v \sum_{d|A_v} g(d) \left( \sum\limits_{\substack{u<v \\ d|A_u}} w_u \right)
\end{aligned}
$$

于是又记 $f(d)=\sum\limits_{\substack{u<v \\ d|A_u}} w_u$，随着 $v$ 的增大而维护。到这里，我们已经可以做了。具体形如维护 $f(d)$ 并且枚举因子 $d$ 即可计算 $dp$ 值。

时间复杂度 $O(n\log n)$。

```cpp
#include<iostream>
#include<vector>
using namespace std;
#define int long long
const int N = 2e5 + 5;
const int mod = 998244353;

int n,a[N],pri[N],cnt,mu[N],g[N],dp[N],w[N],f[N],inv[N];
vector<int> di[N];
bool vis[N];

signed main()
{
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    cin >> n;
    for(int i=1;i<=n;i++) cin >> a[i];
    mu[1] = 1;
    for(int i=2;i<=n;i++)
    {
        if(!vis[i]) pri[++cnt] = i, mu[i] = -1;
        for(int j=1;j<=cnt&&i*pri[j]<=n;j++)
        {
            vis[i*pri[j]] = 1;
            if(i % pri[j] == 0) {mu[i*pri[j]] = 0; break;}
            mu[i*pri[j]] = -mu[i];
        }
    }
    for(int i=1;i<=n;i++)
        for(int j=i;j<=n;j+=i)
            g[j] += mu[i] * i, di[j].push_back(i);
    inv[1] = 1; for(int i=2;i<=n;i++) inv[i] = mod - (mod / i) * inv[mod%i] % mod;
    for(int i=1;i<=n;i++) g[i] = (g[i] * inv[i] % mod + mod) % mod;
    dp[1] = 1; w[1] = dp[1] * a[1];
    for(auto j : di[a[1]]) f[j] = (f[j] + w[1]) % mod;
    for(int i=2;i<=n;i++)
    {
        int sum = 0; for(auto j : di[a[i]]) sum = (sum + f[j] * g[j]) % mod;
        dp[i] = a[i] * sum % mod; w[i] = dp[i] * a[i] % mod;
        for(auto j : di[a[i]]) f[j] = (f[j] + w[i]) % mod;
    }
    for(int i=2;i<=n;i++) cout << dp[i] << '\n';
    return 0;
}
```

---

### 题解 5：题解：AT_ndpc2026_l 最小公倍数

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-09-02 08:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k3kf8rzl

转自 [Next DP Contest 小记](https://www.luogu.com.cn/article/9gq6cc64)。有改动。

与一般的题解不太相同，这是针对有基础选手划分阶段逐步提示的题解。

如果不借助莫比乌斯反演直接得到这个 dp 做法，那注意力有点可怕。

::::info[类型]

我也说不清楚。

偏构造，与容斥相关的 dp。

::::

::::info[定义]

定义 $g_u$ 表示贡献系数，满足 $\displaystyle{\sum_{d \mid u}g_d} = \dfrac{1}{u}$
。

$f_u$ 表示到达为 $u$ 倍数所有点的方案数乘点权（即 $A_i$）之和。

$ans_u$ 表示走到点 $u$ 的方案数。

::::

::::info[转移]

$g_u = \dfrac{1}{u} - \displaystyle{\sum_{d \mid u} g_d}$；

$f_u = \displaystyle{\sum_{u \mid d} d \cdot ans_d}$；

$ans_u = u \cdot \displaystyle{\sum_{d \mid u}f_d \cdot g_d}$。

这样刚好不重不漏。

::::

::::info[结果]

$ans$ 数组即为结果。

::::

::::info[参考代码]

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n, a[200005], f[200005], g[200005];
vector<int> vec[200005];
const int mod = 998244353;
int qpow(int x, int k){
	int ans = 1;
	while (k){
		if (k & 1)
			ans = ans * x % mod;
		x = x * x % mod;
		k >>= 1;
	}
	return ans;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++)
		cin >> a[i];
	for (int i = 1; i <= n; i++){
		g[i] = (g[i] + qpow(i, mod - 2)) % mod;
		vec[i].emplace_back(i);
		for (int j = (i << 1); j <= n; j += i){
			g[j] = (g[j] - g[i] + mod);
			vec[j].emplace_back(i);
		}
	}
	for (auto u : vec[a[1]])
		f[u] = (f[u] + a[1]) % mod;
	for (int i = 2; i <= n; i++){
		int ans = 0;
		for (auto u : vec[a[i]])
			ans = (ans + f[u] * g[u]) % mod;
		ans = ans * a[i] % mod;
		cout << ans << "\n";
		ans = ans * a[i] % mod;
		for (auto u : vec[a[i]])
			f[u] = (f[u] + ans) % mod;
	}
	return 0;
}
```

::::

---

### 题解 6：题解：AT_ndpc2026_l 最小公倍数

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-05-13 06:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ibyj13xr

首先可以瞬间想到一个简单的 DP：设 $f_i$ 为 $1 \to i$ 的路径数量。有：

$$f_i=\begin{cases}
1 & i=1 \\
\sum\limits_{1 \le j < i} f_j \cdot \operatorname{lcm}(p_i,p_j) & 2 \le i \le n
\end{cases}
$$

这个做法的时间复杂度为 $O(n^2)$，无法通过，考虑优化。

考虑推一下 $\sum\limits_{1 \le j < i} f_j \cdot \operatorname{lcm}(p_i,p_j)$，如下：

$$
\begin{align}
&\sum_{1 \le j < i} f_j \cdot \operatorname{lcm}(p_i,p_j) \\
=&\sum_{1 \le j < i} \dfrac{ f_j \cdot p_i \cdot p_j}{\gcd(p_i,p_j)} \\
=& p_i \cdot \left( \sum_{1 \le j < i} \dfrac{f_j \cdot p_j}{\gcd(p_i,p_j)} \right) \\
=&p_i \cdot \left( \sum_{k \mid p_i} \sum_{\begin{subarray}{l}1 \le j \le i \\ k \mid p_j\end{subarray}} \dfrac{f_j \cdot p_j}{k} \cdot [\gcd(p_i,p_j)=k] \right) \\
=&p_i \cdot \left( \sum_{k \mid p_i} \sum_{\begin{subarray}{l}1 \le j \le i \\ k \mid p_j\end{subarray}} \dfrac{f_j \cdot p_j}{k} \cdot \left[\gcd\left(\dfrac{p_i}{k},\dfrac{p_j}{k}\right)=1\right] \right) \\
=&p_i \cdot \left( \sum_{k \mid p_i} \sum_{\begin{subarray}{l}1 \le j \le i \\ k \mid p_j\end{subarray}} \dfrac{f_j \cdot p_j}{k} \cdot \left( \sum_{\begin{subarray}{l} (k \cdot l) \mid p_i \\ (k \cdot l) \mid p_j \end{subarray}} \mu(l) \right) \right) \\
=&p_i \cdot \left( \sum_{(k \cdot l) \mid p_i} \dfrac{\mu(l)}{k} \cdot \left( \sum_{\begin{subarray}{l}1 \le j \le i \\ (k \cdot l) \mid p_j\end{subarray}} f_j \cdot p_j \right) \right)
\end{align}
$$

现在考虑这样计算 $f_i$：

枚举所有的正整数对 $(u,v)$，满足 $(u \cdot v) \mid p_i$，将 $f_i$ 加上 $\dfrac{\mu(u)}{v} \cdot \left( \sum\limits_{\begin{subarray}{l}1 \le j \le i \\ (u \cdot v) \mid p_j\end{subarray}} f_j \cdot p_j \right)$。最后 $f_i \gets p_i \cdot f_i$。

瓶颈在于需要快速求出 $\sum\limits_{\begin{subarray}{l}1 \le j \le i \\ (u \cdot v) \mid p_j\end{subarray}} f_j \cdot p_j$ 的值。

设这个值为 $s_{u \cdot v}$。每次计算出 $f_i$ 时，将所有 $d \mid i$ 的 $s_d$ 加上 $f_i \cdot p_i$，由于 $p$ 是一个排列，所以更新次数为 $O(n \log n)$，这样就可以 $O(1)$ 查询原式的值了。

此时复杂度瓶颈在于枚举 $(u \cdot v) \mid p_i$。由于 $p$ 是一个排列，所以总次数为 $\sum\limits_{1 \le i \cdot j \le n} \left\lfloor \dfrac{n}{i \cdot j} \right\rfloor$ 的，时间复杂度 $O(n \log^2 n)$。

代码超级短：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=200100,p=998244353;
vector<int> ys[N]; vector<pair<int,int>> yys[N];
int n,q[N],mu[N],pr[N],dp[N],inv[N],s[N];
int main(){
	cin>>n; for(int i=1;i<=n;i++) cin>>q[i];
	for(int i=1;i<=n;i++) mu[i]=1;
	for(int i=2;i<=n;i++) if(!pr[i]){
		mu[i]=-1; for(int j=2;i*j<=n;j++)
			mu[i*j]=j%i==0?0:mu[i*j]*-1,pr[i*j]=1;
	}
	inv[0]=inv[1]=1; for(int i=2;i<=n;i++) inv[i]=1ll*(p-p/i)*inv[p%i]%p;
	for(int i=1;i<=n;i++) for(int j=1;i*j<=n;j++) ys[i*j].push_back(i);
	for(int i=1;i<=n;i++) for(int j=1;i*j<=n;j++) for(int k=1;i*j*k<=n;k++) yys[i*j*k].push_back({i,j});
	dp[1]=1; for(int u:ys[q[1]]) s[u]=(s[u]+q[1])%p;
	for(int i=2;i<=n;i++){
		for(auto [u,v]:yys[q[i]]) dp[i]=(dp[i]+1ll*(mu[u]+p)*inv[v]%p*s[u*v]%p)%p; dp[i]=1ll*dp[i]*q[i]%p;
		for(int u:ys[q[i]]) s[u]=(s[u]+1ll*dp[i]*q[i]%p)%p; cout<<dp[i]<<'\n';
	}
	return 0;
}
```

---

### 题解 7：题解：AT_ndpc2026_l 最小公倍数

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-05-07 11:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a4xas21o

根据公式：两个数的最小公倍数是两个数的乘积除以最大公约数。

我们可以开一个桶，$sum_i$ 表示我们已经算出的所有 $i$ 的倍数 $j$，$j\times dp_j$ 之和。

如果直接对于 $x$ 的所有因子 $y$，把 $sum_y\times\frac{x}{y}$ 加起来赋值给 $dp_x$ 是错误的，因为我们会出现重复，最大公约数的约数是公约数，因此我们可以对 $y^{-1}$ 做个因数去重即可。

具体细节见代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define M 998244353
#define int long long
#define N 200010
int Pow (int a,int n){
	int ans=1;
	while (n){
		if (n&1) ans=ans*a%M;
		a=a*a%M; n>>=1;
	}
	return ans;
}
vector <int> vc[N];
int dp[N],sum[N],ans[N],a[N];
signed main(){
	int n; cin>>n;
	for (int i=1; i<=n; i++){
		dp[i]=(dp[i]+Pow(i,M-2))%M;
		vc[i].push_back(i); 
		for (int j=i+i; j<=n; j+=i){
			vc[j].push_back(i);
			dp[j]=(dp[j]-dp[i]+M)%M;
		}
	}
	for (int i=1; i<=n; i++){
		cin>>a[i];
		if (i==1) ans[i]=1;
		else for (auto x:vc[a[i]]) ans[i]=(ans[i]+sum[x]*dp[x]%M*a[i])%M;
		for (auto x:vc[a[i]]) sum[x]=(sum[x]+ans[i]*a[i])%M;
		if (i>1) cout<<ans[i]<<"\n";
	}
} 
```

---

