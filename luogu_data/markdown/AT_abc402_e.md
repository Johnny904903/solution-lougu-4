# AT_abc402_e [ABC402E] Payment Required

- 难度：提高+/省选−（difficulty=4）
- 标签：状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc402_e

## 题目描述

[problemUrl]: https://atcoder.jp/contests/abc402/tasks/abc402_e

在 30XX 年，某场比赛中每次提交都需要支付费用。

这场比赛共有 $N$ 道题目。第 $i$ 道题目的分值为 $S_i$ 分，每次提交需要支付 $C_i$ 日元。

高桥君在第 $i$ 道题目上提交时，有 $P_i\%$ 的概率能正确解答该题。每次提交能否正确解答与之前的提交结果相互独立。

高桥君当前拥有 $X$ 日元。提交所花费的总金额不能超过 $X$ 日元。

请计算在高桥君采取最优提交策略的情况下，他最终获得的总分的期望值最大值。

注意：
- 高桥君可以根据之前的提交结果决定下一次提交哪道题目
- 同一道题目即使多次正确解答，得分也不会重复计算

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $X$  
> $S_1$ $C_1$ $P_1$  
> $S_2$ $C_2$ $P_2$  
> $\vdots$  
> $S_N$ $C_N$ $P_N$

## 输出格式

输出答案。当输出值与真实值的绝对误差或相对误差不超过 $10^{-6}$ 时，将被判定为正确。

## 样例

### 样例输入 #1

```text
3 2
100 1 50
200 1 20
1000 1 1
```

### 样例输出 #1

```text
95
```

### 样例输入 #2

```text
2 7
100 3 50
100 2 50
```

### 样例输出 #2

```text
125
```

### 样例输入 #3

```text
5 32
500 9 57
300 4 8
300 3 32
300 7 99
100 8 69
```

### 样例输出 #3

```text
953.976967020096
```

### 样例输入 #4

```text
7 78
100 1 100
200 2 90
300 3 80
400 4 60
450 5 50
525 6 30
650 7 1
```

### 样例输出 #4

```text
1976.2441416041121021
```

## 提示

### 约束条件

- $1 \leq N \leq 8$
- $1 \leq S_i \leq 2718$
- $1 \leq C_i \leq X \leq 5000$
- $1 \leq P_i \leq 100$
- 输入中的所有数值均为整数

### 样例解释 1

考虑以下提交策略：
1. 首先提交第 1 题
2. 如果提交正确，则提交第 2 题；否则再次提交第 1 题

这种情况下得分的期望值为 95 分。无法使期望值超过 95 分，因此输出 95。

翻译由 DeepSeek V3 完成

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_abc402_e 题解

- 作者：Roy_2010（UID 1036945）
- 发布时间：2025-04-26 05:31
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/t88suomg

# AT_abc402_e 题解
## 2025.8.26
有修改，完善了状态定义并解释了两种状态设计的不同之处，劳烦管理员再次审核了。

## 前言
关键词：状压，动规，期望。感觉和[奖励关](https://www.luogu.com.cn/problem/P2473)相似。

## 思路
对于这样子的题目，先考虑动态规划，影响决策的因素有剩余的钱数，以及当前通过的题目集合（多次通过一道题不涨分）。\
于是定义 $dp_{i, S}$ 为剩余 $i$ 元钱，当前已经通过的题目集合为 $S$ 的情况下**继续提交一直到结束这段过程**的最大期望得分。

这里注意和 $dp_{i, S}$ 为剩余 $i$ 元钱，当前已经通过的题目集合为 $S$ 的期望得分有一定区别。\
如果采用第二种定义方式不仅无法确定终止状态，而且转移也很难写出，可以在[奖励关](https://www.luogu.com.cn/problem/P2473)一题中再次体会二者的区别。

接下来写出状态转移方程：\
假设我们即将要提交第 $j$ 题。\
第一种情况是刷通过率，即 $j$ 已经通过，所以通过集合 $S$ 不变，得分也不会增加，只是多花了 $c_j$ 元。为 $dp_{i - c_j, S}$。\
第二种情况正常提交，即 $j$ 尚未通过，就有通过或者不通过两种可能。

1. 成功，花 $c_j$ 元，通过集合要并上题目 $j$，同时得到 $s_j$ 分，即 $dp_{i - c_j,S \cup \{j\}} + s_j$。
2. 失败，花 $c_j$ 元，通过集合 $S$ 不变，同时得分不变，即 $dp_{i - c_j,S}$。

所以又因为期望是所有情况贡献的加权平均数（权为概率）。\
所以得到第二种情况的期望为 $P_j \times (dp_{i - c_j,S \cup \{j\}} + s_j) + (1 - P_j) \times dp_{i - c_j,S}$。

那么转移方程是比较简单的：
$$
dp_{i, S} = \max
\left\{
\begin{aligned}
&dp_{i - c_j, S}(j \in S) \\
&P_j \times (dp_{i - c_j,S \cup \{j\}} + s_j) + (1 - P_j) \times dp_{i - c_j,S}(j \notin S)
\end{aligned}
\right.
$$

注：为了表示方便 $P_i$ 在此处指通过概率，是实数，题目中给出为百分数，是整数，注意区分。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N (8)
#define V (5000)
#define ld double

int n, X;
int s[N + 5], c[N + 5], p[N + 5];

ld dp[V + 5][(1 << N) + 5];
// i money left and passed S problem

int main() {
    scanf("%d%d", &n, &X);
    for (int i = 0; i < n; ++i) {
        scanf("%d%d%d", s + i, c + i, p + i);
    }
    for (int i = 1; i <= X; ++i) {
        for (int S = 0; S < (1 << n); ++S) {
            for (int j = 0; j < n; ++j) {
                if (c[j] > i) {
                    continue;
                }
                if (((1 << j) | S) == S) {
                    dp[i][S] = max(dp[i][S], dp[i - c[j]][S]);
                }
                else{
                    dp[i][S] = max(dp[i][S], (0.01 * p[j] * (dp[i - c[j]][S | (1 << j)] + s[j])) + (0.01 * (100 - p[j]) * dp[i - c[j]][S]));
                }

            }
        }
    }
    printf("%0.8lf\n", dp[X][0]);
    return 0;
}

```
时间复杂度：$O(Xn2^n)$。

---

### 题解 2：AT_abc402_e [ABC402E] Payment Required 题解

- 作者：Snow_Fairy（UID 902351）
- 发布时间：2025-05-08 15:15
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/c55hm0lt

### 解题思路
其他所有题解都是 dp，于是就来了一篇记忆化搜索的题解。

我们只需要用二进制存储状态，当 $2^i$ 上为 $1$ 时表示提交过第 $i$ 道题了，$2^i$ 上为 $0$ 时表示没有提交过。我们设这个二进制数为 $f$。

设状态 $dp_{x,f}$ 为还剩 $x$ 块钱，选择状态为 $f$ 时的期望总分。那么我们只需要每次遍历所有题目，然后更新 $x,f$，再通过这些状态取最大值更新 $dp_{x,f}$ 即可。

由于有 $P_i\%$ 的概率通过此题，所以需要再乘上通过或者未通过的概率，因此状态转移方程为 $dp_{x, f} = \max \{P_i\% \times dp_{x - C_i, f_2} + (1 - P_i\%) \times dp_{x - C_i, f}\}$。

CODE：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n, x, s[10], c[10];
long double dp[5010][1000], p[10];
inline long double dfs(int x, int f) {
	if (!x) {
		return 0;
	}
	if (dp[x][f]) {
		return dp[x][f];
	}
	long double ans = 0;
	for (int i = 0; i < n; i++) {
		if (f & (1 << i) || x < c[i]) {
			//遍历过 i 或者钱不够
			continue;
		}
		int now = f | (1 << i);
		long double temp = p[i] * (dfs(x - c[i], now) + s[i]) + (1 - p[i]) * dfs(x - c[i], f);
		ans = max(ans, temp);
	}
	return dp[x][f] = ans;
}
signed main() {
//	ios::sync_with_stdio(false);
//	ios_base::sync_with_stdio(false);
//	cin.tie(0), cout.tie(0);
	cin >> n >> x;
	for (int i = 0; i < n; i++) {
		cin >> s[i] >> c[i] >> p[i];
		p[i] /= 100;
	}
	printf("%7Lf", dfs(x, 0));
	return 0;
}
```

---

### 题解 3：AT_abc402_e [ABC402E] Payment Required 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2025-04-19 21:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/oyf7wh98

[题目传送门](https://www.luogu.com.cn/problem/AT_abc402_e)
## 思路
一道好期望 + 状压 DP 题。

首先看题，一眼期望 DP。再看数据范围，基本就可以确定解法十分暴力（$1 \le n \le 8$）。

设 $dp_{i, j}$ 代表当前已选集合为 $i$，剩下 $j$ 元的**还可以得到**的最大期望分数。

首先，成功的概率为 $p$，失败的概率为 $1 - p$（这里假设 $p = \dfrac{p_i}{100}$，$p_i$ 为题目所给）。

由期望公式 
$$
\begin{aligned}\mathbb{E}[x] = \sum_{i} P(i) \times i \end{aligned}
$$

可得成功的期望得分为 $p \times (dp_{i + 2^k,j-c_k} + s_k)$（$i + 2^k$ 为解出来 $k$ 后的状态），失败的期望得分为 $(1-p) \times dp_{i,j-c_k}$。其中当前状态还没有解出 $k$，且 $c_k \le j$（不然就买不起了）。

这里 $dp_{i + 2^k,j-c_k} + s_k$ 的意思是解出 $k$ 后，钱数少了 $c_k$ 后还能获得的最大期望分数，以及解出 $k$ 所得的分数 $s_k$。而 $dp_{i,j-c_k}$ 的意思是没有解出 $k$，钱数还是少了 $c_k$ 后还能获得的最大期望分数。

那结合以上内容可以得到：
$$
\begin{aligned} dp_{i,j} = \max_{1 \le k \le n}\{p \times (dp_{i + 2^k,j-c_k} + s_k) + (1-p) \times dp_{i,j-c_k}\} \end{aligned}
$$
其中式子里的 $k$ 满足上述条件。

那这样就倒着枚举 $i$，正着枚举 $j$。

边界条件为 $dp_{all, 0} = 0$，其中 $all$ 指将这 $n$ 个问题全部解决的状态。

最终答案 $dp_{0, x}$，即还未做出一道题，也没用钱的期望钱数。

时间复杂度 $\mathcal{O}(n \cdot x \cdot 2^n)$。

注意：下标最好从 $0$ 开始，本题解也默认下标从 $0$ 开始。
## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 11, M = 5005;

int n, x;
int s[N], c[N];
double p[N], dp[(1 << N)][M];

int main()
{
	scanf("%d%d", &n, &x);
	for (int i = 0, P; i < n; i++)
	{
		scanf("%d%d%d", &s[i], &c[i], &P);
		p[i] = P / 100.0; // 提前处理 p
	}
	for (int i = (1 << n) - 1; i >= 0; i--) // 倒序枚举 i！
	{
		for (int j = 1; j <= x; j++) // 正序枚举 j
		{
			for (int k = 0; k < n; k++)
			{
				if ((i & (1 << k)) || c[k] > j) continue; // 判断这种情况是否合法
				dp[i][j] = max(dp[i][j], p[k] * (dp[i + (1 << k)][j - c[k]] + 1.0 * s[k]) + (1 - p[k]) * dp[i][j - c[k]]);
			}
		}
	}
	printf("%.9lf\n", dp[0][x]);
	return 0;
}
```

---

### 题解 4：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：hoko（UID 780372）
- 发布时间：2025-05-07 08:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o0utd8g2

## [题目传送门](https://atcoder.jp/contests/abc402/tasks/abc402_e)

题目描述如下：竞赛共有 $N$ 道题目。第 $i$ 道题目，得分为 $S_i$ 分。每次提交需花费 $Cᵢ$ 日元。高桥君提交第 $i$ 道题目时，有 $Pᵢ\%$ 的概率能解决该题（每次提交结果独立）。即使多次提交同一题，得分不会重复计算。
高桥君有 $X$ 日元，总花费不能超过 $X$ 日元。他可以根据之前的提交结果 动态调整策略。

容易想到这是一道期望 $dp$，但是因为 $n\leq 8$，所以我们还可以用状压 $dp$ 来做。考虑转移方程，定义 $dp_{i,j}$，为现在的情况是 $i$，还剩 $j$ 元时的最大得分。因为 $i$ 是一个二进制数，第 $k$ 为上为 $0$ 时，表示还没做这题，为 $1$ 时表示做了这题。那么转移方程就比较清晰了,见代码：

```cpp
f[i][j]=max(f[i][j],f[i-c[k]][j]*(100-p[k])*1.00/100+(f[i-c[k]][j|(1<<(k-1))]+s[k])*p[k]*1.00/100);
```

我解释一下方程式，$dp_{i-C_k,j}\times (100-P_k)\div100$ 表示做这道题没做对的贡献，另一部分表示做这道题做对的贡献。

代码。


```cpp
#include<bits/stdc++.h>
#define ll long long
#define db double
using namespace std;
const int N=1010101,M=3010;
ll n,m,c[N],s[N],p[N];
db f[5010][310];
int main(){
	scanf("%lld%lld",&n,&m);
	for(int i=1;i<=n;i++)scanf("%lld%lld%lld",&s[i],&c[i],&p[i]);
	for(int i=1;i<=m;i++){
		for(int j=0;j<(1<<n);j++){
			for(int k=1;k<=n;k++){
				if(c[k]<=i&&((j>>(k-1))&1)==0){
					f[i][j]=max(f[i][j],f[i-c[k]][j]*(100-p[k])*1.00/100+(f[i-c[k]][j|(1<<(k-1))]+s[k])*p[k]*1.00/100);
				}
			}
		}
	}
	printf("%0.10lf",f[m][0]);
}
```

---

### 题解 5：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：Htf2014（UID 1014715）
- 发布时间：2025-04-27 19:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xmn8scyf

这道题可以用动态规划来解。

首先，考虑最粗暴的写法：定义  $dp_{a,b}$ 为到第 $i$ 道问题为止，此时总花费为 $j$ 的最大期望值。

但是，在这种情况下，总体的时间复杂度来到了 $O(n! \times n \times x)$，会超时。该怎么解决这个问题呢？

这时，就可以使用状态压缩。因为问题中 $n$ 的数据范围极小，可以将其压缩成一个 $8$ 位的二进制编码，该位为 $1$ 则代表该编号的问题是否考虑过。这样，时间复杂度为 $O(2^n\times n \times x)$，不会超时。

可以列出状态转移方程为：$dp_{sta,j}=\max(dp_{sta,j},(dp_{pre,j-c_i}+s_i) \times p_i \div 100.0+\max(dp_{sta,j-c_i},dp_{pre,j-c_i}) \times (100.0-p_i) \div 100.0)$。
## 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,x;
int s[10],c[10],p[10];
double dp[256][5001];//记住是 double 类型的。
int main()
{
  cin>>n>>x;
  for(int i=0;i<n;i++)
  {
  	cin>>s[i]>>c[i]>>p[i];//输入。
	}
	for(int sta=0;sta<(1<<n);sta++)
	{
		for(int j=0;j<=x;j++)
		{
			for(int i=0;i<n;i++)
			{
				if(j<c[i]) continue;
				if(sta>>i&1)
				{
					int pre=sta^(1<<i);
					dp[sta][j]=max(dp[sta][j],(dp[pre][j-c[i]]+s[i])*p[i]/100.0+max(dp[sta][j-c[i]],dp[pre][j-c[i]])*(100.0-p[i])/100.0);//进行状态转移。
				}
			}
		}
	}
	printf("%.7lf",dp[(1<<n)-1][x]);//输出。
  return 0;
}

```

---

### 题解 6：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-04-28 23:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ipdg9q5q

## 思路

看到 $N$ 只有 $8$，就知道要用状压 DP ~~但我没看数据范围，看到“期望值”就放弃了~~。

定义 $dp_{i,j}$ 为花费 $i$ 日元，解决题目的集合为 $j$ 时的期望得分。

先初始化 $dp_{i,\empty}$ 为 $0$。

对于某道未通过的题目 $k$，我们尝试提交它，然后有两种情况：

- 通过了：概率为 $P_k\%$，花费了 $C_k$ 日元，获得了 $S_k$ 分，通过状态发生了改变（新通过了题目 $k$）。
- 没通过：概率为 $1 - P_k\%$，花费了 $C_k$ 日元，获得了 $0$ 分，通过状态没发生改变。

则状态转移方程为：

$$
dp_{i,j}  =\max(P_k \times dp_{i-C_k,j-k} + S_k , (1-P_k) \times dp_{i-C_k,j})
$$

我们所求的答案为 $dp_{X,[1,N]}$。

## 代码

```cpp
#include<iostream>
#include<iomanip>
using namespace std;

int s[10],c[10],p[10];
double dp[5100][1100];

int main(){
	int n,m;
	cin>>n>>m;
	for(int i = 0; i < n; i++){
		cin>>s[i]>>c[i]>>p[i];
	}
	double t;
	for(int i = 1; i <= m; i++){
		for(int j = 0; j < (1<<n); j++){
			for(int k = 0; k < n; k++){
				if(((1<<k)&j)==0 || c[k]>i){
					continue;
				}
				t = p[k]/100.0;
				dp[i][j] = max(dp[i][j],t*(dp[i-c[k]][j-(1<<k)]+s[k])+(1-t)*dp[i-c[k]][j]);
			}
		}
	}
	cout<<fixed<<setprecision(8)<<dp[m][(1<<n)-1];
	return 0;
}
```

---

### 题解 7：abc402_e

- 作者：lkjzyd20（UID 661638）
- 发布时间：2025-04-19 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n12h442f

## 简要题意
有 $N$ 道题，每道题 $i$ 有分数 $S_i$、提交费用 $C_i$、一次提交成功概率 $P_i\%$。选手有预算 $X$，每次提交可根据之前的结果动态调整，重复做同一道题不会额外增加分数。目标是在预算不超限的情况下，使得总得分的期望最大化。


## 思路

设 $dp(i,j)$ 表示在已花费 $i$，已解决的问题集合为 $j$ 时的最大期望得分，我们考虑每个尚未解决的问题 $k$。如果提交问题 $k$ 的费用 $C_k$ 没有超过剩余预算 $X - i$，我们就可以计算提交问题 $k$ 的期望得分：

   - 成功的概率为 $P_k$，获得得分 $S_k$，状态为 $dp(i + C_k,j |(1 << k))$。
   - 失败的概率为 $1 - P_k$，得分不变，状态为 $dp(i + C_k,j)$。

因此，状态转移方程为：

$$
dp(i,j) = \max (P_k \times (S_k + dp(i + C_k,j |(1 << k))) + (1 - P_k)\times dp(i + C_k,j) )
$$
## 代码
```cpp
#include<bits/stdc++.h>
#define rep(i,l,r) for(int i=l;i<=r;++i)
#define per(i,r,l) for(int i=r;i>=l;--i)
using namespace std;
int n,x;
int S[10],C[10];
long double dp[6000][1<<10],P[10];
int main(){
    cin>>n>>x;
    rep(i,0,n-1)cin>>S[i]>>C[i]>>P[i],P[i]/=100.0;
    per(i,x,0){
        rep(j,0,(1<<n)-1){
            rep(k,0,n-1){
                if(!(j>>k&1)&&C[k]<=x-i){
                    dp[i][j]=max(dp[i][j],P[k]*(S[k]+dp[i+C[k]][j|1<<k])+(1.0-P[k])*dp[i+C[k]][j]);
                }
            }
        }
    }
    printf("%.16Lf",dp[0][0]);
}

```

## 最后的解释

为什么是倒序遍历？？？

因为状态转移是从高费用到低费用，所以我们要确保在计算 $dp(i,j)$ 时，所需的前面状态已经被计算过。

---

### 题解 8：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：ACQian（UID 754437）
- 发布时间：2025-04-26 15:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8ry16qm0

# [ABC402E] Payment Required 题解

## 前言
本题在赛时没有解决，一直以为贪心是正解，尝试了许多次依然无法做对。想不到这题没有一个固定的策略，动态规划才是正解。   
参考了 [AtCoder官方题解](https://atcoder.jp/contests/abc402/editorial/12764) 完成了本题，但是做法上也略有不同。故在此分享一下我的解法，仅供参考。

## 题意翻译与简述
竞赛有 $N$ 个问题。问题 $i$ 有 $S_i$ 分，每次提交需花费 $C_i$ 元，解决概率为 $P_i\%$。（每次提交都是独立的概率事件）   
求花费 $X$ 元解决问题的总分的最大期望值。（可以根据提交结果决定下一次提交）

## 思路
本题通过几次尝试后就可以发现想要获得最大期望值并没有一个固定的策略，故使用动态规划。

考虑到 $1\le N\le 8$，采用状态压缩进行求解。   
设定状态为 $dp_{T,x}$，表示**在问题集合 $T$ 中**花费 $x$ 元所获得的总分的最大期望值。  
转移考虑提交第 $i(i\in T)$ 道题是否通过两种情况对 $dp_{T,x}$ 的影响。得到如下的转移公式
$$ dp_{T,x} = \max{(dp_{T\setminus i,x - C_i}+S_i)\times p_i + dp_{T,x-C_i}\times(1-p_i)}$$
注：此处的 $p_i$ 表示第 $i$ 题通过的概率，$p_i=\frac{P_i}{100}$。

答案记为 $\max{dp_{U,j}}(U=\{i|i\le N\},j\le X)$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 10,maxm = 1030,maxx = 5000 + 10;
int n,x;
double ans;
double dp[maxm][maxx];
bool calc[maxm][maxx];
struct node{
    int cost,score;
    double percent;
}problem[maxn];

int main(){
    scanf("%d %d",&n,&x);
    for(int i = 1;i <= n;i ++){
        int p;
        scanf("%d %d %d",&problem[i].score,&problem[i].cost,&p);
        problem[i].percent = p / 100.0;
    }
    for(int j = 1;j <= x;j ++){
        calc[0][j] = true;
    }
    for(int i = 0;i < (1 << n);i ++){
        for(int j = 1;j <= x;j ++){
            for(int k = 1;k <= n;k ++){
                if(i & (1 << (k - 1)) && j >= problem[k].cost){
                    double val = (dp[i ^ (1 << (k - 1))][j - problem[k].cost] + problem[k].score) * problem[k].percent + dp[i][j - problem[k].cost] * (1 - problem[k].percent);
                    dp[i][j] = max(dp[i][j],val);
                }
            }
        }
    }
    for(int j = 1;j <= x;j ++){
        ans = max(ans,dp[(1 << n) - 1][j]);
    }
    printf("%.6lf",ans);
    return 0;
}
```

------------
这是本人写的第一篇题解，请管理员审核通过，大家多多支持QAQ。

---

### 题解 9：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-04-19 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r5qmu15j

## AT_abc402_e [ABC402E] 需要交钱 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc402_e)

### 题目大意

某个比赛交题就要付款。这个比赛 $N$ 个问题，第 $i$ 题 $S_i$ 分，提交要 $C_i$ 块钱。

提交第 $i$ 题时，做出来的概率是 $\frac{P_i}{100}$。每次提交的结果都与其他结果无关，可以在看到上一次提交的结果后再决定下一次提交哪个问题，多次解决同一个问题与一次解决同一个问题的得分相同。

有 $X$ 块钱，不能有任何会导致总支出超过 $X$ 的方案。问最大化总分时总分的期望值。

$N \leq 8$，$S_i \leq 2718$，$C_i \leq X \leq 5000$。

### 思路及实现

发现 $N \le 8$ 很小，甚至 $2^8 \times 5000$ 都在时空范围内。所以考虑包含 $2^N$ 的解法。

显然，这题可以通过从一题也不交开始 DFS，选择一题提交并随机，最后汇总取平均，但是显然复杂度不足以得出精确的答案。

发现一题过了之后没必要再次提交，所以可以减少一定常数，但是仍然不够。考虑把 DFS 优化成 DP，时间复杂度 $O(2^N \times X \times N)$，空间复杂度 $O(2^N \times X)$，均可以接受。

因为一题过了就不会再次提交，所以定义整数 $mask < 2^N$ 的每个二进制位表示这个状态下某一题是否通过。状态定义为 `dp[mask][x]`，表示在已解决 $mask$ 对应的问题且剩余 $x$ 钱时的最大期望总分。

最终答案肯定是一道题也没过，基础状态则是当 $x = 0$ 时，无法进行任何提交，此时总分即为每个 $mask$ 对应题目的分数和。

接下来考虑状态转移方程。对于 `dp[mask][x]`，考虑那些状态可以到这个状态。枚举 $1 \le i \le N$ 表示接下来要提交的题目。如果 $mask \operatorname{and} 2^{i - 1} = 1$ 说明本题做过，不能再交；如果 $x < C[i]$，说明没钱交题，也不能做了。

然后新状态的 $nmask \gets mask \operatorname{or}  2^{i - 1}$，$nx \gets x - C[i]$，考虑 `dp[mask][x]` 如何用现有的数字表达出来。

有 $P_i \%$ 的概率，花钱有效果，`dp[mask][x] = dp[nmask][nx] + S[i]`；有 $1 - P_i \%$ 的概率，花钱不办事，`dp[mask][x] = dp[mask][nx]`。由此，取数学期望即可得到此时选择 $i$ 的答案，取各个 $i$ 的最大者即可。

答案就是 `dp[0][X]`，输出即可，原题未说明保留精度，故留到十五位。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
int N, X, S[10], C[10], P[10];
double sum[260], dp[260][5005];
int main()
{
    scanf("%d%d", &N, &X);
    for (int i = 1; i <= N; i++)
    	scanf("%d%d%d", &S[i], &C[i], &P[i]);
    for (int mask = 0; mask < (1 << N); mask++)
    	for (int i = 1; i <= N; i++)
    		if (mask & (1 << (i - 1)))
				sum[mask] += S[i];
	for (int mask = 0; mask < (1 << N); mask++)
		dp[mask][0] = sum[mask];
    for (int x = 1; x <= X; x++)
	{
        for (int mask = 0; mask < (1 << N); mask++)
		{
            double ans = sum[mask], res;
            for (int i = 1; i <= N; i++)
			{
                if (mask & (1 << (i - 1)) || C[i] > x) continue;
                int nm = mask | (1 << (i - 1)), nx = x - C[i];
                res = P[i] / 100.0 * dp[nm][nx] + (100 - P[i]) / 100.0 * dp[mask][nx];
                ans = max(ans, res);
            }
            dp[mask][x] = ans;
        }
    }
    printf("%.15lf\n", dp[0][X]);
    return 0;
}
```

---

### 题解 10：题解：AT_abc402_e Payment Required

- 作者：dingxiongyue（UID 728614）
- 发布时间：2025-04-21 17:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lz6vb22c

# 题解：AT_abc402_e Payment Required

## Description：
有 $N$ 个问题，一开始有 $X$ 元钱，回答每个问题分别要花费 $C_i$ 元钱，有 $P_i \%$ 的概率答对，若答对会获得 $S_i$ 的分数，求可获得的最大期望分数。

## Analysis：
因为 $N$ 的规模非常小，所以考虑**状压DP**。

定义 $f_{mask,i}$ 为状态为 $mask$，剩余 $i$ 元钱时最终可获得的最大期望分数，则答案即为 $f_{0,X}$，状态转移有：

$$
f_{mask,i} = \max _ {j \notin mask,i - C_j \ge 0} [P_j / 100 \times (S_j + f_{mask \cup j,i - C_j}) + (1 - P_j / 100) \times f_{mask,i - C_j}]
$$

时间复杂度为 $O(NX2^N)$。

## Code：
[AC记录](https://atcoder.jp/contests/abc402/submissions/65081963)
```cpp
#include <iostream>

#define int long long
typedef double db;
const int N = 10, M = 5010;
int n, x;
int s[N], c[N];
int sum[1 << N];
db p[N];
db f[1 << N][M];
inline int read() {
	int x = 0, f = 1;
	char ch = getchar();
	while (!isdigit(ch)) {
		if (ch == '-') f = -1;
		ch = getchar();
	}
	while (isdigit(ch)) {
		x = (x << 1) + (x << 3) + (ch ^ 48);
		ch = getchar();
	}
	return x * f;
}

inline void write(int x) {
	if (x < 0) putchar('-'), x = -x;
	if (x > 9) write(x / 10);
	putchar(x % 10 + '0');
}

signed main() {
	n = read(), x = read();
	for (int i = 0; i < n; i++) 
		s[i] = read(), c[i] = read(), p[i] = read() / 1.0 / 100;
	 for (int t = 0; t <= x; ++t) {
        for (int mask = 0; mask < (1 << n); ++mask) {
            double maxn = 0.0;
            for (int i = 0; i < n; ++i) {
                if (!(mask & (1 << i)) && c[i] <= t) {
                    int _t = t - c[i];
                    int _mask = mask | (1 << i);
                    double tmp = p[i] * (s[i] + f[_mask][_t]) + (1 - p[i]) * f[mask][_t];
                    maxn = std::max(maxn, tmp);
                }
            }
            f[mask][t] = maxn;
        }
    }
	printf("%.8lf\n", f[0][x]);
	return 0;
}
```

---

### 题解 11：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：CuteGirlGC（UID 681755）
- 发布时间：2025-04-27 23:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0dr5736u

小清新状压概率 DP 题。

## Solution

设 $dp_{x, y}$ 为当前状态为 $x$，剩余日币为 $y$ 时的最大期望得分。状态 $x$ 是一个 $8$ 位的二进制数，第 $i$ 位表示第 $i$ 道题目有没有做过。

我们设当前的题目成功概率为 $Y\%$，失败概率为 $N\%$。

我们在枚举题目前枚举一个剩余的日币数量。

然后枚举一个现在没有做过的题目。设当前状态为 $x$，题目为 $i$，则有 $(x\ \&\ 2^i)\not=1$ 时没有做过 $i$。

然后就有一个显而易见的状态方程：

$$dp_{k, x} = \max\limits_{i=0}^{n-1}(Y\% \times (S_i+dp_{k | 2^i, x - C_i}) + N\% \times dp_{k, x - C_i})(x \le  C_i)$$

即为当 $x \le C_i$ 时才能取最大。

### 如何得出状态转移方程？

一道题目我们有两种可能：成功，失败。成功后的得分会变成 $S_i+dp_{k | 2^i, x - C_i}$，而失败后会变成 $dp_{k, x - C_i}$，又因为成功概率，失败慨率分别为 $Y\%,N\%$，就可以得到期望为 $Y\% \times (S_i+dp_{k | 2^i, x - C_i}) + N\% \times dp_{k, x - C_i}$ 。又知道 $x - C_i \le 0$，故有限制条件。

## Code

```cpp
#include <algorithm>
#include <cmath>
#include <cstring>
#include <iostream>
#include <map>
#include <queue>
#include <iomanip>

using namespace std;
using ll = long long;
using pii = pair<ll, ll>;
using db = double;

const ll kMaxN = 5e3 + 1, kD[4][2] = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};

ll n, m, k, x, y, l, r, ans, cnt, a[kMaxN], b[kMaxN], c[kMaxN];
double dp[kMaxN - 2000][kMaxN];

struct Prob {
  int s, c, p;
} p[kMaxN];

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> x;
  for (int i = 0; i < n; i++) {
    cin >> p[i].s >> p[i].c >> p[i].p;

  }
  for (int k = (1 << n) - 1; k >= 0; k--) {
    for (int xx = 0; xx <= x; xx++) {
      double m = 0;
      for (int i = 0; i < n; i++) {
        if (!(k & (1 << i))) {
          if (xx >= p[i].c) {
            double y = p[i].p / 100.0, n = 1 - y;
            m = max(m, y * (p[i].s + dp[k | (1 << i)][xx - p[i].c]) + n * (dp[k][xx - p[i].c]));
          }
        }
      }
      dp[k][xx] = m;
    }
  }
  cout << fixed << setprecision(12) << dp[0][x];
  return 0;
}
```

---

### 题解 12：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：Tairitempest（UID 785784）
- 发布时间：2025-04-27 11:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uxq69ovs

## [ABC402E] Payment Required

$N$ 的范围并不大。考虑到题目的 AC 状态不同会影响到选择的策略，因此要存储每个题目的 AC 状态。

因此我们设计 $dp_{mask,t}$ 为花了 $t$ 元，AC 状态的掩码为 $mask$ 时，在这之后用最优策略能得到的分数。因此对于每个状态，遍历所有可以做的题目，选择期望得到分数最多的状态进行转移，有 $dp_{mask,t}=\max\{dp_{mask,t+c_i}(1-p_i)+p_i(dp_{newmask,t+c_i}+s_i)\}\ (1\leq i\leq n)$，其中 $newmask$ 是 AC 后得到的新掩码。

最后输出 $dp_{0,0}$ 即可。时间复杂度 $O(NX2^N)$。

## [Code](https://atcoder.jp/contests/abc402/submissions/65030307)

---

### 题解 13：题解：AT_abc402_e [ABC402E] Payment Required

- 作者：LittleAcbg（UID 531709）
- 发布时间：2025-04-26 20:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hb3z6b45

注意到 $N\le8$，考虑对题目 AC 情况进行状压。

设计 DP 状态：$f[ptn][j]$ 表示用 $j$ 日元的钱，当前已 AC 题目状态为 $ptn$（二进制压缩状态），使用最优策略得分的期望。容易发现如下转移方程：

$$
f[ptn][j] = \max_{i=0(i\notin ptn)}^{N-1}P_i\%\cdot f[ptn\cup i][j-C_i]+(100\%-P_i\%)\cdot f[ptn][j-C_i]
$$

也就是说，会消耗 $C_i$ 日元，故一定由 $j-C_i$ 转移而来。有 $P_i\%$ 概率通过，此时将 $i$ 添加到状态 $ptn$ 里。有 $100\%-P_i\%$ 概率无法通过，此时状态不变。

Snuke 可以选择做任何一道没有被通过的题目（因为重复做不会得更多分），对它们的期望取最大值即可。

计算答案的时候，一个比较简单粗暴的方法就是对所有 $f[ptn][j]$ 取最大值。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long double ld;
const int N = 8;
const int X = 5009;
int n,x,s[N],c[N],p[N];
ld f[1<<N][X],ans;
int main()
{
	cin >> n >> x;
	for (int i = 0; i < n; ++i) cin >> s[i] >> c[i] >> p[i];
	int nPtn = (1 << n);
	for (int j = 0; j <= x; ++j)
		for (int ptn = 0; ptn < nPtn; ++ptn)
		{
			for (int i = 0; i < n; ++i) if (!(ptn >> i & 1) && j >= c[i])
				f[ptn][j] = max(f[ptn][j], (f[ptn][j - c[i]] * (100 - p[i]) + (f[ptn + (1 << i)][j - c[i]] + s[i]) * p[i]) / 100.); // 转移
			ans = max(ans, f[ptn][j]); // 直接取最大值
		}
	cout << fixed << setprecision(15) << ans << endl;
	return 0;
}
```

---

