# AT_fps_24_a お菓子

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学, 生成函数, 快速数论变换 NTT
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_fps_24_a

## 题目描述

在 $D$ 天中，你每天只能选择以下四个操作之一：

- 花 $1$ 元钱买口香糖。
- 花 $3$ 元钱买糖果。
- 花 $4$ 元钱买巧克力。
- 花 $6$ 元钱买小麦面筋零食。

$D$ 天后，你总共花了 $N$ 元钱。求出 $D$ 天中有多少个满足条件的操作序列？答案模 $998244353$。

如果至少有一天购买的项目不同，则认为两个序列不同。

## 输入格式

一行两个整数 $D$ 和 $N$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 7
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
200000 1000000
```

### 样例输出 #2

```text
688682037
```

## 提示

### 样例解释 1

$4$ 个操作序列如下：

- 第一天，花 $1$ 元钱买口香糖；第二天，花 $6$ 元钱买面筋零食。
- 第一天，花 $3$ 元钱买糖果；第二天，花 $4$ 元钱买巧克力。
- 第一天，花 $4$ 元钱买巧克力；第二天，花 $3$ 元钱买糖果。
- 第一天，花 $6$ 元钱购买面筋零食；第二天，花 $1$ 元钱买口香糖。

### 数据范围

- $ 1\le D\le2\times10^5$
- $ 1\le N\le10^6$
- $ D,N$ 是整数

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_fps_24_a お菓子

- 作者：bcdmwSjy（UID 514727）
- 发布时间：2025-11-06 16:40
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/c4h2ftge

## 算法 1：

列出每一天的生成函数，为 $x+x^3+x^4+x^6$。

共有 $D$ 天，答案即为 $[x^N](x+x^3+x^4+x^6)^D$，直接多项式快速幂即可，时间复杂度为 $O(N\log N)$，常数有点大。

代码不给了。

## 算法 2：

仍然使用上面的生成函数，因式分解得到 $x+x^3+x^4+x^6=x(1+x^2)(1+x^3)$，就相当于计算 $(1+x^2)^D(1+x^3)^D$ 的 $x^{N-D}$ 项系数，二项式定理展开得

$$(1+x^2)^D(1+x^3)^D=\left(\sum\limits_{i=0}\binom Dix^{2i}\right)\left(\sum\limits_{j=0}\binom Djx^{3j}\right)$$

枚举 $i$，则 $3j$ 等于 $N-D-2i$，计算即可。

时间复杂度为 $O(D)$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;

const int mod=998244353;

int n,d;
ll inv[200001],fac[200001],ifac[200001];

inline ll C(int n,int m){
	if (n<m or n<0 or m<0) return 0;
	return fac[n]*ifac[m]%mod*ifac[n-m]%mod;
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin>>d>>n;
	if (n<d){
		cout<<"0\n";
		return 0;
	}
	inv[1]=fac[0]=fac[1]=ifac[0]=ifac[1]=1;
	for (int i=2;i<=d;i++){
		inv[i]=(mod-mod/i)*inv[mod%i]%mod;
		fac[i]=fac[i-1]*i%mod;
		ifac[i]=ifac[i-1]*inv[i]%mod;
	}
	int ans=0;
	for (int i=0;i<=d;i++){
		int t=n-d-i-i;
		if (t>=0 and t%3==0){
			ans=(ans+C(d,i)*C(d,t/3))%mod;
		}
	}
	cout<<ans;
	return 0;
}
```

5ms 跑完，比多项式快 40 多倍。

---

### 题解 2：题解：AT_fps_24_a お菓子

- 作者：EricWan（UID 377873）
- 发布时间：2026-09-22 20:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t1nog2cj

求 $[x^n](x+x^3+x^4+x^6)^d$。

开始推：

$$\begin{aligned}
&[x^n](x+x^3+x^4+x^6)^d\\
=&[x^{n-d}](1+x^2+x^3+x^5)^d\\
=&[x^{n-d}](1+x^2)^d(1+x)^d
\end{aligned}$$

分别使用二项式定理，前面的 $[x^{2i}](1+x^2)^d$ 给出的系数是 $\binom di$，后面的 $[x^{n-2i}](1+x)^d$ 给出的系数是 $\binom d{n-2i}$。然后枚举 $i$ 就做完了。

代码：<https://atcoder.jp/contests/fps-24/submissions/79424450>。

---

### 题解 3：题解：AT_fps_24_a お菓子

- 作者：liruixiong0101（UID 705526）
- 发布时间：2025-11-22 09:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rhczyg82

每天可以花 $1,3,4,6$ 元钱，总共 $d$ 天，要花 $n$ 元。

那么列出一天的生成函数 $x+x^3+x^4+x^6$，答案即为 $[x^N](x+x^3+x^4+x^6)^D$。

---

这个式子就可以直接用多项式快速幂算，时间复杂度 $O(N\log N\log D)$ 或者 $O(N\log N)$。

---

注意到 $x+x^3+x^4+x^6=x(1+x^2)(1+x^3)$，答案可以改为 $[x^{N-D}](1+x^2)^D(1+x^3)^D$。

$(1+x^2)^D$ 的第 $2i$ 项为 $D\choose i$，$(1+x^3)^D$ 的第 $3i$ 项为 $D\choose i$。

由于只需要求出第 $N-D$ 项，直接暴力线性卷积就行了。

线性预处理组合数就可以做到 $O(D)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kMaxD = 2e5 + 5, kM = 998244353;

int d, n, inv[kMaxD], binom[kMaxD], ans;

int main() {
    cin >> d >> n;
    if (n < d) {
        cout << 0;
        return 0;
    }
    n -= d;
    inv[1] = binom[0] = 1, binom[1] = d;
    for (int i = 2; i <= d; i++) {
        inv[i] = 1LL * (kM - kM / i) * inv[kM % i] % kM;
        binom[i] = 1LL * binom[i - 1] * (d - i + 1) % kM * inv[i] % kM;
    }
    for (int i = 0; 2 * i <= n && i <= d; i++) {
        if ((n - 2 * i) % 3 == 0 && (n - 2 * i) / 3 <= d) {
            ans = (ans + 1LL * binom[i] * binom[(n - 2 * i) / 3]) % kM;
        }
    }
    cout << ans;
    return 0;
}
```

---

### 题解 4：题解：AT_fps_24_a お菓子

- 作者：_pig_（UID 989034）
- 发布时间：2026-09-18 11:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x5j29ahh

$\Large\text{Solution}$

显然每天用的钱的生成函数为 $x+x^3+x^4+x^6$。那么 $D$ 天用 $N$ 元的方案数就是 $[x^N](x+x^3+x^4+x^6)^D$。

可以因式分解一下变成

$$\begin{aligned}
&(x+x^3)^D(1+x^3)^D\\
=&\sum_{i=0}^D\binom{D}{i}x^ix^{3(D-i)}\sum_{j=0}^D\binom{D}{j}x^{3j}
\end{aligned}$$

所以可以枚举第一个 $i$，然后就可以根据 $i+3(D-i)+j=N$ 求出 $j$，也就能求出 $N$ 次项系数。预处理组合数即可。

$\Large\text{Code}$

```cpp line-numbers
//By _pig_&_buta_
//Ciallo～(∠・ω< )⌒★
//#pragma GCC optimize(2)
#include <bits/stdc++.h>
//#define int long long
#define x first
#define y second
#define Testify 2221
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair <int, int> pii;
typedef pair <int, pii> piii;
typedef array <int, 2> arr2;
typedef array <int, 3> arr3;
const double PI = acos (-1);
const double eps = 1e-10;
const int N = 2e5 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
const int mod = 998244353;
ll qmi(ll a, int b)
{
    ll t = 1;
    while (b)
    {
        if (b & 1) t = t * a % mod;
        a = a * a % mod, b >>= 1;
    }
    return t;
}
ll fac[N], inv[N];
ll C(int a, int b)
{
    if (a < b || a < 0 || b < 0) return 0;
    return fac[a] * inv[b] % mod * inv[a - b] % mod;
}
signed main()
{
    cin.tie (0), cout.tie (0);
    ios :: sync_with_stdio (false);
    int d, n; cin >> d >> n;
    fac[0] = inv[0] =  1;
    for (int i = 1; i <= d; i++) fac[i] = fac[i - 1] * i % mod;
    inv[d] = qmi (fac[d], mod - 2);
    for (int i = d - 1; i; i--) inv[i] = inv[i + 1] * (i + 1) % mod;
    ll ans = 0;
    for (int i = 0; i <= d; i++)
    {
        int x = i + 3 * (d - i);
        if ((n - x) % 3) continue;
        ans = (ans + C (d, i) * C (d, (n - x) / 3)) % mod;
    }
    cout << ans << "\n";
    return 0;
}//Ciallo~(∠·ω<)⌒☆
```

---

### 题解 5：题解：AT_fps_24_a お菓子

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-24 11:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/59f8e0l6

> 你每天可以花费 $1,3,4,6$ 元之一。求 $k$ 天共花费 $n$ 元的方案数。

一天的 OGF 为 $x+x^3+x^4+x^6$，则答案为 $[x^n](x+x^3+x^4+x^6)^k$，于是

$$
\begin{aligned}
[x^n](x+x^3+x^4+x^6)^k&= [x^n]  \left(x^k (1+x^2)^k (1+x^3)^k\right)\\
&=[x^n] \left(x^k \sum_{i=0}^{k} \binom{k}{i} x^{2i}  \sum_{j=0}^{k} \binom{k}{j} x^{3j}\right)\\
&=[x^n] \left(x^k\sum_{i=0}^{k} \sum_{j=0}^{k} \binom{k}{i} \binom{k}{j} x^{2i+3j}\right)\\
&= \sum_{i,j} \binom{k}{i} \binom{k}{j}
\end{aligned} 
$$

最后一个 $\sum$ 的要求为 $0 \le i \le k \land 0 \le j \le k \land 2i+3j=n-k$。

[submission](https://atcoder.jp/contests/fps-24/submissions/75197404)。

---

### 题解 6：1

- 作者：osmium_dust（UID 1122046）
- 发布时间：2026-12-26 10:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9yiqep6p

挑战用组合意义通关 AT_FPS。

首先你每天至少花一块钱。所以先把物品钱数减去1，$N :=N-D$。

然后四个物品的价值分别是：$0,2,3,5$。发现 $3-3=0,5-3=2$。所以说看作每天做一个决策，买高价值还是买低价值。

枚举买高价值的天数。设高价值天数为 $i$，则 $i$ 天高价值物品的方案数量是 $D\choose i$。此时一共有 $N-3i$ 块钱，每天能买 $0,2$ 的物品。显然要求 $2\mid (N-3i)$。然后在 $D$ 天里面选择这么多天去买东西，有 $\dbinom {D} {\frac {N-3i}2}$ 种方案。乘法原理乘一下，枚举 $i$ 并且预处理阶乘可以做到 $O(D)$ 的复杂度。

---

### 题解 7：题解：AT_fps_24_a お菓子

- 作者：__Creeper__（UID 1023500）
- 发布时间：2026-06-07 22:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qtwpndua

## 思路

题目本质是求多项式 $(t + t^3 + t^4 + t^6)^d$ 的 $t^n$ 项系数。

$$(t + t^3 + t^4 + t^6)^d = t^d(1 + t^2 + t^3 + t^5)^d$$

由此转化为求 $(1 + t^2 + t^3 + t^5)^d$ 中 $t^{n-d}$ 的系数（若 $d > n$ 直接输出 $0$）。

$$1 + t^2 + t^3 + t^5 = (1 + t^2)(1 + t^3)$$

因式分解，原式变为：

$$(1 + t^2)^d (1 + t^3)^d$$

$(1 + t^2)^d$ 第 $2i$ 项为 $\binom{d}{i}$，$(1 + t^3)^d$ 第 $3i$ 项为 $\binom{d}{i}$。

直接枚举第一个多项式贡献的指数 $i = 2x$，则第二个多项式需要贡献的指数为 $n - d - i$。若其能被 $3$ 整除，计算对应的组合数乘积并累加即可。

## Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

namespace Creeper{
	const int N = 1e6 + 5, mod = 998244353;
	int n, m, d, fac[N], inv[N], ans;
	int qp(int a, int b, int p) {
		int res = 1;
		while (b) {
			if (b & 1) {
				res *= a;
				res %= p;
			}
			a *= a;
			a %= p;
			b >>= 1;
		}
		return res;
	}
	int C(int n, int m) {
		return fac[n] * inv[m] % mod * inv[n - m] % mod; 
	}
	void solve() {
		cin >> d >> n;
		if (d > n) {
			cout << 0;
			exit(0);
		}
		fac[0] = 1;
		for (int i = 1; i <= 1000000; i++) fac[i] = fac[i - 1] * i % mod;
		inv[1000000] = qp(fac[1000000], mod - 2, mod);
		for (int i = 1000000 - 1; i >= 0; i--) inv[i] = inv[i + 1] * (i + 1) % mod;
		for (int i = 0; i <= n - d; i += 2) {
			if ((n - d - i) % 3 == 0) {
				if (i / 2 <= d && (n - d - i) / 3 <= d) ans += C(d, i / 2) * C(d, (n - d - i) / 3) % mod;
				ans %= mod;
			}
		}
		cout << ans;
	}
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int T = 1;
	// cin >> T;
	while (T--) Creeper::solve();
}
```

---

