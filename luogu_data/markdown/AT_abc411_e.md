# AT_abc411_e [ABC411E] E [max]

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 期望
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc411_e

## 题目描述

有 $N$ 个六面骰子，第 $i$ 个骰子的六个面分别写有数字 $A_{i,1},A_{i,2},A_{i,3},A_{i,4},A_{i,5},A_{i,6}$。

现在所有骰子同时被掷出，请你求出所有骰子向上的那面写有的数字的最大值的期望，对 $998244353$ 取模。

求期望对 $998244353$ 取模的值，即将其表示为最简分数 $\frac{P}{Q}$，并找出一个唯一存在的整数 $0\le R<998244353$ 满足 $Q\times R\equiv P\pmod{998244353}$。$R$ 即为所求。

## 输入格式

第一行一个整数 $N(1\le N\le 10^5)$。\
接下来 $N$ 行，每行六个整数 $A_{i,1},A_{i,2},A_{i,3},A_{i,4},A_{i,5},A_{i,6}(1\le A_{i,j}\le 10^9)$。

## 输出格式

一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
2
1 1 4 4 4 4
1 1 1 3 3 3
```

### 样例输出 #1

```text
332748121
```

### 样例输入 #2

```text
2
1 1 1 1 1 1
2 2 2 2 2 2
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
8
55 76 80 21 34 28
82 84 2 32 56 17
11 57 37 28 39 18
47 2 97 25 75 29
72 45 22 75 26 81
6 79 16 68 68 40
31 80 68 57 18 55
49 10 63 91 93 40
```

### 样例输出 #3

```text
213725517
```

## 提示

**样例 1 解释**

令 $x_i$ 表示第 $i$ 个骰子上面那面掷出的数字。

$x_1=1,x_2=1$：发生的概率为 $\frac{2}{6}\times\frac{3}{6}=\frac{1}{6}$，各骰子朝上的数字的最大值为 $1$。\
$x_1=1,x_2=3$：发生的概率为 $\frac{2}{6}\times\frac{3}{6}=\frac{1}{6}$，各骰子朝上的数字的最大值为 $3$。\
$x_1=4,x_2=1$：发生的概率为 $\frac{4}{6}\times\frac{3}{6}=\frac{1}{3}$，各骰子朝上的数字的最大值为 $4$。\
$x_1=4,x_2=3$：发生的概率为 $\frac{4}{6}\times\frac{3}{6}=\frac{1}{3}$，各骰子朝上的数字的最大值为 $4$。

因此，所求的期望值为 $\frac{1}{6}\times 1+\frac{1}{6}\times 3+\frac{1}{3}\times 4+\frac{1}{3}\times 4=\frac{10}{3}\equiv 332748121\pmod{998244353}$。

**样例 2 解释**

两个骰子掷出的数总是 $1,2$，故最大值的期望为 $2$。

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：AT_abc411_e [ABC411E] E [max]

- 作者：tokitsukaze（UID 236937）
- 发布时间：2025-06-27 21:53
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/59xoasvr

**感觉我的做法完全没有细节。**

### Base

先介绍一下基本思路。

首先这个题是一个假的期望题，考虑按照期望的定义计算：$\text{期望} = \text{值} \times \text{概率}$。对于每种值，它的概率又为：$\dfrac{\text{方案数}}{\text{总方案数}}$。显然，总方案数为 $6^n$，那么问题转化成对于每一种值，求它所对应的方案数。

### Solution

考虑枚举最大值 $v$，求当前最大值所对应的方案数 $f_v$。

先举个例子

```
2
1 1 4 4 4 4
1 1 1 4 4 4
```

手算一下，当 $v=4$ 时，$f_v=4 \times 6 + 3 \times 6 - 3 \times 4$。

发现当骰子数量较多时，这么算并不好算，考虑把减法去掉，即如何避免算重。

发现其实 $f_v=4 \times 6 + 3 \times 2$。

即第一次计算的是 $1$ 号骰子中 $v=4$ 的方案数，计算完后就不考虑 $1$ 号骰子 $v=4$ 了，直接把 $1$ 号骰子中的 $v=4$ 全删除，变成：

```
1 1
1 1 1 4 4 4
```

接下来再计算 $2$ 号骰子 $v=4$ 的方案数，以此类推。

所以我们发现，对于每个骰子，相同的数可以一起计算；不同骰子又可以分开计算。

考虑把每个骰子相同的数捆绑起来一起算，然后维护一个数组 $len_i$ 表示第 $i$ 个骰子当前剩下几个数。

假设当前枚举到的最大值为 $v$，个数为 $cnt$，并且属于第 $id$ 个骰子，那么当前对期望的贡献就是 $v \times \dfrac{cnt \times \prod_{i=1}^n len_i}{len_{id}}$，之后让 $len_{id}$ 减掉 $cnt$ 即可。

$(\prod_{i=1}^n len_i)$ 这玩意可以用一个变量通过*乘法逆元*动态维护。

时间复杂度 $O(n \log n)$，$1$ 到 $6$ 的逆元可以预处理，瓶颈在排序。

[AC记录](https://atcoder.jp/contests/abc411/submissions/66965322)

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int INF=0x3f3f3f3f;
const ll LLINF=0x3f3f3f3f3f3f3f3fLL;
const int MAX=1e5+10;
const int mod=998244353;
ll qpow(ll a,ll b)
{
	ll res=1;
	while(b>0)
	{
		if(b&1) res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
ll inv(ll x){return qpow(x,mod-2);}
struct node{int v,cnt,id;};
int len[MAX];
int main()
{
	int n,i,j,a[7],cnt;
	ll fz,fm,now;
	scanf("%d",&n);
	vector<node> res;
	for(i=1;i<=n;i++)
	{
		len[i]=6;
		for(j=1;j<=6;j++) scanf("%d",&a[j]);
		sort(a+1,a+1+6);
		cnt=1;
		for(j=2;j<=6;j++)
		{
			if(a[j]==a[j-1]) cnt++;
			else
			{
				res.push_back({a[j-1],cnt,i});
				cnt=1;
			}
		}
		res.push_back({a[6],cnt,i});
	}
	sort(res.begin(),res.end(),[](node x,node y){
		return x.v>y.v;
	});
	fm=qpow(6,n);
	fz=0;
	now=fm;
	for(auto &it:res)
	{
		now=now*inv(len[it.id])%mod;
		fz=(fz+now*it.cnt%mod*it.v)%mod;
		len[it.id]-=it.cnt;
		now=now*len[it.id];
	}
	printf("%lld\n",fz*inv(fm)%mod);
	return 0;
}
```

---

### 题解 2：AT_abc411_e 题解

- 作者：Roy_2010（UID 1036945）
- 发布时间：2025-06-22 13:20
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/jw146oxz

# AT_abc411_e  题解
有趣的期望题。
## 思路
首先不难注意到这题的方案总数是有限的，所以我们可以枚举所有的方案以计算期望。\
时间复杂度显然不支持枚举所有方案。\
再次观察之后我们发现所有方案的结果一定落在给出的 $6N$ 个数之内。所以我们可以通过枚举最大值来计算期望。\
现在我们只要枚举最大值 $k$，然后计算骰子的最大值恰好为 $k$ 的概率 $P(k)$，答案即为 $\sum kP(k)$。\
又因为所有方案的概率都是等可能的，所以只要求出骰子的最大值恰好为 $k$ 的方案数 $f(k)$ 即可，答案为 $\sum kP(k) = \sum\frac{kf(k)}{6 ^ n}$。

接下来就是如何求解最大值刚好等于 $k$ 的方案数。\
我们发现直接将每个骰子不大于 $k$ 的面数相乘，会得到最大值小于等于 $k$ 的方案数。\
那直接将每个骰子不大于 $k - 1$ 的面数相乘，会得到最大值小于 $k$ 的方案数。\
二者作差不就是刚好为 $k$ 的方案数了吗。

我们发现暴力实现是 $O(n^2)$ 的复杂度，无法通过。\
不难发现每个骰子不大于 $k$ 的面数可以由不大于 $k - 1$ 的面数递推过来，所以只要从小到大枚举然后配合单调指针即可。\
注意 $0$ 个面时的处理。
## Code
时间复杂度 $O(N\log N)$，瓶颈在排序。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N (100000)
#define MOD (998244353)
#define pii pair<int, int>
#define fi first
#define se second

int Quick_pow(int x, int y = MOD - 2) {
    int ans = 1, res = x;
    while (y) {
        if (y & 1) ans = 1ll * ans * res % MOD;
        res = 1ll * res * res % MOD; y >>= 1;
    }
    return ans;
}

int n, ans = 0, tot;
int lsh[6 * N + 5], tp = 0;
int a[N + 5][7];
int nw = 1, cnt = 0;
int t[N + 5];
pair<int, int> b[6 * N + 5];
int inv[7];

int main() {
    scanf("%d", &n); tot = Quick_pow(Quick_pow(6, n));
    inv[1] = 1;
    for (int i = 2; i <= 6; ++i) inv[i] = 1ll * inv[MOD % i] * (MOD - MOD / i) % MOD;
    for (int i = 1; i <= n; ++i) for (int j = 1; j <= 6; ++j) { scanf("%d", a[i] + j); lsh[++tp] = a[i][j]; b[tp] = {a[i][j], i}; }
    sort(lsh + 1, lsh + tp + 1);
    tp = unique(lsh + 1, lsh + tp + 1) - lsh - 1;
    sort(b + 1, b + 6 * n + 1);
    fill(t + 1, t + n + 1, 0); cnt = n;
    for (int i = 1, pnt = 1; i <= tp; ++i) {
        // mmax = i
        int tmp, sty;
        // tmp < mmax

        while (pnt <= 6 * n && b[pnt].fi < lsh[i]) {
            if (t[b[pnt].se] == 0) --cnt;
            else nw = 1ll * nw * inv[t[b[pnt].se]] % MOD * (t[b[pnt].se] + 1) % MOD;
            ++t[b[pnt++].se];
        }
        if (!cnt) sty = nw;
        else sty = 0;

        while (pnt <= 6 * n && b[pnt].fi <= lsh[i]) {
            if (t[b[pnt].se] == 0) --cnt;
            else nw = 1ll * nw * inv[t[b[pnt].se]] % MOD * (t[b[pnt].se] + 1) % MOD;
            ++t[b[pnt++].se];
        }
        if (!cnt) tmp = nw;
        else tmp = 0;

        tmp = ((tmp - sty) % MOD + MOD) % MOD;
        ans = (ans + 1ll * tmp * tot % MOD * lsh[i] % MOD) % MOD;
    }
    printf("%d\n", ans);
    return 0;
}

```

---

### 题解 3：题解：AT_abc411_e [ABC411E] E [max]

- 作者：Eterna（UID 1348260）
- 发布时间：2025-06-22 18:03
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/uxnxxqeo

以下用 $v$ 表示值域。

考虑如何求最大值 $\le x$ 的概率。

设 $f_{i,j}$ 表示前 $i$ 个骰子中最大值 $\le j$ 的概率。容易得到：

$$f_{i,j}=f_{i-1,j} \times \frac{\sum_{k=1}^{6}[a_{i,k}\le j]}{6}$$

可以得到 $x$ 为最大值的概率是 $(f_{n,x}-f_{n,x-1})$，则答案为 $\sum _{i=1}^{v}i\times (f_{n,i}-f_{n,i-1})=vf_{n,v}-\sum_{i=1}^{v-1}f_i$。

但是复杂度直接爆出一个 $\mathcal{O}(nv)$ 了。

考虑用数据结构优化它，我们发现对于每个 $i$，本质不同的 $\sum_{k=1}^{6}[a_{i,k}\le j]$ 只有 $\mathcal{O}(1)$ 种。

从序列维上扫，维护 $b_j=f_{i,j}$。分别对每个骰子的点数排序，向后推一次对区间 $[a_{i,j},a_{i,j+1})$ 乘上 $\frac{j}{6}$。注意区间 $[1,a_{i,1})$ 要乘上 $0$。

使用动态开点线段树，标记永久化，统计答案时枚举线段树的根到所有结点的路径即可。

复杂度是 $\mathcal{O}(n \log v)$。

离散化后应该可以做到 $\mathcal{O}(n \log n)$。

---

### 题解 4：AT_abc411_e

- 作者：jojo222（UID 1046434）
- 发布时间：2025-06-22 08:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/z0upv2w7

### 翻译（仅供参考）
有 $N$ 个六面骰子。骰子上的数字从 $1$ 到 $N$ 编号，骰子 $i$ 上的数字是 $A_{i,1},A_{i,2},\cdots,A_{i,6}$。

现在，所有 $N$ 个骰子将同时掷出。求所有骰子掷出的面上的数字中的最大值的期望值，模 $998244353$。

对于任何一个骰子，掷出时出现的面是独立且均匀随机选择的。

求期望值模 $998244353$。

可以证明所求的期望值总是一个有理数。此外，在问题的约束下，可以证明当值表示为不可约分数 $\frac PQ$ 时，我们有 
$Q\not\equiv0\pmod{998244353}$。因此，存在一个唯一的整数 $R$ 使得 $R\times Q\equiv P\pmod{998244353},0\le R<998244353$ 。求这个 $R$。

### 题解
首先先看样例找找规律吧！比如说 #1：
- 最大值为 $4$ 有 $24$ 种可能，和为 $96$；
- 最大值为 $3$ 有 $6$ 种可能，和为 $6$；
- 最大值为 $1$ 有 $6$ 种可能，和为 $6$。

如果 $4$ 分散在不同的的骰子怎么办？要每个位置都要遍历一遍，还要减去重叠，多麻烦啊！不如这样：
- 最大值小于等于 $4$ 有 $6\times6=36$ 种可能；
- 最大值小于等于 $3$ 有 $2\times6=12$ 种可能；
- 最大值小于等于 $1$ 有 $2\times3=6$ 种可能。

这样就方便多了，每次只需要改变几个乘数就行了！例如 $6$ 变成 $2$ 去掉了 $4$ 个 $4$，$6$ 变成 $3$ 去掉了$3$ 个 $3$。

最后将答案除以 $6^N$。~~其实不需要考虑最简分数。~~

~~不说逆元了。~~

[代码](https://atcoder.jp/contests/abc411/submissions/66978657)。

---

### 题解 5：题解：AT_abc411_e [ABC411E] E [max]

- 作者：P2441M（UID 1063026）
- 发布时间：2025-06-22 11:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/12soavjm

## 题意

有 $n$ 个 $6$ 面骰子，第 $i$ 个骰子的 $6$ 个面上分别是 $a_{i,1},a_{i,2},\cdots,a_{i,6}$。同时投出这 $n$ 个骰子，求投出的数字的最大值的期望值，答案对 $998244353$ 取模。$1\leq n\leq 10^5$，$1\leq a_{i,j}\leq 10^9$。

## 题解

调了半天。


考虑枚举最大值 $x$，令 $cnt(x)$ 表示投出的所有数字的最大值为 $x$ 的方案数，那答案就是

$$
\frac{1}{6^n}\sum_{x}cnt(x)x
$$

把所有 $a_{i,j}$ 离散化一下，变成 $b_1,b_2,\cdots,b_m$，那就变成了

$$
\frac{1}{6^n}\sum_{i=1}^mcnt(b_i)b_i
$$

发现 $cnt(b_i)$ 不好算，经典地，将其差分为 $cnt(\leq b_i)-cnt(\leq b_{i-1})$，于是转化成快速计算 $cnt(\leq b_i)$。用 $c_j$ 表示 $a_{j,1},a_{j,2},\cdots,a_{j,6}$ 中 $\leq b_i$ 的数的个数，于是

$$
cnt(\leq b_i)=\prod_{j=1}^nc_j
$$

考虑维护好这个 $\prod_{j=1}^nc_j$。考虑当 $i\leftarrow i+1$ 时，变化就是对于每个 $a_{j,k}=b_i$，令 $c_j\leftarrow c_j+1$。设当前乘积为 $p$，则当 $c_j\leftarrow c_j+1$ 时，有 $p\leftarrow p+\frac{p}{c_j-1}$（这里的 $c_j$ 是新的 $c_j$）。所以每次 $c_j$ 加 $1$，我们都能 $\mathcal{O}(1)$ 更新 $p$，总变化量为 $6n$。时间复杂度 $\mathcal{O}(n\log{n})$，瓶颈在于离散化。

实现时，由于一开始 $c$ 都是 $0$，所以直接这么更新会出错，那么我们记录 $c$ 中 $0$ 的个数以特判即可。具体可以看看代码。

## 代码

```cpp
#include <iostream>
#include <algorithm>
#include <vector>

using namespace std;

#define lowbit(x) ((x) & -(x))
#define chk_min(x, v) (x) = min((x), (v))
#define chk_max(x, v) (x) = max((x), (v))
typedef long long ll;
typedef pair<int, int> pii;
const int N = 1e5 + 5, MOD = 998244353;

inline int add(int x, int y) { return x += y, x >= MOD ? x - MOD : x; }
inline int sub(int x, int y) { return x -= y, x < 0 ? x + MOD : x; }
inline void cadd(int &x, int y) { x += y, x < MOD || (x -= MOD); }
inline void csub(int &x, int y) { x -= y, x < 0 && (x += MOD); }

int n, ans, a[N][7], cnt[N];
int sz, cnt0, b[N * 6], c[N * 6];
vector<int> buc[N * 6];

inline int qpow(int a, ll b) {
	int res = 1;
	for (; b; b >>= 1) {
		if (b & 1) res = (ll)res * a % MOD;
		a = (ll)a * a % MOD;
	}
	return res;
}

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; ++i) {
    	for (int j = 1; j <= 6; ++j) cin >> a[i][j], b[++sz] = a[i][j];
    }
    sort(b + 1, b + sz + 1), sz = unique(b + 1, b + sz + 1) - (b + 1);
    for (int i = 1; i <= n; ++i)
    	for (int j = 1; j <= 6; ++j)
    		buc[lower_bound(b + 1, b + sz + 1, a[i][j]) - b].push_back(i);
    cnt0 = n;
    for (int i = 1, prod = 1; i <= sz; ++i) {
    	for (int x : buc[i]) {
    		if (!cnt[x]) --cnt0, ++cnt[x];
    		else prod = add(prod, (ll)prod * qpow(cnt[x]++, MOD - 2) % MOD);
    	}
    	c[i] = cnt0 ? 0 : prod;
    	cadd(ans, (ll)sub(c[i], c[i - 1])* b[i] % MOD);
    }
    cout << (ll)ans * qpow(6, MOD - 1 - n) % MOD;
    return 0;
}
```

---

### 题解 6：题解：AT_abc411_e [ABC411E] E [max]

- 作者：cshur（UID 1372132）
- 发布时间：2025-06-22 14:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v8dryczc

赛时想出~~没时间打出来~~。

## 思路

我们可以考虑最大值为 $k$ 的方案数，问题化为：求 $n$ 个骰子都小于等于 $k$ 方案数。

将每个 $A_i$ 排序，设第 $i$ 个骰子对总方案数的贡献为 $P_i$，则 $P_i$ 等于第 $i$ 个骰子 $6$ 个面中数字小于或等于 $k$ 的数字数量。

设骰子第 $i$ 面的值为 $a_i$。发现当 $k$ 从小往大扫过时，每个骰子 $P$ 只在第 $a_i$ 时变化。记录 $k = x$ 时，产生变化的骰子，进行更新，总复杂度是 $O(n \log n + \log MOD)$。

## 实现的一些问题

1. 离散化，数据范围降至 $6 \times 10^{5} $，注意不要漏掉 $6$ 这个常数，否则会 `RE`。
2. 注意到“$n$ 个骰子都小于等于 $k$ 方案数”还包括“$n$ 个骰子都小于等于 $k-1$ 方案数”，所以设 $n$ 个骰子都小于等于 $k$ 方案数为 $Ans_k$ 则累加答案时应使用 $Ans_k-Ans_{k-1}$。
3. 按照目前方法写，第 $2$ 个样例会出错。手模样例发现，当 $k = 1$ 时实际上没有方案，应为必然存在骰子抛到的结果大于 $k$，所以枚举 $k$ 应从  $max_{i=1}^{i=n} A_{i,1}$（$A_i$ 已排好序）开始枚举。

然后就可以愉快地通过啦。

[AC代码](https://atcoder.jp/contests/abc411/submissions/66995586)

---

### 题解 7：题解：AT_abc411_e [ABC411E] E [max]

- 作者：AKCoder（UID 1753377）
- 发布时间：2026-10-25 19:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ccmscylt

很显然根据期望的定义，$E({\text{最大值}})=V\times P(\text{最大值})$，其中 $V$ 表示对应的值。

而又可以得知 $P(\text{最大值})=\dfrac{\text{方案个数}}{\text{总体的方案数}}$，很容易算出来总体的方案数其实就是 $6^n$，因为其实就是一个比作可重排列。

首先考虑很暴力的做法，把每一项的权值相同的放在一起，构成一个二元组 $(V,C)$，其中 $V$ 代表权值，$C$ 代表出现的次数。

就是考虑每一个小于等于他的有多少个之后把他乘起来，这个可以做到 $\mathcal{O}(n)$ 的。

但是其实我们会算重复，比如这个：

```
2
1 1 4 4 4 4
3 3 3 4 4 4
```

我们会把其中的三个 $4$ 算重复，所以我们要减去，所以方案数就是：

$$
4\times6+3\times6-3\times4=30
$$

注意我们把后两项合并得到：

$$
4\times6+3\times(6-4)
$$

可以转化成选了第一个后删除四个 $4$。

推广到任意的情况：

$$
S_i=\prod_{j=1,j\ne i}^n l_j 
$$

$l_j$ 表示剩余的贡献，每次进行一次操作就要将 $l_j$ 减去所对应的个数。

对应的期望为：

$$
V\times C \times S_i
$$

$S_i$ 部分可以用逆元快速求。

时间复杂度：$\mathcal{O}(n\log n)$。

::::success[code && [submission](https://atcoder.jp/contests/abc411/submissions/80386116)]
```cpp
#include <bits/stdc++.h>

using namespace std;
#define ll long long

const int N = 1e5 + 7;
const int P = 998244353;

struct info {
    int val, cnt, id;
    info(int a, int b, int c) : val(a), cnt(b), id(c) {}
};

vector<info> vec;

int n, a[6], len[N];

ll ksm(ll a, ll b = P - 2) {
    ll res = 1;
    for (; b; b >>= 1) {
        if (b & 1) (res *= a) %= P;
        (a *= a) %= P;
    }    
    return res;
}

int main() {
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) {
        len[i] = 6;
        map<int, int> mp;
        for (int j = 0; j < 6; j++) {
            scanf("%d", &a[j]);
            ++mp[a[j]];
        }
        for (auto x : mp) vec.emplace_back(x.first, x.second, i);
    }
    sort(vec.begin(), vec.end(), [&](const info &x, const info &y) {
        return x.val > y.val;
    });
    ll fm = ksm(6, n), fz = 0, all = fm;
    for (auto x : vec) {
        int v = x.val, cnt = x.cnt, id = x.id;
        all = all * ksm(len[id]) % P;
        (fz += (ll)v * cnt % P * all) %= P;
        len[id] -= cnt;
        all = all * len[id] % P;
    }
    printf("%lld\n", fz * ksm(fm) % P);
    return 0;
}
```
::::

---

### 题解 8：题解：AT_abc411_e [ABC411E] E [max]

- 作者：aCssen（UID 534296）
- 发布时间：2025-06-23 15:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hkk3c3j4

### Solution

只需枚举 $\max$ 计算其概率乘起来求和即可，当然要离散化一下。把概率拆成 $\le $ 的概率也就是 $P(\max \le x)-P(\max \le x-1)$。暴力的求法就是 $\prod_{i=1}^n \frac{cnt_i}{6}$，其中 $cnt_i$ 就是第 $i$ 个骰子中 $\le x$ 的面的数量。

考虑快速维护，按 $\max$ 从小到大枚举，每次会将数值恰好是当前 $\max$ 的面变为合法，更新这些面对应的骰子对应的 $cnt$，也就是除掉 $i$ 的原有概率，更新桶，再乘上新的概率即可。

要注意的是开始时概率一直是 $0$，直到更新至所有的数至少出现一次后才有正常的概率，接下来可以正常更新。而当 $P$ 从 $0$ 变成非 $0$ 时暴力算一遍即可。

### Code

```cpp
#include<bits/stdc++.h>
#define file(x) freopen(x".in","r",stdin);freopen(x".out","w",stdout);
using namespace std;
typedef long long ll;
namespace FastIO{
	template<typename T=int> T read(){
		T x=0;int f=1;char c=getchar();
		while(!isdigit(c)){if(c=='-') f=~f+1;c=getchar();}
		while(isdigit(c)){x=(x<<3)+(x<<1)+(c^48);c=getchar();}
		return x*f;
	}
	template<typename T> void write(T x){
		if(x<0){putchar('-');x=-x;}
		if(x>9) write(x/10);
		putchar(x%10+'0');
	}
	template<typename T> void Write(T x,char c='\n'){write(x);putchar(c);}
}
using namespace FastIO;
const int MOD=998244353;
const int maxn=6e5+5;
vector<int>pos[maxn];
int raw[maxn],a[maxn][6],cnt[maxn];
ll power(ll a,ll b,ll p=MOD){
	ll ans=1;
	for(;b;b>>=1,a=(a*a)%p)
		if(b&1) ans=(ans*a)%p;
	return ans;
}
void Yorushika(){
	int n=read(),len=0;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=6;j++)
			raw[++len]=a[i][j]=read();
	sort(raw+1,raw+len+1);
	len=unique(raw+1,raw+len+1)-raw-1;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=6;j++)
			pos[lower_bound(raw+1,raw+len+1,a[i][j])-raw].push_back(i);
	int pre=0,ans=0,Cnt=0;
	for(int i=1;i<=len;i++){
		int now=pre;
		if(!now){
			for(int x:pos[i]){
				cnt[x]++;
				if(cnt[x]==1) Cnt++;
			}
			if(Cnt==n){
				now=1;
				for(int j=1;j<=n;j++) now=1ll*now*power(6,MOD-2)*cnt[j]%MOD;
				ans=(ans+1ll*raw[i]*now%MOD)%MOD;pre=now;
			}
			continue;
		}
		for(int x:pos[i]){
			now=1ll*now*power(cnt[x],MOD-2)%MOD*6%MOD;
			cnt[x]++;
			now=1ll*now*power(6,MOD-2)%MOD*cnt[x]%MOD;
		}
		ans=(ans+1ll*raw[i]*((now-pre+MOD)%MOD)%MOD)%MOD;
		pre=now;
	}
	write(ans);
}
int main(){
	int Tc=1;
	while(Tc--) Yorushika();
	return 0;
}
```

---

### 题解 9：题解：AT_abc411_e [ABC411E] E [max]

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-06-22 10:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bgeq8wgt

比较好的期望题。

考虑每个骰子上每个点数是贡献的概率，强制钦定贡献是最大值中骰子标号最大的一个。

点数从小到大的去统计，考虑维护 $i$ 号骰子中比这个点数小的面 $cnt_i$。

标号为 $k$，权值为  $w$ 的贡献为 $\frac{w}{cnt_{k}}\prod_{i=1}^n\frac{cnt_i}{6}$。

可以维护。

[提交记录](https://atcoder.jp/contests/abc411/submissions/66959645)。

---

### 题解 10：ABC 411 E 概率计数

- 作者：Dtw_（UID 938933）
- 发布时间：2025-06-23 13:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sri8aeiq

## 题意
有 $n$ 个骰子，每个骰子有 $6$ 个面，记 $x_i$ 为第 $i$ 个骰子朝上一面的值，求 $\max(x_i)$ 的期望值。
## Solution
求期望值其实就是用所有情况的和除以总情况数。 

事实上，如果记 $i$ 作为答案的概率为 $p_i$ 那么答案是：

$$\sum i \times p_i$$

现在问题的关键是求 $p_i$。

考虑维护 $f_i$ 表示 $\ge i$ 的值作为答案

那么 $p_i = f_{i} - f_{i + 1}$。

接下来考虑求 $f_{i}$。

我们可以枚举所有的 $i$。然后对于每个骰子维护一个值表示这个骰子掷出来的点数 $\ge i$ 的概率。然后我们将所有的概率乘起来就是 $f_i$。

但是这样做会超时。考虑离线。

我们可以把所有的 $a_{i,j}$ 离散化，然后按照 $a_{i,j}$ 排序从小到大依次加入。

具体的我们开一颗线段树，每个线段树的叶子节点就维护的是概率。然后我们对于每个点分别维护三种值：$(i,x,t)$ 表示这个点的点数、这个点数的个数以及这是哪个骰子。

然后我们对所有的骰子都维护一个 $cnt_j$ 表示 $< i$ 的面数，那么概率就是 $\frac{cnt_j}{6}$。

那么 $f_i = 1 - (\prod_{j=1}^{n} \frac{cnt_j}{6})$。

因为这里的 $cnt$ 维护的是 $< i$ 的数量。

最后统计答案即可。

## Code
```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);

const int N = 1e6 + 10, P = 998244353;

int n, m, a[N][8], q[N];
int tr[N << 2];
int f[N], cnt[N];
vector<pair<int, int>> vec[N];

#define lson (rt << 1)
#define rson (rt << 1 | 1)
#define mid (l + r) / 2

void push_up(int rt) { tr[rt] = tr[lson] * tr[rson] % P; }

void update(int rt, int l, int r, int p, int v)
{
    if (l == r) return tr[rt] = v, void();
    if (p <= mid) update(lson, l, mid, p, v);
    else update(rson, mid + 1, r, p, v);
    push_up(rt);
}

int fpm(int a, int n)
{
    int res = 1;
    while (n) {
        if (n & 1) res = res * a % P;
        a = a * a % P;
        n /= 2;
    }
    return res;
}

signed main()
{
    fst
    cin >> n;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= 6; j++) {
            cin >> a[i][j];
            q[++m] = a[i][j];
        }
    }
    sort (q + 1, q + m + 1);
    m = unique(q + 1, q + m + 1) - q - 1;
    for (int i = 1; i <= n; i++) {
        map<int, int> mp;
        for (int j = 1; j <= 6; j++) mp[a[i][j]]++;
        for (auto u : mp) {
            int v = u.first, t = u.second;
            int p = lower_bound(q + 1, q + m + 1, v) - q;
            vec[p].push_back({i, t});
        }
    }
    const int inv = fpm(6, P - 2);
    for (int i = 1; i <= m; i++) {
        f[i] = ((1 - tr[1]) % P + P) % P;
        for (auto v : vec[i]) {
            int x = v.first, t = v.second;
            cnt[x] += t;
            update(1, 1, n, x, cnt[x] * inv % P);
        }
    }
    int ans = 0;
    for (int i = 1; i <= m; i++) {
        int res;
        if (i <= m - 1) res = ((f[i] - f[i + 1]) % P + P) % P;
        else res = f[i];
        ans = (ans + q[i] % P * res) % P;
    }
    ans = (ans % P + P) % P;
    cout << ans;
    return 0;
}
```

---

### 题解 11：题解：AT_abc411_e [ABC411E] E [max]

- 作者：anke2017（UID 1076971）
- 发布时间：2025-06-22 16:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q2dv5q7t

最大值不多，考虑从大到小枚举最大值，再乘上出现当前情况的概率，最后求和。

对于当前枚举到的最大值，概率是下述两个概率求乘积：

1. 这个骰子摇到这个点的概率。显然是 $\frac{1}{6}$。

2. 其他所有骰子摇到的点数都不比这个大的概率。显然，假设现在第 $i$ 个骰子有 $d_i$ 个点数比当前点数大，那么在这个骰子上，概率就是 $\frac{6-d_i}{6}$。这部分答案就是上述答案乘起来。

实现的时候，可以通过对第二部分的答案进行实时维护，实现 $O(n(\log_2{mod}+\log_2{n}))$ 的复杂度。

代码：
```cpp
#include<bits/stdc++.h>

using namespace std;
int a[114514][7];
int cnt[114514];
constexpr int mod=998244353;
inline long long qpow(int base,int p)
{
  long long ans=1;
  while(p)
  {
    if(p&1)ans=ans*base%mod;
    base=1ll*base*base%mod;
    p>>=1;
  }
  return ans;
}
struct node
{
	int x;
};
inline bool operator <(node x,node y)
{
    return a[x.x][cnt[x.x]]<a[y.x][cnt[y.x]];
}
int main()
{
  int n;cin>>n;
  for(int i=1;i<=n;i++)
    for(int j=1;j<=6;j++)
      cin>>a[i][j];
  for(int i=1;i<=n;i++)
    sort(a[i]+1,a[i]+7);
  for(int i=1;i<=n;i++)
    cnt[i]=6;//当前有 6-cnt[i] 个比当前值大
  long long ans=0;
  long long now=1;//当前概率
  priority_queue<node> q;
  for(int i=1;i<=n;i++)q.push({i});//便于求当前最大值是哪个
  while(q.size())
  {
    int t=q.top().x;q.pop();//要先弹出！否则在队中优先级变化是 UB！
    ans=(ans+a[t][cnt[t]]*now%mod*qpow(cnt[t],mod-2)*6%mod*qpow(6,mod-2))%mod;//更新答案
    now=now*(cnt[t]-1)*qpow(cnt[t],mod-2)%mod;
    cnt[t]--;//多了一个
    if(now==0)break;//其他值不可能作为答案了
    q.push((node){t});
  }
  cout<<ans;
  return 0;
}
```

---

