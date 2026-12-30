# AT_abc295_e [ABC295E] Kth Number

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc295_e

## 题目描述

有一个长度为 $N$ 的数列 $A=(A_1,A_2,\dots,A_N)$，其中每个元素都是 $0$ 到 $M$ 之间的整数。

现在，すぬけくん将依次进行以下两个操作：

1. 对于所有满足 $A_i=0$ 的 $i$，独立且等概率地选择一个 $1$ 到 $M$ 之间的整数，将 $A_i$ 替换为该整数。
2. 将数列 $A$ 按升序排序。

请输出すぬけくん完成操作 1 和 2 后 $A_K$ 的期望值，结果对 $998244353$ 取模。

“对 $998244353$ 取模输出期望值” 的意思是：可以证明，所求期望值一定是有理数。在本题的约束下，设其为 $\frac{P}{Q}$，其中 $P$ 和 $Q$ 互质。则存在唯一的整数 $R$ 满足 $R \times Q \equiv P \pmod{998244353}$ 且 $0 \leq R < 998244353$。请输出这个 $R$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $M$ $K$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

请输出すぬけくん完成操作 1 和 2 后 $A_K$ 的期望值，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
3 5 2
2 0 4
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2 3 1
0 0
```

### 样例输出 #2

```text
221832080
```

### 样例输入 #3

```text
10 20 7
6 5 0 2 0 0 0 15 0 0
```

### 样例输出 #3

```text
617586310
```

## 提示

## 约束

- $1\leq K\leq N\leq 2000$
- $1\leq M\leq 2000$
- $0\leq A_i\leq M$
- 输入均为整数

## 样例解释 1

すぬけくん在操作 1 中将 $A_2$ 替换为 $1$ 到 $5$ 之间的整数。设该整数为 $x$，则：
- 当 $x=1,2$ 时，操作 1 和 2 后 $A_2=2$。
- 当 $x=3$ 时，操作 1 和 2 后 $A_2=3$。
- 当 $x=4,5$ 时，操作 1 和 2 后 $A_2=4$。

因此，$A_2$ 的期望值为 $\frac{2+2+3+4+4}{5}=3$。

## 样例解释 2

期望值为 $\frac{14}{9}$。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：abc295_e-Kth Number

- 作者：BigJoker（UID 364122）
- 发布时间：2023-03-31 21:17
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/vnpa6or8

概率。

假设第 $k$ 大的数为 $X$，并且 $X\in[1,m]$，根据求随机变量的公式就是。

$X=\sum_{i=1}^{m}i\times P(X=i)$

这个很基本，我们需要推导一下。

$\begin{aligned}X&=\sum_{i=1}^{m}i\times P(X=i)\\&=\sum_{i=1}^{m} \sum_{j=1}^{i}P(X=i)\\&=\sum_{i=1}^{m}\sum_{j=i}^{m}P(X=j)\\&=\sum_{i=1}^{m}P(X\ge i)\end{aligned}$

发现其实算 $\ge i$ 的概率其实是很好算的。

首先枚举 $i\in[1,m]$，然后由于 $i$ 是第 $k$ 大，所以至少有 $n-k+1\ge i$，记作 $q$，确定 $a$ 中有多少个已经确定的数 $\ge i$，记作 $s$。

如果 $s\ge q$，那么证明 $P(x\ge i)=1$，答案加上 $1$ 即可；否则至少需要 $q-s$ 个 $a_i=0$ 的位置上的数来填充，那么枚举 $j\in[q-s,z]$，$z$ 表示 $a_i=0$ 的总数量。表示选择 $j$ 个数填充 $\ge i$ 的，那么它的概率可以表示为。

$$\binom{z}{j}\times \frac{(m-i+1)^j}{m^j}\times \frac{(i-1)^{z-j}}{m^{z-j}}$$

将答案累加上述值即可。

所以最后的答案为，当然式子中有概率为 $1$ 的要特判一下：

$$\sum_{i=1}^{m}\sum_{j=q-s}^{z}\binom{z}{j}\times \frac{(m-i+1)^j}{m^j}\times \frac{(i-1)^{z-j}}{m^{z-j}}$$

---

### 题解 2：ABC295E 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-03-29 20:51
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7znkrik2

首先有经典结论 $E[x]=\sum_iP(x\ge i)$。枚举 $i$，为了保证第 $k$ 小比 $i$ 大，数列中必须要有 $n-k+1$ 个数 $\ge i$。先扣减掉数列中原先就 $\ge i$ 的数，再从 $0$ 中选即可得到答案。设还需要 $x$ 个数，共有 $y$ 个 $0$，先特判 $0$ 不够与不需要再选的情况，就可以计算出答案为：

$$\sum^y_{j=x}\binom yj\left(\dfrac{m-i+1}m\right)^j\left(\dfrac{i-1}m\right)^{y-j}$$

另外提醒下和我一样用递推的人，$i=1$ 时 $i-1$ 没有逆元。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e3 + 10;
const int mod = 998244353;

inline 
ll qpow(ll b, ll p) {
	ll res = 1;
	while (p) {
		if (p & 1) res = res * b % mod;
		b = b * b % mod, p >>= 1;
	}
	return res;
}

ll c[MAXN][MAXN];

inline 
void init(int n) {
	for (int i = 0; i <= n; i++) c[i][0] = 1;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= i; j++) c[i][j] = (c[i - 1][j] + c[i - 1][j - 1]) % mod;
	}
}

int n, m, k, a[MAXN];

ll ans = 1, t, p, iq;

int main() {
	scanf("%d%d%d", &n, &m, &k), init(n);
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
	for (int i = 2, x, y; i <= m; i++) {
		x = n - k + 1, y = 0;
		for (int j = 1; j <= n; j++) x -= a[j] >= i, y += !a[j];
		if (x > y || x < 0) { ans += x < 0; continue; }
		p = (m - i + 1) * qpow(m, mod - 2) % mod, iq = mod + 1 - p;
		t = qpow(p, x) * qpow(iq, y - x) % mod, iq = qpow(iq, mod - 2);
		for (int j = x; j <= y; j++) ans = (ans + c[y][j] * t % mod) % mod, t = t * p % mod * iq % mod;
	}
	printf("%lld", ans);
}
```

---

### 题解 3：题解：AT_abc295_e [ABC295E] Kth Number

- 作者：Suin_tryin（UID 936388）
- 发布时间：2026-11-25 14:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t6w4zya4

### [AT\_abc295\_e](https://www.luogu.com.cn/problem/AT_abc295_e) \[ABC295E] Kth Number 

> 给一个长为 $n$，值域 $[1,m]$ 的序列 $A$，其中有一些位置未确定。求排序后 $A_k$ 期望。
>
> $1\le n,m \le 2000$，4s，1G

根据期望线性性，只需对于每个 $x$，求出 $A_k=x$ 的概率。

首先求 $A_k =x$ 的概率是比较困难的，可以退一步求 $A_k \ge x$ 的概率。

$$
\begin{aligned}
&\sum P(A_k=x)\times x\\
=&\sum (P(A_k \ge x)-P(A_k \ge x+1))\times x \\
=&\sum P(A_k \ge x)
\end{aligned}
$$

也就是求 $\le x-1$ 的数有 $<i$ 个的概率。

设 $f_{i,j}$ 表示 $\le i$ 的数有 $j$ 个的概率，假设有 $c_0$ 个未确定位置，已经确定的有 $s$ 个 $\le i$，枚举 $p = j-s$ 表示未确定位置中还需要 $p$ 个 $\le i$ 的数。

$$
f_{i,p+s}=\binom{c_0}{p}\dfrac{i^p(m-i)^{c_0-p}}{m^{c_0}}
$$

那么 $\le i$ 的数有 $<k$ 个的概率只要对 $f_i$ 求前缀和即可。

答案即为

$$
\sum \limits_{i=1}^{m}\sum\limits_{j=0}^{k-1} f_{i-1,j}
$$

我的代码没算 $f_{0,0}=1$ 所以又补了一个 $+1$。

[code](https://atcoder.jp/contests/abc295/submissions/81072928)

---

### 题解 4：题解：AT_abc295_e [ABC295E] Kth Number

- 作者：2huk（UID 748509）
- 发布时间：2025-09-19 09:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pbbhafcq

~~这场我切了前三个题。~~

要求的是第 $k$ 小的期望。即 $\sum_a a_k$。

$$
\begin{aligned}
\sum_a a_k &= \sum_a \sum_{i=1}^{a_k}1 \\
&= \sum_{i=1}^n \sum_a [a_k \ge i]
\end{aligned}
$$

其中 $a_k \ge i$ 这个条件，等价与 $a$ 中有至少 $n-k+1$ 个数不小于 $i$。这个随便计数一下就做完了。

具体的，令 $a$ 中 $0$ 的位置有 $x$ 个，$a$ 中原本 $\ge i$ 的位置有 $y$ 个。那么答案为：

$$
\sum_{j=\max(n-k+1, y)}^{x+y} \dbinom x{j-y} (m-i+1)^{j-y} (i-1)^{x-(j-y)}
$$

```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

const int N = 1989 + 64, P = 998244353;

int fpm(int a, int b = P - 2) {
	if (b < 0) return 1;
	int res = 1;
	while (b) {
		if (b & 1) res = 1ll * res * a % P;
		b >>= 1, a = 1ll * a * a % P; 
	}
	return res;
}

int fac[N], inv[N];

void init(int n = N - 1) {
	fac[0] = 1;
	for (int i = 1; i <= n; ++ i ) fac[i] = 1ll * fac[i - 1] * i % P;
	inv[n] = fpm(fac[n]);
	for (int i = n - 1; ~i; -- i ) inv[i] = 1ll * inv[i + 1] * (i + 1) % P;
}

int C(int n, int m) {
	return n >= m && m >= 0 ? 1ll * fac[n] * inv[m] % P * inv[n - m] % P : 0;
}

int n, m, k, a[N], x;

signed main() {
	init();
	cin >> n >> m >> k;
	for (int i = 1; i <= n; ++ i ) {
		cin >> a[i];
		x += !a[i];
	}
	int res = 0;
	for (int i = 1; i <= m; ++ i ) {
		int y = 0;
		for (int j = 1; j <= n; ++ j ) y += a[j] >= i;
		int ans = 0;
		for (int j = max(n - k + 1, y); j <= y + x; ++ j ) {
			ans = (ans + 1ll * C(x, j - y) * fpm(m - i + 1, j - y) % P * fpm(i - 1, x - (j - y)) % P) % P;
		}
		res = (res + ans) % P;
	}
	cout << 1ll * res * fpm(fpm(m, x)) % P;
	return 0;
}
```

---

### 题解 5：题解：AT_abc295_e [ABC295E] Kth Number

- 作者：KaedeTwilight（UID 1037841）
- 发布时间：2026-09-17 16:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/45i19a2r

# solution
发现这个期望很假，可以直接考虑求总和。

钦定 $a_{k}=x$，直接求不好求，定 $g_{x}$ 表示 $a_{k} \ge x$ 的方案数，然后差分一下即可。

考虑怎么求 $g$。发现限制形如至少有若干个原本是 $0$ 的位置要填 $\ge i$。直接枚举恰有几个原本是 $0$ 的位置要填 $\ge i$，对 $g$ 的贡献就是 $\binom{cnt}{j}\times (m-i+1)^j \times (i-1)^{cnt-j}$，其中 $cnt$ 表示 $\sum_{i=1}^n[a_{i}=0]$。

然后我们就做完了，设 $O(n)=O(m)$，则时间复杂度 $O(n^2\log n)$，代码非常好写，改改实现可以轻松 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353,N=2026;
int ans=0,n,m,k,a[N],cnt=0,g[N],sum[N],inv[N];
int qpow(int x,int y)
{
	if(y==0)
	{
		return 1;
	} 
	if(y==1)
	{
		return x;
	}
	int res=qpow(x,y>>1);
	return res*res%mod*qpow(x,y&1)%mod;
}
int C(int x,int y)
{
	return sum[y]*inv[y-x]%mod*inv[x]%mod;
}
signed main()
{
	cin>>n>>m>>k;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		if(a[i]==0)
		{
			cnt++;
		}
	}
	sum[0]=inv[0]=1;
	for(int i=1;i<=n;i++)
	{
		sum[i]=sum[i-1]*i%mod;
	}
	inv[n]=qpow(sum[n],mod-2);
	for(int i=n-1;i>=1;i--)
	{
		inv[i]=inv[i+1]*(i+1)%mod;
	}
	for(int i=1;i<=m;i++)
	{
		int res=0;
		//a_{k}至少为i->至少n-k+1个数>=i
		for(int j=1;j<=n;j++)
		{
			if(a[j]>=i)
			{
				res++;	
			}	
		} 
		//0中至少n-k+1-res个>=i 
		for(int j=max(0ll,n-k+1-res);j<=cnt;j++)
		{
			//0中恰好j个>=i
			g[i]=(g[i]+C(j,cnt)*qpow(m-i+1,j)%mod*qpow(i-1,cnt-j))%mod; 
		}
	}
	for(int i=1;i<=m;i++)
	{
		ans=(ans+(g[i]-g[i+1])*i)%mod;
	}
	cout<<ans*qpow(qpow(m,cnt),mod-2)%mod;
	return 0;
}
```

---

### 题解 6：题解：AT_abc295_e [ABC295E] Kth Number

- 作者：stripe_python（UID 928879）
- 发布时间：2026-09-13 22:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l3e4wb74

> 给定长为 $n$ 的序列 $a_i$，值域为 $[0,m]$。对于每个 $a_i=0$ 的位置 $i$，独立等概率地选择 $x \in [1,m]$ 令 $a_i \gets x$。求第 $k$ 小数的期望值，对 $998244353$ 取模。
>
> $k,n,m \le 2 \times 10^3$，4 秒，1024 MB。

01 转化 trick。观察如下代数式
$$
\sum_{a} a_k=\sum_{a}\sum_{i=1}^{m} [i \le a_k] = \sum_{i=1}^m \sum_a [i \le a_k]
$$
考虑枚举 $i \in [1,m]$，对 $i \le a_k$ 的 $a$ 序列计数。不妨计数 $a_k<i$ 的 $a$ 序列数目。

设初始空位有 $c$ 个，原本 $<i$ 的数有 $x$ 个。枚举最终 $<i$ 的位置的数目 $j$，进行分步计数：

- 从 $c$ 个空位中选择 $j-x$ 个，方案数 $\dbinom{c}{j-x}$。
- 给 $j-x$ 个空位填入 $1 \sim i-1$ 中的数，方案数 $(i-1)^{j-x}$。
- 给 $c-(j-x)$ 个空位填入 $i \sim m$ 中的数，方案数 $(m-i+1)^{c-j+x}$。

由乘法原理合并，写出答案式
$$
\sum_{i=1}^m\left( m^c-\sum_{j =\max(x,k)}^{c+x} \binom{c}{j-x}(i-1)^{j-x}(m-i+1)^{c-j+x}\right)
$$
除以 $m^c$ 即为期望。复杂度 $O(nm)$。

---

### 题解 7：AT_abc295_e 做题记录

- 作者：yang_cm（UID 715447）
- 发布时间：2026-06-03 21:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wa9tbbk3

> [传送门](https://www.luogu.com.cn/problem/AT_abc295_e)

概率题。

求解一个随机变量（排序后的第 $k$ 大/小值的期望），通常我们可以做如下转化。

对于一个取值在 $[1,M]$ 中的非负整数随机变量 $X$，计算其期望值：

$$
\begin{aligned}
E[X]&=\sum_{i=1}^{M}i\times P(X=i)=\sum_{i=1}^{M}\sum_{j=1}^{i}P(X=i)\\
&=\sum_{i=1}^{M}\sum_{j=i}^{M}P(X=j)=\sum_{i=1}^{M}P(X\ge i)
\end{aligned}
$$

对于本题，$X$ 就是排序后的 $a_k$，因此，我们需要计算对于每个 $x\in[1,M]$，排序后 $a_k\ge x$ 的概率。

在一个升序的数组中，$a_k\ge x$ 等价于「数组中 $\ge x$ 的元素的个数不少于 $n-k+1$ 个」，令 $L=n-k+1$，现在希望计算：有多少种填法，使得最终数组中 $\ge x$ 的数至少有 $L$ 个。

对于序列中不为 $0$ 的数，我们只需要统计大于等于 $x$ 的个数 $cnt_{\ge}$，然后统计为 $0$ 的个数，记为 $Z$。

然后现在我们要从 $Z$ 个数中选出 $L - cnt_{\ge}$ 个使其变为大于等于 $x$ 的数。

这是一个二项分布，容易得到

$$
P(a_k\ge x)=\sum_{i=\max(0,L-cnt_{\ge})}^{Z}{Z\choose i}\cdot p^{i}\cdot (1-p)^{Z-i}
$$

其中 $p$ 表示对于一个 $0$ 填入的数大于等于 $x$ 的概率。

最后对于 $x\in[1,M]$ 求 $P(a_k\ge x)$ 的和即可。

:::success[参考实现]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

constexpr int mod = 998244353;
constexpr int MAXN = 2e3 + 10;

int qpow(int a, int b) {
   int res = 1;
   while (b) {
      if (b & 1) res = res * a % mod;
      a = a * a % mod;
      b >>= 1;
   }
   return res;
}
int inv(int x) { return qpow(x, mod - 2); }

int F[MAXN], iF[MAXN];

void precompute() {
   F[0] = 1, iF[0] = 1;
   for (int i = 1; i < MAXN; i ++) F[i] = (F[i - 1] * i) % mod;
   iF[MAXN - 1] = inv(F[MAXN - 1]);
   for (int i = MAXN - 2; i >= 1; i --) iF[i] = (iF[i + 1] * (i + 1)) % mod;
}

int nCr(int n, int r) {
   if (r < 0 || r > n) return 0;
   return F[n] * iF[r] % mod * iF[n - r] % mod;
}

int n, m, k, a[MAXN];

signed main() {
   cin.tie(0) -> sync_with_stdio(0);
   precompute(); cin >> n >> m >> k;
   int Z = 0;
   for (int i = 1; i <= n; i ++) {
      cin >> a[i];
      Z += (a[i] == 0);
   }
   int ans = 0, L = n - k + 1;
   for (int x = 1; x <= m; x ++) {
      int cnt_ge = 0;
      for (int i = 1; i <= n; i ++) cnt_ge += (a[i] >= x);
      if (cnt_ge + Z < L) continue;
      int need = (L - cnt_ge > 0 ? L - cnt_ge : 0);
      int p = (m - x + 1) * inv(m) % mod, q = (x - 1) * inv(m) % mod;
      int sum_prob = 0;
      for (int i = need; i <= Z; i ++) {
         int prob = nCr(Z, i) * qpow(p, i) % mod * qpow(q, Z - i) % mod;
         sum_prob = (sum_prob + prob) % mod;
      }
      ans = (ans + sum_prob) % mod;
   }
   cout << ans << '\n';
}
```
:::

---

### 题解 8：题解：AT_abc295_e [ABC295E] Kth Number

- 作者：_zhuhy_（UID 572805）
- 发布时间：2026-07-16 10:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j29d04c3

### [ABC295E Kth Number](https://www.luogu.com.cn/problem/AT_abc295_e)
> 给定一个序列，序列中有些位置为 $0$，随机且等概率的在为零的位置填数，求序列第 $k$ 小值的期望。

题目要求的是：$\sum_{i=1}^m Pr(a_k=i) \cdot i$。

考虑进行转化：
$$\begin{aligned}
\sum_{i=1}^m Pr(a_k=i) \cdot i & = \sum_{i=1}^m \sum_{j=1}^i Pr(a_k=i)\\
& = \sum_{j=1}^m \sum_{i=j}^m Pr(a_k = i)\\
& = \sum_{j=1}^mPr(a_k \geq j)
\end{aligned}$$

令空位的个数为 $t$，非空位且 $\geq j$ 的个数为 $b$。
于是有：
$$\begin{aligned}
Pr(a_k\geq j) & = \sum_{p=n-k+1-b}^t \binom{t}{p} (\frac{m-j+1}{m})^p (\frac{j-1}{m})^{t-p}
\end{aligned}$$

时间复杂度：$\mathcal{O(nm)}$，可过。

```cpp
#include<bits/stdc++.h>
#define ll long long

using namespace std;

const int N = 2e3+5,mod = 998244353;

int n,m,k;
int a[N];
int t;
ll fac[N],ifac[N];

ll C(int n,int m) {
	return fac[n]*ifac[m]%mod*ifac[n-m]%mod;
}

ll qpow(ll a,ll b) {
	ll res=1;
	while(b) {
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int main() {
	cin>>n>>m>>k;
	
	for(int i=1;i<=n;i++) 
		cin>>a[i],t+=(a[i]==0);	
	
	sort(a+1,a+n+1,greater<int>());
	
	fac[0]=1;
	for(int i=1;i<=t;i++)
		fac[i]=fac[i-1]*i%mod;
	
	ifac[t]=qpow(fac[t],mod-2);
	for(int i=t-1;i>=0;i--)
		ifac[i]=ifac[i+1]*(i+1)%mod;
	
	int b=0;
	ll ans=0;
	ll inv=qpow(m,mod-2);
	for(int i=m;i>=2;i--) {
		while(a[b+1]>=i)++b;
//		cout<<max(n-k+1-b,0)<<" "<<t<<"\n";
		for(int j=max(n-k+1-b,0);j<=t;j++) {
			ans=(ans+C(t,j)*qpow((m-i+1)*inv%mod,j)%mod*qpow((i-1)*inv%mod,t-j)%mod)%mod;
		}
	}
	
	cout<<(ans+1)%mod;
	return 0;
}
```

---

### 题解 9：ABC295E Kth Number 题解

- 作者：Coffee_zzz（UID 744687）
- 发布时间：2025-07-24 21:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t7soa7vk

设 $a$ 中 $0$ 的个数为 $c$。题目需要我们求出 $a_k$ 的期望值，转化一下可以变成：求对于所有 $m^c$ 种序列 $a$，$a_k$ 之和，即：

$$
\sum_a a_k
$$

求第 $k$ 小的数不好求，于是考虑把 $a_k$ 的贡献拆到每一个 $1 \le v \le a_k$ 的 $v$ 上，式子变成：

$$
\sum_{v=1}^m\sum_a [v \le a_k]
$$

于是我们可以枚举 $v$，计算有多少种 $a$ 满足 $v \le a_k$。

设 $a$ 中小于 $v$ 的不为 $0$ 的数有 $x$ 个，枚举一下再添加多少个小于 $v$ 的数，那么答案即为：

$$
\sum_{i=0}^{k-x-1} {c \choose i} \cdot (v-1)^i\cdot (m-v+1)^{c-i}
$$

注意特判 $c \lt i$ 的情况。

时间复杂度 $\mathcal O(n^2)$。

```c++
const int N=2005,mod=998244353;
int n,m,k,a[N],pw[N][N],c,fac[N],infac[N],ans;
int ksm(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=1ll*res*a%mod;
		a=1ll*a*a%mod;
		b>>=1;
	}
	return res;
}
int C(int n,int m){
	return 1ll*fac[n]*infac[m]%mod*infac[n-m]%mod;
}
void solve(){
	cin>>n>>m>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		if(a[i]==0) c++;
	}
	for(int i=0;i<N;i++){
		pw[i][0]=1;
		for(int j=1;j<N;j++) pw[i][j]=1ll*pw[i][j-1]*i%mod;
	}
	fac[0]=1,infac[0]=1;
	for(int i=1;i<N;i++) fac[i]=1ll*fac[i-1]*i%mod,infac[i]=ksm(fac[i],mod-2);
	for(int v=1;v<=m;v++){
		int x=0;
		for(int i=1;i<=n;i++) if(a[i]!=0&&a[i]<v) x++;
		int res=0;
		for(int i=0;i<k-x;i++) if(c>=i) res+=1ll*C(c,i)*pw[v-1][i]%mod*pw[m-v+1][c-i]%mod,res%=mod;
		ans=(ans+res)%mod;
	}
	cout<<1ll*ans*ksm(pw[m][c],mod-2)%mod;
}
```

---

### 题解 10：题解：AT_abc295_e [ABC295E] Kth Number

- 作者：aCssen（UID 534296）
- 发布时间：2025-07-17 08:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1u17ttph

### Solution

$\sum_{i=1}^N \sum_{j=1}^i F(i)=\sum_{i=1}^N \sum_{j=i}^N F(j)$。

所以 $E(A_k)=\sum_{i=1}^m i \times P(A_k=i)=\sum_{i=1}^m \sum_{j=1}^i P(A_k=i)=\sum_{i=1}^m \sum_{j=i}^m P(A_k=j)=\sum_{i=1}^m P(A_k \ge i)$。

那么现在枚举 $i$，计算 $P(A_k \ge i)$，只需满足 $Q(i) \ge n-k+1$ 即可，其中 $Q(i)$ 表示 $\ge i$ 的数的个数。

假设原序列中有 $x$ 个 $0$，有 $y$ 个 $\ge i$ 的数。若 $y \ge n-k+1$，则 $P(A_k \ge i)=1$，否则考虑枚举 $j \in[n-k+1-y,x]$，表示有 $j$ 个 $0\ge i$，则这个概率为 $\binom{x}{j} \times (\frac{m-i+1}{m})^j \times(\frac{i-1}{m})^{x-j}$。

### Code

```cpp

#include<iostream>
#include<cstdio>
using namespace std;
typedef long long ll;
const int maxn=2005;
const int MOD=998244353;
ll fac[maxn],inv[maxn],invm,ans;
int a[maxn],n,m,k,s;
ll power(ll a,ll b,ll p){
	ll ans=1;
	for(;b;b>>=1){
		if(b&1) ans=(ans*a)%p;
		a=(a*a)%p;
	}
	return ans;
}
ll C(int n,int m){
	return ((fac[n]*inv[m])%MOD*inv[n-m])%MOD;
}
int main(){
	fac[0]=inv[0]=1;
	scanf("%d%d%d",&n,&m,&k);
	invm=power(m,MOD-2,MOD);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
		s+=(!a[i]);
		fac[i]=(fac[i-1]*i)%MOD;
	}
	inv[n]=power(fac[n],MOD-2,MOD);
	for(int i=n-1;i>=1;i--)
		inv[i]=(inv[i+1]*(i+1))%MOD;
	for(int i=1;i<=m;i++){
		int q=0;
		for(int j=1;j<=n;j++) q+=(a[j]>=i);
		if(q>=n-k+1){(++ans)%=MOD;continue;}
		for(int j=n-k+1-q;j<=s;j++)
			ans=(ans+((C(s,j)*power(((m-i+1)*invm)%MOD,j,MOD))%MOD*power(((i-1)*invm)%MOD,s-j,MOD))%MOD)%MOD;
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 11：「题解报告」[ABC295E] Kth Number

- 作者：K8He（UID 306045）
- 发布时间：2023-05-29 16:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p82ttrmi

# [[ABC295E] Kth Number](https://www.luogu.com.cn/problem/AT_abc295_e)

首先我们有经典结论：

$$
E(A_k) = \sum_{i = 1}^{m} i\times P(A_k = i) = \sum_{i = 1}^{m} P(A_k  \ge i)
$$

枚举到 $i$ 时，为了满足 $i$ 至少是第 $k$ 大，前面至少要有 $n - k + 1$ 个数垫着。但是还有一些数本来就大于等于 $i$，那么设 $l$ 为 $n - k + 1$ 减去原数组中大于等于 $i$ 的数的个数（也就是需要的 $0$ 的个数），$r$ 为原数组中 $0$ 的个数，则：

$$
P(A_k\ge i) = \sum_{j = l}^{r}\dbinom{r}{j}(\frac{m - i + 1}{m})^{j}(\frac{i - 1}{m})^{r - j} = \frac{1}{m ^ r}\sum_{j = l}^{r}\dbinom{r}{j}({m - i + 1})^{j}({i - 1})^{r - j}
$$

注意到 $l$ 可能为负数，此时应从 $0$ 开始枚举，不过这时式子可以直接二项式定理化为 $m^r$。

Code：

```cpp
const ll N = 2010, P = 998244353;
namespace SOLVE {
	ll n, m, k, im, c0, a[N], c[N][N], ans;
	inline ll rnt () {
		ll x = 0, w = 1; char c = getchar ();
		while (!isdigit (c)) { if (c == '-') w = -1; c = getchar (); }
		while (isdigit (c)) x = (x << 3) + (x << 1) + (c ^ 48), c = getchar ();
		return x * w;
	}
	inline ll FastPow (ll a, ll b) {
		ll ans = 1;
		while (b) {
			if (b & 1) ans = ans * a % P;
			a = a * a % P, b >>= 1;
		}
		return ans;
	}
	inline void In () {
		n = rnt (), m = rnt (), k = rnt ();
		_for (i, 1, n) a[i] = rnt (), c0 += !a[i];
		im = FastPow (FastPow (m, P - 2), c0);
		return;
	}
	inline void Solve () {
		_for (i, 0, std::max (n, m)) {
			c[i][0] = 1;
			_for (j, 1, i) c[i][j] = (c[i - 1][j - 1] + c[i - 1][j]) % P;
		}
		_for (i, 1, m) {
			ll cnt = 0;
			_for (j, 1, n) if (a[j] && a[j] >= i) ++cnt;
			if (n - k + 1 - cnt > c0) continue;
			if (n - k + 1 - cnt < 0) { ans = (ans + FastPow (m, c0)) % P; continue;}
			_for (j, n - k + 1 - cnt, c0) {
				ll pre = FastPow (m - i + 1, j);
				ll suf = FastPow (i - 1, c0 - j);
				ans = (ans + c[c0][j] * pre % P * suf % P) % P;
			}
		}
		return;
	}
	inline void Out () {
		printf ("%lld\n", ans % P * im % P);
		return;
	}
}
```

---

### 题解 12：ABC295E 题解

- 作者：Alarm5854（UID 181378）
- 发布时间：2023-03-27 07:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wzvu2ydd

题意：给一个有若干个未知元素的序列，求第 $k$ 小值的期望。

首先先对第 $k$ 小值的期望进行转换，则有：

$$
E(A_k)=\sum_{i=1}^m i\times P(A_k=i)=\sum_{i=1}^m P(A_k\ge i)
$$

第一个等式是易证的，而第二个等式其实就是相当于一个方格纸，在第 $b_j$ 列的前 $i$ 行染上了颜色，这是横向看的结果。而如果换个方向看，那么会发现你在第 $i$ 行第 $j$ 列的格子被染色当且仅当 $b_j\ge i$，否则不会被染色，得证。

有了这个转换，事情就好做了。枚举 $A_k$ 的最小可能取值 $i$，然后考虑 $0$ 的个数，记为 $t$，原序列中大于等于 $i$ 的数量为 $s$，那么先特判 $s+t\le n-k$，此时一定没有任何贡献；特判 $s>n-k$，此时不管这些 $0$ 填什么都有一定的贡献，为 $m^t$。然后，枚举有 $j$ 个 $0$ 变成了不小于 $i$ 的数，那么贡献为 $(m-i+1)^j\times (i-1)^{t-j}\times \binom{t}{j}$，其中乘上组合数是因为有多种位置可以选择，最后再除以 $m^t$ 即为答案。

预处理幂次方可以将时间复杂度降至 $O(n^2)$，假设 $n,m$ 同阶。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e3+7;
const int HgS=998244353;
void add(int& x,int y){
	x+=y;
	if(x>=HgS)
		x-=HgS;
}
int qpow(int a,int b){
	int res=1;
	while(b){
		if(b&1)
			res=1ll*res*a%HgS;
		a=1ll*a*a%HgS;
		b>>=1;
	}
	return res;
}
int n,m,k,x,mx,res,cur,c[N],p[N][N],C[N][N];
int main(){
	scanf("%d%d%d",&n,&m,&k);
	mx=max(n,m);
	for(int i=1;i<=n;++i){
		scanf("%d",&x);
		++c[x];
	}
	C[0][0]=1;
	for(int i=1;i<=mx;++i){//处理组合数
		C[i][0]=1;
		for(int j=1;j<=i;++j){
			C[i][j]=C[i-1][j];
			add(C[i][j],C[i-1][j-1]);
		}
	}
	p[0][0]=1;
	for(int i=1;i<=mx;++i){//处理幂次方
		p[i][0]=1;
		for(int j=1;j<=mx;++j)
			p[i][j]=1ll*p[i][j-1]*i%HgS;
	}
	for(int i=m;i;--i){
		cur+=c[i];
		if(cur+c[0]<=n-k)//贡献为零
			continue;
		if(cur>n-k)//所有情况都有贡献
			add(res,p[m][c[0]]);
		else{
			for(int j=1;j<=c[0];++j){
				if(cur+j<=n-k)
					continue;
				add(res,1ll*p[m-i+1][j]*p[i-1][c[0]-j]%HgS*C[c[0]][j]%HgS);
			}
		}
	}
	res=1ll*res*qpow(p[m][c[0]],HgS-2)%HgS;
	printf("%d\n",res);
	return 0;
}
```

---

