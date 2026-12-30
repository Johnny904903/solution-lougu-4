# AT_abc248_f [ABC248F] Keep Connect

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc248_f

## 题目描述

给定一个整数 $N \geq 2$ 和一个素数 $P$。  
考虑如下图所示的一个有 $2N$ 个顶点、$(3N-2)$ 条边的图 $G$。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc248_f/6f63f253a9279fafd6370d1065746906081f4753.png)

更具体地说，顶点依次编号为 $1, 2, \ldots, 2N$，边依次编号为 $1, 2, \ldots, 3N-2$，每条边连接的顶点如下：

- 对于 $1 \leq i \leq N-1$，边 $i$ 连接顶点 $i$ 和顶点 $i+1$。
- 对于 $1 \leq i \leq N-1$，边 $(N-1+i)$ 连接顶点 $N+i$ 和顶点 $N+i+1$。
- 对于 $1 \leq i \leq N$，边 $(2N-2+i)$ 连接顶点 $i$ 和顶点 $N+i$。

对于 $i=1,2,\ldots,N-1$，请解决以下问题：

> 从 $G$ 的 $3N-2$ 条边中恰好去除 $i$ 条边，使得去除后的图仍然连通。请计算这样的方案数，并对 $P$ 取模。

## 输入格式

输入为一行，包含两个整数 $N$ 和 $P$。

## 输出格式

输出 $N-1$ 个整数，空格分隔。第 $k$ 个整数表示 $i=k$ 时的答案。

## 样例

### 样例输入 #1

```text
3 998244353
```

### 样例输出 #1

```text
7 15
```

### 样例输入 #2

```text
16 999999937
```

### 样例输出 #2

```text
46 1016 14288 143044 1079816 6349672 29622112 110569766 330377828 784245480 453609503 38603306 44981526 314279703 408855776
```

## 提示

## 限制条件

- $2 \leq N \leq 3000$
- $9 \times 10^8 \leq P \leq 10^9$
- $N$ 是整数。
- $P$ 是素数。

## 样例解释 1

以 $N=3$ 为例，恰好去除 $1$ 条边且去除后图仍然连通的方案有如下 $7$ 种。  
![](https://img.atcoder.jp/abc248/57f65600b77ee654900cff4ea6e40872.png)  
恰好去除 $2$ 条边且去除后图仍然连通的方案有如下 $15$ 种。  
![](https://img.atcoder.jp/abc248/3a7d6523a1252886e9a33204a32e45f5.png)  
因此，对 $P=998244353$ 取模后，依次输出 $7$ 和 $15$。

## 样例解释 2

请注意，输出时需要对 $P$ 取模。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：abc 248 F 题解

- 作者：Yan719（UID 658291）
- 发布时间：2023-04-14 17:50
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/au39xwvu

# abc 248 F

[AT 链接](https://atcoder.jp/contests/abc248/tasks/abc248_f)

[洛谷链接](https://www.luogu.com.cn/problem/AT_abc248_f)

## 题意

给定一个大于等于 $2$ 的整数 $N$ 和一个质数 $P$， 现在有一个有 $2N$ 个点，$3N - 2$ 条边的图 $G$。

令点的编号分别为 $1, 2, \dots, 2N$，令边的编号为 $1, 2, \dots, 3N - 2$，则按照以下方式建边得到图 $G$：

- 对于 $1 \le i \le N - 1$，边 $i$ 连接点 $i$ 和 $i + 1$。

- 对于 $1 \le i \le N - 1$，边 $N + i - 1$ 连接点 $N + i$ 和 $N + i + 1$。

- 对于 $1 \le i \le N$，边 $2N + i - 2$ 连接点 $i$ 和 $N + i$。

对于 $i = 1, 2, \dots, N - 1$，请你求出有多少种删 $i$ 条边的方案，使得图 $G$ 仍然是联通的，方案数对 $P$ 取模。

$2 \le N \le 3000$

$9 \times 10 ^ 8 \le P \le 10 ^ 9$

### Sample 1

#### Input

```txt
3 998244353
```

#### Output

```txt
7 15
```

### Sample 2

#### Input

```txt
16 999999937
```

#### Output

```txt
46 1016 14288 143044 1079816 6349672 29622112 110569766 330377828 784245480 453609503 38603306 44981526 314279703 408855776
```

## 思路

首先，我们先将 Sample 1 的图 $G$ 建立出来。

也就是长这样的：

![](https://cdn.luogu.com.cn/upload/image_hosting/1kt7zrnu.png)

我们可以发现，这就是由很多个正方形拼成的图，每一列的两个点就是 $i$ 和 $i + N$。

-------

那么，我们先考虑一个问题，如果我们不要求删去 $i$ 条边，而是只要满足删边使得图连通，应该怎么做呢？

我们将每一列看作成一个整体，所以对于前 $i$ 列来说，没有连通的肯定是它的一段后缀，因为只有一段后缀是有可能通过后来加边而连通的。

所以，$dp_{i, 0 / 1}$ 表示前 $i$ 列是否连通的删边方案数。

那么，我们考虑转移：

如果前 $i$ 列连通，那么：

![](https://cdn.luogu.com.cn/upload/image_hosting/ehkih60y.png)

可以看出，这两种转移会使得第 $i + 1$ 列不连通，也就是从 $dp_{i, 1}$ 转移到 $dp_{i + 1, 0}$。

![](https://cdn.luogu.com.cn/upload/image_hosting/7k3fq2sh.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/6mshz5pg.png)

而这四种转移会使得第 $i + 1$ 列连通，也就是从 $dp_{i, 1}$ 转移到 $dp_{i + 1, 1}$。

我们再考虑第 $i$ 列不连通：

![](https://cdn.luogu.com.cn/upload/image_hosting/pcf5i2pq.png)

这两种转移分别会使得第 $i + 1$ 列不连通和联通，也就是从 $dp_{i, 0}$ 分别转移到 $dp_{i + 1, 0}$ 和 $dp_{i + 1, 1}$。

------

那么，要求了删去的边的数量也是一样的。

$dp_{i, j, 0 / 1}$ 表示前 $i$ 列删去 $j$ 条边是否连通的方案数。

那么转移就是：

$$2 \times dp_{i, j, 1} \rightarrow dp_{i + 1, j + 2, 0}$$

$$3 \times dp_{i, j, 1} \rightarrow dp_{i + 1, j + 1, 1}$$

$$dp_{i, j, 1} \rightarrow dp_{i + 1, j, 1}$$

$$dp_{i, j, 0} \rightarrow dp_{i + 1, j + 1, 0}$$

$$dp_{i, j, 0} \rightarrow dp_{i + 1, j, 1}$$

## 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 3010;

int n, p;
long long dp[N][N][2];

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> p;
  dp[1][0][1] = dp[1][1][0] = 1;  // 初始状态
  for (int i = 1; i <= n; i++) {
    for (int j = 0; j < n; j++) {
      dp[i + 1][j + 2][0] = (dp[i + 1][j + 2][0] + 2 * dp[i][j][1]) % p;
      dp[i + 1][j + 1][1] = (dp[i + 1][j + 1][1] + 3 * dp[i][j][1]) % p;
      dp[i + 1][j][1] = (dp[i + 1][j][1] + dp[i][j][1]) % p;
      dp[i + 1][j + 1][0] = (dp[i + 1][j + 1][0] + dp[i][j][0]) % p;
      dp[i + 1][j][1] = (dp[i + 1][j][1] + dp[i][j][0]) % p;
    }
  }
  for (int i = 1; i < n; i++) {
    cout << dp[n][i][1] << ' ';
  }
  return 0;
}
```

---

### 题解 2：题解：AT_abc248_f [ABC248F] Keep Connect

- 作者：whisper_free_Evil（UID 1443420）
- 发布时间：2026-05-05 16:07
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ynllosht

# 原题：[AtCoder - abc248_f Keep Connect](https://atcoder.jp/contests/abc248/tasks/abc248_f)

## 题意

给定一个整数 $n$ 和一个质数 $p$，给定一张 $2 \times n$ 个点和 $3 \times n - 2$ 条边的图：

- 对于每个 $1 \le i \le n - 1$，连接 $(i, i + 1)$、$(i + n, i + n + 1)$

- 对于每个 $1 \le i \le n$，连接 $(i, i + n)$

对于 $i = 1, 2, ..., n - 1$，找到移除本图 $i$ 条边使得图连通的方案数取模 $p$ 后的结果。

## 思路

对于每一列，有以下几种可能在后面连通或是已经连通的情况：

1. 三条边都用，贡献：前面上一列的所有方案数总和。

2. 只用两条边，两条边都是横边，对两行不连通的情况的贡献：前面上一列的方案数。

3. 只用两条边，一条横边一条竖边，贡献：

    - 若上一列是连通的，则为对该列连通的方案数贡献前面上一列连通的方案数 $\times 2$。

    - 否则为对该列连通的方案数贡献前面上一列不连通的方案数 $\times 2$。

则状态便是 $dp_{i, j, 0/1}$ 表示前 $i$ 列删除 $j$ 条边不联通 / 联通的方案数，转移见上。

# 代码

```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 3e3 + 3;

int n, mod, dp[N][N][2];                                                       // dp[i][j][0 / 1]：第 i 列，删 j 条边，0 不连通 / 1 连通

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> mod;
  dp[1][1][0] = dp[1][0][1] = 1;                                               // 初始化
  for (int i = 2; i <= n; i++) {
    for (int j = 0; j < n; j++) {
      dp[i][j][1] = (dp[i - 1][j][0] + dp[i - 1][j][1]) % mod;                 // 保留本列 3 条边，继承连通性
      if (j >= 1) {
        dp[i][j][0] = dp[i - 1][j - 1][0];                                     // 删 1 条边 : 不连通转移
        dp[i][j][1] = (dp[i][j][1] + 3ll * dp[i - 1][j - 1][1] % mod) % mod;   // 删 1 条边 : 连通×3转移
      }
      if (j >= 2) {
        (dp[i][j][0] += dp[i - 1][j - 2][1] * 2 % mod) %= mod;                 // 删 2 条边 : 合法转移
      }
    }
  }

  for (int i = 1; i < n; i++) {
    cout << dp[n][i][1] << " ";
  }
  return 0;
}
```

---

### 题解 3：题解：AT_abc248_f [ABC248F] Keep Connect

- 作者：fuyixiang（UID 816393）
- 发布时间：2026-10-19 10:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/8qg9ltlm

感觉部分题解没有将转移过程讲明白，所以这里写一篇题解，希望让这个过程更加通俗易懂，同时为其他题解做补充。

## 解题思路

这道题目要求求取方案数，根据经验，组合数学和动态规划二选一。

这里，我们考虑动态规划。

观察下图：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc248_f/6f63f253a9279fafd6370d1065746906081f4753.png)

不妨将其拆成一个“丨”和一个个“コ”连接的形式。

这样就可以分步处理，然后根据“恰好去除 $i$ 条边”的条件，可以设出 DP 状态。

设 $dp_{i,j,0/1}$ 表示处理到第 $i$ 个结构，恰好去除了 $j$ 条边，图是否联通的方案数。

这里，我们记录不连通方案数 $dp_{i,j,0}$ 的目的是为后来的联通方案数 $dp_{i,j,1}$ 做贡献。

也就是说，$dp_{i,j,0}$ **不应包含一个结构中上下两边均被删除的方案数**。

接下来，我们考虑 $dp_{i,j,1}$ 所做的贡献：

- 新结构中去除 $2$ 条边，图一定不连通，且仅有 $2$ 种方案合法，即 $dp_{i+1,j+2,0} \leftarrow 2 \cdot dp_{i,j,1}$
- 新结构中去除 $1$ 条边，图一定联通，有 $3$ 种方案合法，即 $dp_{i+1,j+1,1} \leftarrow 3 \cdot dp_{i,j,1}$
- 新结构中去除 $0$ 条边，图一定联通，有 $1$ 种方案合法，即 $dp_{i+1,j,1} \leftarrow dp_{i,j,1}$

然后，考虑 $dp_{i,j,0}$ 所做的贡献：

- 新结构中去除 $1$ 条边，当且仅当是竖边时合法，此时图不连通，即 $dp_{i+1,j+1,0} \leftarrow dp_{i,j,0}$
- 新结构中去除 $0$ 条边，此时图一定联通，即 $dp_{i+1,j,1} \leftarrow dp_{i,j,0}$

上述过程中未讨论的方面，均不合法。

最后，输出题目要求的所有 $dp_{n,i,1}$ 即可。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=3e3+10;
ll n,p;
ll dp[N][N][2];
int main(void){
	ios::sync_with_stdio(false);
	cin.tie(0);  cout.tie(0);
	cin>>n>>p;
	dp[1][0][1]=1;
	dp[1][1][0]=1;
	for(int i=1;i<=n;i++){
		for(int j=0;j<n;j++){
			dp[i+1][j+2][0]=(dp[i+1][j+2][0]+2*dp[i][j][1])%p;
			dp[i+1][j+1][1]=(dp[i+1][j+1][1]+3*dp[i][j][1])%p;
			dp[i+1][j][1]=(dp[i+1][j][1]+dp[i][j][1])%p;
			dp[i+1][j+1][0]=(dp[i+1][j+1][0]+dp[i][j][0])%p;
			dp[i+1][j][1]=(dp[i+1][j][1]+dp[i][j][0])%p;
		}
	}
	for(int i=1;i<n;i++) cout<<dp[n][i][1]<<" ";
	return 0;
}
```

---

### 题解 4：题解：AT_abc248_f [ABC248F] Keep Connect

- 作者：tinalu（UID 1436220）
- 发布时间：2025-10-05 19:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/21jlxmra

## 题目思路
动态规划！

设 $dp_{i,j,0/1}$ 表示考虑到第 $i$ 列，已删 $j$ 条边，上下是否连通（$0$ 表示不连通）的方案数。

如果当前的图是连通的，则它可以是这么得到的：
1. 把一个上下不连通的图上下连通起来；
2. 把一个连通图加上几个点；

于是我们可以通过在 $i-1$ 后面加上或不加上、下、右三条边得到另一个图，转移方程：

$dp_{i,j,1}=dp_{i-1,j,1}+dp_{i-1,j,0}+3\times{dp_{i-1,j-1,1}}$

解释：
- 从 $dp_{i-1,j,1}$ 转移过来对应一条边都不减少；
- 从 $dp_{i-1,j,0}$ 转移过来对应把上下不连通的图连通；
- 从 $dp_{i-1,j-1,1}$ 转移过来对应减少一条边，共有 3 种选法；

那上下不连通呢？（注意，这里的不连通指的是通过在后面加上一条竖直方向的边就可以变连通的）
1. 把一个连通图加上点但不把它们连通以构成非连通图；
2. 把一个非连通图加上点并把这些点连到这个图上，不破坏它的不连通性。

那就可以得到转移方程了！

$dp_{i,j,0}=2\times{dp_{i-1,j-2,1}}+dp_{i-1,j-1,0}$

解释：

- 从 $dp_{i-1,j-2,1}$ 转移过来就是破坏一个连通图，只保留上或下一条边；
- 从 $dp_{i-1,j-1,0}$ 转移过来就是保留一个非连通图，删掉竖直方向的这条边，使得这个图上下依然不连通。

最后答案就是 $dp_{n,i,1}$ 了！

那初始化呢？要把 $dp_1$ 都给初始化，$dp_{1,1,0}\gets{1}$（把这唯一一条边删掉变成非连通图），$dp_{1,0,1}\gets{1}$（保留这条边），还有就是把 $dp_{i,0,1}$（$1\le{i}\le{n}$）都初始化为 $0$。

时间复杂度为 $O(n^2)$（枚举 $i$ 和 $j$），本题结束！

## 代码
```
#include <bits/stdc++.h>

using namespace std;

const int N = 3011;
int n, p;
long long dp[N][N][2];// 虽然会对 p 取模，但是计算过程中的乘 2 乘 3 可能会爆 int，要开 long long

int main() {
	scanf("%d%d", &n, &p);
	dp[1][1][0] = dp[1][0][1] = 1;
	for (int i = 1; i <= n; i++)
		dp[i][0][1] = 1;
	for (int i = 2; i <= n; i++)
		for (int j = 1; j < n; j++) {
			if (j > 1)// 注意边界情况！每次计算完都要对 p 取模！
				dp[i][j][0] += 2 * dp[i - 1][j - 2][1], dp[i][j][0] %= p;
			dp[i][j][0] += dp[i - 1][j - 1][0], dp[i][j][0] %= p;
			dp[i][j][1] += dp[i - 1][j][1], dp[i][j][1] %= p;
			dp[i][j][1] += dp[i - 1][j][0], dp[i][j][1] %= p;
			dp[i][j][1] += 3 * dp[i - 1][j - 1][1], dp[i][j][1] %= p;
		}
	for (int i = 1; i < n; i++)
		printf("%d ", dp[n][i][1]);
	return 0;
}
```
完结撒花~

---

### 题解 5：题解：AT_abc248_f [ABC248F] Keep Connect

- 作者：yh888（UID 939952）
- 发布时间：2024-08-13 14:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1gzj1lqb

# [ABC248F] Keep Connect 题解

[传送门](https://www.luogu.com.cn/problem/AT_abc248_f)

## 题目大意

给定一个节点数为 $2\times n$ 的如图所示（图片来自题目）的图，求分别删掉 $1,2,3,\ldots,n-1$ 条边后该图仍能连通的方案数。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc248_f/6f63f253a9279fafd6370d1065746906081f4753.png)

## 题解

求方案数，考虑用 DP。

### 定义问题状态

$\large f_{i,j,0/1}$ 表示前 $\large i$ 列删除 $\large j$ 条边，上下两行连通或不连通的方案数。

### 状态转移方程

#### 上下两行连通

如图，前 $(i-1)$ 列上下两行连通，删一条边（红虚线），有以下三种删法。$\\$![](https://cdn.luogu.com.cn/upload/image_hosting/mifl6csg.png)

如图，前 $(i-1)$ 列上下两行连通，不删边（红边）。$\\$![](https://cdn.luogu.com.cn/upload/image_hosting/mmlfju0t.png)

如图，前 $(i-1)$ 列上下两行不连通，要保证上下两行连通，一条边都不能删（红边）。$\\$![](https://cdn.luogu.com.cn/upload/image_hosting/40se70sg.png)

即可推出：$\\$ $\Large f_{i,j,1}=f_{i-1,j-1,1}\times 3+f_{i-1,j,1}+f_{i-1,j,0}$

#### 上下两行不连通

如图，前 $(i-1)$ 列上下本身不连通，则需删一条边（红虚线）。$\\$![](https://cdn.luogu.com.cn/upload/image_hosting/gpzq0j47.png)

如图，前 $(i-1)$ 列上下两行连通，要使其不连通需删两条边（红虚线），两种删法如下。$\\$![](https://cdn.luogu.com.cn/upload/image_hosting/rnhy5qr9.png)

即可推出：$\\$ $\Large f_{i,j,0}=f_{i-1,j-1,0}+f_{i-1,j-2,1}\times 2$

### 初始化与边界状态

初始化：

$\large f_{i,j,k}=0$。

边界状态：

$\large f_{1,1,0}=f_{1,0,1}=1$。

$\large f_{i,0,1}=1$。

### 计算顺序和答案

计算顺序：

$\large i:2\to n$，$\large j:1\to i$。

答案：

$\large f_{n,i,1}(1\le i\le n)$。

### 时间复杂度

$O(n^2)$，轻松 AC。

### Code

```cpp
#include<bits/stdc++.h>
#define N 3005
#define int long long
using namespace std;
int n, mod, f[N][N][2];
signed main() {
	cin >> n >> mod;
	f[1][1][0] = f[1][0][1] = 1;		//初始化
	for (int i = 1; i <= n; i++)
		f[i][0][1] = 1;			//初始化
	for (int i = 2; i <= n; i++)		//递推
		for (int j = 1; j <= i; j++) {
			f[i][j][1] = (f[i - 1][j - 1][1] * 3 + f[i - 1][j][1] + f[i - 1][j][0]) % mod;
			f[i][j][0] = (f[i - 1][j - 1][0] + f[i - 1][j - 2][1] * 2) % mod;
		}
	for (int i = 1; i < n; i++)
		cout << f[n][i][1] << " ";
	return 0;
}
```

---

### 题解 6：[ABC248F] Keep Connect 题解

- 作者：Tsawke（UID 362938）
- 发布时间：2022-11-21 08:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ujmt8yir

#  [[ABC248F] Keep Connect](https://www.luogu.com.cn/problem/AT_abc248_f) Solution

[TOC]

## [更好的阅读体验戳此进入](http://blog.tsawke.com?t=ABC248F)

## 题面

给定 $ n, p $，存在如图的 $ 2 \times n $ 的网格图，显然初始共有 $ 2n $ 个顶点和 $ 3n - 2 $ 条边，分别求删除 $ i \in [1, n - 1] $ 条边后仍使图连通的删边方案数，对 $ p $ 取模。

## Solution

这种题 DP 很显然，考虑设状态 $ dp(i, j, 0/1) $ 表示考虑前 $ i $ 列，删除了 $ j $ 条边，第 $ i $ 列上下两点之间是否连边，然后对不同情况无脑进行分类讨论即可。

具体地，对于 $ dp(i, j, 0) $，如下图，此时 $ i $ 位置两个点竖直方向并未连边，则为了保证连通性，那么 $ i $ 到 $ i + 1 $ 的水平的两个边必须连上，而 $ i + 1 $ 的竖直的边（即虚线边）是否连结均合法，则有如下转移：
$$
\begin{aligned}
	&dp(i, j, 0) \longrightarrow dp(i + 1, j + 1, 0) \\
    &dp(i, j, 0) \longrightarrow dp(i + 1, j, 1)
\end{aligned}
$$


![Oops! The image is blocked! Please visit my own website to observe the image! 图片被墙了，请通过文章头的跳转链接访问！](http://tsawke.com/Images/Blog/2022_11_19_1.png)

对于 $ dp(i, j, 1) $，如下图，三条边都不能直接确定，所以需要继续讨论，具体地，可以讨论 $ i + 1 $ 的竖直边是否连结，简单想一下就有如下 $ 4 $ 个转移，此处不多赘述，直接看方程吧。
$$
\begin{aligned}
	&dp(i, j, 1) \times 2 \longrightarrow dp(i + 1, j + 1, 1) \\
	&dp(i, j, 1) \longrightarrow dp(i + 1, j, 1) \\
    &dp(i, j, 1) \times 2 \longrightarrow dp(i + 1, j + 2, 0) \\
    &dp(i, j, 1) \longrightarrow dp(i + 1, j + 1, 1)
\end{aligned}
$$
同时注意 $ \times 2 $ 是因为要枚举上下的两个水平边删掉其中一个。

![Oops! The image is blocked! Please visit my own website to observe the image! 图片被墙了，请通过文章头的跳转链接访问！](http://tsawke.com/Images/Blog/2022_11_19_1.png)

边界可以是 $ dp(1, 0, 1) = dp(1, 1, 0) = 1 $，对应删边数 $ d $ 的答案即为 $ dp(n, d, 1) $。

## Code

```cpp
#define _USE_MATH_DEFINES
#include <bits/stdc++.h>

#define PI M_PI
#define E M_E
#define npt nullptr
#define SON i->to
#define OPNEW void* operator new(size_t)
#define ROPNEW(arr) void* Edge::operator new(size_t){static Edge* P = arr; return P++;}

using namespace std;

mt19937 rnd(random_device{}());
int rndd(int l, int r){return rnd() % (r - l + 1) + l;}
bool rnddd(int x){return rndd(1, 100) <= x;}

typedef unsigned int uint;
typedef unsigned long long unll;
typedef long long ll;
typedef long double ld;

template< typename T = int >
inline T read(void);

int N; int MOD;
int dp[3100][3100][2];

int main(){
    N = read(), MOD = read();
    dp[1][0][1] = dp[1][1][0] = 1;
    for(int i = 1; i <= N - 1; ++i)
        for(int j = 0; j <= N - 1; ++j)
            dp[i + 1][j + 1][0] = ((ll)dp[i + 1][j + 1][0] + dp[i][j][0]) % MOD,
            dp[i + 1][j][1] = ((ll)dp[i + 1][j][1] + dp[i][j][0]) % MOD,
            dp[i + 1][j + 1][1] = ((ll)dp[i + 1][j + 1][1] + dp[i][j][1] * 2ll) % MOD,
            dp[i + 1][j][1] = ((ll)dp[i + 1][j][1] + dp[i][j][1]) % MOD,
            dp[i + 1][j + 2][0] = ((ll)dp[i + 1][j + 2][0] + dp[i][j][1] * 2ll) % MOD,
            dp[i + 1][j + 1][1] = ((ll)dp[i + 1][j + 1][1] + dp[i][j][1]) % MOD;
    for(int i = 1; i <= N - 1; ++i)printf("%d%c", dp[N][i][1], i == N - 1 ? '\n' : ' ');
    fprintf(stderr, "Time: %.6lf\n", (double)clock() / CLOCKS_PER_SEC);
    return 0;
}

template < typename T >
inline T read(void){
    T ret(0);
    int flag(1);
    char c = getchar();
    while(c != '-' && !isdigit(c))c = getchar();
    if(c == '-')flag = -1, c = getchar();
    while(isdigit(c)){
        ret *= 10;
        ret += int(c - '0');
        c = getchar();
    }
    ret *= flag;
    return ret;
}
```

## UPD

update-2022_11_21 初稿

---

### 题解 7：题解：AT_abc248_f [ABC248F] Keep Connect

- 作者：Grow_（UID 691641）
- 发布时间：2024-10-24 19:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ai4ww0gp

# 题目分析

题意很清楚了吧，这里就不再赘述了。

这题的 DP 很显然，我们设计 DP 状态 $dp_{i,j,0}$，表示考虑前 $i$ 列，删 $j$ 条边后连通的情况数， $dp_{i,j,1}$，表示考虑前 $i$ 列，删 $j$ 条边后不连通的情况数。

那么我们容易得到以下转移方程：

$$dp_{i+1,j,1} = dp_{i+1,j,1}+dp_{i,j,0}+dp_{i,j,1}$$

$$dp_{i+1,j+1,0} = dp_{i+1,j+1,0}+dp_{i,j,0}$$

$$dp_{i+1,j+1,1} = dp_{i+1,j+1,1}+dp_{i,j,1}\times 3$$

$$dp_{i+1,j+2,0} = dp_{i+1,j+2,0}+dp_{i,j,1}\times 2$$

根据转移方程用扩散法转移即可。

初始化应该都会吧……

**注意：要开 long long，记得取模。**

# Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,p,dp[3005][9005][2];
signed main(){
	cin >> n >> p;
	dp[1][0][1] = dp[1][1][0] = 1;//初始化 
	for(int i = 1;i<=n;i++){
		for(int j = 0;j<=n-1;j++){
			dp[i+1][j][1] = (dp[i+1][j][1]+dp[i][j][0]+dp[i][j][1])%p;
			dp[i+1][j+1][0] = (dp[i+1][j+1][0]+dp[i][j][0])%p;
			dp[i+1][j+1][1] = (dp[i+1][j+1][1]+dp[i][j][1]*3)%p;
			dp[i+1][j+2][0] = (dp[i+1][j+2][0]+dp[i][j][1]*2)%p;
			//DP转移 
		}
	}
	for(int i = 1;i<n;i++)cout << dp[n][i][1] << " ";//输出答案。 
	return 0;
}
```

---

### 题解 8：AT_abc248_f [ABC248F] Keep Connect 题解

- 作者：Cyx20110930（UID 667017）
- 发布时间：2024-08-22 20:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rc5kfm06

# 题意简述

给定一个 $2\times n$ 的网格图，那么此网格图有 $2\times n$ 个点，以及 $3\times n-2$ 条边（竖着 $n$ 条，横着 $2\times n-2$ 条）

你想在上面删掉一些边，使得余下来的图依然联通。

即，问对于 $i=1,2,\dots,n-1$，删掉 $i$ 条边后依然联通的方案数。

答案对于一个给定的质数 $p$ 取模。

# Sol

考虑 dp。

设 $f_{i,j,0}$ 表示从 $1$ 到 $i$ 列，共删去 $j$ 条边，第 $i$ 列不连通的数量，$f_{i,j,1}$ 表示从 $1$ 到 $i$ 列，共删去 $j$ 条边，第 $i$ 列连通的数量。

那么易得有转移方程：

$f_{i+1,j,1}=f_{i,j,0}\times 1+f_{i,j,1}\times 1$

$f_{i+1,j+1,0}=f_{i,j,0}\times 1$

$f_{i+1,j+1,1}=f_{i,j,1}\times 3$

$f_{i+1,j+2,0}=f_{i,j,1}\times 2$

时间复杂度 $O(n^2)$，可过。

# Code

注意：十年 OI 一场空，不开 long long 见祖宗！

```
#include<bits/stdc++.h>
using namespace std;
#define int long long
int f[3005][9005][2],n,p;
signed main(){
    cin>>n>>p;f[1][0][1]=f[1][1][0]=1;
    for(int i=1;i<=n;i++){
        for(int j=0;j<=3*i-2;j++){
            f[i+1][j][1]=(f[i+1][j][1]+f[i][j][0]+f[i][j][1])%p;
            f[i+1][j+1][0]=(f[i+1][j+1][0]+f[i][j][0])%p;
            f[i+1][j+1][1]=(f[i+1][j+1][1]+f[i][j][1]*3)%p;
            f[i+1][j+2][0]=(f[i+1][j+2][0]+f[i][j][1]*2)%p;
        }
    }
    for(int i=1;i<n;i++) cout<<f[n][i][1]<<' ';
}
```

---

### 题解 9：AT_abc248_f [ABC248F] Keep Connect 题解

- 作者：joe_zxq（UID 623577）
- 发布时间：2024-08-21 21:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u0f1k7qv

# Part 0 - 前言闲话

学校训练做到的题，一道不错的计数 dp。

# Part 1 - 算法思路

## 1-1 dp 状态的定义

由数据范围可知，dp 的时间复杂度应为 $O(N^2)$。

于是定义 $dp_{i,j,k}$，其中 $k \in \{0,1\}$，表示到了第 $i$ 列，删了 $j$ 条边，$k$ 是前 $i$ 列是否连通的方案数。

## 1-2 dp 的转移

dp 转移的情况数量较多，注意不要遗漏。

若前 $i$ 列不连通，有以下几种转移:

$$
dp_{i,j,0} \to dp_{i+1,j,1}
\\
dp_{i,j,0} \to dp_{i+1,j+1,0}
$$

若前 $i$ 列连通，有以下几种转移:

$$
dp_{i,j,1} \to dp_{i+1,j,1}
\\
dp_{i,j,1} \times 2 \to dp_{i+1,j+2,0}
\\
dp_{i,j,1} \times 3 \to dp_{i+1,j+1,1}
$$

## 1-3 dp 的边界

dp 的边界显然为 $dp_{1,0,1} = dp_{1,1,0} = 1$。

删去 $i$ 条边的方案数就是 $dp_{n,i,1}$。

# Part 2 - 代码实现

注意取模！

```cpp
// Problem: 
//     [ABC248F] Keep Connect
//   
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/AT_abc248_f
// Memory Limit: 1 GB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <bits/stdc++.h>
using namespace std;

#define ll long long

void ts() {
	puts("The code is running!");
}

ll read() {
    char c;
    bool isf = 0;
    while (!isdigit(c = getchar())) isf = (c == '-');
    ll res = (c ^ 48);
    while (isdigit(c = getchar())) res = (res << 3) + (res << 1) + (c ^ 48);
    return isf ? -res : res;
}

void write(ll x) {
    if (x < 0)
        putchar('-'), x = -x;
    if (x >= 10)
        write(x / 10);
    putchar('0' + x % 10);
}

void openf(string s) {
    freopen((s + ".in").c_str(), "r", stdin);
    freopen((s + ".out").c_str(), "w", stdout);
}

ll tc = 1, n, p, dp[3005][3005][2];

void add(ll& x, ll y) {
	x += y;
	x %= p;
}

void init() {
	dp[1][0][1] = dp[1][1][0] = 1;
}

void solve() {
	init();
	n = read();
	p = read();
	for (ll i = 1; i <= n; i++) {
		for (ll j = 0; j < n; j++) {
			add(dp[i + 1][j + 2][0], dp[i][j][1] * 2);
			add(dp[i + 1][j + 1][1], dp[i][j][1] * 3);
			add(dp[i + 1][j][1], dp[i][j][1]);
			add(dp[i + 1][j + 1][0], dp[i][j][0]);
			add(dp[i + 1][j][1], dp[i][j][0]);
		}
	}
	for (ll i = 1; i < n; i++) {
		write(dp[n][i][1]);
		putchar(' ');
	}
}

int main() {
	
    // openf("data");

    // tc = read();
    
    while (tc--) {
    	solve();
    }

    return 0;
}

/*
Things to check:

1. When testing multiple sets of data, remember to clear the array.

2. When clearing, pay attention to clearing the area, starting from 0 or 1. If time permits, use memset.

3. Delete the debugged code.

4. Do you need to enable file input/output.

5. Use faster input and output methods.

6. Pay attention to time complexity and space complexity, and control constants.

7. Think twice before acting.

8. Talk is cheap, show me the code.

9. The most important one, zxq's brain.
*/

/*
                                                                                              
_|_|_|_|_|  _|      _|    _|_|          _|      _|        _|_|      _|      _|_|    _|  _|    
      _|      _|  _|    _|    _|          _|  _|        _|    _|  _|  _|  _|    _|  _|  _|    
    _|          _|      _|  _|_|            _|              _|    _|  _|      _|    _|_|_|_|  
  _|          _|  _|    _|    _|          _|  _|          _|      _|  _|    _|          _|    
_|_|_|_|_|  _|      _|    _|_|  _|      _|      _|      _|_|_|_|    _|    _|_|_|_|      _|    
                                                                                              
                                                                 
*/
```

---

