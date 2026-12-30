# AT_joisc2018_c テント  (Tents)

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 组合数学
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2018_c

## 题目描述

#### 译自 [JOISC 2018](https://www.ioi-jp.org/camp/2018/2018-sp-tasks/index.html) Day1 T3「[テント](https://www.ioi-jp.org/camp/2018/2018-sp-tasks/day1/tents.pdf) / [Tents](https://www.ioi-jp.org/camp/2018/2018-sp-tasks/day1/tents-en.pdf)」

JOI 君经营着一座露营地。露营地被划分为 $H$ 行 $W$ 列的矩阵，各行平行于东西方向，而各列平行于南北方向。从北向南数第 $i$ 行和从东向西数第 $j$ 列相交的格子表示为 $(i,j)$。

JOI 君想在格子里搭一些帐篷。每座帐篷必须占据刚好一个格子。没有两座帐篷会占据同一个格子。

每座帐篷在东、南、西、北四个方向之一有一个出入口。帐篷的出入口朝向必须满足以下条件：

- 如果格子 $(i_{1},j)$ 和 $(i_{2},j)(1\le i_{1} < i_{2}\le H,1\le j\le W)$ 上都有帐篷，那么格子 $(i_{1},j)$ 上的帐篷出入口必须朝南，而格子 $(i_{2},j)$ 上的帐篷出入口必须朝北。
- 如果格子 $(i,j_{1})$ 和 $(i,j_{2})(1\le i\le H,1\le j_{1} < j_{2}\le W)$ 上都有帐篷，那么格子 $(i,j_{1})$ 上的帐篷出入口必须朝东，而格子 $(i,j_{2})$ 上的帐篷出入口必须朝西。

JOI 君想知道在露营地上搭起至少一顶帐篷的合法方案数。两种方案被认为是不同的，当且仅当有至少一个格子的状态（即是否存在帐篷或帐篷出入口的朝向）不同。

#### 任务

给出露营地的相关信息，请求出在露营地上搭起至少一顶帐篷的合法方案数，对 $1000000007$ 取模。

## 输入格式

仅一行两个以空格分开的整数 $H$ 和 $W$，表示 JOI 君经营的露营地有 $H$ 行 $W$ 列。

## 输出格式

输出一行，仅一个整数，表示在露营地上搭起至少一顶帐篷的合法方案数对 $1000000007$ 取模的余数。

## 样例

### 样例输入 #1

```text
1 2
```

### 样例输出 #1

```text
9
```

### 样例输入 #2

```text
4 3
```

### 样例输出 #2

```text
3252
```

### 样例输入 #3

```text
100 100
```

### 样例输出 #3

```text
561068619
```

## 提示

#### 【样例 $1$ 解释】

如下图所示，共有 $9$ 种搭帐篷的方式。图中字母 $E,W,S,N$ 分别代表出入口朝向东、西、南、北的帐篷。

![tents.png](https://cdn.vjudge.net.cn/b2a1e2bfed7e685e283536136d012fe6)

#### 【数据范围】

**子任务 1（48 分）** $1\le H, W\le 300$。

**子任务 2（52 分）** $1\le H, W\le 3000
$。

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_joisc2018_c テント  (Tents)

- 作者：wendywan（UID 1357680）
- 发布时间：2025-07-23 21:59
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/agty9wdw

# 题解：AT_joisc2018_c テント (Tents)

[洛谷 link->](https://www.luogu.com.cn/problem/AT_joisc2018_c)

[atlink->](https://atcoder.jp/contests/joisc2018/submit?taskScreenName=joisc2018_c)

知识点：$dp$，组合数学。

~~居然没有输入格式、输出格式、输入输出样例？~~

> #### 数据规模与约定
> 
> - Subtask 1(48 pts): $1 \le n,m \le 300 $。
>   
> - Subtask 2(52 pts): 无特殊限制。
>   
> 
> 对于 $100\%$ 的数据，$1 \le n,m \le 3000 $。

# $\textup{\textmd {Solution}}$

首先，有一个显然的性质：同一行或一列不能有三个字母。

因为如果有大于两个字母，两两成对，必定会有一个字母不满足条件 $2$ 和 $3$。

那么我们一行只有三种情况：不放，放一个，放两个。

考虑 $dp$。

设置状态 $dp_{i, j}$ 表示 $i$ 行 $j$ 列的矩阵方案。

**注意**，此处是任意矩阵，要与前 $i$ 行前 $j$ 列区分开。

容易发现，没有字母不需转移，因为我们是任意的矩阵。

1. 当第 $i$ 行有 $1$ 个字母时，我们有两种情况。分别是同一列已经有字母，与没有，容易得出转移。

$$dp_{i, j} = \begin{cases} dp_{i - 2, j - 1} \times ( i - 1 ) \times j\\dp_{i - 1, j - 1} \times j \times 4 \end{cases}$$
  

2. 当第 $i$ 行有 $2$ 个字母时，有
  
$$dp_{i, j} = dp_{i - 1, j - 2} \times C_{j} ^ 2$$
  

答案：

$$ans = \sum_{i = 1} ^ n \sum_{j = 1} ^ m dp_{i, j} \times C_n^i \times C_m^j$$

初始化：

$$dp_{0, 0} = 1$$

需要注意常数的处理，取模哦。

---

# $\textup{\textmd {Code}}$

代码有注释，请放心食用。


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MOD = 1e9 + 7;
const int MAXN = 3005;
int H, W;
int dp[MAXN][MAXN];//dp[i][j]表示i行j列的矩阵方案
//================
int jc[MAXN], inv[MAXN];
void pre(){
    jc[0] = jc[1] = inv[0] = inv[1] = 1;//初始化
    for( int i = 2; i < MAXN; i ++ ){
        jc[i] = 1LL * jc[i - 1] * i % MOD;
        inv[i] = 1LL * ( MOD - MOD / i ) * inv[MOD % i] % MOD;
    }
    for( int i = 1; i <= MAXN; i ++ ) inv[i] = 1LL * inv[i - 1] * inv[i] % MOD;
}
int c( int a, int b ){
    if( a < b ) return 1;
    if( a < 0 || b < 0 ) return 1;
    return 1LL * jc[a] * inv[b] % MOD * inv[a - b] % MOD;
}
//================（逆元）求组合数
signed main(){
    pre();
    cin >> H >> W;
    dp[0][0] = 1;//初始化
    for( int i = 1; i <= H; i ++ ){
        for( int j = 1; j <= W; j ++ ){
            //1.第i行有1个字母
            if( i >= 2 ) dp[i][j] += dp[i - 2][j - 1] * ( i - 1 ) * j;
            dp[i][j] %= MOD;
            dp[i][j] += dp[i - 1][j - 1] * 4 * j;
            dp[i][j] %= MOD;
            //2.第i行有2个帐篷
            if( j >= 2 ) dp[i][j] += dp[i - 1][j - 2] * c( j, 2 );
            dp[i][j] %= MOD;
        }
    }
    int ans = 0;
    for( int i = 1; i <= H; i ++ )
        for( int j = 1; j <= W; j ++ )
            ans = ( ans + dp[i][j] % MOD * c( H, i ) % MOD * c( W, j ) % MOD ) % MOD;//求出答案
    cout << ans % MOD;
    return 0;
}
```

---

## 放在最后

如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出，我会解答并且修改本题解。

如果您觉得写的还不错，那可以留个赞吗?

QWQ。

感谢阅读。

---

### 题解 2：【0】题解：AT_joisc2018_c テント  (Tents)【动态规划】

- 作者：ExFish（UID 1285208）
- 发布时间：2025-10-10 16:57
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/4c71nvnz

我们有 $n$ 行 $m$ 列的网格，要在上面搭帐篷，每一个帐篷都有方向，要求是任意两个同行、同列的格子必须相对。看到这种题，我们首先感觉是组合计数。所以我们设 $f_{i,j}$ 为 $i$ 行 $j$ 列的合法网格答案。

首先，我们发现状态很少，因为每一行、一列都只能有至多两个字母。当前行要是没有字母，也就是不放，那么是本质就相当于是 $f_{i-1,j}$。

要是当前行有需要新放的 $1$ 个字母，且当前列没有更多字母，那么我们可以随意放一个位置，随意放一个方向，自然就是由 $4jf_{i-1,j-1}$ 转移。要是当前列有更多字母，那么就锁定了方向，且并且这一行不能再选择位置搭帐篷了。所以转移就是 $(i-1)jf_{i-2,j-1}$，也就是这一列的剩余一个帐篷位置乘上其他位置的情况。

否则我们会让这一行放上 $2$ 顶帐篷，这样的情况就很局限了。当前行的另一个帐篷所在列只能有它本身一顶帐篷，自己的那列也同理只有自己一顶帐篷。我们可以在 $j$ 列种任意选择两列，再由 $f_{i-1,j-2}$ 转移，最终转移方程就是 $\frac{j(j-1)}{2}\times f_{i-1,j-2}$。

此外，任意 $\min(i,j)=0$ 的状态都是可行的，初始设为 $1$，但是 $i=0$ 且 $j=0$ 不应当正确，实际计算的时候要减去。最后答案是 $f_{n,m}$，时间复杂度 $\mathcal O(nm)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int P=1e9+7,N=3e3+10;
int n,m;
ll f[N][N];
int main(){
	cin>>n>>m;
	for(int i=0;i<=n;i++)
		f[i][0]=1;
	for(int i=0;i<=m;i++)
		f[0][i]=1;
	for(int i=1;i<=n;i++)for(int j=1;j<=m;j++){
		f[i][j]=f[i-1][j];
		f[i][j]=(f[i][j]+f[i-1][j-1]*4%P*j%P)%P;
		if(i-1)f[i][j]=(f[i][j]+(i-1)*j%P*f[i-2][j-1]%P)%P;
		if(j-1)f[i][j]=(f[i][j]+(j*(j-1)/2)%P*f[i-1][j-2]%P)%P;
	}
	cout<<(f[n][m]-1+P)%P;
	return 0;
}
```

---

### 题解 3：JOISC2018C 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2023-12-06 20:53
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/al7bbx85

# JOISC2018C 题解

[Problem Link](https://www.luogu.com.cn/problem/AT_joisc2018_c)

**题目大意**

> $n\times m$ 的网格上选若干个（至少一个）格子染色并指定上下左右，满足任意两个同行或同列的格子的朝向必须相对。
>
> 数据范围：$n,m\le 3000$。

**思路分析**

设 $dp_{i,j}$ 表示 $i\times j$ 网格上的答案，考虑第 $i$ 行的情况：

- 第 $i$ 行无黑格：从  $dp_{i-1,j}$ 转移。
- 第 $i$ 行有一个黑格，设在第 $x$ 列：
  - 若第 $x$ 列只有一个黑格：那么第 $i$ 行的黑格有 $j$ 种位置和 $4$ 种朝向，从 $4\times j\times dp_{i-1,j-1}$ 转移。
  - 若第 $x$ 列有两个黑格：显然两个黑格相对，那么选定两个黑格的位置后不能选朝向，且同行不能选其他黑格，从 $(i-1)\times j\times dp_{i-2,j}$ 转移。
- 若第 $i$ 行有两个黑格：显然对应两列不能放其他黑格，从 $\dfrac{j(j-1)}2\times dp_{i-1,j-2}$ 转移。

因此得到状态转移方程：
$$
dp_{i,j}=dp_{i-1,j}+4\times j\times dp_{i-1,j-1}+(i-1)\times j\times dp_{i-2,j}+\binom j2\times dp_{i-1,j-2}
$$
时间复杂度 $\mathcal O(nm)$。

**代码呈现**

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=3001,MOD=1e9+7;
int dp[MAXN][MAXN];
signed main() {
	int n,m;
	scanf("%lld%lld",&n,&m);
	for(int i=0;i<=max(n,m);++i) dp[0][i]=dp[i][0]=1;
	for(int i=1;i<=n;++i) for(int j=1;j<=m;++j) {
		dp[i][j]=(dp[i-1][j]+4*j*dp[i-1][j-1])%MOD;
		if(i>1) dp[i][j]=(dp[i][j]+(i-1)*j%MOD*dp[i-2][j-1]%MOD)%MOD;
		if(j>1) dp[i][j]=(dp[i][j]+j*(j-1)/2%MOD*dp[i-1][j-2]%MOD)%MOD;
	}
	printf("%lld\n",(dp[n][m]+MOD-1)%MOD);
	return 0;
}
```

---

### 题解 4：题解：AT_joisc2018_c テント  (Tents)

- 作者：Esucu（UID 998906）
- 发布时间：2025-10-09 22:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vo0mdvu0

题解区好像没有纯组合数的？

每行每列是比较独立的，可以随便调换顺序，这启发我们直接用组合数应该就能数。

由题，每行每列最多两个帐篷，且行列不能共用帐篷，那帐篷就有三种状态：水平相对，竖直相对和孤点（即本行本列都只有这一个帐篷）。

#### 先在相对的两个帐篷中选择一个，考虑这个帐篷所对应的另一个帐篷的位置有几种方案。

这样每行每列最多只有一个，方便考虑。

设**去掉相对的两个帐篷中的其中一个后**共有 $p$ 个帐篷，其中有 $x$ 个欲水平相对，$y$ 个欲竖直相对，剩下 $p-x-y$ 个是孤点。

下面的每个式子都要乘起来。

在 $p$ 个中选出 $x$ 个，再选出 $y$ 个：

$$\dbinom{p}{x}\dbinom{p-x}{y}$$

考虑与水平帐篷相对的那一个帐篷的位置，在剩下的 $m-p$ 列中选 $x$ 列，竖直帐篷同理，也算在这里：

$$\dfrac{(m-p)!}{(m-p-x)!}\times \dfrac{(n-p)!}{(n-p-y)!}$$

每个孤点有 $4$ 种方向可以选：

$$4^{p-x-y}$$

相乘，拆开组合数再重新整理得到：

$$\dfrac{p!\times 4^{p-x-y}}{(p-x-y)!}\dbinom{m-p}{x}\dbinom{n-p}{y}$$

发现后面那个组合数可以范德蒙德卷积，设 $k=x+y$，可化为：

$$\dfrac{p!\times 4^{p-k}}{(p-k)!}\dbinom{m+n-2p}{k}$$

这下就消掉了 $x,y$。

#### 再考虑选取出上文提到的这些帐篷的方案数。

限制就是每行每列至多有一个帐篷。看选取的帐篷在哪些行哪些列，并枚举排列的顺序，方案数：

$$\dbinom{n}{p}\dbinom{m}{p}p!$$

还没完。因为我们在每一对中选取了一个进行计算，但并没有确定是选的哪一个，所以每一种**最终放置**帐篷的方案都会在 $2^k$ 种**选取**帐篷的方案中被算到，也就是被计算了 $2^k$ 次，所以最后还要除以 $2^k$。

整理得最终方案数：

$$n!m!\sum\limits_{p=1}^{\min(n,m)}\sum\limits_{k=0}^{p}\dfrac{\dbinom{n+m-2p}{k}2^{2p-3k}}{(p-k)!(n-p)!(m-p)!}$$

不合法的组合数取 $0$。

### code

```cpp
#include<bits/stdc++.h>
#define int long long
#define add(x,y) (((x+=y)>=mod)&&(x-=mod))
using namespace std;
const int N=6005,mod=1e9+7;
int n,m,s,fac[N],ifac[N],mi[N],imi[N],ans;
int ksm(int x,int y=mod-2){
	int cnt=1;
	while(y){
		if(y&1) cnt=cnt*x%mod;
		x=x*x%mod; y>>=1;
	}
	return cnt;
}
int C(int n,int m){
	if(n<m) return 0;
	return fac[n]*ifac[m]%mod*ifac[n-m]%mod;
}
signed main(){
	scanf("%lld%lld",&n,&m); s=n+m;
	fac[0]=1; for(int i=1;i<=s;i++) fac[i]=fac[i-1]*i%mod;
	ifac[s]=ksm(fac[s]);
	for(int i=s-1;~i;i--) ifac[i]=ifac[i+1]*(i+1)%mod;
	mi[0]=1; for(int i=1;i<=s;i++) mi[i]=mi[i-1]*2%mod;
	imi[s]=ksm(mi[s]);
	for(int i=s-1;~i;i--) imi[i]=imi[i+1]*2%mod;
	for(int p=1;p<=min(n,m);p++)
		for(int k=0;k<=p;k++)
			add(ans,C(n+m-2*p,k)*mi[2*(p-k)]%mod*imi[k]%mod
					*ifac[p-k]%mod*ifac[n-p]%mod*ifac[m-p]%mod);
	printf("%lld",ans*fac[n]%mod*fac[m]%mod);
	return 0;
}

```

---

### 题解 5：题解：AT_joisc2018_c テント  (Tents)

- 作者：EricWan（UID 377873）
- 发布时间：2025-10-06 20:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/huymdqbb

水个题解。

简单 DP。考虑从上到下填帐篷，定义 $dp_{i,j}$ 为若当前矩阵还剩下 $i$ 行没填，$j$ 列没填，其他行和列固定的方案数。初始化 $dp_{n,m}=1$，其余未计算，答案为 $\sum\limits_{i=0}^{m-1}dp_{0,i}$。

可以跳过一行，从 $dp_{i+1,j}$ 转移来，系数是 $1$。

可以在这一行放两个配对帐篷，从 $dp_{i+1,j+2}$ 转移来，系数是 $\binom{j+2}2$。

可以在这一行放一个自由帐篷，从 $dp_{i+1,j+1}$ 转移来，系数是 $4\times j$。

可以放一个帐篷然后在下面的行再选一个配对，从 $dp_{i+2,j+1}$ 转移来，想象我们“抽走”最上面的一行和下面的任选一行，然后再选一个列，因此系数是 $(i+1)\times(j+1)$。

如果上面的东西没想清楚，可能需要花多一些的时间调试，出题人很没素质，给点样例不是太弱就是太大，如果调不出来建议复制题解自己随便手敲一些数对比题解输出和自己的输出。

最终代码并不长。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 1000000007;
int n, m;
unsigned long long dp[3005][3005], ans;
signed main() {
	cin >> n >> m;
	for (int i = 0; i <= n; i++) {
		dp[i][m] = 1;
	}
	for (int i = n - 1; i >= 0; i--) {
		for (int j = m - 1; j >= 0; j--) {
			dp[i][j] += dp[i + 1][j];
			dp[i][j] += dp[i + 1][j + 2] * ((j + 2) * (j + 1) >> 1);
			dp[i][j] += dp[i + 1][j + 1] * ((j + 1) << 2);
			dp[i][j] += dp[i + 2][j + 1] * ((i + 1) * (j + 1));
			dp[i][j] %= mod;
		}
	}
	for (int i = 0; i < m; i++) {
		ans += dp[0][i];
	}
	cout << ans % 1000000007;
	return 0;
}
```

---

### 题解 6：AT_joisc2018_c テント (Tents) 题解

- 作者：_Oblivious_（UID 1673468）
- 发布时间：2025-10-10 18:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rj7pq5d6

不妨设 $n\le m$。

先考虑如果每行每列至多只有一个帐篷的方案数 $ans_0$，那么就是在 $n$ 行里面选出 $i$ 个，这 $i$ 个在 $m$
列里面随便选择，于是有：
$$
ans_0=\sum_i 4^i\binom{n}{i}m^{\underline i}
$$

其中 $m^{\underline i}=\frac{m!}{(m-i)!}$。

然后考虑对于每种方案，在 $i$ 个帐篷中选出 $j$ 个，使得这个帐篷的行或列有两个帐篷。但是这 $j$ 个帐篷每个帐篷又可以选择与这个帐篷处于同一列，或者与这个帐篷处于同一行。我们枚举 $j$ 个帐篷里面有 $k$ 个帐篷与选出的 $i$ 个帐篷处于同一列，剩下的处于同一行，于是我们得到答案：

$$
ans=\sum_i 2^{2i-j}\binom{n}{i}m^{\underline i}\sum_j\binom{i}{j}\sum_k\binom{j}{k}(m-i)^{\underline{k}}(n-i)^{\underline{j-k}}
$$

上面方案数乘上 $2^{-j}$ 是因为一种方案会被统计 $2^j$ 次（对于每个有两个帐篷的行或列都可以选择左上的或者右下的）。

如果你熟知下降幂的二项式定理：

$$
ans=\sum_i 2^{2i-j}\binom{n}{i}m^{\underline i}\sum_j\binom{i}{j}(m+n-2i)^{\underline{j}}
$$

::::info[证明]

我们需要证明：

$$(n+m)^{\underline{k}}=\sum_i\binom{k}{i}n^{\underline{i}}m^{\underline {k-i}}$$

1. 从组合数学角度理解，等式左边表示在 $n+m$ 个元素中选择 $k$ 个的有序方案数，右边表示将 $k$ 个位置中的 $i$ 个给第一个集合，剩下的给第二个集合的方案。求和就是答案。

2. 考虑代数证明：考虑写出 $m^{\underline n}$ 的 EGF $F(x)=\sum^m\limits_{n=0}\binom{m}{n}x^n=(1+x)^m$。

   因此，

   $$\begin{aligned}
   (m+n)^{\underline k}&=[x^k](1+x)^{{n+m}}\\&=[x^k]\left(\sum_{i=0}^\infty \binom{m}{i}x^i\right)\left(\sum_{i=0}^\infty \binom{n}{i}x^i\right)\\
              &=\sum_{j=0}^k\binom{k}{j}m^{\underline {j}}n^{\underline {k-j}}
   \end{aligned}$$

---

### 题解 7：AT_joisc2018_c テント  (Tents)

- 作者：Kingna（UID 411727）
- 发布时间：2025-10-23 11:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nsk85gd7

### AT_joisc2018_c テント (Tents)

定义 $f_{i,j,k}$ 表示前 $i$ 行，有 $j$ 列放了往下指的帐篷但没有往上指的帐篷对应，有 $k$ 列放了帐篷。复杂度 $O(n^3)$。

::::info[代码 $O(n^3)$]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define PII pair<int, int>
#define _for(i, a, b) for (int i = (a); i <= (b); i++)
#define _pfor(i, a, b) for (int i = (a); i >= (b); i--)


const int N = 305, mod = 1e9 + 7;

int n, m, f[N][N][N];

signed main() {
  cin >> n >> m;
  f[0][0][0] = 1;
  _for(i, 0, n - 1) {
    _for(j, 0, m) _for(k, 0, m) {
      f[i + 1][j][k] = (f[i + 1][j][k] + f[i][j][k]) % mod;
      f[i + 1][j + 1][k + 1] = (f[i + 1][j + 1][k + 1] + f[i][j][k] * (m - k) % mod) % mod;
      if (j) f[i + 1][j - 1][k] = (f[i + 1][j - 1][k] + f[i][j][k] * j % mod) % mod;
      f[i + 1][j][k + 1] = (f[i + 1][j][k + 1] + f[i][j][k] * (m - k) * 4 % mod) % mod;
      // 
      if (m - k >= 2) f[i + 1][j][k + 2] = (f[i + 1][j][k + 2] + f[i][j][k] * (m - k) * (m - k - 1) / 2 % mod) % mod;
    }
  }
  int res = 0;
  _for(i, 0, m) res = (res + f[n][0][i]) % mod;
  cout << (res - 1 + mod) % mod << endl;
}
```
::::

我们考虑如果一个行一个列不能再放了之后，直接把它删了。所以定义 $g_{i,j}$ 表示还剩下 $i\times j$ 矩形的没有删，最后输出 $\sum g_{n,i}\times \binom{m}{i}$。复杂度 $O(n^2)$。

::::info[代码 $O(n^2)$]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define PII pair<int, int>
#define _for(i, a, b) for (int i = (a); i <= (b); i++)
#define _pfor(i, a, b) for (int i = (a); i >= (b); i--)


const int N = 3005, mod = 1e9 + 7;

int n, m, f[N][N], C[N][N];

void init() {
  C[0][0] = 1;
  _for(i, 1, N - 5) {
    _for(j, 0, N - 5) {
      C[i][j] = C[i - 1][j];
      if (j) C[i][j] = (C[i][j] + C[i - 1][j - 1]) % mod;
    }
  }
}

signed main() {
  cin >> n >> m; init();
  f[0][0] = 1;
  _for(i, 1, n) {
    _for(j, 0, m) {
      f[i][j] = (f[i][j] + f[i - 1][j]) % mod;
      f[i][j] = (f[i][j] + f[i - 1][j - 1] * j * 4 % mod) % mod;
      f[i][j] = (f[i][j] + f[i - 2][j - 1] * (i - 1) * j % mod) % mod;
      f[i][j] = (f[i][j] + f[i - 1][j - 2] * (j) * (j - 1) / 2 % mod) % mod;
    }
  }
  int res = 0;
  _for(i, 0, m) res = (res + f[n][i] * C[m][i]) % mod;
  cout << (res - 1 + mod) % mod << endl;  
}

::::

---

### 题解 8：AT_joisc2018_c テント  (Tents) 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2025-10-10 09:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t73xgnum

# AT_joisc2018_c テント  (Tents) 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_joisc2018_c)。

怎么全是 DP，来一篇**纯**计数！

## 题意

称一个元素被限制了，当且仅当存在另一个元素在其同一行或同一列。

每个元素只能被限制一次，被限制后只有 $1$ 种状态，否则有 $4$ 种。

求状态总数。

## 思路

发现不被限制当且仅当每行每列有且仅有一个元素，有限制的话再在其它地方加元素。

枚举满足“**每行每列有且仅有一个**”的元素的个数 $i$，再枚举有 $j$ 个元素被限制了。（注意此时元素总数为 $i+j$。）

- 考虑每行每列有且仅有一个的怎么算方案数，显然是 $\binom n i\binom m i i!$。

- 考虑把这些元素占据的 $i\times i$ 个位置拼在一起直接移到左上角，显然是可以这样做的，便于思考。

- 此时考虑一个元素如果被限制了，限制它的那个元素能放在哪？显然是 $(n-i)+(m-i)$。

- 考虑再限制一个元素，由于“**上一个限制别人的元素**”已经选走了一个位置了，又因为这个元素与“**上一个限制别人的元素**”不能互相限制，所以只能有 $(n-i)+(m-i)-1$ 种选法。

- 以此类推，限制 $j$ 个元素，方案数是：

$$\begin{aligned}
&(n+m-2i)(n+m-2i-1)\cdots(n+m-2i-j+1)\\
=&\dfrac{(n+m-2i)!}{(n+m-2i-j)!}=\binom{n+m-2i}{j}j!
\end{aligned}$$

- 1. 没被限制的元素有 $4$ 种状态，所以还要乘 $4^{i-j}$；
  3. 要选择哪些被限制了，还要乘 $\binom i j$；
  4. 然后直接算会算重，因为两个互相限制的元素，会在两个位置分别算一次，这样就多算了一次，因此乘上 $\dfrac1{2^j}$。

做完了，总式子为：

$$\sum_{i=1}^{\min\{n,m\}}\binom n i\binom m i i!\left(\sum_{j=0}^{i}\binom i j \binom{n+m-2i}j j!\times 4^{i-j}\times \dfrac1{2^j}\right)$$

直接做就是 $O(\min\{n,m\}^2)$ 的。

## AC 代码

预处理阶乘和组合数，以及 $4^k$ 和 $\dfrac 1 {2^k}$ 能 $O(\min\{n,m\}^2)$，但是我比较懒，代码是 $O(\min\{n,m\}^2\log)$ 的。

注意组合数要预处理到 $n+m$，因此数组要开两倍。

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
int in()
{
	int k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x<10)putchar(x+'0');
	else out(x/10),putchar(x%10+'0');
}
const int N=6010,mod=1e9+7;
int invf[N],jc[N];
void init(int n)
{
	invf[0]=invf[1]=1,jc[0]=1;
	for(int i=2;i<=n;i++)invf[i]=(mod-mod/i)*invf[mod%i]%mod;
	for(int i=1;i<=n;i++)jc[i]=jc[i-1]*i%mod,invf[i]=invf[i-1]*invf[i]%mod;
}
int C(int n,int m)
{
	if(n<m)return 0;
	return jc[n]*invf[m]%mod*invf[n-m]%mod;
}
int ksm(int a,int b)
{
	int res=1;
	for(;b;a=a*a%mod,b>>=1)if(b&1)res=res*a%mod;
	return res;
}
signed main()
{
	int n=in(),m=in(),ans=0;
	init(n+m);
	for(int i=1;i<=min(n,m);i++)
	{
		int cnt=C(n,i)*C(m,i)%mod*jc[i]%mod;
		int sum=0;
		for(int j=0;j<=i;j++)
			sum=(sum+C(i,j)*C(n-i+m-i,j)%mod*jc[j]%mod*ksm(4,i-j)%mod*ksm(ksm(2,mod-2),j)%mod)%mod;
		ans=(ans+cnt*sum%mod)%mod;
	}
	out(ans);
	return 0;
}
```

~~建议降蓝。~~

---

### 题解 9：题解：AT_joisc2018_c テント  (Tents)

- 作者：_Acheron_（UID 984018）
- 发布时间：2025-10-09 15:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xpj94aiu

水个题解。

一切开始之前先算一个东西：

记 $f_{i,j}$ 表示在 $i$ 行 $j$ 列里的网格放任意个帐篷，每个帐篷出口有 $4$ 个方向，并且任意两个帐篷不在同一行同一列的方案数。

可以 dp。考虑最后一行，可以不放，方案数为 $f_{i-1,j}$，也可以放一个，方案数为 $4jf_{i-1,j-1}$。

初始化 $f_{0,i}=f_{i,0}=1$。

回到正题：

发现所有帐篷只有三种放法：两个同行、两个同列、单独一个（不与其它在同行同列）。

枚举同行个数 $i$，同列个数 $j$，考虑方案数。

首先会有 $\dbinom{n}{i}\dbinom{m}{2i}\dbinom{n-i}{2j}\dbinom{m-2i}{j}$ 这四个显然的系数。

然后相当于选出 $2i$ 列分成 $i$ 组，选出 $2j$ 行分成 $j$ 组，方案数就是多重集组合数 $\dbinom{2i}{2,2\dots}\dbinom{2j}{2,2\dots}$，也就是 $\dfrac{(2i)!(2j)!}{2^{i+j}}$。

最后还有 $n-i-2j$ 行，$m-2i-j$ 列可以任意放，方案数就是 $f_{n-i-2j,m-2i-j}$。

最后别忘了减一，因为不算空。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e3+5;
const int mod=1e9+7;
int n,m,res,pes,des,ans,C[N][N],fac[N],p[N],invp[N],f[N][N];
void init(int n){
	for(int i=0;i<=n;i++){
		C[i][0]=1;
		for(int j=1;j<=i;j++) C[i][j]=(C[i-1][j]+C[i-1][j-1])%mod;
	}
	fac[0]=p[0]=invp[0]=1;
	for(int i=1;i<=n;i++){
		fac[i]=1ll*fac[i-1]*i%mod;
		p[i]=2ll*p[i-1]%mod;
		invp[i]=500000004ll*invp[i-1]%mod;
	}
	for(int i=0;i<=n;i++) f[i][0]=f[0][i]=1;
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) f[i][j]=(f[i-1][j]+4ll*j*f[i-1][j-1]%mod)%mod;
}
int main(){
	scanf("%d%d",&n,&m);
	init(3000);
	for(int i=0;i<=n&&2*i<=m;i++){//枚举一行两个
		res=1ll*C[n][i]*C[m][2*i]%mod*fac[2*i]%mod*invp[i]%mod;
		for(int j=0;2*j<=n-i&&j<=m-2*i;j++){//枚举一列两个 
			pes=1ll*C[n-i][2*j]*C[m-2*i][j]%mod*fac[2*j]%mod*invp[j]%mod;
			des=f[n-i-2*j][m-2*i-j]%mod;
			ans=(ans+1ll*res*pes%mod*des%mod)%mod;
		}
	}
	printf("%d",(ans-1+mod)%mod);
	return 0;
}
```

---

### 题解 10：题解：AT_joisc2018_c テント  (Tents)

- 作者：xxxxxzy（UID 770611）
- 发布时间：2025-10-05 08:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fktb3jko

给一个带点计数风格的做法。

首先观察到最多只有两个数放到一行或者一列，而且一个数不能同时在两个数的行和两个数的列。

考虑枚举有两个数的行数 $i$ 和列数 $j$，首先选择 $2i+2$ 行和 $2j+i$ 列，然后再从 $2i+j$ 行中选择 $2i$ 个数，然后再把 $2i$ 个数分成 $i$ 组。$2j+i$ 同理。那么系数为：

$$
f_{i,j}=\binom{n}{i+2j}\binom{m}{2j+i}\binom{2i+j}{2i}\binom{2j+i}{2j}\binom{2i}{2,...,2}\binom{2j}{2,...,2}
$$

先考虑暴力的 $O(n^3)$ 做法，观察到去掉 $i+2j$ 行和 $2i+j$ 列之后问题变成了在一个长为 $A=n-i-2j$，宽为 $B=m-j-2i$ 的网格内放置若干不同列不同行的帐篷，记方案为 $g_{A,B}$。

枚举物品个数 $k$，那么先从 $A$ 行选 $k$ 行，再从 $B$ 行选 $k$ 列，这 $k$ 列排列方案数是 $k!$，再乘上每个帐篷的四种朝向：

$$
g_{A,B}=\sum_{k=0}^A \binom{A}{k}\binom{B}{k}k!4^k
$$

答案即 $(\displaystyle\sum f_{i,j}g_{n-i-2j,m-2i-j}) - 1$，减一是要减掉一个都不放的方案。

这样 $O(n^3)$ 做完了，考虑优化，感谢 @BreakPlus 教我这东西：

$$
\begin{align*}
g_{A,B}&=\sum_{k=0}^A \binom{A}{k}\binom{B}{k}k!4^k   \\
&=\sum_{k=0}^A (\binom{A-1}{k-1}+\binom{A-1}{k})\binom{B-1}{k-1}\dfrac{B}{k} k!4^k \\
&= 4Bg_{A-1,B-1}+ g_{A-1,B}
\end{align*}
$$

直接递推即可，时间复杂度 $O(n^2)$。

::::info[代码]
```cpp
const i32 N = 3e3 + 5;
i32 n, m;
m64 ans, fac[N * 2], ifac[N * 2], pw[N * 2], f[N][N];
fv init(i32 n) { 
  fac[0] = pw[0] = 1; i32 inv2 = m64(2).inv();
  rep (i, 1, n) fac[i] = fac[i - 1] * i, pw[i] = pw[i - 1] * inv2;
  ifac[n] = fac[n].inv();
  drep (i, n - 1, 0) ifac[i] = ifac[i + 1] * (i + 1);
}
fn m64 C(i32 n, i32 m) {
  if (n < m || n < 0 || m < 0) return 0;
  return fac[n] * ifac[m] * ifac[n - m];
}
fv sol() {
  cin >> n >> m;
  i32 mx = max(n, m);
  init(mx * 2);
  rep (i, 0, mx) f[0][i] = 1;
  rep (i, 1, mx) rep (j, i, mx) {
    f[i][j] = f[i - 1][j] + f[i - 1][j - 1] * 4 * j;
  }
  rep (i, 0, n) {
    rep (j, 0, m) {
      m64 res = C(n, 2 * j + i) * C(m, 2 * i + j) * C(2 * i + j, 2 * i) * C(2 * j + i, 2 * j);
      res *= fac[2 * i] * fac[2 * j];
      res *= pw[i + j];
      i32 A = n - i - 2 * j, B = m - j - 2 * i;
      if (A > B) swap(A, B);
      if (A < 0 || B < 0) break;
      ans += f[A][B] * res;
    }
  }
  cout << ans - 1;
}
```
::::

---

### 题解 11：AT_joisc2018_c テント  (Tents)

- 作者：cosf（UID 516725）
- 发布时间：2024-08-03 14:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sliektz3

考虑大力 dp。

如果某一个点和其他所有的点都不共行或者共列，则这个点有 $4$ 种情况。

除了这些点，若两个点共行或共列，则它们的内容是定好的了，就不需要考虑它们的内容的种类了。

我们令 $f_{i, j}$ 表示在 $i \times j$ 的表格上不含单点地填数，则答案为 $\sum_{k = 0}^{\min\{n, m\}}4^k \times\frac{1}{k}\times A_n^k\times A_m^k \times f_{n - k, m - k}$。

接下来考虑如何转移。

首先，$f_{i, j}$ 必然包含 $f_{i - 1, j}$ 和 $f_{i, j - 1}$ 的情况，由容斥原理，所有的 $f_{i, j}$ 初始值为 $f_{i - 1, j} + f_{i, j - 1} - f_{i - 1, j - 1}$。特别地，若 $i = 0$ 或 $j = 0$，则 $f_{i, j} = 1$。

接下来考虑其他情况。

第一种。

![](https://cdn.luogu.com.cn/upload/image_hosting/yr2t5m6m.png)

如图，如果右下角有棋子，那么蓝色底下或者绿色的右边必然有棋子，否则红棋就是单点。

如果是蓝色的，那么有

$$
f_{i, j} \overset{+}{\gets} (j - 1)f_{i - 1, j - 2}
$$

绿色的则是

$$
f_{i, j} \overset{+}{\gets}(i-1)f_{i - 2, j - 1}
$$

第二种。

如图，右下角没有棋子，则底下的那一行和右边的那一行都必然有棋子，否则会被前面的包含。

![](https://cdn.luogu.com.cn/upload/image_hosting/gpqkmkej.png)

一种方案是选两列和两行，这样有 $5$ 组。对应的方程：

$$
f_{i, j} \overset{+}{\gets} \binom{i - 1}{2}\binom{j - 1}{2} \times 5f_{i - 3, j - 3}
$$

![](https://cdn.luogu.com.cn/upload/image_hosting/150ryci5.png)

另一种方案是选三行（列）和一列（行），这样有三种。对应的方程：

$$
f_{i, j} \overset{+}{\gets} \binom{i - 1}{3}(j - 1) \times 3f_{i - 4, j - 2}\\
f_{i, j} \overset{+}{\gets} \binom{j - 1}{3}(i - 1) \times 3f_{i - 2, j - 4}
$$

大致想想应该是没别的情况了，毕竟过了。

复杂度 $O(nm)$。

```cpp
#include <iostream>
using namespace std;

#define MAXN 3005
#define MOD 1000000007ll

using ll = long long;

ll pow(ll b, ll p, ll m)
{
    ll r = 1;
    while (p)
    {
        if (p & 1)
        {
            r = r * b % m;
        }
        b = b * b % m;
        p >>= 1;
    }
    return r;
}

ll fac[MAXN], inf[MAXN];

ll C(int n, int m)
{
    return fac[n] * inf[m] % MOD * inf[n - m] % MOD;
}

ll f[MAXN][MAXN];

int n, m;

ll k;

int main()
{
    cin >> n >> m ;
    k = 4;
    fac[0] = inf[0] = 1;
    for (int i = 1; i <= max(n, m); i++)
    {
        fac[i] = fac[i - 1] * i % MOD;
        inf[i] = pow(fac[i], MOD - 2, MOD);
    }
    f[0][0] = 1;
    for (int i = 1; i <= n; i++)
    {
        f[i][0] = 1;
    }
    for (int j = 1; j <= m; j++)
    {
        f[0][j] = 1;
    }
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= m; j++)
        {
            f[i][j] = (f[i - 1][j] + f[i][j - 1] - f[i - 1][j - 1] + MOD) % MOD;
            if (i >= 2)
            {
                f[i][j] = (f[i][j] + f[i - 2][j - 1] * (i - 1) % MOD) % MOD;
            }
            if (j >= 2)
            {
                f[i][j] = (f[i][j] + f[i - 1][j - 2] * (j - 1) % MOD) % MOD;
            }
            if (i >= 3 && j >= 3)
            {
                f[i][j] = (f[i][j] + f[i - 3][j - 3] * C(i - 1, 2) % MOD * C(j - 1, 2) % MOD * 5 % MOD) % MOD;
            }
            if (i >= 4 && j >= 2)
            {
                f[i][j] = (f[i][j] + f[i - 4][j - 2] * C(i - 1, 3) % MOD * 3 % MOD * (j - 1) % MOD) % MOD;
            }
            if (i >= 2 && j >= 4)
            {
                f[i][j] = (f[i][j] + f[i - 2][j - 4] * C(j - 1, 3) % MOD * 3 % MOD * (i - 1) % MOD) % MOD;
            }
        }
    }
    ll res = MOD - 1, p = 1;
    for (int i = 0; i <= min(n, m); i++)
    {
        res = (res + C(n, i) * C(m, i) % MOD * fac[i] % MOD * p % MOD * f[n - i][m - i] % MOD) % MOD;
        p = p * k % MOD;
    }
    cout << res << endl;
    return 0;
}

```

---

### 题解 12：一道计数问题

- 作者：_maze（UID 149219）
- 发布时间：2023-09-20 16:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4fvegcxb

> 给你 $H\times W$ 的网格图，你可以在上面放小人并指定方向。但是当一行或者一列有两个小人，他们会把方向转向对方开始中门对狙。求至少放一个小人，且每个小人最多有一个方向限制的方案数。两种方案不同，当且仅当最终图上存在一个位置状态（即是否有小人或小人朝向）不同。

观察到同一行，同一列最多都只能有两个元素，两个元素按照题目要求方向固定。

于是可以考虑以行为一层进行动态规划。设计状态 $f_{i,j}$ 表示第 $i$ 行，状态为 $j$ 的答案。其中 $j$ 实际上是一个 $01$ 串，表示每一列选还是不选，

这样时空双炸，但是我们发现好像方案跟具体是哪些列没有关系，我们只关心列的数量。于是可以设计状态 $f_{i,j,k}$，表示到了第 $i$ 行，有 $j$ 列已经有两个元素，有 $k$ 列拥有一个元素。

发现还是不好跑进时限。考虑最终我们不需要 $k$ 这维状态，我们只需要知道哪些元素是单独享有一行一列的即可。于是设计状态 $f_{i,j}$ 表示当前处于第 $i$ 行，当前还有 $j$ 列空余。现在考虑转移：

1. 在一行放置一个元素，且这个元素最终独自一行一列：$f_{i,j-1}\leftarrow f_{i-1, j}\times j$。
2. 在一行放置两个元素：$f_{i,j-2}\leftarrow f_{i-1, j}\times \tbinom{j}{2}$。
3. 在当前行放置一个元素，且在 $i-1$ 行中选择一行放置同一列上的元素：$f_{i,j-1}\leftarrow f_{i-2, j}\times j\times (i-1)$。
4. 在这一行不放任何元素，直接继承上一层的状态。

然后直接转移即可。时间复杂度 $O(HW)$。

```cpp
  dp[0][w] = 1;
  for (int i = 1; i <= h; ++i) {
    for (int j = 0; j <= w; ++j) {
      dp[i][j] = dp[i][j] + dp[i - 1][j];
      if (j >= 1) {
        dp[i][j - 1] = dp[i][j - 1] + (dp[i - 1][j] * mint(j) * mint(4));
        if (i > 1) dp[i][j - 1] = dp[i][j - 1] + (dp[i - 2][j] * mint(j) * mint(i - 1));
      }
      if (j >= 2) dp[i][j - 2] = dp[i][j - 2] + (dp[i - 1][j] * mint(j) * mint (j - 1) * inv2);
    }
  }
  mint sum = 0;
  for (int i = 0; i < w; ++i) sum = sum + dp[h][i];
  cout << sum() << endl;
```

---

### 题解 13：题解：AT_joisc2018_c テント  (Tents)

- 作者：HeartSmasher（UID 1910678）
- 发布时间：2025-10-10 20:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2iklmc2m

# テント（Tents）

发现你谷没有搬题面，蚌埠住了。

[官方 PDF 题面](https://www2.ioi-jp.org/camp/2018/2018-sp-tasks/day1/tents.pdf)


[loj 翻译](https://loj.ac/p/2833)

## 题意简述

在 $H\times W$ 的矩阵上搭帐篷，要求：

1. 帐篷开口朝向只能为东南西北。
2. 如果同一行有两个帐篷，则西边那个开口要朝东，东边那个开口要朝西。
3. 如果同一列有两个帐篷，则南边那个开口要朝北，北边那个开口要朝南。

求搭帐篷的方案数。（同一个帐篷，开口朝向不同也算不同方案）

## 思路

由后两个要求得，同一行或同一列最多两个帐篷。且下面这种东西是不被允许的：

:::align{center}
![](https://cdn.luogu.com.cn/upload/image_hosting/n3oha4zk.png)

如上图，左边两个帐篷同列，上面两个帐篷同行，而左上角的帐篷无法开两个开口同时配对两个帐篷。
:::

考虑 DP，令 $f_{i,j}$ 表示在一个 $i\times j$ 的矩阵上面**每行每列都有帐篷**的方案数。

考虑在第 $i$ 行不放帐篷：违反了每行每列都有帐篷的规定，放弃考虑这个情况的想法。

考虑放一个帐篷：可以在一个空列转圈圈，方案数 $f_{i-1,j-1}\times4\times j$，或者配对一个帐篷，在前面 $i-1$ 行找一个单独一列的帐篷，然后它们无法转圈圈，方案数 $f_{i-2,j-1}\times(i-1)\times j$。

最后考虑放两个帐篷：在两个空列里面放，方案数 $f_{i-1,j-2}\times\dbinom j2$。


所以得到转移方程：

$$
f_{i,j}=f_{i-1,j-1}\times4\times j+f_{i-2,j-1}\times(i-1)\times j+f_{i-1,j-2}\times\dbinom j2
$$

最后答案：

$$
\sum_{i=1}^H\sum_{j=1}^Wf_{i,j}\times\binom Hi\times\binom Wj
$$

## [AC](https://atcoder.jp/contests/joisc2018/submissions/70002908)Code

```cpp
#include <cstdio>
#include <algorithm>
using namespace std;
typedef long long ll;

const int maxn = 3e3+5, mod = 1e9+7;
ll f[maxn][maxn];
ll fac[maxn],inv[maxn];

ll pow(ll a, ll b) {
	ll re = 1;
	while (b) {
		if (b & 1) re = re*a%mod;
		a = a*a%mod; b >>= 1;
	}
	return re;
}

void init() {
	fac[0] = inv[0] = 1;
	for (int i = 1; i <= 3000; i++) {
		fac[i] = fac[i-1]*i%mod;
		inv[i] = pow(fac[i],mod-2);
	}
}
ll C(ll n, ll m) {
	return fac[n]*inv[m]%mod*inv[n-m]%mod;
}

int main() {
	int n,m; scanf("%d%d",&n,&m);
	f[0][0] = 1; init();
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= m; j++) {
			if (i > 1) f[i][j] = (f[i][j]+f[i-2][j]*(i-1)%mod*j%mod)%mod;
			f[i][j] = (f[i][j]+f[i-1][j-1]*4%mod*j%mod)%mod;
			if (j > 1) f[i][j] = (f[i][j]+f[i-1][j-2]*C(j,2)%mod)%mod;
		}
	ll ans = 0;
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= m; j++)
			ans = (ans+f[i][j]*C(n,i)%mod*C(m,j)%mod)%mod;
	printf("%lld",ans);
	return 0;
}
```

---

