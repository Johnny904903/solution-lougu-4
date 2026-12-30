# AT_ndpc2026_h コイン拾い

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 前缀和, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_h

## 题目描述

给定一个 $N \times N$ 的网格。令 $(i, j)$ 表示第 $i$ 行（自上而下）第 $j$ 列（自左而右）的方格。

每个方格的状态由 $N$ 个长度为 $N$ 的字符串 $S_1, S_2, \dots, S_N$ 描述。  
如果 $S_i$ 的第 $j$ 个字符为 `@`，则 $(i, j)$ 这个格子里有一个硬币；如果是 `.`，则该格为空格。

你从 $(1,1)$ 这个格子出发，保证 $(1,1)$ 为空。

你可以不限次数（包括可以不操作）地进行如下操作：

- 设当前位置为 $(i, j)$，你可以移动到右边的格子 $(i, j+1)$ 或下方的格子 $(i+1, j)$，不能移出网格。若移动到的格子内有硬币，必须捡起它。

对于每个 $x = 0, 1, \dots, 2N-2$，请解答：

- 在进行若干（可能为零）次操作后，你到达某个格子 $(i, j)$，并且恰好捡到了 $x$ 枚硬币。这样的格子 $(i, j)$ 一共有多少个？

## 输入格式

输入由标准输入给出，格式如下：

> $N$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出 $2N-1$ 行。第 $i$ 行输出 $x = i-1$ 时的答案。

## 样例

### 样例输入 #1

```text
3
.@@
..@
@..
```

### 样例输出 #1

```text
5
6
3
2
0
```

### 样例输入 #2

```text
7
...@@@.
..@@@@@
@...@..
..@..@.
.....@@
.@@@@@@
@@.@.@.
```

### 样例输出 #2

```text
15
29
28
23
19
13
6
5
3
0
0
0
0
```

## 提示

### 部分分数

本题采用部分分数制。

- 若你能解决 $N \leq 1500$ 的数据，可以获得 $2$ 分。

### 样例解释 1

例如当 $x=0$ 时，可以到达的格子 $(i, j)$ 有 $(1,1), (2,1), (2,2), (3,2), (3,3)$，共 $5$ 个。

### 数据范围

- $2 \leq N \leq 4000$
- $S_1, S_2, \dots, S_N$ 均为长度为 $N$ 的字符串，仅包含 `@` 与 `.`
- $S_1$ 的第一个字符为 `.`
- $N$ 为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_ndpc2026_h コイン拾い

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-16 16:10
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/yz138qco

不会差分的小朋友请[出门右拐](https://oi-wiki.org/basic/prefix-sum/#%E5%B7%AE%E5%88%86)并做[练习题](https://www.luogu.com.cn/problem/P2367)。

---

结论题。

我们设 $minn_{i,j}$ 表示从位置 $(1,1)$ 到位置 $(i,j)$ 经过硬币的最少数量，$maxx_{i,j}$ 表示从位置 $(1,1)$ 到位置 $(i,j)$ 经过硬币的最大数量。

显然初始化为 $minn_{1,1}=maxx_{1,1}=0$，状态转移方程为 $minn_{i,j}=\min\left(minn_{i,j-1},minn_{i-1,j}\right)$，$maxx_{i,j}=\max\left(maxx_{i,j-1},maxx_{i-1,j}\right)$。

然后有一个结论：对于一个位置 $(i,j)$，你从位置 $(1,1)$ 到位置 $(i,j)$ 的可能经过的硬币数量 $x\in[minn_{i,j},maxx_{i,j}]$。

简要证明如下。

- 当 $minn_{i,j}=maxx_{i,j}$ 时，结论显然成立。
- 当 $minn_{i,j}\neq maxx_{i,j}$ 时，显然存在两条**不同**的道路，满足一条经过硬币数为 $minn_{i,j}$，另一条经过硬币数为 $maxx_{i,j}$。  
  选择其中一条道路，每次将该道路更改其经过的 $1$ 个位置。显然，在更改有限次后，两条道路将会完全重合，其经过硬币数量也将会相同。  
  由于每次只会修改 $1$ 个位置，所以其经过硬币数量每次也至多改变 $1$。而其硬币数量会从 $minn_{i,j}$ 更改为 $maxx_{i,j}$，也即，一定存在至少一条道路，使其经过的硬币数量为 $[minn_{i,j},maxx_{i,j}]$ 中的一个任意值。

所以，我们对 $[minn_{i,j},maxx_{i,j}]$ 做一个区间加即可。而这个东西可以用差分来维护，然后我们就做完了。

:::success[AC code]

```
#include<bits/stdc++.h>
using namespace std;
constexpr int N=4002;
int n,minn[N][N],maxx[N][N],ans[N<<2];
char a[N][N];
signed main()
{
	cin>>n,ans[0]=1,ans[1]=-1;
	for(int i=0;i<=n;i++)minn[i][0]=minn[0][i]=n*n;
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)
	{
		cin>>a[i][j];
		if(i==1&&j==1)continue;
		minn[i][j]=min(minn[i][~-j],minn[~-i][j])+(a[i][j]=='@'),
		maxx[i][j]=max(maxx[i][~-j],maxx[~-i][j])+(a[i][j]=='@'),
		ans[minn[i][j]]++,ans[-~maxx[i][j]]--;
	}
	for(int i=1;i<=2*n-2;i++)ans[i]+=ans[~-i];
	for(int i=0;i<=2*n-2;i++)cout<<ans[i]<<endl;
	return 0;
}
```

:::

---

### 题解 2：题解：AT_ndpc2026_h コイン拾い

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-09 08:21
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vjdbudzo

题意概述：

$n\times n$ 的网格，每个格子上有一枚硬币（`@`）或为空（`.`），保证 $\left(1,1\right)$ 为空。从 $\left(1,1\right)$ 开始，移动若干次（可以为零），每次若处于 $\left(i,j\right)$，则向右移动到 $\left(i,j+1\right)$ 或向下移动到 $\left(i+1,j\right)$，但是不能移动到网格之外。若移动后所在格子有一枚硬币，则必须将其捡起。对于每个 $x=0,1,\dots,2\times n-2$，求移动若干次（可能为零）后，处于 $\left(i,j\right)$，恰好有 $x$ 个硬币，有多少可能的 $\left(i,j\right)$。

正难则反，考虑对于每个格子 $\left(i,j\right)$，对硬币数的贡献是多少，即求处于 $\left(i,j\right)$ 时，可能有多少枚硬币。

手搓一下样例，发现一件神奇的事：每个格子对硬币数的贡献是一段连续的区间！

具体来说，设从 $\left(1,1\right)$ 到 $\left(i,j\right)$ 可以拿到的最少硬币数为 $a$，最大硬币数为 $b$，则区间 $\left[a,b\right]$ 内的硬币数都是可能的。

:::info[证明]

考虑有公共边或公共点的格子：

- 从 $\left(i,j\right)$ 到 $\left(i,j+1\right)$ 有唯一路径（右），二者对硬币数的贡献差最多为 $1$。

- 从 $\left(i,j\right)$ 到 $\left(i+1,j\right)$ 有唯一路径（下），二者对硬币数的贡献差最多为 $1$。

- 从 $\left(i,j\right)$ 到 $\left(i+1,j+1\right)$ 的路径有两条（右下、下右）。由于 $\left(i,j+1\right)$ 和 $\left(i+1,j\right)$ 这两个格子上要么都没有硬币，要么一个有一个没有，要么都有，所以这两个格子上的硬币数之差最多为 $1$，所以 $\left(i,j\right)$ 对硬币数的贡献，扩展到 $\left(i+1,j+1\right)$ 对硬币数的贡献，其差最多为 $1$。

考虑其他格子，必然由以上情况组合得到。得证。

:::

因此，只需要维护从 $\left(1,1\right)$ 到 $\left(i,j\right)$ 可以拿到的最少硬币数和最大硬币数，分别为 $a,b$，然后区间加 $1$，单点查询。

等等，这不是 ~~线段树~~ 差分吗？

设差分数组为 $d$，每次将 $d_{a}$ 加 $1$，将 $d_{b+1}$ 减 $1$，最终对于每个 $x$ 的答案即为 $\sum\limits_{i=1}^x d_i$。

代码如下：

```c++
const int N=4005;
int n,d[2*N],minc[N][N],maxc[N][N];
char s[N][N];
int main()
{
	n=read();
	for(int i=1;i<=n;i++) scanf("%s",s[i]+1);
	minc[1][1]=maxc[1][1]=0;
	for(int i=2;i<=n;i++) minc[1][i]=maxc[1][i]=minc[1][i-1]+(s[1][i]=='@');
	for(int i=2;i<=n;i++) minc[i][1]=maxc[i][1]=minc[i-1][1]+(s[i][1]=='@');
	for(int i=2;i<=n;i++)
		for(int j=2;j<=n;j++)
		{
			minc[i][j]=min(minc[i-1][j],minc[i][j-1])+(s[i][j]=='@');
			maxc[i][j]=max(maxc[i-1][j],maxc[i][j-1])+(s[i][j]=='@');
		}
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) d[minc[i][j]]++,d[maxc[i][j]+1]--;
	print(d[0]),putchar('\n');
	for(int i=1;i<=2*n-2;i++) d[i]+=d[i-1],print(d[i]),putchar('\n');
	return 0;
}
```

---

### 题解 3：コイン拾い / Coin

- 作者：Zr_Climber（UID 1031718）
- 发布时间：2026-10-19 21:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2htlfbgx

由于走过一个格子时最多得到一枚硬币，并且走到该格子必然存在最少与最大获得金币数。那么所得到的金币数一定在一个区间里，可以用差分处理答案。

为得到该区间两端点，定义 $f(i,j),g(i,j)$ 分别表示到达点 $(i,j)$ 所得的最小及最大金币数。转移式如下：

$$
\begin{aligned}
f(i,j) & = \min\{f(i-1,j),f(i,j-1)\}+p\\

g(i,j) & = \max\{g(i-1,j),g(i,j-1)\}+p
\end{aligned}
$$

其中只有当 $(i,j)$ 处有硬币时 $p=1$，否则 $p=0$。

时间复杂度 $O(N^2)$。

[代码与记录](https://atcoder.jp/contests/ndpc/submissions/79922479)

---

### 题解 4：题解：AT_ndpc2026_h コイン拾い

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-05-07 11:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/09wj4v43

神秘结论。

对于 $(1,1)$ 到 $(i,j)$ 的路径，若最少经过 $l$ 个金币，最多经过 $r$ 个金币，则 $l+1,l+2\dots r-1$ 也是可能的经过的金币数量。

证明：对于一条路径的连续三个点 $(x,y),(x,y+1),(x+1,y+1)$，我们把路径改为 $(x,y),(x+1,y),(x+1,y+1)$，反之也可以。我们发现这样我们可以通过这种变换得到所有可能的路径，交换时经过的金币数量最多增加或减少一个，所以结论得证。

答案使用差分处理即可。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
int dp[5010][5010],dp2[5010][5010],ans[10010];
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
	int n; cin>>n;
	for (int i=1; i<=n; i++){
		string s; cin>>s; s=" "+s;
		for (int j=1; j<=n; j++){
			if (i==1&&j==1) dp[i][j]=dp2[i][j]=0;
			else if (i==1) dp[i][j]=dp2[i][j]=dp[1][j-1]+(s[j]=='@');
			else if (j==1) dp[i][j]=dp2[i][j]=dp[i-1][1]+(s[j]=='@');
			else{
				dp[i][j]=min(dp[i-1][j],dp[i][j-1])+(s[j]=='@');
				dp2[i][j]=max(dp2[i-1][j],dp2[i][j-1])+(s[j]=='@');
			}
			ans[dp[i][j]]++; ans[dp2[i][j]+1]--;
		}
	}
	cout<<ans[0]<<"\n";
	for (int i=1; i<=2*n-2; i++) ans[i]+=ans[i-1],cout<<ans[i]<<"\n";
}
```

---

### 题解 5：题解：AT_ndpc2026_h コイン拾い

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-08-28 12:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rk7aqlx0

难点不在 dp 的题。

### 引入：一道经典数学题

试证明：

（1）存在连续的 $100$ 个自然数中没有质数。

（2）存在连续的 $100$ 个自然数中恰有 $6$ 个质数。

这是一个经典的数学题（~~小时候抱过我~~）。

对于（1）可以构造 $[101! + 2, 101! + 101]$，显然满足条件。

对于（2），考虑 $[2, 101]$ 中有 $26$ 个质数，而 $[l, r]$ 到 $[l + 1, r + 1]$，区间内质数数量的变化只有三种情况：

+ $l$ 不为质数，$r + 1$ 为质数，数量 $+1$。
+ $l$ 为质数，$r + 1$ 不为质数，数量 $-1$。
+ $l, r$ 均为质数，或 $l, r$ 均不为质数，数量不变。

因为数量可以从 $26$ 移到 $0$，且每次至多变化 $1$，中途肯定经过了 $6$。因此得证。

### 举一反三

聪明的读者一定已经发现了，上面的题和本题是类似的。

对于本题中的格子，假设走到该格子最少捡了 $L$ 枚硬币，最多捡了 $R$ 枚。

+ 若路径中存在 `DR` 或者 `RD`，将 `DR` 改成 `RD` 或者 `RD` 改成 `DR` 可以刚好去掉一个格子加入一个新的格子。这样改最终可以覆盖走到该格子的所有路径。那么就可以取到 $[L, R]$ 之间的所有硬币数量。
+ 若不存在 `DR` 和 `RD`，那么肯定只有一种走法，必定有 $L = R$。

综上，$[L, R]$ 之间的所有硬币数量都能取到。

### 开始 dp！

定义 $f_{i, j}$ 表示走到 $(i, j)$ 最少拿多少硬币，$g_{i, j}$ 表示走到 $(i, j)$ 最多拿多少硬币。

有转移：

$f_{i, j} = \min\{f_{i - 1, j}, f_{i, j - 1}\}$；

$g_{i, j} = \max\{g_{i - 1, j}, g_{i, j - 1}\}$。

更新答案可以差分，最后前缀和一遍就能统计出来。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n, f[4005][4005], g[4005][4005], ans[8005];
string s[4005]; 
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++){
		cin >> s[i];
		s[i] = " " + s[i];
	}
	memset(f, 0x3f, sizeof f);
	memset(g, 0xcf, sizeof g);
	f[0][1] = f[1][0] = g[0][1] = g[1][0] = 0;
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++){
			f[i][j] = min(f[i - 1][j], f[i][j - 1]) + (s[i][j] == '@');
			g[i][j] = max(g[i - 1][j], g[i][j - 1]) + (s[i][j] == '@');
			ans[f[i][j]]++;
			ans[g[i][j] + 1]--;
		}
	for (int i = 0; i <= 2 * n - 2; i++){
		ans[i] += ans[i - 1];
		cout << ans[i] << "\n";
	}
	return 0;
}
```

---

### 题解 6：AT ndpc H

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9gretizi

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## H

考虑路径 $(i,j) \to (i+1,j) \to (i+1,j+1)$ 和路径 $(i,j) \to (i,j+1) \to (i+1,j+1)$，它们吃到的硬币数量最多查 $1$。所以通过反复的调整，我们可以证明到达一个点 $(i,j)$ 的时候，你吃掉的硬币范围在 $[l,r]$ 之间。

拿到这个核心结论后直接用 $dp$ 的方式维护每个点的 $l$ 和 $r$ 即可，统计答案的时候做一个查分就结束了。

时间复杂度 $O(n^2)$。

```cpp
#include<iostream>
using namespace std;
#define int long long
const int N = 4005;

int n,l[N][N],r[N][N],a[N][N],diff[N*2],ans;

signed main()
{
    cin >> n;
    for(int i=1;i<=n;i++)
        for(int j=1;j<=n;j++)
        {
            char c; cin >> c;
            if(c == '@') a[i][j] = 1;
        }
    for(int j=2;j<=n;j++) l[1][j] = l[1][j-1] + a[1][j], r[1][j] = r[1][j-1] + a[1][j];
    for(int i=2;i<=n;i++) l[i][1] = l[i-1][1] + a[i][1], r[i][1] = r[i-1][1] + a[i][1];
    for(int i=2;i<=n;i++)
        for(int j=2;j<=n;j++)
            l[i][j] = min(l[i-1][j],l[i][j-1]) + a[i][j], r[i][j] = max(r[i-1][j],r[i][j-1]) + a[i][j];
    for(int i=1;i<=n;i++)
        for(int j=1;j<=n;j++)
            diff[l[i][j]]++, diff[r[i][j]+1]--;
    for(int i=0;i<=2*n-2;i++) ans += diff[i], cout << ans << '\n';
    return 0;
}
```

---

