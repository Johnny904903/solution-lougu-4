# AT_arc179_b [ARC179B] Between B and B

- 难度：提高+/省选−（difficulty=4）
- 标签：状态合并
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc179_b

## 题目描述

给定一个由 $1$ 到 $M$ 之间的整数构成的长度为 $M$ 的数列 $(X_1, X_2, \dots, X_M)$。

请计算满足以下条件的长度为 $N$ 的数列 $A = (A_1, A_2, \dots, A_N)$ 的个数，并对 $998244353$ 取模。

- 对于每个 $B=1,2,\dots,M$，在 $A$ 中任意两个不同位置的 $B$ 之间（包括两端），都存在 $X_B$。

更准确地说，对于每个 $B=1,2,\dots,M$，都满足以下条件：

- 对于所有满足 $1 \leq l < r \leq N$ 且 $A_l = A_r = B$ 的整数对 $(l, r)$，都存在一个整数 $m$，使得 $l \leq m \leq r$ 且 $A_m = X_B$。

## 输入格式

输入以如下格式从标准输入读入：

> $M$ $N$ $X_1$ $X_2$ $\cdots$ $X_M$

## 输出格式

输出满足条件的数列 $A$ 的个数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
3 4
2 1 2
```

### 样例输出 #1

```text
14
```

### 样例输入 #2

```text
4 8
1 2 3 4
```

### 样例输出 #2

```text
65536
```

### 样例输入 #3

```text
4 9
2 3 4 1
```

### 样例输出 #3

```text
628
```

## 提示

## 限制

- $1 \leq M \leq 10$
- $1 \leq N \leq 10^4$
- $1 \leq X_i \leq M$
- 输入的所有值均为整数。

## 样例解释 1

满足条件的 $A$ 例如如下：

- $(1,3,2,3)$
- $(2,1,2,1)$
- $(3,2,1,3)$

相反，以下数列不满足条件：

- $(1,3,1,3)$ —— $3$ 之间没有 $X_3=2$
- $(2,2,1,3)$ —— $2$ 之间没有 $X_2=1$

## 样例解释 2

所有由 $1$ 到 $4$ 之间的整数构成的长度为 $8$ 的数列都满足条件。注意当 $X_B = B$ 时，任意两个 $B$ 之间必然包含 $B$。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AT_arc179_b 题解

- 作者：joe_zxq（UID 623577）
- 发布时间：2024-06-14 22:16
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/0hf2sej4

# Part 1 - 简单思路

考虑状压 DP。

$dp[i][j]$ 表示到了第 $i$ 位，$j$ 为状态。状态就是当前可以放哪些数。

$mask_i$ 表示有哪些 $j$ 满足 $X_j=i$。

初始状态显然为：

```cpp
dp[0][(1 << m) - 1] = 1;
```

枚举 $i,j,k$，分别表示到了第 $i$ 位，尝试放 $j$，状态是 $k$。

于是可得 DP 转移，具体详细内容见视频：

```cpp
dp[i + 1][(k ^ (1 << j - 1)) | mask[j]] += dp[i][k];
```

# Part 2 - 视频讲解

具体讲解详见视频：

![](bilibili:BV1Hm421V7sz)

# Part 3 - 参考代码

```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long

ll n, m, mask[12], dp[11451][1024];
const ll mod = 998244353;

int main() {

	scanf("%lld %lld", &m, &n);
	for (ll i = 1; i <= m; i++) {
		ll x; 
		scanf("%lld", &x);
		mask[x] |= 1 << i - 1;
	}
	dp[0][(1 << m) - 1] = 1;
	for (ll i = 0; i < n; i++) {
		for (ll j = 1; j <= m; j++) {
			for (ll k = 0; k < 1 << m; k++) {
				if ((k >> j - 1) & 1) {
					ll& res = dp[i + 1][(k ^ (1 << j - 1)) | mask[j]];
					res += dp[i][k];
					res %= mod;
				}
			}
		} 
	}
	ll ans = 0;
	for (ll i = 0; i < 1 << m; i++) {
		ans += dp[n][i];
		ans %= mod;
	}
	printf("%lld", ans);

	return 0;
}
```

---

### 题解 2：题解：AT_arc179_b [ARC179B] Between B and B

- 作者：ran_qwq（UID 743048）
- 发布时间：2024-06-06 20:28
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rt1qyk1a

upd on 2024/6/7：修改了一个错别字。

$m$ 很小，考虑状压 dp。设 $dp_{i,j}$ 为前 $i$ 位中，接下来可填 $j$ 集合的方案数。

转移枚举当前填的数 $k$。如果 $a_k\ne k$ 则目前还没有 $a_k$，接下来不能填 $k$，将 $k$ 踢掉。同时 $k$ 作为某个 $x$ 的 $a_x$，设 $x$ 的集合为 $s_k$，则接下来可以填 $s_k$ 的数。

初始状态：$dp_{0,all}=1$；答案：$\sum dp_{n,i}$。

```cpp
int n,m,ans,a[M],s[M],dp[N][1<<M];
il void cadd(int &x,int y) {x+=y,x>=Mod&&(x-=Mod);}
void QwQ() {
	m=rd(),n=rd(),dp[0][(1<<m)-1]=1;
	for(int i=1;i<=m;i++) a[i]=rd(),s[a[i]]|=1<<i-1;
	for(int i=0;i<n;i++) for(int j=0;j<1<<m;j++) for(int k=1;k<=m;k++) if(j&(1<<k-1)) cadd(dp[i+1][(j^((a[k]!=k)<<k-1))|s[k]],dp[i][j]);
	for(int i=0;i<1<<m;i++) cadd(ans,dp[n][i]); wr(ans,"\n");
}
```

---

### 题解 3：题解：AT_arc179_b [ARC179B] Between B and B

- 作者：CC__DIAMOND（UID 636977）
- 发布时间：2024-06-03 10:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rer0k0hj

# ARC179B 题解
讲个笑话：局部变量没初始化一发罚时、数组开小了一发罚时、都改对了没关输入重定向又一发。
## 题意
给你一个长度为 $M$ 的数列 $X$（$1\le M\le10$）,求满足条件且长度为 $N$（$1\le N\le10^4$）的数列 $A$ 个数。  
其中条件为：  
1. $A_i\in[1,M]$
2. 对于任意 $l,r$ 使得 $1\le l< r\le N$ 且 $A_l=A_r=B$ 存在 $m\in[l,r]$ 使得 $A_m=X_B$  
通俗地讲就是数列 $A$ 中两个相同的元素 $B$ 中间必有一个值等于 $X_B$。
## 解法
注意到 $M$ 很小，所以考虑状态压缩动态规划。  
我们可以发现，如果某个数 $B$ 已经在 $A$ 中出现一次，那么在我们再放入一个 $X_B$ 之前，我们无法再向数列中放入 $B$（否则便违反了第二条限制）。由此我们可以想到用一个十位二进制数的第 $B$ 位是否为一表示数 $B$ 现在能否放入，以数列的长度为阶段进行动态规划。在转移时，我们可以枚举每一个 $B$，再枚举第 $B$ 位不为 $0$ 的所有状态，计算出转移后的新状态并把这个状态的贡献加入。  
考虑加入 $B$ 后的新状态，我们发现 $B$ 不能放了（在放入下一个 $X_B$ 之前），但是所有 $C$ 使得 $X_C=B$ 都可以放了（两者冲突则取后者），在具体状态的运算中就是把 $B$ 对应的那一位改成 $0$，再把所有 $C$ 对应的位改成 $1$，对应到代码中就是这样（$j$ 相当于 $B$）：`int new_statstat^ (1<<j) | occurrences[j];`
我们设上面那个变换为 $g(stat,B)$
具体的转移方程式为  
$$f_{i,stat}=\sum f_{i-1,k},g(k,B)=stat$$
## 代码实现
这里可以使用滚动数组优化，但是我懒得搞了，反正空间不会超。另外，为了制裁 ctj 的同学，我在代码中加了一点“小惊喜”。
```cpp
#include <bits/stdc++.h>

#include <cstdlib>
#define fst first
#define snd second
#define INFILE(x) freopen(x, "r", stdin)
#define OUTFILE(x) freopen(x, "w", stdout)

using namespace std;
using ll = long long;
using pii = pair<int, int>;
using pil = pair<ll, ll>;

constexpr int int_inf = 0x3f3f3f3f;
constexpr ll ll_inf = 0x3f3f3f3f3f3f3f3f;

namespace Solution {
constexpr int max_m = 10;
constexpr int max_n = 1e4;
constexpr int mod = 998244353;
int occurences[max_m + 1];
ll f[max_n][1 << (max_m + 1)];
void solve() {
    int m, n;
    cin >> m >> n;
    for (int i = 1; i <= m; ++i) {
        int a;
        cin >> a;
        occurences[a] |= 1 << (i - 1);
    }
    f[0][(1 << (m + 1)) - 1] = 1;
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) {
            for (int stat = 1 << (j - 1); stat < 1 << (m + 1); ++stat) {
                if (!(stat >> (j - 1) & 1)) stat += 1 << (j - 1);
                int new_stat = stat ^ (1 << (j - 1));
                new_stat |= occurences[j];
                f[i][new_stat] += f[i - 1][stat];
                f[i][new_stat] %= mod;
            }
        }
    }
    ll ans;
    for (int stat = 0; stat < 1 << (m + 1); ++stat) {
        ans += f[n][stat];
        ans %= mod;
    }
    cout << ans << '\n';
}
}  // namespace Solution

int main() {
  	INFILE("test.in");
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T = 1;
    // cin >> T;
    while (T--) Solution::solve();
    return 0;
}
```

---

### 题解 4：试试 冰冷昂贵入云涉水的轻身术

- 作者：Loop1st（UID 766517）
- 发布时间：2025-09-08 13:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tfrqtdjy

## ARC179B
乍一看明显是状压，但是怎么维护可行性？考虑如果放了一个 $j$, 那么接下来所有满足 $X_i=j$ 的都是可以放的，但是 $j$ 不能放了（除非 $X_j=j$），所以直接状压，$dp_{i,s}$ 表示考虑到前 $i$ 个数，能放的数的状态为 $s$ 的方案数。转移显然。

时间复杂度 $\mathcal{O}(nm2^m)$.
~~~cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int, int> pii;
const int N = 1e4 + 10, M = 10, mod = 998244353;
template<typename T>
void dbg(const T &t) { cout << t << endl; }
template<typename Type, typename... Types>
void dbg(const Type& arg, const Types&... args) {
    #ifdef ONLINE_JUDGE
        return ;
    #endif
    cout << arg << ' ';
    dbg(args...);
}   
void add(int &x, int y) { x += y; if (x >= mod) x -= mod; }
int n, m, mask[N], dp[N][1 << M]; // mask[i]: 满足 x_j = i 的 j 的集合 dp[i][s]: 考虑到前 i 位，能放的数集合为 j 的方案数
int main() {
	// freopen("data.in", "r", stdin);
	// freopen("data.out", "w", stdout);
    ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
	cin >> m >> n;
	for (int i = 0, x; i < m; i++) {
		cin >> x; x--;
		mask[x] |= (1 << i);
	}
	dp[0][(1 << m) - 1] = 1;
	for (int i = 0; i < n; i++) {
		for (int s = 0; s < (1 << m); s++) {
			for (int j = 0; j < m; j++) if (s >> j & 1) {
				add(dp[i + 1][s ^ (1 << j) | mask[j]], dp[i][s]);
			}
		} 
	}
	int ans = 0;
	for (int s = 0; s < (1 << m); s++) add(ans, dp[n][s]);
	cout << ans << '\n';
    return 0;
}
~~~

---

### 题解 5：题解：AT_arc179_b [ARC179B] Between B and B

- 作者：Sabre（UID 1638274）
- 发布时间：2025-07-22 13:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8s570ryh

要求构造长度为 $N$ 的序列，满足对于每个数字 $B$，任意两个 $B$ 之间必须出现 $X_B$。$M$ 很小，可以用状压 DP。


用 $dp[i][s]$ 表示前 $i$ 位，状态为 $s$ 的方案数。$s$ 的二进制第 $k$ 位表示数字 $k+1$ 是否被放置但未满足条件。

### 转移
对于每个状态 $s$ 和数字 $B$：

如果 $s$ 中 $B$ 未满足，必须保证 $X_B$ 被放置。

标记 $B$ 为未满足（若 $X_B \neq B$）。

清除被 $B$ 满足的其他数字的状态。


复杂度 $O(N \cdot M \cdot 2^M)$。

---

