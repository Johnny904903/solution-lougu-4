# AT_abc457_f [ABC457F] Second Gap

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc457_f

## 题目描述

给定一个整数 $N$ 和一个长度为 $N-1$ 的整数序列 $D = (D_1, D_2, \ldots, D_{N-1})$。

请你计算满足以下条件的排列 $P = (P_1, P_2, \ldots, P_N)$ 的个数，并对 $998244353$ 取模。

- 对于每个 $1 \le i \le N-1$，设 $(P_i, P_{i+1}, \ldots, P_N)$ 中数值最大的元素为 $P_a$，次大的元素为 $P_b$，则 $|a-b|=D_i$。

## 输入格式

输入从标准输入读入，格式如下：

> $ N $  $ D_1 $  $ D_2 $  $\ldots$  $ D_{N-1} $

## 输出格式

输出一个整数，表示满足条件的排列个数，对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
3
1 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5
1 2 2 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
15
4 4 4 4 4 4 3 2 2 2 2 2 1 1
```

### 样例输出 #3

```text
70270200
```

## 提示

## 样例解释 1

例如，$(2, 3, 1)$ 满足题意，具体如下：

- 设 $(P_1, P_2, P_3) = (2, 3, 1)$。最大值是 $P_2$，次大值是 $P_1$，有 $|2 - 1| = 1 = D_1$。
- $(P_2, P_3) = (3, 1)$，最大值是 $P_2$，次大值是 $P_3$，有 $|2 - 3| = 1 = D_2$。

共有 $4$ 个满足条件的排列: $(1,2,3),(1,3,2),(2,3,1),(3,2,1)$。故输出 $4$。

## 数据范围

- $2 \le N \le 2 \times 10^5$
- $1 \le D_i \le N-i$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ABC457F

- 作者：Register_int（UID 406941）
- 发布时间：2026-05-09 21:35
- 点赞：22
- 原文链接：https://www.luogu.com.cn/article/x3mq5lhw

有意思的。

发现我们比较关心最大值和次大值（废话）。不妨设 $dp_{i,j}$ 表示 $p_{i\sim n}$ 中，值域为 $n-i+1$，最大值在 $j$ 的方案数。有转移：

- 若 $d_i=d_{i+1}$
  - 我可以选择插入一个不为最大或次大值的数，所有 $dp$ 值以 $n-i-1$ 的系数转移到自己。
  - 如果之前的最大值在 $i+d_i$，那么我可以选择：
    - 顶掉最大值，转移到 $dp_{i,i}$。
    - 顶掉次大值，转移到 $dp_{i,i+d_i}$。
- 否则，最大值位置只能是 $i$ 或 $i+d_i$。此时由 $i+d_i$ 转移到 $dp_{i,i}$ 与 $dp_{i,i+d_i}$，其余位置全部归零。

发现操作等价于：

- 单点修改。
- 全局清空。
- 全局乘。

打个全局乘法 tag 维护即可，预处理逆元，清空时记录所有有值位置，时间复杂度 $\mathcal{O}(n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e5 + 10;
const int mod = 998244353;

int n, w = 1, iw = 1, d[MAXN], inv[MAXN], dp[MAXN]; vector<int> used;

int main() {
    scanf("%d", &n), dp[n] = 1, inv[1] = 1, used.reserve(n << 1);
    for (int i = 2; i <= n; i++) inv[i] = (ll)(mod - mod / i) * inv[mod % i] % mod;
    for (int i = 1; i < n; i++) scanf("%d", &d[i]);
    for (int i = n - 1; i; i--) {
    	int j = i + d[i], x = (ll)dp[j] * w % mod;
    	if (d[i] == d[i + 1]) {
    		w = (ll)w * (n - i - 1) % mod, iw = (ll)iw * inv[n - i - 1] % mod;
    		int y = (ll)x * iw % mod;
    		dp[i] += y, dp[i] < mod || (dp[i] -= mod);
    		dp[j] += y, dp[j] < mod || (dp[j] -= mod);
		} else {
			for (int k : used) dp[k] = 0; used.clear(); 
			w = iw = 1, dp[i] = dp[j] = x;
		}
		used.emplace_back(i), used.emplace_back(j);
	}
	int ans = 0;
	for (int i = 1; i <= n; i++) ans += dp[i], ans < mod || (ans -= mod);
	printf("%lld", (ll)ans * w % mod);
}
```

---

### 题解 2：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：yixinc（UID 1650079）
- 发布时间：2026-05-10 06:55
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/kosv8arb

线段树题。

首先，从暴力出发，思考 $O(n^2)$ 的做法。

令 $dp_{i, j}$ 表示考虑后 $n - i + 1$ 个数，最大值的位置是 $j$ 时的方案数。

可以得到初始状态 $dp_{n, n} = dp_{n, n - 1} = 1$。

考虑如何转移。

设当前考虑到位置 $i$。

若有一个位置 $j > i$ 满足 $j - i = d_i$ 且 $j$ 是之前的最大值。

则有两种情况都要加上：

- 当前的最大值为 $i$，则 $dp_{i, i} \gets dp_{i, i} + dp_{i + 1, j} + 1$。

- 当前最大值为 $j$，则 $dp_{i, j} \gets dp_{i, j} + dp_{i + 1, i} + 1$。

还有一种情况就是 $d_i = d_{i + 1}$ 时也可以转移。

此时 $dp_{i, j} = dp_{i + 1, j} \times (n - i - 1)$ 因为 $i$ 这个位置不能填最大值和次大值，所以是乘上 $n - i - 1$。

代码如下：

```cpp
dp[n - 1][n] = dp[n - 1][n - 1] = 1;
for (int i = n - 2; i; i--) for (int j = i + 1; j <= n; j++) {
    if (d[i] == d[i + 1]) dp[i][j] = dp[i + 1][j] * (n - i - 1);
    if (j - i == d[i]) dp[i][i] += dp[i + 1][j], dp[i][j] += dp[i + 1][j];
}
```

但是此时是 $O(n^2)$ 的，考虑优化。

发现根本不用关心第一维，因为 $dp_{i, j}$ 永远是从 $dp_{i + 1, j}$ 转移过来。

于是，我们只需维护一颗单点加，区间乘的线段树，就好了。

注意开 `long long`。

将 dp 版的也放代码里了，可以对照。

```cpp
#include <bits/stdc++.h>

using ll = long long;
using ull = unsigned long long;
using i128 = __int128;
using db = double;
#define all(x) (x).begin(), (x).end()
#define pb push_back
#define pf push_front
#define mp make_pair
#define s second
#define f first
const int inf = 1e9;
const ll INF = 1LL << 60LL;
const int mod = 998244353;

const int N = 4e5 + 10;
int n, d[N];
ll ans, add[N << 2], mul[N << 2];
bool cln[N << 2];

void pushdown(int k, int l, int r) {
    if (cln[k]) {
        add[k << 1] = add[k << 1 | 1] = 0;
        mul[k << 1] = mul[k << 1 | 1] = 1;
        cln[k << 1] = cln[k << 1 | 1] = true;
        cln[k] = false;
    }
    if (mul[k] != 1) {
        add[k << 1] = 1ll * add[k << 1] * mul[k] % mod;
        add[k << 1 | 1] = 1ll * add[k << 1 | 1] * mul[k] % mod;
        mul[k << 1] = 1ll * mul[k << 1] * mul[k] % mod;
        mul[k << 1 | 1] = 1ll * mul[k << 1 | 1] * mul[k] % mod;
        mul[k] = 1;
    }
}

void build(int k, int l, int r) {
    add[k] = 0, mul[k] = 1, cln[k] = false;
    if (l == r) return;
    int mid = l + r >> 1;
    build(k << 1, l, mid), build(k << 1 | 1, mid + 1, r);
}

void addv(int k, int l, int r, int pos, ll val) {
    pushdown(k, l, r);
    if (l == r) {
        add[k] = (add[k] + val) % mod;
        return;
    }
    int mid = l + r >> 1;
    if (pos <= mid) addv(k << 1, l, mid, pos, val);
    else addv(k << 1 | 1, mid + 1, r, pos, val);
}

ll query(int k, int l, int r, int pos) {
    pushdown(k, l, r);
    if (l == r) return add[k] % mod;
    int mid = l + r >> 1;
    if (pos <= mid) return query(k << 1, l, mid, pos);
    else return query(k << 1 | 1, mid + 1, r, pos);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr), std::cout.tie(nullptr);
    std::cin >> n;
    for (int i = 1; i < n; i++) std::cin >> d[i];
    /*
    dp[n - 1][n] = dp[n - 1][n - 1] = 1;
    for (int i = n - 2; i; i--) for (int j = i + 1; j <= n; j++) {
        if (d[i] == d[i + 1]) dp[i][j] = dp[i + 1][j] * (n - i - 1);
        if (j - i == d[i]) dp[i][i] += dp[i + 1][j], dp[i][j] += dp[i + 1][j];
    }
    */
    build(1, 1, n);
    addv(1, 1, n, n, 1), addv(1, 1, n, n - 1, 1);
    for (int i = n - 2; i; i--) {
        int j = i + d[i], cnt = query(1, 1, n, j);
        if (d[i] == d[i + 1]) mul[1] *= n - i - 1, mul[1] %= mod;
        else mul[1] = 1, add[1] = 0, cln[1] = true;
        addv(1, 1, n, i, cnt), addv(1, 1, n, j, cnt);
    }
    for (int i = 1; i <= n; i++) ans = (ans + query(1, 1, n, i)) % mod;
    std::cout << ans << '\n';
}
```

---

### 题解 3：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：RainFestival（UID 36957）
- 发布时间：2026-05-11 22:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/sxraynp3

**Update on 2026/05/12:** 代码贴错了，现在已经修正。

题意：对于一个长度为 $n$ 的排列，对于每一个长度 $>1$ 的后缀都要求最大值与次大值的位置的差 $=d_i$。问满足要求的排列数。对大素数 $998244353$ 取余数。

我们先把序列反转一下，那么问题就变成前缀了，看起来舒服一点（笑）。

我们考虑 $\rm {dp}$，考虑要记录哪些状态。我们从左往右考虑前缀，假设现在考虑到前缀 $1,\cdots,k$。我们发现不需要记录每个值是什么，只需要记录前面 $k$ 个值的大小关系，然后枚举第 $k+1$ 个数在前面 $k$ 个数中比几个大即可，这是做排列相关问题的一种常用方法。我们还可以观察到最大值和次大值一定都是不减的，所以我们只需要记录最大值位置，次大值位置就可以了，在转移的时候讨论三种情况：比最大值大，位于最大值和次大值中间，比次大值小。现在我们可以写出一个 $\mathcal O(n^3)$ 的 $\rm {dp}$。

考虑进行优化。首先考虑缩减状态空间。我们发现次大值的位置不重要。因为在前两种情况中，次大值会被抛弃；在最后一种情况中，不会更新结果。因此我们永远不会利用到次大值的位置信息。这压根就得到了一个 $\mathcal O(n^2)$ 的做法。这样状态数看起来不能再优化了。

然后我们考虑一下转移。记 $f_{i,j}$ 为当前考虑 $1,\cdots,i$ 前缀，最大值位置在 $j$ 的方案数。显然边界情况是 $f_{2,1}=f_{2,2}=1$。我们先对三种情况写出转移的式子（假设下标都合法）：

+ $f_{i+1,i+1}\leftarrow f_{i+1,i+1}+f_{i+1-d_{i+1}}$。

+ $f_{i+1,i+1-d_{i+1}}\leftarrow f_{i+1,i+1-d_{i+1}}+f_{i+1-d_{i+1}}$。

+ 如果 $d_i=d_{i+1}$，那么有 $\forall k\in \{1,\cdots,i\},f_{i+1,k}\leftarrow f_{i+1,k}+f_{i,k}\times (i-1)$。

然后我们考虑 $f_{i,\cdot}$ 与 $f_{i+1,\cdot}$。可以发现，大部分下标的值都是统一地 $\times (i-1)$ 或者不继承 $f_{i,\cdot}$ 的值。因此我们可以考虑记 $g_{i,x}=\frac{f_{i,x}}{(i-2)!}$。这样转移就变成如下：

+ $\forall k\in \{1,\cdots,i\},g_{i+1,k}\leftarrow g_{i,k}[d_i=d_{i+1}]$。

+ $g_{i+1,i+1}\leftarrow g_{i+1,i+1}+\frac{g_{i+1-d_{i+1}}}{i-1}$。

+ $g_{i+1,i+1-d_{i+1}}\leftarrow g_{i+1,i+1-d_{i+1}}+\frac{g_{i+1-d_{i+1}}}{i-1}$。

这个转移是好实现的。需要的转移数是 $\mathcal O(n)$ 的，以下证明之：

::::info[时间复杂度证明]
我们考虑 $p_i$ 为 $\sum\limits_{x=1}^{i}[g_{i,x}\neq g_{i+1,x}]$。那么我们需要的转移数不超过 $\sum\limits_{i=2}^{n-1}p_i$
::::

由于笔者使用 $\rm map$ 实现，时间复杂度 $\mathcal O(n\log n)$，空间复杂度 $\mathcal O(n)$。当然从上面的分析可知，可以通过精细的实现将时间复杂度优化到 $\mathcal O(n)$。

以下给出笔者的 $\rm cpp$ 代码实现。

::::info[代码]

```cpp
#include<cstdio>
#include<algorithm>
#include<map>
const int mod=998244353;
int n,f[200005];
long long inv[200005],fac[200005],s=0;
std::map<int,long long> dp;
long long fp(long long x,int y){return !y?1:(y&1?x:1)*fp(x*x%mod,y/2)%mod;}
int main()
{
	scanf("%d",&n);
	for (int i=2;i<=n;i++) scanf("%d",&f[i]);
	std::reverse(f+2,f+n+1);
	if (f[2]!=1) return puts("0"),0;
	for (int i=1;i<=n;i++) inv[i]=fp(i,mod-2);
	fac[0]=1;for (int i=1;i<=n-2;i++) fac[i]=fac[i-1]*i%mod;
	dp[1]=dp[2]=1;
	for (int i=2;i<n;i++)
	{
		long long val=0;
		if (f[i+1]<(i+1)) val=dp[(i+1)-f[i+1]]*inv[i-1]%mod;
		if (f[i+1]!=f[i]) dp.clear();
		dp[(i+1)-f[i+1]]=(dp[(i+1)-f[i+1]]+val)%mod;
		dp[i+1]=(dp[i+1]+val)%mod;
	}
	for (int i=1;i<=n;i++) s=(s+dp[i])%mod;
	s=s*fac[n-2]%mod;
	printf("%lld\n",s);
	return 0;
}

```
::::

---

### 题解 4：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-05-11 22:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pbl9qgi2

考虑从后往前枚举，当前考虑到 $i$，设后缀 $P_i,\dots,P_n$ 的最大值为 $a_i$，次大值为 $b_i$。

- 当 $D_i = D_{i+1}$ 时，$a_i = a_{i+1},b_i = b_{i+1}$。

- 当 $D_i \ne D_{i+1}$ 时，此时最大值次大值会发生改变，会出现：

  - $i$ 为最大，则 $a_i = i,b_i = a_{i+1}$，须使得 $a_{i+1} = i + D_i$。
  - $i$ 为次大，则 $a_i = a_{i+1},b_i = i$，须使得 $a_{i+1} = i+D_i$。

不难注意到，只要 $D_i \ne D_{i+1}$ 那么必定会得出之前的最大值位置，即 $i+D_i$。

又因为 $b_i = a_i \pm D_i $，考虑分为两种清空：

- $b_i = a_i + D_i$ 最大在次大左边。

- $b_i = a_i - D_i$ 最大在次大右边。

所以我们可以开两个数组存储最大值右边或者左边时的方案数。

然后从 $n-2 \to 1$ 遍历，当 $D_i \ne D_{i+1}$ 时：对应上述两种情况转移即可，分别是左和右。

当 $D_i = D_{i+1}$ 时，延续之前的状态并且乘上贡献。

细节有一点多，https://atcoder.jp/contests/abc457/submissions/75667067。

---

### 题解 5：题解：AT_abc457_f [ABC457F] Second Gap / ARIS0_0 - 37

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-05-11 16:41
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/g2ybkvqv

## 前言

我他妈为什么没有 AK 这场简单的比赛。

## 思路

我们天真的考虑直接把最大值和最小值直接塞到 dp 状态里面，然后我们的 dp 雏形是这样的：$dp_{i, fir, sec}$ 表示考虑 $1 \sim i$，最大值在下标 $fir$ 处，次大在 $sec$ 处，满足 $1 \sim i$ 的所有条件的数量。

不过这确实很天真，毕竟你的最大和次大是从后面来的，你这个 $1 \sim i$ 纯搞笑啊，所以变成 $i \sim n$，然后就，套路的，考虑 $i$ 插入 $i + 1 \sim n$。

不难发现，$f_{i + 1, a, b}$ 可以转移到 $f_{i, a, i}$，$f_{i, i, a}$，$f_{i, a, b}$。

先不谈怎么转移，你发现这个状态数量有点多，考虑通过这个转移方式去减少一些状态。发现，出现第三种情况当且仅当 $D_i = D_{i + 1}$。

于是，你发现，$b$ 这个玩意被扔了。

这样子初始化就是直接 $f_{n - 1, n - 1} = f_{n - 1, n} = 1$，那就转移呗：

第一步，如果 $D_i = D_{i + 1}$，$f_{i, j} = f_{i + 1, j} \times (n - i - 1)$，其中 $n - i - 1$ 的含义是，你要把 $i$ 插入 $n - i$ 个数字，并且不能插入到最大和第二大之前，一共有 $n - i - 1$ 种方案。、

否则如果 $D_i \neq D_{i + 1}$，直接全部赋值为 $0$ 即可。

第二部，将 $f_{i, i} \leftarrow f_{i, i} + f_{i + 1, i + D_i}$，$f_{i, i + D_i} \leftarrow f_{i, i + D_i} + f_{i +1, i + D_i}$。

这一步是显然的，就是如果你替换了最大值或是次大值，那么最大值是原本的最大值位置或是你本身，不难发现，如果要用你替换最大和次大之一，原本的最大值一定在 $i + D_i$ 位置，所以转移正确。

最后的答案就是所有的 $dp_{1, i}$ 之和。

然后，你考虑上面这个“单点加，区间乘，区间或单点查询和”，好像就是一个线段树板子。

然后注意取模你就做完了。

## code

语言可能比较混乱，所以代码罕见的加了注释！

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 2e5 + 5, M = 1e6 + 5;
const int inf = 1e18, mod = 998244353; // 注意模数

namespace ARIS0_0{
	int n, d[N];

	struct segment{
		int tr[N << 2], mul[N << 2]; // 四倍空间，以及乘法 lazy tag
		void addmul(int now, int x){
			tr[now] = 1ll * tr[now] * x % mod, mul[now] = 1ll * mul[now] * x % mod;
			// 下放 lazy tag，记得取模
		}
		void pushup(int now){
			tr[now] = (tr[now << 1] + tr[now << 1 | 1]) % mod;
			// 维护区间和
		}
		void pushdown(int now){
			if (mul[now] == 1) return ;
			addmul(now << 1, mul[now]);
			addmul(now << 1 | 1, mul[now]);
			mul[now] = 1;
		}
		void modify_add(int now, int l, int r, int pos, int x){ // 单点加
			if (l == r){
				tr[now] = (tr[now] + x) % mod; // 取模
				return ;
			}
			pushdown(now); // 下放 lazy tag
			int mid = (l + r) >> 1;
			if (pos <= mid) modify_add(now << 1, l, mid, pos, x); // to left
			else modify_add(now << 1 | 1, mid + 1, r, pos, x); // to right
			pushup(now); // 下方 lazy tag
		}
		int query(int now, int l, int r, int pos){ // 基础的线段树查询
			if (l == r) return tr[now];
			pushdown(now);
			int mid = (l + r) >> 1;
			if (pos <= mid) return query(now << 1, l, mid, pos); // to left
			return query(now << 1 | 1, mid + 1, r, pos); // to right
		}
	} seg;
	
	void init(){
	}
	void solve(){
		cin >> n;
		for (int i = 1; i < n; i ++ ) cin >> d[i]; // 读入
		
		for (int i = 1; i <= n + n + n + n; i ++ ) seg.mul[i] = 1, seg.tr[i] = 0; // 记得初始化
		
		seg.modify_add(1, 1, n, n, 1), seg.modify_add(1, 1, n, n - 1, 1); // dp[n - 1][n] = dp[n - 1][n - 1] = 1 对应的线段树操作。
		for (int i = n - 2; i >= 1; i -- ){
			// d[i] = d[i + 1] -> dp[i][any] = dp[i + 1][any] * (n - i - 1)
			// dp[i][i], dp[i][i + d[i]] add dp[i + 1][i + d[i]]
			int tmp = seg.query(1, 1, n, i + d[i]); // 注意要在下面的操作之前查询
			if (d[i] == d[i + 1]) seg.addmul(1, n - i - 1); // d[i] = d[i + 1] 的特殊情况
			else seg.addmul(1, 0); // 技巧：清空就是乘 0
			seg.modify_add(1, 1, n, i, tmp), seg.modify_add(1, 1, n, i + d[i], tmp); // i覆盖了最大值或者次大值
		}
		cout << seg.tr[1] << "\n"; // 技巧：全部和，直接拿 1
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::single();
}
// 你听啊冬至的白雪，你听它掩饰着哽咽，在没有你的世界，再没有你的冬眠
// ARIS0_0 - 37
```
:::

---

### 题解 6：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：banglee（UID 681292）
- 发布时间：2026-05-11 13:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9ek7yijv

## 思路

注意到 $D_i$ 的限制很严，考虑对后缀最值的位置 dp。

设 $dp_i$ 为后缀中两个最值里，较左的那个恰好在位置 $i$ 的方案数，另一个最值就固定在 $y=i+D_i$。

讨论转移。$P_i$ 被移出后，$y$ 升为最大值，新的次大值在 $z=y \pm D_{i+1}$，令 $nxt=\min(y,z)$。从 $i+1$ 到 $nxt$ 这段区间，两个最值位置不变，所以这段 $D$ 值必须全相等，预处理 $r_k$ 表示从 $k$ 开始 $D$ 连续相等的最右端点，这样 $O(1)$ 就能判断合法性。

合法时，剩余 $N-i-1$ 个值里要选 $nxt-i-1$ 个排在中间，系数就是排列数 $\frac{(N-i-1)!}{(N-nxt)!}$。维护前缀积 $pre$ 及其逆元即可 $O(1)$ 算出。

初始化时，枚举第一对最值中较左的位置 $i$（其中 $r_1 \ge i$，不然答案不合法），贡献 $2 \cdot pre_{i-1}$（两个最值谁大谁小各一种）。

答案为 $dp_{n-1}$，总时间复杂度 $O(N)$。

## Code
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int qpow(int a,int b) {
	int res=1;
	while (b) {
		if (b&1) res=res*a%mod;
		a=a*a%mod,b>>=1;
	}
	return res;
}
int n,a[200005],r[200005],pre[200005],inv[200005],dp[200005];
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n;
	for (int i=1;i<n;i++)
		cin>>a[i];
		
	//r[i] 预处理从 i 开始连续相等的 D 数组的最右端点
	for (int i=n-1;i>=1;i--) {
		if (i==n-1 || a[i]!=a[i+1]) r[i]=i;
		else r[i]=r[i+1];
	}
	
	//pre[i] 计算排列数的分子部分前缀积
	pre[0]=inv[0]=1;
	for (int i=1;i<n;i++)
		pre[i]=pre[i-1]*(n-i-1)%mod,inv[i]=qpow(pre[i],mod-2);
		
	//枚举第一对最值出现的较左位置
	for (int i=1;i<=n-a[1];i++)
		if (r[1]>=i) dp[i]=2*pre[i-1]%mod;
		
	// 状态转移
	for (int i=1;i<=n-2;i++) {
		if (dp[i]==0) continue;
		int y=i+a[i];
		int op[2]={y+a[i+1],y-a[i+1]};
		for (int z:op)
			if (z>=i+1 && z<=n && z!=y) {
				int nxt=min(y,z);
				if (r[i+1]>=nxt) {
					int w=pre[nxt-1]*inv[i]%mod;
					dp[nxt]=(dp[nxt]+dp[i]*w)%mod;
				}
			}
	}
	cout<<dp[n-1];
	return 0;
}
```

---

### 题解 7：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：Shellchen（UID 935896）
- 发布时间：2026-05-10 19:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/szn9ba3u

计数好题！

先考虑 $O(n^2)$ 的 DP。设 $dp_{i,j}$ 表示考虑以 $i$ 为开头的后缀，最大值在 $j$ 的方案数：那么我们有：
$$
dp_{i,i}=dp_{i,i+d_i}=dp_{i+1,i+d_i}
$$
两个状态分别表示 $i$ 为最大值与次大值。此外，若 $d_i=d_{i+1}$：
$$
dp_{i,j}=dp_{i+1,j} \times (n-i-1)
$$
表示 $i$ 小于次大值，可以是第三至第 $n-i+1$ 大，总共 $n-i-1$ 种。

考虑优化。发现如果 $d_i=d_{i+1}$，则第二条方程相当于一次全局乘法，否则为全局清空。

那么我们全局乘法时打一个 tag，同时转移第一条的时候记录哪些位置不是 $0$，清空时只清这些位置就行了。由于第一条方程最多增加一个不是 $0$ 的位置，所以复杂度是 $O(n)$ 的。
:::success[code]
注意：由于我没有实现得太精细，需要 $O(\log n)$ 的求逆元，所以我的代码是 $O(n \log n)$ 的。
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=3e5+10,mod=998244353;
int qpow(int a,int b)
{
	int s=1;
	while(b)
	{
		if(b&1) s=s*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return s;
}
int d[N];
int dp[N]; 
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	for(int i=1;i<n;i++) cin>>d[i];
	dp[n]=1;
	int ss=1,is=1;
	vector<int>vec;
	vec.push_back(n); 
	for(int i=n-1;i>=1;i--)
	{
		int p=i+d[i];
		int tx=dp[p];
		if(i!=n-1&&d[i]==d[i+1])
		{
			ss=ss*(n-i-1)%mod;
			is=is*qpow(n-i-1,mod-2)%mod;
			tx=tx*qpow(n-i-1,mod-2)%mod; 
		}
		else
		{
			for(auto v:vec) dp[v]=0;
			vec.clear();
		}
		dp[i]=(dp[i]+tx)%mod;
		dp[p]=(dp[p]+tx)%mod;
		vec.push_back(i);
		vec.push_back(p);
	}
	int ans=0;
	for(int i=1;i<=n;i++) ans=(ans+dp[i])%mod; 
	cout<<ans*ss%mod;
	return 0; 
}
```
:::

---

### 题解 8：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：int4399（UID 977901）
- 发布时间：2026-05-10 14:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/723e9812

题意：求有多少排列满足：$p_{i\sim n}$ 的最大值与次大值距离为 $d_i$。

我们考虑倒序插入，那么每次插入会：

- 最大值改变，原来的最大值变为次大值，由于 $d_i$ 的限制，此时原先最大值位置固定。
- 次大值改变，那么原来的最大值位置也固定。
- 什么都不变，要求 $d_i=d_{i+1}$。

考虑 dp，设 $f_{i,j,o}$ 表示考虑完 $i\sim n$，最大值在 $j$，次大值在 $j+o\times d_i(o\in \{-1,1\})$ 的方案。我们先把 $i$ 压掉，转移有：

- $d_i=d_{i+1}$：不改变的情况每个位置有一个自转移，乘上 $n-i-1$。其它两种转移易知。
- $d_i\ne d_{i+1}$：强制填最大值或次大值，其它位置求的值没用，清零一下。我用了一个很唐的方法清零，就是开一个时间戳，不是当前时间戳就是 $0$。

答案显然是 $\sum f$，总复杂度是 $O(n)$。

```
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5,P=998244353;
int n,d[N],inv[N],t[2][N],f[2][N],ct=1,ans,m=1,im=1;
int main(){
	cin>>n;
	for(int i=1;i<n;i++) cin>>d[i];
	for(int i=1;i<=n;i++) inv[i]=i==1?1:1ll*(P-P/i)*inv[P%i]%P;
	t[1][n]=1,f[1][n]=1,t[0][n-1]=1,f[0][n-1]=1;
	for(int l=n-2;l;l--){
        int total=0;
		total=((t[0][l+d[l]]==ct?f[0][l+d[l]]:0)+(t[1][l+d[l]]==ct?f[1][l+d[l]]:0))%P;
		total=1ll*total*m%P;
		if(d[l]==d[l+1]){
			m=1ll*m*(n-l-1)%P,im=1ll*im*inv[n-l-1]%P;
            if(total){
                int av=1ll*total*im%P;
    			t[1][l]=ct,f[1][l]=(f[1][l]+av)%P,t[0][l+d[l]]=ct,f[0][l+d[l]]=(f[0][l+d[l]]+av)%P; 
            }
		}else{
			ct++,m=im=1;
			if(total) t[1][l]=ct,f[1][l]=total,t[0][l+d[l]]=ct,f[0][l+d[l]]=total;
		}
	}for(int s=0;s<2;s++)for(int i=1;i<=n;i++)if(t[s][i]==ct) ans=(ans+f[s][i])%P;
	return cout<<1ll*ans*m%P,0;
}
```

---

### 题解 9：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：Wei_Han（UID 658884）
- 发布时间：2026-05-10 17:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7fq45cey

显然不能同时记录最大值和次大值信息，但是注意到距离必须为 $d$ 这个限制很严，考虑分类讨论次大值位置来维护信息，对序列计数的话每次只维护相对大小关系即可，每次插入一个数相当于选择当前集合数之间的空隙插入数字。

设 $f_{i,j}$ 表示第 $i$ 个位置，后面最大值在 $j$,讨论一下转移：

1. $d_i = d_{i+1}$：

    - 最大值和次大值可以不变，即一种转移为 $f_{i,j} \gets (n-i-1)f_{i+1,j}$。
  
    - 改变最大值，$f_{i,i} \gets f_{i+1,i+d_i}$。
  
    - 改变次大值，$f_{i,i+d_i} \gets f_{i+1,i+d_i}$。
  
2. 否则，$i$ 必须为最大值或次大值，上述的后两种转移。

发现我们需要实现全局乘法，单点加法，全局清空，记一下全局的标记就好了，可以线性预处理逆元做到 $O(n)$。

[$\text{Submission}$](https://atcoder.jp/contests/abc457/submissions/75694151)

---

### 题解 10：题解：AT_abc457_f [ABC457F] Second Gap

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-05-10 19:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1buj3u7o

$f_{i,j,0/1}$ 表示考虑 $[i,n]$，最大值在 $j$，次大值在左侧/右侧的方案数。

转移考虑如果什么都不干（$D_{i-1}=D_i$），转移

$$f_{i-1,j,0}\leftarrow f_{i,j,0}\times(n-i)$$

$$f_{i-1,j,1}\leftarrow f_{i,j,1}\times(n-i)$$

如果不满足，什么都不做，实现起来视作乘 $0$。

如果更新次大值或最大值，都要求 $D_{i-1}=j-(i-1)$，更新

$$f_{i-1,j,0}\leftarrow f_{i,j,0}+f_{i,j,1}$$

$$f_{i-1,i-1,1}\leftarrow f_{i,j,0}+f_{i,j,1}$$

全局乘，单点查询，单点修改，注意到有全局乘 $0$ 的操作，需要线段树维护。$O(n\log n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

//一眼线段树优化 dp

#define int long long
#define MAXN 200005
#define mod 998244353

int n,m,q,D[MAXN];

inline int read(){
	int x = 0; char ch = getchar();
	while( ch < '0' || ch > '9' ) ch = getchar();
	while( ch >= '0' && ch <= '9' ) x = x * 10 + ch - 48,ch = getchar();
	return x;
}

inline void chkadd( int &x , int k ){ x += k; if( x >= mod ) x -= mod; }

struct segtree{
	int tag[MAXN << 2],f[MAXN << 2];
	void build( int t , int l , int r ){
		tag[t] = 1,f[t] = 0;
		if( l == r ) return;
		int mid = ( l + r ) >> 1;
		build( t << 1 , l , mid ),build( t << 1 | 1 , mid + 1 , r );
	}
	inline void update( int t , int k ){ f[t] = f[t] * k % mod,tag[t] = tag[t] * k % mod; }
	inline void push_down( int t ){
		if( tag[t] != 1 ){
			update( t << 1 , tag[t] );
			update( t << 1 | 1 , tag[t] );
			tag[t] = 1;
		}
	}
	void modify( int t , int l , int r , int x , int k ){
		if( l == r ){ chkadd( f[t] , k ); return; }
		push_down( t );
		int mid = ( l + r ) >> 1;
		if( x <= mid ) modify( t << 1 , l , mid , x , k );
		else modify( t << 1 | 1 , mid + 1 , r , x , k );
	}
	int query( int t , int l , int r , int x ){
		if( l == r ) return f[t];
		push_down( t );
		int mid = ( l + r ) >> 1;
		if( x <= mid ) return query( t << 1 , l , mid , x );
		else return query( t << 1 | 1 , mid + 1 , r , x );
	}
}T[2];

inline void solve(){
	scanf("%lld",&n);
	for( int i = 1 ; i < n ; i ++ ) scanf("%lld",&D[i]);
	if( D[n - 1] != 1 ){ puts("0"); return; }
	T[0].build( 1 , 1 , n ),T[1].build( 1 , 1 , n );
	T[0].modify( 1 , 1 , n , n , 1 );
	T[1].modify( 1 , 1 , n , n - 1 , 1 );
	for( int i = n - 1 ; i >= 2 ; i -- ){
		int ij = D[i - 1] + ( i - 1 ),d1 = 0;
		if( ij <= n ){
			chkadd( d1 , T[0].query( 1 , 1 , n , ij ) );
			chkadd( d1 , T[1].query( 1 , 1 , n , ij ) );
		}
		int ij2 = i - 1 + D[i - 1],d2 = 0;
		if( ij2 <= n ) d2 = T[0].query( 1 , 1 , n , ij2 );
		int ij3 = i - 1 + D[i - 1],d3 = 0;
		if( ij3 <= n ) d3 = T[1].query( 1 , 1 , n , ij3 );
		if( D[i] == D[i - 1] ){
			T[0].tag[1] = T[0].tag[1] * ( n - i ) % mod;
			T[1].tag[1] = T[1].tag[1] * ( n - i ) % mod;
		}
		else 
			T[0].tag[1] = T[1].tag[1] = 0;
		if( ij <= n )
			T[0].modify( 1 , 1 , n , ij , d1 );
		if( ij2 <= n )
			T[1].modify( 1 , 1 , n , i - 1 , d2 );
		if( ij3 <= n )
			T[1].modify( 1 , 1 , n , i - 1 , d3 );
		int c0 = 0,c1 = 0;
		// cerr << T[0].query( 1 , 1 , n , n ) << "\n";
		// for( int i = 1 ; i <= n ; i ++ ) chkadd( c0 , T[0].query( 1 , 1 , n , i ) );
		// for( int i = 1 ; i <= n ; i ++ ) chkadd( c1 , T[1].query( 1 , 1 , n , i ) );
		// cerr << i << " " << c0 << " " << c1 << "\n";
	}
	int ans = 0;
	for( int i = 1 ; i <= n ; i ++ ) chkadd( ans , T[0].query( 1 , 1 , n , i ) );
	for( int i = 1 ; i <= n ; i ++ ) chkadd( ans , T[1].query( 1 , 1 , n , i ) );
	printf("%lld\n",ans);	
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```
::::

---

