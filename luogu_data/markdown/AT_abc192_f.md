# AT_abc192_f [ABC192F] Potion

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 枚举
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc192_f

## 题目描述

有 $N$ 种素材，第 $i$ 种素材具有 $A_i$ 的魔力值。

魔法使高桥君打算从中选择至少一种素材进行合成，制作出药水。

如果用 $k$ 种素材合成药水，则药水在合成后的初始魔力值为所选素材的魔力值之和，并且每经过 $1$ 单位时间，魔力值会增加 $k$。注意，魔力值的增加是离散的，而不是连续的。

高桥君只允许在时刻 $0$ 合成一次素材。请问，最早在什么时候可以获得魔力值恰好为 $X$ 的药水？

可以证明，在给定的约束下，一定存在能够合成出魔力值恰好为 $X$ 的药水的方法。

## 输入格式

输入通过标准输入给出，格式如下：

> $N\ X\ A_1\ \ldots\ A_N$

## 输出格式

输出能够获得魔力值恰好为 $X$ 的药水的最早时刻。

## 样例

### 样例输入 #1

```text
3 9999999999
3 6 8
```

### 样例输出 #1

```text
4999999994
```

### 样例输入 #2

```text
1 1000000000000000000
1
```

### 样例输出 #2

```text
999999999999999999
```

## 提示

## 限制条件

- $1 \leq N \leq 100$
- $1 \leq A_i \leq 10^7$
- $10^9 \leq X \leq 10^{18}$
- 所有输入均为整数

## 样例解释 1

如果合成素材 $1$ 和素材 $3$，则药水在时刻 $0$ 的魔力值为 $3+8=11$，每经过 $1$ 单位时间，魔力值增加 $2$，因此在时刻 $4999999994$ 时魔力值为 $9999999999$，这是最早的时刻。  
如果合成素材 $1,2,3$，则药水在时刻 $3333333327$ 时魔力值为 $9999999998$，在时刻 $3333333328$ 时魔力值为 $10000000001$，无法恰好得到 $9999999999$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：[ABC192F] Potion

- 作者：_BACKFIRE_（UID 804757）
- 发布时间：2023-06-03 13:43
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/b6bnidb8

思路——dp

### 前言

为了纪念长沙市一中第二次思维训练。

## 分析

选取 $s$ 个数，不难想到如果想有解，我们就需要选取的 $s$ 个数的和 $sum$，需要满足以下条件    
$$x-sum\bmod s=0$$

那么我们可以使用一个三维数组 $f_{i,j,k}$ 来进行 **dp**。

注：$i$ 枚举现在选取第几个，$j$ 枚举已经选了几个了，$k$ 枚举 **余数**。

因为我们想要开始就最大，所以我们需要找到 **每个余数** 的 $\operatorname{max}$。

状态转移方程如下

$$\left\{\begin{matrix}
f_{i,j,k} = f_{{i-1},j,k}
 \\f_{i,j,k} = f_{{i-1},{j-1},{k+s-(a_{i-1}\bmod s)\bmod s}}+a_i & f_{{i-1},{j-1},{k+s-(a_{i-1}\bmod s)\bmod s}}\neq -1
\end{matrix}\right.
$$

最后答案统计就是

$$ans=\min(ans,x-f_{n,s,{x\bmod s}}{\div} s)$$

## AC Code

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

ll f[101][101][100], a[101];

int main()
{
	int n;
	ll x, ans;
	cin>>n>>x;
	for(int i = 0;i < n;i++)
		cin>>a[i];
	ans = x;
	for(int s = 1;s <= n;s++){//枚举选几个 。 
		memset(f,-1,sizeof(f));
		f[0][0][0] = 0;
		for(int i = 1;i <= n;i++){//枚举现在考虑的。 
			f[i][0][0] = 0;
			for(int j = 1;j <= s;j++)//枚举已经选了几个 
				for(int k = 0; k < s;k++){//枚举余数。 
					f[i][j][k] = f[i - 1][j][k];
					if(f[i - 1][j - 1][(k + s - (a[i - 1] % s)) % s] != -1)
						f[i][j][k] = max(f[i][j][k],f[i - 1][j - 1][(k + s - (a[i - 1] % s)) % s] + a[i - 1]);
				}
		}
		if(f[n][s][x%s] != -1)
			ans = min(ans,(x - f[n][s][x%s]) / s);
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 2：题解：AT_abc192_f [ABC192F] Potion

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2024-09-08 11:24
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/lu1q1so3

一种与众不同的 dp。

考虑暴力 dp，令 $f(i,j,k,l)$ 表示前 $l$ 个数中取 $i$ 个数的和在模 $j$ 下余 $k$ 的最大的和，然后暴力转移，此时空间 $O(n^4)$，时间 $O(n^5)$，然后发现空间可以滚掉，然后空间变成了 $O(n^3)$，然后发现时间好像不好优化。但是只要加上剪枝就可以通过这题。

剪枝一：显然只有存在 $f(i-1,j,(k-a_l)\bmod j,l-1)$ 才有可能转移。

剪枝二：容易发现 $f$ 数组在前三维相同的情况下，数据单调不减，因此只需要在更新 $f$ 的时候判断是否能更新，如果不能更新，后面的也一定不能更新。

接着证明一下 $f$ 数组在前三维相同的情况下，数据单调不减。容易发现，$f(i,j,k,l)$ 要么是 $f(i,j,k,l-1)$，要么包含 $a_l$，因此一定不小于 $f(i,j,k,l-1)$。

也可以用线段树优化，但是这样是稳定 $O(n^4\log n)$，无法通过此题。

AC 记录：https://www.luogu.com.cn/record/176263173

注：希望有神犇能证明其复杂度正确，或者给出 hack，如果有神犇会，可以发在评论区。

---

### 题解 3：题解：AT_abc192_f [ABC192F] Potion

- 作者：belief_honor_CC（UID 742754）
- 发布时间：2025-07-24 16:11
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/bj2eduwi

我们考虑从式子出发 $sum+Kt=x$，给两边同时取模 $K$，$sum\bmod K=x\bmod K$，即 $sum$ 和 $x$ 在模 $K$ 意义下同余，并要使 $sum$ 尽可能大，不难想到思路：枚举 $K$，用 $dp_{i,j,k}$ 表示考虑前 $i$ 个物品，取了 $j$ 个，这些物品的魔法值总和$\bmod K=k$，于是就有了状态转移式。
$$dp_{i,j,k}=dp_{i-1,j-1,(k-a_i\bmod K+K)\bmod K}+a_i$$

附赠代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=110;
int n,a[N];
long long m,dp[N][N][N];
//dp[i][j][k]:当前枚举到i，选了j个物品，魔法值%K=k的魔法值max 
int main(){
	scanf("%d%lld",&n,&m);
	for(int i=1;i<=n;++i){
		scanf("%d",&a[i]);
	}
	long long ans=m;
	for(int K=1;K<=n;++K){
		memset(dp,-1,sizeof(dp));
		for(int i=1;i<=n;++i){
			dp[i][1][a[i]%K]=a[i];//注意初始化
			for(int j=1;j<=n;++j){
				for(int k=0;k<K;++k){
					dp[i][j][k]=max(dp[i][j][k],dp[i-1][j][k]);
					if(dp[i-1][j-1][(k-a[i]%K+K)%K]!=-1){//注意两次取模，下同
						dp[i][j][k]=max(dp[i][j][k],dp[i-1][j-1][(k-a[i]%K+K)%K]+a[i]);
					}
				}
			}
		}
		if(dp[n][K][m%K]!=-1){//注意判断
			ans=min(ans,(m-dp[n][K][m%K])/K);
		}
	}
	printf("%lld",ans);
}
```

---

### 题解 4：ABC192F

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2023-06-03 13:16
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/aitp5aae

首先考虑枚举 $k$。

然后我们发现假如最开始选出的数和为 $sum$，答案为 $ans$ 有：

$sum + ans \times k = X$。

所以 

$sum \bmod k = X \bmod k$。

又因为 $ans = \frac{X - sum}{k}$。

所以我们要尽可能最大化 $sum$。

那么问题变成从序列中选出一些数使得它们的和对某个数取模的值等于某个数的前提下最大化它们的和，那么设计状态 $dp_{i,j}$ 表示前 $i$ 个数且它们的和模 $k$ 为 $j$ 的前提下最大的和。

然后去暴力转移即可，总复杂度 $O(n^4)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 114;
int a[maxn],n,anser=1000000000000000007; 
int X;
int dp[maxn][maxn][maxn];
void sol(int k){
	for(int i=0;i<maxn;i++){
		for(int p=0;p<maxn;p++){
			for(int j=0;j<maxn;j++) dp[i][p][j]=0;
		}
	}
	for(int i=1;i<=n;i++){
		dp[i][1][a[i]%k]=a[i];
		for(int p=1;p<=n;p++){
			for(int j=0;j<k;j++){
				if(dp[i-1][p-1][(j-(a[i]%k)+k)%k]!=0)
					dp[i][p][j]=max(dp[i-1][p][j],max(dp[i-1][p-1][(j-(a[i]%k)+k)%k]+a[i],dp[i][p][j]));
				else
					dp[i][p][j]=max(dp[i-1][p][j],dp[i][p][j]);
			}	
		}
	}
	if(dp[n][k][X%k]==0) return ;
	anser=min(anser,(X-dp[n][k][X%k])/k);
}
signed main(){
	cin>>n>>X;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++) sol(i);
	cout<<anser;
}
```

---

### 题解 5：题解：AT_abc192_f [ABC192F] Potion

- 作者：cmrhhh（UID 572587）
- 发布时间：2025-07-27 21:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h9vp3oky

### [AT_abc192_f [ABC192F] Potion - 洛谷](https://www.luogu.com.cn/problem/AT_abc192_f)

**观察**得：

$sum +kt=X$

其中 $sum,k,t,X$ 分别指：选了 $k$ 个数的和，选了 $k$ 个数，需要 $t$ 天，题目所给。

我们设计状态，$dp_{i,j}$ 表示前 $i$ 个数选了 $j$ 个数的最小天数。

**观察**得：我们知道天数 $t$ 和几个数 $k$ 就知道 $sum$。

$t=\frac{X-sum}{k}$

再**观察**：当几个数 $k$ 一定，合法的 $sum$ 得最大。和状态不冲突。

但是我们发现两个条件很难同时满足：

1. $sum$ 最大
2. $sum$ 合法。即 $t$ 为整数。

和状态有所冲突，我们需要添加状态，和同余有关。

设计 $dp_{i,j,k}$ 表示：前 $i$ 个数选了 $j$ 个数，$sum \bmod j= k$ 的最大 $sum$。

发现 $k$ 这里要标定同一个除数。否则会出现这种不知对错的东西：
$$
dp_{i,j,k}=\max dp_{i-1,j-1,(k-a_i)\bmod (j-1)}+a_i\\
$$


我们枚举预计选 $s$ 个。然后进行转移:
$$
dp_{i,j,k}=\max dp_{i-1,j-1,(k-a_i)\bmod s}+a_i\\
$$

#### 注意：

多组 $s$ 清空。变量范围别加太多以致转移不起来。

###  Code:

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=111;
int n,x,a[N];
int dp[N][N][N]/*dp[i][j][k]前i个拿了j个模s为k的最大sum*/;
signed main(){
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>x;
	int ans=1e18,sm=0;
	for(int i=1;i<=n;++i)cin>>a[i];
	for(int s=1;s<=n;++s){
		for(int i =1;i<=n;++i)for(int j=0;j<=n;++j)for(int k=0;k<=n;++k) dp[i][j][k]=0;
		for(int i=1;i<=n;++i){
			dp[i][1][a[i]%s]=a[i];
			for(int p=1;p<=i;++p)  dp[i][1][a[i]%s]=max(dp[p][1][a[i]%s],dp[i][1][a[i]%s]);
			for(int j=1;j<=s;++j){
				for(int k=0;k<s;++k){
					dp[i][j][k]=max(dp[i][j][k],dp[i-1][j][k]);//不拿
					if(dp[i-1][j-1][((k-a[i])%s+s)%s])
						dp[i][j][k]=max(dp[i][j][k],dp[i-1][j-1][((k-a[i])%s+s)%s]+a[i]); //拿
//					cerr<<s<<" "<<i<<" "<<j<<" "<<k<<" "<<dp[i][j][k]<<"\n";
				}
				if(dp[n][s][x%s]&&s==j)ans=min(ans,(x-dp[n][s][x%s])/s);
			}
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 6：AT_abc192_f [ABC192F] Potion 题解

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2024-07-08 08:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/evbfcpdi

### 思路：
题意可转化为 
$$
sum +ans\cdot k = x(sum=\sum_{i\in state} a_i)
$$
即
$$
sum\equiv x\pmod k 
$$
。

显然~~通过直观感受~~，我们确定 $k$ 以后就可以较快地算出关于 $sum$ 的值和合法方案。

又发现数据范围 $n\le100$，时限 $2s$，显然可以 $O(n^4)$ 卡过去。

于是我们有了第一维循环：枚举 $k(0\le k\le n)$。

然后问题就转化成求一个选择序列，使得
$$
sum\equiv x\pmod k 
$$
并且 $sum$ 最大。

发现长得有点像背包，仔细一看还真是背包，于是 dp，设 $dp_{i,j}$ 表示在前 $i$ 个物品中选，容量为 $j$ 的 $sum$ 最大值。

发现第一层循环给了个限制 $k$（即选 $k$ 个数），则再给 $dp$ 数组加一维 $l$ 表示当前已选 $l$ 个数。

dp 式子是裸背包，但是需要加一个表示能否到达的判定。

$dp_{i,j,l}=\max\{dp_{i-1,j,l},dp_{i-1,(j-a_i)\bmod k,l-1}\}$。**不能通过无法到达的点转移**。

$ans=\dfrac{x-sum}{dp_{n,x\bmod k,k}}$。

时间复杂度为 $O(n^4)$。可以卡过去。
### AC 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n, x, a[202], dp[202][202][202], ans = 0x3f3f3f3f3f3f3f3f;
int main() {
	cin >> n >> x;
	for (ll i = 1; i <= n; i ++ ) cin >> a[i];
	for (ll k = 1; k <= n; k ++ ) {
		memset(dp, -1, sizeof dp);
		dp[0][0][0] = 0;
		for (ll i = 1; i <= n; i ++ ) for (ll j = 0; j < k; j ++ ) for (ll l = 0; l <= i; l ++ ) {
			if (dp[i - 1][j][l] != -1) dp[i][j][l] = dp[i - 1][j][l];
			if (l > 0 && dp[i - 1][((j - a[i]) % k + k) % k][l - 1] != -1) dp[i][j][l] = max(dp[i][j][l], dp[i - 1][((j - a[i]) % k + k) % k][l - 1] + a[i]);
		}
		if (dp[n][x % k][k] != -1) ans = min(ans, (x - dp[n][x % k][k]) / k);
	}
	cout << ans;
}
```

---

### 题解 7：题解：AT_abc192_f [ABC192F] Potion

- 作者：Walrus（UID 908424）
- 发布时间：2024-05-18 09:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tpbu3ohx

## ABC192F
题目本意其实是将一个子集枚举改成 DP 的形式。

### Sub 1 暴力
不难想到子集枚举，这里直接给出 Code。
```cpp
cin >> n >> m;
for(int i = 0; i < n; ++i) cin >> a[i];
for(int S = 0; S < (1 << n); ++S) {
	int sum = 0, c = 0;
	for(int i = 0; i < n; ++i) {
		if((S >> i) & 1) sum += a[i], ++c;
	}
	if(!sum) continue;
	if(!((m - sum) % c)) ans = min(ans, (m - sum) / c);
}
cout << ans;
```

### Sub 2 正解
观察到暴力里有一行代码
```cpp
if(!((m - sum) % c)) ans = min(ans, (m - sum) / c);
```

可以发现当这个子集满足条件时一定有
$$m \equiv sum \pmod c$$

同时观察数据范围 $1\leq N \leq 100$，不难想到直接枚举 $c$。

朴素 DP 定义 $dp_{i,j,k}$ 表示前 $i$ 个数已经选了 $j$ 个模 $c$ 为 $k$。

转移式子显而易见讨论选或不选，特别注意定义的是 **$k$ 是拿过之后的模数（当然可以不选）**，故式子如下：
$$dp_{i,j,k}=\max(dp_{i-1,j,k}, dp_{i-1,j-1,(k+c-a_{i}\bmod c)\bmod c}+a_{i})$$

顺带一提，如果有 $i+j \equiv k \pmod c$ 且已知 $i,k,c$，则 $j=(k+c-i\bmod c)\bmod c$。

边界值为 $dp_{i, 0, 0} =0$ 。

答案为 $\min \limits_{1\leq c \leq n} \frac{m-dp_{n,c,m\bmod c}}{c}$。

前提是 $dp_{n,c,m\bmod c}>0$。

## Code
```cpp
#include <bits/stdc++.h>
#define rep(i, j, k) for (int i = j; i <= k; ++i)
#define drep(i, j, k) for (int i = j; i >= k; --i)
#define pb push_back
#define int long long
#define fir first
#define sec second
using namespace std;

const int inf = 1e18 + 1;

inline int read();

const int N = 1e2 + 5;
int n, m, a[N], ans = inf, sum;
int dp[N][N][N];

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(nullptr), cout.tie(nullptr);

    //	freopen("potion.in", "r", stdin);
    //	freopen("potion.out", "w", stdout);

    cin >> n >> m;
    rep(i, 1, n) cin >> a[i];

    rep(len, 1, n) {
        memset(dp, 0xcf, sizeof dp);
        dp[0][0][0] = 0;
        rep(i, 1, n) {
            dp[i][0][0] = 0;
            rep(j, 1, len) {
                rep(k, 0, len - 1) dp[i][j][k] =
                    max(dp[i - 1][j][k], dp[i - 1][j - 1][(k + len - a[i] % len) % len] + a[i]);
            }
        }

        if (dp[n][len][m % len] <= 0)
            continue;

        ans = min(ans, (m - dp[n][len][m % len]) / len);
    }

    cout << ans;

    return 0;
}

inline int read() {
    int x = 0, f = 1;
    char c = getchar();
    while (!(c >= '0' && c <= '9')) {
        if (c == '-')
            f = -1;
        c = getchar();
    }
    while (c >= '0' && c <= '9') x = (x << 1) + (x << 3) + c - '0', c = getchar();
    return x * f;
}
```

时间复杂度 $O(N^4)$。

---

### 题解 8：AT_abc192_f 题解

- 作者：tabelog_AFO（UID 922589）
- 发布时间：2023-06-06 16:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wspt91kr

[ABC192F] Potion / [洛谷](https://www.luogu.com.cn/problem/AT_abc192_f) / [AtCoder](https://atcoder.jp/contests/abc192/tasks/abc192_f)

[更好的阅读体验](https://www.luogu.com.cn/blog/tabelog/solution-at-abc192-f)

#### 题目大意
$N$ 个数 $A_i$ ，要求选出若干个数（假设 $x$ 个，分别为 $A_{a1}, A_{a2}, \dots, A_{ax}$ ），使 $\sum A_{ai} \equiv X \pmod X$ 且 $\dfrac{X - \sum A_{ai}}{x}$ 最小，求出最小值。

#### 思路
枚举所有可能的 $x$ ，分别进行 DP。

设 $f_{i,j,k}$ 为前 $i$ 个数选了 $j$ 个，$\operatorname{mod} x$ 的余数为 $k$ 的 $\sum A_{ai}$ 最大值，则：
$$f_{i,j,k} = \max \{ f_{i-1,j,k}, f_{i-1,j-1,(k-a_i) \pmod x} + a_i\}$$

#### 复杂度
- 时间复杂度 $\Theta(N^4)$
- 空间复杂度 $\Theta(N^3)$

#### 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int MAXN=100;
ll dp[MAXN+1][MAXN+1][MAXN]={},a[MAXN];
inline ll llmax(ll a,ll b) {return (a>b)?a:b;}
inline ll llmin(ll a,ll b) {return (a<b)?a:b;}
int main() {
    int n;ll x,ans;
    scanf("%d%lld",&n,&x);
    for (int i=0;i<n;i++) cin>>a[i];
    ans=x;
    for (int p=1;p<=n;p++) {
        // 初始化
        memset(dp,0xcf,sizeof(dp));
        dp[0][0][0]=0; // 边界条件
        for (int i=1;i<=n;i++) {
            dp[i][0][0]=0; // 边界条件
            for (int j=1;j<=p;j++)
                for (int k=0;k<p;k++)
                    dp[i][j][k]=llmax(dp[i-1][j][k],dp[i-1][j-1][(k+p-(a[i-1]%p))%p]+a[i-1]); // 状态转移
        }
        if (dp[n][p][x%p]>=0)
            ans=llmin(ans,(x-dp[n][p][x%p])/p);
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 9：[ABC192F] Potion 题解

- 作者：Kevin_Mamba（UID 576934）
- 发布时间：2023-06-03 15:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q3fcbf8t

### 题意

给定 $n$ 个数 $a_1,a_2,...,a_n$ 和参数 $X$。

自选一个数 $k(1\le k\le n)$，并且从这 $n$ 个数中任选 $k$ 个数 $b_1,b_2,...,b_k$。

要求 $k\mid X-\sum\limits_{i=1}^kb_i$，并且使得 $\frac{X-\sum\limits_{i=1}^kb_i}{k}$ 最小。

输出这个最小值。

### 解题思路
枚举 $k$。

对于每一个 $k$，设 $b_i=a_i \bmod k$（注意区分与题意中的 $b_i$），$c_1,c_2,...,c_k$ 为所选数的下标。

为了使 $k\mid \sum\limits_{j=1}^na_{c_j}$，条件是 $\sum\limits_{i=1}^n b_{c_i}\equiv X(\bmod\ k)$。

在满足条件的前提下，要使 $\sum\limits_{j=1}^na_{c_j}$ **最大。**

即：

$$ans=\min\limits_{k=1}^n\frac{X-\max\limits_{\sum\limits_{i=1}^n b_{c_i}\equiv X(\bmod k)}\sum\limits_{j=1}^na_{c_j}}{k}$$

其实枚举 $k$ 时只需要求**分数部分**。这时就想到了用**动态规划。**

设 $dp_{i,j}$ 表示选了 $j$ 个数，$i=\sum\limits_{u=1}^jb_{c_u} \bmod k$ 前提下的 $\sum\limits_{u=1}^j a_{c_u}$ 的最大值。其中 $c$ 为下标数组，同上。 

状态转移方程：

$$dp_{i,j}=\max \limits_{u=1}^{n}dp_{(i-b_u)\bmod k,j-1}+a_u$$

最后分数部分就为 $\dfrac{X-dp_{X\bmod k,k}}{k}$。

### 代码实现

复杂度：时间 $O(n^4)$，空间 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
#define il inline
#define re register
#define int long long
using namespace std;

const int N=110;

int n,X,a[N],b[N],dp[N<<1][N],ans=1e18;

signed main() {
	scanf("%lld%lld",&n,&X);
	for(re int i=1;i<=n;i++) {
		scanf("%lld",&a[i]);
	}
	for(re int k=1;k<=n;k++) {
		for(re int i=1;i<=n;i++) {
			b[i]=a[i]%k;
		}
		memset(dp,0,sizeof dp);
		for(re int i=1;i<=n;i++) {
			for(re int j=(k<<1)-1;j>=b[i];j--) {
				for(re int u=k-1;~u;u--) {
					if(j-b[i]==0&&u==0||dp[j-b[i]][u]) dp[j][u+1]=max(dp[j][u+1],dp[j-b[i]][u]+a[i]);
				}
			}
			for(re int j=0;j<k;j++) {
				for(re int u=0;u<=k;u++) {
					dp[j][u]=max(dp[j][u],dp[j+k][u]);
					dp[j+k][u]=0;
				}
			}
		}
		if(dp[X%k][k]) ans=min(ans,(X-dp[X%k][k])/k);
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 10：题解：AT_abc192_f [ABC192F] Potion

- 作者：crz_2025（UID 769006）
- 发布时间：2024-06-24 16:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jqs67ej8

**题意**

选出若干个数 $A_i$，设选出了 $k$ 个且和为 $s$，要使 $s\equiv X \pmod k$ 并且 $\frac{X-s}{k}$ 最小，求最小的 $\frac{X-s}{k}$。

**分析**

根据题意，选择的 $k$ 个物品的魔法值总和 $s$ 存在 $(X-s)\bmod k=0$ 的关系，由于不是很好正面求答案，考虑 DP。

设 $f_{k,i,j,m}$ 是选 $k$ 个物品的情况下，遍历到了第 $i$ 个物品，已经选了 $j$ 个物品，$X\bmod k=m$ 时 $s$ 的最大值。

考虑状态转移方程，一共有两种情况：

1. 不选 $A_i$，则为 $f_{k,i-1,j,m}$。
2. 选 $A_i$，则余数会为 $(k+m-(A_i\bmod k))\bmod k$，$s$ 会加上 $A_i$。

**思路**

DP 状态转移方程：

$$f_{k,i,j,m}=\max(f_{k,i-1,j,m},f_{k,i-1,j-1,(k+m-(a_i\bmod k))\bmod k}+A_i)$$

答案：

$$\min\limits_{1\le k \le n}((X-f_{k,n,k,X\bmod k})\div k)$$

**复杂度**

时间复杂度：$O(N^4)$。

空间复杂度：$O(N^4)$。

---

### 题解 11：题解：AT_abc192_f [ABC192F] Potion

- 作者：z5qr_DeSuWa（UID 936183）
- 发布时间：2025-07-25 11:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zxeb437b

### 题意

在 $N$ 个数里选取任意个数，设个数为 $K$，求 $\frac{X-\sum A_i}{K}$ 最小值。

### 思路

首先可以发现所有数的总和不会超过 $X$。

$N$ 范围较小，考虑枚举选取个数。

设个数为 $K$，求出 $X \bmod K$，记为 $x$；求出 $A_i \bmod K$，记为 $a_i$。我们现在要选出一些数，使它们的总和取模 $K$ 等于 $x$，且选取个数为 $K$ 才能符合要求。

考虑 dp，设 $dp_{i,j,k}$ 表示当前选取到第 $i$ 个数，选了 $j$ 个数，余数为 $k$，选取数的最大值。

边界：$dp_{0,0,0}=0$，$dp_{0,j,k}=- \inf(j>0 \vee k>0)$。

转移：

1. 当前不选，$dp_{i,j,k}=dp_{i-1,j,k}$。
2. 当前选，$dp_{i,j,k}=dp_{i-1,j-1,(k-a_i+K) \bmod \ K}+A_i$。

两者取最大值。

答案为 $dp_{n,K,X}$。

对于每个 $K$ 的情况做一次 dp，计算答案。

时间复杂度 $O(n^4)$，空间复杂度 $O(n^3)$，可以通过。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=105;

int n,a[N];
unsigned long long x,ans=1e18+1;

long long dp[N][N][N];

void DP(int K){
	dp[0][0][0]=0;
	for(int i=1;i<=n;i++)
		for(int j=0;j<=i;j++)
			for(int k=0;k<K;k++){
				if(dp[i-1][j][k]!=-1)
					dp[i][j][k]=dp[i-1][j][k];
				if(j>0&&dp[i-1][j-1][(k-a[i]%K+K)%K]!=-1)
					dp[i][j][k]=max(dp[i-1][j-1][(k-a[i]%K+K)%K]+a[i],dp[i][j][k]);
			}
}

int main(){
	cin>>n>>x;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	for(int i=1;i<=n;i++){
		memset(dp,-1,sizeof(dp));
		DP(i);
		if(dp[n][i][x%i]!=-1)
			ans=min(ans,(x-dp[n][i][x%i])/i);
	}
	cout<<ans;
	return 0;
}
```

---

