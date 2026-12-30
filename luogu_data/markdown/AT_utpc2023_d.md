# AT_utpc2023_d DRD String

- 难度：提高+/省选−（difficulty=4）
- 标签：字符串, 动态规划 DP, 动态规划优化, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2023_d

## 题目描述

若存在非空字符串 $D$ 和 $R$（两者可以相同），使得 $S = D + R + D$，其中 $+$ 表示字符串的连接操作，则称字符串 $S$ 为 **DRD 字符串**。

给定可以使用的字符种类数为 $M$，请计算长度为 $N$ 的 DRD 字符串的种数，并将结果对 $998244353$ 取模。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$  $M$

## 输出格式

输出一行，表示长度为 $N$ 的 DRD 字符串数量对 $998244353$ 取模后的值。

## 样例

### 样例输入 #1

```text
6 2
```

### 样例输出 #1

```text
40
```

### 样例输入 #2

```text
3017 7801
```

### 样例输出 #2

```text
515391664
```

## 提示

### 样例解释 1

当可用字符为 $2$ 种（如 `a`、`b`）时，`abbaab`、`aaaaaa` 是长度为 $6$ 的 DRD 字符串。例如 `abbabb`、`aaabbb` 则不是 DRD 字符串。

### 数据范围

- 输入均为整数
- $3 \leq N \leq 10^6$
- $1 \leq M \leq 10^6$

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：DRD String

- 作者：GX6zm（UID 1709391）
- 发布时间：2026-08-26 16:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/79raghrr

## 题解：DRD String
### 分析性质
题目要求字符串存在 $2i < n$ 的 border，等价于：字符串的**最小 border 长度** $i$ 满足 $1 \le i \le \lfloor \frac{n-1}{2} \rfloor$。
### 怎么算答案
设 $A[i]$ 为长度为 $i$ 的 **unbordered string**（没有任何非平凡 border 的串）的数量。  
如果一个串的最小 border 长度为 $i$，那么它的前 $i$ 个字符和后 $i$ 个字符必须相同，且这 $i$ 个字符必须是 unbordered 的（否则会有更小的 border）。中间的 $n-2i$ 个字符可以随便填。  
所以，最小 border 长度恰好为 $i$ 的串的数量，就是 $A[i] \times m^{n-2i}$。  
答案就是：$\sum_{i=1}^{\lfloor (n-1)/2 \rfloor} A[i] m^{n-2i}$。

### 怎么求 $A[i]$
对于长度为 $i$ 的所有 $m^i$ 个串，它们要么是 unbordered 的，要么有最小 border $j \le \lfloor i/2 \rfloor$。  
所以：$A[i] = m^i - \sum_{j=1}^{\lfloor i/2 \rfloor} A[j] m^{i-2j}$。

### 怎么优化时间复杂度
直接算上面的求和是 $O(N^2)$ 的，会 TLE。  
我们把 $m^i$ 提出来：$A[i] = m^i \left(1 - \sum_{j=1}^{\lfloor i/2 \rfloor} A[j] m^{-2j}\right)$。  
令 $S_i = \sum_{j=1}^{\lfloor i/2 \rfloor} A[j] m^{-2j}$。  
我们能 $O(1)$ 维护 $S_i$，从而 $O(1)$ 算出 $A[i]$。

### 复杂度
时间 $O(N)$，空间 $O(N)$。
### 代码
::::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N = 5e5 + 7, mod = 998244353;
int n, m, len;
int ans, sum, a[N], ai;

int qkp(int x, int y){
	int res = 1, bas = x;
	for (; y; bas = bas * bas % mod, y >>= 1)
		if (y & 1) res = res * bas % mod;
	return res;
}

signed main(){
    cin >> n >> m;
	len = (n - 1) >> 1;
	
	int mi = m % mod, mn_2i = qkp(m, n - 2);
	int invm = qkp(m, mod - 2), invm_2 = invm * invm % mod;
	int invm_i = invm;
	
	for (int i = 1; i <= len; i++){
		if ((i & 1) == 0){
			sum += a[i / 2] * invm_i % mod;
			if (sum >= mod) sum -= mod;
		}
		
		ai = mi * (1 - sum + mod) % mod, a[i] = ai;
		ans += ai * mn_2i % mod;
		if (ans >= mod) ans -= mod;
		
		(mi *= m) %= mod;
		(mn_2i *= invm_2) %= mod;
		(invm_i *= invm) %= mod;
	}
	cout << ans << '\n';
}
```
::::  
[AC 记录](https://atcoder.jp/contests/utpc2023/submissions/78708259)

---

### 题解 2：题解：AT_utpc2023_d DRD String

- 作者：EuclidAlgo（UID 1002002）
- 发布时间：2026-10-05 16:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kb53mwof

好题，必须记录一下。
### Description
求长度为 $N$，字符集大小为 $M$ 的，存在 border 长度**严格小于** $\frac{N}{2}$ 的字符串个数。
### Analyse
首先把题目条件放宽一点，我们先求长度为 $i$ 且存在 border 长度**不大于** $\frac{i}{2}$ 的字符串个数，数量设为 $f_i$。

然后相对地设长度为 $i$ 且无 border 的字符串个数为 $g_i$，则显然 $f_i + g_i = M^i$。

考虑 $f_i$ 的求法，显然有
$$
\begin{aligned}
f_i &= \sum_{j \le \frac{i}{2}}{g_j M^{i - 2j}}\\
&= M^i \sum_{j \le \frac{i}{2}}{g_j M^{-2j}}
\end{aligned}
$$
不难发现可以前缀和优化。然后再由 $f_i$ 求出 $g_i$ 即可。最后的答案为
$$
\sum_{i < \frac{n}{2}} g_i M^{N - 2i}
$$
总时间复杂度为 $\mathcal{O}(N)$。
### Code
写的比较石，仅供参考。
:::warning[注意]{open}
代码里 $f$ 和 $g$ 的定义与上文恰好相反，这里谢罪 orz。
:::
```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

const int N = 1e6 + 5, mod = 998244353;

typedef long long ll;

int n, m;
ll f[N], g[N], sum[N];
ll qpow(ll a, ll b) {
    ll res = 1;
    while (b) {
        if (b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}
int main() {
    cin >> n >> m;
    f[1] = m, g[1] = 0, sum[1] = qpow(m, mod - 2);
    ll all = m, t = sum[1] * sum[1] % mod, s = t; // t = m ^ (-2)
    for (int i = 2; i <= n; i++) {
        all = all * m % mod;
        g[i] = all * sum[i / 2] % mod;
        f[i] = ((all - g[i]) % mod + mod) % mod;
        s = s * t % mod;
        sum[i] = (sum[i - 1] + f[i] * s % mod) % mod;
    }
    ll ans = 0;
    s = qpow(m, n);
    for (int i = 1; i <= (n - 1) / 2; i++) {
        s = s * t % mod;
        ans = (ans + f[i] * s % mod) % mod;
    }
    cout << ans;
    return 0;
}
```

---

