# AT_arc164_d [ARC164D] 1D Coulomb

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc164_d

## 题目描述

对于一个长度为 $2N$，由 $N$ 个 `+` 和 $N$ 个 `-` 组成的字符串 $s$，我们考虑如下问题，并将其答案记作 $p(s)$。

> 在数轴上 $x=1,2,3,\ldots,2N$ 的位置上排列着 $2N$ 个小球，其中 $N$ 个小球带有 $+1$ 的电荷，其余 $N$ 个小球带有 $-1$ 的电荷。小球的电荷排列方式由 $s$ 给出，$s$ 的第 $i$ 个字符为 `+` 时，表示 $x=i$ 处放置一个带 $+1$ 电荷的小球，为 `-` 时，表示 $x=i$ 处放置一个带 $-1$ 电荷的小球。
>
> 每个小球会按照以下规则同时开始运动。数轴上数值较小的方向称为左，数值较大的方向称为右。
>
> - 对于每个小球，在每一时刻，$F$ 按如下公式计算：
>   $F = \lbrace$（自身左侧所有小球的电荷总和）$-$（自身右侧所有小球的电荷总和）$\rbrace \times$（自身的电荷）
> - 每个小球在每一时刻，如果 $F$ 为正则以每秒 $1$ 的速度向右移动，$F$ 为负则向左移动。
> - 若同一时刻同一坐标上同时存在带 $+1$ 电荷和 $-1$ 电荷的小球，则两者相互抵消并消失。
>
> 此时，所有小球从开始运动到消失为止所移动距离（消失位置与初始位置的绝对值之差）的总和是多少？

给定一个长度为 $2N$，由 `+`、`-`、`?` 组成的字符串 $T$。将 $T$ 中的 `?` 替换为 `+` 或 `-`，使得最终得到的字符串 $s$ 恰好有 $N$ 个 `+` 和 $N$ 个 `-`。对于所有可能的 $s$，求 $\sum p(s)$，并对 $998244353$ 取模。

在给定的约束和运动规则下，可以保证所有小球在有限时间内全部消失，且只要小球未消失，其 $F$ 的值不会为 $0$，不会出现三球及以上同时位于同一坐标的情况，且 $p(s)$ 一定为整数。

## 输入格式

输入通过标准输入给出。

> $N$ $T$

## 输出格式

输出 $\sum p(s)$ 对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
2
+??-
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
17
??????????????????????????????????
```

### 样例输出 #2

```text
285212526
```

## 提示

## 约束

- $1\leq N\leq 3000$
- $N$ 为整数
- $|T|=2N$
- $T$ 的每个字符为 `+`、`-` 或 `?`，且 `+` 和 `-` 的数量均不超过 $N$

## 样例解释 1

从 $T$ 可以得到的字符串 $s$ 有 `++--` 和 `+-+-`。对于 `++--`，开始运动时每个小球左右的电荷总和及 $F$ 的值如下图所示。 ![](https://img.atcoder.jp/arc164/403850a82c3adfb838197734344ae193.png) 因此，$x=1,2$ 的小球向右，$x=3,4$ 的小球向左运动。在这种情况下，每个小球之后都不会改变运动方向，$x=2,3$ 的小球将在 $0.5$ 秒后于 $x=2.5$ 相遇消失，$x=1,4$ 的小球将在 $1.5$ 秒后于 $x=2.5$ 相遇消失。在此期间，$x=2,3$ 的小球各自移动 $0.5$，$x=1,4$ 的小球各自移动 $1.5$，因此 $p(\texttt{++--})=4$。同理可得 $p(\texttt{+-+-})=2$，所以所求 $p(s)$ 的总和为 $6$。

## 样例解释 2

请输出 $p(s)$ 的总和对 $998244353$ 取模的结果。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc164_d [ARC164D] 1D Coulomb

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-08 22:01
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hoxkb43u

如果一个小球的某侧有两个带正电和带负电的小球撞在一起消失了，那么这一侧的电荷总数不变。因此实际上小球运动的方向并不会改变。

那么这个东西的本质其实就是括号匹配。

设 $f(i, j)$ 表示考虑前 $i$ 个小球，其中正电荷小球个数减去负电荷小球个数等于 $j$ 的方案数。$dis(i, j)$ 表示所有方案的小球的运动距离的和。

显然有：

$$f(i, j) = \begin{cases} f(i - 1, j - 1) &\mathrm{if}\ s_i = + \\ f(i - 1, j + 1) &\mathrm{if}\ s_i = - \\ f(i - 1, j - 1) + f(i - 1, j + 1) &\mathrm{if}\ s_i = \texttt{?} \end{cases}$$

方案数很好求，问题是我们怎么根据方案数求出距离呢？

首先，每个 $dis(i, j)$ 都可以从之前的状态转移过来，转移的方式和 $f$ 一样：

$$dis(i, j) = \begin{cases} dis(i - 1, j - 1) &\mathrm{if}\ s_i = + \\ dis(i - 1, j + 1) &\mathrm{if}\ s_i = - \\ dis(i - 1, j - 1) + dis(i - 1, j + 1) &\mathrm{if}\ s_i = \texttt{?} \end{cases}$$

关键是，每个 $f(i, j)$ 能给 $dis(i, j)$ 做多少贡献呢？

考虑当前有 $|j|$ 个电荷没有被消去，每个电荷都需要向右移动 $1$ 的距离，那么每种方案都能提供 $|j|$ 的贡献，$f(i, j)$ 种方案能提供 $f(i, j) \times |j|$ 的贡献。

因此只需要让 $dis(i, j) \leftarrow dis(i, j) + f(i, j) \times |j|$ 即可。

数组下标出现负数处理起来可能会有点麻烦，因此可以给数组第二维整体平移一下。

[code](https://atcoder.jp/contests/arc164/submissions/59540538)

---

### 题解 2：Coulomb 题解

- 作者：6_curly_L（UID 779955）
- 发布时间：2023-09-15 18:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kmrbvy4t

### 题意

数轴上有 $2N$ 个小球，$N$ 个小球带一个单位的正电荷，剩下的带一个单位的负电荷。分别计算每一个小球左右小球的电荷量的代数和，带正电的小球会向代数和较小的一方移动，带负电的小球相反。

小球移动速度相等，任意时刻内如果带正电的小球与带负电的小球在一个位置上，他们会相互抵消后消失。

定义一个小球移动的距离为起始位置与末尾位置的坐标的差的绝对值。某些小球的电性未定，求所有可能情况下所有小球移动距离之和。

### 分析

首先可以想到，两个小球抵消时对这个区域内的电荷的代数和不会有影响，也就是说一个小球的移动方向是不会改变的。

那么，因为移动速度相同，与一个小球相抵消的小球也是确定的，然后就形成了一个类似于括号匹配的问题。

由于电性不确定，考虑 dp。设 $F_{x,y,0/1}$ 表示前 $x$ 个字符，有 $y$ 个正电荷的总和/方案数。

因为最后相当于求的是配对的小球之间的距离和，我们可以考虑把距离拆开，枚举每一个位置，当前位置的贡献就是目前还未配对的小球个数。

因为能够配对的小球一定会配对，所以我们仅用小球总个数和带正电的个数就能求出未配对的小球个数。

然后转移即可。复杂度 $O(n^2)$

### 代码

```CPP
#include<bits/stdc++.h>
#define N 3010
#define int long long
using namespace std;
const int mod=998244353;

char s[N*2];
int f[N*2][N][2];

signed main(){
	memset(f,0,sizeof(f));
	int n;
	scanf("%lld\n%s",&n,s+1);
	f[0][0][0]=0;
	f[0][0][1]=1;
	for(int i=0;i<2*n;i++){
		int minx=min(i,n);
		for(int j=0;j<=minx;j++){
			if(f[i][j][1]==0) continue;
			int x=j,y=i-j,num=abs(x-y);
			if(s[i+1]=='+'||s[i+1]=='?'){
				f[i+1][x+1][1]=(f[i+1][x+1][1]+f[i][j][1])%mod;
				if(x>=y) f[i+1][x+1][0]=(f[i+1][x+1][0]+f[i][j][0]+(num+1)*f[i][j][1]%mod)%mod;
				else f[i+1][x+1][0]=(f[i+1][x+1][0]+f[i][j][0]+(num-1)*f[i][j][1]%mod)%mod;
			}
			if(s[i+1]=='-'||s[i+1]=='?'){
				f[i+1][x][1]=(f[i+1][x][1]+f[i][j][1])%mod;
				if(x<=y) f[i+1][x][0]=(f[i+1][x][0]+f[i][j][0]+(num+1)*f[i][j][1]%mod)%mod;
				else f[i+1][x][0]=(f[i+1][x][0]+f[i][j][0]+(num-1)*f[i][j][1]%mod)%mod;
			}
		}
	}
	printf("%lld",f[n*2][n][0]);
	return 0;
}
```

---

### 题解 3：AT_arc164_d [ARC164D] 1D Coulomb 题解

- 作者：_zzzzzzy_（UID 715244）
- 发布时间：2023-09-08 20:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/8myulox6

# 思路

发现我们可以设 $dp_{i,j}$ 表示前 $i$ 个字母，$+$ 和 $-$ 的个数差 $j$ 的方案数，然后用 $sum_{i,j}$ 表示方案数的距离和。

然后我们对于第 $i$ 个是 $-$，那么就用 $dp_{i-1,j+1}$ 转移过来，然后 $sum$ 同理。

然后 $-$ 和 $?$ 也能写出来。

最后我们考虑怎么用 $dp_{i,j}$ 来转移 $sum_{i,j}$。

发现 $dp_{i,j}$ 的每个方案能够产生 $n-j$ 的贡献。

这里在 $j$ 大于 $n$ 的时候变成 $j-n$。

然后最后的答案就是 $sum_{n\times 2, n}$，$dp_{0,n}$ 的初始化是 $1$。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
const int maxn = 6050, mod = 998244353;
char s[maxn];
i64 dp[maxn][maxn];
i64 sum[maxn][maxn];
int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.precision(6);

	int n, m;
	cin >> n >> (s + 1);
	m = n * 2;
	dp[0][n] = 1;
	for (int i =  1; i <= m; i++) {
		if (s[i] != '-') {
			for (int j = n - i; j <= n + i; j++) {
				dp[i][j] = (dp[i][j] + dp[i - 1][j - 1]) % mod;
				sum[i][j] = (sum[i][j] + sum[i - 1][j - 1]) % mod;
			}
		} if (s[i] != '+') {
			for (int j = n - i; j <= n + i; j++) {
				dp[i][j] = (dp[i][j] + dp[i - 1][j + 1]) % mod;
				sum[i][j] = (sum[i][j] + sum[i - 1][j + 1]) % mod;
			}
		}
		for (int j = n - i; j <= n + i; j++) {
			sum[i][j] = (sum[i][j] + (dp[i][j] * abs(n - j)) % mod) % mod;
		}
	}
	cout << sum[m][n];
	return 0;
}
```

---

### 题解 4：题解：AT_arc164_d [ARC164D] 1D Coulomb

- 作者：ny_123457（UID 1368090）
- 发布时间：2024-12-28 11:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6nwfjibq

## Part 1.思路
本题可以写动态规划通过，本篇题解主要介绍动态规划的做法。  
首先我们可以定义 $f_{i,j}$ 为前 $i$ 个字母中 $+$ 和 $-$ 的个数差 $j$ 的方案数，用一个数组记录它们的距离和，用 $ans$ 数组表示，如果第 $i$ 个是 $-$ 则 $f_{i,j}$ 就应该是 $f_{i-1,j-1}$ 转移过来，另一个记录距离的数组也一样。  
**难点**：$f_{i,j}$ 怎么转移 $ans_{i,j}$？  
可以发现 $f_{i,j}$ 的每个方案能产生 $n-j$ 的价值（当 $j>n$ 时为 $j-n$），此时需要输出的答案就为 $ans_{n \times 2,n}$ 了。  
唯一需要注意的点就是要将 $f_{0,n}$ 初始化为 $1$。
## Part 2.代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
char s[6005];
long long n,f[6005][6005],ans[6005][6005];
int main(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>s[i];
	f[0][n]=1;
	for(int i=1;i<=n*2;i++){
		if(s[i]!='-'){
			for(int j=n-i;j<=n+i;j++){
				f[i][j]=(f[i][j]+f[i-1][j-1])%mod;
				ans[i][j]=(ans[i][j]+ans[i-1][j-1])%mod;
			}
		} 
		if(s[i]!='+'){
			for(int j=n-i;j<=n+i;j++){
				f[i][j]=(f[i][j]+f[i-1][j+1])%mod;
				ans[i][j]=(ans[i][j]+ans[i-1][j+1])%mod;
			}
		}
		for(int j=n-i;j<=n+i;j++){
			ans[i][j]=(ans[i][j]+(f[i][j]*abs(n-j))%mod)%mod;
		}
	}
	cout<<ans[n*2][n];
	return 0;
}
```

---

### 题解 5：ARC164D题解

- 作者：hanjinghao（UID 187034）
- 发布时间：2023-07-11 20:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/jgklagae

先考虑一个**没有问号的序列**如何计算答案。我们开一个栈，然后从左往右扫描每一个字符，考虑以下几种情况：

1、当前字符为加号

如果栈内有减号，那么答案加上当前位置减去栈顶减号的位置之差，然后栈顶减号出栈。

否则，这个加号入栈。

2、当前字符为减号

如果栈内有加号，那么答案加上当前位置减去栈顶加号的位置之差，然后栈顶加号出栈。

否则，这个减号入栈。

显然，最后栈一定是空的。

现在考虑**有问号的情况**。为了方便设计状态，我们换一种方法计算答案：

1、加号入栈

答案加上入栈后栈内加号个数。

2、加号出栈

答案加上出栈后栈内加号个数。

3、减号入栈

答案加上入栈后栈内减号个数。

4、减号出栈

答案加上出栈后栈内减号个数。

设 $ f_{i,j} $ 表示前 $ i $ 个字符，加号和减号个数之差为 $ j $ 的答案之和，$ g_{i,j} $ 表示其方案数。为了防止出现负数下标，我们可以把第二维整体加上 $ n $。

转移见代码：

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

template < typename T >
inline void read(T &x)
{
	bool flg = x = 0;
	char c;
	while ((c = getchar()) < 48 || c > 57)
		flg |= c == '-';
	do
		x = (x << 1) + (x << 3) + (c ^ 48);
	while ((c = getchar()) > 47 && c < 58);
	if (flg) x = -x;
}

int OUTPUT[45];

template < typename T >
inline void write(T x)
{
	if (x < 0)
	{
		putchar('-');
		x = -x;
	}
	int len = 0;
	do
	{
		OUTPUT[++len] = x % 10 | 48;
		x /= 10;
	}while (x);
	while (len)
		putchar(OUTPUT[len--]);
}

template < typename T >
inline void writesp(T x)
{
	write(x);
	putchar(32);
}

template < typename T >
inline void writeln(T x)
{
	write(x);
	putchar(10);
}

const int N = 6005, P = 998244353;
char s[N];
int f[N][N], g[N][N];

inline void Add(int &x, int y)
{
	x += y;
	if (x >= P) x -= P;
}

int main()
{
	int n;
	read(n);
	int m = (n << 1);
	scanf("%s", s + 1);
	if (s[1] == '+') f[1][n + 1] = g[1][n + 1] = 1;
	else if (s[1] == '-') f[1][n - 1] = g[1][n - 1] = 1;
	else f[1][n + 1] = g[1][n + 1] = f[1][n - 1] = g[1][n - 1] = 1;
	for (int i = 2; i <= m; ++i)
		if (s[i] == '+')
		{
			for (int j = 1; j <= n; ++j)
				if (g[i - 1][n + j - 1])
				{
					g[i][n + j] = g[i - 1][n + j - 1];
					f[i][n + j] = (f[i - 1][n + j - 1] + (ll)j * g[i - 1][n + j - 1]) % P;
				}
			for (int j = 0; j < n; ++j)
				if (g[i - 1][n - j - 1])
				{
					g[i][n - j] = g[i - 1][n - j - 1];
					f[i][n - j] = (f[i - 1][n - j - 1] + (ll)j * g[i - 1][n - j - 1]) % P;
				}
		}
		else if (s[i] == '-')
		{
			for (int j = 1; j <= n; ++j)
				if (g[i - 1][n - j + 1])
				{
					g[i][n - j] = g[i - 1][n - j + 1];
					f[i][n - j] = (f[i - 1][n - j + 1] + (ll)j * g[i - 1][n - j + 1]) % P;
				}
			for (int j = 0; j < n; ++j)
				if (g[i - 1][n + j + 1])
				{
					g[i][n + j] = g[i - 1][n + j + 1];
					f[i][n + j] = (f[i - 1][n + j + 1] + (ll)j * g[i - 1][n + j + 1]) % P;
				}
		}
		else
		{
			for (int j = 1; j <= n; ++j)
				if (g[i - 1][n + j - 1])
				{
					g[i][n + j] = g[i - 1][n + j - 1];
					f[i][n + j] = (f[i - 1][n + j - 1] + (ll)j * g[i - 1][n + j - 1]) % P;
				}
			for (int j = 0; j < n; ++j)
				if (g[i - 1][n - j - 1])
				{
					g[i][n - j] = g[i - 1][n - j - 1];
					f[i][n - j] = (f[i - 1][n - j - 1] + (ll)j * g[i - 1][n - j - 1]) % P;
				}
			for (int j = 1; j <= n; ++j)
				if (g[i - 1][n - j + 1])
				{
					Add(g[i][n - j], g[i - 1][n - j + 1]);
					Add(f[i][n - j], (f[i - 1][n - j + 1] + (ll)j * g[i - 1][n - j + 1]) % P);
				}
			for (int j = 0; j < n; ++j)
				if (g[i - 1][n + j + 1])
				{
					Add(g[i][n + j], g[i - 1][n + j + 1]);
					Add(f[i][n + j], (f[i - 1][n + j + 1] + (ll)j * g[i - 1][n + j + 1]) % P);
				}
		}
	writeln(f[m][n]);
	return 0;
}
```

---

### 题解 6：题解：AT_arc164_d [ARC164D] 1D Coulomb

- 作者：gcx114514（UID 575275）
- 发布时间：2025-05-07 17:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5imxc7e2

吐槽一下洛谷的神经翻译，还是 vjudge 的翻译合理。

首先考虑如何刻画每个位置的 $f_i$ 值，发现我们只需要记录前面有多少个 $+1$ 就可以得到了，那么先尝试设 $dp_{i,j}$ 表示到了第 $i$ 位前面（不包括 $i$）有 $j$ 个 $+1$ 的答案。

再来分析一下题目，由于移动速度相同，并且当两个小球抵消之后对其他元素没有别的影响，那么我们可以将问题转换成括号匹配问题，对于一对括号的贡献是两端的距离差。

直接将距离差拆成前面点位置的负值加上后面点的位置，我们在 dp 的过程中可以计算当前点是左括号还是右括号。当然，由于每个位置的值不固定，就会存在到达同一个位置有多种方案，那么再求 $f_{i,j}$ 为方案数。
这样状态数是 $O(n^2)$ 的，转移 $O(1)$，所以时间复杂度是 $O(n^2)$ 的，可以通过。
### Code
```cpp
#include <bits/stdc++.h>
#define pii pair<int,int>
#define pb emplace_back
#define ll long long
#define mk make_pair
#define se second
#define fi first
//#define mid ((l+r)>>1)
//#define rs now<<1|1
//#define ls now<<1
using namespace std;
bool Mst;
const int Max=3e3+10;
const int mod=998244353;
const int inf=1e9+10;

inline int read(){
	int res=0,v=1;
	char c=getchar();
	while(c<'0'||c>'9'){v=(c=='-'?-1:1);c=getchar();}
	while(c>='0'&&c<='9'){res=(res<<3)+(res<<1)+(c^48);c=getchar();}
	return res*v;
}

template <int mod>
struct modint{

	int val;

	static int norm(const int &x){return x<0?x+mod:x;}
	static int Norm(const int &x){return x>=mod?x%mod:x;}

	modint inv()const{
		int a=val,b=mod,u=1,v=0,t;
		while(b>0)t=a/b,swap(a-=t*b,b),swap(u-=t*v,v);
		return modint(u);
	}


	modint():val(0){}
	modint(const int &m):val(norm(m)){}
	modint(const long long &m):val(norm(m%mod)){}
	modint operator -()const{return modint(norm(-val));}
	bool operator ==(const modint &x){return val==x.val;}
	bool operator !=(const modint &x){return val!=x.val;}
	bool operator <=(const modint &x){return val<=x.val;}
	bool operator >=(const modint &x){return val>=x.val;}
	bool operator >(const modint &x){return val>x.val;}
	bool operator <(const modint &x){return val<x.val;}
	modint& operator *=(const modint &x){return val=static_cast<int>(1ll*val*x.val%mod),*this;}
	modint& operator <<=(const modint &x){return val=(1ll*val<<x.val)%mod,*this;}
	modint& operator +=(const modint &x){return val=Norm(1ll*val+x.val),*this;}
	modint& operator -=(const modint &x){return val=norm(1ll*val-x.val),*this;}
	modint& operator >>=(const modint &x){return val>>=x.val,*this;}
	modint& operator ^=(const modint &x){return val^=x.val,*this;}
	modint operator >>(const modint &x){return modint(*this)>>=x;}
	modint operator <<(const modint &x){return modint(*this)<<=x;}
	modint& operator /=(const modint &x){return *this*=x.inv();}
	modint operator +(const modint &x){return modint(*this)+=x;}
	modint operator -(const modint &x){return modint(*this)-=x;}
	modint operator *(const modint &x){return modint(*this)*=x;}
	modint operator /(const modint &x){return modint(*this)/=x;}
	modint operator ^(const modint &x){return modint(*this)^=x;}
	friend std::ostream& operator<<(std::ostream& os,const modint &a){return os<<a.val;}
	friend std::istream& operator>>(std::istream& is,modint &a){return is>>a.val;}
};

typedef modint<998244353>m98;

int n;
m98 dp[Max<<1][Max],f[Max<<1][Max];
char c[Max<<1];

int GetF(int i,int j,int opt,int R=0){
	//求在i之前有j个+1时的F_i，opt=1表示i选+否则选-。 
	int pre=-(i-1-j)+j;
	int suf=-(2*n-i-(n-j-opt))+(n-j-opt);
	return (((pre-suf)*(opt?1:-1))<0)?1:-1;
}

int sum[Max<<1];

bool Med;
signed main(){
	n=read();scanf("%s",c+1);
	f[0][0]=1;
	for(int i=n<<1;i>=1;--i)sum[i]=sum[i+1]+(c[i]!='-');
	for(int i=1;i<=n<<1;++i){
		for(int j=0;j<min(i,n+1);++j){
			if(c[i]!='+'){//当前选- 
				f[i][j]+=f[i-1][j];
				dp[i][j]+=dp[i-1][j]+f[i-1][j]*(GetF(i,j,0)*i);
			}
			if(c[i]!='-'){//当前选+ 
				f[i][j+1]+=f[i-1][j];
				dp[i][j+1]+=dp[i-1][j]+f[i-1][j]*(GetF(i,j,1)*i);
			}
		}
		for(int j=0;j<n-sum[i+1];++j)f[i][j]=dp[i][j]=0;
	}
	cout << dp[n<<1][n] << "\n";


	cerr<< "Time: "<<clock()/1000.0 << "s\n";
	cerr<< "Memory: " << (&Mst-&Med)/1000000.0 << "MB\n";
	return 0;
}
/*

*/
```

---

### 题解 7：题解：AT_arc164_d [ARC164D] 1D Coulomb

- 作者：TP2010（UID 1636468）
- 发布时间：2026-09-20 21:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1ufd5zy3

这里的 $n$ 指代原题面中的 $2n$。

首先有一个结论就是，每个点的 $F$ 都不会发生改变。所以每个点的方向始终不变。

然后显然方向序列会是一个括号串，那么距离和就是匹配的括号之间的长度。

然后如果我们知道了当前电荷左边的电荷总量，就可以计算出右边的电荷总量，然后再决定当前位置点荷的正负，即可得到方向。

可以把每个向右的电荷视为左括号，然后我们不断向右考虑的时候，相当于从这些点开始不断延伸一条线段。

记前 $i$ 个电荷，代数和为 $j$ 时，所有可能的情况中目前延伸出来的线段长度总和为 $f(i,j)$，方案数有 $g(i,j)$。

那么就有：

$$\small
g(i,j)=\begin{cases}

g(i-1,j-1) & s_i=+ \\

g(i-1,j+1) & s_i=- \\

g(i-1,j-1)+g(i-1,j+1) & s_i=?

\end{cases}

$$

$$
\footnotesize

f(i,j)=\begin{cases}

f(i-1,j-1)+|j-1|g(i-1,j-1)& s_i=+ \\

f(i-1,j+1)+|j+1|g(i-1,j+1) & s_i=- \\

f(i-1,j-1)+|j-1|g(i-1,j-1)\\ \quad
+f(i-1,j+1)+|j+1|g(i-1,j+1) & s_i=?
\end{cases}
$$

最终答案就是 $f(n,0)$。

可以发现就像隐式维护了一个栈，然后每个时刻栈里面的就是还在延伸的线段。

注意出现了负数下标，需要做平移。复杂度 $O(n^2)$。

::::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define x first
#define y second
#define pii pair<int,int>
const int N=6050,mod=998244353,inf=1e9;
namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void read(char *s){
        char ch=gc();
        while(ch<33||ch>126)ch=gc();
        while(ch>=33&&ch<=126) (*s++)=ch,ch=gc();
        *s=0;
    }
    inline void write(int n){
        if (n<0) n=-n,pc('-');
        int stk[55],tp=0;
        do{stk[++tp]=n%10,n/=10;}while (n);
        while (tp) pc(stk[tp--]+'0');
    } 
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
    inline void add(int &x,int y) {x+=y;(x>=mod)&&(x-=mod);}
};using namespace Fastio;

int n,f[N][N],g[N][N];
char s[N];

signed main(){
    n=read();read(s+1);
    f[0][n]=0,g[0][n]=1;
    for (int i=1;i<=n*2;i++){
        for (int j=-n;j<=n;j++){
            if (j-1+n>=0&&s[i]!='-') {
                add(g[i][j+n],g[i-1][j-1+n]);
                add(f[i][j+n],(f[i-1][j-1+n]+1ull*g[i-1][j-1+n]*abs(j-1))%mod);
            }
            if (s[i]!='+') {
                add(g[i][j+n],g[i-1][j+1+n]);
                add(f[i][j+n],(f[i-1][j+1+n]+1ull*g[i-1][j+1+n]*abs(j+1))%mod);
            }
        }
    }
    printf("%d\n",f[n*2][n]);
    return 0;
}
```
::::

---

### 题解 8：[AT_arc164_d] [ARC164D] 1D Coulomb 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2025-10-14 16:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hw4c90wg

好题！

容易发现正电荷会向负电荷多的地方移动，负电荷同理。于是正负电荷相抵消的过程可以看作一个括号匹配过程。若 $(x,y)$ 进行了匹配，则产生 $y-x$ 的贡献。

考虑计算每个还未匹配的电荷的贡献，设 $f_{i,j}$ 表示考虑到第 $i$ 为，$[1,i]$ 总电荷为 $j$ 的总贡献，$g_{i,j}$ 为方案数。

每次转移，每个还未匹配的电荷会产生 $1$ 的贡献，则 $f$ 的转移如下：

- $j>0$：$f_{i,j}+g_{i,j}(|j|+1)\to f_{i+1,j+1},f_{i,j}+g_{i,j}(|j|-1)\to f_{i+1,j-1}$。

- $j=0$：$f_{i,j}+g_{i,j}(|j|+1)\to f_{i+1,j+1},f_{i,j}+g_{i,j}(|j|+1)\to f_{i+1,j-1}$。

- $j<0$：$f_{i,j}+g_{i,j}(|j|-1)\to f_{i+1,j+1},f_{i,j}+g_{i,j}(|j|+1)\to f_{i+1,j-1}$。

其中 $f_{i,j}\to f_{i+1,j+1}$ 需要额外满足 $s_{i+1}\neq \texttt -$，$f_{i,j}\to f_{i+1,j-1}$ 同理。

$g$ 的转移较为简单 $g_{i,j}\to g_{i+1,j+1},g_{i,j}\to g_{i+1,j-1}$ 即可，需要额外满足的条件同上。

时间复杂度：$\mathcal{O}(n^2)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define pob pop_back
#define mp make_pair
using namespace std;
typedef long long ll;
typedef double db;
const ll maxn=6007,p=998244353;
ll n,f[maxn][maxn],g[maxn][maxn];
string s;
void ups(ll &a,ll b){a=(a+b>=p)?(a+b-p):(a+b);}
ll add(ll a,ll b){return (a+b>=p)?(a+b-p):(a+b);}
int main(void){
	freopen("data.in","r",stdin);
	freopen("data.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>s,s=" "+s;
	if(s[1]!='-') f[1][n+1]=g[1][n+1]=1;
	if(s[1]!='+') f[1][n-1]=g[1][n-1]=1;
	for(ll i=1,c;i<2*n;i++){
		for(ll j=0;j<=2*n;j++)if(g[i][j]){
			c=abs(n-j);
			if(j<2*n&&s[i+1]!='-'){
				if(j<n) c--; else c++;
				ups(f[i+1][j+1],add(f[i][j],g[i][j]*c%p));
				ups(g[i+1][j+1],g[i][j]);
			}
			c=abs(n-j);
			if(j&&s[i+1]!='+'){
				if(j<=n) c++; else c--;
				ups(f[i+1][j-1],add(f[i][j],g[i][j]*c%p));
				ups(g[i+1][j-1],g[i][j]);
			}
		}
	}
	cout<<f[2*n][n]%p<<"\n";
	return 0;
}
```
::::

---

### 题解 9：AT_arc164_d [ARC164D] 1D Coulomb 题解

- 作者：Jorisy（UID 400269）
- 发布时间：2025-09-19 08:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/au6nr63t

哦不，我真是弱智吧，这种题不会么。

下文所说的「和」都是指正电荷数减去负电荷数。

首先观察，一个电荷的移动方向是两侧的正负电荷之和的差决定的。而如果一个电荷一侧的一对正负电荷相撞后消失，则不会影响这一侧的和。也就是说，电荷自始至终的移动方向都不变。

然后可以直接大力 dp。设 $f_{i,j}$ 表示对于前 $i$ 个电荷，和为 $j$ 的方案数，那么显然有转移：
$$
f_{i,j}=\begin{cases}
f_{i-1,j-1}&(s_i=\texttt+)\\
f_{i-1,j+1}&(s_i=\texttt-)\\
f_{i-1,j-1}+f_{i-1,j+1}&(s_i=\texttt?)
\end{cases}
$$
然后设 $g_{i,j}$ 表示对于前 $i$ 个电荷，和为 $j$ 的所有方案的总移动距离。

考虑贡献。当前最后会有 $|j|$ 个电荷未消失，然后我们每向后考虑一位就会多移动一个单位，于是贡献即为 $f_{i,j}\cdot|j|$。故转移式子为：
$$
g_{i,j}=f_{i,j}\cdot|j|+\begin{cases}
g_{i-1,j-1}&(s_i=\texttt+)\\
g_{i-1,j+1}&(s_i=\texttt-)\\
g_{i-1,j-1}+g_{i-1,j+1}&(s_i=\texttt?)
\end{cases}
$$
最终答案即为 $g_{2n,0}$。时间复杂度 $O(n^2)$。

---

### 题解 10：题解：AT_arc164_d [ARC164D] 1D Coulomb

- 作者：Elairin176（UID 592238）
- 发布时间：2025-01-15 11:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ci3lqysx

[Link](https://www.luogu.com.cn/problem/AT_arc164_d)   
dp 小水题。  
注：洛谷翻译在某些细节上有问题，请到原网站查看题意。（因为比较复杂就不放了）   
## 符号定义
$\operatorname{sgn}(x)=\begin{cases}1&x>0\\0&x=0\\-1&x<0\end{cases}$   
## 解法
我们注意到，原子移动的方向恒不变。那么如果把原子移动的左右看成左右括号的话，所有原子的序列正好可以构成一个合法括号序列。而相撞的原子一定是序列中一对匹配的括号。    
根据以上结论，我们要求和的式子无非就变成了 $\sum\limits_{i=1}^{2n}-\operatorname{sgn}(F_i)\times i$，即括号互相匹配。   
于是我们设 $f_{i,j}$ 表示前 $i+j$ 个原子中，有 $i$ 个正原子、$j$ 个负原子的贡献。  
因为我们要对所有情况求和，我们还需要令 $g_{i,j}$ 表示方案数。   
接下来推导转移：   
当 $i+j$ 位置可以为正原子时：  
- $g_{i,j}\gets g_{i,j}+g_{i-1,j}$
- $f_{i,j}\gets f_{i,j}+f_{i-1,j}-\operatorname{sgn}(2i-2j-1)(i+j)g_{i-1,j}$

负原子时同理。   
时间复杂度 $O(n^2)$。   
CODE:   

```cpp
//luogu paste jo5j6ogx
cst int N=3e3;
cst ll p=998244353;
string s;
int n;
ll f[N+10][N+10],g[N+10][N+10];
int main(void){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>n>>s;s="="+s;
	g[0][0]=1;
	for(int i=0;i<=n;i++){
		for(int j=0;j<=n;j++){
			if(!(i|j)) continue;
			if(s[i+j]!='-'&&i){
				g[i][j]=madd(g[i][j],g[i-1][j],p);
				f[i][j]=madd(f[i][j],f[i-1][j],p);
				f[i][j]=madd(f[i][j],-sgn<int>((i<<1)-(j<<1)-1)*g[i-1][j]%p*(i+j)%p,p);
			}
			if(s[i+j]!='+'&&j){
				g[i][j]=madd(g[i][j],g[i][j-1],p);
				f[i][j]=madd(f[i][j],f[i][j-1],p);
				f[i][j]=madd(f[i][j],sgn<int>((i<<1)-(j<<1)+1)*g[i][j-1]%p*(i+j)%p,p);
			}
		}
	}
	write(f[n][n]);
	ret 0;
}
```
[Record(Atcoder)](https://atcoder.jp/contests/arc164/submissions/61697110)

---

### 题解 11：[ARC164D]1D Coulomb 题解

- 作者：zyc_lIIll（UID 326639）
- 发布时间：2023-10-25 22:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bb4o2iic

# [ARC164D]1D Coulomb 题解

### 题意

在长为 $2N$ 的数轴上放有 $2N$ 个小球，第 $i$ 个小球在坐标 $i$ 的位置。 $2N$ 个小球中有 $N$ 个小球带正电，有 $N$ 个小球带负点。记第 $i$ 个小球带 $a_i$ 单位电荷（$a_i\in\{1,-1\}$），小球之间受到力的作用，第 $i$ 个小球受到的力的大小 $F_i=(\sum_{j=1}^{i-1}a_j-\sum_{j=i+1}^{2N}a_j)\times a_i$。小球会进行运动，运动规则如下：

1. 当 $F_i>0$ 时第 $i$ 个小球以每单位时间 $1$ 单位长度的速度匀速向右运动。
2. 当 $F_i<0$ 时第 $i$ 个小球以每单位时间 $1$ 单位长度的速度匀速向左运动。
3. 当 $i$ 号球和 $j$ 号球在某一时刻出现在同一位置并且 $a_i\not=a_j$ 时 $i$ 号球和 $j$ 号球同时消失，记第 $i$ 个球在坐标 $x_i$ 处消失。

分析可知不会有三个小球同时出现在同一个位置，并且最终所有小球均会消失。

现在给出一个长为 $2N$ 的字符串，当第 $i$ 个字符为 $\texttt{+}$ 时表示 $a_i=1$，第 $i$ 个字符为 $\texttt{-}$ 时 $a_i=-1$，第 $i$ 个字符为 $\texttt{?}$ 时表示 $a_i$ 不确定。对于所有合法的可能的小球的电性情况求出 $\sum_{i=1}^{2N}\left |i-x_i\right |$ 的值的和，答案对 $998244353$ 取模。

$N\le 3000$。

### 题解

先考虑没有问号时如何统计答案：

由于两个小球 $i,j$ 当且仅当在 $a_i+a_j=0$ 时相撞才会消失，所以小球的消失对于其他小球受力的大小无影响，也就是说小球运动的方向在消失之前不变。

进一步分析可以发现，小球之间的相撞消失类似于括号匹配，例如：

```
++----+-+-++
```

这个序列可以分成两段恰好电荷和为 $0$ 的子段：

```
++--,--+-+-++
```

对于第一段我们将 $\texttt{+},\texttt{-}$ 分别视作 $\texttt{(},\texttt{)}$。对于第二段我们将 $\texttt{+},\texttt{-}$ 分别视作 $\texttt{)},\texttt{(}$。然后就可以匹配了，具体地：$1-4,2-3,5-12,6-7,8-9,10-11$ 分别进行匹配。 

形式化地来说：我们首先将整个序列划分成若干个不相交的极小的电荷和为 $0$ 的子段，然后对于每一个子段 $s_{l\cdots r}$，将 $s_l$ 这种字符视为 $\texttt{(}$，另一种字符（即 $s_r$ 这种字符）视为 $\texttt{)}$，然后进行括号匹配，匹配上的两个小球相撞消失。那么答案就是所有配对的小球的坐标差的和。

分析完了相撞的性质，考虑怎样统计答案更方便。直接统计不好做。所以套路的改变求和方式，我们考虑 $[i,i+1]$ 这个单位长度被多少对配对的小球经过，记为 $f_i$。换句话说 $f_i$ 就是前 $i$ 个球与后 $n-i$ 个球配对的对数，观察可以发现：
$$
f_i=\left|\sum_{i=1}^{i}a_i\right|
$$
那么答案就是 $\sum_{i=1}^{2N-1}\left|\sum_{j=1}^{i}a_i\right|$。

以上是对于没有 $\texttt{?}$ 的情况的答案的计算，下面说一下有 $\texttt{?}$ 了怎么做。

我们设 $g_{i,j}$ 表示 $\sum_{k=1}^{i}a_k=j$ 的方案数，那么答案就是：
$$
\sum_{i=1}^{2N-1}\sum_{j=-N}^{N}g_{i,j}\times \left|j\right|
$$
而 $g_{i,j}$ 可以组合数计算，具体地：

当前 $i$ 个字符中有 $x$ 个 $\texttt{+}$，$y$ 个 $\texttt{-}$，$z$ 个 $\texttt{?}$。整个字符串中有 $X$ 个 $\texttt{+}$，$Y$ 个 $\texttt{-}$，$Z$ 个 $\texttt{?}$，那么就有：
$$
g_{i,(x+k)-(y+z-k)}=\binom{z}{k}\binom{Z}{N-X-k}
$$
其中 $k$ 是枚举 $z$ 个 $\texttt{?}$ 中有 $k$ 个 $\texttt{?}$ 电荷量为正。

本题到这里就结束了，复杂度 $\mathcal{O}(n^2)$，[代码很短](https://www.luogu.com.cn/paste/yijcazrw)。

---

