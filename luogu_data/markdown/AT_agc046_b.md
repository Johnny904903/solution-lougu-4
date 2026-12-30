# AT_agc046_b [AGC046B] Extension

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 数学, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc046_b

## 题目描述

有一个纵向 $A$ 行横向 $B$ 列的网格，所有格子初始均为白色。你可以反复进行如下操作：

- 设当前网格为纵向 $a$ 行横向 $b$ 列。你可以选择增加一行或一列。
  - 如果选择增加一行，则在网格顶部增加 $1$ 行，网格变为纵向 $a+1$ 行横向 $b$ 列。
  - 如果选择增加一列，则在网格右侧增加 $1$ 列，网格变为纵向 $a$ 行横向 $b+1$ 列。
- 在每次操作中新增加的格子中，恰好有 $1$ 个格子被涂成黑色，其余新格子保持白色。

最终，若网格变为纵向 $C$ 行横向 $D$ 列，求最终网格所有可能的不同涂色方案数，答案对 $998244353$ 取模。

## 输入格式

输入为一行，包含四个整数：

> $A$ $B$ $C$ $D$

## 输出格式

输出最终网格所有可能的不同涂色方案数，对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
1 1 2 2
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2 1 3 4
```

### 样例输出 #2

```text
65
```

### 样例输入 #3

```text
31 41 59 265
```

### 样例输出 #3

```text
387222020
```

## 提示

### 限制条件

- $1 \leq A \leq C \leq 3000$
- $1 \leq B \leq D \leq 3000$
- $A,B,C,D$ 均为整数

### 样例解释 1

除了左下角以外的 $3$ 个格子中，任意 $2$ 个格子被涂成黑色的方案都满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AGC046B

- 作者：MurataHimeko（UID 450290）
- 发布时间：2023-07-07 09:17
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/pgbld0pu

我们先不管去重。

设 $f_{i,j}$ 表示当前有 $i$ 行，$j$ 列时的方案数。

转移时枚举上一步是放行还是放列：

$f_{i,j}= f_{i-1,j}\times j + f_{i,j-1} \times i$

但是发现会算重。

冷静分析一下，会算重的原因是，如果第 $i$ 行染黑的位置在前 $j-1$ 列，第 $j$ 列染黑的位置在前 $i-1$ 行，那么这个状态会被两个转移同时转移到，减去即可。

最终转移式即为：

$f_{i,j}= f_{i-1,j}\times j + f_{i,j-1} \times i - f_{i-1,j-1}\times (i-1)\times (j-1)$

注意一下边界。

总复杂度为 $O(CD)$。

代码：

```cpp
f[x][y] = 1;
    re(i, n) {
        re(j, m) {
            if(i == x && j == y) continue;
            if(i == x) f[i][j] = 1ll * f[i][j-1] * i % mod;
            else if(j == y) f[i][j] = 1ll * f[i-1][j] * j % mod;
            else {
                f[i][j] = (1ll * f[i-1][j] * j % mod + 1ll * f[i][j-1] * i % mod) % mod;
                f[i][j] = (f[i][j] + mod - 1ll * f[i-1][j-1] * (i-1) % mod * (j-1) % mod) % mod;
            }
        }
    }
```

---

### 题解 2：题解 AGC046B 【Extension】

- 作者：jun头吉吉（UID 174304）
- 发布时间：2022-12-24 09:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4hjq2vjf

## 题意
一个 $A$ 行 $B$ 列的网格图，初始是全白的。每次可以执行一下两种操作之一：

- 在顶部加一行，在这一行中选一个点涂黑
- 在右边加一列，在这一列中选一个点涂黑

问最后能得到多少种不同的 $C$ 行 $D$ 列的网格图。

$1\le A\le C\le3000,1\le B\le D\le 3000$

## 题解
考虑每次加一行或者加一列最后就是形如下面这个东西：

![img](https://cdn.luogu.com.cn/upload/image_hosting/mf5cbhmi.png)

考虑一种合法方案的生成方式就是从第 $A+1$ 到第 $C$ 行（从下往上），每行撒一个点，然后形成一个形如阶梯的东西，权值是所有蓝色的柱子的高度积。要求所有撒点方案的权值之和。这个东西是可以dp的。设 $f_{i,j}$ 表示当前到第 $i$ 行阶梯到了第 $j$ 列的权值和（权值就是第 $B+1$ 列到第 $j$ 列的高度积），初始值为  $f_{A,B}=1$，转移是：
$$
\begin{aligned}
&f_{i,j}\leftarrow f_{i-1,k}\times (i-1)^{j-k}\quad (k<j)\\
&f_{i,j}\leftarrow f_{i-1,j}\times j
\end{aligned}
$$
第一种表示这一层阶梯是因为这个点才凸出来的。第二种表示这层阶梯是继承上一层的。

最后答案就是：
$$
\sum_{j=B}^D C^{D-j}f_{C,j}
$$
复杂度 $\mathcal O(BD)$。

## 代码
```cpp
const int N=3e3+10;
int A,B,C,D;mint dp[N][N],ans;
signed main(){
	read(A,B,C,D);dp[A][B]=1;
	for(int i=A+1;i<=C;i++){
		mint sum=0;
		for(int j=B;j<=D;j++){
			sum=sum*(i-1);
			dp[i][j]=sum+dp[i-1][j]*j;
			sum+=dp[i-1][j];
		}
	}
	for(int j=B;j<=D;j++)
		ans+=(mint(C)^(D-j))*dp[C][j];
	writeln(ans.x);
}
```

---

### 题解 3：题解：AT_agc046_b [AGC046B] Extension

- 作者：NoctMote（UID 948249）
- 发布时间：2026-11-26 21:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4z95zbq2

简单 DP 计数题。

考虑令 $dp_{i,j}$ 表示矩阵为 $i$ 行 $j$ 列时有多少种不同的形式。

这里会有转移：

- 添加一行 $dp_{i-1,j}\times j$。
- 添加一列 $dp_{i,j-1}\times i$。
- 这两种会包含重复的，减去重复 $-dp_{i-1,j-1}\times (i-1) \times (j-1)$。

所以总的转移方式就是 $dp_{i-1,j}\times j+dp_{i,j-1}\times i-dp_{i-1,j-1}\times (i-1) \times (j-1) \to dp_{i,j}$。

然后有初始值 $dp_{a,b}=1$。

时间复杂度是 $O(cd)$ 的，可以通过此题。

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3005,mod=998244353;
int dp[N][N];
int a,b,c,d;
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin>>a>>b>>c>>d;
    dp[a][b]=1;
    for(int i=a;i<=c;i++){
        for(int j=b;j<=d;j++){
            if(i==a && j==b)continue;
            int x=dp[i-1][j]*j%mod,y=dp[i][j-1]*i%mod,z=dp[i-1][j-1]*(i-1)%mod*(j-1)%mod;
            dp[i][j]=(x+y+mod-z)%mod;
        }
    }
    cout<<dp[c][d];
    return 0;
}
```
:::

---

### 题解 4：solution - AT_agc046_b

- 作者：littlebug（UID 541634）
- 发布时间：2025-04-04 10:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7ajfv53a

## Solution

显然是 dp。

设 $f_{i,j}$ 为 $i$ 行 $j$ 列的方案数。

如果直接转移，显然会算重。但是注意到当且仅当第 $i$ 行第 $j$ 列都只选了一个点的时候会算重，所以减去这部分即可，也就相当于从 $(i-1,j-1)$ 往两个方向分别扩充一个点，且不能选 $(i,j)$ 这个点（因为如果选了这个点，那么一定在第 $i$ 行或者第 $j$ 列出现了两个点）。

于是得到方程：

$$
f_{i,j} = f_{i-1,j} \times j + f_{i,j-1} 
\times i - f_{i-1,j-1} \times (i-1) \times (j-1)
$$

## Code

```cpp
int a,b,n,m,f[N][N];

signed main()
{
    read(a,b,n,m);

    rep(i,0,a) rep(j,0,b) f[i][j]=1;
    rep(j,b+1,m) f[a][j]=mod_(f[a][j-1]*a);
    rep(i,a+1,n) f[i][b]=mod_(f[i-1][b]*b);
    rep(i,a+1,n) rep(j,b+1,m) f[i][j]=mod_(f[i-1][j]*j+f[i][j-1]*i-mod_(f[i-1][j-1]*(i-1))*(j-1));

    write(f[n][m]);

    return 0;
}
```

---

华风夏韵，洛水天依！

---

### 题解 5：题解：AT_agc046_b [AGC046B] Extension

- 作者：Otomachi_Una_（UID 248400）
- 发布时间：2025-05-27 12:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ny0njh3d

首先考虑如何判断一个染色方式是否合法。

我们倒着来，从 $C\times D$ 的网格开始，不断删掉最外面一行/一列恰有一个黑的行/列，直到剩下了 $A\times B$。容易说明所有能够操作出来的一定可以通过上面的操作完成，而不行的肯定不行。

考虑构建一种染色和操作的一一对应关系。这样我们就从数染色变成了数操作。

我们在上面判断过程中，如果能够删除行一定删除行，否则删除列。那么我们完成了这个一一对应。

考虑什么样的操作列是合法的。首先我们注意到，如果某次删除列之后删除了行。假设删除列之前网格大小是 $X\times Y$，那么这个列包含的唯一黑格子一定是 $(X,Y)$（否则不会改变 $X$ 行的黑格子数量）。其次，如果某次删除了列，那么至少还要再删一个列才能删行。

至此我们容易设计一个 dp。$f_{i,j,0/1}$ 表示当前剩余 $x$ 行 $y$ 列，且最后一个删除列的极长连续段是 $1$ 还是 $0$、$\geq 2$ 的方案数。转移是简单的。

---

