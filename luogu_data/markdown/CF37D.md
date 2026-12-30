# CF37D Lesson Timetable

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF37D

## 题目描述

P 某人所在的大学有 $m$ 间教室，$n$ 个小组（$n$ 未知），对于第 $i$ 间教室，初始时有 $x_i$ 组在这个教室，且这个教室最多可以供 $y_i$ 组同时上课。

每组学生第一次上课的教室的编号小于等于第二次上课的教室的编号。

P 某人想为这些小组制定时间表，时间表有 $2n$ 个数，对于每个组，求第一节课和第二节课的教室标号。

你只需要求出共有多少种分组方法，不需求出具体方案。

由于答案可能很大，需要你将输出对 $10^9+7$ 取模。

## 输入格式

第一行包含一个整数 $m$ 表示教室的数量。

第二行包含 $m$ 个以空格分隔的整数 $x_i$ 表示教室中的小组数量。

第三行包含 $m$ 以空格分隔的整数 $y_i$ 表示教室中可同时容纳的最大人数。

## 输出格式

在单行输出问题的答案（计划表的数量取模 $10^9+7$）。

## 样例

### 样例输入 #1

```text
3
1 1 1
1 2 3
```

### 样例输出 #1

```text
36
```

### 样例输入 #2

```text
3
1 1 1
1 1 1
```

### 样例输出 #2

```text
6
```

## 提示

### 【样例 $2$ 解释】

在第二个样例中，每组的第一课和第二课必须安排在同一教室，因此课程表方案不同取决于每组使用的教室编号的排列上有所不同，故答案为 $3! = 6$。

### 【数据范围与约束】

对于 $100\%$ 的测试数据：

- $1\leq m \leq 100$。

- $0\leq x_i, y_i \leq 100$。

- 保证所有 $x_i \leq y_i$，以及所有 $x_i$ 之和为正且不超过 $1000$。

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：CF37D Lesson Timetable

- 作者：lw393（UID 1033990）
- 发布时间：2026-04-20 20:19
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/iss9wtpl

先考虑编号，我们会发现对于第一节课放在一起的组别，编号是不用区分的，所以编号的个数应当为 $\binom{\sum x_i}{x_1,x_2,\cdots,x_m}$。

我们设这个 $\sum x_i = n$。

我们会发现排第二节课可以 DP 做，处理 $f_{i,j}$ 表示前 $i$ 个教室剩下 $j$ 组没排的方案数，那就可对每个 $f_{i,j}$ 先变成还没排 $i+1$，但是算入了 $i + 1$ 中的 $x_{i+1}$ 组的方案数，即 $g_{i+1,j} = f_{i,j-x_{i+1}}$。

然后考虑转移：

对每个 $g_{i+1,j}$ 枚举分到这个教室多少组，定为 $k$，方案应当为 $\binom{j}{k}$，作为转移系数将贡献分到 $f_{i+1,j-k}$ 上即可。

最终答案应当为 $f_{m,0}$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N = 1e6 + 5, mod = 1e9 + 7;

int fact[N], inv[N];

int fast_power(int a, int b){
	int ans = 1;
	while(b){
		if(b & 1) ans = ans * a % mod;
		a = a * a % mod; b >>= 1;
	}
	return ans;
}

void init() {
	fact[0] = 1; for(int i = 1; i < N; i++) fact[i] = fact[i - 1] * i % mod;
	inv[N - 1] = fast_power(fact[N - 1], mod - 2);
	for(int i = N - 2; i >= 0; i--) inv[i] = inv[i + 1] * (i + 1) % mod;
}
int c(int a, int b) {
	if(a < b || b < 0) return 0;
	return fact[a] * inv[b] % mod * inv[a - b] % mod;
}
int A(int a, int b) {
	if(a < b || b < 0) return 0; 
	return fact[a] * inv[a - b] % mod;
}

void solve() {
	int n; cin >> n;
	vector<int> x(n + 1), y(n + 1);
	for(int i = 1; i <= n; i++) cin >> x[i];
	for(int i = 1; i <= n; i++) cin >> y[i];
	int m = accumulate(x.begin(), x.end(), 0ll);
	vector<int> f(m + 1); f[0] = 1;
	int mul = 1;
	for(int i = 1; i <= n; i++) {
		vector<int> g(m + 1); (mul *= inv[x[i]]) %= mod;
		for(int j = 0; j <= m - x[i]; j++)
			g[j + x[i]] = f[j], f[j] = 0;
		for(int j = 0; j <= m; j++)
			for(int k = 0; k <= min(y[i], j); k++)
				(f[j - k] += g[j] * c(j, k) % mod) %= mod;
	} cout << f[0] * mul % mod * fact[m] % mod << '\n';
}

signed main() {
	init();
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	// For Problem with file IO
	// #ifndef CPH
	//   freopen(".in", "r", stdin);
	//   freopen(".out", "w", stdout);
	// #endif
	int t = 1;
	// cin >> t;
	while(t--) {
		solve();
	}
	return 0;
}
```

---

### 题解 2：题解：CF37D Lesson Timetable

- 作者：woden（UID 1124941）
- 发布时间：2026-05-01 17:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ga9kak3y

我们首先考虑第一节课，不难发现这个问题等价于多重组合数，因此答案就是 $\binom{\sum_{i=1}^{m}{x_i}}{x_1,x_2,\dots,x_m}$。

接下来考虑第二节课，我们发现第 $i$ 间教室的答案只与第一节课在 $i$ 以前的教室的答案有关，因此考虑 DP。设 $f_{i,j}$ 表示前 $i$ 间教室有 $j$ 个小组上课，令 $sum_i=\sum_{j=1}^{i} x_i$。我们枚举有 $k$ 个从 $i$ 以前的教室来的小组，那么可分配给第 $i$ 间教室的小组数为 $pre_i-j+k$，我们要从中选出 $k$ 人，所以转移为 $f_{i,j}\leftarrow f_{i-1,j-k}\cdot \binom{pre_i-j+k}{k}$。

最后将两部分的答案相乘即可。

::::success[code]
```cpp
ll qpow(ll a,ll n,ll p){ll res=1;while(n){if(n&1){res=res*a%p;}a=a*a%p;n>>=1;}return res;}
const int N=1010,M=110,mod=1e9+7;
int n,m;
pii a[N];
ll frac[N],ifrac[N];
ll pre[N];
ll f[M][N];
ll C(int n,int m){
	return frac[n]*ifrac[m]%mod*ifrac[n-m]%mod;
}
int main(){
	cin>>m;
	for(int i=1;i<=m;i++){
		cin>>a[i].fi;
		n+=a[i].fi;
		pre[i]=pre[i-1]+a[i].fi;
	}
	for(int i=1;i<=m;i++){
		cin>>a[i].se;
	}
	frac[0]=1;
	for(int i=1;i<=n;i++){
		frac[i]=frac[i-1]*i%mod;
	}
	ifrac[n]=qpow(frac[n],mod-2,mod);
	for(int i=n-1;i>=0;i--){ 
		ifrac[i]=ifrac[i+1]*(i+1)%mod;
	}
	ll res=frac[n];
	for(int i=1;i<=n;i++){
		res=res*ifrac[a[i].fi]%mod;
	}
	f[0][0]=1;
	for(int i=1;i<=m;i++){
		for(int j=0;j<=pre[i];j++){
			for(int k=0;k<=min(a[i].se,j);k++){
				f[i][j]=(f[i][j]+f[i-1][j-k]*C(pre[i]-j+k,k)%mod)%mod;
			}
		}
	}
	cout<<res*f[m][n]%mod<<endl;
	return 0;
}
```
::::

---

### 题解 3：题解：CF37D Lesson Timetable

- 作者：Lyx8058（UID 1135241）
- 发布时间：2026-04-23 19:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m6yi0gje

### 题意

$m$ 个教室，第 $i$ 个教室可以容纳最多 $y_i$ 个人同时上课，初始时第 $i$ 个教室有 $x_i$ 人，初始时 $a$ 教室的人可以移动到 $b$ 教室（当且仅当 $a \leq b$）。

将第 $j$ 个人的初始教室，结束教室列为 $n\times 2$ 的表格，求有多少种不同的表格。答案对 $10 ^ 9 + 7$ 取模。

两个表格不同的条件是当且仅当表格中有一个位置里教室编号不同。

#### 【数据范围与约束】

- $1\leq m \leq 100$。

- $0\leq x_i, y_i \leq 100$。

- $0 < \sum{x_i} \leq 1000$。

- 保证所有 $x_i \leq y_i$。

### 思路

令 $n = \sum_{i = 1} ^ m {x_i}$。

首先考虑初始教室和人的编号相互匹配的方案数。显然答案为 $\binom{n}{x_1, \cdots, x_m}$。

接下来考虑结尾教室的分配方案。

由于已经算了初始教室和学生编号的匹配方案，出于乘法原理的使用考虑，我们可以将在某一教室的学生编号忽略考虑。

定义 $f_{i, j}$ 表示前 $i$ 间教室里，总共有 $j$ 个人在这些教室里面结束行程的方案数。定义一个数组 $pre_i = \sum_{j = 1}^{i} {x_j}$。

推出转移方程（省略取模运算）：

$$
f_{i, j} \leftarrow f_{i, j} + f_{i - 1, j - dx} \times \binom{pre_i - j + dx}{dx}
$$

其中：

$$
1\leq i \leq m，0\leq j \leq pre_i，0\leq dx \leq \min{(y_i, j)}
$$

解释：转移取决于第 $i$ 个教室里有 $dx$ 个之前的教室里的人选择它，即转移方程的 $f_{i - 1, j - dx}$；还要乘上 $\binom{pre_i - j + dx}{dx}$，表示在剩余的 $pre_i - (j - dx)$ 个数里面选择 $dx$ 个数作为以第 $i$ 个教室为结尾的行程。（已忽略其编号差异。）

### 梳理

乘法原理拆分 $1, 2$ 两层。

计算第一层。

计算第二层。这里采用动态规划 dp 的方式。

乘法原理乘起来两个答案。

记得取模。

### 复杂度分析

输入 $O(m)$。

预处理 $\binom{n}{m}$，采用阶乘公式，复杂度 $O(n)$。

一层答案计算为 $O(m)$。

二层动态规划复杂度可以视为 $O(n ^ 2)$。

总复杂度 $O(n ^ 2)$。瓶颈在于动态规划。

$n\leq 10 ^ 3$，显然可以通过本题。

### 代码

```cpp
#include <bits/stdc++.h>

#define int long long
using namespace std;
const int mod = 1e9 + 7;
const int N = 1e2 + 2;
const int W = 1e3 + 3;
int m, x[N], y[N];
int f[N][W];
int ans = 0;
int n;
int Mul[W], Frac[W];
inline int modpow(int a, int b) {
	int ans = 1;
	while (b) {
		if (b & 1) ans = ans * a % mod;
		b = b >> 1;
		a = a * a % mod;
	}
	return ans;
}
inline void init() {
	Mul[0] = 1;
	for (int i = 1; i < W; i++) {
		Mul[i] = Mul[i - 1] * i % mod;
	}
	Frac[W - 1] = modpow(Mul[W - 1], mod - 2);
	for (int i = W - 2; i >= 0; i--) Frac[i] = Frac[i + 1] * (i + 1) % mod;
	ans = 1;
	return ;
}
inline int C(int n, int m) {
	if (n < m) return 0;
	return Mul[n] * Frac[m] % mod * Frac[n - m] % mod;
}
int pre[N];
signed main() {
	ios :: sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> m;
	for (int i = 1; i <= m; i++) {
		cin >> x[i];
		n += x[i];
		pre[i] = pre[i - 1] + x[i];
	}
	for (int i = 1; i <= m; i++) {
		cin >> y[i];
	}
	init();
	// 1 room solve
	ans *= Mul[n];
	for (int i = 1; i <= m; i++) {
		ans = ans * Frac[x[i]] % mod;
	}
	// 2 room solve
	f[0][0] = 1;
	for (int i = 1; i <= m; i++) {
		for (int j = 0; j <= pre[i]; j++) {
			for (int dx = 0; dx <= min(y[i], j); dx++) {
				(f[i][j] += f[i - 1][j - dx] * C(pre[i] - j + dx, dx) % mod) %= mod;
			}
		}
	}
	cout << ans * f[m][n] % mod << '\n';
	return 0;
}
```

---

### 题解 4：CF37D Lesson Timetable 题解

- 作者：2018ty43（UID 145017）
- 发布时间：2022-02-16 20:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oacutexo

**题目大意：** 有 $m$ 间教室，$n$ 个有标号的人，分别安排每个人第一节课与第二节课教室，要求每个人第一节课教室编号小于等于第二节课教室编号。教室 $i$ 在第一节课人数强制要求 $x_i$ 人，第二节课有人数上限 $y_i$ 人，问有多少种安排方案。

### 思路
首先先考虑第一节课，从前往后依次放入 $x_i$ 人，共有 $
\prod_{i=1}^m\binom{\sum_{j=i}^mx_j}{x_i}
$ 种方案。

再考虑第二节课，设 $sum_i$ 表示 $\sum_{j=1}^ix_j$，$f_{i,j}$ 表示前 $i$ 个教室有 $j$ 个人上课的方案数，则有转移方程
$$
f_{i,j}=\sum_{k=0}^{\min(y_i,j)}f_{i-1,j-k}\times\binom{sum_i-j+k}{k}$$
$k$ 意为该课室有 $k$ 个人使用。  
最后 $f_{m,{sum_m}}$ 即为第二节课的方案数。

第一第二节课的方案数相乘即为答案。

### AC代码
```cpp
#include<cstdio>
#define C(a,b) (jc[a]*inv[b]%mod*inv[a-b]%mod)
#define mod 1000000007ll
long long f[109][1009];
int m,x[1009],y[1009];
int sum[1009];
long long jc[1009],jjc[1009];
long long inv[1009];
inline long long fpow(long long a,int b)
{
	long long res(1);
	while(b)
	{
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
long long ans(1),ss;
int main()
{
	f[0][0]=1;
	jc[0]=jjc[0]=inv[0]=1;
	for(int i(1);i<=1000;++i)jc[i]=jc[i-1]*i%mod,jjc[i]=jjc[i-1]*jc[i]%mod;
	for(int i(1000),j(fpow(jjc[1000],mod-2));i>0;--i)
	{
		inv[i]=jjc[i-1]*j%mod;
		j=j*jc[i]%mod;
	}
	scanf("%d",&m);
	for(int i(1);i<=m;++i)scanf("%d",x+i),sum[i]=sum[i-1]+x[i];
	ss=sum[m];
	for(int i(1);i<=m;++i)ans=ans*C(ss,x[i])%mod,ss-=x[i];//求第一节课的方案数
	for(int i(1);i<=m;++i)scanf("%d",y+i);
	//求第二节课的方案数
	for(int i(1);i<=m;++i)
	{
		for(int j(0);j<=sum[i-1];++j)
		{
			for(int k(0);k<=y[i]&&j+k<=sum[i];++k)
			{
				f[i][j+k]=(f[i][j+k]+f[i-1][j]*C(sum[i]-j,k))%mod;
			}
		}
	}
	printf("%d\n",ans*f[m][sum[m]]%mod);
}
```

---

### 题解 5：题解：CF37D Lesson Timetable

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-04-30 17:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ka02cgdf

我们发现第一节课相对独立，可以每次在未被安排的学生 $rst$ 中选 $x_i$ 个上课，代码如下，$tmp$ 即为所求。
```cpp
int rst=sum[m],tmp=1;
for(int i=1;i<=m;i++){
    tmp=tmp*c(rst,x[i])%mod;
    rst-=x[i];
}
```

考虑第二节课，因为每个学生第二节课教室的编号要比第一节课大或等于，所以对于每个教室 $i$，只能从第一节课在 $[1,i]$ 教室中上的学生中取，考虑 dp。

我们设 $dp_{i,j}$ 为第二节课前 $i$ 个教室一共有 $j$ 个学生上课，$sum_i=\sum_{j=1}^{i} x_i$，即第 $i$ 个教室的可选人数，并用 $k$ 表示第 $i$ 个教室上课的人数。

则$[1,i-1]$ 中一共有 $j-k$ 个学生上课（已选），所以可选人数为 $sum_i-(j-k)$，所以当前方案数为 $C_{sum_i-(j-k)}^{x_i}$，故转移方程为
$$
dp_{i,j}=\sum_{k=0}^{\min(j,y_i)}dp_{i-1,j-k}\times C_{sum_i-(j-k)}^{x_i}
$$

答案即 $dp_{m,sum_m}$，注意要乘第一天的方案数。
```cpp
#include<iostream>
#define int long long
using namespace std;
const int N=105,mod=1e9+7;
int m,x[N],y[N],dp[N][N*N],sum[N],frac[N*N],tmp,inv[N*N];
int qpow(int a,int b){
	int ret=1;
	while(b){
		if(b&1)	ret=ret*a%mod;
		b>>=1;
		a=a*a%mod;
	}
	return ret;
}
int in(int x){
	return qpow(x,mod-2);
}
int c(int n,int m){
	return frac[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main(){
	frac[0]=1;
	for(int i=1;i<N*N;i++)	frac[i]=frac[i-1]*i%mod;
	inv[0]=1;
	for(int i=1;i<N*N;i++)	inv[i]=in(frac[i])%mod;
	cin>>m;
	for(int i=1;i<=m;i++){
		cin>>x[i];
		sum[i]=sum[i-1]+x[i];
	}
	for(int i=1;i<=m;i++)	cin>>y[i];
	dp[0][0]=1;
	for(int i=1;i<=m;i++){
		for(int j=0;j<=sum[i];j++){
			for(int k=0;k<=min(j,y[i]);k++){
				dp[i][j]=(dp[i][j]+dp[i-1][j-k]*c(sum[i]-(j-k),k)%mod)%mod;
			}
		}
	}
	int rst=sum[m],tmp=1;
	for(int i=1;i<=m;i++){
		tmp=tmp*c(rst,x[i])%mod;
		rst-=x[i];
	}
	cout<<dp[m][sum[m]]*tmp%mod;
	return 0;
}
```

---

### 题解 6：题解：CF37D Lesson Timetable

- 作者：wangziyang_NORE（UID 1186564）
- 发布时间：2025-08-06 11:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u66sbtsf

### 思路：

发现第一节课和第二节课可以分开算，最后用乘法原理乘起来。

#### 第一节课：

设剩余组数为 $n$，这节课组数为 $m$，每节课的情况数即 $C_{n}^{m}$，答案用乘法原理乘起来，剩余组数可以用后缀和维护。

#### 第二节课：

考虑 DP，$dp_{i,j}$ 表示前 $i$ 间教室有 $j$ 个小组上课的情况数。那么转移即为 $dp_{i,j}=\sum_{k=0}^{\min(y_i,j)}dp_{i-1,j-k}\times C_{sum_i-j+k}^{k}$，其中 $sum_i=\sum_{j=0}^ix_j$。

然后……T了？（时间复杂度是对的，很悬，我也不知道为啥）

换一种转移，$j$ 不再表示前 $i$ 间教室的组数，而是前 $i-1$ 间教室的组数。转移即为 $dp_{i-1,j+k}+=dp_{i,j}\times C_{sum_i-j}^{k}$。然后 999ms 卡线过。


### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll mod=1e9+7;
ll n,a[105],b[105],qzh[105],hzh[105],dp[105][1005],jc[1005],ans=1;
ll ksm(ll a,ll b)
{
	ll ans=1;
	while(b)
	{
		if(b&1) (ans*=a)%=mod;
		(a*=a)%=mod;
		b>>=1;
	}
	return ans;
}
ll C(ll n,ll m)
{
	return jc[n]*ksm(jc[m],mod-2)%mod*ksm(jc[n-m],mod-2)%mod;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	jc[0]=1;
	for(ll i=1;i<=1000;i++) jc[i]=(jc[i-1]*i)%mod;
	cin>>n;
	for(ll i=1;i<=n;i++) cin>>a[i];
	for(ll i=1;i<=n;i++) cin>>b[i];
	for(ll i=1;i<=n;i++) qzh[i]=qzh[i-1]+a[i];
	for(ll i=n;i;i--) hzh[i]=hzh[i+1]+a[i];
	for(ll i=1;i<=n;i++) (ans*=C(hzh[i],a[i]))%=mod;
	dp[0][0]=1;
	for(ll i=1;i<=n;i++)
		for(ll j=0;j<=qzh[i-1];j++)
			for(ll k=0;k<=b[i]&&j+k<=qzh[i];k++)
				(dp[i][j+k]+=dp[i-1][j]*C(qzh[i]-j,k))%=mod;
	cout<<(ans*dp[n][qzh[n]])%mod;
	return 0;
}
```

---

### 题解 7：题解：CF37D Lesson Timetable

- 作者：FireFy（UID 686915）
- 发布时间：2025-08-08 16:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5bp5ij43

比 [2018ty43](https://www.luogu.com.cn/user/145017) 大佬的题解稍微详细一点，比较易于理解。

首先为了算第一轮的方案数，我们可以对于前 $i$ 个教室直接进行枚举，从前向后一个教室一个教室的填充 $x_i$ 个人，乘法原理累乘即可。

我们开一个前缀和数组 $g$ 记录人数总和，于是便可以写出如下代码统计第一轮填充的方案数。

```cpp
for(int i=1;i<=n;i++) ans=ans*C(g[n]-g[i-1],a[i])%mod;
```

然后来算第二轮填充的方案数。

第二轮不能单单枚举教室暴力填充了，有一个要求：`第一次上课的教室的编号小于等于第二次上课的教室的编号`。这就意味着我们可以考虑用 dp 转移来解决此问题。

我们设 $dp_{i,j}$ 为在考虑到第 $i$ 间教室的时候共装了 $j$ 个学生，那么此时我们便可以写出转移方程:

$$dp_{i,j}=\sum_{k=0}^{\min(a_i,j)}dp_{i-1,j-k}\left (^{g_i-j+k}_{\ \ \ \ \ \ k}\right )$$


其中 $a_i$ 表示当前教室的最大人数。

解释一下这个转移。

首先 $k$ 表示当前第 $i$ 间教室的人数，那么 $dp_{i-1,j-k}$ 就代表着截止到 $i-1$ 间教室的时候的所有方案数。那么此时我们在用乘法原理，在所有当前的可选人数中**排除以前选过的人**再加上**当前房间要选的人**，在这些人中选 $k$ 个人的合法方案数。

于是以下代码就很容易写出。

```cpp
dp[0][0]=1;
	for(int i=1;i<=n;i++)
	{
		for(int j=0;j<=g[i];j++)
		{
			for(int k=0;k<=a[i];k++)
			{
				if(k>j) break;
				dp[i][j]=(dp[i][j]+dp[i-1][j-k]*C(g[i]-j+k,k))%mod;
			}
		}
	}
```

最后在把第一步算出的答案乘上第二步算出的答案就好了。

### 代码如下

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7,N=1005;
int f[N],inv[N],a[N],g[N],dp[N][N];
int ksm(int base,int power)
{
	int ans=1;
	while(power)
	{
		if(power&1) ans=(ans*base)%mod;
		base=(base*base)%mod;
		power/=2;
	}
	return ans;
}
void pre()
{
	f[0]=1;
	for(int i=1;i<=1000;i++) f[i]=f[i-1]*i%mod;
	inv[1000]=ksm(f[1000],mod-2);
	for(int i=999;i>=0;i--) inv[i]=(inv[i+1]*(i+1))%mod;
}
int C(int n,int m)
{
	return f[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main()
{
	pre();
	int n,m;
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		g[i]=g[i-1]+a[i];
	}
	int tmp=g[n],ans=1;
	for(int i=1;i<=n;i++)
	{
		ans=ans*C(g[n]-g[i-1],a[i])%mod;
		tmp-=a[i];	
	}
	for(int i=1;i<=n;i++) cin>>a[i];
	dp[0][0]=1;
	for(int i=1;i<=n;i++)
	{
		for(int j=0;j<=g[i];j++)
		{
			for(int k=0;k<=a[i];k++)
			{
				if(k>j) break;
				dp[i][j]=(dp[i][j]+dp[i-1][j-k]*C(g[i]-j+k,k))%mod;
			}
		}
	}
	cout<<ans*dp[n][g[n]]%mod;
}
```

---

### 题解 8：题解：CF37D Lesson Timetable

- 作者：CMWabc123（UID 1260931）
- 发布时间：2026-04-21 22:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8mk3ypoa

[题目传送门](https://www.luogu.com.cn/problem/CF37D)

我们先考虑第一节课的方案。

我们从第 $1$ 间教室依次放到第 $m$ 间教室。对于第 $i$ 间教室，还剩 $\sum_{j=i}^{m}x_j$ 的人没有分配。从这些人中选 $x_j$ 个，方案数为 $\binom{\sum_{j=i}^{m}x_j}{x_j}$。根据乘法原理相乘，总方案数为：

$$\prod_{i=1}^{m} \binom{\sum_{j=i}^{m}x_j}{x_i}$$

再来考虑第二节课的方案。我们考虑 DP，令 $dp_{i,j}$ 表示前 $i$ 间教室安排了 $j$ 个人的方案数。我们枚举第 $i$ 间教室人数 $k$，那么前 $i-1$ 个教室的人数应为 $j-k$ 人，对应 DP 状态 $dp_{i-1,j-k}$。前 $i$ 个教室在第一节课分配了 $\sum_{t=1}^{i}x_t$ 人，第二节课第 $i$ 个教室的 $k$ 个人要从这里面还没有被分配的中选。而 $\sum_{t=1}^{i}x_t$ 已经被分配了 $j-k$ 人，所以还没被分配 $\sum_{t=1}^{i}x_t-(j-k)$，即 $(\sum_{t=1}^{i}x_t)-j+k$ 人，选 $k$ 人，方案数为 $\binom{(\sum_{t=1}^{i}x_t)-j+k}{k}$。根据乘法原理，转移方程为：

$$dp_{i,j}\gets \sum_{k=0}^{j}dp_{i-1,j-k}\times \binom{(\sum_{t=1}^{i}x_t)-j+k}{k}$$

显然最后答案为 $dp_{m,\sum_{t=1}^{m}x_t}$。

根据乘法原理，总方案数为第一次教室方案数乘上第二次教室方案数。

:::info[代码]
~~我不会告诉你因为溢出调了六个多小时。拜谢 sanitizer！~~
```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod=1e9+7;
const int N=1e6+10;
int fac[N],inv[N];
int qpow(int a,int b,int mod) {
	int ans=1;
	while(b) {
		if(b&1)ans=1ll*ans*a%mod;
		a=1ll*a*a%mod;
		b>>=1;
	}
	return ans;
}
void init() {
	fac[0]=1;
	for(int i=1; i<=1e6; i++)fac[i]=(1ll*fac[i-1]*i)%mod;
	inv[999999]=qpow(fac[999999],mod-2,mod);
	for(int i=1e6-2; i>=0; i--)inv[i]=1ll*(i+1)*inv[i+1]%mod;
}
int C(int n,int m) {
	if(m<0||m>n)return 0;
	return (1ll*fac[n]*inv[m]%mod)*inv[n-m]%mod;
}
int m,a[110],b[110],s[110];
int ans1=1,ans2=1;
int dp[110][1010];
int main() {
	init();
	cin>>m;
	for(int i=1;i<=m;i++)cin>>a[i],s[i]=s[i-1]+a[i];
	for(int i=1;i<=m;i++)cin>>b[i];
	for(int i=1;i<=m;i++)ans1=1ll*ans1*C(s[m]-s[i-1],a[i])%mod;//溢出啊啊啊啊 
	dp[0][0]=1;
	for(int i=1;i<=m;i++){
		for(int j=0;j<=s[m];j++){
			for(int k=0;k<=min(b[i],j);k++){
				(dp[i][j]+=(1ll*dp[i-1][j-k]*C(s[i]-j+k,k))%mod)%=mod;
			}
		}
	}
	ans2=dp[m][s[m]];
	cout<<(1ll*ans1*ans2)%mod;
	return 0;
}
```

---

