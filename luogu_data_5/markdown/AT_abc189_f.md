# AT_abc189_f [ABC189F] Sugoroku2

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc189_f

## 题目描述

高桥君正在玩双六游戏。

这个双六游戏有 $N+1$ 个格子，编号从 $0$ 到 $N$。高桥君从 $0$ 号格子出发，目标是到达 $N$ 号格子。

在这个游戏中，有一个等概率出现 $1$ 到 $M$ 的 $M$ 种结果的轮盘。每一回合，高桥君旋转轮盘，并根据结果前进相应的步数。如果因此到达或越过 $N$ 号格子，则他获胜。

此外，有一些格子是“返回起点”格子，停在这些格子上会被送回 $0$ 号格子。这些格子共有 $K$ 个，分别是 $A_1,\ldots,A_K$ 号格子。

请输出高桥君获胜前，轮盘旋转的期望次数。如果他不可能获胜，请输出 `-1`。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $M$ $K$ $A_1$ $...$ $A_K$

## 输出格式

请输出高桥君获胜前轮盘旋转的期望次数。若与标准答案的绝对误差或相对误差不超过 $10^{-3}$，则视为正确答案。如果他不可能获胜，请输出 `-1`。

## 样例

### 样例输入 #1

```text
2 2 0
```

### 样例输出 #1

```text
1.5000
```

### 样例输入 #2

```text
2 2 1
1
```

### 样例输出 #2

```text
2.0000
```

### 样例输入 #3

```text
100 6 10
11 12 13 14 15 16 17 18 19 20
```

### 样例输出 #3

```text
-1
```

### 样例输入 #4

```text
100000 2 2
2997 92458
```

### 样例输出 #4

```text
201932.2222
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \leq N \leq 10^5$
- $1 \leq M \leq 10^5$
- $0 \leq K \leq 10$
- $0 < A_1 < \ldots < A_K < N$

### 样例解释 1

第一次轮盘若转到 $1$，则需要 $2$ 次，若转到 $2$，则 $1$ 次即可到达终点，因此期望次数为 $1.5$。

### 样例解释 2

轮盘转到 $1$ 时会到达 $1$ 号格子，但该格子为“返回起点”，所以会被送回 $0$ 号格子。因此需要不断旋转轮盘直到第一次转到 $2$，此时即可到达终点。第 $i$ 次首次转到 $2$ 的概率为 $\frac{1}{2^i}$，所以期望次数为 $\sum_{i=1}^{\infty} (i \times \frac{1}{2^i}) = 2$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_abc189_f [ABC189F] Sugoroku2

- 作者：zwenqiyu（UID 1435024）
- 发布时间：2026-04-15 13:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/eak6uedg

首先我们设 $f_i$ 表示从 $i$ 号格子，到游戏胜利的期望投骰子次数的话，就显然有转移方程如下：

$$
f_i = 
\begin{cases} 
0 & i \geq n \\ 
f_0 & i \in A \\ 
1+ \frac{1}{m} \sum_{j=i+1}^{i+m} f_j & \text{others}
\end{cases}
$$

第一种情况是因为 $i \geq n$ 就已经游戏结束了，所以期望为 $0$。

第二种情况是因为踩到特殊格子就直接回到了 $0$ 号格子，所以就等于 $f_0$。

第三种情况是因为我们摇了一次骰子之后，有 $\frac{1}{m}$ 的概率摇到 $i+1$ 到 $i+m$ 的其中一个。

答案就是 $f_0$。

但是，我们发现这个转移方程左边有我们要求的 $f_0$，右边转移的时候第二种情况又依赖于 $f_0$，所以直接这么做，肯定是做不了的。所以，我们就用一个 trick，设 $f_i = a_i f_0 + b_i$，那么当 $i=0$ 时，就有 $f_0 = a_0 f_0 + b_0$，移项化简之，$f_0 = \frac{b_0}{1-a_0}$，我们的答案就是这个。

显然当 $i$ 是特殊格子时，$a_i = 1$，$b_i = 0$。

那么普通的格子：

$$
f_i = 1 + \frac{1}{m} \sum_{j=i+1}^{i+m} f_j
$$

把 $f_i , f_j$ 换成刚刚的式子：

$$
a_i f_0 + b_i = 1 + \frac{1}{m} \sum_{j=i+1}^{i+m} (a_j f_0 + b_j)
$$

拆开：

$$
a_i f_0 + b_i = \sum_{j=i+1}^{i+m} a_j f_0 + \sum_{j=i+1}^{i+m} b_j + 1
$$

所以：

$$
a_i = \sum_{j=i+1}^{i+m} a_j, \quad b_i = \sum_{j=i+1}^{i+m} b_j + 1
$$

然后用后缀和求这个式子就做完了。

---

### 题解 2：AT-ABC189-F题解

- 作者：allenchoi（UID 298037）
- 发布时间：2022-12-07 08:18
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/8ds7jjim

### 题意：  
有一个人想从 $0$ 号格子走到 $n$ 号格子，每次会从 $[1,m]$ 中随机选一个整数 $x$ ，往前走 $x$ 步（超过了 $n$ 就回到 $n$）。有 $k$ 个特殊的格子，如果在这些格子停下，会自动传送回 $0$ 。求期望步数。  
### 科技：  
期望 DP  
### 思路：  
设第 $i$ 个格子到第 $n$ 个格子的期望步数为 $f_i$ 。  
但是我们会发现，有些点的转移要依靠 $f_0$ ，而我们是从后往前转移的，所以有问题。  
咋搞捏？  
设 $f_i = dp1_i\times f_0+dp2_i$    
考虑转移  
若 $i$ 号格子为特殊格子，那么 $dp1_i=1,dp2_i=0$  
若 $i$ 号格子不是特殊格子：  
下一步可以走到 $i+1$ 号到 $i+m$ 号格子，所以：   
$dp1_i=\frac{1}{m}\sum_{j=i+1}^{i+m}dp1_j$   
$dp2_i=\frac{1}{m}\sum_{j=i+1}^{i+m}dp2_j$  
求和那一坨可以用后缀和。  
最后得到：  
$f_0=dp1_0\times f_0+dp2_0$  
移项得：  
$(1-dp1_0)\times f_0=dp2_0$  
$f_0=\frac{dp2_0}{1-dp1_0}$  
但是要注意，如果 $f_0$ 最后求出来小于 $1$ ，那么就是无解的情况（走到 $n$ 至少一步）  
### 代码：  
```cpp
#include <cstdio>
using namespace std;
int n,m,k,t,a[100010];
double dp1[100010],dp2[100010],h1[100010],h2[100010];
bool flag[100010];
int main()
{
	scanf("%d%d%d",&n,&m,&k);
	for(int i = 1;i <= k;i++)
	{
		scanf("%d",&t);
		flag[t] = true;
	}
	dp1[n] = dp2[n] = 0;
	for(int i = n - 1;i >= 0;i--)
	{
		if(flag[i])
		{
			dp1[i] = 1;
			dp2[i] = 0;
		}
		else
		{
			dp1[i] = (h1[i + 1] - h1[i + m + 1]) * (1.0 / (m * 1.0));
			dp2[i] = (h2[i + 1] - h2[i + m + 1]) * (1.0 / (m * 1.0)) + 1;
		}
		h1[i] = h1[i + 1] + dp1[i];
		h2[i] = h2[i + 1] + dp2[i];
	}
	if(dp1[0] == 1) printf("-1\n");
	else
	{
		double ans = dp2[0] / (1.0 - dp1[0]);
		if(ans < 1) printf("-1\n");
		else printf("%.10lf\n",ans);
	}
	return 0;
}
```

---

### 题解 3：AT_abc189_f

- 作者：cosf（UID 516725）
- 发布时间：2024-11-18 09:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8qm6c6bm

如果我们写一个朴素的方程：

$$
dp_i = \begin{cases}
1 + \frac{1}{M} \times \sum_{j=1}^Mdp_{i + j} & i \not\in A\\
dp_0 & i \in A\\
0 & i \ge N
\end{cases}
$$

显然可以通过 $O(n^3)$ 来消元。~~当然过不了。~~

不过由于我们只用求 $dp_0$，可以借助一些消元的 trick，即将所有的 $dp_i$ 表示为 $U_idp_0 + V_i$ 的形式。

对于所有的 $i \ge N$，有 $U_i = V_i = 0$。对于所有的 $i \in A$，有 $U_i = 1, V_i = 0$。对于其他的，则有：

$$
\begin{aligned}
dp_i &= 1 + \frac{1}{M}\times \sum_{j = 1}^{M}dp_{i + j}\\
&= \left(\frac{1}{M}\sum_{j=1}^MU_{i + j}\right)dp_0 + \left(1 + \frac{1}{M}\sum_{j=1}^MV_{i = j}\right)
\end{aligned}
$$

可见其也能表示为 $U_i \times dp_0 + V_i$ 的形式。递推到 $0$ 之后，如果 $U_i = 1$，则无解，否则为 $\frac{V_i}{1 - U_i}$。

注意精度问题。

[AC 记录](https://atcoder.jp/contests/abc189/submissions/59925816)

---

### 题解 4：题解：AT_abc189_f [ABC189F] Sugoroku2

- 作者：cbcyh（UID 1597658）
- 发布时间：2026-01-02 11:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t1f38l9u

期望 $\texttt{dp}$。
## 题意
有 $N+1$ 个格子，高桥要从 $0$ 走到 $N$。每次随机一个在 $[1,M]$ 中的正整数，并前进这么多格，有些格子会把高桥弹回 $0$ 格子。问高桥到 $N$ 格子的期望步数。
## 思路
这肯定是期望 $\texttt{dp}$。在这个题中，我们的顺序肯定是从后往前。  
令 $f_i$ 表示从 $i$ 到 $n$ 的期望步数。那么有：  
$$
f_i \leftarrow 
\begin{cases}
0 & i \ge N \\
f_0 & i \in A \\
1 + \frac{1}{m} \times \sum_{j=i+1}^{j = i+m}{f_j} & i \notin A
\end{cases}
$$  
这时我们会发现：我们是倒着 $\texttt{dp}$ 的，但是在转移中我们要从 $f_0$ 转移过来，那这样直接的 $\texttt{dp}$ 明显是不行的。  
解决方案是，设 $f_i=v_i \times f_0 + g_i$。那么我们再来看转移，就变成了：  
$$
v_i \leftarrow 
\begin {cases}
0 & i \ge N \\
1 & i \in A \\
\frac{1}{M} \sum_{j=i+1}^{j=i+m} v_j & i \notin A
\end {cases} \\
g_i \leftarrow
\begin {cases}
0 & i \ge N \lor i \in A \\
1+\frac{1}{M} \sum_{j=i+1}^{j=i+m} g_j & i \notin A
\end {cases}
$$  
这样我们可以用后缀和优化 $\texttt{dp}$，解决此题。  
但要注意，$v_0=1$ 时无解。
## 时空复杂度
时间复杂度明显是 $\mathcal{O} (N+M)$ 的。  
空间复杂度看你怎么实现，最高也不会超过 $\mathcal{O} (N+M+K)$。
## 代码实现
[AC link](https://atcoder.jp/contests/abc189/submissions/72140487)
```
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define unll unsigned long long
#define bint __int128
#define set_q priority_queue
#define unmp unordered_map
mt19937_64 mrand((unll) std::chrono::steady_clock::now().time_since_epoch().count());

inline ll in () {
	ll x = 0; bool f = false; char ch = getchar();
	while (ch < '0' || ch > '9') {f |= ch == '-'; ch = getchar();}
	while (ch >= '0' && ch <= '9') {x = x * 10 + ch - '0'; ch = getchar();}
	return f ? -x : x;
}

const ll p = 1000000007, inf = 1ll << 60ll, infless = -(1ll << 60ll);
const double eps = 1e-15;

inline ll quickpow (const ll &a, const ll &n) {
	ll res = 1ll, t = a;
	for (ll y = n; y > 0; y >>= 1) {
		if (y & 1) {
			res *= t;
			res %= p;
		}
		t *= t;
		t %= p;
	}
	return res;
}

const int N = 200100, M = 520;

int test, n, m, k;
double f[N], v[N], g[N], sufv[N], sufg[N];
bool b[N];
ll ans = 0ll;

inline void solve () {
	ans = 0ll;
	//solve clear !
	n = in(), m = in(), k = in();
	for (int i = 1; i <= k; i++) {
		b[in()] = true;
	}
	for (int i = n - 1; i >= 0; i--) {
		if (!b[i]) {
			v[i] = (sufv[i + 1] - sufv[i + m + 1]) / m;
			g[i] = (sufg[i + 1] - sufg[i + m + 1]) / m + 1;
		} else {
			v[i] = 1, g[i] = 0;
		}
		sufv[i] = sufv[i + 1] + v[i];
		sufg[i] = sufg[i + 1] + g[i];
	}
	if (abs(v[0] - 1) < eps) {
		puts("-1");
	} else {
		printf("%.30lf\n", g[0] / (1 - v[0]));
	}
	return;
}

int main() {
	for (test = 1; test--; solve());
	return 0;
}
```

---

### 题解 5：题解：AT_abc189_f [ABC189F] Sugoroku2

- 作者：cmrhhh（UID 572587）
- 发布时间：2025-07-28 16:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8cloh2nx

## [AT_abc189_f [ABC189F] Sugoroku2 - 洛谷](https://www.luogu.com.cn/problem/AT_abc189_f)

$dp_{i}$ 表示位于 $i$ 位置，还要转多少次到终点。

$dp_n=0$ 

可能前进，可能返回起点：
$$
\begin{equation}
\begin{aligned}

dp_i=1&+\sum_{w=1,A_{i+w}\text{不是返回起点格}子}^{M}dp_{i+w}\times \frac{1}{M}\\
      &+\sum_{w=1,A_{i_w}\text{是返回起点格}子}^{M}dp_0\times \frac{1}{M}

\end{aligned}
\end{equation}
$$
其中 $w$ 表示选到的前进步数

一共有 $n+1$ 个柿子和未知数。可以高斯消元吗？复杂度不对。

回想之前做过一个题，里面是类似这样的柿子，我们待定系数法使得柿子里面某些东西可以 $O(n)$ 推出。

在此之前——我的转移柿子有点太鬼畜了。简单点：
$$
\begin{equation}
\begin{aligned}

dp_i= \begin{cases}
\sum_{w=1}^{M}dp_{i+w}\times \frac{1}{M}+1 & \text {if}{\ i\notin A}\\
dp_0 & \text{if}{\ i\in A} \\
0 & \text{i=n}\\
\end{cases}

\end{aligned}
\end{equation}
$$
其中 $A$ 表示“返回起点”格子。

我们正式开始化简。

由于我们的答案是 $dp_0$，我们设 $dp_i=k_i \times dp_0+b_i$

其中 $k_0=1,b_0=0$ 
$$
\begin{equation}
\begin{aligned}

dp_i= \begin{cases}
 \frac{\sum_{w=1}^{M}(k_{i+w}\times dp_0+b_{i+w})}{M}+1 & \text {if}{\ i\notin A}\\
dp_0 & \text{if}{\ i\in A} \\
0 & \text{i=n}\\
\end{cases}

\end{aligned}
\end{equation}
$$
考察当 $i\notin A$: 
$$
\begin{equation}
\begin{aligned}
dp_i&=\frac{dp_0\sum_{w=1}^{M}k_{i+w}+\sum_{w=1}^{M}b_{i+w}}{M}+1\\
&=\frac{\sum_{w=1}^{M}k_{i+w}}{M}dp_0+\frac{\sum_{w=1}^{M}b_{i+w}}{M}+1\\\
&=k_i\times dp_0+b_i
\end{aligned}
\end{equation}
$$
我们发现此时 $k_i=\frac{\sum_{w=1}^{M}k_{i+w}}{M}$ ，$b_i=\frac{\sum_{w=1}^{M}b_{i+w}}{M}+1$

当 $i\in A$ $k_i=1 , b_i =0$ 。

考虑转移的时候突然发现 $i+w\ge n$ 不该对计数产生贡献，此时 $k_{i+w},b_{i+w}$ 计为 $0$

感觉下来就是某些位置上有初值，然后从 $n$ 向 $0$ 推待定系数。

最后可以得到 $dp_0=k_0 \times dp_0 +b_0$ 

注意：这与 $k_0=1,b_0=0$ 并不互斥。但是观看第一个样例，发现我们不该提前赋值。

然后可以开心解出 $dp_0$。除数为零为无解。

---

### 题解 6：题解：AT_abc189_f [ABC189F] Sugoroku2

- 作者：belief_honor_CC（UID 742754）
- 发布时间：2025-07-26 11:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/oha9222m

我第一眼看到这个题，期望 dp 切了。我马上写出转移式子：
$f(i) = \begin{cases}
0&i\ge n\\
f(0)&i\in A\\
\frac{\sum_{j=i+1}^{i+m}f(j)}{m}+1&其余
\end{cases}$

可是我写完式子后马上发现了一个问题，由于我们是从后往前转移的，所以 $f(0)$ 根本没有值，我们去调用它，就有问题了。所以我们考虑换个思路，这是一个常用的小 trick，就是设 $f(i)=a_i\times f(0)+b_i$，同样 $f(0)=a_0\times f(0)+b_0$。当 $a_0=1$ 时，输出`-1`。否则，输出 $\frac{b_0}{1-a_0}$ 即可。现在考虑求 $a$ 和 $b$。

根据上面这个式子，当 $i\in A$ 时，$a_i=1,b_i=0$。否则，我们考虑 $f(i)=\frac{\sum_{j=i+1}^{i+m}f(j)}{m}+1$，即 $a_i\times f(0)+b_i=\frac{\sum_{j=i+1}^{i+m}a_j\times f(0)+\sum_{j=i+1}^{i+m}b_j}{m}+1$，就可以得到 $a_i=\frac{\sum_{j=i+1}^{i+m}a_j}{m},b_i=\frac{\sum_{j=i+1}^{i+m}b_j}{m}+1$。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10;
int n,m,k;
double sa[N],sb[N],a[N],b[N];
bool spc[N];
int main(){
	scanf("%d%d%d",&n,&m,&k);
	for(int i=1,x;i<=k;++i){
		scanf("%d",&x);
		spc[x]=1;
	}
	for(int i=n-1;i>=0;--i){
		if(spc[i]){
			a[i]=1,b[i]=0;
		}
		else{
			a[i]=(sa[i+1]-sa[i+m+1])/m,b[i]=(sb[i+1]-sb[i+m+1])/m+1;
		}
		sa[i]=sa[i+1]+a[i],sb[i]=sb[i+1]+b[i];
	}
	if(fabs(a[0]-1)<=1e-6){
		printf("-1");
	}
	else{
		printf("%.4f",b[0]/(1-a[0]));
	}
}
```
有任何问题，可以在下面评论哦。

---

### 题解 7：题解：AT_abc189_f [ABC189F] Sugoroku2

- 作者：Crazyouth（UID 766339）
- 发布时间：2024-11-18 11:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7rkx22zr

## 分析

我们可以很容易写出这题的 dp 式子，令 $dp_i$ 表示从 $i$ 走到 $n$ 的期望步数，那么：

$$dp_i=\begin{cases}
0 & i\ge n\\
dp_0 & i \in A\\
\frac{\sum_{j=1}^mdp_{i+j}}{m}+1& \text{otherwise}\\
\end{cases}$$

但是由于 $dp_0$ 未知，所以不妨令 $dp_i=a_i\times dp_0+b_i$，此时我们可以很轻松地维护 $a,b$ 并得到关于 $dp_0$ 的方程：$dp_0=a_0\times dp_0+b_0$，则当 $a_0=1$ 时方程无解，输出 `-1`；否则输出 $\frac {b_0} {1-a_0}$。

注意卡精度。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ld long double
const ld eps=1e-10;
ld a[200010],b[200010];
int vis[200010];
ld ldabs(ld x)
{
	return x>0?x:-x;
}
int main()
{
	int n,m,k;
	cin>>n>>m>>k;
	while(k--)
	{
		int x;
		cin>>x;
		vis[x]=1;
	}
	ld suma=0,sumb=0;
	for(int i=n-1;~i;i--)
	{
		if(vis[i]) a[i]=1;
		else a[i]=suma/m,b[i]=sumb/m+1;
		suma+=a[i]-a[i+m];
		sumb+=b[i]-b[i+m];
	}
	if(ldabs(a[0]-1)<eps) cout<<-1;
	else cout<<fixed<<setprecision(4)<<(-b[0]/(a[0]-1));
}

---

### 题解 8：[ABC189F] Sugoroku2 题解

- 作者：#SUSPENDED#（UID 994690）
- 发布时间：2024-06-12 20:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ob8akw0i

期望 dp。

使用动态规划来计算从起点到终点的期望轮数。由于涉及到回到起点的特殊情况，需要考虑两种状态：

- `dp_a[i]`：从位置 $i$ 开始，确定到达终点的期望轮数。

- `dp_b[i]`：从位置 $i$ 开始，不确定到达终点的期望轮数。

dp 状态转移方程：

1. 确定到达终点的期望轮数：\
A. 如果位置 $i$ 是回到起点的，则 `dp_a[i] = 0`。\
B. 否则，`dp_a[i] = 1 + (sum_decided / M)`，其中：
	- $1$ 代表当前一步。
	- `sum_a` 是从位置 $i + 1$ 到 $i + M$ 所有位置的 `dp_a` 之和。
	- $M$ 是骰子的最大值，表示从 $i$ 可以走到 $i + 1$ 到 $i + M$ 中的任意一个位置。

2. 不确定到达终点的期望轮数：\
A. 如果位置 $i$ 是回到起点的，则 `dp_b[i] = 1`，因为需要再走一次才能回到起点。\
B. 否则，`dp_b[i] = sum_b / M`，其中：
	- `sum_b` 是从位置 $i + 1$ 到 $i + M$ 所有位置的 `dp_b` 之和。
	- $M$ 是骰子的最大值，表示从 $i$ 可以走到 $i + 1$ 到 $i + M$ 中的任意一个位置。

如果还不理解，看注释。

```cpp
#include <stdio.h>
#include <vector>
using namespace std;

int main()
{
    int N, M, K;
    scanf("%d %d %d", &N, &M, &K);
    vector<bool> a(N+1, false);
    for (int i = 0; i < K; i++)
	{
        int A;
        scanf("%d", &A);
        a[A] = true;
    }
    // 检查是否可以到达终点，如果任何长度为M的区间都被“回到起点”占据，则不可能到达终点
    if (K >= M)
	{
        for (int i = 1; i + M <= N; i++)
		{
            bool ok = false;
            for (unsigned j = i; j < i + M; j++)
			{
                if (!a[j])
				{
                    ok = true;
                    break;
                }
            }
            if (!ok)
			{
                printf("-1\n");
                return 0;
            }
        }
    }
    // dp_a[i]: 从 i 开始，确定到达终点的期望轮数
    // dp_b[i]: 从 i 开始，不确定到达终点的期望轮数
    vector<double> dp_a(N+1), dp_b(N+1);
    // 终点期望轮数为0
    dp_a[N] = dp_b[N] = 0.0;
    // sum_a: 从 i 开始，确定到达终点的期望轮数之和
    // sum_b: 从 i 开始，不确定到达终点的期望轮数之和
    double sum_a = 0.0, sum_b = 0.0;
    // 逆向递推
    for (int i = N-1; i >= 0; i--)
	{
        // 从 i+1 开始的期望轮数之和
        sum_a += dp_a[i+1];
        // 如果 i + M + 1 < N，则减去 i + M + 1 开始的期望轮数之和
        // 因为从 i 开始，可能直接走到 i + M + 1，不需要经过 i+1 到 i + M 的这些位置
        if (i + M + 1 < N) sum_a -= dp_a[i + M + 1];
        sum_b += dp_b[i+1];
        if (i + M + 1 < N) sum_b -= dp_b[i + M + 1];
        // 如果 i “回到起点”
        if (a[i])
		{
            dp_a[i] = 0.0; // 从 i 开始，确定到达终点的期望轮数为0，因为会回到起点
            dp_b[i] = 1.0; // 从 i 开始，不确定到达终点的期望轮数为1，因为需要再走一次
        }
		else
		{
            // 从 i 开始，确定到达终点的期望轮数为1 + 从 i+1 开始的期望轮数之和的平均值
            dp_a[i] = 1.0 + sum_a/M;
            dp_b[i] = sum_b/M;
        }
    }
    printf("%lf\n", dp_a[0]/(1.0 - dp_b[0]));
    return 0;
}
```

---

