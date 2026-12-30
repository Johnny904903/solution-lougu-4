# AT_fps_24_c 数列

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学, 容斥原理, 生成函数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_fps_24_c

## 题目描述

求长度为 $N$，每个数都是 $0$ 到 $M$ 范围内的整数，且总和为 $S$ 的序列的个数，答案模 $998244353$。

## 输入格式

一行三个整数 $N,M,S$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 2 4
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
12345 678 90123
```

### 样例输出 #2

```text
226012779
```

## 提示

### 样例解释 1：

$6$ 个序列分别为：

- $(0,2,2)$
- $(1,1,2)$
- $(1,2,1)$
- $(2,0,2)$
- $(2,1,1)$
- $(2,2,0)$

### 数据范围：

$1\le N\le2\times10^5$

$1\le M\le2\times10^5$

$1\le S\le2\times10^5$

$N,M,S$ 均为整数。

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_fps_24_c 数列

- 作者：bcdmwSjy（UID 514727）
- 发布时间：2025-11-11 18:56
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/e6p79fpu

### 算法 1：

列出一个数的生成函数，为 $1+x+x^2+x^3+\cdots+x^M$。

答案即为 $[x^S](1+x+x^2+x^3+\cdots+x^M)^N$。

多项式快速幂即可，时间复杂度为 $O(S\log S)$。

### 算法 2:

我们发现 $1+x+x^2+x^3+\cdots+x^M=\dfrac{1-x^{M+1}}{1-x}$。

$$\left(\dfrac{1-x^{M+1}}{1-x}\right)^N=(1-x^{M+1})^N(1-x)^{-N}$$

使用广义二项式定理展开得：

$$\left(\sum\limits_{i=0}\binom Ni(-1)^ix^{(M+1)i}\right)\left(\sum\limits_{j=0}\binom {N+j-1}jx^j\right)$$

枚举 $i$，则 $j$ 等于 $S-(M+1)i$，计算即可。

时间复杂度为 $O(S)$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;

const int mod=998244353;

int n,m,s;
ll inv[400001],fac[400001],ifac[400001];

inline ll C(int n,int m){
	if (n<m or n<0 or m<0) return 0;
	return fac[n]*ifac[m]%mod*ifac[n-m]%mod;
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin>>n>>m>>s;
	inv[1]=fac[0]=fac[1]=ifac[0]=ifac[1]=1;
	for (int i=2;i<=n+s;i++){
		inv[i]=(mod-mod/i)*inv[mod%i]%mod;
		fac[i]=fac[i-1]*i%mod;
		ifac[i]=ifac[i-1]*inv[i]%mod;
	}
	int ans=0;
	for (int i=0;i<=s/(m+1);i++){
		int t=s-(m+1)*i;
		if (t>=0){
			ans=(ans+(i&1?mod-1:1)*C(n,i)%mod*C(n+t-1,t))%mod;
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解：AT_fps_24_c 数列

- 作者：liruixiong0101（UID 705526）
- 发布时间：2025-11-22 10:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hqqklf55

跟 fps24_a 很像。

考虑列出一个数的生成函数，$1+x+x^2+\cdots+x^M=\dfrac{1-x^{M+1}}{1-x}$。

那么答案就是 $[x^S](\dfrac{1-x^{M+1}}{1-x})^N$。

---

这个式子就可以直接用多项式快速幂算，时间复杂度 $O(S\log S\log N)$ 或者 $O(S\log S)$。

---

但是显然不需要用多项式快速幂。

答案为 $[x^S](1-x^{M+1})^N(1-x)^{-N}$。

用广义二项式定理展开。

其中 $(1-x^{M+1})^N$ 的第 $(M+1)i$ 项为 $(-1)^i{N\choose i}$，$(1-x)^{-N}$ 的第 $i$ 项为 ${i+N-1\choose i}$。

直接暴力线性卷积就可以了。

线性预处理组合数就可以做到 $O(N)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kMaxN = 4e5 + 5, kM = 998244353;

int n, m, s, inv[kMaxN], ifac[kMaxN], fac[kMaxN], binom[kMaxN], ans;

int Binom(int m, int n) {
    if (m < n || m < 0 || n < 0) return 0;
    return 1LL * fac[m] * ifac[n] % kM * ifac[m - n] % kM;
}

int main() {
    cin >> n >> m >> s;
    inv[1] = ifac[0] = ifac[1] = fac[0] = fac[1] = 1;
    for (int i = 2; i < kMaxN; i++) {
        inv[i] = 1LL * (kM - kM / i) * inv[kM % i] % kM;
        fac[i] = 1LL * fac[i - 1] * i % kM;
        ifac[i] = 1LL * ifac[i - 1] * inv[i] % kM;
    }
    for (int i = 0, j, o; i * (m + 1) <= s; i++) {
        j = s - i * (m + 1), o = i % 2 ? kM - 1 : 1;
        ans = (ans + 1LL * Binom(n, i) * Binom(j + n - 1, j) % kM * o) % kM;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 3：题解：AT_fps_24_c 数列

- 作者：LittleI_qwq（UID 1388362）
- 发布时间：2026-05-30 09:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9bq6j5lf

## AT_fps_24_c

题目描述得很清楚了，这里就不再赘述。

这里提供一种不使用生成函数的做法。

考虑如果 $a_1$ 到 $a_N$ 没有最大值的限制，那么由插板法，答案就是 $\begin{pmatrix}S+N-1\\N-1\end{pmatrix}$。

接下来我们强制 $k$ 个位置不合法（也就是那一项的值 $>M$），由容斥原理，答案就是：
$$
\sum\limits_{k=0}^N(-1)^k\begin{pmatrix}N\\k\end{pmatrix}f(k)
$$
其中 $f(k)$ 代表有 $k$ 个数不合法时的方案数，$\begin{pmatrix}N\\k\end{pmatrix}$ 是因为从 $N$ 个数中可以任选 $k$ 个。不妨设其为 $a_1,a_2\cdots a_k$。

当 $1 \le i \le k$ 时，令 $b_i=a_i-(M+1)$，则 $b_i \ge 0$。原本的 $a_1+a_2+\cdots+a_N=S$ 就变成了 $\sum (b_i+M+1)+\sum\limits_{j=k+1}^N a_j=S$，于是 $\sum b_i+\sum a_j=S-k(M+1)$，令 $t=S-k(M+1)$。

此时考虑 $t$ 的正负性：
- 若 $t<0$，则该情况下无方案，$f(k)=0$；
- 若 $t\ge 0$，此时相当于是原来的 $S$ 变成了 $t$，原来的 $a_1$ 到 $a_N$ 变成了 $b_1,b_2\cdots b_k,a_{k+1}\cdots a_N$。用插板法得 $f(k)=\begin{pmatrix}t+N-1\\N-1\end{pmatrix}=\begin{pmatrix}S-k(M+1)+N-1\\N-1\end{pmatrix}$。

因为要求 $t=S-k(M+1)\ge 0$，  
变形：$k(M+1)\le S$，  
即 $k\le \lfloor\dfrac{S}{M+1}\rfloor$。这个条件就作为枚举的边界。

所以最终公式为：
$$
\sum\limits_{k=0}^{\min\{N,\lfloor\frac{S}{M+1}\rfloor\}}(-1)^k\begin{pmatrix}N\\k\end{pmatrix}\begin{pmatrix}S-k(M+1)+N-1\\N-1\end{pmatrix}
$$

预处理逆元，再枚举 $k$ 即可。时间复杂度 $\Theta(N+S)$。

---

### 题解 4：题解：AT_fps_24_c 数列

- 作者：Bc2_Ch1ckenPr1nce（UID 814343）
- 发布时间：2026-08-09 21:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5n2ugnwu

容易得到一个数的生成函数：

$$f(x) = 1 + x + x^2 + \cdots + x^m$$

那么 $n$ 个数的生成函数相乘就是整个数列的生成函数：

$$F(x) = (1 + x + x^2 + \cdots + x^m)^n = \left(\frac{1 - x^{n + 1}}{1 - x}\right)^n$$

考虑求出 $x^s$ 的系数。

对分子和分母分别使用**二项式定理**和**广义二项式定理。**

$$(1 - x^{n + 1})^n = \sum_{i = 0}^n (-1)^i \binom ni x^{i(m + 1)}$$

$$(1 - x)^{\mathbf{-n}} = \sum_{i = 0}^{\infty} \binom {i + n - 1}{n - 1} x^i$$

所以：

$$F(x) = \sum_{i = 0}^n (-1)^i \binom ni x^{i(m + 1)}\sum_{j = 0}^{\infty} \binom {j + n - 1}{n - 1} x^j$$

因为 $x^{i(m + 1)}x^j = x^{i(m + 1) + j}$，所以我们只需要 $i(m + 1) + j = s$ 的情况，即 $j = s - i(m + 1)$。

最终答案为：

$$\sum_{i = 0}^{\min(n, \lfloor \frac{s}{m + 1} \rfloor)} (-1)^i \binom ni \binom {s - i(m + 1) + n - 1}{n - 1}$$

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using ull = unsigned long long;

const int kMaxN = 2e6 + 10;
const ll kMod = 998244353;

ll n, m, s, fac[kMaxN], inv[kMaxN], ans;

ll Qpow(ll a, ll b) {
  ll ans = 1;
  for (; b; b >>= 1) {
    if (b & 1) {
      ans = ans * a % kMod;
    }
    a = a * a % kMod;
  }
  return ans;
}

ll C(ll n, ll m) {
  if (n < m) {
    return 0;
  }
  return fac[n] * inv[m] % kMod * inv[n - m] % kMod;
}

void Init() {
  fac[0] = 1;
  for (ll i = 1; i < kMaxN; ++ i) {
    fac[i] = fac[i - 1] * i % kMod;
  }
  inv[kMaxN - 1] = Qpow(fac[kMaxN - 1], kMod - 2);
  for (int i = kMaxN - 2; i >= 0; -- i) {
    inv[i] = inv[i + 1] * (i + 1) % kMod;
  } 
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m >> s, Init();
  for (ll i = 0; i <= min(n, s / (m + 1)); ++ i) {
    ans = (ans + (i % 2? -1 : 1) * C(n, i) * C(s - i * (m + 1) + n - 1, n - 1) % kMod + kMod) % kMod;
  }
  cout << ans << '\n';
  return 0;
}
```

---

### 题解 5：题解：AT_fps_24_c 数列

- 作者：Mr_Gengar（UID 661135）
- 发布时间：2026-08-08 21:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/imxadts1

首先显然每个位置上的数都是独立的，所以我们可以把每个位置的生成函数直接相乘，最后求 $x^S$ 的系数即可。

然后我们可以写出对于任一位置的生成函数：$1+x+x^2+\dots+x^M$，这是一个等比数列求和，封闭形式即为 $\frac{1 - x^{M+1}}{1 - x}$。总共 $N$ 个位置的生成函数都相等，所以总的生成函数即为 $(\frac{1 - x^{M+1}}{1 - x})^N$。

我们对分子分母拆开考虑，即

$$ (1 - x^{M+1})^N \times (\frac{1}{1 - x})^N $$

对于分子用普通二项式定理：

$$ (1 - x^{M+1})^N = \sum^N_{i=0} {n \choose i} (-1)^i (x^{M+1})^i $$

对分母用广义二项式定理：

$$ (\frac{1}{1 - x})^N = (1-x)^{-N} = \sum^{\infin}_{i=0} {i + N - 1 \choose N-1} x^i$$

最终就是将两个生成函数卷起来。实现方面因为我们只关心 $x^S$ 的系数，所以可以枚举分子中生成函数里 $x$ 的幂次，这样分母那边只有一个唯一对应幂次。预处理组合数算贡献即可。

[Code](https://atcoder.jp/contests/fps-24/submissions/78227856)

---

