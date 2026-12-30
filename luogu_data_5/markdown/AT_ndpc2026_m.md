# AT_ndpc2026_m 数字

- 难度：提高+/省选−（difficulty=5）
- 标签：快速莫比乌斯变换 FMT
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_m

## 题目描述

给定一个长度为 $2^N$ 的字符串 $S$，该字符串仅由字符 `1`、`2`、$\dots$、`9` 组成。

对于每个满足 $0 \leq n \leq 2^N - 1$ 的非负整数 $n$，定义 $f(n)$ 如下：

- 枚举所有非负整数 $i$ 满足 $n\,\mathrm{OR}\,i = n$，并将它们升序排列，记为 $i_1, i_2, \dots, i_k$。其中 $\mathrm{OR}$ 表示按位或运算。
- 取 $S$ 的第 $i_1+1$、$i_2+1$、$\dots$、$i_k+1$ 个字符，按顺序依次拼接得到新字符串 $T$。
- 把字符串 $T$ 作为十进制整数解释，得到数值 $X$。定义 $f(n) = X \bmod 998244353$。

请计算所有 $f(0), f(1), \dots, f(2^N-1)$ 的值，并输出下式的结果，其中 $\mathrm{XOR}$ 表示按位异或运算：

$$
\displaystyle \sum_{n=0}^{2^N-1} \left(f(n) \ \mathrm{XOR} \ n\right)
$$

## 输入格式

输入包含一行：

> $N$   $S$

## 输出格式

输出一个整数，表示

$$
\displaystyle \sum_{n=0}^{2^N-1} \left(f(n) \ \mathrm{XOR} \ n\right)
$$

的值。

## 样例

### 样例输入 #1

```text
2
1234
```

### 样例输出 #1

```text
1262
```

### 样例输入 #2

```text
4
6415986517946482
```

### 样例输出 #2

```text
790534415
```

## 提示

### 样例解释 1

对于所有 $0 \leq n \leq 2^N - 1$，$f(n)$ 的值如下：

- 当 $n=0$ 时，$f(n)=1$
- 当 $n=1$ 时，$f(n)=12$
- 当 $n=2$ 时，$f(n)=13$
- 当 $n=3$ 时，$f(n)=1234$

所以输出为 $(1\ \mathrm{XOR}\ 0) + (12\ \mathrm{XOR}\ 1) + (13\ \mathrm{XOR}\ 2) + (1234\ \mathrm{XOR}\ 3) = 1 + 13 + 15 + 1233 = 1262$。

### 数据范围

- $1 \leq N \leq 22$
- $S$ 是一个长度为 $2^N$ 仅包含 `1`、`2`、$\dots$、`9` 的字符串。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_ndpc2026_m 数字 / ARIS0_0 - 33

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-05-07 20:59
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/djbwt848

## 前言

其实 5 分题并不可怕，主要是想清楚，一步一步的去搞。

## 思路

下文的加法操作为字符串拼接，用符号 $*$ 表示。

题目中主要有一个突破口：序列长度为二的乘方形式。

主要有一个难点：他限制大小关系。

我们考虑二进制的特点，你就是把比第 $j$ 位低的所有数位填满，还是不如只填第 $j$ 位一位来的大，这样我们就有大小关系了。

我们考虑从低到高枚举每一位，将删除这一位以及更低的位全部拼接在他前面，这里拼在前面的原因是以前的删除的位低，也就是肯定比新加进来的删除这一位的大。

那么设 $f_{i, j}$ 表示 $f(i)$ 在只考虑删除 $j$ 位及更低位的值，那么对于当前位 $j$，遍历每一个这一位有数值的 $i$，令 $f_{i, j} = f_{i - 2^j, j - 1} + f_{i, j - 1}$，对于没有这一位的，$f_{i, j} = f_{i, j - 1}$。

这样问题就解决了，但是我们其实需要滚动数组优化。

## 代码技巧

我们考虑拼接这个操作咋办，还有这个模数也很烦。

我们不妨将每个数字表示为二元组 $(x, y)$，其中 $x$ 是 $10$ 的这个数字的位数次幂取模过后的数值，$y$ 是这个数字取模过后的数值。

那么拼接 $(x_a, y_a)$ 和 $x_b, y_b$ 会得到 $(x_ay_a, x_by_a+y_b)$，并将两项取模即可。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 22, M = (1 << 22) + 5, mod = 998244353;

namespace ARIS0_0{
	int n;
	pii a[M];
	
	void init(){
	}
	pii add(pii a, pii b){
		// a.se, 拼接 * a.fi
		// b.se, 拼接 * b.fi
		return {1ll * a.fi * b.fi % mod, (1ll * b.fi * a.se % mod + b.se) % mod};
	}
	void solve(){
		cin >> n;
		for (int i = 0; i < (1 << n); i ++ ){
			char c; cin >> c; a[i] = {10, c - '0'};
		}
		
		for (int i = 0; i < n; i ++ )
			for (int j = 0; j < (1 << n); j ++ )
				if ((j >> i) & 1)
					a[j] = add(a[j - (1 << i)], a[j]);
		
		int ans = 0;
		for (int i = 0; i < (1 << n); i ++ ) ans += a[i].se ^ i;
		cout << ans << "\n";
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::single();
}
// 其实不爱漫漫长夜，因为你才多了情结，可是蜷缩的回忆不热烈，我如何把孤单融解
// ARIS0_0 - 33
```

---

### 题解 2：题解：AT_ndpc2026_m 数字

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2026-06-25 14:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b7solmc5

评价是远比 L 简单。

首先理解题面。实际上第 $i$ 个结果的值是 $i$ 的子集下标上的所有数字拼在一起。

由此不难想到一种分治策略。设当前处理的序列 $a$ 长度为 $2^n$。$a$ 在初始时即为输入序列。

若 $n=1$，则 $a_1\leftarrow 10a_0+a_1$。

否则，将序列分为两个长度为 $2^{n-1}$ 的序列，令 $n\leftarrow n-1$，分别处理。

分开的两个序列各自处理完毕后，考虑合并。

显然有 $\forall 0\le x<2^{n-1},\operatorname{len}(a_x)=\operatorname{len}(a_{x+2^{n-1}})=2^{\operatorname{popcount}(x)}$。那么，要将左边的结果拼到右边，显然需要将其乘上 $10^{2^{\operatorname{popcount}(x)}}$。

因此，对于每个 $0\le x<2^{n-1}$，

$$
a_{x+2^{n-1}}\leftarrow 10^{2^{\operatorname{popcount}(x)}}a_x+a_{x+2^{n-1}}
$$

完成所有步骤后，$a$ 即为答案序列。

注意读题。输出是不取模的。

```c++
#include <iostream>
#include <string>
using namespace std;
const int N = 1 << 22, mod = 998244353;
int ret[N], n, pw[25], ppc[N];
string s;
using ll = long long;
ll res;
inline int adm(int x, int y)
{
	return (x + y >= mod ? x + y - mod : x + y);
}
void dfs(int *rt, int tn)
{
	if (tn == 1)
	{
		rt[1] = (10ll * rt[0] + rt[1]) % mod;
		return;
	}
	dfs(rt, tn - 1);
	dfs(rt + (1 << (tn - 1)), tn - 1);
	for (int i = 0; i < (1 << (tn - 1)); i++)
	{
		rt[i + (1 << (tn - 1))] = (1ll * pw[ppc[i] + 1] * rt[i] + rt[i + (1 << (tn - 1))]) % mod;
	}
}
int main()
{
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(0);
	cin >> n >> s;
	pw[0] = 1, pw[1] = 10;
	for (int i = 2; i <= n; i++)
		pw[i] = 1ll * pw[i - 1] * pw[i - 1] % mod;
	for (int i = 0; i < (1 << n); i++)
		ret[i] = s[i] - '0';
	for (int i = 1; i < (1 << n); i++)
	{
		ppc[i] = ppc[i >> 1] + (i & 1);
	}
	dfs(ret, n);
	for (int i = 0; i < (1 << n); i++)
	{
		// cout << ret[i] << " \n"[i == (1 << n) - 1];
		res += ret[i] ^ i;
	}
	cout << res << '\n';
}
```

---

### 题解 3：AT ndpc M

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u5bxzxkz

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## M

看到 $n \operatorname{OR} i = n$，等价于 $i \subseteq n$，所以就是把 $s[i+1]$ 顺序拼接得到 $f(n)$。

$n \operatorname{OR} i = n$ 在或卷积 FWT 中，$i$ 对 $n$ 的转移是有顺序的，回想一下 FWT 的过程：我们按位分治，对于该位为 $1$，它的子集是该位为 $0$ 的子集与该位为 $1$ 的子集合并，右半的新值为左半的值和右半的值**按顺序**合并后得到的结果！

对顺序的维持直接允许我们去对 $f$ 做拼接，只需要维护再一下长度我们就可以顺利合并。

时间复杂度 $O(n2^n)$。话说这种 dp 还是比较套路的。

```cpp
#include<iostream>
using namespace std;
#define int long long
const int M = (1 << 22) + 5;
const int mod = 998244353;

int n,m,pw[M],f[M],len[M];
string s;

signed main()
{
    cin >> n; m = 1 << n;
    pw[0] = 1; for(int i=1;i<=m;i++) pw[i] = pw[i-1] * 10 % mod;
    cin >> s; for(int i=0;i<m;i++) f[i] = s[i] - '0', len[i] = 1;
    for(int x=1;x<m;x<<=1)
        for(int i=0;i<m;i+=x<<1)
            for(int j=0;j<x;j++)
            {
                f[i+x+j] = (f[i+j] * pw[len[i+x+j]] + f[i+x+j]) % mod;
                len[i+x+j] = len[i+x+j] + len[i+j];
            }
    int ans = 0;
    for(int i=0;i<m;i++) ans = (ans + (f[i] ^ i));
    cout << ans << '\n';
    return 0;
}
```

---

### 题解 4：题解：AT_ndpc2026_m 数字

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-09-02 11:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lirau5mu

转自 [Next DP Contest 小记](https://www.luogu.com.cn/article/9gq6cc64)。有改动。

与一般的题解不太相同，这是针对有基础选手划分阶段逐步提示的题解。

被诈骗了。

::::info[类型]

分治型 dp。

::::

::::info[定义]

定义 $f_u$ 表示 $u$ 子集所组成的数模 $998244353$ 的值。

::::

::::info[转移]

合并。假设左边的是 $g_S$，右边的是 $f_S$。答案是 $h_S$。$f_S$ 和 $g_S$ 的大小为 $k$。

$h_S = g_S$，$h_{S + k} = g_S \cdot 2^{\operatorname{popcount}(S)} + f_S$。

对半分递归。这样每一位都能合并上。

::::

::::info[结果]

合并到最后的数组就是结果。

::::

::::info[参考代码]

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n, ans, pw[1 << 22 | 8];
string s;
const int mod = 998244353;
vector<int> vec;
vector<int> merge(vector<int> f, vector<int> g){
	vector<int> ans(f.size() + g.size(), 0);
	for (int S = 0; S < g.size(); S++){
		ans[S] = g[S];
		ans[f.size() + S] = (g[S] * pw[1 << __builtin_popcount(S)] + f[S]) % mod;
	}
	return ans;
}
vector<int> solve(int l, int r){
	if (r == l){
		vector<int> ans(1, 0);
		ans[0] = s[l] - '0';
		return ans;
	}
	int mid = (l + r) >> 1;
	return merge(solve(mid + 1, r), solve(l, mid));
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n >> s;
	pw[0] = 1;
	for (int i = 1; i < (1 << n); i++)
		pw[i] = ((pw[i - 1] << 3) + (pw[i - 1] << 1)) % mod;
	vec = solve(0, (1 << n) - 1);
	for (int i = 0; i < (1 << n); i++)
		ans += (vec[i] ^ i);
	cout << ans;
	return 0;
}
```

::::

---

