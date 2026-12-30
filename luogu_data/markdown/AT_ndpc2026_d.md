# AT_ndpc2026_d 紙幣

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 记忆化搜索, 数位 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_d

## 题目描述

在 AtCoder 王国中，使用面额为 $1$ 日元，$10$ 日元，$100$ 日元，$\dots$，$10^{100}$ 日元的钞票。

Alice 想要向 Bob 支付 $N$ 日元。请找出可能的最小总钞票交换数，其定义为：

- Alice 交给 Bob 的钞票数，加上
- Bob 找零返回给 Alice 的钞票数。

更具体地，对于任意整数 $M \geq N$，考虑：

- 恰好凑出 $M$ 日元所需的最少钞票数，以及
- 恰好凑出 $M - N$ 日元所需的最少钞票数。

请找出上述两个数之和的最小值。

给定 $T$ 组测试数据。请对每组数据分别求解。

## 输入格式

输入从标准输入获得，格式如下：

> $T$   $\mathrm{case}_1$   $\mathrm{case}_2$   $\vdots$   $\mathrm{case}_T$

每组测试数据格式如下：

> $N$

## 输出格式

输出共 $T$ 行。对于第 $i$ 组测试数据，在第 $i$ 行输出对应的答案。

## 样例

### 样例输入 #1

```text
3
7
34
123456789123456789
```

### 样例输出 #1

```text
4
7
44
```

## 提示

### 样例解释 1

在第一组测试数据中：

- Alice 使用一张 $10$ 日元的钞票支付 $10$ 日元，且
- Bob 用三张 $1$ 日元的钞票找零 $3$ 日元。

此时，总共交换的钞票数为 $4$，这是最优的。

### 约束条件

- $1 \leq T \leq 10^4$
- $1 \leq N \leq 10^{18}$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_ndpc2026_d 紙幣

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-07 09:48
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/hew6km94

题意概述：

有纸币面额为 $1,10,10^2,10^3,\dots,10^{100}$ 的纸币各无数张，设 $f\left(x\right)$ 表示用以上纸币组合得出正整数 $x$ 的最少纸币张数。$T\left(1\le T\le10^4\right)$ 组测试数据，每次给你一个正整数 $n\left(1\le n\le10^{18}\right)$，求 $\min\limits_{m\ge n}\left(f\left(m\right)+f\left(m-n\right)\right)$。

啊嘞？为什么我看到这个题的第一眼就想暴搜啊？

对于一个数 $x$，其十进制下的最高位为 $high$，位数为 $pos$，则 $f\left(x\right)$ 由以下三种情况转移过来：

- 用 $high$ 张 $10^{pos-1}$ 的纸币使 $x$ 向下取整到第 $pos$ 位，有 $f\left(x\right)=high+f\left(x-high\times10^{pos-1}\right)$。举例来说，$f\left(8765\right)=8+f\left(8765-8000\right)$。

- 用 $high+1$ 张 $10^{pos-1}$ 的纸币使 $x$ 向上取整到第 $pos$ 位，有 $f\left(x\right)=high+1+f\left(\left(high+1\right)\times10^{pos-1}-x\right)$。举例来说，$f\left(8765\right)=9+f\left(9000-8765\right)$。但是，由于可能会有 $high=9$ 的情况，导致进位，此时应为 $f\left(x\right)=1+f\left(10^{pos}-x\right)$。举例来说，$f\left(9876\right)=1+f\left(10000-9876\right)$。

- 用 $1$ 张 $10^{pos}$ 的纸币使 $x$ 向上取整到第 $pos+1$ 位，当且仅当 $10^{pos}-x<x$，有 $f\left(x\right)=1+f\left(10^{pos}-x\right)$。举例来说，$f\left(8765\right)=1+f\left(10000-8765\right)$，但是不能让 $f\left(10000-8765\right)=1+f\left(8765\right)$。

那么只需要让 $f\left(x\right)$ 等于以上三种的最小值即可。

很明显，直接暴搜会超时，考虑记忆化搜索，用 map 存储值 $x$ 的 $f\left(x\right)$。

代码如下：

```c++
typedef long long ll;
ll pw[20];
map<ll,int> vis;
ll y;
int ans;
int dfs(ll x)
{
	if(vis.find(x)!=vis.end()) return vis[x];
	y=x;
	int high=0,pos=0;
	while(y) high=y%10,pos++,y/=10;
	ll a=x-high*pw[pos-1],b=(high+1)*pw[pos-1]-x,c=pw[pos]-x;
	int ans=min(high+dfs(a),(high==9?1:high+1)+dfs(b));
	return vis[x]=(c<x?min(ans,1+dfs(c)):ans);
}
int main()
{
	pw[0]=1;
	for(int i=1;i<=18;i++) pw[i]=pw[i-1]*10,vis[pw[i]]=1;
	vis[0]=0,vis[1]=1,vis[2]=vis[9]=2,vis[3]=vis[8]=3,vis[4]=vis[7]=4,vis[5]=vis[6]=5;
	for(int T=read();T;T--) print(dfs(read())),putchar('\n');
	return 0;
}
```

---

### 题解 2：题解：AT_ndpc2026_d 紙幣

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-15 20:05
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rqwb4lb3

>我能在 dp 专场用不是 dp 方法过题吗？

显然我不会数位 dp。考虑贪心。

对于一个数，我们将其按位拆解：
1. 如果其末尾上的数字 $<5$，则显然直接在这一位上拆解是更优秀的，因为你直接不进位只需要花费至多 $5$ 的代价，而进位需要花费至少 $6-1=5$ 的代价，十分的不优秀。
2. 如果其末尾上的数字 $>5$，则显然进位后再拆解是更优秀的，因为你进位只需要花费至多 $5+1=6$ 的代价，而直接拆解需要花费至少 $6$ 的代价，十分的不优秀。
3. 如果其末尾上的数字刚好等于 $5$，则你需要再看上一位的数字：
   - 如果上一位的数字 $\ge5$，则显然进位会减少 $1$ 的代价，则进位只需要花费 $5-1=4$ 的代价。
   - 否则，进位就会增加 $1$ 的代价，此时进位需要花费 $5+1=6$ 的代价。
   
   显然，直接拆需要花费 $5$ 的代价。你只需要根据情况分类讨论即可。

通过这样去贪心会使我们的代码较为简洁，也不失为一种好方法。当然，如果你像好好练习 dp，请查阅其他题解。

:::success[AC code]

[submission link](https://atcoder.jp/contests/ndpc/submissions/75521674)

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int read(){int x;cin>>x;return x;}
void writen(int x){cout<<x<<endl;}
int t,n,minn,ans;
inline int get(int x)
{
	int sum=0;
	while(x)sum+=x%10,x/=10;
	return sum;
}
inline void work()
{
	n=read();
	minn=get(n),ans=0;
	while(n)
	{
		int x=n%10;
		if(x<5)ans+=x,n/=10;
		else if(x>5)n/=10,n++,ans+=10-x;
		else
		{
			n/=10;
			if(n%10>=5)n++,ans+=10-x;
			else ans+=x;
		}
		minn=min(minn,ans+get(n));
		if(n==1)break;
	}
	writen(minn);
}
signed main()
{
	t=read();
	while(t--)work();
	return 0;
}
```

:::

---

### 题解 3：题解：AT_ndpc2026_d 紙幣 / ARIS0_0 - 29

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-05-07 13:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/27uv609l

## 前言

鉴定为比 C 简单。

可能是题面中爱丽丝导致的。

下面将鲍勃写为凯伊。

## 思路

下设 $n$ 表示为 $\sum\limits_{i = 0}^{m - 1} a_{i + 1} \times 10^i$，其中 $0 \leq a_i \leq 9$，$a_m \neq 0$。

说人话就是 $a_1, a_2, \cdots , a_m$ 为 $n$ 十进制拆分过后的从低到高每一位分别是多少。

不难发现每一位要么选择给爱丽丝付，要么让凯伊找。

具体的，从低到高考虑，每一位：

- 给爱丽丝付：代价为 $a_i$。
- 给凯伊找：代价为 $10 - a_i$，并让 $a_{i + 1} \leftarrow a_{i + 1} + 1$。

那么设 $f_{i, 0/1}$ 表示考虑 $1 \sim i$，第 $i$ 位是爱丽丝付还是凯伊找。

不难列出转移：$f_{i, 0} = \min \{ f_{i - 1, 0} + a_i, f_{i - 1, 1} + a_i + 1 \}$，$f_{i, 1} = \min \{ f_{i - 1, 0} + (10 - a_i), f_{i - 1, 1} + (10 - (a_i + 1)) \}$。

初始化：$f_{0, 0} = 0$，$f_{0, 1} = \infty$。

答案：$\min \{ f_{n, 0}, f_{n, 1} + 1 \}$。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 20;

namespace ARIS0_0{
	int n, a[N], dp[N][2];
	
	void init(){
	}
	void solve(){
		cin >> n;
		
		int m = 0;
		while (n) a[++ m] = n % 10, n /= 10;
		
		dp[0][0] = 0, dp[0][1] = 1e18;
		for (int i = 1; i <= m; i ++ ){
			dp[i][0] = min(dp[i - 1][0] + a[i], dp[i - 1][1] + (a[i] + 1));
			dp[i][1] = min(dp[i - 1][0] + (10 - a[i]), dp[i - 1][1] + (10 - (a[i] + 1)));
		}
		
		cout << min(dp[m][0], dp[m][1] + 1) << "\n";
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::multi();
}
// 你看啊仲夏的弯月，你看它把欢愉偷窃，倒挂天际的笑靥，故事里的最后一页，过往和光阴都重叠，我用尽所有字眼去描写，无法留你片刻停歇
// ARIS0_0 - 29
```

## 后记

:::info[一些没用的]
爱丽丝和凯伊还是太可爱了 qwq。

![](https://cdn.luogu.com.cn/upload/image_hosting/fa9n57qu.png)
:::

---

### 题解 4：题解：AT_ndpc2026_d 紙幣

- 作者：Hussein（UID 794810）
- 发布时间：2026-10-15 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/94tzj7sa

::::info[hint #1]

看到 $n\leq 10^{18}$，可以想到我们不能线性 dp，所以如果是 dp，那就是记忆化搜索。

::::

::::info[hint #2]

我们设 $f(n)$ 表示如果付的钱是 $n$ 的答案。

::::

::::info[hint #3]

有了“hint #2”的状态设计，我们可以根据下面的提示求出转移：

我们设 $k$ 和 $x$ 分别表示的是 $\lfloor \frac{x}{10^k} \rfloor \geq 1$ 的最大的 $k$ 和 $n$ 的最高位的值。

::::

## 正解

我们可以设计如下几种转移：

- 先付 $x \times 10^k$ 块钱，再考虑剩下的；
- 直接付 $(x + 1) \times 10^k$ 块钱，再考虑**找回**剩下的；
- 直接付 $1 \times 10^{k + 1}$ 块钱，再考虑**找回**剩下的。

对应的转移方程是：

- $x \times 10^k + f(n - x \times 10^k)$；
- $(x + 1) \times 10^k + f((x + 1) \times 10^k - n)$（但是这种情况需要处理 $x = 9$ 的情况）；
- $10^{k + 1} + f(10^{k + 1} - n)$。

::::success[AC 代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define pb push_back
#define mp make_pair
#define all(x) (x).begin(),(x).end()
#define fi first
#define se second
#define sort stable_sort
#define SZ(x) ((int)(x).size())
typedef vector<int> VI;
typedef long long ll;
typedef pair<int, int> PII;
typedef double db;
ll gcd(ll a, ll b) { return b ? gcd(b, a % b) : a;}
ll lcm(ll a, ll b) { return a / gcd(a, b) * b;}
ll quick_pow(ll a, ll b, const ll p) { if (b == 1) { return a * b % p;} if (b == 0) { return 1 % p;} ll x = quick_pow(a, b / 2, p); if (b & 1) { return (1ll * x * x % p * a) % p;} return (1ll * x * x) % p;}
const ll mod = 998244353;
// head

const int N = 1010;
ll n;
ll p[20], pw = 1;
map<ll, int> dp;
string s_n;

int dfs(ll n) {
	if (dp.count(n)) 
		return dp[n];
	s_n = to_string(n);
	short pos = SZ(s_n) - 1, h = s_n[0] - '0';
	dp[n] = min({h + dfs(n - h * p[pos]), h == 9 ? INT_MAX : (h + 1 + dfs((h + 1) * p[pos] - n)), p[pos + 1] - n >= n ? INT_MAX : (1 + dfs(p[pos + 1] - n))});
	return dp[n];
}

inline void solve() {
	scanf("%lld", &n);
	printf("%d\n", dfs(n));
}

int main() {
	pw = 1;
	for (int i = 0; i <= 19; i++, pw *= 10) {
		p[i] = pw;
		dp[pw] = 1;
	}
	dp[0] = 0;
	int tc = 1;
	scanf("%d", &tc);
	while (tc--) {
		solve();
	}
}

```
::::

---

### 题解 5：题解：AT_ndpc2026_d 紙幣

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-07 07:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z2wnwdvu

首先对于每一位 $a_i$ 有两种选择：

- 让 Alice 付 $a_i$ 张纸币。
- 让 Alice 先付 $1$ 张大一级面额的纸币（即让 $a_{i + 1}$ 加一），然后让 Bob 找零 $10 - a_i$ 张纸币。

我们设 $f_{i,0/1}$ 为考虑到第 $i$ 位，不向或向上一位借纸币交换的纸币总数的最小值。

转移方程如下。

- $f_{i,0} = \min(f_{i-1,0},f_{i-1,1}+1) + a_i$
- $f_{i,1} = \min(f_{i-1,0},f_{i-1,1}-1) + 10 - a_i$

第二个方程把 $10 - a_i$ 放进括号里会更好理解：

- $f_{i,1} = \min(f_{i-1,0} + 10 - a_i,f_{i-1,1}+ 10 - (a_i + 1)) $。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 20;
int T, n;
int a[maxn], f[maxn][2];
void GOGOGO() {
    int x;
    cin >> x;
    n = 0;
    while (x) {
        a[++n] = x % 10;
        x /= 10;
    }
    f[0][1] = 1e17;
    for (int i = 1; i <= n; i++) {
        f[i][0] = min(f[i - 1][0], f[i - 1][1] + 1) + a[i];
        f[i][1] = min(f[i - 1][0] + 10 - a[i], f[i - 1][1] + 10 - a[i] - 1);
    }
    cout << min(f[n][0], f[n][1] + 1) << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::

---

### 题解 6：题解：AT_ndpc2026_d 紙幣

- 作者：Wang_H_Y（UID 1075788）
- 发布时间：2026-07-21 14:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yw9df9y5

# AT_ndpc2026_d 题解
## 思路
看到减法，想到小学学过的竖式计算。那么为了在这一位获得 $d$ 的数字，可以直接得到 $d$ 或是用上一位的 $1$ 来当做 $10$ 支付给他并收回 $10-d$ 的回报。

我们定义 $dp_{pos,op}$ 表示在数 $n$ 上从低到高第 $pos$ 位借位状态为 $op$ 的最小钞票数量。

$op \in \{0,1\}$ 其中 $0$ 表示不借位，$1$ 反之。

定义 $d$ 为数 $n$ 当前位的数字。

先考虑初始状态。$op=0$ 时就是 $0$ 因为 $0$ 元就用 $0$ 张钞票。$op=1$ 时由于一开始时遍历到的第一位是没有上一位的，所以不能从 $op=1$ 转移到第一位。考虑我们是取最小，因此赋极大值就可以。

考虑转移，分 $op=0$ 和 $op=1$ 转移。

$op=0$ 当前位需要花费 $d$ 的代价。考虑上一位如果从 $op=0$ 转移而来，那么上一位不会影响这一位。若从 $op=1$ 转移而来，则根据定义我们需要在这一位多加 $1$ 来保证上一位的借位是有效的。

$$
dp_{pos,0} = \min ({dp_{pos-1,0}+d,dp_{pos-1,1}+d+1})
$$

$op=1$ 时当前位根据定义要花费 $10-当前位原本代价$ 的代价，考虑原本代价就是 $op=0$ 时当前位 + 上一位的贡献，同样的分 $op=0$ 和 $op=1$ 考虑，也就是 $d$ 和 $d+1$。

$$
dp_{pos,1} = \min(dp_{pos-1,0}+(10-d),dp_{pos-1,1}+(10-(d+1)))
$$

从低到高的枚举每一位，做 dp，最后答案就是 $\min(dp_{n,0},dp_{n,1}+1)$。注意这里 $dp_{n,1}$ 要加 $1$ 因为在第 $n$ 位借位的话要在第 $n+1$ 位多付出一张钞票。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define pii pair<int,int>
typedef long long ll;
inline ll read()
{
    ll x=0,t=1;
    char c=getchar();
    while(c<'0' || c>'9')
    {
        if(c=='-')
            t=-1;
        c=getchar();
    }
    while(c>='0' && c<='9')
    {
        x=(x<<1)+(x<<3)+(c^48);
        c=getchar();
    }
    return x*t;
}
inline void write(ll x)
{
    if(x<0)
    {
        x=-x;
        putchar('-');
    }
    if(x>=10) write(x/10);
    putchar(x%10^48);
    return ;
}
inline void write_L(ll x)
{
    write(x);
    putchar('\n');
}
inline void write_(ll x)
{
    write(x);
    putchar(' ');
}
void solve()
{
    string n;
    cin>>n;
    int len=n.size();
    n=' '+n;
    ll dp0=0,dp1=1e18;
    for(int i=len;i>=1;i--)
    {
        int d=n[i]-'0';
        ll ndp0=min(dp0+d,dp1+d+1);
        ll ndp1=min(dp0+(10-d),dp1+(10-(d+1)));
        dp0=ndp0;
        dp1=ndp1;
    }
    write_L(min(dp0,dp1+1));
}
int main ()
{
    int T=read();
    while(T--)
        solve();
    return 0;
}
```

考虑复杂度，由于对每一位做一次 dp，dp 一次是 $O(1)$ 的，总时间复杂度就是 $O(T|N|)$ 的。这里大概是 $2 \times 10^5$ 的操作次数。

---

### 题解 7：题解：AT_ndpc2026_d 紙幣

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-08-26 21:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d6wsu581

转自 [Next DP Contest 小记](https://www.luogu.com.cn/article/9gq6cc64)。有改动。

与一般的题解不太相同，这是针对有基础选手划分阶段逐步提示的题解。

::::info[类型]
数位 dp、线性 dp。
::::

::::info[观察]

发现找钱相当于进位。

::::

::::info[定义]

$f_{i,0/1}$ 表示从低到高前 $i$ 位，第 $i$ 位找钱/直接付的最小钞票交换数。

::::

::::info[转移]

$f_{i, 0} = \min\{f_{i - 1, 0} + a_i, f_{i - 1, 1} + a_i + 1\}$；

$f_{i, 1} = \min\{f_{i - 1, 0} + 10 - a_i, f_{i - 1, 1} + 9 - a_i\}$。

::::

::::info[结果]

$f_{n, 0}$。$n$ 为 $N$ 的位数 $+1$。

::::

::::info[参考代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T, x, n, a[35], f[35][2];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> T;
	while (T--){
		cin >> x;
		n = 0;
		while (x){
			a[++n] = x % 10;
			x /= 10;
		}
		a[++n] = 0;
		memset(f, 0x3f, sizeof f);
		f[0][0] = 0;
		for (int i = 1; i <= n; i++){
			f[i][0] = min(f[i - 1][0] + a[i], f[i - 1][1] + a[i] + 1);
			f[i][1] = min(f[i - 1][0] + 10 - a[i], f[i - 1][1] + 9 - a[i]);
		}
		cout << f[n][0] << "\n";
	}
	return 0;
}
```
::::

---

### 题解 8：AT ndpc D

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cmtzmq8t

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## D

纸币面额都是 $10^k$，所以每个十进制位独立（虽然有进位）。

不妨设支付 $M$ 的十进制各位为 $a_i$，$M-N$ 的十进制各位为 $b_i$。$N$ 的十进制各位为 $c_i$。

考虑 $(M-N)+N$ 的进位，在十进制上各位为 $d_i$。

有 $a_i+b_i+d_i = c_i + 10 \times d_{i+1}$。

尝试表示出纸币的张数，为 $\sum a_i+b_i = \sum c_i + \sum 10 \times d_{i+1} - d_i$。

可以化简得到 $\sum c_i + \sum_{i\ge1} 9 \times d_i$。

所以，我们要让进位次数尽量少。容易得知 $0\le d_i\le 1$。

可以设出 $dp_{i,j}$ 表示到第 $i$ 位，在当前位上发生的进位次数是 $j$ 的时候已经产生的 $9 \times \sum d_i$。

这时候就可以开心转移了，有复杂度 $O(T\log n)$，因为只有 $\log_{10} n$ 位。

```cpp
#include<iostream>
using namespace std;
#define int long long
const int inf = 1e18;

int n,cur[2],nxt[2],a[40];
string s;

signed main()
{
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    int ttt; cin >> ttt;
    while(ttt--)
    {
        int sum = 0;
        cin >> s; int n = s.size(); s = " " + s;
        for(int i=1;i<=n;i++) sum += (s[i] - '0'), a[n-i+1] = s[i] - '0';
        cur[0] = 0; cur[1] = inf;
        for(int i=1;i<=n+1;i++)
        {
            int num = 0; if(i <= n) num = a[i]; nxt[0] = nxt[1] = inf;
            for(int p=0;p<=1;p++)
            {
                if(cur[p] >= inf / 2) continue;
                for(int c=0;c<=9;c++)
                    nxt[(num+p+c)/10] = min(nxt[(num+p+c)/10], cur[p] + 2 * c - 9 * p);
            }
            cur[0] = nxt[0]; cur[1] = nxt[1];
        }
        cout << sum + cur[0] << '\n';
    }
    return 0;
}
```

---

### 题解 9：题解：AT_ndpc2026_d 紙幣

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-05-07 09:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5w2ruc0h

我们数位 dp，从低位高位处理，每到一位我们就枚举 $M-N$ 的这一位的数码，与 $N$ 的数码和进位组成 $M$ 的数码。

对于进位，多开一维即可。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define M 998244353 
int dp[30][2];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t; cin>>t;
	while (t--){
		string s; cin>>s;
		reverse(s.begin(),s.end());
		memset(dp,0x3f,sizeof(dp));
		dp[0][0]=0;
		for (int i=0; i<s.size(); i++){
			for (int j=0; j<2; j++){
				for (int k=0; k<10; k++){
					int val=k+s[i]-'0'+j;
					dp[i+1][(val>=10)]=min(dp[i+1][(val>=10)],dp[i][j]+val%10+k);
				}
			}
		}
		cout<<min(dp[s.size()][0],dp[s.size()][1]+1)<<"\n"; 
	}
} 
```

---

