# AT_arc116_d [ARC116D] I Wanna Win The Game

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc116_d

## 题目描述

给定整数 $N$、$M$。请你计算满足以下条件的长度为 $N$ 的整数序列 $A$ 的个数。

- $0 \leq A_i\ (i = 1, 2, \ldots, N)$
- $\sum_{i=1}^{N} A_i = M$
- $A_1$ xor $A_2$ xor $\cdots$ xor $A_N = 0$（这里的 xor 表示按位异或运算）

由于答案可能非常大，请输出答案对 $998244353$ 取模后的结果。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
5 20
```

### 样例输出 #1

```text
475
```

### 样例输入 #2

```text
10 5
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
3141 2718
```

### 样例输出 #3

```text
371899128
```

## 提示

## 限制条件

- 输入均为整数
- $1 \leq N \leq 5000$
- $1 \leq M \leq 5000$

## 样例解释 1

满足条件的数列 $A$，例如如下两种：

- $A = (10, 0, 10, 0, 0)$
- $A = (1, 2, 3, 7, 7)$

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：shiziyu111（UID 615607）
- 发布时间：2025-07-15 20:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/eijaadko

# 题目大意

给你两个数 $n$ 和 $m$，构造一个序列 $a$，求满足以下条件的方案数：

1. $0\le a_i$
2. $\sum_{i=1}^N a_i$
3. $a_1\oplus a_2\oplus a_3\dots=0$

# 分析

我们可以在后两个条件中选 3 号条件入手。

所谓异或，就是在二进制下每一位做不带进位的加法，因此，假如某一位的 $1$ 的个数为偶数，此位异或的结果就是 $0$，反之就是 $1$。例如：当二进制下的 $10$ 与 $11$ 异或时从右往左数第一位是 $0\oplus 1=1$（奇数个 $1$），第二位是 $1 \oplus 1=0$（偶数个 $1$）。

所以，我们可以从每一位入手，不断枚举偶数个 $1$，以求出方案。

有了上述思路后，我们可以令 $f_{i,j}$ 为在第 $i$ 位目前所有数之和为 $j$ 时的方案数。

不难想到，我们通过枚举 $1$ 的个数的方式（下文指 $k$ 个 $1$，$k$ 为偶数）求出 $f_{i,j}$，只需要在 $k \times 2^i\le j$ 的条件下，求出将 $k$ 个 $1$ 进行摆放所能得出的总方案数之和即可。

假如我们将 $k$ 个 $1$ 摆入 $n$ 个数的某一位中，所能产生的方案数就相当于在 $n$ 个物品中选择 $k$ 个的方案数，即 $\binom{n}{k}$，又由于先前有 $f_{i-1,j-k\times2^i}$ 种方案，根据乘法原理，答案即为 $\binom{n}{k} \times f_{i-1,j- k\times2^i}$。

所以推出转移式：

$$f_{i,j}=\sum_{k}^n \binom{n}{k} \times f_{i-1,j- k\times2^i} (k\equiv 0\pmod{2})$$

答案即为 $f_{k,m}$（你可以给 $k$ 取一个较大的数）。
# Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int K=55,N=5005,mod=998244353;
int dp[K][N];
int qpow(int a,int b)
{
	int res=1,base=a;
	while(b)
	{
		if(b%2==1) res=(res*base)%mod;
		base=base*base%mod;
		b/=2; 
	}
	return res;
}
int fact[N];
int Cal(int n,int k) 
{
    if(k>n)
	{
		return 0;
	}
    if(k>n-k)
	{
		k=n-k;
	} 
    return fact[n]*qpow(fact[k]*fact[n-k]%mod,mod-2)%mod;
}
signed main()
{
	fact[0]=1;
	fact[1]=1;
    for (int i=2;i<=5003;i++) 
	{
        fact[i]=fact[i-1]*i%mod;
    }
	int n,m;
	cin>>n>>m;
	
	int kk=0;
	while(pow(2,kk)<=m)
	{
		kk++;
	}
	for(int i=0;i<=min(m,n);i+=2)
	{
		dp[0][i]=Cal(n,i)%mod;;
	}
	for(int i=1;i<=kk;i++)
	{
		for(int j=0;j<=m;j++)
		{
			for(int k=0;k*pow(2,i)<=j;k+=2)
			{
				dp[i][j]+=dp[i-1][(int)(j-k*pow(2,i))]*Cal(n,k);
				dp[i][j]%=mod;
			}
		}
	}
	cout<<dp[k][m];
	return 0;
}
```

---

### 题解 2：[ARC116D] I Wanna Win The Game

- 作者：XXh0919（UID 814145）
- 发布时间：2025-07-15 20:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6jlaha1p

听学长讲了思路~~若干小时~~后突然灵光乍现，写篇题解特此记念。

### 题意

题目描述非常明确，我在此不再赘述。

### 解法

首先看题中的三个约束条件：

1. $a_i\ge0$
2. $\sum^n_{i=1}a_i=m$
3. $\bigoplus^n_{i=1}a_i=0$

考虑 dp。第一个条件可以当作空气，~~就像我一样~~，所以主要还是看第二个条件和第三个条件。看到异或就往二进制想，令 $dp_{i,j}$ 表示当前处理到第 $i$ 个二进制位，当前所拼出的数的和为 $j$ 的总方案数。由于题目要求所有数的异或和为 $0$，所以说每个二进制位上的 $1$ 在这 $n$ 个数中出现的次数为偶数。而当前的数可以用 $2^{i}\times k$ 表示出来，其中 $k$ 表示 $1$ 在这个二进制数中出现的次数（所以 $k$ 为偶数）。所以当前状态的上一个状态就是 $dp_{i-1,j-2^i\times k}$。但是我们无法确定每一个 $1$ 在哪一个二进制位上，~~所以我们继续枚举~~所以我们可以用组合数快速算出这 $k$ 个 $1$ 在不同位置的方案数，为 $\binom{n}{k}$。

画个图，方便理解（其中 $a$ 表示每一个数，$1$ 到 $k$ 表示这些数的二进制位）：

![](https://cdn.luogu.com.cn/upload/image_hosting/nc7xz8w7.png)

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N = 1e4 + 15, mod = 998244353;

int n, m;
ll dp[63][N];
ll fac[N], inv[N];
ll C[N][N];

void init () {
	C[0][0] = 1;
	for (int i = 1; i <= 5000; ++ i) {
		C[i][0] = 1;
		for (int j = 1; j <= i; ++ j) {
			C[i][j] = (C[i - 1][j] + C[i - 1][j - 1]) % mod;
		}
	}
}

int main () {
	init ();
	scanf ("%d%d", &n, &m);
	for (int i = 0; i <= m; i += 2) dp[0][i] = C[n][i];//边界处理
	for (ll i = 1; i <= 20; ++ i) {
		for (ll j = 0; j <= m; ++ j) {
			for (ll k = 0; k <= n; k += 2) {
				ll val = (1 << i) * k;//计算当前位的和
				if (j >= val) 
					dp[i][j] = (dp[i][j] + dp[i - 1][j - val] * C[n][k]) % mod;//转移
				else break;//已经大于总和了就不用跑了，直接下一位
			}
		}
	}
	printf ("%lld\n", dp[20][m]);
	return 0;
}
```

---

### 题解 3：[题解]AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：WaterSun（UID 383395）
- 发布时间：2023-08-22 23:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/gg6fywdb

# 思路

因为题目与二进制有关，考虑往二进制的方向思考。定义 $dp_{i,j}$ 表示在所有的 $n$ 个数中，当前在决策对于每一个数在二进制表示下的第 $i$ 位是 $0$ 还是 $1$，且和为 $j$ 的方案数。

因为异或需要满足对于所有 $a_i$ 表示为二进制后每一位 $1$ 的个数均为偶数。所以在所有数中第 $i$ 位出现 $1$ 的数量必须是偶数。

那么，我们还可以枚举一个 $k$ 表示所有数中第 $i$ 位选 $1$ 的数量，得到状态转移方程：

$$
dp_{i,j} = \sum_{k = 0}^{j \geq k \times 2^i}(dp_{i - 1,j - k \times 2^i} \times \binom{n}{k})
$$

时间复杂度为 $\Theta(m \log^2{m})$。

# code

```cpp
#include <bits/stdc++.h>
#define int long long
#define re register

using namespace std;

const int N = 5010,M = 15,mod = 998244353;
int n,m;
int mul[N],inv[N];
int dp[M + 10][N];

inline int read(){
	int r = 0,w = 1;
	char c = getchar();
	while (c < '0' || c > '9'){
		if (c == '-') w = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9'){
		r = (r << 3) + (r << 1) + (c ^ 48);
		c = getchar();
	}
	return r * w;
}

inline int Add(int a,int b){
	return (a + b) % mod;
}

inline int Sub(int a,int b){
	return ((a - b) % mod + mod) % mod;
}

inline int Mul(int a,int b){
	return a * b % mod;
}

inline int exgcd(int a,int b,int &x,int &y){
	if (!b){
		x = 1;
		y = 0;
		return a;
	}
	int d = exgcd(b,a % b,y,x);
	y = y - a / b * x;
	return d;
}

inline int get_inv(int a,int p){
	int x,y;
	exgcd(a,p,x,y);
	return (x % mod + mod) % mod;
}

inline void init(){
	mul[0] = 1;
	for (re int i = 1;i <= n;i++) mul[i] = Mul(mul[i - 1],i);
	inv[n] = get_inv(mul[n],mod);
	for (re int i = n - 1;~i;i--) inv[i] = Mul(inv[i + 1],(i + 1));
}

inline int C(int n,int m){
	if (n < m) return 0;
	return Mul(mul[n],Mul(inv[m],inv[n - m]));
}

signed main(){
	n = read();
	m = read();
	init();
	for (re int i = 0;i <= m;i += 2) dp[0][i] = C(n,i);
	for (re int i = 1;i <= M;i++){
		for (re int j = 0;j <= m;j++){
			int k = 0;
			while (j >= k * (1ll << i)){
				dp[i][j] = Add(dp[i][j],Mul(dp[i - 1][j - k * (1ll << i)],C(n,k)));
				k += 2;
			}
		}
	}
	printf("%lld",dp[M][m]);
	return 0;
}
```

---

### 题解 4：题解 ARC116D【I Wanna Win The Game】

- 作者：rui_er（UID 122461）
- 发布时间：2023-02-24 17:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/uctkglm3

考虑如何刻画子问题。假如我们知道了最后一位有多少个 $1$，就可以把所有数右移一位，并计算出此时新的目标和。而由于 $\oplus$ 运算每一位的独立性，此时新的目标异或和依然是 $0$。因此，更小的目标和是这一问题的子问题。

基于上述观察，我们设 ${dp}_i$ 表示数列长度为 $n$，元素和为 $i$，元素异或和为 $0$ 的方案数。我们枚举最后一位 $1$ 的个数 $j$，可以得到转移方程：

$$
{dp}_i=
\begin{cases}
0,&2\nmid i\\
\sum\limits_{j=0}^{\min\{n,i\}}[2\mid j]\binom{n}{j}{dp}_{\frac{i-j}{2}},&2\mid i\\
\end{cases}
$$

初始值是 ${dp}_0=1$，答案为 ${dp}_m$。

复杂度 $\mathcal O(n^2)$（$n,m$ 视为同阶）。

```cpp
//By: OIer rui_er
#include <bits/stdc++.h>
#define rep(x,y,z) for(ll x=(y);x<=(z);x++)
#define per(x,y,z) for(ll x=(y);x>=(z);x--)
#define debug(format...) fprintf(stderr, format)
#define fileIO(s) do{freopen(s".in","r",stdin);freopen(s".out","w",stdout);}while(false)
using namespace std;
typedef long long ll;
const ll N = 5e3+5, mod = 998244353;

ll n, m, fac[N], ifac[N], dp[N];
template<typename T> void chkmin(T& x, T y) {if(x > y) x = y;}
template<typename T> void chkmax(T& x, T y) {if(x < y) x = y;}
ll C(ll x, ll y) {
	if(x < 0 || y < 0 || x < y) return 0;
	return fac[x] * ifac[y] % mod * ifac[x-y] % mod;
}

int main() {
	scanf("%lld%lld", &n, &m);
	fac[0] = fac[1] = ifac[0] = ifac[1] = 1;
	rep(i, 2, N-1) {
		fac[i] = fac[i-1] * i % mod;
		ifac[i] = (mod - mod / i) * ifac[mod%i] % mod;
	}
	rep(i, 1, N-1) ifac[i] = ifac[i-1] * ifac[i] % mod;
	dp[0] = 1;
	for(ll i = 2; i <= m; i += 2) {
		for(ll j = 0; j <= min(n, i); j += 2) {
			dp[i] += dp[(i-j)>>1] * C(n, j) % mod;
			dp[i] %= mod;
		}
	}
	printf("%lld\n", dp[m]);
	return 0;
}
```

---

### 题解 5：arc116d || [ARC116D] I Wanna Win The Game

- 作者：AnllAn（UID 556545）
- 发布时间：2025-11-20 20:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v73z9wyx

本篇题解受众为和我一样其它为 B，dp 为 E- 的 OIer。

## 思路
发现前两个约束我们已经见过很多次了，而第三个约束有点小清新，所以我们优先考虑对第三个操作下手。思考异或的性质，找到其中一个性质是每位之间是相互独立的。因此我们可以把它拆位做。这样时间复杂度是 $O(n^2\log m)$ 的了。

### 繁琐版
对第 $k$ 位，令 $dp_{i,j,0/1}$ 表示前 $i$ 个中第 $k$ 位一共用了 $j$ 的开销，它异或起来是 $0/1$ 的答案，最后再加以背包即可。这当然也能过，但很繁琐，还不好调，详情见[代码](https://atcoder.jp/contests/arc116/submissions/71084067)。

### 优化版
发现上面的有很多不必记录的。比如我们都知道它是第 $k$ 位了，所以只需要知道它选了几个，那么 $j$ 和后面的 $0/1$ 都不重要了。甚至如果我们提前钦定在 $n$ 个数中选 $i$ 个这位为 $1$，就可以直接组合数算出来，然后再套背包。

## 代码
```cpp
#include<iostream>
#define mod 998244353
#define int long long
using namespace std;
const int N=5005;
int n,m,ans,jc[N],ini[N],dp[N][N];
int inv(int x,int y=mod-2,int an=1){
	while(y){
		if(y&1) an=an*x%mod;
		x=x*x%mod,y>>=1;
	}
	return an;
}
int C(int x,int y){
	return jc[y]*ini[x]%mod*ini[y-x]%mod;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);jc[0]=ini[0]=1;
	for(int i=1;i<=N-5;i++){
		jc[i]=jc[i-1]*i%mod;
		ini[i]=ini[i-1]*inv(i)%mod;
	}
	cin>>n>>m;
	for(int k=0;k<=13;k++){
		for(int i=0;i<=n;i+=2){
			if((1<<k)*i>m) break;
			int c=(1<<k)*i,s=C(i,n);
			if(!k) dp[k][c]=s;
			else{
				for(int a=0;a+c<=m;a++){
					dp[k][a+c]=(dp[k][a+c]+dp[k-1][a]*s%mod)%mod;
				}
			}
		}
	}
	cout<<dp[13][m];
	return 0;
}
```

---

### 题解 6：题解：AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：Freezyfish（UID 983555）
- 发布时间：2025-07-15 20:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d309a0vs

## 题意
~~翻译很明了吧~~
## 思路
注意到第三个条件：异或和为零，这说明什么？所有数字在二进制下每一位是 1 的数量都必须为偶数！可能有点难理解，画图理解一下：


|位|数字1|数字2|数字3|数字4|
|:-:|:-:|:-:|:-:|:-:|
|2^2|1|0|0|1|
|2^1|0|1|1|0|
|2^0|1|1|0|0|

如图我保证了每一行的 1 的个数为偶，那他们的异或和就为 0 了（没学异或的去学习一下）。

设置状态 $dp_{i,j}$ 表示前 $i$ 位（由小到大）数字和为 $j$ 时的方案数。遍历该位选择的 1 的个数 $k$，那么根据排列组合得此时方案数为 $\binom{n}{k}$，他应该由状态 $dp_{i-1,j-k\times 2^{i}}\times \binom{n}{k}$得来，当然，$k$ 为偶数。
## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5e3+15,mod=998244353;
int n,m;
int dp[15][N],jc[N][N];
signed main()
{
	scanf("%lld%lld",&n,&m);
	for(int i=0; i<=5000;i++) 
	{ 
        jc[i][0]=1;
    }
    for(int i=1;i<=5000;i++) 
	{
        for(int j=1; j<=i;j++)
		{
            jc[i][j]=(jc[i-1][j]%mod+jc[i-1][j-1]%mod)%mod;
        }
    }
    for(int i=0;i<=n;i+=2)
    {
    	dp[0][i]=jc[n][i];
	}
	for(int i=1;i<14;i++)//2^13已经大于5000了
	{
		for(int j=0;j<=m;j+=2)//j+=2小优化：每位上的1的和为偶，那数字和也只能为偶
		{
			for(int k=0;k<=n&&(int)pow(2,i)*k<=j;k+=2)
			{
				dp[i][j]=(dp[i][j]+dp[i-1][j-(int)pow(2,i)*k]*jc[n][k]%mod)%mod;
			}
		}
	}
	printf("%lld\n",dp[13][m]);
	return 0;
}
```

---

### 题解 7：[ARC116D] I Wanna Win The Game

- 作者：2huk（UID 748509）
- 发布时间：2023-12-10 17:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/94k03k23

## Description

给定 $n, m$，问有多少个长度为 $n$ 的序列 $a$ 满足：

- $a_i \ge 0$；
- $\sum_{i = 1}^n a_i = m$；
- $\bigoplus_{i = 1}^n a_i = 0$。

$1 \le n, m \le 5000$。

## Solution

既然 $a_i$ 的异或和为 $0$，那么就代表每一个二进制位都出现过偶数次。

设状态 $f_{i, j}$ 表示只考虑前 $i$ 个二进制位，且总和为 $j$ 的方案数。那么我们考虑枚举有多少个 $a_p$ 的第 $i$ 个二进制位为 $1$。不妨设为 $k$ 个，根据上面说的，$k$ 必须为偶数。

那么显然 $k$ 的贡献为 $f_{i - 1, j - 2^{i - 1}k}$，其中 $2^{i - 1}k$ 表示 $k$ 个第 $i$ 个二进制位的价值和。

然后转移即可。答案显然为 $f_{20, m}$（$\log m \sim 2$）。时间复杂度 $\mathcal O(nm\log m)$。

## Code

[Submission #48359227 - AtCoder Regular Contest 116](https://atcoder.jp/contests/arc116/submissions/48359227)

---

### 题解 8：AT_arc116_d [ARC116D] I Wanna Win The Game 题解

- 作者：菲斯斯夫斯基（UID 347664）
- 发布时间：2023-10-12 17:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5zjy8tcj

## AT_arc116_d [ARC116D] I Wanna Win The Game 题解

果然 AtCoder 还是很擅长出 dp 的，简短的题面但思路却不简单。

题意明了，不再赘述。

异或和还是一个不错的入手方向，异或有两个很重要的性质：

+ $a\oplus a=0$

+ $a\oplus 0=a$

但可惜的是，这题都用不了。

所以只能一位一位用二进制来操作和转移了。

定义 $dp_{i,j}$ 为前 $i$ 位二进制已经处理完，和为 $j$ 的方案数。

考虑怎样转移。

异或和为 $0$，那么每一位二进制出现的次数都为偶数。

所以再枚举一层 $k$，意思是这一位出现的次数为 $k$。

因为当前在操作第 $i$ 位，所以这一位的权值为 $2^i$。出现了 $k$ 次，和就为 $k\times 2^i$。

那么就很好转移了，动态转移方程：

$$\large dp_{i,j}=\sum\limits_{k=0}^{n}[2\mid k]dp_{i-1,j-k\times 2^i}\times\dbinom{n}{k}$$

注意转移时要保证 $j-k\times 2^i\ge0$。

其中 $\dbinom{n}{k}$ 为组合数，意思是在 $n$ 个数中选 $k$ 个有多少种方案，在选择的数中的第 $i$ 位为 $1$。所以还要用逆元来搞，还是比较麻烦的。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5010,mod=998244353;
int n,m;
int dp[50][N],fac[N],inv[N];
int qpow(int x,int y)
{
	int ans=1;
	while(y)
	{
		if(y%2)ans*=x,ans%=mod;
		x*=x,x%=mod,y/=2;
	}
	return ans;
}//快速幂
int C(int x,int y)
{
	return fac[x]*inv[y]%mod*inv[x-y]%mod;
}//求组合数
signed main()
{
	cin>>n>>m;
	fac[0]=inv[0]=1;
	for(int i=1;i<=n;i++)
	{
		fac[i]=fac[i-1]*i%mod;
		inv[i]=qpow(fac[i],mod-2);//求逆元
	}
	for(int j=0;j<=min(m,n);j+=2)
		dp[0][j]=C(n,j);//初始化
	for(int i=1;i<=20;i++)
		for(int j=0;j<=m;j++)
			for(int k=0;k<=n;k+=2)
				if(j-k*(1ll<<i)>=0)dp[i][j]+=dp[i-1][j-k*(1ll<<i)]*C(n,k),dp[i][j]%=mod;//转移，别忘了模
				else break;//小于0直接退出
	cout<<dp[20][m];
	return 0;
}

```

---

### 题解 9：题解：AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：Gold_Dino（UID 422171）
- 发布时间：2025-10-02 17:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1d7kr22d

由于做法比较显然，本篇题解补充一个多项式做法。

考虑异或和为 $0$ 带来的性质，容易想到拆位，进而：每一位的 $1$ 的个数一定是偶数。

我们逐位考虑，对于二进制第 $i$ 位（表示 $2^i$），构造多项式 $F_i(x) = \displaystyle\sum_{j=0}^{n}{n \choose j}x^{2^ij}[j \text{ is even}]$，则答案就等于 $[x^m]\displaystyle\prod_{i=0}^{\left\lfloor\log_2{m}\right\rfloor}F_i(x)$。

使用 atcoder-library 中的 `atcoder/convolution` 库，可以轻松地调用高效多项式卷积，总复杂度 $\mathcal{O}(n\log{m}+m\log^2{m})$。

[提交记录](https://atcoder.jp/contests/arc116/submissions/69782880)。

---

### 题解 10：[ARC116D] I Wanna Win The Game 题解

- 作者：Mingrui_Yang（UID 775936）
- 发布时间：2023-08-20 17:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/doz169x8

## 题意

给定 $n,m$，问有多少个长度为 $n$ 的序列 $a$ 满足：

1. $0\leq a_i$
2. $\sum_{i=1}^n a_i=m$
3. $a_1\bigoplus a_2\bigoplus a_3\cdots =0$

- $1\le n,m\le 5000$

## 思路

> 看见异或，必然想到二进制位。

考虑 DP。

定义 $f_{i, j}$ 表示二进制位从高位到低位的前 $i$ 位已确定且前 $i$ 的和为 $j$ 的总方案数。   

设计状态转移方程：   
因为 $a_1\bigoplus a_2\bigoplus a_3\cdots =0$，所以对于所有的 $a$ 来说，每一位的 $1$ 的个数和一定为偶数。   
在枚举第 $i$ 位时，只需要枚举 $1$ 的个数 $k$，且 $k$ 一定为偶数，这 $k$ 个 $1$ 对总和的贡献为 $k \times 2^{i - 1}$（第 $i$ 二进制位的位权为 $2^{i - 1}$）。

所以状态转移方程为
$$
f_{i, j} = \sum_{l = 0}^{\lfloor \frac{n}{2} \rfloor} f_{i - 1, j - 2l \times 2^{i - 1}} \binom{n}{k}
$$
其中的 $2l$ 即为满足条件的 $k$。   
因为 $k$ 个 $1$ 是从 $n$ 个数的 $n$ 个第 $i$ 位中选出来的，所以乘上组合数 $\binom{n}{k}$。

## CODE

```cpp
#include <bits/stdc++.h>
#define int long long 
#define ADD(a, b) (((a) += (b)) %= Mod)
#define MUL(a, b) (((a) *= (b)) %= Mod) 
using namespace std;
const int N = 5010;
const int Mod = 998244353;
int n, m;
int f[20][N]; // m的二进制位数不会超过19 
int fact[N], infact[N]; // fact[i]表示 i!  infact[i]表示 i!的逆元 
int qmi(int a, int b) {
	int res = 1;
	while (b) {
		if (b & 1) res = res * a % Mod;
		b >>= 1;
		a = a * a % Mod;
	}
	return res;
}
void init() {
	fact[0] = 1;
	for (int i = 1; i < N; i ++ ) fact[i] = fact[i - 1] * i % Mod;
	infact[N - 1] = qmi(fact[N - 1], Mod - 2);
	for (int i = N - 2; i >= 0; i -- ) infact[i] = infact[i + 1] * (i + 1) % Mod;
}
int C(int m, int n) { // 求组合数 
	if (n < 0 || m < 0 || n > m) return 0;
	return fact[m] * infact[m - n] % Mod * infact[n] % Mod;
}
signed main() {
	init(); // 处理阶乘及其逆元 
	cin >> n >> m;
	f[0][0] = 1; // 起点 
	for (int i = 1; i < 20; i ++ ) // 枚举二进制位数 
		for (int j = 0; j <= m; j ++ ) // 枚举总和 
			for (int k = 0; k <= n; k += 2) { // k为偶数 
				int w = k * (1 << (i - 1)); // k个1对总和的贡献 
				if (j >= w) ADD(f[i][j], f[i - 1][j - w] * C(n, k)); // 状态转移 
			}
	cout << f[19][m] << endl; // 输出答案 
	return 0;
}

```

---

### 题解 11：题解：AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：_Frommyvalleyuphard_（UID 957205）
- 发布时间：2026-03-04 13:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z15aak16

首先，对于一些数的异或和为 $0$，仅当每一个二进制位中，$1$ 出现的次数为偶数。因此，我们可以按照每一个二进制位进行动态规划。

设 $dp_{i,j}$ 表示处理到了第 $i$ 位，这个第 $i$ 位表示这一位的位权为 $2^i$，目前这些数的和为 $j$，则 $dp_{i,j}=\sum_{k=0}^{\frac{n}{2}} dp_{i-1,j-2×k×2^i}×\binom{n}{2×k}$，注意，我这么写的原因是因为只能选择偶数个 $1$。

然后，这道题目就解决了，我的代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
long long dp[5005][5005],c[5005][5005];
int main(){
	for(long long j=0;j<=5000;j++){
		c[j][0]=1;
		for(long long k=1;k<=j;k++){
			c[j][k]=c[j-1][k]+c[j-1][k-1];c[j][k]%=998244353;
		}
	}
	long long n,m;cin>>n>>m;
	dp[0][0]=1;
	for(long long j=0;j<=20;j++){
		for(long long k=0;k<=m;k++){
			for(long long l=0;l<=n && l*(1<<j)<=k;l+=2){
				dp[j+1][k]+=dp[j][k-l*(1<<j)]*c[n][l]%998244353;dp[j+1][k]%=998244353;
			}
		}
	}
	cout<<dp[21][m];
}
```

---

### 题解 12：题解：AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：a1a2a3a4a5（UID 658008）
- 发布时间：2025-11-06 19:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jhllbrdg

限制是和为 $m$ 且异或和为 $0$，后者就是说每一位的 $1$ 的个数是偶数。

肯定拆位，$A_i$ 之间没限制所以单看一位随便填用个组合数，和的限制压进状态，这下好了。

$f_{i,k}$：从最高位处理到第 $i$ 位和为 $k$ 的方案数。

转移枚举一个 $j$ 保证为偶数就好了。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int QAQ=5100;
const ll mo=998244353;
int n,m,f[22][QAQ],s[22],cf[22],c[QAQ][QAQ];
inline void jia(int &x,int c) {x+=c;if(x>=mo) x-=mo;}
signed main()
{
	for(int i=0;i<=5000;i++)
	{
		c[i][0]=c[i][i]=1;
		for(int j=1;j<i;j++)
			c[i][j]=(c[i-1][j-1]+c[i-1][j])%mo;
	}
	cf[0]=1;
	for(int i=1;i<=20;i++) cf[i]=cf[i-1]*2;
	cin>>n>>m;
	f[14][0]=1;
	for(int i=13;i>=0;i--)
		for(int k=0;k<=m;k++)
			for(int j=0;j<=n&&j*cf[i]<=k;j+=2)
				jia(f[i][k],(ll)c[n][j]*f[i+1][k-j*cf[i]]%mo);
	cout<<f[0][m];
	return 0;
}
```

---

### 题解 13：题解：AT_arc116_d [ARC116D] I Wanna Win The Game

- 作者：analysis（UID 945646）
- 发布时间：2024-03-20 22:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8okzvc1x

容易想到拆二进制位。

设 $f_{i,j,k}$ 为只考虑最高位到第 $i$ 位，第 $i$ 位有 $j$ 个 $1$，和为 $k$ 的方案数。

同时维护 $s_{i,k}$：

$$
s_{i,k} = \sum_{j}f_{i,j,k}
$$

就有：

$$
f_{i,j,k} = \sum_{l=0}^{n}f_{i+1,l,k - j2^i} \times \begin{pmatrix}n\\j\end{pmatrix} = s_{i+1,k-j2^i} \times \begin{pmatrix}n\\j\end{pmatrix}
$$

时间复杂度是 $O(n^2log{m})$ 的。

注意代码实现时压去第一维节省空间。

```cpp
#include <bits/stdc++.h>
#define int long long
const int mod = 998244353;
using namespace std;
int n, m;
int f[5005][5005],s[5005];
int c[5005], pw[20];
int fpow(int a, int b = mod - 2)
{
    int r = 1;
    while (b)
    {
        if (b & 1)
            r = r * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return r;
}
void clsf()
{
    for(int j=0;j<=n;j+=2)
    {
        for(int v=0;v<=m;v++)
        {
            f[j][v] = 0;
        }
    }
}
void clss()
{
    for(int v=0;v<=m;v++)s[v]=0;
}
signed main()
{
    cin >> n >> m;
    pw[0] = c[0] = 1;
    for (int i = 1; i <= 15; i++)
        pw[i] = pw[i - 1] * 2 % mod;
    for (int i = 1; i <= n; i++)
    {
        c[i] = c[i - 1] * (n - i + 1) % mod * fpow(i) % mod;
    }
    for (int j = 0,v = 0; j <= n && v <= m; j += 2,v+=pw[15])
    {
        s[v] = (s[v] + c[j]) % mod;
    }
    for (int i = 13; i >= 0; i--)
    {
        clsf();
        for(int j=0,v=0;j<=n && v<=m;j+=2,v+=pw[i+1])
        {
            for(int va=0;va<=m - v;va++)
            {
                f[j][va+v] = (f[j][va+v] + s[va] * c[j] % mod) % mod;
            }
        }
        clss();
        for(int j=0,v=0;j<=n && v<=m;j+=2,v+=pw[i+1])
        {
            for(int va=0;va<=m;va++)
            {
                s[va] = (s[va] + f[j][va]) % mod;
            }
        }
    }
    cout<<s[m];
    return 0;
}
```

---

