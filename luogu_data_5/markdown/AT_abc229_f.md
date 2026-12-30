# AT_abc229_f [ABC229F] Make Bipartite

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 二分图
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc229_f

## 题目描述

给你一张由 $N+1$ 个点组成的无向图，分别命名为 $0,1,...,N$

这张图只有 $2N$ 条边，用 $A$ 和 $B$ 两个数组表示：
+ $A_i$ 表示连接 $0$ 和 $i$ 两点的无向边的权值
+ $B_i$ 表示连接 $i$ 和 $i+1$ 两点的无向边的权值, 这里，点 $N$ 与 点 $1$ 连接

现在要删除若干条边， 使得这个图变成一张二分图，求删除边的最小权值和

## 输入格式

第一行输入$N$，第二行输入 $A$ 数组，第三行输入 $B$ 数组

## 输出格式

一行，即答案

## 样例

### 样例输入 #1

```text
5
31 4 159 2 65
5 5 5 5 10
```

### 样例输出 #1

```text
16
```

### 样例输入 #2

```text
4
100 100 100 1000000000
1 2 3 4
```

### 样例输出 #2

```text
10
```

## 提示

- $ 3\ \leq\ N\ \leq\ 2\ \times\ 10^5 $
- $ 1\ \leq\ A_i\ \leq\ 10^9 $
- $ 1\ \leq\ B_i\ \leq\ 10^9 $
- 输入的所有数据都在整型范围内
### 样例解释
![graph](https://img.atcoder.jp/ghi/ded08d4aa13d31bea28b91afe246c790.png)
删除 $(0,2),(0,4),(0,5)$ 三条边

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：[ABC229F] Make Bipartite 题解

- 作者：jiazhichen844（UID 590466）
- 发布时间：2023-08-24 20:56
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/j0bwqfj1

# 题意
有一个如下图的图，请你删去一些边，使图成为二分图，且删去边权和最小。

![](https://img.atcoder.jp/ghi/ded08d4aa13d31bea28b91afe246c790.png)

# 思路
# Step 1
~~瞪眼法~~分析性质，二分图有一个性质：对顶点黑白染色，不会有相邻顶点同色，于是考虑把 $0$ 号点染成 $0$ 号颜色（白），则我们可以对于每个点的染色，都有相应代价，于是考虑 dp。

令 $dp_{i,j}$ 为染完 $1$ 至 $i$ 号点，且第 $i$ 号点颜色为 $j$ 的最小代价，考虑 $i-1$ 号点的颜色，得到：
$dp_{i,0}=min(dp_{i-1,0}+a_i,dp_{i-1,1})+b_i,dp_{i,1}=min(dp_{i-1,1}+a_i,dp_{i-1,0})$
于是就~~AC~~WA了。
# Step 2
看有什么情况没考虑到。

我们发现：原来的式子没有考虑 $1$ 至 $n$ 的连边，自动把他删除了，还没计算价值，可以发现，问题出在 $1$ 号节点，所以可以把它的颜色设进状态。

令 $dp_{i,j,k}$ 为染完 $1$ 至 $i$ 号点，且第 $i$ 号点颜色为 $j$，$1$ 号点颜色为 $k$ 的最小代价。

同样考虑 $i-1$ 号点的颜色，得到：
$dp_{i,0,k}=min(dp_{i-1,0,k}+a_i,dp_{i-1,1,k})+b_i,dp_{i,1,k}=min(dp_{i-1,1,k}+a_i,dp_{i-1,0,k})$
初值：$dp_{1,0,0}=b_1,dp{1,1,1}=0,dp_{1,1,0}=dp_{1,0,1}=inf$

只要在输出答案时按照 $1$ 号和 $n$ 号点颜色分类即可。

# AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
long long dp[200005][2][2];
int a[200005];
int b[200005];
int main()
{
	int n;
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	for(int i=1;i<=n;i++)
		cin>>b[i];
	dp[1][1][0]=dp[1][0][1]=LONG_LONG_MAX/2;
	dp[1][0][0]=a[1];
	for(int i=2;i<=n;i++)
	{
		dp[i][0][0]=min(dp[i-1][0][0]+b[i-1],dp[i-1][1][0])+a[i];
		dp[i][0][1]=min(dp[i-1][0][1]+b[i-1],dp[i-1][1][1])+a[i]; 
		dp[i][1][0]=min(dp[i-1][1][0]+b[i-1],dp[i-1][0][0]);
		dp[i][1][1]=min(dp[i-1][1][1]+b[i-1],dp[i-1][0][1]);
	}
	cout<<min(min(dp[n][0][1],dp[n][1][0]),min(dp[n][0][0],dp[n][1][1])+b[n]);
}
```

---

### 题解 2：题解：AT_abc229_f [ABC229F] Make Bipartite

- 作者：Expert_Dream（UID 768530）
- 发布时间：2024-04-17 21:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ch55okn5

诈骗！！！

我们直接考虑 Dp。

由于二分图判定法有一个叫做黑白染色法。

通过染色 $0$ 和 $1$ 来判定二分图。

所以我们在转移的时候也一定要考虑到这个点。

设 $dp_{i,j,k}$ 为已经染色了前 $i$ 个点，然后此时 $i$ 的颜色为 $j$，$1$ 的颜色为 $k$。

所以我们就可以得出转移方程：

- $dp_{i,0,0} = \min(dp_{i-1,0,0}+b_{i-1},dp_{i-1,1,0}) + a_i$ 
- $dp_{i,0,1} = \min(dp_{i-1,0,1}+b_{i-1},dp_{i-1,1,1}) + a_i$
- $dp_{i,1,0} = \min(dp_{i-1,1,0}+b_{i-1},dp_{i-1,0,0})$
- $dp_{i,1,1} = \min(dp_{i-1,1,1}+b_{i-1},dp_{i-1,0,1})$

很好理解，我们要保证根中间的节点保持不一样的颜色，和上一个节点也保持这不一样的颜色。

分四种情况讨论就是这样。

[link](https://atcoder.jp/contests/abc229/submissions/52202276)。

---

### 题解 3：ABC229F Make Bipartite 题解

- 作者：Fislett（UID 508927）
- 发布时间：2023-11-13 15:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mhqw1laa

## 题意

给你一张图，其中点 $i$ 与点 $0$ 和点 $i + 1$（特别的，点 $n$ 与点 $1$ 有一条连边） 有一条连边，每条边有一个权值，求使这张图成为一张二分图最少要删除边权总值为多少的边。

## 解法

考虑对整张图进行染色，钦定点 $0$ 为白色。设 $dp[i][0/1][0/1]$ 表示染完前 $i$ 个点，第 $1$ 个点为白/黑色，第 $i$ 个点为白/黑色，所需要的边权总和最小值。

考虑从 $i - 1$ 处转移。

- $dp[i][0][0] = \min(dp[i - 1][0][0] + b[i - 1], dp[i - 1][0][1]) + a[i]$，若上一个点和当前点颜色相同，则断掉 $i - 1$ 到 $i$ 的边以及 $0$ 到 $i$ 的边，否则不断掉 $i - 1$ 到 $i$ 的边。

- $dp[i][0][1] = \min(dp[i - 1][0][0], dp[i - 1][0][1] + b[i - 1])$，若上一个点和当前点颜色相同，则断掉 $i - 1$ 到 $i$ 的边。

- $dp[i][1][0] = \min(dp[i - 1][1][0] + b[i - 1], dp[i - 1][1][1]) + a[i]$，若上一个点和当前点颜色相同，则断掉 $i - 1$ 到 $i$ 的边以及 $0$ 到 $i$ 的边，否则不断掉 $i - 1$ 到 $i$ 的边。

- $dp[i][1][1] = \min(dp[i - 1][1][0], dp[i - 1][1][1] + b[i - 1])$，若上一个点和当前点颜色相同，则断掉 $i - 1$ 到 $i$ 的边。

初始状态：```dp[1][0][1] = dp[1][1][0] = inf, dp[1][0][0] = a[1], dp[1][1][1] = 0```。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long 
#define rint register int 
using namespace std;
inline int read()
{
    rint x = 0, flag = 1, c = getchar();
    while ((c < '0' || c > '9') && c ^ '-') c = getchar();
    c == '-' ? flag = -1 : x = (c ^ 48), c = getchar();
    while (c >= '0' && c <= '9') x = (x << 1) + (x << 3) + (c ^ 48), c = getchar();
    return x * flag;
}
inline void print(rint x, rint flag = 0)
{
    if (x < 0) putchar('-'), x = ~(x - 1);
    if (x > 9) print(x / 10);
    putchar(x % 10 + 48);
    if (flag) flag & 1 ? putchar(' ') : putchar('\n');
}
int n, a[200005], b[200005], dp[200005][2][2];
signed main()
{
    n = read();
    for (rint i = 1; i <= n; ++ i) a[i] = read();
    for (rint i = 1; i <= n; ++ i) b[i] = read();
    dp[1][0][0] = a[1], dp[1][1][1] = 0, dp[1][0][1] = dp[1][1][0] = 8e18;
    for (rint i = 2; i <= n; ++ i)
    {
        dp[i][0][1] = min(dp[i - 1][0][0], dp[i - 1][0][1] + b[i - 1]);
        dp[i][0][0] = min(dp[i - 1][0][0] + b[i - 1], dp[i - 1][0][1]) + a[i];
        dp[i][1][0] = min(dp[i - 1][1][0] + b[i - 1], dp[i - 1][1][1]) + a[i];
        dp[i][1][1] = min(dp[i - 1][1][0], dp[i - 1][1][1] + b[i - 1]);
    }
    print(min({dp[n][1][1] + b[n], dp[n][1][0], dp[n][0][1], dp[n][0][0] + b[n]}));
    return 0;
}
```

---

### 题解 4：abc229F题解

- 作者：lsz_（UID 351310）
- 发布时间：2023-04-01 13:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/01x8lcrc

此题的第一篇题解。。？

> 这题 DP 的思路谁想得到啊

> ——作者

[题目链接（AtCoder 版）](https://atcoder.jp/contests/abc229/tasks/abc229_f)

[题目链接（洛谷版）](https://www.luogu.com.cn/problem/AT_abc229_f)

[更好的阅读体验](https://www.luogu.com.cn/blog/lsz-qwq/solution-at-abc229-f)


### 题目大意

给定一个连通图，每条边都有一个权值，求最小化删掉的边权值之和使图成为一个二分图。

该连通图有 $N+1$ 个点，$2N$ 条边，且点 $0$ 到任何一个非零的点都有一条边。对于 $1<i\leq N$，$i$ 和 $i-1$ 也有一条边，还有一条边就是 $1$ 和 $N$。

请读者结合图（这是样例）自行理解一下：

![](https://img.atcoder.jp/ghi/ded08d4aa13d31bea28b91afe246c790.png)

### 思路

二分图最常见的判断方法就是染色法，这里不多概述，容易想到设点 $0$ 为红色。

（以下简称红色是 $0$，蓝色是 $1$）

接下来因为删边具有关联性，容易想到 DP ~~哪里好想到了~~。

设状态 $f[i][j][k]$ 表示已经处理完了前 $i-1$ 个点，正在处理第 $i$ 个点，其中第 $i$ 个点颜色是 $j$，顶点 $1$ 的颜色是 $k$ 的最小答案。

$f[i]$ 这一维可通过 $f[i-1]$ 推导而来，初始化后面再讲。

需要注意的是，点 $1$ 和 $N$ 之间也有一条边，最后选答案的时候处理一下即可。

复杂度为 $O(N)$。

### 初始化

肯定要先 `memset(f,0x3f,sizeof f)`。

因为 $f$ 的定义问题，只需初始化 `f[1][0][0]` 和 `f[1][1][1]` 即可。

`f[1][0][0]`：那点 $1$ 和点 $0$ 就是同一边，要把他们两个之间的边删掉，代价为 `a[1]`。

`f[1][1][1]`：那点 $1$ 和点 $0$ 就是不为同一边，不用进行修改，故代价为 $0$。

### 代码
```
#include<bits/stdc++.h>
#define LL long long
#define N 200010
using namespace std;
int n,i,j,k,op;
LL ans=0x3f3f3f3f3f3f3f3f;
LL a[N],b[N];
LL f[N][2][2];
int main()
{
	memset(f,0x3f,sizeof f);
	cin>>n;
	for(i=1;i<=n;i++)	cin>>a[i];
	for(i=1;i<=n;i++)	cin>>b[i];
	f[1][0][0]=a[1];
	f[1][1][1]=0;
	for(i=2;i<=n;i++)
		for(j=0;j<=1;j++)
			for(k=0;k<=1;k++)
				for(op=0;op<=1;op++)
					f[i][j][k]=min(f[i][j][k],f[i-1][op][k]+(j==0?a[i]:0)+(j==op?b[i-1]:0));
	for(j=0;j<=1;j++)
		for(k=0;k<=1;k++)
			ans=min(ans,f[n][j][k]+(j==k?b[n]:0));
	cout<<ans;
	return 0;
}
```

---

