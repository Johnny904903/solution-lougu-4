# AT_arc104_d [ARC104D] Multiset Mean

- 难度：省选/NOI−（difficulty=6）
- 标签：背包 DP, 前缀和
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc104_d

## 题目描述

给定正整数 $N$、$K$、$M$，对于 $1$ 到 $N$ 的每个整数 $x$，请解决以下问题：

- 求包含 $1,2,3,\cdots,N$ 中每个整数各 $0$ 个及以上 $K$ 个及以下的非空多重集合中，平均值为 $x$ 的多重集合的个数，并输出其对 $M$ 取模的结果。

## 输入格式

输入通过标准输入以以下格式给出。

> $N$ $K$ $M$

## 输出格式

请按以下格式输出。

> $c_1$ $c_2$ $\cdots$ $c_N$

其中 $c_x$ 表示平均值为 $x$ 的多重集合的个数对 $M$ 取模的结果。

## 样例

### 样例输入 #1

```text
3 1 998244353
```

### 样例输出 #1

```text
1
3
1
```

### 样例输入 #2

```text
1 2 1000000007
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
10 8 861271909
```

### 样例输出 #3

```text
8
602
81827
4054238
41331779
41331779
4054238
81827
602
8
```

## 提示

### 限制条件

- $1 \leq N, K \leq 100$
- $10^8 \leq M \leq 10^9 + 9$
- $M$ 是素数
- 所有输入均为整数

### 样例解释 1

考虑每个 $1$ 到 $3$ 的整数（每个数出现次数在 $0$ 到 $1$ 次）的非空多重集合。
- 平均值为 $x=1$ 的多重集合有 $\{1\}$，共 $1$ 个。
- 平均值为 $x=2$ 的多重集合有 $\{2\},\ \{1,3\},\ \{1,2,3\}$，共 $3$ 个。
- 平均值为 $x=3$ 的多重集合有 $\{3\}$，共 $1$ 个。

### 样例解释 2

考虑 $1$ 到 $1$ 的整数（每个数出现次数在 $0$ 到 $2$ 次）的非空多重集合。
- 平均值为 $x=1$ 的多重集合有 $\{1\},\ \{1,1\}$，共 $2$ 个。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：「解题报告」[ARC104D] Multiset Mean

- 作者：K8He（UID 306045）
- 发布时间：2023-06-14 16:12
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/862jhbhs

# [[ARC104D] Multiset Mean](https://www.luogu.com.cn/problem/AT_arc104_d)

感觉翻译的歧义好大，那先把题面翻译成人话：

------------

> 给定 $n,k$ 和 $m$。对于每个大小在 $[1, n]$ 中的 $x$，求每个元素大小在 $[1, n]$ 中，平均数为 $x$ 且相同元素不超过 $k$ 个的可重集的数量，对 $m$ 取模。
> 
> $1\le n, k\le100$，$m$ 为质数。

------------

题意有个很厉害的转化：整体减去 $x$。也就是说原来我们可以选的数是 $1\sim n$，现在选的是 $1 - x\sim n - x$。

这个时候可选的部分变为了 $[1 - x, -1], 0$ 和 $[1, n - x]$ 三个部分。$0$ 随便选，有 $k + 1$ 种方案。然后要求在 $[1 - x, -1]$ 中和在 $[1, n - x]$ 中选的元素之和相加为零，考虑背包预处理。注意减去空集情况。

$f_{i, j}$ 表示选 $1\sim i$ 的数，和为 $j$ 的方案数。

答案就是：

$$
(k + 1)\sum_{j = 0}^{\frac{n(n + 1)k}{2}}f_{i - 1, j}f_{n - i, j} - 1
$$

~~前天模拟赛刚好学到前缀和优化多重背包，可以优化到 $O(n^2k)$。~~

Update on 2023/10/18：

错了，这个上限是 $O(n^2k)$ 级别的，总复杂度应该是 $O(n^3k)$，感谢 @[369Pai](https://www.luogu.com.cn/user/290023) 指出。

我不知道谁贺的谁的，题解区全说时间复杂度是 $O(n^2k)$。

Code:

```cpp
const ll N = 110;
namespace SOLVE {
	ll n, k, P, f[N][N * N * N], ans[N];
	inline ll rnt () {
		ll x = 0, w = 1; char c = getchar ();
		while (!isdigit (c)) { if (c == '-') w = -1; c = getchar (); }
		while (isdigit (c)) x = (x << 3) + (x << 1) + (c ^ 48), c = getchar ();
		return x * w;
	}
	inline void In () {
		n = rnt (), k = rnt (), P = rnt ();
		return;
	}
	inline void Solve () {
		f[0][0] = 1;
		ll sum = 0, l = 0;
		_for (i, 1, n) {
			sum += i * k, l += k + 1;
			_for (j, 0, i - 1) f[i][j] = f[i - 1][j];
			_for (j, i, sum) f[i][j] = (f[i - 1][j] + f[i][j - i]) % P;
			for_ (j, sum, l) f[i][j] = (f[i][j] - f[i][j - l] + P) % P;
		}
		_for (i, 1, n) {
			ans[i] = 0;
			_for (j, 0, sum) ans[i] = (ans[i] + f[i - 1][j] * f[n - i][j] % P) % P;
			ans[i] = (ans[i] * (k + 1) % P - 1 + P) % P;
		}
		return;
	}
	inline void Out () {
		_for (i, 1, n) printf ("%lld\n", ans[i]);
		return;
	}
}
```

---

### 题解 2：【玫瑰】

- 作者：WeWantToRun（UID 224129）
- 发布时间：2024-08-22 17:54
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/7pz3mbnm

讲个笑话：我看完所有题解加上网上搜索硬是没学会前缀和优化多重背包计数。

于是我想了一个小时才会。

显然平均数左右一正一负本质相同，于是问题转化成 $1\sim i$ 每个数 $k$ 个，总和等于 $j$ 的方案数计数，最后答案就是 $(k+1)\sum _j f_{x-1,j}f_{n-x,j}-1$。

然后大力求这个 $f_{i,j}$ 显然是 $O(n^5)$ 带一个几十分之一的常数，运气好就过去了。然后考虑转移是 $f_{i,j}=\sum _{t\le k}f_{i-1,j-ti}$，所以考虑把 f 当成 $i$ 个数组，每个数组分别做前缀和，然后就可以 $O(1)$ 转移，时间复杂度 $O(n^4)$。

---

### 题解 3：AT_arc104_d [ARC104D] Multiset Mean 题解

- 作者：Super_Cube（UID 481893）
- 发布时间：2024-10-29 17:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/987kb2sx

# Solution

要求可重集平均数为 $x$，那么将可重集中每个数都减去 $x$，依然符合要求的条件为所有元素之和为 $0$。原来是在 $[1,n]$ 中选数，现在就是在 $[1-x,n-x]$ 中选数使得和为 $0$。由于 $0$ 不影响和，可转化为在 $[1,x-1]$ 与 $[1,n-x]$ 这两部分中选数使得两边的和相等。

设 $dp_{i,j}$ 表示在 $[1,i]$ 中选了一些数使得和为 $j$ 的方案数。初始化 $dp_{0,0}=1$。枚举选 $i$ 的个数为 $c$，有转移：$dp_{i,j}=\displaystyle\sum_{c=0}^kdp_{i-1,j-ci}$。答案为 $-1+(k+1)\sum dp_{x-1,i}\cdot dp_{n-x,i}$，因为可以选 $0\sim k$ 个 $0$，此外还要减去全部不选即可重集为空的这种情况。

时间复杂度：$O(n^3k^2)$，但是严重跑不满。

---

### 题解 4：AT_arc104_d 题解

- 作者：rainygame（UID 804607）
- 发布时间：2024-07-23 17:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zqvb1ov0

以下设 $f(x)=\dfrac{x(x+1)}{2}$。

观察样例可以发现，只需要求出 $x \le \lceil\dfrac{n}{2}\rceil$ 的答案就可以了，剩下的对称一下即可。

注意到若将每个数改为它减去 $x$ 的绝对值，那么原序列变为 $b=\{\dots,2,1,0,1,2,\dots\}$。设选出小于 $x$ 的数在 $b$ 里的和为 $S_1$，大于 $x$ 的数为 $S_2$，那么必然有 $S_1=S_2$。

对于这类和固定的选数问题，考虑背包。考虑维护 $x$ 左右两边的背包，但是删除右边背包的一个数感觉很难做。

再次注意到两边的背包本质是相同的——它们都维护了 $k$ 个在 $[1,t]$ 的数，考虑直接预处理出来。设 $f_{i,j}$ 表示只考虑 $[1,i]$ 之间的数，且和恰好为 $j$ 的方案数。显然 $f_{i,j}$ 相当于 $f_{i-1,j}$ 再加入 $k$ 个 $i$，注意转移细节。

时间复杂度理论上为 $O(n^3k^2)$，注意到求 $f_i$ 只需要转移不超过 $kf(\lceil \dfrac{n}{2}\rceil)$ 的背包。具体地，对于 $i<\lceil \dfrac{n}{2}\rceil$ 只需要转移 $kf(i)$ 的背包，对于 $i \ge \lceil\dfrac{n}{2}\rceil$ 只需要转移 $kf(n-i-1)$ 的背包（因为 $x$ 左边的不可能凑出超过 $kf(n-i-1)$ 的和），所以实际计算量非常小。

还可以发现每次转移时都取模太浪费了，不若开 `long long` 之后把取模放到最后统一执行。

然后就可以过了。


```cpp
#include <bits/stdc++.h>
using namespace std;
#define MAXN 100
#define MAXM 130001
#define ct(x) (((x)+1)*(x)/2)

int n, np, k, p;
int ans[MAXN];
long long f[MAXN][MAXM];

signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);

	cin >> n >> k >> p; np = (n-1)/2+1; f[0][0] = 1;
	for (int i(1); i<n; ++i){
		memcpy(f[i], f[i-1], sizeof(f[i]));
		int ft((i<np?ct(i):ct(n-i-1))*k);
		for (int j(1); j<=k; ++j){
			for (int l(ft), ed(i*j); l>=ed; --l) f[i][l] += f[i-1][l-ed];
		}
		for (int j(0); j<=ft; ++j) f[i][j] %= p;
	}

	for (int i(1); i<=np; ++i){
		long long res(0);
		for (int j(0); j<=ct(i-1)*k; ++j){
			(res += f[i-1][j]*f[n-i][j]) %= p;
		}
		res = (res*(k+1)-1+p)%p;
		cout << (ans[i]=res) << '\n';
	}
	if (n % 2 == 0) cout << ans[np] << '\n';
	for (int i(np-1); i; --i) cout << ans[i] << '\n';

	return 0;
}
```

这份代码跑得很优秀，貌似很多复杂度比它优的题解都比它慢很多。

---

### 题解 5：[ARC104D] Multiset Mean 题解

- 作者：User_Authorized（UID 904815）
- 发布时间：2023-11-02 21:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eyygck83

# 题意

给定 $N,K$ 和 $M$。对于每个大小在 $[1,N]$ 中的 $x$，求每个元素大小在 $[1,N]$ 中，平均数为 $x$ 且相同元素不超过 $K$ 个的可重集的数量，对 $M$ 取模。

$1 \le N,K \le 100$，$M$ 为质数。

## 题解

发现对于 $x$，若存在一个合法的集合 $S$，那么有

$$\sum\limits_{y \in S} (x - y) \left[y < x\right] = \sum\limits_{y \in S} (y - x) \left[y > x\right]$$

成立，设 $sum = \sum\limits_{y \in S} (x - y) \left[y < x\right]$，那么可以通过枚举 $sum$ 的值实现计算答案。

现在问题转化为了求使用 $[1, i]$ 中的数构成和为 $sum$ 的集合的数量，这个问题可以通过背包 $\tt{DP}$ 解决。

设 $f_{i, j}$ 表示使用 $[1, i]$ 中的数构成和为 $j$ 的集合的数量，那么有

$$f_{i, j} = \sum\limits_{x = 0}^{K} f_{i - 1, j - i \times x}$$

直接暴力做的话复杂度为 $\mathcal{O}(N^4K)$，写得好的话是可以通过的。

但是我们可以通过使用前缀和优化来通过，这样的话复杂度为 $\mathcal{O}(N^3K)$，可以通过。

## Code

$\mathcal{O}(N^4K)$

```cpp
#include <bits/stdc++.h>

typedef long long valueType;
typedef std::vector<valueType> ValueVector;
typedef std::vector<ValueVector> ValueMatrix;

valueType MOD;

template<typename T1, typename T2, typename T3 = valueType>
void Inc(T1 &a, T2 b, const T3 &mod = MOD) {
    a = a + b;

    if (a >= mod)
        a -= mod;
}

template<typename T1, typename T2, typename T3 = valueType>
void Dec(T1 &a, T2 b, const T3 &mod = MOD) {
    a = a - b;

    if (a < 0)
        a += mod;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 sum(T1 a, T2 b, const T3 &mod = MOD) {
    return a + b >= mod ? a + b - mod : a + b;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 sub(T1 a, T2 b, const T3 &mod = MOD) {
    return a - b < 0 ? a - b + mod : a - b;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 mul(T1 a, T2 b, const T3 &mod = MOD) {
    return (long long) a * b % mod;
}

template<typename T1, typename T2, typename T3 = valueType>
void Mul(T1 &a, T2 b, const T3 &mod = MOD) {
    a = (long long) a * b % mod;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 pow(T1 a, T2 b, const T3 &mod = MOD) {
    T1 result = 1;

    while (b > 0) {
        if (b & 1)
            Mul(result, a, mod);

        Mul(a, a, mod);
        b = b >> 1;
    }

    return result;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout.tie(nullptr);

    valueType N, K;

    std::cin >> N >> K >> MOD;

    valueType const S = K * N / 2 * (N / 2 + 1) / 2;

    ValueMatrix F(N + 1, ValueVector(S + 1, 0));

    F[0][0] = 1;

    for (valueType i = 1; i <= N; ++i) {
        F[i] = F[i - 1];

        for (valueType k = 1; k <= K; ++k)
            for (valueType j = std::min(i * k + K * (i - 1) * i / 2, S); j >= i * k; --j)
                Inc(F[i][j], F[i - 1][j - i * k]);
    }

    for (valueType i = 1; i <= N; ++i) {
        valueType ans = 0;

        for (valueType j = 1; j <= S; ++j) {
            if (F[i - 1][j] == 0 || F[N - i][j] == 0)
                break;
            else
                Inc(ans, mul(F[i - 1][j], F[N - i][j]));
        }

        Mul(ans, K + 1);
        Inc(ans, K);

        std::cout << ans << std::endl;
    }

    return 0;
}
```

---

$\mathcal{O}(N^3K)$

```cpp
#include <bits/stdc++.h>

typedef long long valueType;
typedef std::vector<valueType> ValueVector;
typedef std::vector<ValueVector> ValueMatrix;

valueType MOD;

template<typename T1, typename T2, typename T3 = valueType>
void Inc(T1 &a, T2 b, const T3 &mod = MOD) {
    a = a + b;

    if (a >= mod)
        a -= mod;
}

template<typename T1, typename T2, typename T3 = valueType>
void Dec(T1 &a, T2 b, const T3 &mod = MOD) {
    a = a - b;

    if (a < 0)
        a += mod;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 sum(T1 a, T2 b, const T3 &mod = MOD) {
    return a + b >= mod ? a + b - mod : a + b;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 sub(T1 a, T2 b, const T3 &mod = MOD) {
    return a - b < 0 ? a - b + mod : a - b;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 mul(T1 a, T2 b, const T3 &mod = MOD) {
    return (long long) a * b % mod;
}

template<typename T1, typename T2, typename T3 = valueType>
void Mul(T1 &a, T2 b, const T3 &mod = MOD) {
    a = (long long) a * b % mod;
}

template<typename T1, typename T2, typename T3 = valueType>
T1 pow(T1 a, T2 b, const T3 &mod = MOD) {
    T1 result = 1;

    while (b > 0) {
        if (b & 1)
            Mul(result, a, mod);

        Mul(a, a, mod);
        b = b >> 1;
    }

    return result;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout.tie(nullptr);

    valueType N, K;

    std::cin >> N >> K >> MOD;

    valueType const S = K * N / 2 * (N / 2 + 1) / 2;

    ValueMatrix F(N + 1, ValueVector(S + 1, 0));

    F[0][0] = 1;

    for (valueType i = 1; i <= N; ++i) {
        F[i] = F[i - 1];

        for (valueType j = i; j <= S; ++j)
            Inc(F[i].at(j), F[i][j - i]);

        for (valueType j = S; j >= i * (K + 1); --j)
            Dec(F[i][j], F[i][j - i * (K + 1)]);
    }

    for (valueType i = 1; i <= N; ++i) {
        valueType ans = 0;

        for (valueType j = 1; j <= S; ++j) {
            if (F[i - 1][j] == 0 || F[N - i][j] == 0)
                break;
            else
                Inc(ans, mul(F[i - 1][j], F[N - i][j]));
        }

        Mul(ans, K + 1);
        Inc(ans, K);

        std::cout << ans << std::endl;
    }

    return 0;
}
```

---

### 题解 6：[ARC104D] Multiset Mean

- 作者：Isharmla（UID 1061320）
- 发布时间：2023-08-24 08:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3dwxn03i

题目相当于让你在 $[1,n]$ 种选 $cnt$ 个数，且每一个数的数量不超过 $k$ 的情况下，平均数为 $x$ 的方案数。本质上就是使得这些数和为 $x \times cnt$。这并不好搞，我们不妨对每一个数都减去 $x$。此时，就相当于在求 $(x-x) \times cnt$ 也就是这些数和为 $0$ 了，这是一个很好搞的东西，我们相当于是在 $[1-x,-1]$ 和 $0$ 和 $[1,n-x]$ 三个区间拿东西。我们用 $f_{i,j}$ 表示前 $i$ 个数和为 $j$ 的方案数很自然就可以推出方程。
$$(k+1) \times \sum_{j=1}^{Maxsum} f_{i-1,j}\times f_{n-i,j}-1$$
其中 $Maxsum$ 表示我们可以的到的最大和，减一是为了防止空集。复杂度 $O(n^3k)$。

---

