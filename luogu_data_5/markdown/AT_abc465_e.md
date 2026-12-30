# AT_abc465_e [ABC465E] Digit Circus

- 难度：提高+/省选−（difficulty=5）
- 标签：数位 DP, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc465_e

## 题目描述

求满足**恰好一个**下列三个条件的整数 $x$ 的个数，结果对 $998244353$ 取模，其中 $1 \leq x \leq N$。

- $x$ 是 $3$ 的倍数。
- $x$ 的十进制表示中包含数字 $3$。
- $x$ 的十进制表示中恰好用到三种不同的数字。

这里，整数的十进制表示中不应有多余的前导 $0$。

## 输入格式

输入从标准输入读取，格式如下：

> $N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
45
```

### 样例输出 #1

```text
19
```

### 样例输入 #2

```text
1013
```

### 样例输出 #2

```text
424
```

### 样例输入 #3

```text
2
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
314159265358979323846264338327950
```

### 样例输出 #4

```text
658111391
```

## 提示

### 样例解释 1

在 $1$ 到 $45$ 的整数中，满足题意恰好一个条件的有 $19$ 个，如下：

- 仅满足第一个条件的有 $10$ 个：$6, 9, 12, 15, 18, 21, 24, 27, 42, 45$。
- 仅满足第二个条件的有 $9$ 个：$13, 23, 31, 32, 34, 35, 37, 38, 43$。
- 没有整数仅满足第三个条件。

### 样例解释 2

下面是满足条件的例子。

- 仅满足第一个条件的有 $555$、$1011$。
- 仅满足第二个条件的有 $343$、$553$。
- 仅满足第三个条件的有 $1012$、$704$。

### 样例解释 3

没有满足条件的整数。

### 数据范围

- $N$ 是一个整数。
- $1 \leq N < 10^{500}$。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：jy_ua（UID 1408311）
- 发布时间：2026-07-05 11:16
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/yjjwcqvz

>> ~~差点要寄，结果出板？~~

本题比较简单，但需要[数位 DP](https://oi-wiki.org/dp/number/) 的前置知识，建议先理解[模板](https://www.luogu.com.cn/problem/P13085)再来了解本题，同时本题解给出的是**递推**做法，码量较大但是逻辑清晰。

## 题目分析

我们要在 $1$ 与 $N$ 之间的范围内，求出有多少个整数 $x$，满足**恰好**以下三个条件之一：
1. $x$ 为 $3$ 的倍数。
2. $x$ 的十进制数位上必须有 $3$。
3. $x$ 的十进制数位上恰好包含 $3$ 种不同数字。

观察到数据范围，竟然是 $1 \le N < 10^{500}$，而同时考察的又是十进制数位上的内容，由此可以联想到数位 DP。

此时我们分析条件，对于条件 $1$，如果你数学比较好的话，你或许会在数论中知道一种判定方法：一个数所有十进制数位上相加得到的和若是 $3$ 的倍数，那么这个数就是 $3$ 的倍数。至此，我们也把这个条件转化为数位上的条件了。此时需要记录数位之和，但不能直接设计这个状态，会爆空间或时间。由于我们只需要知道数位之和与 $3$ 的整除关系，可以设计一个状态表示数位和对 $3$ 取模后的余数。

考虑条件 $2$，我们要知道十进制数位上是否出现过 $3$，这当然可以直接设计这个状态，但这边直接融入到第三个条件中会更方便。

考虑条件 $3$，要知道是否恰好包含 $3$ 个数字，就必须知道具体有哪些数字，因此只能用掩码枚举已有的数字集合了。当然，条件 $2$ 也可以在数字集合中一并判断。

## 状态设计和转移思路

既然三个条件都已经分析好了，那么我们可以总结出来状态定义：$f_{i, mod, S}$ 表示当前处理到第 $i$ 位时，数位之和模 $3$ 的余数为 $mod$，已有的数字集合为 $S$。

然后我们先递推式数位 DP 的套路递推，先预处理出所有数位对应的答案 $f_{i, mod, S}$。然后再按位取值，例如，对于 $N = 3870$，我们先得到 $1$ 到 $2999$ 的答案，这样子可以处理首位以及 $1000$ 以内的答案；再求出 $3000$ 到 $3869$ 的答案，最后要记得加上 $3870$ 的答案。对于任何给定的 $N$，都可以按照类似的方法按位拆分求得答案。

## AC 代码
本题解为了方便理解，没有过度地简化代码，并且用的是递推式实现，所以码量较大；如果想要码量较小的实现方式，可以看其他用记忆化搜索的实现。

:::success[AC 代码]
```cpp
#include <iostream>
#include <vector>
#include <cstring>

const int MOD = 998244353;
const int MAXN = 505;

// dp[i][mod][mask]
//   i: 当前数位
//   mod: 数位和模 3
//   mask: 有的数字集合掩码
long long dp[MAXN][3][1024];
int popcnt[1024]; // 预计算每个 mask 中 1 的个数，即不同数字的个数

void MakeDP() // 转移数位 DP11
{
	memset(dp, 0, sizeof(dp));
	dp[0][0][0] = 1;
	// 预计算 popcount
	for (int m = 0; m < 1024; m++)
	{
		int cnt = 0;
		for (int b = 0; b < 10; b++)
			if (m & (1 << b))
				++cnt;
		popcnt[m] = cnt;
	}
	for (int i = 1; i < MAXN; i++)					// 推进数位
		for (int mod = 0; mod < 3; mod++)			// 枚举余数
			for (int mask = 0; mask < 1024; mask++) // 枚举出现过的数字集合
				if (dp[i - 1][mod][mask])
					for (int d = 0; d <= 9; d++) // 枚举当前数位，累加答案
						(dp[i][(mod + d) % 3][mask | (1 << d)] += dp[i - 1][mod][mask]) %= MOD;
}

long long GetAns(const std::string &N) // 累计答案
{
	std::vector<int> digits; // 算数位
	for (char c : N)
		digits.push_back(c - '0');
	int n = digits.size();
	long long ans = 0;
	// 枚举到 n 位的整位，即如 3870，计算 0 ~ 2999 的答案
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= ((i == n) ? digits[0] - 1 : 9); j++) // 枚举数位 j，最高位不能超过首位数字
			for (int mod = 0; mod < 3; mod++)					  // 枚举 mod
				for (int mask = 0; mask < 1024; mask++)			  // 枚举 mask
				{
					bool c1 = ((mod + j) % 3 == 0);				  // 是 3 的倍数
					bool c2 = ((mask | (1 << j)) & (1 << 3));	  // 包含数字 '3'
					bool c3 = (popcnt[mask | (1 << j)] == 3);	  // 恰好 3 个不同数字
					if (c1 + c2 + c3 == 1)						  // 恰好满足一个条件
						ans = (ans + dp[i - 1][mod][mask]) % MOD; // 累积答案
				}

	// 枚举第 n 位后面的零头，即如 3870，计算 3000 ~ 3869 的答案
	int pre_mod = digits[0] % 3, pre_mask = 1 << digits[0]; // 记录前缀，例如 3--- 一定受首位 3 的影响
	for (int i = 1; i < n; i++)								// 当前枚举从前往后第 i + 1 位，注意是从前往后了，同时顶位已经算过了从 1 开始
	{
		for (int j = 0; j < digits[i]; j++) // 要小于当前数位，如 3870，枚举 3000~3799，下一次从 3800 开始。
			for (int mod = 0; mod < 3; mod++)
				for (int mask = 0; mask < 1024; mask++)
				{
					bool c1 = ((pre_mod + j + mod) % 3 == 0);			 // 直到现在是 3 的倍数
					bool c2 = ((pre_mask | (1 << j) | mask) & (1 << 3)); // 直到现在包含数字 '3'
					bool c3 = (popcnt[pre_mask | (1 << j) | mask] == 3); // 直到现在恰好 3 个不同数字
					if (c1 + c2 + c3 == 1)
						ans = (ans + dp[n - i - 1][mod][mask]) % MOD;
				}
		// 累积当前位的前缀
		pre_mod = (pre_mod + digits[i]) % 3;
		pre_mask = pre_mask | (1 << digits[i]);
	}
	// 最后检查 N 本身，原因可以看 60 行注释的“小于当前数位”
	bool c1 = (pre_mod == 0);
	bool c2 = (pre_mask & (1 << 3));
	bool c3 = (popcnt[pre_mask] == 3);
	if (c1 + c2 + c3 == 1)
		ans = (ans + 1) % MOD;
	return ans;
}

int main()
{
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);

	MakeDP();

	std::string N;
	std::cin >> N;
	std::cout << GetAns(N) % MOD << std::endl;

	return 0;
}
```
:::

---

### 题解 2：AT_abc465_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-07-06 09:52
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/f6fpd9qs

板子数位 DP。嘟嘟嘟。

我的数位 DP 是递推型的，可以先看一下[这篇文章](https://www.luogu.com.cn/article/75myvs46)对我的这种数位 DP 类型做一个基本的了解 qwq。顺便求赞喵。

---

首先你看这个要维护点什么信息。事实上，我们只需要各个数码之和（判断是否为 $3$ 的倍数）以及每种数字的出现情况（二进制状压）就能判断三个条件分别的满足情况了。

但是我们还需要上下界标记，所以最后定义出来的状态是 $dp_{i,m,s,x,y}$ 表示当前考虑了前 $i$ 位、当前数码之和对 $3$ 取模为 $m$、每种数码的出现情况为 $s$、上界标记 $x$（为 $1$ 则代表定格）、下界标记 $y$（为 $1$ 则表示当前还是前导零部分）的情况下有多少种数。

初值是 $dp_{0,0,0,1,1} = 1$，转移时枚举 $i,m,s,x,y$ 以及当前新加的数码 $d$（注意根据上界标记 $x$ 确定其范围），根据新数码 $d$ 求出新的 $m',s',x',y'$ 对应转移即可。

最后求和枚举所有 $i=n$ 的情况算一下就行啦！注意题目的要求是**满足恰好一条**而非至少一条 /ll。

时刻注意取模！！

::::success[code && [submission](https://atcoder.jp/contests/abc465/submissions/77193277)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 505;
const int K = (1<<10)+5;
const LL MOD = 998244353;
int n;
LL dp[N][5][K][2][2],Ans;
string str;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int pop_count__(int u){
    int c=0;
    while(u)c+=u%2,u/=2;
    return c;
}
void add(LL &x,LL y){x=(x+y)%MOD;return;}
int main(){
    cin>>str;
    n=str.size(),str=" "+str;
    dp[0][0][0][1][1]=1;
    for(int i=1;i<=n;i++)
      for(int m=0;m<3;m++)
        for(int s=0;s<(1<<10);s++)
          for(int x=0;x<2;x++)
            for(int y=0;y<2;y++){
                if(!dp[i-1][m][s][x][y])continue;
                for(int ad=0;ad<=(x?str[i]-'0':9);ad++){
                    int m2=(m+ad)%3;
                    int x2=(x&&(ad==str[i]-'0'));
                    int y2=(y&&ad==0);
                    int s2=s;if(!y2)s2|=(1<<ad);
                    add(dp[i][m2][s2][x2][y2],dp[i-1][m][s][x][y]);
                }
            }
    for(int m=0;m<3;m++)
      for(int s=1;s<(1<<10);s++)
        for(int x=0;x<2;x++)
          for(int y=0;y<2;y++){
            int cnt=0;
            if(!m)cnt++;
            if(pop_count__(s)==3)cnt++;
            if((s>>3)&1)cnt++;
            if(cnt==1)add(Ans,dp[n][m][s][x][y]);
          }
    cout<<Ans<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：AT_abc465_e Digit Circus 题解

- 作者：matrixPower（UID 1068500）
- 发布时间：2026-07-05 12:12
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/imboj84w

我最喜欢数位 DP 啦。

[洛谷传送门](https://www.luogu.com.cn/problem/AT_abc465_e) | [AT 传送门](https://atcoder.jp/contests/abc465/tasks/abc465_e)

## 题目大意

给定一个正整数 $n$，求 $1\sim n$ 中有多少个整数满足以下条件**恰好**一个。

1. 这个数中包含 3。
2. 这个数**恰好**由 3 **种**不同数字构成。
3. 这个数是 3 的倍数。

$1\le n \le 10^{500}$

* * *

求区间范围满足条件的数的个数，一眼数位 DP。但注意到 $n$ 很大，所以记忆化。

那么递归函数怎么写呢？首先表示数位的 $k$，是否前面全是 $0$ 的 $o$，是否顶着上限的 $lim$ 不必多说。

那么最后怎么判断是否符合条件呢？我们一个一个条件的来考虑。

1. 针对条件 1，我们可以定义参数 $flag$，表示前面几位是否出现过 $3$，在进行下一步递归的时候我们只需将 $flag$ 和这一位是否为 $3$ **或**起来，因为这两个条件只需满足一个。

2. 针对条件 2，我们发现影响答案的是前面出现了哪些数字，而前面的数字如何排列，出现了多少次对答案没有影响，我们可以利用二进制思想，定义全局数组 $b$，局部变量 $l$，$b_x$ 表示 $x$ 在之前的数位中出现了多少次，若 $b_x>0$ 则将 $l$ 的二进制第 $x$ 位设为 $1$，这样 $l$ 就能表示数字的出现情况，从而进行记忆化。至于最后的判断，就扫一遍 $b$ 数组，看是否正好有 $3$ 个数字即可。

3. 条件 3 相对前面而言，就很简单了，注意到对 $3$ 取模的性质，即一个数除以 $3$ 的余数等于它所有数位上的数加起来除以 $3$ 的余数（证明在最下面），就可以定义 $yu$，在向下递归时将 $yu$ 与本位数字加起来对 $3$ 取模即可。

最后的判断在这三个中只满足 1 个的即为正确的数字。

注意答案取模。注意 $0$ **并不是一个合法的数字**，所以答案减一。

不懂得可以看代码。

::::info[代码]
```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define lowbit(x) (x)&(-x)
using namespace std;

typedef double db;
typedef long long ll;
//typedef __int128 III;
const db eps=1e-6;
const int inf=1e9;
void ll_cmax(ll &a,ll b){a=a>b?a:b;}
void ll_cmin(ll &a,ll b){a=a<b?a:b;}
void int_cmax(int &a,int b){a=a>b?a:b;}
void int_cmin(int &a,int b){a=a<b?a:b;}
bool db_eq(db a,db b){return fabs(a-b)<eps;}
bool number(char ch){return ch>='0' && ch<='9';}
bool lower(char ch){return ch>='a' && ch<='z';}
int sqlong(int n){int sq=sqrt(n)+1;return min(sq,n);}

const int MAXN=500+5,MOD=998244353;
ll f[MAXN][2][1026][3][2];
int a[MAXN],b[MAXN],n;
string s;

int check()
{
	int k=0;
	for(int i=0;i<=9;i++) k+=(b[i]>=1);
	return k;
}

int l()
{
	int k=0;
	for(int i=0;i<=9;i++) k=(k<<1)+(b[i]>=1);
	return k;
}

ll dfs(int k,int lim,int o,int yu,int flag)
{
	if(k>n) return ((check()==3)+(yu==0)+flag)==1;
	if(o)
	{
		ll ans=dfs(k+1,0,1,0,0);
		for(int i=1;i<=(lim?a[k]:9);i++)
		{
			b[i]++; 
			ans=(ans+dfs(k+1,lim&(a[k]==i),0,i%3,(i==3)))%MOD;
			b[i]--;
		}
		return ans;
	}
	if(f[k][lim][l()][yu][flag]!=-1) return f[k][lim][l()][yu][flag];
	ll ans=0;
	for(int i=0;i<=(lim?a[k]:9);i++)
	{
		b[i]++;
		ans=(ans+dfs(k+1,lim&(a[k]==i),0,(yu+i)%3,flag|(i==3)))%MOD;
		b[i]--;
	}
	return f[k][lim][l()][yu][flag]=ans;
}

int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>s;
	n=s.size();
	memset(f,-1,sizeof(f));
	for(int i=0;i<n;i++) a[i+1]=s[i]-'0';
	cout<<dfs(1,1,1,0,0)-1<<endl;
	return 0;
}
//by Matrix_Power
```
::::
::::info[证明]
对“一个数除以 $3$ 的余数等于它所有数位上的数加起来除以 $3$ 的余数”的证明。

设一个数 $a=\overline{a_ka_{k-1}\dots a_1a_0}$，利用位置原理拆分得到 $a=\sum_{i=0}^k a_i\times10^k$，将其对 $3$ 取模得，$(\sum_{i=0}^k a_i\times10^k) \bmod 3$，注意到 $10^k$ 可以拆分成一个由 $k$ 个 $9$ 构成的数加上 $1$，并且由 $k$ 个 $9$ 构成的数**一定**是 $3$ 的倍数，所以可以转化成 $\sum_{i=1}^{k}a_i\bmod 3$，得证。
::::

[AC 记录](https://atcoder.jp/contests/abc465/submissions/77202666)

---

### 题解 4：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-07-07 11:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/mieqn8lo

可恶的翻译让我白写了半个小时成功让我掉大分。

---

求出在 $1\sim N$ 之间，有多少个数 $x$（不含前导零），**满足且仅满足一下的其中一个条件**：

- $x\equiv0\pmod3$。
- $x$ 的十进制表示中含有 `3`。
- $x$ 的十进制表示恰好由三种数字组成。

$1\le N<10^{500}$

---

设 $n$ 为 $N$ 十进制下的位数。

考虑 dp。根据上面的条件，我们在 dp 中需要维护以下状态：

1. 当前数的位数。这个显然。
2. 我们之前填的数中出现过那些不同数字。这个可以用状态压缩来维护，能够处理后两个条件。
3. 当前数模 $3$ 的余数，可以处理第一个条件。

于是状态就设出来了：设 $f_{i,j,k}$ 表示当前枚举到第 $i$ 位，数字出现情况为 $j$，模 $3$ 的余数为 $k$ 的方案数。

转移是好做的，你枚举下一位要填数字 $l$，那么有 $f_{i-1,j,k}\rightarrow f_{i,j\cup\{l\},k+l\mod3}$。

此时位数为 $1\sim n-1$ 的情况我们就都做出来了。

但如果这样做的话我们就无法判断位数为 $n$ 的情况时这个数是否小于等于 $N$ 了。我们需要再设一个状态。不妨再设 $f_{i,j,k}$ 和 $g_{i,j,k}$，其下标含义同上，但 $f$ 数组里转移的数必须满足**前 $i$ 位与 $N$ 相同**，而 $g$ 数组里转移的数必须满足**前 $i$ 位比 $N$ 小**。这个是好做的，$g$ 数组照常转移，而 $f$ 数组则进行简单的分讨：如果下一个数 $l$ 小于 $N$ 的相应位置，则转移到 $g$；如果相等，则转移到 $f$；否则就不能转移（或者你搞一个别的数组维护这种情况也可以）。

随后，我们统计 $f$ 和 $g$ 中位数为 $n$ 的情况即可。时间复杂度为 $O(k2^kn)$，其中 $k$ 为数字种类数，即 $10$。

注意到状态转移方程中只有一次加法，所以说可以写一个模意义下加法，并且不用开 long long。

:::success[AC code]

```
#include<bits/stdc++.h>
using namespace std;
const int N=502,mod=998244353;
inline void qadd(int&x,int y)noexcept
{
	x+=y;
	if(x>=mod)x-=mod;
}
int n,ans,f[N][(1<<10)+2][3],g[N][(1<<10)+2][3],h[N][(1<<10)+2][3];
char s[N];
signed main()
{
	scanf("%s",s+1);
	n=strlen(s+1);
	f[0][0][0]=h[0][0][0]=1;
	for(int i=1;i<=n;i++)for(int j=0;j<(1<<10);j++)for(int k=0;k<=2;k++)
	{
		for(int l=(i==1?1:0);l<=9;l++)
		{
			if(f[i-1][j][k])
			{
				if(l==s[i]-48)qadd(f[i][j|(1<<l)][(k+l)%3],f[i-1][j][k]);
				else if(l<s[i]-48)qadd(g[i][j|(1<<l)][(k+l)%3],f[i-1][j][k]);
			}
			if(g[i-1][j][k])qadd(g[i][j|(1<<l)][(k+l)%3],g[i-1][j][k]);
			if(h[i-1][j][k])qadd(h[i][j|(1<<l)][(k+l)%3],h[i-1][j][k]);
		}
	}
	for(int i=1;i<n;i++)for(int j=0;j<(1<<10);j++)for(int k=0;k<=2;k++)
	{
		int x=__builtin_popcountll(j);
		if(k==0&&x!=3&&((j&8)==0))
			if(h[i][j][k])qadd(ans,h[i][j][k]);
		if(k!=0&&x==3&&((j&8)==0))
			if(h[i][j][k])qadd(ans,h[i][j][k]);
		if(k!=0&&x!=3&&((j&8)!=0))
			if(h[i][j][k])qadd(ans,h[i][j][k]);
	}
	for(int i=n,j=0;j<(1<<10);j++)for(int k=0;k<=2;k++)
	{
		int x=__builtin_popcountll(j);
		if(k==0&&x!=3&&((j&8)==0))
			qadd(ans,f[i][j][k]),qadd(ans,g[i][j][k]);
		if(k!=0&&x==3&&((j&8)==0))
			qadd(ans,f[i][j][k]),qadd(ans,g[i][j][k]);
		if(k!=0&&x!=3&&((j&8)!=0))
			qadd(ans,f[i][j][k]),qadd(ans,g[i][j][k]);
	}
	cout<<ans;
	return 0;
}
```

:::

赛后 $20$ 分钟写完了 F，可恶的翻译，你还我 F 题。

---

### 题解 5：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：manboo（UID 1276888）
- 发布时间：2026-07-07 10:14
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/oq6rjmmn

一看数据范围，$n < 10^{500}$，显然是数位 dp。我们依次看条件：

- 条件一：$x$ 是 $3$ 的倍数。学过小学数学的都知道，可以转化为各个数位上的数字之和为 $3$ 的倍数。因此，需要一维存储各个数位上的数字之和对 $3$ 取模的值，记为 $s$。最终判断 $s$ 是否等于 $0$。
- 条件二：$x$ 的十进制表示包含 `3`。因此，需要一维存储是否有数字 $3$，记为 $three$。最终判断 $three$ 是否为真。
- 条件三：$x$ 的十进制表示中**恰好**使用了三个不同的数字。因此，需要一维大小为 $2^{10}$ 记录使用了哪些数字，记为 $diff$。最终判断 $diff$ 二进制下是否只有三个 $1$，这里安利一个 c++ 内置函数 `__builtin_popcountll(x)`，可以求出 $x$ 二进制下 $1$ 的个数，且由于其内部实现优秀，其时间复杂度不是 $O(w)$，而是 $O(1)$。

我个人习惯写记忆化搜索（真的很好写呀），设 $f_{pos, s, three, diff}$ 为记忆化数组，然后就是模板了，注意零不能算在答案里，需要让最终的答案减去一。

时间复杂度 $O(k\cdot n\cdot 2^w)$，其中 $k = 3, w = 10$。

```c++
const int N = 501, mod = 998244353;
int num[N], f[N][3][2][1025];
int dfs(int pos, int s, bool three, int diff, bool zero, bool limit){
	if(!pos) return ((s == 0) + three + (__builtin_popcountll(diff) == 3) == 1 ? 1 : 0);
	if(!zero && !limit && f[pos][s][three][diff] != -1) return f[pos][s][three][diff];
	int lim = (limit ? num[pos] : 9), res = 0;
	for(int i = 0; i <= lim; i++){
		if(zero && !i) res += dfs(pos - 1, s, three, diff, true, false);  // 前导零不能算在 diff 里！
		else res += dfs(pos - 1, (s + i) % 3, three | (i == 3), diff | (1 << i), false, limit & (i == lim));
		res %= mod;
	}
	return f[pos][s][three][diff] = res;
}
char s[N];
void get_ans(){
	int len = strlen(s + 1);
	for(int i = len; i; i--) num[len - i + 1] = s[i] ^ 48;
	memset(f, -1, sizeof(f));
	print(dfs(len, 0, false, 0, true, true) - 1), putchar('\n');
}
signed main(){
	scanf("%s", s + 1);
	get_ans();
	return 0;
}
```

不难发现，$three$ 这一维是可以扔掉的，可以根据 $diff$ 判断是否有数字 $3$，时空常数都会小一些，代码如下：

```c++
const int N = 501, mod = 998244353;
int num[N], f[N][3][1025];
int dfs(int pos, int s, int diff, bool zero, bool limit){
	if(!pos) return ((s == 0) + ((diff >> 3) & 1) + (__builtin_popcountll(diff) == 3) == 1 ? 1 : 0);
	if(!zero && !limit && f[pos][s][diff] != -1) return f[pos][s][diff];
	int lim = (limit ? num[pos] : 9), res = 0;
	for(int i = 0; i <= lim; i++){
		if(zero && !i) res += dfs(pos - 1, s, diff, true, false);
		else res += dfs(pos - 1, (s + i) % 3, diff | (1 << i), false, limit & (i == lim));
		res %= mod;
	}
	return f[pos][s][diff] = res;
}
char s[N];
void get_ans(){
	int len = strlen(s + 1);
	for(int i = len; i; i--) num[len - i + 1] = s[i] ^ 48;
	memset(f, -1, sizeof(f));
	print(dfs(len, 0, 0, true, true) - 1), putchar('\n');
}
signed main(){
	scanf("%s", s + 1);
	get_ans();
	return 0;
}
```

需要注意的点是，条件三需要**恰好**使用三个不同的数字，题意要求**恰好**满足三个条件中的一个，不要写成任意一个了。

---

### 题解 6：钦定我是杂鱼

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-07-07 16:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/do3invzo

数位 DP + 状压。

对于第一种情况，发现除以 $3$ 的余数为所有数位上的数之和除以 $3$ 的余数，记录一个 $sum$ 即可。

对于第三种情况，可以用状压，压缩是否出现过数字 $x$，popcount 一下即可算出有多少数字。同时顺便把第二种情况搞了，直接看状压后二进制下第 $4$ 位是否为 $1$ 就行。

还有就是要**刚好满足一种情况**且**注意前导零**。

[Code](https://atcoder.jp/contests/abc465/submissions/77205384)

---

### 题解 7：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-07-07 12:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4c7mpjtr

考虑数位 DP。我们只需要记录当前用的数字集合、模 $3$ 的值和是否包含 $3$ 这个数字。

对于数字集合，可以使用状态压缩进 $2^{10}$ 大小的数。然后使用 `__builtin_popcount()` 即可求出使用的大小。**注意不要记录到前导 $0$。**


这样复杂度等于状态数，为 $\log_{10}N\times2^{10}\times2\times2\times2\times3$ 完全可过。
```cpp
#include <bits/stdc++.h>
using namespace std;
string n;
const int maxn=550,mod=998244353;
int dp[maxn][1024][2][2][3][2];
int dfs(int pos,int use,bool have3,bool lim,int mod3,bool lead0){
    if(pos==n.size())return ((((__builtin_popcount(use)==3)+have3+(mod3==0))==1)&&(!lead0))?1:0;
    if(dp[pos][use][have3][lim][mod3][lead0]!=-1)return dp[pos][use][have3][lim][mod3][lead0];
    int up=lim?n[pos]-'0':9,ans=0;
    for(int i=0;i<=up;i++){//下面代码中，n 开头的表示新的这个值
        int nuse,nmod3=(mod3+i)%3;
        bool nhave3=have3||(i==3),nlim=lim&&(i==up),nlead0=lead0&&(i==0);
        if(!nlead0)nuse=use|(1<<i);//排除前导0
        else nuse=0;
        ans+=dfs(pos+1,nuse,nhave3,nlim,nmod3,nlead0);
        ans%=mod;
    }
    return dp[pos][use][have3][lim][mod3][lead0]=ans;
}
signed main() 
{
    memset(dp,-1,sizeof(dp));
    cin>>n;
    cout<<dfs(0,0,0,1,0,1);
    return 0;
}


```

:::success[再放一个美观（？）一点的]
```cpp
#include <bits/stdc++.h>
using namespace std;
string n;
const int maxn = 550, mod = 998244353;
int dp[maxn][1024][2][2][3][2];
int dfs(int pos, int use, bool have3, bool lim, int mod3, bool lead0) {
	if (pos == n.size())
	{
		return ((((__builtin_popcount(use) == 3) + have3 + (mod3 == 0)) == 1) && (!lead0)) ? 1 : 0;
	}
	if (dp[pos][use][have3][lim][mod3][lead0] != -1)
	{
		return dp[pos][use][have3][lim][mod3][lead0];
	}
	int up = lim ? n[pos] - '0' : 9, ans = 0;
	for (int i = 0; i <= up; i++) { //下面代码中，n 开头的表示新的这个值
		int nuse, nmod3 = (mod3 + i) % 3;
		bool nhave3 = have3 || (i == 3), nlim = lim&&(i == up), nlead0 = lead0&&(i == 0);
		if (!nlead0)nuse = use | (1 << i); //排除前导0
		else nuse = 0;
		ans += dfs(pos + 1, nuse, nhave3, nlim, nmod3, nlead0);
		ans %= mod;
	}
	return dp[pos][use][have3][lim][mod3][lead0] = ans;
}
signed main() {
	memset(dp, -1, sizeof(dp));
	cin >> n;
	cout << dfs(0, 0, 0, 1, 0, 1);
	return 0;
}
```
:::

---

### 题解 8：[AT_abc465_e] 吃上了

- 作者：shiziyu111（UID 615607）
- 发布时间：2026-07-04 22:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/if995uoa

烂题，属于是那种条件多，但毫无新意的缝合怪。

看到 $n\leq 10^{500}$ 时就可以想到数位 DP，因为需要判断前导零，于是乎我们在原先的状态中加上一位，表示前面是否全是零，于是乎我们设 $dp_{pos,limit1,limit2,sum,k,S}$ 表示：在第 $pos$ 位，是否达到原先数组上界，前面是否全是零，数字之和在对 $3$ 取余的结果为 $sum$，是否有数字 $3$，拥有的数字集合为 $S$ 时的方案数。

转移需要看是否有前导零：有前导零的话就不算零，有前导零时方程式为：

$$dp_{pos+1,limit1\&(i=a_{pos}),1,(sum+i)\bmod3,k,S}=dp_{pos+1,limit1\&(i=a_{pos}),1,(sum+i)\bmod3,k,S}+dp_{pos,limit1,limit2,sum,k,S}$$

没有的话方程式为：

$$dp_{pos+1,limit1\&(i=a_{pos}),0,(sum+i)\bmod3,k,S|2^i}=+dp_{pos,limit1,limit2,sum,k,S}$$

最后需要去除全为 $0$ 的情况，即减一，就做完了。
# Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=505,mod=998244353;
char s[N];
int a[N];
int dp[N][2][2][5][3][(1<<11)];
int n;
int ans=0;
int check(int sum,int ok,int z)
{
	int res=0;
	for(int i=0;i<=9;i++)
	{
		res+=((z>>i)&1);
	}
	return (sum==0)+(ok==1)+(res==3);
}
signed main()
{
	scanf("%s",s+1);
	n=strlen(s+1);
	for(int i=1;i<=n;i++)
	{
		a[i]=s[i]-'0';
	}
	dp[1][1][1][0][0][0]=1;
	for(int pos=1;pos<=n;pos++)
	{
		for(int limit=0;limit<=1;limit++)
		{
			for(int li=0;li<=1;li++)
			{
				int up=limit?a[pos]:9;
				for(int i=0;i<=up;i++)
				{
					for(int sum=0;sum<=2;sum++)
					{
						for(int ok=0;ok<=1;ok++)
						{
							for(int z=0;z<(1<<10);z++)
							{
								if(i==0&&li==1)
								{
									dp[pos+1][limit&(i==a[pos])][1][(sum+i)%3][ok][z]+=dp[pos][limit][li][sum][ok][z];
									dp[pos+1][limit&(i==a[pos])][1][(sum+i)%3][ok][z]%=mod;
									continue;
								}
								dp[pos+1][limit&(i==a[pos])][0][(sum+i)%3][ok|(i==3)][(1<<i)|z]+=dp[pos][limit][li][sum][ok][z];
								dp[pos+1][limit&(i==a[pos])][0][(sum+i)%3][ok|(i==3)][(1<<i)|z]%=mod;
							}
						}
					}
				}
			}
		}
	}
	int ans=0,ans1=0,ans2=0,ans3=0;
	for(int limit=0;limit<=1;limit++)
	{
		for(int li=0;li<=1;li++)
		{
			for(int sum=0;sum<=2;sum++)
			{
				for(int ok=0;ok<=1;ok++)
				{
					for(int z=0;z<(1<<10);z++)
					{
						if(check(sum,ok,z)==1)
						{
							ans+=dp[n+1][limit][li][sum][ok][z];
							if(check(sum,0,0)==1)
							{
								ans1+=dp[n+1][limit][li][sum][ok][z];
							}
							if(check(1,ok,0)==1)
							{
								ans2+=dp[n+1][limit][li][sum][ok][z];
							}
							if(check(1,0,z)==1)
							{
								ans3+=dp[n+1][limit][li][sum][ok][z];
							}
							ans%=mod;
						}
					}
				}
			}
		}
	}
	//printf("%lld %lld %lld ",ans1,ans2,ans3);
	printf("%lld",ans-1);
	return 0;
}

```

---

### 题解 9：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：Bestart（UID 1062290）
- 发布时间：2026-07-05 09:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pp2c8nur

暴力很好写，略去。

自然的，想到数位 DP，下面分析每个条件：

1. $x$ 是 $3$ 的倍数：这个条件通过小学数学可以转化为 $x$ 的各位数码加起来的和为 $3$ 的倍数，代码实现时，存储用的变量 $sum$ 可以对 $3$ 取余，方便记忆化。
2. $x$ 的十进制含 $3$：递归过程中处理即可，可以使用布尔变量存储。
3. $x$ 的十进制有 $3$ 个不同的数码：由于需要记忆化，对数码 $0\sim9$ 进行压位，得到范围为 $[0,2^{10})$ 的整型变量 $S$，其二进制表示下为 $1$ 的数码个数即为不同数码数。

分析空间复杂度：$O\left(\log N\times3\times2\times2^{10}\right) \approx O\left(3 \times 10^6\right)$ 可以通过。

实现时注意 $0$ 也只满足一个条件，需要去掉。

:::success[代码]

[ATcoder 提交记录](https://atcoder.jp/contests/abc465/submissions/77219520)。

```cpp
/*

Start Code At 2026-07-04 20:30:44 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf , 1 , fread_cnt , stdin) , p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db    = double ;
using i128  = __int128 ;
using ll    = long long ;
using ldb   = long double ;
using uint  = unsigned int ;
using ui128 = unsigned __int128 ;
using ull   = unsigned long long ;

#define inline
//#define int long long

mt19937 rnd( chrono :: system_clock :: now() .time_since_epoch() .count() ) ;

const uint fread_cnt = 1 << 20 | 10 ;
const uint mod = 998244353 ;
const uint MN = 1e6 + 10 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template <typename T = int>
inline T read() 
{
	bool f = 0 ;  T x = 0 ;  char ch = gc() ;
	
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	
	return f ? -x : x ;
}

/*
210
88

100
38
*/

string s ;
uint dp[501][3][2][1024] , cnt ;
inline uint dfs (uint pos , bool limit , bool lead , uint sum , bool jud3 , uint S) 
{
	if(pos == 0) 
	{
		bool ok1 = sum == 0 ;  // 已提前对 $3$ 取模
		bool ok2 = jud3 ;  // 是否含有 `3`
		bool ok3 = __builtin_popcount(S) == 3 ;  // __builtin_popcount 是 GCC 编译器内置的计算二进制下为 `1` 的位置个数的函数
		if(ok1 && !ok2 && !ok3)  return 1 ;
		if(!ok1 && ok2 && !ok3)  return 1 ;
		if(!ok1 && !ok2 && ok3)  return 1 ;  // 只满足一个条件的才进行统计
		return 0 ;
	}
	if(!limit && !lead && dp[pos][sum][jud3][S])  return dp[pos][sum][jud3][S] ;  // 记忆化
	
	uint up = limit ? s[pos]^48 : 9 , res = 0 ;
	for(uint i = 0 ; i <= up ; ++ i) 
	{
		res = (res + dfs(pos-1 , limit && i==up , lead && i==0 , (sum+i)%3 , jud3 || i==3 , i!=0 || !lead ? S | (1u << i) : S)) % mod ;  // 对于 S，没有前导 0 时加入 i
	}
	return dp[pos][sum][jud3][S] = res ;  // 记忆化
}


inline bool solve() 
{
	
//	暴力代码
//	uint n , ans = 0 ;
//	cin >> n ;
//	set<uint> st ;
//	for(uint i = 1 ; i <= n ; ++ i) 
//	{
//		st .clear() ;
//		uint x = i ;
//		bool ok1 = x % 3 == 0 ;
//		bool ok2 = 0 ;
//		while(x)  ok2 |= x%10 == 3 , st .insert(x % 10) , x /= 10 ;
//		bool ok3 = st .size() == 3 ;
//		if(ok1 && !ok2 && !ok3)  ++ ans ;
//		if(!ok1 && ok2 && !ok3)  ++ ans ;
//		if(!ok1 && !ok2 && ok3)  ++ ans ;
//	}
//	cout << ans << '\n' ;
	
	cin >> s ;
	uint n = s .size() ;
	reverse(s .begin() , s .end()) , s = " " + s ;
	cout << dfs(n , 1 , 1 , 0 , 0 , 0) - 1 << '\n' ;  // 高位往低位枚举，需要去掉 0
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin.tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int t = 1 ;   cin >> t ;   while(t --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}
```

:::

---

### 题解 10：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-07-07 13:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hqctxek3

比较典的数位 DP，相当于一个套路小合集（？

考虑如何分别处理三个约束。

1. 第一个约束，数字是三的倍数可以转化为数位和是三的倍数。实际实现的时候可以记录数位和模 $3$ 的值。
2. 第二个约束，使用一个 bool 变量记录是否出现过 $3$ 就可以了。
3. 第三个约束，可以考虑状态压缩。我们将 $0\sim 9$ 是否出现过压缩成一个 $10$ 位的二进制数，最后使用 `__builtin_popcount` 还原出来就可以了。

对于第三个约束，由于不能把前导 $0$ 记录成出现过 $0$，所以还要记录是否为前导 $0$。注意 $0$ 不计入答案，但是它满足条件 $1$ 而不满足条件 $2,3$，所以也会被计入，需要判断一下。然后直接贺数位 DP 板子就可以了。

```cpp
#include <bits/stdc++.h>
#define int long long 
#define endl '\n'
using namespace std;

const int N = 500 + 5;
string n;
int dp[N][3][1024][2][2][2];
//位，和摸3，状压，有无三，前导0，填满 

int dfs(int x, int m, int S, bool is3, bool is0, bool up) {
	if(x == n.size()) {
		int p = __builtin_popcount(S);
		if((m == 0) + (p == 3) + is3 == 1 && !is0) return 1;
		return 0;
	}
	if(dp[x][m][S][is3][is0][up] ^ -1) return dp[x][m][S][is3][is0][up];
	int lim = up ? n[x] - '0' : 9, res = 0;
	for(int i = 0; i <= lim; i ++ ) {
		int nx = x + 1, nm = (m + i) % 3, nis3 = is3 | (i == 3);
		int nis0 = is0 & (i == 0), nup = up & (i == lim), nS = S;
		if(!nis0) nS |= (1 << i);
		res = (res + dfs(nx, nm, nS, nis3, nis0, nup)) % 998244353;
	}
	return dp[x][m][S][is3][is0][up] = res;
}

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	memset(dp, -1, sizeof dp);
	cout << dfs(0, 0, 0, false, true, true) << endl;
	return 0;
} 
```

---

### 题解 11：ABC465E 数位DP+状压DP

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-07-07 10:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wg1xbqk1

写题解的背景看[这里](https://www.luogu.com.cn/article/shcr0hop)。

题目传送门：[洛谷](https://www.luogu.com.cn/problem/AT_abc465_e)，[AtCoder](https://atcoder.jp/contests/abc465/tasks/abc465_e)。

::::info[观察]
- 题目要求取余。
- 题目要统计数量。
- 题目关心位的状况。
- 题目范围巨大。

[数位 DP](https://oi-wiki.org/dp/number/)！
::::
::::info[转换]
$x$ 是 $3$ 的倍数：$x$ 各个位之和是 $3$ 的倍数（~~这似乎小学学过~~），维护一个状态，表示现在构造出的数对 $3$ 的模数。

其他还有两个条件，可以通过维护一维状态表示 $x$ 十进制表示中拥有哪些数字。

这里用二进制**状态压缩**（[状压 DP](https://oi-wiki.org/dp/state/)）来表示拥有的数字集合：十进制数的十个数字，正好对应二进制数的十个位。第 $i$ 位为 $1$ 表示数字 $i$ 已经出现过，为 $0$ 则表示没出现过。

![](https://cdn.luogu.com.cn/upload/image_hosting/hmr3a53w.png)

例如，如图，数字集合 $\{9,7,4,3,1\}$ 对应的二进制掩码为：$2^9+2^7+2^4+2^3+2^1=512+128+16+8+2=666$。

所以代码中用 `s` 这一维状态来维护当前构造出的数包含了哪些数字，更新时通过自己设计的位运算函数将第 $x$ 位设为 $1$ 即可。

::::
::::info[设计]
在基本数位 DP 基础上，增加两个状态，有：
$dp_{w,s,y,t}$ 表示**已经**构造完 $w$ 个数位，已经构造出的数各个数位状况为 $s$（见“观察”部分定义），对 $3$ 取余为 $y$，若 $t$ 为 $1$ 表示之前取的数已经是可以取的数的上限，否则没有到达上限。
::::
::::info[转移]
从最高位向最低位 DFS。  
枚举当前位数字 $i$： 
- 若 $t=1$：$i$ 上限为 $n_{w+1}$。否则上限为 $9$。  
- 若 $s=0$ 且 $i=0$：仍为前导零，转态不变。否则：更新集合 $s$，更新 $y$。

对应更新表示是否紧贴的 $t$。

累加子状态结果即为当前状态答案。
::::
::::success[AC Code]
```cpp
#include<iostream>
#include<string>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
const int MOD=998244353;
int dp[505][1024][3][2];
bool vis[505][1024][3][2];
string n;
int g;
bool bithave3(int s){
	return (s>>3)&1;
}
int bitto1(int s,int x){
	if((s>>x)&1)
		return s;
	else
		return s+(1<<x);
}
int dfs(int w,int s,int y,bool t){
	if(vis[w][s][y][t])
		return dp[w][s][y][t];
	if(w==g){
		vis[w][s][y][t]=1;
		if(s==0)
			return 0;
		int k=0;
		k+=(__builtin_popcount(s)==3);
		k+=(y==0);
		k+=bithave3(s);
		if(k==1){
			return dp[w][s][y][t]=1;
		}else{
			return 0;
		}
	}
	int sum=0;
	if(t){
		F(i,0,n[w+1]){
			if(s==0&&i==0)
				(sum+=dfs(w+1,s,y,(i==n[w+1])))%=MOD;
			else
				(sum+=dfs(w+1,bitto1(s,i),(y+i)%3,(i==n[w+1])))%=MOD;
		}
	}else{
		F(i,0,9){
			if(s==0&&i==0)
				(sum+=dfs(w+1,s,y,0))%=MOD;
			else
				(sum+=dfs(w+1,bitto1(s,i),(y+i)%3,0))%=MOD;
		}
	}
	vis[w][s][y][t]=1;
	return dp[w][s][y][t]=sum;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	if(n=="0"){
		cout<<0;
		return 0;
	}
	g=n.size();
	n=' '+n;
	F(i,1,g){
		n[i]-='0';
	}
	cout<<dfs(0,0,0,1);
	return 0;
}
```

[评测记录](https://atcoder.jp/contests/abc465/submissions/77232651)。
::::

---

### 题解 12：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：stripe_python（UID 928879）
- 发布时间：2026-07-09 11:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mopv6vjh

数位 DP 板子。

考虑记搜实现，记录数码和模 $3$ 的值和哪些数码被使用过。套路地记录当前数位、当前上限、是否处于前导零区，可以进行转移。

粗略分析一下状态数是 $3 \times 2^{10} \times 500$ 的。

```cpp line-numbers
string s;
bool vis[505][4][1 << 10];
mint f[505][4][1 << 10];
mint dfs(int x, bool lim, int d, int mask, bool lead0) {
    if (!lim && !lead0 && vis[x][d][mask]) return f[x][d][mask];
    if (x == (int)s.size()) {
        if (lead0) return 0;
        int c = (d == 0) + (mask >> 3 & 1) + (popcount(mask) == 3);
        return c == 1 ? 1 : 0;
    }
    int up = lim ? s[x] - '0' : 9; 
    mint res = 0;
    for (int i = 0; i <= up; i++) {
        bool nl = lead0 && (i == 0);
        int ms = nl ? 0 : (mask | (1 << i));
        res += dfs(x + 1, lim && (i == up), (d + i) % 3, ms, nl);
    }
    if (!lim && !lead0) vis[x][d][mask] = 1, f[x][d][mask] = res;
    return res;
}

void _main() {
    cin >> s;
    cout << dfs(0, 1, 0, 0, 1);
}
```

---

### 题解 13：ABC465E ！？板板？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-07-08 16:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/npwawy2h

数位 DP 板子题。

$N<10^{500}$，而题目跟数位有关，直接考虑数位 DP。

定义状态 $dp_{i,j,k,l}$ 表示当前考虑到数的第 $i$ 位，出现的数位为 $j$（$j$ 使用状态压缩，$j \in[0,2^{10}-1]$），数位之和模 $3$ 等于 $k$，贴 / 不贴上界（$N$）的方案数。

因此，应枚举当前位置、出现数位、数位之和还有当前数位，进行 DP。

设当前数位为 $n_i$，枚举到的当前数位为 $m$。对贴 / 不贴上界进行分类讨论。

- 如果这一位不贴上界，则下一位仍然不贴上界。则可以得到状态转移方程：$dp_{i,j,k,0}\rightarrow
  dp_{i+1,j|2^{m},(k+m)\mod 3,0}$。
-  如果这一位贴上界，下一位仍然贴上界，则 $m=n_i$。
-  如果这一位贴上界，下一位不贴上界，则 $m<n_i$。
  
后两种情况转移方程与第一种情况相似，需对于 $l$ 稍作改动。

注意特判前导零：若 $m=0$ 且 $j=0$，则说明当前枚举到了前导零，应该设置 $dp_{i+1,j,k,0}=1$（相当于初始状态）然后 continue 掉。

统计答案时，依旧枚举 $j,k$，根据题意判断即可。

时间复杂度 $\Omicron(2^D D\log N)$，其中 $D=10$，可以通过。

[AC Submission](https://atcoder.jp/contests/abc465/submissions/77223602)

---

### 题解 14：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：Leonid（UID 420692）
- 发布时间：2026-07-08 13:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6gx80xs1

数位 dp 模板题。

对于第一个条件，由于十进制模 3 的特殊性，记录各位数字在模 3 意义下的和即可。

对于第二个条件，只需记录数位中是否出现过 3。

对于第三个条件，可以考虑使用二进制数字的第 i 位表示当前数字是否使用过，注意不要记录前导零。

特别注意题目中说的满足条件的数字是当且仅当满足一个条件的数字。

个人使用的是记搜写法，很好写。

```cpp
#include<bits/stdc++.h>

using namespace std;

#define ll long long
#define db double
#define ull unsigned ll

#define N 505
#define M 1000005
#define inf 1e18
#define eps 1e-9
#define mod 998244353
#define mod2 19260817
#define base1 12281
#define base2 16381

int len;
int num[N];

ll dp[N][4][2][1024][2][2];

int popcount(int x){
	int res=0;
	while(x){
		res+=(x&1);
		x>>=1;
	}
	return res;
}

ll dfs(int pos,int sum,bool chk3,int cnt,bool lim,bool head){
	if(pos>len) return ((!sum)+(chk3)+(popcount(cnt)==3)==1) && !head;
	if(dp[pos][sum][chk3][cnt][lim][head]) return dp[pos][sum][chk3][cnt][lim][head];
	int up=lim?num[pos]:9; ll res=0;
	for(int i=0;i<=up;++i){
		if(head && i==0){
			res=(res+dfs(pos+1,sum,chk3,cnt,lim&(i==up),1)%mod);
		} else {
			res=(res+dfs(pos+1,(sum+i)%3,chk3|(i==3),cnt|(1<<i),lim&(i==up),0))%mod;
		}
	}
	return dp[pos][sum][chk3][cnt][lim][head]=res;
}

int main(){
	char c=getchar();
	while(isdigit(c)){
		num[++len]=c-'0';
		c=getchar();
	}
	ll ans=dfs(1,0,0,0,1,1);
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 15：题解：AT_abc465_e [ABC465E] Digit Circus

- 作者：chenyuan3（UID 559528）
- 发布时间：2026-07-07 17:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0seujy1l

数位 DP。为方便表述，令 $\mathbb T$ 表示真值，$\mathbb F$ 表示假值。

## 状态设计

状态设计：$f_{i,k,m,h,S}$ 表示：

- 从 $N$ 的第 $i$ 位起
- 如果 $k$ 则限制小于等于 $N$ 的前 $i$ 位，否则无此限制
- 除以 $3$ 的余数为 $m$
- 如果 $h$ 则有数字 $3$，反之没有数字 $3$
- 所有数字组成的集合为 $S$（状态压缩）

的方案数。

## 边界条件

令 $N$ 是 $l$ 位数，则边界条件为 $f_{i,k,m,h,S}$，其中 $i=l$，且

- $m=0$、$h$、$|S|=3$ 这 $3$ 个条件满足恰好一个时为 $1$；
- 不满足上述条件时为 $2$。

## 转移方程

$$f_{i,k,m,h,S}=\sum_{c=0}^tf_{i+1,k\land(c=t),(m+c)\bmod3,h\lor(c=3),S\cup\{c\}}$$

其中如果 $k$ 则 $t$ 为 $N$ 从左往右的第 $i$ 个字符，否则 $t=9$。

## 代码

采用记忆化搜索。[AC 记录](https://atcoder.jp/contests/abc465/submissions/77214677)。

``` cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
string str;
ll f[510][2][3][2][1024], ans;
ll dfs(ll pos, bool tight, ll mod3, bool has3, ll mask)
{
	if (pos == str.size())
	{
		return !mod3 + has3 + (__builtin_popcount(mask) == 3) == 1;
	}
	ll &res = f[pos][tight][mod3][has3][mask];
	if (~res)
	{
		return res;
	}
	res = 0;
	for (ll cur = 0; cur <= (tight ? str[pos] - '0' : 9); cur++)
	{
		res = (res + dfs(pos + 1, tight && cur == str[pos] - '0', (mod3 + cur) % 3, has3 || cur == 3, mask || cur ? mask | (1 << cur) : 0)) % mod;
	}
	return res;
}
void solve()
{
	memset(f, -1, sizeof f);
	cin >> str;
	cout << (dfs(0, true, 0, false, 0) + mod - 1) % mod;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	ll t = 1;
	// cin >> t;
	while (t--)
	{
		solve();
	}
	return 0;
}
```

---

