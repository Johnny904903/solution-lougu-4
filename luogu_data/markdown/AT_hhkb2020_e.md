# AT_hhkb2020_e Lamps

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_hhkb2020_e

## 题目描述

有一个由 $H$ 行 $W$ 列组成的网格，每个格子要么是“散乱的”，要么是“未散乱的”。

现在你可以在 $0$ 个或更多未散乱的格子上放置照明灯。

每个照明灯会照亮其所在格子，以及从该格子向上下左右四个方向，直到遇到网格边界或第一个“散乱的”格子为止（“散乱的”格子不会被照亮）。照明灯所在的格子也会被照亮。

给定整数 $H,\ W$ 和 $H$ 个长度为 $W$ 的字符串 $S_i$。当 $S_i$ 的第 $j$ 个字符为 `.` 时，第 $i$ 行第 $j$ 列的格子是未散乱的；当 $S_i$ 的第 $j$ 个字符为 `#` 时，第 $i$ 行第 $j$ 列的格子是散乱的。

假设未散乱的格子的总数为 $K$，则照明灯的放置方法共有 $2^K$ 种。对于这 $2^K$ 种放置方法中的每一种，计算被至少一个照明灯照亮的格子的数量，并将所有方案的总和对 $1,000,000,007$ 取模后输出。

## 输入格式

输入按以下格式从标准输入给出。

> $H$ $W$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_H$

## 输出格式

对于所有 $2^K$ 种放置方法，计算每种情况下被至少一个照明灯照亮的格子的数量之和，并输出其对 $1,000,000,007$ 取模的结果。

## 样例

### 样例输入 #1

```text
1 5
..#..
```

### 样例输出 #1

```text
48
```

### 样例输入 #2

```text
2 3
..#
#..
```

### 样例输出 #2

```text
52
```

## 提示

## 限制条件

- $1 \leq H \leq 2000$
- $1 \leq W \leq 2000$
- $S_i$ 是仅由 `.` 和 `#` 组成的长度为 $W$ 的字符串

## 样例解释 1

一共有 $16$ 种放置照明灯的方法。
- 其中 $9$ 种（左起第 $1$ 或第 $2$ 个至少有一个放了灯，且左起第 $4$ 或第 $5$ 个至少有一个放了灯）会照亮 $4$ 个格子。
- 其中 $3$ 种（左起第 $1$ 或第 $2$ 个至少有一个放了灯，且左起第 $4$ 和第 $5$ 个都没有放灯）会照亮 $2$ 个格子。
- 其中 $3$ 种（左起第 $4$ 或第 $5$ 个至少有一个放了灯，且左起第 $1$ 和第 $2$ 个都没有放灯）会照亮 $2$ 个格子。
- 其中 $1$ 种（一个灯也没放）会照亮 $0$ 个格子。
所以答案为 $4 \times 9 + 2 \times 3 + 2 \times 3 + 0 \times 1 = 48$。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_hhkb2020_e Lamps

- 作者：残阳如血（UID 726139）
- 发布时间：2025-09-13 07:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y3wx9kfl

简单题。套路地，转化为每盏灯对答案的贡献。当一盏灯可以被照亮，说明在以其为中心的十字架上（向上、下、左、右延伸直至遇见散乱的格子或者边界），至少有一盏灯被点亮。

假设我们可以知道十字架的大小 $x$ 和未散乱的格子数 $k$，那么由于 $k-x$ 个格子随便放，$x$ 个格子中至少放一个，所以答案为

$$
2^{k-x}\left(\sum_{i=1}^{x}\dbinom{x}{1}\right)=2^{k-x}(2^x-1)
$$

这个是可以使用快速幂计算的，下面的关键是如何得到 $x$。

我们可以预处理出每个点向上、下、左、右四个方向最长延伸距离（具体地，借助上一层的信息，可以参考代码），分别记为 $a,b,c,d$，那么 $x$ 即为 $a+b+c+d-3$。

时间复杂度 $O(nm\log nm)$，[AC Link](https://atcoder.jp/contests/hhkb2020/submissions/69242896)。

---

### 题解 2：Lamps 题解

- 作者：robinyqc（UID 338632）
- 发布时间：2023-12-20 08:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/78j55zdw

又被绿题爆杀了。完全不会计数啊。

枚举所有射灯摆放情况显然是不行的。并且每个射灯可能会有重复贡献，这就非常不好算。这种要去掉重复贡献而且计算所有方案的价值和的问题，考虑对每个格子单独算贡献。

对于一个格子 $(i, j)$ 它在任意一种情况下有贡献，当且仅当它所在的行列中有至少一盏射灯。至少一盏也不好求，容斥一下，求一盏射灯都没有的情况数。显然就是 $(i, j)$ 摆一盏灯能照射到的格子，不允许摆灯。剩下的随便放。所以设总的空格子数为 $a$，$(i, j)$ 能照到的格子数为 $p_{i, j}$，那么其贡献为 $2^a - 2^{a - p_{i, j}}$。

至于 $(i, j)$ 能够照到的格子数，可以递推地求。总复杂度 $O(nm)$。



```rust
use proconio::input;
use ac_library::ModInt1000000007 as Mint;

fn main()
{
    input! {
        h: usize,
        w: usize,
    }
    let mut a = Vec::<Vec<u8>>::new();
    for _ in 0..h {
        input! {
            s: String
        }
        a.push(s.as_bytes().to_vec());
    }
    let mut p = vec![vec![0; w]; h];
    let mut k = 0;
    for i in 0..h {
        let mut l = (a[i][0] == b'.') as i32;
        p[i][0] += l;
        k += l as usize;
        for j in 1..w {
            if a[i][j] == b'.' {
                l += 1;
                k += 1;
            }
            else {
                l = 0;
            }
            p[i][j] += l;
        }
    }
    for i in 0..h {
        let mut l = (a[i][w - 1] == b'.') as i32;
        p[i][w - 1] += l;
        for j in (0..w - 1).rev() {
            if a[i][j] == b'.' {
                l += 1;
            }
            else {
                l = 0;
            }
            p[i][j] += l;
        }
    }
    for i in 0..w {
        let mut l = (a[0][i] == b'.') as i32;
        p[0][i] += l;
        for j in 1..h {
            if a[j][i] == b'.' {
                l += 1;
            }
            else {
                l = 0;
            }
            p[j][i] += l;
        }
    }
    for i in 0..w {
        let mut l = (a[h - 1][i] == b'.') as i32;
        p[h - 1][i] += l;
        for j in (0..h - 1).rev() {
            if a[j][i] == b'.' {
                l += 1;
            }
            else {
                l = 0;
            }
            p[j][i] += l;
        }
    }
    let mut pw2 = Vec::<Mint>::new();
    let mut v = Mint::new(1);
    for _ in 0..=k {
        pw2.push(v);
        v += v;
    }
    let mut ans = Mint::new(0);
    let pwk = pw2[k];
    for i in &p {
        for j in i {
            if *j != 0 {
                ans += pwk - pw2[k + 3 - *j as usize];
            }
        }
    }
    println!("{}", ans);
}
```

---

### 题解 3：AT_hhkb2020_e Lamps 题解

- 作者：Ice_lift（UID 857626）
- 发布时间：2024-03-17 15:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wc41l4qr

> $\mathtt{TAG}$：计数、数学

# 变量说明
下文中 $k$ 指整洁方块个数。

# First. 如何计数？

一个方案一个方案地数肯定是不现实的，不妨反过来想：每个方块在多少个方案中被照亮。

# Second. 如何求多少个方案

首先预处理出有多少位置可以将 $s_{i,j}$ 照亮。记为 $x$。这个很简单，不再赘述。

那么只需要这 $x$ 个方块中任意一个被点亮，$s_{i,j}$ 就可以被照亮。

排除掉全关的情况，只对于这 $x$ 个方块的方案数为 $2^x - 1$（因为总方案为 $2^x$）。

其余方块不影响，所以可以任意排列，即 $2^{k - x}$ 种方案。

根据乘法原理，$x$ 个方块的选取每种都要对应其余方块的 $2^{k - x}$ 种选取，所以 $s_{i,j}$ 被选中的情况即为 $(2^x - 1) \times 2^{k - x}$。

然后该方块的贡献即为被选中的方案数。

最后答案即为每个整洁方块的贡献之和。

# 时间复杂度

预处理：$\text{O}(nm)$

计数：$\text{O}(nm)$

总时间复杂度：$\text{O}(nm)$

# 提示

十年 OI 一场空，不开 long long 见祖宗。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#define int ll
const int N = 2000 + 10;
const int mod = 1e9 + 7;
#define endl '\n'
int n;
int h, w, k;
char mp[N][N];
int l[N][N], r[N][N], u[N][N], d[N][N];
int fac[N *N];
signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> h >> w;
	for (int i = 1; i <= h; i ++) {
		for (int j = 1; j <= w; j ++) {
			mp[0][j] = mp[h + 1][j] = '#';
			cin >> mp[i][j];
			if(mp[i][j] != '#') k ++;
		}
		mp[i][0] = mp[i][w + 1] = '#';
	}
	fac[0] = 1;
	for (int i = 1; i <= k; i ++) fac[i] = fac[i - 1] * 2 % mod; // 预处理 2 ^ i
	for (int i = 1; i <= h; i ++) {
		for (int j = 1; j <= w; j ++) {
			if(mp[i][j - 1] != '#') l[i][j] = l[i][j - 1] + 1;
			else l[i][j] = 0;
		}
		for (int j = w; j >= 1; j --) {
			if(mp[i][j + 1] != '#') r[i][j] = r[i][j + 1] + 1;
			else r[i][j] = 0;
		}
	}
	for (int j = 1; j <= w; j ++) {
		for (int i = 1; i <= h; i ++) {
			if(mp[i - 1][j] != '#') u[i][j] = u[i - 1][j] + 1;
			else u[i][j] = 0;
		}
		for (int i = h; i >= 1; i --) {
			if(mp[i + 1][j] != '#') d[i][j] = d[i + 1][j] + 1;
			else d[i][j] = 0;
		}
	}
	int ans = 0;
	for (int i = 1; i <= h; i ++) {
		for (int j = 1; j <= w; j ++) {
			if(mp[i][j] == '#') continue;
			int cnt = l[i][j] + r[i][j] + d[i][j] + u[i][j] + 1;
			ans += (fac[cnt] - 1 + mod) % mod * fac[k - cnt] % mod;
			ans %= mod;
		}
	}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 4：【题解】AT_HHKB2020_E

- 作者：wcyQwQ（UID 587248）
- 发布时间：2022-11-05 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ecbcbqez

[题目传送门](https://www.luogu.com.cn/problem/AT_hhkb2020_e)

[可能更好的阅读体验](https://chenyu-w.github.io/2022/11/05/AT-HHKB2020-E%20Lamps/)

## 前言

暑假集训的一个题，现在看来非常一眼当时竟然不会做，我太菜了。

### 前置芝士

根本没有。


## 分析

枚举所有 $2^k$ 种方案显然是困难的，所以我们考虑每个位置 $(i, j)$ 对答案的贡献。

根据题意，$(i, j)$ 这个位置在某种摆放方案下能对答案造成贡献当且仅当 $(i, j)$ 被至少一盏灯照到，这是我们就可以想到一个经典的容斥模型，就是 **至少一个 = 全集 - 一个都没有**，在这题中，我们设 $f(i, j)$ 为 $(i, j)$ 对答案的贡献，根据容斥，我们有
$$
f(i, j) = 2^k - g(i, j)
$$
其中 $g(i, j)$ 为 $(i, j)$ 不能被照到的方案数，然后我们转而求 $g(i, j)$。

我们预处理 $l_{i, j}, r_{i, j}, u_{i, j}, d_{i, j}$，分别表示左侧离 $(i, j)$ 的最近墙的纵坐标，右侧离 $(i, j)$ 的最近墙的纵坐标，上方离 $(i, j)$ 最近墙的横坐标，下方离 $(i, j)$ 最近墙的横坐标，不难发现四个东西我们都可以 $O(nm)$ 预处理，处理完后，我们得到能把 $(i, j)$ 的照亮的格子数量为
$$
p_{i, j} = (j - l_{i, j} - 1) + (r_{i, j} - j - 1) + (i - u_{i, j} - 1) + (d_{i, j} - i - 1) + 1
$$
然后我们就可以得到 $g(i, j) = 2^{k - p_{i, j}}$，那么最终我们就可以求出 $f(i, j)$ 了，最后对所有合法的 $f(i, j)$ 求和即可。

## 代码

```c++
#include <bits/stdc++.h>

using namespace std;
const int N = 2010, mod = 1e9 + 7;
char a[N][N];
int l[N][N], r[N][N], u[N][N], d[N][N];

inline int read()
{
    int x = 0, y = 1; char c = getchar();
    while (c < '0' || c > '9') {if (c == '-') y = -1; c = getchar();}
    while (c >= '0' && c <= '9') x = x * 10 + c - '0', c = getchar();
    return x * y;
}

inline int qpow(int a, int b)
{
    int res = 1;
    while (b)
    {
        if (b & 1) res = 1ll * res * a % mod;
        a = 1ll * a * a % mod;
        b >>= 1;
    }
    return res;
}

inline int get_mod(int x)
{
    return (x % mod + mod) % mod;
}

int main()
{
    int n = read(), m = read();
    int k = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)    
            cin >> a[i][j], k += a[i][j] == '.';
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            l[i][j] = a[i][j] == '#' ? j : l[i][j - 1];
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
            u[i][j] = a[i][j] == '#' ? i : u[i - 1][j];
    for (int i = 1; i <= n; i++) r[i][m + 1] = m + 1;
    for (int i = n; i >= 1; i--)
        for (int j = m; j >= 1; j--)
            r[i][j] = a[i][j] == '#' ? j : r[i][j + 1];
    for (int i = 1; i <= m; i++) d[n + 1][i] = n + 1;
    for (int i = n; i >= 1; i--)
        for (int j = m; j >= 1; j--)
            d[i][j] = a[i][j] == '#' ? i : d[i + 1][j];
    int res = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++)
        {
            if (a[i][j] == '#') continue;
            int p = (j - l[i][j] - 1) + (r[i][j] - j - 1) + (i - u[i][j] - 1) + (d[i][j] - i - 1) + 1;
            res = (res + get_mod(qpow(2, k) - qpow(2, k - p))) % mod;
        }
    printf("%d\n", res);
    return 0;
}
```

---

