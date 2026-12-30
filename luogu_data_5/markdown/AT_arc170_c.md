# AT_arc170_c [ARC170C] Prefix Mex Sequence

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc170_c

## 题目描述

对于一个由有限个非负整数组成的数列 $X$，定义 $\mathrm{mex}(X)$ 为不属于 $X$ 的最小非负整数。例如，$\mathrm{mex}((0,0,1,3))=2$，$\mathrm{mex}((1))=0$，$\mathrm{mex}(())=0$。

给定一个长度为 $N$ 的数列 $S=(S_1,\ldots,S_N)$，其中每个元素 $S_i$ 都是 $0$ 或 $1$。

请计算满足以下条件的长度为 $N$ 的数列 $A=(A_1,A_2,\ldots,A_N)$ 的个数，并对 $998244353$ 取模：

- $A$ 的每个元素都是 $0$ 到 $M$ 之间的整数（包含 $0$ 和 $M$）。
- 对于每个 $i$（$1\leq i\leq N$），如果 $S_i=1$，则 $A_i=\mathrm{mex}((A_1,A_2,\ldots,A_{i-1}))$；如果 $S_i=0$，则 $A_i\neq\mathrm{mex}((A_1,A_2,\ldots,A_{i-1}))$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $S_1$ $S_2$ $\ldots$ $S_N$

## 输出格式

输出满足条件的数列个数对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
4 2
1 0 0 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
10 1000000000
0 0 1 0 0 0 1 0 1 0
```

### 样例输出 #2

```text
587954969
```

## 提示

### 限制条件

- $1\leq N\leq 5000$
- $0\leq M\leq 10^9$
- $S_i$ 为 $0$ 或 $1$
- 输入的所有数均为整数

### 样例解释 1

满足条件的数列共有 $4$ 个：

- $(0,0,0,1)$
- $(0,0,2,1)$
- $(0,2,0,1)$
- $(0,2,2,1)$

### 样例解释 2

请注意，答案需要对 $998244353$ 取模。

由 ChatGPT 4.1 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：ARC170C 题解

- 作者：Register_int（UID 406941）
- 发布时间：2024-01-21 22:00
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/akmgprfr

$\text{mex}$ 的定义比较烦人，我们尝试重新刻画一下。

首先当 $m\ge n$ 时，无论如何 $\text{mex}$ 都不会超过 $m$。所以当 $a_i=1$ 时只有一种方案，$a_i=0$ 时可以选 $m$ 种填法，直接计算即可。

对于 $m<n$，我们转化为在 $0,1,\cdots,m$ 这 $m+1$ 个格子中填数。于是有：

- $a_i=1$ 时相当于强制填掉最靠左的一个格子。
- $a_i=0$ 时相当于随便填除了 $\text{mex}$ 以外一个格子（不要求之前填没填过）。

于是设 $dp_{i,j}$ 表示前 $i$ 个填掉了 $j$ 个格子的方案数，有转移：

$$
dp_{i,j}=
\begin{cases}
dp_{i-1,j-1}&a_i=1\\
j\times dp_{i-1,j}+(m-j+1)\times dp_{i-1,j-1}&a_i=0
\end{cases}
$$

朴素转移，时间复杂度 $O(n^2)$。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 5e3 + 10;
const int mod = 998244353;

int n, m, a[MAXN]; ll ans, dp[MAXN][MAXN];

int main() {
	scanf("%d%d", &n, &m), **dp = 1;
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
	if (m >= n) {
		ans = 1;
		for (int i = 1; i <= n; i++) if (!a[i]) ans = ans * m % mod;
		return printf("%lld", ans), 0;
	}
	m++;
	for (int i = 1; i <= n; i++) {
		if (a[i]) for (int j = 1; j <= m; j++) dp[i][j] = dp[i - 1][j - 1];
		else for (int j = 1; j <= m; j++) dp[i][j] = (dp[i][j] + dp[i - 1][j] * j % mod + dp[i - 1][j - 1] * (m - j) % mod) % mod;
	}
	for (int i = 1; i <= m; i++) ans = (ans + dp[n][i]) % mod;
	printf("%lld", ans);
}
```

---

### 题解 2：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：TH911（UID 967959）
- 发布时间：2025-07-24 21:31
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/gfbij4hj

> [题目传送门](https://www.luogu.com.cn/problem/AT_arc170_c)
>
> [不知道是否更好的阅读体验](https://www.cnblogs.com/TH911/p/-/AT_arc170_c)

# 题意分析

对于 $s_i=1$ 的 $a_i$，显然 $a_i$ 时由 $a_1,a_2,\cdots,a_{i-1}$ 确定的**唯一的**数。

当 $n\leq m$ 时，最大的 $\operatorname{mex}$ 的值一定不会超过 $m$。故此时所有 $s_i=0$ 的 $a_i$ 都可以在 $\set{0,1,\cdots,m}\setminus\set{\operatorname{mex}(\left\langle a_1,a_2,\cdots,a_{i-1}\right\rangle)}$ 中**任意选取**，选取方案数为 $m$。

故，$n\leq m$ 时，记 $\textit{cnt}_0$ 为 $s_1,s_2,\cdots,s_n$ 中 $0$ 的个数，答案为 $m^{\textit{cnt}_0}$。

***

现在考虑 $n>m$ 时。考虑到这时不能再任意选取，因为有可能某些情况下后面是**无解**的（找不到一个 $\operatorname{mex}$ 的值来满足 $s_i=1$ 的需求），但是同样的 $s$ 可能前面的 $a_i$ 的值更改一下，后面就又有解了。这样不能直接计算，考虑 DP。

设 $\textit{dp}_{i,j}$ 表示处理了 $a_1\sim a_i$，$a_1,a_2,\cdots,a_i$ 中有 $j$ 个不同的数的方案数。

* 若 $s_i=1$，则 $a_i$ 确定，因为 $a_i$ 是 $a_1,a_2,\cdots,a_{i-1}$ 中未出现的数，因此不同的数的个数会增加，故有：

  $$
  \textit{dp}_{i,j}=\textit{dp}_{i-1,j-1}
  $$

* 否则若 $s_i=0$，则：

  * $a_i$ 是之前出现过的数，方案数为 $j\cdot \textit{dp}_{i-1,j}$。即枚举每一个可能的 $a_i=j$。
  * $a_i$ 是之前没有出现过的数，方案数为 $(m+1-j)\textit{dp}_{i-1,j-1}$。因为在 $a_{i-1}$ 时 $\set{0,1,\cdots,m}$ 中已经出现过的数的数量为 $j-1$，并且还要去除 $\operatorname{mex}(\langle a_1,a_2,\cdots,a_{i-1}\rangle)$。

  故有：

  $$
  \textit{dp}_{i,j}=j\cdot \textit{dp}_{i-1,j-1}+(m+1-j)\textit{dp}_{i-1,j-1}
  $$

$\mathcal O(nm)$ DP 求解即可。

# AC 代码

```cpp
//#include<bits/stdc++.h>
#include<algorithm> 
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
using namespace std;
constexpr const int N=5000,M=1e9,P=998244353;
int n,m,s[N+1];
namespace judge1{
	int qpow(int base,int n){
		int ans=1;
		while(n){
			if(n&1){
				ans=1ll*ans*base%P;
			}
			base=1ll*base*base%P;
			n>>=1;
		}
		return ans;
	}
	int main(){
		int cnt=0;
		for(int i=1;i<=n;i++){
			cnt+=!s[i];
		}
		cout<<qpow(m,cnt)<<'\n';
		return 0;
	}
} 
namespace judge2{
	int dp[N+1][N+1];
	int main(){
		dp[0][0]=1;
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				if(s[i]){
					dp[i][j]=dp[i-1][j-1];
				}else{
					dp[i][j]=(1ll*j*dp[i-1][j]%P+(m-j+1ll)*dp[i-1][j-1]%P)%P;
				}
			}
		}
		int ans=0;
		for(int i=1;i<=m+1;i++){
			ans=(ans+dp[n][i])%P; 
		}
		cout<<ans<<'\n';
		return 0;
	}
}
int main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>s[i];
	}
	if(n<=m){
		judge1::main();
	}else{
		judge2::main();
	}
	
	cout.flush();
	
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 3：ARC170C 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2024-01-25 07:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/y8tppf1o

我们实际上并不关心 $\text{mex}$ 的具体值，只关心它有没有成为 $\text{mex}$。

考虑有一个 $k = \min(m + 1, n)$ 个空位的长条。我们每次可以往长条最左边的空位放一个球（对应 $a_i$ 成为 $\text{mex}$），或者往长条不是最左边的空位或者非空位放一个球（对应 $a_i < k$ 且 $a_i$ 不是 $\text{mex}$），或者直接把这个球扔掉（对应 $a_i \ge k$）。

那么直接设 $f_{i, j}$ 表示考虑了前 $i$ 个数，长条占了的空位数为 $j$ 的方案数。转移考虑 $a_i$ 的取值个数即可。也就是：

- $s_i = 1$：往长条最左边的空位放一个球，有 $f_{i, j + 1} \gets f_{i - 1, j}$；
- $s_i = 0$：考虑放的球是否占用了空位，有 $f_{i, j} \gets (j + m - k + 1) f_{i - 1, j}, f_{i, j + 1} \gets (k - j - 1) f_{i - 1, j}$。

时间复杂度 $O(n \min(n, m))$。

[code](https://atcoder.jp/contests/arc170/submissions/49546324)

---

### 题解 4：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：bamboo12345（UID 369181）
- 发布时间：2025-07-22 21:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0upveooi

这么简单的 arc 我怎么每次都吃不到。

题意：很简单了，不再赘述。

做法：

首先考虑 $M > N$ 时，我们直接考虑对于 $mex$ 是唯一的，否则只要不取 $mex$ 就行，方案数乘上 $M$。

然后我们考虑 $M \le N$ 的时候为什么不能直接乘 $M$，我们如果在前面直接把 $[0,M]$ 都用了，那么如果现在要求等于 $mex$，那么就直接爆掉了。

我们换一种方式进行考虑，如果有 $mex$，那么我们一定会引进一个新数，如果不是 $mex$，那么都可以，所以我们考虑 $dp_{i, j}$ 代表前 $i$ 个用了 $j$ 种数。转移时分两种情况讨论：

1. 如果强制要求是 $mex$，那么 $dp_{i,j} = dp_{i-1,j-1}$。

2. 如果要求不是 $mex$，那么可以选择一种已经有的数，也就是 $dp_{i,j} = dp_{i-1,j}\times j$；或者选择一种没有的数，同时不能等于 $mex$，也就是 $dp_{i,j} = dp_{i-1,j-1}\times(m-j)$。

按照上述过程转移即可，复杂度 $O(n^2)$。

代码：

```
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 5005, mod = 998244353;
int n, dp[maxn][maxn], m;
signed main() {
	cin >> n >> m;
	dp[0][0] = 1;
	m++;
	for (int i = 1, x; i <= n; i++) {
		cin >> x;
		if(x) {
			for (int j = 1; j <= min(m, i); j++)
				dp[i][j] = dp[i - 1][j - 1];
		}
		else {
			for (int j = 0; j <= min(m, i); j++) 
				dp[i][j] = (dp[i - 1][j] * j + (j ? dp[i - 1][j - 1] * (m - j) % mod : 0)) % mod;
		}
	//	for (int j = 0; j <= i; j++)
	//		cout << dp[i][j] << " ";
	//	cout << endl;
	}
	int ans = 0;
	for (int i = 1; i <= min(n, m); i++)
		ans = (ans + dp[n][i]) % mod;
	cout << ans << endl;
	return 0;
}
/*
2 
1 3
2 4
*/
```

---

### 题解 5：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：chenhouyuan（UID 671756）
- 发布时间：2025-07-19 15:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n0cr0v51

最一开始想的是用第二维记录当前的 $mex$ 但是发现不好转移，进一步思考发现 $mex$ 的具体值其实并不重要，我们只在乎当前能选几个数。对于 $n\le m+1$ 的情况，无论输入是什么总存在合法情况，所以若 $S_i=0$ 我们从非 $mex$ 的 $m$ 个数中任选即可。对于 $m+1<n$ 的情况，我们用第二维表示已经使用了几个数字，转移是显然的。
##### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=5005,mod=998244353;
ll n,m,s[N],dp[N][N],ans;
signed main(){
	cin>>n>>m;
	for(ll i=1;i<=n;i++){
		cin>>s[i];
	}
	if(m+1>=n){
		ans=1;
		for(ll i=1;i<=n;i++){
			if(s[i])continue;
			ans*=m;
			ans%=mod;
		}
		cout<<ans;
		return 0;
	}
	dp[0][0]=1;
	m++;
	for(ll i=1;i<=n;i++){
		for(ll j=1;j<=m;j++){
			if(s[i])dp[i][j]=dp[i-1][j-1];
			else{
				dp[i][j]=dp[i-1][j]*j%mod+dp[i-1][j-1]*(m-j)%mod;
				dp[i][j]%=mod;
			}
			if(i==n){
				ans+=dp[i][j];
				ans%=mod;
			}
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 6：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-07 12:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8d6q2mhg

显然，$N \le M + 1$ 时，可以随便填，不会对之后产生影响。

如果 $S_i = 1$，第 $i$ 位只有一种填法，如果 $S_i = 0$，第 $i$ 位能填所有 $M + 1$ 种填法中不构成 $\mathrm{mex}$ 的数，共 $M$ 种填法。

最后的答案就是 $M^k$，其中 $k$ 是满足 $S_i = 0$ 的 $i$ 的个数。

考虑 $N > M + 1$ 怎么处理。

$S_i = 0$ 时不能像刚才一样随便填了，因为当 $S_i = 1$ 时，必须保证有能填的数。

设 $f(i, j)$ 表示填了前 $i$ 个格子用了 $j$ 个数的方案数。

若 $S_i = 1$，则我们必须填一个新的数进来，$f(i, j) = f(i - 1, j - 1)$。

若 $S_i = 0$，我们可以填一个之前填过的数，也可以填一个新的数，但这个新的数不能是 $\mathrm{mex}$，那么转移为 $f(i, j) = f(i - 1, j) \times j + f(i - 1, j - 1) \times (M + 1 - j)$。

直接转移即可，复杂度 $O(NM)$，由于此时 $N > M$，所以复杂度最高为 $O(N^2)$，可以接受。

[code](https://atcoder.jp/contests/arc170/submissions/59505731)

---

### 题解 7：Prefix Mex Sequence

- 作者：Xmqqhh（UID 722313）
- 发布时间：2024-03-16 16:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/aoeezgwk

我们一个数有 $m+1$ 种选择嘛，因为可以等于 $0$，为了不混淆，设 $p=m+1$。

首先如果 $m\ge n$，那么无论如何去 mex 也不会超过 $m$。

所以 $s_i=1$ 时只能填当前的 mex 值，$s_i=0$ 时有 $p-1$ 种选法，只要不等于 mex 即可。

对于 $m<n$，题目变成在 $[0,m]$ $p$ 个数中选数字填。

- $s_i=1$，相当于把第一个没选过的数的填进 $A_i$。
- $s_i=0$，相当于随便选一个不是 mex 的数填进 $A_i$。

设 $dp[i][j]$ 为前 $i$ 个**选完**了前了 $j$ 个数填的方案数。注意：第 $j$ 个数**的值** $j-1$。

- $s_i=1$，$dp[i][j]=dp[i-1][j-1]$，只能填第 $j$ 个数，第 $j$ 个数就是 mex。
- $s_i=0$，$dp[i][j]+=j\times dp[i- 1][j]+ (p- j)\times dp[i- 1][j- 1]$，如果已经把前 $j$ 个数选完了，那么 mex 肯定不是 $j-1$ 和 $j-1$ 以前的（这里 $j-1$ 是值），所以你从 $0$ 选到 $j-1$ 都可以，一共 $j$ 个数，那么就是 $j\times dp[i- 1][j]$；如果把前 $j-1$ 个数选完，那么 mex 就是 $j-1$，所以只能从 $[j,m]$ 中选，就是 $(p-j)\times dp[i-1][j-1]$。

```cpp
#include <bits/stdc++.h>
#define int long long
const int N= 2e5+ 10, M= 2e5+ 10, inf= 1e9+ 10, mod= 998244353;
inline int read() {
    int x= 0, f= 1;
    char ch= getchar();
    for (; ! isdigit(ch); ch= getchar()) if (ch== '-') f= -1;
    for (; isdigit(ch); ch= getchar()) x= (x<< 3)+ (x<< 1)+ (ch^ 48);
    return x*= f;
}
using namespace std;
int n, m, a[N], dp[5010][5010], p;
signed main() {
	n= read(), m= read(), p= m+ 1; 
	for ( int i= 1; i<= n; i++) a[i]= read();
	if (m>= n) {
		int ans= 1;
		for ( int i= 1; i<= n; i++) if (! a[i]) ans= ans* (p- 1)% mod;
		cout<<ans;
		return 0;
	}
	dp[0][0]= 1;
	for ( int i= 1; i<= n; i++) {
		if (a[i]) for ( int j= 1; j<= p; j++) dp[i][j]= dp[i- 1][j- 1];
		else for ( int j= 1; j<= p; j++) dp[i][j]= (dp[i][j]+ j* dp[i- 1][j]% mod+ (p- j)* dp[i- 1][j- 1])% mod;
	}
	int ans= 0;
	for ( int i= 1; i<= p; i++) ans= (ans+ dp[n][i])% mod;
	cout<<ans;
}
```

---

### 题解 8：ARC170C 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2024-02-06 15:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8ugvrer9

因为从 $0$ 开始比较烦，不妨修改 $\operatorname{mex}$ 的定义为最小的没有出现的**正**整数。别忘记 $m\leftarrow m+1$。

一个比较有用个性质就是 $\operatorname{mex}$ 不会超过 $n$，说明记录在 $1\sim n$ 中不同的数字有多少个就好了。

想到这一个点，主要思路就是把 $n+1\sim m$ 压缩到 $n+1$ 这一个点。

记 $f_{i,j}$ 表示前 $i$ 个，在 $1\sim n$ 之间的有多少个数字。

转移显然的。

简单地说，如果 $s_i=1$，那么就必然在 $1\sim n$ 之间且不一样。

否则，分类讨论一下需不需要增加个数即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 5005, mod = 998244353;
int f[N][N], n, sum, ans, m, up, a[N];
signed main(){
	scanf("%lld%lld", &n, &m);
	for(int i = 1; i <= n; i++) scanf("%lld", &a[i]);
	m++;
	up = min(n, m);
	f[0][0] = 1;
	for(int i = 1; i <= n; i++){
		if(a[i] == 1){
			for(int j = 1; j <= up; j++) f[i][j] = f[i - 1][j - 1];
			continue ;
		}
		for(int j = 0; j <= up; j++){
			if(j) f[i][j] += f[i - 1][j - 1] * (up - j) % mod;
			(f[i][j] += f[i - 1][j] * (m - up + j) % mod) %= mod;
		}
	}
	for(int j = 0; j <= up; j++) (ans += f[n][j]) %= mod;
	printf("%lld\n", ans);
	return 0;
}
```

---

### 题解 9：ARC170C

- 作者：Xiphi（UID 667250）
- 发布时间：2024-01-21 22:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hbp1c8pb

有点东西。

首先观察样例，发现答案是 $m^k$，其中 $k$ 表示 $s$ 中 $0$ 的个数。但手玩之后发现这只在 $n-2\le m$ 且 $2 \le n$ 时满足。

那么就考虑 $dp$。发现过程中如果记录 $\rm mex$ 的话枚举复杂度就是 $O(m)$ 的，无法承受，但事实上有用的东西是“序列中不同的数的个数”而非 $\rm mex$。

设状态 $dp_{i,j}$ 表示填了前 $i$ 个数且不同个数为 $j$ 的方案数。

考虑以下两种情况：

- $s_i=1$，则 $dp_{i,j}=dp_{i-1,j-1}$。

- $s_i=0$，这样又要分两种情况：

 1. 不同值个数增加，且 $j\neq \min(m+1,n)$ 时（因为这样的话 $j$ 就不可能增加），$dp_{i,j}=dp_{i-1,j-1}\times(m-j+1)$。
 2. 不同值个数不增加，$dp_{i,j}=dp_{i-1,j}\times j$。
 
 然后最终答案就是 $\sum_{i=0}^{\min(n,m+1)} dp_{n,i} $。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5005,p=998244353;
int n,m,a[N],f[N][N];
signed main(){
//	freopen("test.in","r",stdin);
//	freopen("test.out","w",stdout);
	ios::sync_with_stdio(false);
    cin.tie(0);
	cin>>n>>m;
	f[0][0]=1;
	for(int i=1;i<=n;++i) cin>>a[i];
	for(int i=1;i<=n;++i){
		for(int j=0;j<=min(m+1,n);++j){
			if(a[i]&&j)
				f[i][j]=f[i-1][j-1];
			else{
				if(1<=j&&j<=m)
					f[i][j]=(f[i][j]+f[i-1][j-1]*1ll*(m-j+1)%p)%p;
				f[i][j]=(f[i][j]+f[i-1][j]*1ll*j%p)%p;
			}
		}
	}
	int ans=0;
	for(int i=0;i<=min(m+1,n);++i)
		ans=(ans+f[n][i])%p;
	cout<<ans;
	return 0;
}
```

---

### 题解 10：ARC170C Prefix Mex Sequence 题解

- 作者：Coffee_zzz（UID 744687）
- 发布时间：2025-12-09 22:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/al04jifo

首先考虑 $n \le m$ 的情况：

- 若 $s_i=1$，则 $a_i$ 只有前缀 $\operatorname{mex}$ 一种选择方案；
- 若 $s_i=0$，则 $a_i$ 除了前缀 $\operatorname{mex}$ 都可以选，共有 $m-1$ 种选择方案。

直接将每个数的方案数相乘即可得到总方案数。

接着考虑 $n \gt m$ 的情况。相比于 $n \le m$ 的情况，此时唯一不同的点在于，$a_i$ 的前缀 $\operatorname{mex}$ 可能等于 $m+1$，导致方案数发生变化。具体地，仍然考虑分类讨论：

- 若 $s_i=1$：
  - 若 $a_i$ 的前缀 $\operatorname{mex}$ 小于等于 $m$，则 $a_i$ 只有前缀 $\operatorname{mex}$ 一种选择方案；
  - 若 $a_i$ 的前缀 $\operatorname{mex}$ 等于 $m+1$，则没有满足条件的选择方案；
- 若 $s_i=0$：
  - 若 $a_i$ 的前缀 $\operatorname{mex}$ 小于等于 $m$，则 $a_i$ 除了前缀 $\operatorname{mex}$ 都可以选，共有 $m-1$ 种选择方案；
  - 若 $a_i$ 的前缀 $\operatorname{mex}$ 等于 $m+1$，则所有数都可以选，共有 $m$ 种选择方案。

于是我们可以发现一个关键性质：我们只关心当前的前缀 $\operatorname{mex}$ 是否等于 $m+1$，即是否 $0 \sim m$ 的数都被选过了。

那么我们就可以进行 dp 了。设 $f_{i,j}$ 表示考虑到第 $i$ 个数，且 $0 \sim m$ 中有 $j$ 个数被选过的方案数。初始化 $f_{0,0}=1$，转移时考虑分类讨论：

- 若 $s_i=1$，则 $f_{i,j+1}\leftarrow f_{i,j+1}+f_{i-1,j}$；
- 若 $s_i=0$：
  - 选择一个没有被选择过的，不为前缀 $\operatorname{mex}$ 的数，$f_{i,j+1} \leftarrow f_{i-1,j} \times \max(m-j,0)$；
  - 选择一个选择过的数，$f_{i,j} \leftarrow f_{i-1,j} \times j$。

设 $k=\min(m+1,n)$，答案即为 $\sum\limits_{j=0}^{k} f_{n,j}$。

时间复杂度 $\mathcal O(n^2)$。

```c++
const int N=5005,mod=998244353;
int n,m,s[N],f[N][N],ans;
void add(int &a,int b){
	a+=b;
	if(a>=mod) a-=mod;
}
void solve(){
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>s[i];
	f[0][0]=1;
	for(int i=1;i<=n;i++){
		if(s[i]==0){
			for(int j=0;j<i;j++){
				add(f[i][j+1],1ll*f[i-1][j]*max(m-j,0)%mod);
				add(f[i][j],1ll*f[i-1][j]*j%mod);
			}
		}
		else for(int j=0;j<i;j++) add(f[i][j+1],f[i-1][j]);
	}
	for(int j=0;j<=min(n,m+1);j++) add(ans,f[n][j]);
	cout<<ans<<endl;
}
```

---

### 题解 11：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：wangtairan114（UID 1023189）
- 发布时间：2025-07-23 13:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1pihlpw3

[洛谷传送门](https://www.luogu.com.cn/problem/AT_arc170_c)

[AT传送门](https://atcoder.jp/contests/arc170/tasks/arc170_c)

## 题意
给定一个长度为 $N$ 的序列 $S$，每个元素为 $0$ 或 $1$。给定一个数 $m$，要求构造序列 $A$，使得 $\forall1\le i \le n$，有 $A_i \in [0,m]$，且当且仅当 $S_i=1$时，$A_i=\mathrm{mex}((A_1,A_2,\dots A_{i-1}))$。

## 思路
我们不考虑 $\mathrm{mex}$ 的具体值，只考虑在它之前选了多少个数。

当 $n \le m+1$ 时，不论我们怎么选，每一位选择时总有数没被我们选过。遍历到点 $i$ 时，若 $S_i=1$，则只能选择前缀 $\mathrm{mex}$ 值，只有一种选法。同理，若 $S_i=0$，有 $m$ 种选法。

若 $n> m+1$，则我们设计 dp 状态 $dp_{i,j}$ 表示点 $i$ 时区间 $[1,i]$ 选择了 $j$ 个数。若 $S_i=1$ 时，只能选 $\mathrm{mex}$，$dp_{i,j}=dp_{i-1,j-1}$。当 $S_i=0$，可以从已经选择的数值中选一个，或者从未选择的数中选择一个不为 $\mathrm{mex}$ 的数。因此，有 $dp_{i,j}=(m+1-j)dp_{i-1,j-1}+j dp_{i-1,j}$。

初始状态 $dp_{0,0}=1$。最终答案为 $\sum _{i=1}^{m+1}dp_{n,i}$。

时间复杂度 $O(n\min(n,m))$。

## 代码
```
#include <bits/stdc++.h>
using namespace std;
#define INF 0x3f3f3f3f3f3f3f3fll
#define IINF 0x3f3f3f3f
#define DINF 10000000
#define ll long long
#define sc scanf
#define pr printf
#define v1 first
#define v2 second
#define lowbit(x) ((x)&(-x))
const int N=5e3+5;
ll dp[N][N];
int n,m;
int s[N];
const ll mod=998244353;
int main() {
    sc("%d%d",&n,&m);
    for (int i=1; i <= n; i++)
        sc("%d",&s[i]);
    m++;
    if (n<=m) {
        ll ans=1;
        for (int i=1; i <= n; i++)
            if (!s[i])ans=ans*(m-1)%mod;
        return 0;
    }
    dp[0][0]=1;
    for (int i=1; i <= n; i++) {
        for (int j=1; j <= m; j++) {
            if (s[i])
                dp[i][j]=dp[i-1][j-1];
            else {
                dp[i][j]+=dp[i-1][j-1]*(m-j)%mod;
                dp[i][j]%=mod;
                dp[i][j]+=dp[i-1][j]*j%mod;
                dp[i][j]%=mod;
            }
        }
    }
    ll ans=0;
    for (int i=1;i <= m; i++)
        ans=(ans+dp[n][i])%mod;
    cout << ans;
    return 0;
}
```

---

### 题解 12：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2024-11-20 16:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bd3m5d6y

定睛一看，这个限制很松啊，是不是 $S_i = 1$ 只有一种填法，$S_i = 0$ 有 $m$ 种填法就做完了啊？

怎么可能，注意到你前面乱填的话后面填 $S_i = 1$ 就没法填了。

但是注意到 $m+1 \geq n$ 时，不会出现上面的情况，可以简单算，下面考虑 $m+1 < n$ 怎么做。

由于限制合法的是还有没有数填，所以不放 $dp_{i,j}$ 表示考虑前 $i$ 个限制，已经填了 $j$ 种数的方案，假若 $S_i = 0$ 时有 $dp_{i,j} = dp_{i-1,j-1} \times (m+1-(j-1)-1) + dp_{i-1,j} \times j$，当 $S_i = 1$ 时 $dp_{i,j} = dp_{i-1,j-1}$，直接转移的时间复杂度是 $O(n^2)$，可以通过。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
//#define lowbit(x) (x&(-x))
//#define bp push_back
//#define sz size
//#define cl clear
const int maxn = 5e3+114;
int n,m;
int S[maxn];
int dp[maxn][maxn];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>S[i];
	if(m+1>=n){
		int res=1;
		for(int i=1;i<=n;i++){
			if(S[i]==0) res=res*m%mod;
		}
		cout<<res<<'\n';
	}else{
		dp[0][0]=1;
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m+1;j++){
				if(S[i]==0){
					dp[i][j]=(dp[i-1][j-1]*(m+1-(j-1)-1)%mod+dp[i-1][j]*j%mod)%mod;//前面填过 前面没填过 
				}else{
					dp[i][j]=dp[i-1][j-1];
				}
			}
		}
		int res=0;
		for(int j=1;j<=m+1;j++) res=(res+dp[n][j])%mod;
		cout<<res<<"\n";
	}
	return 0;
}
```

---

### 题解 13：题解：AT_arc170_c [ARC170C] Prefix Mex Sequence

- 作者：std_qwq（UID 926212）
- 发布时间：2024-10-12 14:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i9k2hmx0

### 思路

题目询问方案数。事实上，**我们并不在乎具体填了什么数字**，我们只需在乎我们在填入第 $i$ 个数字的时候**有多少个选项可选**。

$\operatorname{mex}$ 操作的特点在于**选择当前选择的集合的补集中的最小值**（有点绕口，请读者自行断句理解）。对 $a_{i}=1$，如果补集不为空，则只有一种选择。反之，假设补集中有 $s$ 个元素，当前选择的集合有 $c$ 个元素，就有 $s-1+c$ 种选择。 这启发我们按照**目前选择了多少个元素**进行状态设计进行 dp。值得注意的是，因为数据范围是  $1 \le N \le 5000,0 \le M \le 10^{9}$，我们不考虑“还剩多少元素”这种状态设计。

### 状态设计
设 $f_{i,j}$ 为：考虑前 $i$ 个数字，占用 $[0,m]$ 中 $j$ 个整数的方案数（$j\le i$ 且 $j\le m+1$）。则答案是：
$${\textstyle \sum_{i=1}^{\min(m+1,n)}f_{n,i}} $$ 

### 初始化与状态转移
$$ f_{0,0}=1 $$

$$f_{i,j}=\left\{\begin{matrix}f_{i-1,j-1},\space a_{i}=1, \\j\times f_{i-1,j}+(m+1-j)\times f_{i-1,j-1},\space a_{i}=0.\end{matrix}\right.$$

### 参考代码
事实上可以压缩掉 $i$ 这一维，但是以下代码并没有这样做。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5010,M=998244353;
//突发奇想：实际上不在乎具体方案，在于可选选项的个数
//f[i][j]:1~i中[0,m]的占用个数j>0
//a[i]=1 -> f[i][j]=f[i-1][j-1]
//a[i]=0 -> f[i][j]= j*f[i-1][j]+(m+1-j)f[i-1][j-1]*[j>0] if j<m+1
//                   (m+1)*f[i-1][m+1] if j=m+1
typedef long long ll;
ll f[N][N];
int a[N],n,m;
int main(){
    cin>>n>>m;
    for(int i=1;i<=n;i++)cin>>a[i];
    f[0][0]=1;
    for(int i=1;i<=n;i++)
        for(int j=min(m+1,i);j>0;j--)
            if(a[i])f[i][j]=f[i-1][j-1];
            else f[i][j]=(j*f[i-1][j]%M+(m+1-j)*f[i-1][j-1]%M)%M;
    ll ans=0;
    for(int i=1;i<=min(m+1,n);i++)(ans+=f[n][i])%=M;
    cout<<ans;
}
```
若能帮到各位，在下荣幸之至qwq。

---

### 题解 14：AT_arc170_c Prefix Mex Sequence

- 作者：int_R（UID 469312）
- 发布时间：2024-01-26 08:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nqlyvibc

[更好的阅读体验](https://www.cnblogs.com/int-R/p/17980822/AT_arc170_c)

[原题链接](https://www.luogu.com.cn/problem/AT_arc170_c)

发现所有的限制都只跟已经使用的数字个数有关，故记 $f_{i,j}$ 为前 $i$ 个数，使用了 $j$ 个数的方案数。

当 $s_i=0$，可以填已经出现过的数，也可以填没有出现过但并非当前 $\operatorname{mex}$ 的数，即 $f_{i,j}=f_{i-1,j}\times j +f_{i-1,j-1}\times (m-(j-1))$。

当 $s_i=1$，只能填 $\operatorname{mex}$ 所以 $f_{i,j}=f_{i-1,j-1}$。

最后答案是 $\sum\limits_{i=0}^{\min(n,m+1)} f_{n,i}$

```cpp
#include<stdio.h>
#include<iostream>
#include<algorithm>
#define int long long
using namespace std;
const int MAXN=5e3+10,MOD=998244353;
int n,m,s[MAXN],f[MAXN][MAXN],now,ans;
signed main()
{
    cin.tie(0),cout.tie(0);
    ios::sync_with_stdio(0);
    cin>>n>>m;f[0][0]=1;
    for(int i=1;i<=n;++i)
    {
        cin>>s[i];
        if(!s[i])
        {
            for(int j=0;j<=n;++j)
            {
                f[i][j]=(f[i][j]+f[i-1][j]*j%MOD)%MOD;
                if(m-j>=0)
                    f[i][j+1]=f[i-1][j]*(m-j)%MOD;
            }
        }
        if(s[i])
        {
            for(int j=0;j<=n;++j)
                f[i][j+1]=f[i-1][j];
            ++now;
        }
    }
    for(int j=0;j<=min(n,m+1);++j)
        ans=(ans+f[n][j])%MOD;
    cout<<ans<<'\n';return 0;
}
```

---

### 题解 15：[ARC170C] Prefix Mex Sequence 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2024-01-25 21:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hp6d0px5

明天是 THUWC，写个题解涨涨 RP。

显然我们只关心选中的是不是 $\operatorname{mex}$，所以我们考虑有哪些有关的内容。

首先，如果一个数字 $a_i\geq n$，那么这个数字就浪费了，因为这绝对不会影响到 $\operatorname{mex}$，你就算放 $[0,n-1]$ 这个区间 $\operatorname{mex}$ 也才是 $n$ 啊！

如果我们知道了 $[0,n-1]$ 有几个数字，我们发现就可以转移了。

所以我们状态只需要记录两个，一个是当前处理到第几个数字，一个是 $[0,n-1]$ 里选中的数量。

什么情况会增加选种的数量？

- 当强制选 $\operatorname{mex}$ 的时候。
- 随便选的时候没有选选过的位置。

然后直接转移就行，记得统计答案的时候变量 $i\leq m+1$。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define pb push_back
#define pLL pair<LL,LL>
#define fir first
#define sec second
using namespace std;
const LL N=5e3+5;
// const LL K;
// const LL M;
const LL mod=998244353;
LL n,m,s[N],f[N][N],ans;
void Add(LL &x,LL y)
{
    x=(x+y+mod)%mod;
}
int main()
{
    scanf("%lld%lld",&n,&m);
    for(int i=1;i<=n;i++)
    {
        scanf("%lld",&s[i]);
    }
    m=m%mod;
    f[0][0]=1;
    for(int i=1;i<=n;i++)
    {
        for(int j=0;j<=n;j++)
        {
            if(s[i]==1)
            {
                if(j)Add(f[i][j],f[i-1][j-1]);
            }
            else
            {
                Add(f[i][j],f[i-1][j]*j%mod);
                if(j)Add(f[i][j],(m-j+1+mod)%mod*f[i-1][j-1]);
            }
        }
    }
    for(int i=0;i<=n&&i<=m+1;i++)
    {
        Add(ans,f[n][i]);
    }
    printf("%lld",ans);
}
//RP++
```

---

### 题解 16：ARC170C

- 作者：快乐的大童（UID 448884）
- 发布时间：2024-01-23 21:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ogrlqlvr

### 题意简述
有长度为 $n$ 的 $s_i=0/1$，求满足下列条件的长度为 $n$ 的序列 $a$ 的个数，对 $998244353$ 取模：

- $\forall i,0\le a_i\le m$
- 当 $s_i=0$ 时，$a_i\not=\operatorname{mex}(a_1,a_2,\cdots,a_{i-1})$
- 当 $s_i=1$ 时，$a_i=\operatorname{mex}(a_1,a_2,\cdots,a_{i-1})$


数据范围：$n\le 5000,m\le 10^9$。




### 分析

首先简单分析下发现 $ans=m^k$，$k$ 为 $s_i=0$ 的 $i$ 的个数（当 $s_i=1$ 时只有一种填法，当 $s_i=0$ 时只有一种填法不能选）。

然后我们发现在 $m$ 较大时该结论正确（实际上是 $m\ge n-1,n\ge 2$ 时正确，代码中为 $m\ge n$，实际上去掉这个特判也不影响正确性）。

~~以上跟正题没有什么关系，下面进入正题。~~

当 $s_i=1$ 时，能填进去的数唯一。问题主要在于如何合理的设计 dp 状态处理掉 $s_i=0$ 的情况。

发现一个 $s_i=0$ 的连续段中不能填的数一定。因为在填前面的数时，由于不能填 mex，故 mex 一直没有发生改变。

而且我们发现值和值之间没有太大的本质区别，我们也不需要知道 mex 具体是几，仅仅知道那个数不能填。由此设 $f_{i,j}$ 表示前 $i$ 个数中出现了 $j$ 种不同的数字的方案数。

转移：

- $s_i=0:f_{i,j}\leftarrow f_{i-1,j-1}$，因为此时只能强制填 mex，而 mex 在之前必定没出现过。
- $s_i=1:f_{i,j}\leftarrow f_{i-1,j}\times j+f_{i-1,j-1}\times(m-j)$，因为此时可以填 $j$ 种出现过的数字，也可以填 $m-j+1$ 种没有出现过的数字，但不能填 mex，而 mex 在之前必定没出现过，所以可以填 $m-j$ 种数字。

由于 $n$ 个值里面至多有 $n$ 个不同值，故时间复杂度 $O(n^2)$。

[code](https://atcoder.jp/contests/arc170/submissions/49554905)

---

