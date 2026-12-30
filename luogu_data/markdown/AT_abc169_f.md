# AT_abc169_f [ABC169F] Knapsack for All Subsets

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc169_f

## 题目描述

给定一个长度为 $N$ 的正整数序列 $A_1, A_2, \ldots, A_N$ 和一个正整数 $S$。  
对于集合 $\{1, 2, \ldots, N\}$ 的所有非空子集 $T$，定义 $f(T)$ 如下：

- $f(T)$ 为 $T$ 的所有非空子集 $\{x_1, x_2, \ldots, x_k\}$ 中，满足 $A_{x_1} + A_{x_2} + \cdots + A_{x_k} = S$ 的子集个数。

所有可能的 $T$ 有 $2^N-1$ 种，请计算所有 $T$ 的 $f(T)$ 之和。由于答案可能非常大，请输出其对 $998244353$ 取模的结果。

## 输入格式

输入以以下格式从标准输入给出。

> $N$ $S$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

请输出所有 $T$ 的 $f(T)$ 之和对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
3 4
2 2 4
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
5 8
9 9 9 9 9
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10 10
3 1 4 1 5 9 2 6 5 3
```

### 样例输出 #3

```text
3296
```

## 提示

### 限制条件

- 输入均为整数。
- $1 \leq N \leq 3000$
- $1 \leq S \leq 3000$
- $1 \leq A_i \leq 3000$

### 样例解释 1

可以分别计算如下，和为 $6$。
- $f(\{1\}) = 0$
- $f(\{2\}) = 0$
- $f(\{3\}) = 1$（$\{3\}$ 这一个子集）
- $f(\{1, 2\}) = 1$（$\{1, 2\}$ 这一个子集）
- $f(\{2, 3\}) = 1$（$\{3\}$ 这一个子集）
- $f(\{1, 3\}) = 1$（$\{3\}$ 这一个子集）
- $f(\{1, 2, 3\}) = 2$（$\{1, 2\}$、$\{3\}$ 这两个子集）

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：ABC169F题解

- 作者：_Tooler_Fu_（UID 363513）
- 发布时间：2023-03-23 18:49
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/r3e6puue

妙妙题。

首先有一个显然的结论：对于一个**长度**为 $len$ 的集合 $H=\left \{  x_1 , x_2 ,... ,x_k \right \} $，若 $H$ 满足 $A_{x_1} +A_{x_2} + ... +A_{x_k}= S$，则它对于整体的贡献为 $2^{n-len}$。

一个感性的理解：每个选出来的集合 $T$ 中集合的贡献互不干扰，可以分开计算，那只要在 $T$ 中包含这个集合即可，这样的贡献就是有 $len$ 个元素必选，其余元素可选可不选的集合数，即为 $2^{n-len}$。

接下来就是求和为 $S$ 的 $H$ 的数目和长度了，一种思路是暴搜，但是复杂度会炸，还有一种思路就是背包，但是求出了集合个数如何求集合长度呢？

其实是不需要的，因为这东西可以直接算。

我们令 $dp_{i,j}$ 表示 选到了第 $i$ 个数，集合 $H=\left \{ A_1,A_2,...,A_i \right \} $ 中和为 $j$ 的子集的答案和。

容易推出 $dp_{i,j} = \frac{dp_{i-1,j-a_i}}{2} + dp_{i-1,j}$。

为什么呢？

不难发现，当多选一个数时，当前的答案就要除以 $2$，但当前的 $dp_{i,j}$ 又需要加上上一个 $i$ 时的答案，故有上式。

滚动数组后，上式变为：

$dp_j \gets dp_j + \frac{dp_{j-a_i}}{2}$。

代码如下：
```cpp
// Problem: F - Knapsack for All Subsets
// Contest: AtCoder - AtCoder Beginner Contest 169
// URL: https://atcoder.jp/contests/abc169/tasks/abc169_f
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

//我是废物，我爱贺题！！！
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define f(i,x,y,z) for(long long i=x;i<=y;i+=z)
#define fd(i,x,y,z) for(long long i=x;i>=y;i-=z) 
const ll mod=998244353;
ll n,s,a[3005];
ll dp[3005];
ll qpow(ll x,ll y){
	ll tot=1;
	while(y){
		if(y&1){
			tot=tot*x;
			tot%=mod;
		}
		x=x*x;
		x%=mod;
		y>>=1;
	}
	return tot;
}
int main() {
	scanf("%lld%lld",&n,&s);
	f(i,1,n,1){
		scanf("%lld",&a[i]);
	}
	dp[0]=qpow(2,n);
	f(i,1,n,1){
		fd(j,s,a[i],1){
			dp[j]+=dp[j-a[i]]*qpow(2,mod-2);
			dp[j]%=mod;
		}
	}
	printf("%lld\n",dp[s]%mod);
	return 0;
}
```

---

### 题解 2：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：N1tr0us_Acid（UID 780514）
- 发布时间：2025-10-01 16:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/tjrba3h5

集训选了这题，遂写题解。

# $\texttt{Solution}$
不难发现，如果有一个集合 $T_0=\{x_1, x_2,..., x_k\}$，满足 $\sum_{x \in T_0} A_x = S$，那么 $T_0$ 对于所有满足 $T_0 \subset T$ 的 $T$ 都会产生一次贡献。那么 $T_0$ 的总贡献就是 $2^{n - k}$，因为除了 $T_0$ 中必选的元素外，其他 $n - k$ 个元素可选可不选。

考虑 DP，我们令 $f_{i,j}$ 表示我们从前 $i$ 个数里选数，和为 $j$ 的方案数，这里的 $j$ 只用统计到 $S$ 即可。那么我们可以得到以下转移：

$$f_{i, j}=f_{i-1,j} \times 2 + f_{i - 1, j - a_i}[j \geq a_i]$$

因为 $f_{i-1,j}$ 是不选 $a_i$ 已经有 $j$ 了，所以当前为可选可不选，共两种情况。

初始化 $f_{0, 0}=1$。

# $\texttt{Code}$
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define endl '\n'
int n, s;
const int N = 3005;
int a[N];
int f[N][N];
const int mod = 998244353;
signed main(void) {
    ios :: sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> s;
    f[0][0] = 1;
    for (int i = 1; i <= n; i ++) cin >> a[i];
    for (int i = 1; i <= n; i ++) {
    	for (int j = 0; j <= s; j ++) {
    		f[i][j] = f[i - 1][j] * 2;
    		f[i][j] %= mod;
    		if(j >= a[i]) f[i][j] = (f[i][j] + f[i - 1][j - a[i]]) % mod;
    	}
    }
    cout << f[n][s] << endl;
    return 0;
}
```

---

### 题解 3：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：aikepudelizhi（UID 1401899）
- 发布时间：2026-08-14 13:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0aydpstm

对于长度为 $len$ 的集合 $H=\{x_1,x_2,...,x_k\}$ 若 $H$ 满足 $A_{x_1}+A_{x_2}+...+A_{x_k}=S$ ,则它对于整体的贡献为 $2^{n-len}$ 。  
于是问题变成了求和为 $S$ 的 $H$ 的数目和长度。  
考虑背包，令 $dp_{i,j}$ 表示选到第 $i$ 个数，集合 $H=\{A_1,A_2,...,A_k\}$ 中和为 $j$ 的子集的答案和。  
不难发现，当多选一个数时，当前的答案就要除以 $2$ ，于是得到 $dp_{i,j}=dp_{i-1,j}+\frac{dp_{i-1,j-A_i}}{2}$ 。  
滚动数组得到 $dp_j \gets dp_j+\frac{dp_{j-A_i}}{2}$ 。  
代码  
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
int power(int a,int b){
	int ans=1;
	while(b){
		if(b&1){
			ans=ans*a%mod;
		}a=a*a%mod;
		b>>=1;
	}return ans;
}
int n,s,a[3010],dp[3010];
signed main(){
    cinn>>n>>s;
    for(int i=1;i<=n;i++) cin>>a[i];
    dp[0]=power(2,n);
    for(int i=1;i<=n;i++){
        for(int j=s;j>=a[i];j--){
            dp[j]+=dp[j-a[i]]*power(2,mod-2);
            dp[j]%=mod;
        }
    }cout<<dp[s]%mod;
    return 0;
}
```

---

### 题解 4：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-08-05 15:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/34k1mjnt

感觉比较的典，小注意力题。

首先，我们对于每种选取方案，考虑有哪些 $T$ 可以产生贡献。显然，如果我们在一种方案中选了 $p$ 个，那么 $T$ 肯定要包含这 $p$ 个，剩下的 $n-p$ 个随便选，总方案数为 $2^{n-p}$。

我们先考虑设计三维 dp 状态。定义 $dp_{i,j,k}$ 表示前 $i$ 个数，选了 $j$ 个，总和为 $k$ 的方案数。那么有转移：

$$dp_{i,j,k} \rightarrow dp_{i+1,j,k}$$

$$dp_{i,j,k} \rightarrow dp_{i+1,j+1,k+w_{i+1}}$$

最终答案就是 $\sum_{i=1}^n 2^{n-i}dp_{n,i,s}$。

考虑优化，这个三维的东西你至少要优化掉一维，看起来比较好优化的也就是第二维了。你惊奇地发现，前面提一个 $2^n$ 出来，式子变成求 $2^n\sum_{i=1}^n\frac{dp_{n,i,s}}{2^i}$，那我们只需要在背包的过程中把除以 $2$ 给做了，第二维就没有维护的必要了。

## AC Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std ;
const int MAXN = 4e3 + 7 ;
const int MAXV = 1e4 + 7 ;
const int MOD = 998244353 ;
int a[MAXN] ;
int dp[MAXV] ;

int ksm(int i , int j) {
	int ans = 1 ;
	while (j) {
		if (j & 1) {
			ans = ans * i % MOD ;
		}
		i = i * i % MOD ;
		j >>= 1 ;
	}
	return ans ;
}
signed main() {
	//freopen("subset.in" , "r" , stdin) ;
	//freopen("subset.out" , "w" , stdout) ;
	
	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	int n , V ;
	cin >> n >> V ;
	for (int i = 1 ; i <= n ; i ++) {
		cin >> a[i] ;
	}
	
	dp[0] = ksm(2 , n) ;
	int INV2 = ksm(2 , MOD - 2) ;
	for (int i = 1 ; i <= n ; i ++) {
		for (int j = V ; j >= 0 ; j --) {
			if (j >= a[i]) {
				dp[j] += dp[j - a[i]] * INV2 % MOD ;
				if (dp[j] >= MOD)	dp[j] -= MOD ;
			}
		}
	}
	
	cout << dp[V] ;
	
	return 0 ;
}

```

---

### 题解 5：Knapsack for All Subsets

- 作者：Mier_Samuelle（UID 883170）
- 发布时间：2026-08-05 12:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i7b3auk9

显然 dp。定义 $f_{i,j,k}$ 为前 $i$ 个物品有多少个大小为 $j$ 且体积和为 $k$ 的子集。按 01 背包转移即可，答案为 $\sum_i f_{n,i,S} \cdot 2^{n-i}$。复杂度 $O(n^2S)$。

进一步地，发现每多选择一个物品，答案中的系数就会 $\times \frac{1}{2}$，故每次选择物品时带上一个 $\frac{1}{2}$ 的系数，即可去掉 $j$ 这一维。复杂度 $O(nS)$。

:::success[Code]{open}

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN = 4010, MAXV = 1e4 + 10;
const int MOD = 998244353, INV = 499122177;
int f[MAXV], g[MAXV], a[MAXN], p2[MAXN], n, V;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> V;
	for (int i = 1; i <= n; i++){
		cin >> a[i];
	}
	p2[0] = 1;
	for (int i = 1; i <= n; i++){
		p2[i] = p2[i - 1] * 2 % MOD;
	}
	f[0] = p2[n];
	for (int i = 1; i <= n; i++){
		for (int k = 0; k <= V; k++){
			g[k] = f[k];
			f[k] = 0;
		}
		for (int k = 0; k <= V; k++){
			f[k] = g[k];
			if (k >= a[i]){
				f[k] = (f[k] + 1ll * g[k - a[i]] * INV % MOD) % MOD;
			}
		}
	}
	cout << f[V] << "\n";
	return 0;
}
```

:::

---

### 题解 6：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：baokun（UID 995763）
- 发布时间：2025-11-18 22:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bnfcxfj4

# AT_abc169_f [ABC169F] Knapsack for All Subsets 题解
# 题意
> ## 题目描述
> 
> 给定一个长度为 $N$ 的正整数序列 $A_1, A_2, \ldots, A_N$ 和一个正整数 $S$。  
> 对于集合 $\{1, 2, \ldots, N\}$ 的所有非空子集 $T$，定义 $f(T)$ 如下：
> 
> - $f(T)$ 为 $T$ 的所有非空子集 $\{x_1, x_2, \ldots, x_k\}$ 中，满足 $A_{x_1} + A_{x_2} + \cdots + A_{x_k} = S$ 的子集个数。

大概的意思就是求有多少种选择方案使子集中元素的加和等于 $S$。
# 思路
首先我们根据题意，想到对于一个元素只有两种选择，取或不取。那么我们很容易想到 01 背包，考虑怎么设计转移方程。由于结果只和上一次的状态有关，因此这里我们直接考虑一维的写法。

设 $f_j$ 表示元素总和为 $j$ 的方案数。

首先**不取的时候**只需要维持原先的贡献，即 $f_j = f_{j}$。

**取的时候**还需加上前面可转移的贡献，即 $f_j = f_{j - a_i} + f_j$。

对于一个元素，取或不取的贡献显然要相加，即 $f_j = 2 \times f_j + f_{j - a_i}$。

需要注意的是，如果不能转移，即 $j - a_i < 0$ 时，转移方程就变为 $f_j = 2 \times f_j$ 以防止数组越界。

提醒：这个写法需要从后往前枚举 $j$ 。

# 代码
```cpp
#include<bits/stdc++.h>
#define int long long
constexpr int N = 1e6+5;
constexpr int mod = 998244353;
using namespace std;
int a[N],f[N],n,s;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin >> n >> s;
	for(int i = 1 ;i <= n ; i ++) 
		cin >> a[i];
	f[0] = 1 ;
	for(int i = 1 ; i <= n ; i ++){
		for(int j = s ; j >= 0 ; j --){
			f[j] <<= 1;
			if(j >= a[i])
				f[j] += f[j - a[i]];
			f[j] %= mod;
		}
	}
	cout << f[s];
	return 0;
}
```

---

### 题解 7：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：anonymous_Y（UID 573205）
- 发布时间：2024-11-17 21:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/irx1z3v1

觉得其他题解里面有一个地方没有讲清楚然后理解了很久。

暴力很简单，对于正解，我们看看数据范围。观察到有一个关于 $a_i$ 的数据范围，一般来说解题的时候不会有关于 $a_i$ 的数据范围，加之题目要求方案数，所以我们可以考虑 $dp$ 进行解题。

不妨令 $f_{i,j}$ 表示前 $i$ 位和为 $j$ 的方案数和。此时有转移方程式。

```cpp
f[i][j]=f[i-1][j-a[i]]+2*f[i-1][j]
```

发现代码里有一个式子乘以了两倍，这一个点我理解很久。其实就是对于你没有加当前 $a_i$ 但是序列多了一个 $a_i$ 所以实际上会多出两倍的选择，要乘上两倍。这一点值得注意。

最后用滚动数组优化一下就结束了。

---

### 题解 8：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：Mierstan085（UID 782768）
- 发布时间：2024-08-22 10:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/aegh6j60

CYEZ 模拟赛，没做出来，赛后写完了，写个题解。

容易看出一个结论，如果有一个序列 $L = \{x_i\}$，其中 $\sum A_{x_i} = S$，那么，这个序列的贡献为 $2^{n - |L|}$。

考虑 dp，其中 $f_{i, j}$ 代表选 $i$ 个数和为 $j$ 的方法之和，容易推出 $f_{i, j} = f_{i - 1, j - A_i} \div 2 + f_{i-1, j}$。

使用滚动数组可以优化成一维，这时原式为 $f_j = f_j + (f_j - a_i) \div 2$。

```cpp
#include <bits/stdc++.h>
#define int long long
#define MOD 998244353
using namespace std;

const int N = 3e3 + 5;
int a[N], dp[N];
int ppow(int x, int y){
    int tot = 1;
    while (y){
        if (y & 1) tot = tot * x, tot %= MOD;
        x = x * x, x %= MOD, y >>= 1;
    }
    return tot;
}

signed main(){
    int n, s; cin >> n >> s;
    for (int i = 1; i <= n; i ++) cin >> a[i];
    
    dp[0] = ppow(2, n);
    for (int i = 1; i <= n; i ++){
        for (int j = s; j >= a[i]; j --){
            dp[j] += dp[j - a[i]] * ppow(2, MOD - 2);
            dp[j] %= MOD;
        }
    }

	cout << dp[s] % MOD;
}
```

~~CYEZ 什么唐诗键盘。~~

---

### 题解 9：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：GAL_LHY（UID 985320）
- 发布时间：2026-08-17 12:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gigvjoka

# 思路

题目要求以下式子：

$$
ans=\sum_{T \in {1,2,\dots ,N}}\sum_{{x_1,x_2,\dots ,x_M}\in T}[\sum_{i=1}^M A_{x_i}=S]
$$

倒转一下：

$$
ans=\sum_{{x_1,x_2,\dots ,x_M}\in {1,2,\dots ,N}}[\sum_{i=1}^M A_{x_i}=S]\times 2^{N-M}
$$

现在，问题转化成：选出若干个下标 $x$ 使其满足 $\sum_{i=1}^M A_{x_i}=S$ 的条件，累加下标的贡献。先考虑简化问题，如果求的是：

$$
ans=\sum_{{x_1,x_2,\dots ,x_M}\in {1,2,\dots ,N}}[\sum_{i=1}^M A_{x_i}=S]
$$

显然这是一个简单的背包问题。核心代码：

```cpp
    dp[0][0]=1;
    for(int i=1;i<=n;i++){
        for(int j=0;j<=s;j++){
            dp[i][j]+=dp[i-1][j];
        }
        for(int j=a[i];j<=s;j++){
            dp[i][j]=(dp[i-1][j-a[i]]%p+dp[i][j])%p;
        }
    }
```

考虑微调代码，以还原贡献。注意到添加下标时 $M$ 会增加所以设 $dp_{0,0}\gets 2^N$。添加下标时除以 $2$ 即可。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
#define U unsigned
#define C const
using namespace std;
C int N=3005,p=998244353;
int n,s,dp[N][N],a[N];
int fast(int a,int b){
    int c=1;
    while(b){
        if(b&1)c=c*a%p;
        a=a*a%p;
        b>>=1;
    }
    return c;
}
C int inv=fast(2,p-2);
signed main() {
    cin>>n>>s;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    dp[0][0]=fast(2,n);
    for(int i=1;i<=n;i++){
        for(int j=0;j<=s;j++){
            dp[i][j]+=dp[i-1][j];
        }
        for(int j=a[i];j<=s;j++){
            dp[i][j]=(dp[i-1][j-a[i]]*inv%p+dp[i][j])%p;
        }
    }
    cout<<dp[n][s];
	return 0;
}
```

完结撒花！

---

### 题解 10：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：CJJ_niuniu（UID 2197483）
- 发布时间：2026-08-06 22:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8udmkzaf

思路
---

换个角度数配对：只要内部子集元素加起来等于 $S$，所有包含它的外层集合都能算贡献，剩下元素随便选，贡献是 $2$ 的剩余元素次方。

用背包 DP，$dp[j]$ 存凑出和 $j$ 的总贡献。一开始凑和 $0$ 的方案贡献是 $2^n$。

逐个处理每个数，倒着枚举和防止重复选同一个数：不选它就保持原样，选它的话子集元素数量多一个，贡献就要除以 $2$，模运算里就乘上 $2$ 的逆元。

全部算完直接输出 $dp[s]$ 就是答案。

代码
---

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define MOD 998244353
#define M 3005

int n,s;
ll dp[M];

ll qp(ll a,ll b)
{
	ll r=1;
	for(;b;b>>=1,a=a*a%MOD) if(b&1) r=r*a%MOD;
	return r;
}

int main()
{
	cin>>n>>s;
	ll inv2=(MOD+1)/2;
	dp[0]=qp(2,n);
	for(int i=0,x;i<n;i++)
	{
		cin>>x;
		for(int j=s;j>=x;j--)
		{
			dp[j]=(dp[j]+dp[j-x]*inv2)%MOD;
		}
	}
	cout<<dp[s]<<'\n';
	return 0;
}
```

---

### 题解 11：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-06-29 20:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8sxbo1a8

我们设 $f_{i,j}$ 为前 $i$ 个卡片中数字和是 $j$ 的方案数，那么每往后枚举一个卡片都有选和不选两种选择，也可以从先前的容量转移而来，式子就是：

$$f_{i,j}=2\times f_{i-1,j}+f_{i-1,j-a_i}$$

采取与 01 背包一样的滚动数组可以变成：

$$f_{j}=2\times f_{j}+f_{j-a_i}$$

但是这样做需要注意每个 $f_j$ 都要更新，即包括使得 $j<a_i$ 的 $f_j$。$f_0$ 初值为 $1$。

时间复杂度为 $O(ns)$。

[提交记录](https://atcoder.jp/contests/abc169/submissions/77077175)。

---

### 题解 12：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：烟雨行（UID 1170113）
- 发布时间：2025-12-06 16:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rtzaxtib

首先，可以知道，最后的答案为所有和为 $s$ 的方案分别乘上 $2^{n - len}$，其中 $len$ 为所选取的数量。

所以就有 $dp_{i, j, k}$，表示前 $i$ 个数中，和为 $j$，选 $k$ 个数的方案数。最后结果就是 $\sum_{i = 1}^{n} dp_{n,s,i} \times 2^{n - i}$。

这是 $O(n^3)$ 的算法，我们可以再优化。

我们设 $dp_{i,j}$ 表示前 $i$ 个数中，和为 $j$ 的答案数。我们将 $dp_{0,0}$ 设为 $2^n$。每次加入一个数，其代价贡献必将除以二，所以转移为 $dp_{i,j}=\frac{dp_{i-1,j-a_i}}{2} $。

答案即为 $dp_{n,s}$。

时间复杂度 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
#define int long long

using namespace std;
const int MOD = 998244353;
int n, pw2[3005], s, a[3005], dp[3005][3005];
int ksm(int x, int y) {
    int res = 1;
    while (y) {
        if (y & 1) {
            res *= x;
            res %= MOD;
        }
        x *= x;
        x %= MOD;
        y >>= 1;
    }
    return res;
}
signed main() {
//    freopen("knapsack.in", "r", stdin);
//    freopen("knapsack.out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> s;
	pw2[0] = 1;
	for (int i = 1; i <= n; i ++) {
		pw2[i] = pw2[i - 1] * 2 % MOD;
	}
	for (int i = 1; i <= n; i ++) {
		cin >> a[i];
	}
	int inv = ksm(2, MOD - 2);
	dp[0][0] = pw2[n];
	for (int i = 1; i <= n; i ++) {
		for (int j = 0; j <= s; j ++) {
			dp[i][j] = dp[i - 1][j];
			if (a[i] <= j) {
				dp[i][j] += dp[i - 1][j - a[i]] * inv % MOD;
				dp[i][j] %= MOD;
			} 
		}
	}
	cout << dp[n][s];
    return 0;
}
```

---

### 题解 13：题解：AT_abc169_f [ABC169F] Knapsack for All Subsets

- 作者：Charged_Charge（UID 1497480）
- 发布时间：2025-07-27 20:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jkh5h84x

# AT_abc169_f
## 解题思路：
这道题目是一道 `dp` 题，通过集合这一信息可以确定这是一个 `01` 背包，记录每一步选与不选，同时每一次操作后都要除以一次 $2$，因为每一次操作都会使指数加一，但为了不改变指数，我们只能除以 $2$，但只有除法不满足同余，所以这里还要运用快速幂，求出 $998244353$ 的乘法逆元。最初，要把 $dp_0$ 初始化为 $2^n$。因为所有的数都是从 $dp_0$ 转移出去的，而每一次选 $k$ 个数的贡献都是 $2^{n-k}$，$dp_0$ 初始时就是 $2^{n-0}$ 也就是 $2^n$。
## 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 3e3+20;
const int M = 998244353;
int n, m;
int a[N], dp[N];
int qm(int x, int y) {
	int ans = 1;

	while (y) {
		if (y & 1) {
			ans = ans * x;
			ans %= M;
		}

		x = x * x;
		x %= M;
		y >>= 1;
	}

	return ans;
}
signed main() {
	cin >> n >> m;

	for (int i = 1; i <= n; i++) {
		cin >> a[i];
	}

	dp[0] = qm(2, n);

	for (int i = 1; i <= n; i++) {
		for (int j = m; j >= a[i]; j--) {
			dp[j] += dp[j - a[i]] * qm(2, M - 2);
			dp[j] %= M;
		}
	}

	cout << dp[m] % M;
	return 0;
}
```

---

