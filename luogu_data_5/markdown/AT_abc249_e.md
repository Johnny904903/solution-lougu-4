# AT_abc249_e [ABC249E] RLE

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc249_e

## 题目描述

对于仅由小写英文字母组成的字符串 $X$，我们通过以下过程得到一个新的字符串：

- 在 $X$ 中，每当相邻的字符不同，就将其分割开。
- 对于分割得到的每个字符串 $Y$，将其替换为由 $Y$ 所包含的字符和 $Y$ 的长度拼接而成的新字符串。
- 按照原本的顺序，将所有替换后的字符串拼接起来。

例如，对于 `aaabbcccc`，可以分割为 `aaa`、`bb`、`cccc`，分别替换为 `a3`、`b2`、`c4`，按顺序拼接得到 `a3b2c4`。又如，`aaaaaaaaaa` 会变成 `a10`。

现在，给定一个长度为 $N$ 的仅由小写英文字母组成的字符串 $S$，请你计算经过上述过程得到的新字符串 $T$ 的长度比 $S$ 短的所有字符串 $S$ 的个数，并对 $P$ 取模后输出。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $P$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 998244353
```

### 样例输出 #1

```text
26
```

### 样例输入 #2

```text
2 998244353
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
5 998244353
```

### 样例输出 #3

```text
2626
```

### 样例输入 #4

```text
3000 924844033
```

### 样例输出 #4

```text
607425699
```

## 提示

## 限制条件

- $1 \leq N \leq 3000$
- $10^8 \leq P \leq 10^9$
- $N,P$ 均为整数
- $P$ 是质数

## 样例解释 1

只有当第 $1,2,3$ 个字符都相同的字符串才满足条件。例如，`aaa` 会变成 `a3`，满足条件；但 `abc` 会变成 `a1b1c1`，不满足条件。

## 样例解释 2

注意，像 `aa` 变成 `a2` 这样长度相等的情况不满足条件。

## 样例解释 3

像 `aaabb` 或 `aaaaa` 这样的字符串满足条件。

## 样例解释 4

请输出满足条件的字符串个数对 $P$ 取模的结果。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_abc249_e

- 作者：Spouter_27（UID 310801）
- 发布时间：2023-05-04 20:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tvd9k1cz

设 $dp_{i,j}$ 表示考虑前 $i$ 个字符压缩后长度为 $j$ 的方案数，转移时，枚举最靠后的连续段的长度，并钦定之前的一个字符与当前字符不同。

可以得到显然的转移式子：

$$dp_{i,j}=\sum_{k<i}dp_{k,j-\log_{10}(i-k)-1}\times 25$$

初值是 $dp_{0,0}=1$。

但是第一个字符可以填的种类数并不是 $25$ 种，所以我们需要将最终答案乘上 $\frac{26}{25}$。

直接做是 $O(n^3)$ 的，考虑把 $\log_{10}(i-k)$ 相同的放在一起，就能使用前缀和优化了。

小细节：求前缀和时可以单独写一个函数来计算，就不用担心溢出的事情了。

时间复杂度 $O(n^2\log_{10}n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
//#define int long long
#define deb(x) cerr<<"Line: "<<__LINE__<<", val= "<<x<<"; \n"
typedef long long ll;
#define pii pair<ll,ll>
#define mp make_pair
#define fi first
#define se second
/* 
dp[i][j]表示前i个数长度为j的方案数
dp[i][j]=sum(k<i)dp[k][j-1-log10(i-k)]*25
*/
const ll N=3e3+10;
ll mod;
ll qpow(ll a,ll b){
	ll ans=1,base=a;
	while(b){
		if(b&1)	ans=ans*base%mod;
		base=base*base%mod;
		b>>=1;
	}
	return ans;
}
ll n,ans;
ll dp[N][N],sum[N][N],p[10];
ll get(ll l,ll r,ll k){//求前缀和时可以单独写一个函数来计算，就不用担心溢出的事情了。
	if(l>r||r<0||k<0)	return 0;
	if(l<=0)	return sum[r][k];
	return (sum[r][k]-sum[l-1][k]+mod)%mod;
}
signed main(){
	p[0]=1;
	for(int i=1;i<10;i++)	p[i]=p[i-1]*10;
	scanf("%lld %lld",&n,&mod);
	sum[0][0]=1;
	for(int i=1;i<=n;i++){
		for(int j=0;j<n;j++){
			for(int k=1;k<=4;k++){
				(dp[i][j]+=get(i-p[k]+1,i-p[k-1],j-k-1)*25)%=mod;
			}
			sum[i][j]=(sum[i-1][j]+dp[i][j])%mod;
			if(i==n)	(ans+=dp[i][j])%=mod;
		}
	}
	printf("%lld\n",ans*26%mod*qpow(25,mod-2)%mod);
	return 0;
}
/*
exSample:
---------
:elpmaSxe
     */
```

---

### 题解 2：[题解]AT_abc249_e [ABC249E] RLE

- 作者：WaterSun（UID 383395）
- 发布时间：2023-08-17 16:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b9j708ux

# 思路

定义 $dp_{i,j}$ 表示在前 $i$ 位原字符串，压缩为 $j$ 位的方案数。

不难得出状态转移方程：

$$
dp_{i,j} = \sum_{k = 1}^{i}(25 \times dp_{k,j - \lfloor \log_{10}k \rfloor - 1})
$$

这样搞是 $\Theta(n^3)$ 的，所以考虑优化。

不难发现 $\log_{10}k$ 是很小的，所以考虑来枚举 $k$，得到新的状态转移方程：

$$
dp_{i,j} = 25 \times (\sum_{k = 0}^{\lfloor \log_{10}k \rfloor}\sum_{p = i - 10^k + 1
}^{i - 10^{k - 1}}dp_{p,p - k - 1})
$$

然后最后的那个 $\sum$ 可以用前缀和优化一下，时间复杂度为 $\Theta(n^2\log_{10}n)$。

# code

```cpp
#include <bits/stdc++.h>
#define int long long
#define re register

using namespace std;

const int N = 3010;
int n,mod,ans;
int pt[] = {1,10,100,1000,10000};
int dp[N][N],s[N][N];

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

inline int sum(int l,int r,int k){
	if (l > r || r < 0 || k < 0) return 0;
	if (l <= 0) return s[r][k];
	return ((s[r][k] - s[l - 1][k]) % mod + mod) % mod;
}

signed main(){
	n = read();
	mod = read();
	dp[0][0] = s[0][0] = 1;
	for (re int i = 1;i <= n;i++){
		for (re int j = 0;j < n;j++){
			for (re int k = 1;k <= 4;k++) dp[i][j] = (dp[i][j] + sum(i - pt[k] + 1,i - pt[k - 1],j - k - 1) * 25) % mod;
			s[i][j] = (s[i - 1][j] + dp[i][j]) % mod;
		}
	}
	for (re int i = 0;i < n;i++) ans = (ans + dp[n][i]) % mod;
	printf("%lld",ans * get_inv(25,mod) % mod * 26 % mod);
	return 0;
}
```

---

### 题解 3：题解：AT_abc249_e [ABC249E] RLE

- 作者：zhoujiazheng1（UID 1107799）
- 发布时间：2026-05-27 21:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ucfb809f

训练训到的题，居然可以写 TJ。

前几发都失败了，过了一两个月发现[这题](https://www.luogu.com.cn/problem/AT_abc249_e)还能写，试一下。

#### 题意

给定一个 $n$，求所有长度为 $n$ 的小写字母字符串，使得一系列操作后字符串长度 $<n$。操作：不断将一段连续的字符串变为组成这个字符串的字母+连续字符串长度。

#### 思路

可以想一想搜索怎么写。

写一个 DP，设 $dp_{i,j}$ 表示考虑前 $i$ 个字符怎么选，选完之后操作字符串长度为 $j$ 的方案数。

显然，$dp_{i,j}=\sum_{k=1}^{i}\limits 25 \times dp_{i-k,j-\text f(k)}$，其中 $\text f(k)$ 表示的是将长度为 $k$ 的字符串操作过后的长度（字符串字符相同）。如果 $j=\text f(k)$，说明是初始状态，那别忘了是 $\times 26$，因为一开始可以随便选字符。

但是，这里发现转移是 $O(n)$ 的，该如何优化？

可以发现这道题中，$\text f(k)\le \lfloor\log_{10} n\rfloor + 2$，所以可以分情况讨论，每个 $\text f(k)$ 中的 $k$ 都是有一定范围的，所以可以利用前缀和来对每一类情况进行处理。这是一个小小的优化。

## 时空复杂度

时间复杂度：共有 $n^2$ 个状态，转移 $O(\log_{10} )$，总时间 $O(n^2\log_{10}n)$。  
空间复杂度：共有 $n^2$ 个状态，还要记录前缀和，总空间 $O(n^2)$。

## CODE

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 3e3 + 5;
const int d[] = {0, 0, 1, 10, 100, 1000, 10000}; // 转移道具，专门计算前缀和的范围

int n, MOD, ans;
int dp[N][N << 1], pre[N][N << 1]; // 记录DP和前缀和

int main(){
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> MOD;
  dp[0][0] = pre[0][0] = 1; // 初始化
  for(int i = 1; i <= n; i++){
    for(int j = 0; j <= 2 * n; j++){
      for(int k = 2; k <= 5 && d[k] <= i && k <= j; k++){ // 需要判断可行性
        if(d[k + 1] <= i){ // 如果 i 不会越界
          (dp[i][j] += (25ll * (pre[i - d[k]][j - k] - pre[i - d[k + 1]][j - k]) % MOD + MOD) % MOD) %= MOD;
        }else{             // 越界
          (dp[i][j] += (((j == k) + 25ll) * pre[i - d[k]][j - k] % MOD + MOD) % MOD) %= MOD;
          // 别忘了 j = k 的情况！！
        }
      }
      (pre[i][j] += pre[i - 1][j] + dp[i][j]) %= MOD;
    }
  }
  for(int i = 0; i < n; i++){
    (ans += dp[n][i]) %= MOD;
  }
  cout << ans;
  return 0;
}
```

呱呱呱。~~xxs 思路抽象请见谅。~~

---

### 题解 4：题解：AT_abc249_e [ABC249E] RLE

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2025-12-19 20:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6qamvuua

## 思路
设状态 $dp_{i,j}$ 为当前字符串前 $i$ 个字符进行压缩后变为 $j$ 个字符，则有：
$$dp_{i,j}=25\times\sum_{k=1}^i dp_{i-k,j-\log_{10}k-1}$$
时间复杂度为 $O(n^3)$，需要优化。  

容易发现，方程中可以尝试枚举 $\log_{10} k$，则方程变为：
$$dp_{i,j}=25\times\sum_{l=1}^{\log_{10} n} dp_{i-k,j-l-1}$$
其中有 $\log_{10} k=l$，于是发现可以用前缀和优化，便有：
$$dp_{i,j}=25\times\sum_{l=1}^{log_{10} n} s_{i-10^l+1,j}-s_{i-10^{l-1},j}$$
其中 $s_{i,j}=\sum_{k=1}^i dp_{k,j}$。  
最后注意，因为初始化是 $dp_{0,0}=1$，但实际上开始是有 $26$ 种选择的，所以答案为 $\frac{26}{25}\times \sum_{j=1}^{n-1} dp_{n,j}$，可以用费马小定理求。
## 代码
```cpp
const int N=5008;
int n,mod;
int lg[]={1,10,100,1000,10000};
int dp[N][N];
int s[N][N];
int add(int x,int y)
{
	return (x+y)%mod;
}
int sub(int x,int y)
{
	return (x-y+mod)%mod;
}
int f(int l,int r,int j)//表示求 s[r][j]-s[l][j]
{
	if(r<l||r<0||j<0) return 0;
	if(l<=0) return s[r][j];
	return sub(s[r][j],s[l-1][j]);
}
int mul(int x,int y)
{
	return (x*y)%mod;
}
int qpow(int x,int y)
{
	int res=1;
	while(y)
	{
		if(y&1) res=res*x%mod;
		x=x*x%mod;
		y>>=1;
	}
	return res;
}
int main()
{
	cin>>n>>mod;
	dp[0][0]=s[0][0]=1;
	for(int i=1;i<=n;i++)
	 	for(int j=0;j<n;j++) { 
			for(int l=1;l<=4;l++) 
				dp[i][j]=add(dp[i][j],
                    mul(f(i-lg[l]+1,i-lg[l-1],j-l-1),25));
			s[i][j]=add(s[i-1][j],dp[i][j]);
		}
	int ans=0;
	for(int i=1;i<n;i++) ans=add(ans,dp[n][i]);
	cout<<mul(mul(ans,26),qpow(25,mod-2));
	return 0;
}

```

---

### 题解 5：题解：AT_abc249_e [ABC249E] RLE

- 作者：ran_qwq（UID 743048）
- 发布时间：2024-10-01 16:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6alhlmgs

约定 $L(x)=\log_{10}x+1$。

首先考虑一个 $O(n^3|\Sigma|^2)$ 的 dp：$dp_{i,j,c}$ 表示原串前 $i$ 个字符对应新串前 $j$ 个字符，且当前段字符为 $c$。转移枚举当前段的起点 $k$ 和上一段字符 $d$，有状态转移方程

$$dp_{i,j,c}\rightarrow dp_{i,j,c}+dp_{k-1,j-L(i-k+1),d}\cdot[c\ne d]$$

还要考虑字符是什么太唐了，字符是什么不影响结果，只用保证相邻段字符不同就可以了。所以转移系数为 $25+[k=1]$，即

$$dp_{i,j}\rightarrow dp_{i,j}+dp_{k-1,j-L(i-k+1))}\cdot(25+[k=1])$$

注意到 $L(i-k+1)$ 很小，范围为 $1\sim4$，所以可以枚举第二维而不是第一维，求出对应的第一维范围，用前缀和优化 dp。

---

### 题解 6：[ABC249E] RLE 题解

- 作者：Tsawke（UID 362938）
- 发布时间：2022-11-30 17:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/faqqkwqr

# [[ABC249E] RLE](https://www.luogu.com.cn/problem/AT_abc249_e) Solution

[TOC]

## [更好的阅读体验戳此进入](http://blog.tsawke.com?t=ABC249E)

## 题面

给定一种字符串压缩算法：对于连续的相同字母，会压缩成 该字母 + 出现次数 的形式，例如 `aaabbcccc` 会被压缩成 `a3b2c4`，`aaaaaaaaaa` 会被压缩成 `a10`。

字符集为英文小写字母，给定 $ n, p $，求对于所有长度为 $ n $ 的字符串，有多少满足压缩后的字符串长度严格小于原字符串。对 $ p $ 取模。保证 $ p $ 为质数。

## Solution

DP 比价显然。考虑状态，设 $ dp(i, j) $ 表示考虑前 $ i $ 个字符，压缩后长度为 $ j $ 的方案数。

考虑转移，显然对于某个状态的 $ i $ 可以从前面所有长度小于它的 $ k $ 转移而来，并且钦定 $ [k, i] $ 是相同的，且与 $ k - 1 $ 不同。所以转移的时候还需要考虑那一段压缩后的长度，也就是 $ \log_{10} $。显然有：
$$
dp(i, j) = \sum_{k = 1}^{i}dp(k - 1, j - \log_{10}^{i - k + 1} - 1) \times 25
$$
这个东西显然是可以前缀和优化的，注意因为第二维的状态，所以要按照 $ \log_{10}^{i - k + 1} $ 做，最后的复杂度 $ O(n^3) \longrightarrow O(n^2 \log n) $，且 $ \log $ 是以 $ 10 $ 为底的，可以通过。

然后这里我们要注意 $ dp(1, x) $ 的时候这个东西是可以取到 $ 26 $ 个字符的，而不是 $ 25 $，所以这里有个小 trick，因为是模意义下的且模数为质数，所以可以直接求个逆元然后令 $ dp(0, 0) = \dfrac{26}{25} \bmod{p} $，这样转移的时候就可以直接按照柿子无脑写了，当然在具体实现的时候，还是推荐直接初始化 $ dp(i, \log_{10}^i) $，这样虽然会使代码略显冗长，但是也会更直观，好调。

这里还有两个易错点，一个是注意枚举状态的时候应为 $ j \le n $ 而非 $ j \lt i $，因为 $ j \ge i $ 的虽然在当前是不合法的，但是转移到后面之后会因被压缩而变得合法，所以也需要记录。

另一个易错点是中间我们会需要求一次 $ \log $，这个东西因为数据范围较小，建议直接枚举手写，不过如果非要像我一样用浮点运算，建议直接用库里的 `log10`，如果一定要用换底做的话记得用 `long double`，我最开始写的 `#define log10(x) (int(log((double)x) / log(10.0)) + 1)`，然后这个东西因为精度问题会出现 $ \operatorname{log10}(1000) = 3 $，找了好久才发现是这个的问题。

## Code

```cpp
#define _USE_MATH_DEFINES
#include <bits/stdc++.h>

#define PI M_PI
#define E M_E
#define npt nullptr
#define SON i->to
#define OPNEW void* operator new(size_t)
#define ROPNEW(arr) void* Edge::operator new(size_t){static Edge* P = arr; return P++;}

using namespace std;

mt19937 rnd(random_device{}());
int rndd(int l, int r){return rnd() % (r - l + 1) + l;}
bool rnddd(int x){return rndd(1, 100) <= x;}

typedef unsigned int uint;
typedef unsigned long long unll;
typedef long long ll;
typedef long double ld;

#define log10_(x) (int(logl((ld)x) / logl((ld)10.0)) + 1)

template < typename T = int >
inline T read(void);

int N, MOD;
ll ans(0);
ll dp[3100][3100];
ll sum[3100][3100];
int pow10[5] = {1, 10, 100, 1000, 10000};

int main(){
    N = read(), MOD = read();
    for(int i = 1; i <= N; ++i){
        dp[i][(int)log10(i) + 2] = 26;
        for(int j = 1; j <= N; ++j){
            for(int len = 0; len <= 3; ++len)
                if(i >= pow10[len] && j - 2 - len > 0)
                    (dp[i][j] += ((sum[i - pow10[len]][j - 2 - len] - sum[max(i - pow10[len + 1], 0)][j - 2 - len] + MOD) % MOD * 25ll % MOD)) %= MOD;
            sum[i][j] = (sum[i - 1][j] + dp[i][j]) % MOD;
        }
    }
    for(int i = 1; i < N; ++i)(ans += dp[N][i]) %= MOD;
    printf("%lld\n", ans);
    fprintf(stderr, "Time: %.6lf\n", (double)clock() / CLOCKS_PER_SEC);
    return 0;
}

template < typename T >
inline T read(void){
    T ret(0);
    int flag(1);
    char c = getchar();
    while(c != '-' && !isdigit(c))c = getchar();
    if(c == '-')flag = -1, c = getchar();
    while(isdigit(c)){
        ret *= 10;
        ret += int(c - '0');
        c = getchar();
    }
    ret *= flag;
    return ret;
}
```

## UPD

update-2022_11_30 初稿

---

### 题解 7：【题解】ABC249E

- 作者：wcyQwQ（UID 587248）
- 发布时间：2023-06-23 21:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4fvasf7q

设 $f_{i, j}$ 为前 $i$ 位压缩后长度为 $j$ 的方案数，枚举最后一段极长连续段 $[k, i]$ 可得转移方程
$$
f_{i, j} = \sum_{k = 1}^i 25 \cdot f_{k - 1, j - \lfloor{\log_{10}(i - k + 1)}\rfloor - 2}
$$
初始化为 $f_{i, \lfloor\log_{10} i\rfloor + 2} = 26$。这样直接写是 $O(n ^ 3)$ 的。但是我们发现 $\lfloor{\log_{10}(i - k + 1)}\rfloor$ 的值域很小，所以我们考虑枚举这个东西，这样转移方程就变为
$$
f_{i, j} = 25\sum_{k = 0}^{\lfloor\log_{10} i\rfloor}\sum_{l = i - 10^{k + 1} + 1}^{i - 10^k} f_{l, j - k - 2}
$$
第二个和式用前缀和维护即可，时间复杂度 $O(n^2\log_{10}{n})$。[Code](https://atcoder.jp/contests/abc249/submissions/42872858)

---

