# AT_arc213_a [ARC213A] Swapping Game

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 树状数组, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc213_a

## 题目描述

给定 $N$ 个关于 $1 \sim L$ 的排列，第 $i$ 个排列为 $P_i$，第 $i$ 个的第 $j$ 项为 $P_{i, j}$。

你有一个排列 $A$，它初始是 $(1, 2, \cdots, L)$。你最开始有 $0$ 日元。接下来，你将进行 $N$ 次操作。每次操作你可以交换相邻两项的值。在第 $i$ 次操作后如果 $A = P_i$ 则你获得 $C_i$ 日元。问 $N$ 次操作后的最大金额。

## 输入格式

输入格式如下：

>$N$ $L$
>
>$C_1$ $P_{1,1}$ $P_{1,2}$ $\dots$ $P_{1,L}$
>
>$C_2$ $P_{2,1}$ $P_{2,2}$ $\dots$ $P_{2,L}$
>
>$\vdots$
>
>$C_N$ $P_{N,1}$ $P_{N,2}$ $\dots$ $P_{N,L}$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 3
200 2 1 3
400 3 1 2
300 2 3 1
100 3 2 1
```

### 样例输出 #1

```text
600
```

### 样例输入 #2

```text
2 1
0 1
10000 1
```

### 样例输出 #2

```text
10000
```

### 样例输入 #3

```text
1 9
2025 2 4 6 8 7 5 1 9 3
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
10 5
2615 5 1 3 4 2
4275 1 3 2 5 4
4331 3 1 5 2 4
1457 3 5 1 2 4
2222 1 3 2 4 5
5051 2 4 5 3 1
1082 2 3 1 5 4
1579 4 1 5 2 3
2855 5 1 3 2 4
5848 2 4 3 1 5
```

### 样例输出 #4

```text
12345
```

## 提示

### 样例 1 解释
下面的操作可以让你获得 $600$ 日元：
- $i = 1$。交换 $A_1$ 和 $A_2$。此时 $A = (2, 1, 3)$。因为 $A = P_1$，你获得了 $200$ 日元。
- $i = 2$。交换 $A_2$ 和 $A_3$。此时 $A = (2, 3, 1)$。因为 $A \neq P_2$，你没有获得日元。
- $i = 3$。不交换。此时 $A = (2, 3, 1)$。因为 $A = P_3$，你获得了 $300$ 日元。
- $i = 4$。交换 $A_1$ 和 $A_2$。此时 $A = (3, 2, 1)$。因为 $A = P_4$，你获得了 $100$ 日元。
### 数据范围
- $1 \le N \le 3 \times 10^4$。
- $1 \le L \le 9$。
- $0 \le C_i \le 10^4$
- 对于 $1 \le i \le N$，保证 $P_i$ 是 $1 \sim L$ 的排列。
- 输入一定是整数。

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：STL_Yu（UID 1408198）
- 发布时间：2026-05-29 21:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/301vhxgo

# [AT_arc213_a [ARC213A] Swapping Game](https://atcoder.jp/contests/arc213/tasks/arc213_a)
## 思路
首先我们需要先知道一件事，想要使一个排列通过交换相邻两项的值的方式有序，需要交换此排列的逆序对个数次。  
对于这道题，我们定义 $dp_i$ 表示强制选第 $i$ 个排列的贡献。考虑从 $dp_j$ 转移，我们可以先计算出 $p_i$ 至 $p_j$ 的交换次数，即将 $p_j$ 映射到 $p_i$ 上的逆序对个数。如果这个个数比 $i-j$ 小，那么说明 $dp_i$ 可以从 $dp_j$ 转移，即 $dp_i\gets \max(dp_i,dp_j+c_i)$。  
我们上面的做法的复杂度是 $O(n^2L^2)$ 的，对于本题会超时。容易发现两个排列之间的转化次数不超过 $l^2$ 次，所以只有最近 $l^2$ 个转移是需要判定的。为什么呢？？？因为再往前的转移如果可以转移的话，肯定会被这 $l^2$ 个转移包括进去。这么做容易做到 $O(nL^4)$。若使用树状数组优化逆序对求解，则可以做到 $O(nL^3\log L)$（~~虽然我没用~~）。
## 代码
::::success[code]
压行代码极短。
``` cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,l,p[30005][20],c[30005],nw[20],dp[30005],vis[20],ans;
int ni(int x1,int x2){
    memset(vis,0,sizeof(vis));
    memset(nw,0,sizeof(nw));
    for(int i=1;i<=l;i++)vis[p[x1][i]]=i;
    for(int i=1;i<=l;i++)nw[i]=vis[p[x2][i]];
    int cnt=0;
    for(int i=1;i<=l;i++)for(int j=i+1;j<=l;j++)if(nw[j]<nw[i])cnt++;
    return cnt;
}
signed main(){
    cin>>n>>l;
    for(int i=1;i<=n;i++){
        cin>>c[i];
        for(int j=1;j<=l;j++)cin>>p[i][j];
    }
    for(int i=1;i<=l;i++)p[0][i]=i;
    memset(dp,-0x3f,sizeof(dp));
    dp[0]=0;
    for(int i=1;i<=n;i++)for(int j=i-1;j>=max(1ll*0,i-l*l);j--)if(ni(i,j)<=i-j)dp[i]=max(dp[i],dp[j]+c[i]);
    for(int i=1;i<=n;i++)ans=max(ans,dp[i]);
    cout<<ans;
    return 0;
}
```
::::
最后提醒大家，$dp$ 数组初始值一定要赋值为负无穷。  
~~管理员大大求过~~

---

### 题解 2：[ARC213A] Swapping Game

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-08-08 16:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b3sgh1q0

被诈骗了半小时，呜呜。

### 思路：

首先，一个 $A$ 通过相邻交换变成 $B$ 的最小次数是显然的：

- 令 $p_i$ 表示 $A_i$ 在 $B$ 中的出现位置，那么答案就是 $p$ 的逆序对。

设 $w(i, j)$ 表示 $P_i \to P_j$ 的最小次数，那么显然有 dp：

$$dp_i = \max\limits_{w(j, i) \le i - j} (dp_j + c_i)$$

直接暴力做至少是 $O(n^2)$ 的，无法通过；注意到 $w(i, j) \le \frac{L(L - 1)}{2}$ 即 $O(L^2)$ 级别的；于是对于 $i - j > \frac{L(L - 1)}{2}$ 的 $j$，一定满足条件。

所以只需要枚举 $i$ 前面 $\le \frac{L(L - 1)}{2}$ 个 $j$ 判定是否满足限制即可；暴力求逆序对，时间复杂度为 $O(NL^3)$。

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define add(x, y) ((x + y >= mod) ? (x + y - mod) : (x + y))
#define dec(x, y) ((x - y < 0) ? (x - y + mod) : (x - y))
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 3e4 + 10, M = 10, MM = 40;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
int n, l, ans;
int c[N], h[N], t[N], s[N], p[N][M];
int mx[N], dp[N];
bool vis[N][MM];
int main(){
	n = read(), l = read();
	for(int i = 1; i <= l; ++i)
	  p[0][i] = i;
	for(int i = 1; i <= n; ++i){
		c[i] = read();
		for(int j = 1; j <= l; ++j)
		  p[i][j] = read();
	}
	int lim = (l * (l - 1) >> 1);
	for(int i = 1; i <= n; ++i){
		for(int k = 1; k <= l; ++k)
		  t[p[i][k]] = k;
		for(int j = i - 1; i - j <= lim && j >= 0; --j){
			for(int k = 1; k <= l; ++k)
			  h[k] = t[p[j][k]];
			int sum = 0;
			for(int x = 1; x <= l; ++x)
			  for(int y = x + 1; y <= l; ++y)
			    sum += h[x] > h[y];
			vis[i][i - j] = (sum <= i - j);
		}
	}
	for(int i = 1; i <= n; ++i){
		dp[i] = -1e9;
		for(int j = i - 1; i - j <= lim && j >= 0; --j)
		  if(vis[i][i - j])
		    dp[i] = max(dp[i], dp[j] + c[i]);
		if(i - lim - 1 >= 0)
		  dp[i] = max(dp[i], s[i - lim - 1] + c[i]);
		ans = max(ans, dp[i]);
		s[i] = max(s[i - 1], dp[i]);
	}
	write(ans);
	
	return 0;
}
```

---

### 题解 3：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：WaterM（UID 943083）
- 发布时间：2026-02-05 12:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ez9ka0c0

额不难考虑一个 $O(n^2)$ 的 DP。瓶颈在于转移点太多。

那注意到如果转移点隔得太远了，一定会有充足的时间调整，故一定合法。证明参考冒泡排序，这个最大的调整次数是 $O(L^2)$ 的。

故记录前缀 max 转移即可。时间复杂度 $O(\min\{n^2,nL^2\})$。

---

### 题解 4：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：im_gay（UID 1173109）
- 发布时间：2026-01-30 17:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cbdgj09h

一直在猜复杂度所以做了半天。

考虑直接转移，设 $f_i$ 表示强制完成 $i$ 时的最大收益，有

$$f_i \gets f_j + C_i$$

但这个式子的条件是“$\text{len}_{p_j \to p_i} \le i-j$”，其中 $\text{len}_{x \to y}$ 表示 $x$ 排列变成 $y$ 的最小次数。

但你注意到 $\text{len}_{p_j \to p_i} \le 36$，所以 $i-j \ge 36$ 的 $j$ 自动可以转移过来，我们只需要暴力判断 $i - j < 36$ 的部分即可。

暴力可以做 $\mathcal O(L^2)$ 地计算 $\text{len}_{p_j \to p_i}$ 的值。

---

### 题解 5：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：deepthinker（UID 1017740）
- 发布时间：2026-01-29 15:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5628bj64

纪念第一次切 div1 T1。

省流：这道题难度在于特判。
### 思路
我们设计状态 $dp_i$ 为表示操作到 $i$ 的最大值，然后直接进行转移，但是这样会超时。注意到但 $i - j \le 36$ 的情况是一定不行的，直接跳出即可，这样就能通过本题。
### 部分代码
```cpp
------转移部分-----
int dst(int x[], int y[]) {
    int mp[10];
    for (int i = 0; i < L; i++) mp[y[i]] = i;
    int tmp[10];
    for (int i = 0; i < L; i++) tmp[i] = mp[x[i]];
    int cnt = 0;
    for (int i = 0; i < L; i++)
        for (int j = i + 1; j < L; j++)
            if (tmp[i] > tmp[j]) cnt++;
    return cnt;
}
---计算答案部分---
    for (int i = 1; i < m; i++) {
        while (ptr < i && t[i] - t[ptr] >= 37) {
            mx = max(mx, f[ptr]);
            ptr++;
        }
        
        if (mx > INF) {
            f[i] = max(f[i], mx + c[i]);
        }
        
        for (int j = max(0, i - M); j < i; j++) {
            int dt = t[i] - t[j];
            if (dt >= 37) continue;//注意特判
            int d = dst(a[j], a[i]);
            if (d > dt) continue;
            int need = p[i] ^ p[j];
            int ok = 0;
            if (d % 2 == need) {
                if (d <= dt) ok = 1;
            } else {
                if (d + 1 <= dt) ok = 1;
            }
            if (ok && f[j] > INF) {
                f[i] = max(f[i], f[j] + c[i]);
            }
        }
    }

```

---

### 题解 6：ARC213A 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2026-01-29 07:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9y17hzje

设 $dp_i$ 表示走到 $i$ 的最大值，由于逆序对数量至多只有 $\frac{L(L-1)}{2}$ 个，因此对于 $j\le i-\frac{L(L-1)}{2}$，必然可以转移，记录前缀最大值即可。

足以如果不合法，初始是 $-\infin$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 3e4 + 5, inf = 0x3f3f3f3f;
int n, L, p[N][10], c[N], np[N], rp[N], dp[N], mx[N], nq[N];
struct BIT {
    int c[10];
    inline void init() {
        for(int i = 1; i <= L; i++) c[i] = 0;
    }
    inline void upd(int x, int v) {
        while(x <= L) {
            c[x] += v, x += x & -x;
        }
    }
    inline int get(int x) {
        int res = 0;
        while(x) {
            res += c[x], x -= x & -x;
        }
        return res;
    }
}bit;
inline int get_diff(int *p, int *q) {
    for(int i = 1; i <= L; i++) rp[p[i]] = i;
    for(int i = 1; i <= L; i++) {
        np[rp[q[i]]] = i;
    }
    bit.init();
    int ans = 0;
    for(int i = L; i; i--) {
        ans += bit.get(np[i]), bit.upd(np[i], 1);
    }
    return ans;
}
inline void chkmax(int &x, int y) {
    if(x < y) x = y;
}
int main() {
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    scanf("%d%d", &n, &L);
    for(int i = 1; i <= L; i++) p[0][i] = i;
    for(int i = 1; i <= n; i++) {
        scanf("%d", &c[i]);
        for(int j = 1; j <= L; j++) scanf("%d", &p[i][j]);
    }
    // for(int i = 0; i <= n; i++) {
    //     for(int j = i + 1; j <= n; j++) {
    //         cerr << i << ' ' << j << ' ' << get_diff(p[i], p[j]) << '\n';
    //     }
    // }
    int up = max(1, L * (L - 1) / 2);
    for(int i = 1; i <= n; i++) {
        dp[i] = -inf;
        for(int j = 1; j <= up && j <= i; j++) {
            if(get_diff(p[i - j], p[i]) <= j) {
                chkmax(dp[i], dp[i - j] + c[i]);
            }
        }
        if(i >= up) {
            chkmax(dp[i], mx[i - up] + c[i]);
        }
        mx[i] = max(mx[i - 1], dp[i]);
        // cerr << "dp " << i << ' ' << dp[i] << '\n';
    }
    printf("%d\n", mx[n]);
    return 0;
}
```

---

### 题解 7：ARC213A

- 作者：Register_int（UID 406941）
- 发布时间：2026-01-25 22:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f5ox6te2

考虑朴素 dp。设 $dp_i$ 走到第 $i$ 个排列的最大价值。由于从一个排列开始交换 $L^2$ 次可以生成所有排列，转移时只转移前 $L^2$ 个即可。一个排列到另一个排列的步数等于排列复合后的逆序对数，这个可以暴力算。时间复杂度 $\mathcal{O}(nL^4)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 3e4 + 10;

int n, m, a[MAXN][10], p[MAXN][10], c[MAXN];

int dp[MAXN], ans;

int main() {
	scanf("%d%d", &n, &m);
	for (int i = 1; i <= n; i++) {
		scanf("%d", &c[i]);
		for (int j = 1, x; j <= m; j++) scanf("%d", &a[i][j]), p[i][a[i][j]] = j;
	}
	memset(dp, 0xc0, sizeof dp), *dp = 0;
	for (int i = 1; i <= m; i++) a[0][i] = p[0][i] = i;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m * m; j++) {
			if (j > i) break; int x = 0;
			for (int k = 1; k <= m; k++) {
				for (int l = k + 1; l <= m; l++) {
					if (p[i][a[i - j][k]] > p[i][a[i - j][l]]) x++;
				}
			}
			if (x <= j) dp[i] = max(dp[i], dp[i - j] + c[i]);
		}
	}
	for (int i = 1; i <= n; i++) ans = max(ans, dp[i]);
	printf("%d", ans);
}
```

---

### 题解 8：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：wangyanjing（UID 907139）
- 发布时间：2026-01-28 16:03
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/t7xtck81

首先，我们考虑对于两个 $1$ 到 $L$ 的排列 $A,B$，如何使用最少的交换次数，使得 $A$ 变为 $B$。

**引理**：将一个序列 $a$，通过每次交换相邻两个数，最终使得 $a$ 有序的最少操作次数为 $a$ 的逆序对数。  
有序的定义为：$\forall i \in [1,n-1],a_i \le a_{i+1}$。  
证明：每次交换最多消除一个逆序对，而有序后没有逆序对，多以次数最少为逆序对数。

由于是排列，所以每个数的出现次数均为 $1$。

那么：我们可以构造：$pos_{B_i} = i$，由于查 $x$ 在 $B$ 中第几个元素。

再构造：$c_i = pos_{A_i}$，那就相当于：$A_i$ 是 $B$ 中的第几个元素。

那么，我们交换 $A_i,A_{i+1}$，就相当于交换 $c_i,c_{i+1}$。

注意到：当 $c$ 有序时，$A$ 和 $B$ 相同。 

那么：$A$ 变为 $B$ 的最小操作次数即为 $c$ 的逆序对数。

此时，构造 $c$ 需要 $O(L)$，求 $c$ 逆序对数需要 $O(L \log L)$，所以总时间：$O(L \log L)$。

应用这个 trick 的例题：[P1966](https://www.luogu.com.cn/problem/P1966)。

# DP

记：$dis(i,j)$ 为 $P_i$ 变为 $P_j$ 的最小操作次数。  
记：$P_0$ 为：$\{1,2,3,4,...,L\}$，$C_0 = 0$。

设 $f_{i,0/1}$ 表示考虑第 $0$ 到 $i$ 的物品，选/不选第 $i$ 个物品的最大价值，其中 $0$ 表示不选，$1$ 表示选。

边界：$f_{0,0} = f_{0/1} = 0$。

那么：

$$
f_{i,0} = \max_{j = 0}^{i-1} \max(f_{j,0},f_{j,1})
$$

$$
f_{i,1} = c_i + \max_{j \in [0,i-1],dis(i,j) \le i-j} f_{j,1}
$$

其中，我们需要对于 $f_{i,1}$ 的转移特判：  
若：$dis(0,i) > i$，则不可能吃到 $c_i$ 的贡献，所以将 $f_{i,1}$ 设为一个你喜欢的负数，避免影响后续转移。

**注意到：$1$ 到 $L$ 的排列的逆序对的上限是从这个排列中任选两个数的方案数，一定不超过 $L^2$。**

那么，对于 $f_{i,1}$，我们只需要暴力转移 $j \in [i-L^2,i-1]$，然后其他的用前缀 $\max$ 快速转移。

对于 $f_{i,0}$ 也可以用前缀 $\max$ 快速转移。

那么总时间复杂度：$O( n L^3 \log L)$。

---

### 题解 9：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：OTn53（UID 658198）
- 发布时间：2026-01-28 16:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dzt58qjj

题目传送门：[AT_arc213_a [ARC213A] Swapping Game](https://www.luogu.com.cn/problem/AT_arc213_a)。

首先长度为 $L$ 的排列 $a$ 变成 $1,2,3,\cdots L$ 只能交换相邻位置的最少次数为 $a$ 的**逆序对**数量，那么设 $W(a,b)$ 表示 $a$ 只能交换相邻位置到 $b$ 的最少次数，可以 $O(L^2)$ 轻松求出。

设 $f_i$ 表示已第 $i$ 个排列结尾的最大代价。

$$f_i = \max_{j<i,W(p_j,p_i)\le j-i} \{f_j+c_i\}$$

直接做是 $O(n^2L^2)$ 的，考虑优化，容易发现一个长度为 $L$ 的排列 $a$ 最多只需要操作 $O(L^2)$ 次就可以变成 $b$，因此转移时 $j\in [i-L^2,i-1]$ 这部分判断，剩下的位置全部**满足条件**，用个前缀最大值即可，这样复杂度即为 $O(nL^4)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define double long double
using namespace std;
inline int read(){
	char c=getchar();
	int f=1,ans=0;
	while(c<48||c>57) f=(c==45?f=-1:1),c=getchar();
	while(c>=48&&c<=57) ans=(ans<<1)+(ans<<3)+(c^48),c=getchar();
	return ans*f;
}
const int N=3e4+10,M=15;
int n,l,p[N][M],c[N],f[N],mp[M],g[N];
inline int get(int x,int y){
	int ans=0;
	for (int i=1;i<=l;i++) mp[p[y][i]]=i;
	for (int i=1;i<=l;i++) for (int j=i+1;j<=l;j++) if (mp[p[x][i]]>mp[p[x][j]]) ans++;
	return ans;
}
main(){
	n=read(),l=read();
	for (int i=1;i<=l;i++) p[0][i]=i;
	for (int i=1;i<=n;i++){
		c[i]=read();
		for (int j=1;j<=l;j++) p[i][j]=read();
	} 
	memset(f,-0x3f,sizeof(f)),f[0]=0;
	for (int i=1;i<=n;i++){
		for (int j=max(0ll,i-l*l);j<i;j++) if (get(i,j)<=i-j) f[i]=max(f[i],f[j]+c[i]);
		if (i-l*l-1>=0) f[i]=max(f[i],g[i-l*l-1]+c[i]);
		g[i]=max(g[i-1],f[i]);
	}
	cout <<g[n];
    return 0;
}
```

---

### 题解 10：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：block_in_mc（UID 555825）
- 发布时间：2026-01-26 09:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/utb8cnjz

先设计一个朴素 DP。设 $dp_i$ 表示考虑前 $i$ 个排列，并且目前选的最后一个排列是 $P_i$ 的最大价值和。转移时枚举上一个选择的排列 $P_j$，若 $P_j$ 能在 $i-j$ 次相邻交换内变为 $P_i$，就用 $dp_j+C_i$ 更新 $dp_i$。这个 DP 过程中有两个问题：我们不知道 $P_j$ 至少需要多少次相邻交换才能变为 $P_i$，并且时间复杂度为 $O(n^2)$。我们依次解决这两个问题。

对于第一个问题，我们知道 $P_j=[1,2,3,\cdots,n]$ 时的答案，即 $P_i$ 的逆序对个数。而当 $P_j\not=[1,2,3,\cdots,n]$ 的时候，不难发现我们可以将 $P_j$ 映射为 $[1,2,3,\cdots,n]$，并同步修改 $P_i$，此时 $P_i$ 的逆序对数便为答案。举个例子，若 $P_j=[2,3,1],\ P_i=[3,1,2]$，我们作映射 $2\to1,\ 3\to2,\ 1\to3$，映射后 $P_j=[1,2,3],\ P_i=[2,3,1]$。因此我们可以在 $O(L^2)$ 或 $O(L\log L)$ 的时间复杂度内求出这个问题的答案。

对于第二个问题，结合第一个问题的答案，我们发现将 $P_j$ 变为 $P_i$ 所需要的操作次数不超过排列的逆序对个数 $D=\frac{L(L-1)}{2}$，因此我们总可以从 $dp_{i-D}$ 及以前的状态转移。

具体地，我们先改变贡献计算方式，我们维护 $f_i=\mathop{\max}\limits_{j=1}^{i-1}dp_i$，若 $P_i$ 变为 $P_j$ 的最小操作次数为 $R_{i,j}$，则转移变为 $dp_i=\max\{f_{i-D}+C_i,\mathop{\max}\limits_{j=i-D+1}^{i-1}[R_{i,j}\le i-j](dp_j+C_i)\}$。

时间复杂度 $O(NL^4)$ 或 $O(NL^3\log L)$，常数很小。

---

### 题解 11：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-01-28 08:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i8i398p4

# 题意
有 $n$ 个排列 $p_i$，长度均为 $l\ (1\le l\le 9)$。有一个排列 $a$，初始为 $1,2,\ldots,l$，对于每个 $1\le i\le n$，依次执行下面的操作：
1. 可以选择交换相邻两个数，或者不交换。
2. 如果排列 $a=p_i$，获得 $c_i$ 元。

求最后获得的最大钱数。

# 做法
令 $a_0=1,2,\ldots,l$ 且 $c_0=0$。

如果从排列 $a_i$ 到 $a_j$ 所需的最小邻项交换次数小于等于 $j-i$，则可以在这两处都获得钱。

如何求从排列 $a_i$ 到 $a_j$ 所需的最小邻项交换次数？看到邻项交换，想到逆序对。将 $a_j$ 中的每个数都变成其在 $a_i$ 中的下标，则得到的序列的逆序对数就是 $a_i$ 到 $a_j$ 所需的最小邻项交换次数，可以用树状数组求。

于是这一问题可以用 DP 解决：令 $f_i$ 表示考虑前 $i$ 个数且最后一次在 $i$ 中得到钱，得到的最多钱数。

可列出如下转移方程：
$$f_i=\max_{0\le j<i,w_{i,j}\le i-j}f_j+c_i$$
其中 $w_{i,j}$ 为排列 $a_i$ 到 $a_j$ 所需的最小邻项交换次数。

该转移方程是 $O(n^2l\log l)$ 的，过不了，需要优化。

不难发现由于 $1\le l\le 9$，逆序对最多为 $\frac{l(l-1)}{2}\le 36$。因此 $i-j\ge 36$ 的情况一定可行，直接用前缀最大值优化，只需考虑 $i-j<36$ 的情况即可。

时间复杂度为 $O(nl^3\log l)$，可过。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=30005,M=15;
int n,m,a[N][M],c[N],d[N],e[N],tree[N],s[N],f[N];
inline void add(int x,int y){ // 树状数组
	for(;x<=m;x+=x&-x)tree[x]+=y;
}
inline int query(int x){
	int r=0;
	for(;x;x-=x&-x)r+=tree[x];
	return r;
}
inline bool check(int a[],int b[],int c){ // 检查两个排列最小交换次数是否小于等于 c
	for(int i=1;i<=m;i++){ // 求出 a 中各数下标
		d[a[i]]=i;
	}
	for(int i=1;i<=m;i++)e[i]=d[b[i]]; // 转换 b 数组
	for(int i=1;i<=m;i++)tree[i]=0;
	int res=0;
	for(int i=1;i<=m;i++){ // 树状数组求逆序对
		res+=query(m)-query(e[i]);
		add(e[i],1);
	}
	return res<=c;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>c[i];
		for(int j=1;j<=m;j++)cin>>a[i][j];
	}
	for(int i=1;i<=m;i++)a[0][i]=i;
	memset(f,0xc0,sizeof(f));
	f[0]=0;
	for(int i=1;i<=n;i++){
		if(i>=36)f[i]=max(f[i],s[i-36]); // i-j>=36 直接取前缀最大值
		for(int j=max(0ll,i-35);j<=i;j++){ // i-j<=35 直接转移
			if(check(a[j],a[i],i-j))f[i]=max(f[i],f[j]);
		}
		f[i]+=c[i];
		s[i]=max(s[i-1],f[i]); // 求前缀最大值
	}
	cout<<*max_element(s+1,s+n+1);
	return 0;
}
```
:::

---

### 题解 12：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：Ethan812820（UID 1112010）
- 发布时间：2026-02-15 20:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/55gwdtsy

~~*1208评蓝是什么题~~  
设 $dp_i$ 为确保第 $i$ 次操作匹配成功的情况下前 $i$ 次操作可能获得的最大收益（$dp_0=0$）。则 $dp_j$ 可以转移到 $dp_i$ 当且仅当 $0\le j <i$ 且 $f(P_j,P_i)\le i-j$,其中 $f(P_i,P_j)$ 表示将 $P_j$ 转换为 $P_i$ 的最小步数，$P_0=(1, 2, \cdots, L)$。  
容易证明 $f(P_j,P_i)\le \frac{L(L-1)}{2}$，所以 $j\le i-\frac{L(L-1)}{2}$ 的部分无需枚举，取前缀最大值即可。  
对于 $f(P_j,P_i)$ 的计算，我们可以模拟交换过程，从右到左归位即可。单次计算时间复杂度 $O(L^2)$。  
总时间复杂度为 $O(nL^4)$,能过。  
[AC记录](https://atcoder.jp/contests/arc213/submissions/73351411)

---

### 题解 13：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-01-29 18:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/csykbi3m

蒟蒻赛时除了这个题一个都没过，所以只能来写这道题的题解了……

如果能 $\mathcal{O}(1)$ 判断是否能够在 $x$ 步内把一个排列变成另一个，那这道题就是个很基础的 DP，直接令 $dp_i$ 为最后一个被选择的排列是第 $i$ 个，$\mathcal{O}(n^2)$ 就搞定了（看上去 $\mathcal{O}(n^2)$ 很没道理，但是 AtCoder 的神速评测机完全可以跑过去）。

可是恶心的是怎么判？

首先，问：如果两个排列在输入中出现的位置的距离已经超过了 $l^2$，你还有必要去判断吗？

很明显根本就没有必要，因为把一个排列变成另一个交换次数肯定不超过 $l^2$。

然后就有了第一个优化：$dp_i$ 可以直接无脑从 $\max(dp_0,dp_1,\cdots,dp_{i-l^2})$ 转移过来，对于这一段预处理前缀 $\max$ 就能轻松搞定（不过这个优化不加也能过，因为 AtCoder 评测机太快了）。

但是剩下的怎么搞？

对于一个排列 $p_i$，令 $at_{i,j}$ 为 $j$ 在 $p_i$ 中所处的位置。

那么把个排列 $p_i$ 变成 $p_j$ 所需的步数就是排列 $at_{i,p_{j,1}},at_{i,p_{j,2}},\cdots,at_{i,p_{j,l}}$ 的逆序对个数，这是一个常见结论，这里不进行证明（~~其实我不会证明~~）。

至于逆序对……你是暴力还是分治还是树状数组随你便，我写的树状数组，~~因为树状数组写着顺手~~。

那么这道题就做完啦！

复杂度：不使用前缀 $\max$ 进行优化为 $\mathcal{O}(n^2+nl^3 \log l)$，加了为 $\mathcal{O}(nl^3 \log l)$，不过由于 AtC 的评测机跑得飞快，这俩都能过。

[$\mathcal{O}(n^2+nl^3 \log l)$ 的做法](https://atcoder.jp/contests/arc213/submissions/72755446)。

[$\mathcal{O}(nl^3 \log l)$ 的做法](https://atcoder.jp/contests/arc213/submissions/72823135)。

后记：由于 $l$ 比较小，可以拿一个 `int` 把每个数出没出现过给掩码存储，然后通过位运算 $\mathcal{O}(l)$ 数逆序对，这样可以做到 $\mathcal{O}(nl^3)$，不过没必要，我就没写。

---

### 题解 14：题解：AT_arc213_a [ARC213A] Swapping Game

- 作者：cyq32ent（UID 435347）
- 发布时间：2026-01-29 16:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1m4r2pqy

我们有一个初始排列 $A=(1,2,\cdots,L)$，并按顺序处理 $N$ 个事件。每个事件 $i$ 有一个目标排列 $P_i$ 和奖励 $C_i$。在每个事件 $i$ 之前，我们可以执行相邻交换或不执行，如果 $A=P_i$，那么可以获得 $C_i$ 奖励。

两个排列直接的最短距离最多为 $\frac{L(L-1)}2\leq 36$。一个很套路的做法是：定义 $f_i$ 表示最后一个获得奖励的事件为 $i$ 的时候的最大总奖励。显然我们由转移 $f_i=f_j+C_i,\text{dist}(P_j,P_i)\leq i-j$，其中 $\text{dist}$ 为两个排列之间的距离。

这样会超时，考虑优化，由于 $\text{dist}(P_j,P_i)\leq 36$，所以当 $i-j>36$ 时转移条件一定成立，所以我们只需要检查最近 $36$ 个事件，对于更早的事件，维护全局最大值即可。

考虑边界条件。我们可以直接把初始排列视作事件 $0$。这样就不用考虑细节了。

```cpp
#include<bits/stdc++.h>
using namespace std;
int N,L,pl[30303][10],C[30303],f[30303],a;
int main(){
	cin>>N>>L;
	for(int i=0;i<L;i++)pl[0][i]=i;
	for(int i=1;i<=N;i++){
		cin>>C[i];
		int p[10];for(int j=0;j<L;j++)cin>>p[j],pl[i][p[j]-1]=j;
	}
	for(int i=1;i<=N;i++)f[i]=-1e9;
	for(int i=1;i<=N;i++){
		int b=-1e9,s=max(0,i-L*(L-1)/2);
		for(int j=s;j<i;j++){
			int d=0;
			for(int x=0;x<L;x++)for(int y=x+1;y<L;y++)
				if((pl[j][x]-pl[j][y])*(pl[i][x]-pl[i][y])<0)d++;
			if(d<=i-j&&f[j]!=-1e9)b=max(b,f[j]+C[i]);
		}if(i-L*(L-1)/2-1>=0)b=max(b,a+C[i]);
		if(b!=-1e9)f[i]=b;
		if(i-L*(L-1)/2>=0&&f[i-L*(L-1)/2]!=-1e9)
			a=max(a,f[i-L*(L-1)/2]);
	}
	int ans=0;
	for(int i=0;i<=N;i++)ans=max(ans,f[i]);
	cout<<ans;
	return 0;
}
```

---

