# AT_abc490_f [ABC490F] Circular Lights

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc490_f

## 题目描述

$ N $  個のライトが円形に並んでいて、時計回りに  $ 1 $  から  $ N $  までの番号が付いています。ライト  $ N $  の時計回りの次はライト  $ 1 $  です。ライトの色は  $ 1 $  から  $ 8 $  までの整数で表され、ライト  $ i $  の色はいま  $ A_i $  です。

次の操作を何回でも行えます。

- ライトを  $ 1 $  つ選び、そこから時計回りに連続する  $ K $  個のライト（選んだライトを含む）の色をそれぞれ  $ 1 $  つ先に進める。ただし、色  $ c $   $ (1 \leq c \leq 7) $  は色  $ c+1 $  に、色  $ 8 $  は色  $ 1 $  になる。

すべての  $ i $  についてライト  $ i $  の色を  $ B_i $  にできるか判定し、できるなら必要な操作回数の最小値を、できないなら  $ -1 $  を出力してください。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ N $   $ K $  $ A_1 $   $ A_2 $   $ \ldots $   $ A_N $  $ B_1 $   $ B_2 $   $ \ldots $   $ B_N $

## 输出格式

操作回数の最小値を  $ 1 $  行で出力せよ。目標の色にできない場合は  $ -1 $  を出力せよ。

## 样例

### 样例输入 #1

```text
4 2
1 1 1 1
2 1 1 2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
6 2
1 2 3 4 5 6
1 2 3 4 5 7
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
6 4
6 3 7 1 2 2
5 1 4 8 8 7
```

### 样例输出 #3

```text
9
```

## 提示

### Sample Explanation 1

ライト  $ 4 $  を選んで  $ 1 $  回操作すると、ライト  $ 4 $  とライト  $ 1 $  の色が  $ 1 $  から  $ 2 $  に進み、 $ (2, 1, 1, 2) $  となります。

### Sample Explanation 2

どのように操作しても目標の色にすることはできないため、 $ -1 $  を出力します。

### Constraints

- $ 1 \leq K \leq N \leq 2 \times 10^5 $
- $ 1 \leq A_i, B_i \leq 8 $
- 入力はすべて整数

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_abc490_f [ABC490F] Circular Lights

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-12-29 10:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4z6aswzi

方便起见，规定：环的下标为 $[0,n-1]$，$a_i=B_i-A_i$，所有下标对 $n$ 取模，同余的模数为 $8$。

考虑解方程，当以 $i$ 为右端操作了 $x_i$ 次，有：

$$
\displaystyle\sum_{j=i}^{i+k-1}x_j\equiv a_i
$$

考虑差分 $a$ 转换一下。

$$
x_{i+k}-x_i\equiv a_{i+1}-a_i
$$

但上面两个方程组不等价，环上差分后会丢信息（环上全加上一个数后，差分不变），你需要一个差分前任意位置的信息防止丢信息。所以考虑：

$$
\begin{cases}
\displaystyle\sum_{j=0}^{k-1}x_j\equiv a_0\\
x_{i+k}-x_i\equiv a_{i+1}-a_i
\end{cases}
$$

这个方程组可以直接推出原方程组，没问题了。

当 $x_i$ 确定，$x_i+x_{i+k}+x_{i+2k}+\dots$ 的最小值容易计算，记为 $f(i,x_i)$。

现在需要维护 $\displaystyle\sum_{j=0}^{\gcd(n,k)-1}x_j$。利用 $\displaystyle\sum_{j=0}^{k-1}x_j\equiv a_0$ 容易求出 $\displaystyle\frac{k}{\gcd(n,k)}\displaystyle\sum_{j=0}^{\gcd(n,k)-1}x_j$。

$f$ 没啥性质。考虑 $8$ 很小，将 $x_i$ 视为容量，$f(i,x_i)$ 视为价值，背包即可。

[AC code](https://atcoder.jp/contests/abc490/submissions/81719341)

---

### 题解 2：题解：AT_abc490_f [ABC490F] Circular Lights

- 作者：LeslieDantes（UID 677089）
- 发布时间：2026-12-29 14:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nkeoz9xx

## 题意

环上有 $n$ 个数 $a_1,a_2,\dots,a_n$，每次操作可以将一个长度为 $k$ 的区间的数全部加 $1$，最终要满足 $a_i\equiv b_i \pmod 8$，求操作次数最小值。无法达成目标则输出 `-1`。

注：下文所有数组下标默认从 $0$ 开始，对 $n$ 取模。

## 题解

首先，条件可以转化为每个点最终受影响的操作次数为 $c_i \equiv b_i-a_i \pmod 8$。设 $x_i$ 是从 $i$ 开始操作的次数（操作 $8$ 次没有意义，所以取 $x_i<8$），那么可以将 $c_i$ 表示为 $c_i=x_i+x_{i-1}+\cdots+x_{i-k+1}$。

我们发现相邻两项的 $c_i$ 的差 $c_i-c_{i-1}$ 恰好是 $x_i-x_{i-k}$。所以考虑 $c_i$ **相邻两项作差**，设为 $d_i$，这样条件转化为以下两个：

- 对所有 $i$，$x_i-x_{i-k} \equiv d_i \pmod 8$。
- $0$ 的受影响操作次数为 $c_0$。

对前一个条件，我们发现所有这样的同余式子构成了 $g$ 个长为 $\frac{n}{g}$ 的环，其中 $g=\gcd(n,k)$。在每一个环上，$d_i$ 之和必须为 $0$，否则无解。既然和为 $0$，那么从环上任何一点出发都一样，不妨钦定从编号最小的点出发。所以，只要确定所有 $0 \le i < g$ 的 $x_i$，就能确定所有的 $x_i$。

对于第二个条件，即 $c_0 \equiv x_0+x_{-1}+\dots + x_{-k+1} \pmod 8$，后半部分可以转化为 $\frac{k}{g} \sum_{i=0}^{g-1}x_i$ 加上这 $k$ 个位置在环上对应的增量（在环上预处理时可以得到，是固定不变的）。所以我们只需要枚举前半部分的 $\sum_{i=0}^{g-1}x_i \pmod 8$ 的值，就能判断是否符合第二个条件。

所以条件转化为，对每个 $0 \le i<8$，判断 $\sum_{i=0}^{g-1}x_i \bmod 8 = i$ 时最小的操作次数。前面说了，每个起点的 $x_i$ 定下来后，整个环就定下来了，所以背包 DP 即可求出最小值。

## 代码

```cpp
#include<iostream>
#include<cstring>
using namespace std;
const int inf = 1e9;
int a[200005] , b[200005] , w[8] , f[8] , h[8];
int gcd(int x , int y)
{
	return (!y) ? x : gcd(y , x % y);
}
int main()
{
	int n , k; cin >> n >> k;
	for (int i = 1; i <= n; i++) scanf("%d" , &a[i]);
	for (int i = 1; i <= n; i++)
	{
		int x; scanf("%d" , &x);
		a[i - 1] = (x - a[i] + 8) % 8;
	}
	int g = gcd(n , k);
	memset(f , 0x3f , sizeof(f));
	f[0] = 0;
	for (int i = 0; i < g; i++)
	{
		int x = i , t = 0;
		for (int j = 0; j < 8; j++) w[j] = j;
		for (int j = 1; j < n / g; j++)
		{
			x = (x + k) % n;
			t = (t + a[x] - a[(x + n - 1) % n] + 8) % 8;
			b[x] = t;
			for (int r = 0; r < 8; r++) w[r] += (r + t) % 8;
		}
		b[i] = (t + a[i] - a[(i + n - 1) % n] + 8) % 8;
		if (b[i])
		{
			cout << -1;
			return 0;
		}
		memset(h , 0x3f , sizeof(h));
		for (int j = 0; j < 8; j++)
			for (int r = 0; r < 8; r++) h[(j + r) % 8] = min(h[(j + r) % 8] , f[j] + w[r]);
		memcpy(f , h , sizeof(f));
	}
	int s = a[0] , p = k / g;
	for (int i = 0; i < k; i++) s = (s - b[(n - i) % n] + 8) % 8;
	int ans = inf;
	for (int i = 0; i < 8; i++)
		if (p * i % 8 == s) ans = min(ans , f[i]);
	if (ans == inf) cout << -1;
	else cout << ans;
	return 0;
}

//夹带私货：强烈推荐大家看姜文导演的7部电影，部部都是经典，尤其是《让子弹飞》《太阳照常升起》和《一步之遥》直接封神！

// //夹带私货：推荐水谷（shuigu.net），相当于洛谷失传的灌水区，还有rngdle抽签、多人小游戏、全网犇犇等有趣功能！
```

---

### 题解 3：题解：AT_abc490_f [ABC490F] Circular Lights

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-12-28 13:05
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/tyftjr9g

## 题意简述

有 $n$ 个排成环形的灯，第 $i$ 盏的颜色为 $a_i$。给定 $k$，一次操作你可以选择环上连续的 $k$ 个灯，使这些灯中，颜色 $x$ 的灯的颜色变为 $x \bmod 8 + 1$。求使得第 $i$ 盏灯的颜色变为 $b_i$ 的最小操作次数，或者判断无解。

$k \le n \le 2 \times 10^5$。

## 思路

为方便表述，令下标从 $0$ 开始。

令 $c_i$ 表示从 $i$ 开始，连续染色 $i, (i + 1) \bmod n, (i + 2) \bmod n, \dots, (i + k - 1) \bmod n$ 的次数。显然 $c_i < 8$，因为操作 $8$ 次和操作 $0$ 次效果等同。根据题意，我们显然有如下方程：

$$
\sum_{j = 0}^{k - 1} c_{(i - j) \bmod n} \equiv b_i - a_i \pmod 8
$$

令 $d_i = (b_i - a_i) \bmod 8$，对上式迭代（即用 $i$ 的式子减去 $i - 1$ 的式子）：

$$
c_i - c_{(i - k) \bmod n} \equiv d_i - d_{(i - 1) \bmod n} \pmod 8
$$

但是很显然，这不是充要条件。因为只有这个条件，我们只能掌握 $c_i$ 之间的相对大小关系，而不能知道绝对大小取值。所以我们还需要验证：

$$
\sum_{j = 0}^{k - 1} c_{(-j) \bmod n} \equiv d_0 \pmod 8
$$

到这一步，我们就可以通过 $c_i$ 推出 $c_{(i + k) \bmod n}$ 的值了。令 $g = \gcd(n, k)$，将 $0, 1, \dots, n - 1$ 按照模 $g$ 的值分组，则我们有两个推论：

- 如果知道某组中的一个值，就可以推出全组的值。这里是因为，$\gcd(\frac ng, \frac kg) = 1$，$i + xk \bmod n$ 的周期为 $\frac ng$，恰好构成了模 $g$ 和 $i$ 同余的剩余类。
- 如果只考虑这个条件，每组之间互不影响。因为 $g \mid k, n$，所以 $i \equiv (i + k) \bmod n \pmod g$。

钦定 $c_0, c_1, \dots, c_{g - 1}$ 为主元，由上述推论，$c_i$ 一定可以表示为 $(c_{i \bmod g} + f_i) \bmod 8$，其中 $f_i$ 可以通过 $f_i = (f_{(i - k) \bmod n} + (d_i - d_{(i - 1) \bmod n})) \bmod 8$ 求得。

对于 $0 \le i < g$，如果 $(f_{(i - k) \bmod n} + (d_i - d_{(i - 1) \bmod n})) \bmod 8 \ne 0$，则说明 $c_i \ne c_i$，矛盾，直接输出无解即可。

接下来是有解的情况，考虑对第二个条件变形：

$$
\begin{aligned} \sum_{j = 0}^{k - 1} c_{(-j) \bmod n} &\equiv d_0 \pmod 8 \\ \iff \sum_{j = 0}^{k - 1} c_{(-j) \bmod g} + f_{(-j) \bmod n} &\equiv d_0 \pmod 8 \\ \iff \frac k g \sum_{j = 0}^{g - 1} c_j &\equiv d_0 - \sum_{j = 0}^{k - 1} f_{(-j) \bmod n} \pmod 8 \end{aligned}
$$

对于模 $g$ 等于 $i$ 的这一组，我们可以枚举 $c_i$ 的 $8$ 种取值，算出 $c_i = x$ 时，该组的贡献 $w_{i, x} = \sum_{j \bmod g = i} (x + f_j) \bmod 8$。由于第二个条件只和 $\sum_{i = 0}^{g - 1} c_i$ 有关，所以我们可以对 $w_0, w_1, \dots, w_{g - 1}$ 的 $x$ 一维做一个模 $8$ 的背包 DP，求出 $W_s$ 表示 $(\sum_{i = 0}^{g - 1} c_i) \bmod 8 = s$ 的最小贡献。枚举 $0 \le s < 8$，如果 $s$ 满足上述条件用 $W_s$ 更新答案即可。

设 $C = 8$ 为颜色数，则算 $w$ 部分时间复杂度 $O(Cn)$，DP 部分时间复杂度为 $O(C^2 g)$，总时间复杂度为 $O(C^2 n)$，可以通过。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int INF = 0x3f3f3f3f;
int n, k;
int a[200007];
int b[200007];
int dif[200007];
int c[200007];
int w[200007][8];
int dp[2][8];
int ans = INF;
signed main() {
    cin.tie(nullptr);
    cout.tie(nullptr);
    ios::sync_with_stdio(false);
    cin >> n >> k;
    for (int i = 0; i < n; i++) cin >> a[i];
    for (int i = 0; i < n; i++) {
        cin >> b[i];
        b[i] = (b[i] + 8 - a[i]) % 8;
    }
    for (int i = 0; i < n; i++) dif[i] = (b[i] + 8 - b[(i + n - 1) % n]) % 8;
    // for (int i = 0; i < n; i++) cerr << dif[i] << ' ';
    // cerr << '\n';
    int g = gcd(n, k);
    for (int i = 0; i < g; i++) {
        for (int j = (i + k) % n; j != i; j = (j + k) % n)
            c[j] = (c[(j + n - k) % n] + dif[j]) % 8;
        // for (int j = (i + k) % n; j != i; j = (j + k) % n)
        //     cerr << "c[" << j << "] = " << c[j] << '\n';
        if ((c[(i + n - k) % n] + dif[i]) % 8 != 0) {
            // cerr << "check fail on i = " << i
            //      << ": c[i] - c[i] = " << (c[(i + n - k) % n] + dif[i]) % 8
            //      << '\n';
            cout << "-1\n";
            exit(0);
        }
        for (int base = 0; base < 8; base++)
            for (int j = i; j < n; j += g) w[i][base] += (base + c[j]) % 8;
    }
    int req = b[0];
    for (int j = 0; j < k; j++) req = (req + 8 - c[(n - j) % n]) % 8;
    int now = 0;
    fill(dp[now], dp[now] + 8, INF);
    dp[now][0] = 0;
    for (int i = 0; i < g; i++) {
        now ^= 1;
        fill(dp[now], dp[now] + 8, INF);
        for (int x = 0; x < 8; x++)
            for (int y = 0; y < 8; y++)
                dp[now][(x + y) % 8] =
                    min(dp[now][(x + y) % 8], dp[now ^ 1][x] + w[i][y]);
    }
    for (int i = 0; i < 8; i++)
        if ((k / g) * i % 8 == req) ans = min(ans, dp[now][i]);
    cout << (ans >= INF ? -1 : ans) << '\n';
}
```

---

