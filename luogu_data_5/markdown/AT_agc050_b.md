# AT_agc050_b [AGC050B] Three Coins

- 难度：提高+/省选−（difficulty=5）
- 标签：区间 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc050_b

## 题目描述

有 $N$ 个格子排成一行，从左到右编号为 $1$ 到 $N$。

开始时，所有格子都是空的。你可以任意顺序、任意次数地进行以下两种操作：

- 选择连续的 $3$ 个没有放置硬币的格子，在每个格子上放置一个硬币。
- 选择连续的 $3$ 个都已经放置了硬币的格子，从每个格子上移除一个硬币。

操作结束后，如果从左起第 $i$ 个格子上有硬币，你可以获得 $a_i$ 分。你最终得分为所有有硬币的格子的得分之和。

请你求出可以获得的最大得分。

## 输入格式

输入从标准输入中读取，格式如下：

> $N$ $a_1$ $a_2$ $\ldots$ $a_N$

## 输出格式

输出一个整数，表示可以获得的最大得分。

## 样例

### 样例输入 #1

```text
4
1
2
3
4
```

### 样例输出 #1

```text
9
```

### 样例输入 #2

```text
6
3
-2
-1
0
-1
4
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
10
-84
-60
-41
-100
8
-8
-52
-62
-61
-76
```

### 样例输出 #3

```text
0
```

## 提示

### 限制条件

- $3 \leq N \leq 500$
- $-100 \leq a_i \leq 100$
- 输入中的所有值均为整数。

### 样例解释 1

用 `o` 表示放置了硬币的格子，用 `.` 表示没有放置硬币的格子。最优的一种操作顺序如下：`....` $\rightarrow$ `.ooo`。这样可以获得 $2 + 3 + 4 = 9$ 分。

### 样例解释 2

最优的一种操作顺序如下：`......` $\rightarrow$ `ooo...` $\rightarrow$ `oooooo` $\rightarrow$ `o...oo`。这样可以获得 $3 + (-1) + 4 = 6$ 分。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_agc050_b [AGC050B] Three Coins

- 作者：JohnYam（UID 552950）
- 发布时间：2025-10-10 18:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/1b2az6an

[传送门](https://www.luogu.com.cn/problem/AT_agc050_b)

注：如无特殊说明，本篇题解中所有的序列，均用红色标示已经放置硬币的位置。若本次操作为拿走硬币，用蓝色标示本次操作拿走的硬币的位置，用黑色标示从未放过硬币或放置过硬币且在本次操作之前的操作中被拿走的位置。

根据题意和数据范围，不难想到本题的做法是区间 DP。然而难点在于刻画放置和拿走硬币这两个操作。

举个例子，考虑序列 $[\textcolor{red}5,\textcolor{red}4,\textcolor{red}{-2},-3,-1,6]$，其中前三个位置放置了硬币。此时的分数和是 $7$，还能不能更大呢？

考虑先将后三个位置也放上硬币，然后再将第 $3\sim5$ 个位置的硬币拿走，序列状态变化为：$[\textcolor{red}{5},\textcolor{red}{4},\textcolor{red}{-2},\textcolor{red}{-3},\textcolor{red}{-1},\textcolor{red}{6}]\to [\textcolor{red}{5},\textcolor{red}{4},\textcolor{blue}{-2},\textcolor{blue}{-3},\textcolor{blue}{-1},\textcolor{red}{6}]\to[\textcolor{red}5,\textcolor{red}4,-2,-3,-1,\textcolor{red}6]$，两步操作后的分数和分别是 $9$ 和 $15$。

我们发现如上操作的实质是把第 $3$ 个位置的硬币移动到第 $6$ 个位置。类似地可以推断出，第 $i$ 个位置的硬币只能由第 $i±3k$ 个位置的硬币移动而来。

如果只进行这一步转化，还不足以分析出区间合并的方法。因此，我们再考虑一个序列 $[9,-5,-3,\textcolor{red}{-2},\textcolor{red}7,\textcolor{red}{-1},-6,-4,8]$，其中第 $4\sim 6$ 个位置放置了硬币。此时的分数之和是 $4$，还能不能更大呢？

考虑如下的序列状态变化：$
[9,-5,-3,\textcolor{red}{-2},\textcolor{red}7,\textcolor{red}{-1},-6,-4,8]\to[\textcolor{red}9,\textcolor{red}{-5},\textcolor{red}{-3},\textcolor{red}{-2},\textcolor{red}7,\textcolor{red}{-1},-6,-4,8]\to[\textcolor{red}9,\textcolor{blue}{-5},\textcolor{blue}{-3},\textcolor{blue}{-2},\textcolor{red}7,\textcolor{red}{-1},-6,-4,8]\to[\textcolor{red}9,-5,-3,-2,\textcolor{red}7,\textcolor{red}{-1},\textcolor{red}{-6},\textcolor{red}{-4},\textcolor{red}8]\to[\textcolor{red}9,-5,-3,-2,\textcolor{red}7,\textcolor{blue}{-1},\textcolor{blue}{-6},\textcolor{blue}{-4},\textcolor{red}8]\to[\textcolor{red}9,-5,-3,-2,\textcolor{red}7,-1,-6,-4,\textcolor{red}8]
$。每一步操作后的分数和分别是 $5,15,13,24$。

观察到我们可以通过放置和拿走硬币操作的组合，把连续放置的 $3$ 个硬币拆开，使左边的位置为 $i$ 的硬币移动到 $i-3$，中间的位置为 $j$ 的硬币不动，右边的位置为 $k$ 的硬币移动到 $k+3$。这样我们就推导出了区间合并的方法。

设 $f_{l,r}$ 表示区间 $[l,r]$ 能得到的最大分数和。对于一个长度为 $3$ 的倍数的区间 $[l,r]$，枚举断点 $i$，如果区间 $[l+1,i-1]$ 和 $[i+1,r-1]$ 的长度都是 $3$ 的倍数，也即位置为 $l$ 和 $r$ 的硬币都能够分别移动到 $i-1$ 和 $i+1$ 的位置，那么就有 $f_{l,r}=\max(f_{l,r},f_{l+1,i-1}+f_{i+1,r-1}+a_l+a_i+a_r)$。对于所有区间，都套路地进行 $f_{l,r}=\max(f_{l,r},f_{l,i}+f_{i+1,r})$ 的转移。

最终的答案就是 $f_{1,n}$，时间复杂度 $O(n^3)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 510;
int n, a[N], f[N][N];
int main () {
	cin >> n;
	for (int i = 1; i <= n; ++i)
		cin >> a[i];
	for (int len = 1; len <= n; ++len)
		for (int l = 1, r = l + len - 1; r <= n; ++l, ++r) {
			if (len % 3 == 0)
				for (int i = l + 1; i < r; ++i) {
					if ((i - l + 1) % 3 != 2 || (r - i + 1) % 3 != 2)
						continue;
					f[l][r] = max(f[l][r], f[l + 1][i - 1] + f[i + 1][r - 1] + a[l] + a[i] + a[r]);
				}
			for (int i = l; i < r; ++i)
				f[l][r] = max(f[l][r], f[l][i] + f[i + 1][r]);
		}
	cout << f[1][n];
	return 0;
}
```

---

### 题解 2：题解：AT_agc050_b [AGC050B] Three Coins

- 作者：#SUSPENDED#（UID 753640）
- 发布时间：2024-09-10 15:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6ug18kjw

考虑如下两种操作：

`ooo...` $\to$ `oooooo` $\to$ `oo...o`。

`ooo...` $\to$ `oooooo` $\to$ `o...oo`。

发现这两种操作的本质是将三元组中的部分元素向右移动了 $3$ 格。

容易想到我们还可以通过这种方法移动任何能被 $3$ 整除的数格。

 于是我们可以创造一个移动操作：将一个三元组的第一个元素向左移动 $3k$ 格或最后一个元素向右移动 $3k$ 格。

（也就是说，一个三元组可能被拆分成了类似 `o...o...o` 的形式。）

并且如果仅使用移动和放入操作，和仅使用放入和删除是等价的。

因为由于移动操作的本质是放入+删除操作，同理我们也可以通过放入+移动的操作来抵消删除操作。

考虑设计一个区间 dp，$f_{l,r}$ 为仅考虑区间 $[l,r]$ 的情况。

此时分为两种情况：

* $l$ 和 $r$ 可作为一个三元组的开头和结尾，即满足区间长度为 $3k$。此时考虑枚举三元组的中间元素 $mid$，对答案的贡献为 $a_l+a_r+a_{mid}+f_{l+1,mid-1}+f_{mid+1,r-1}$。

注意中间点需要满足的条件为 $[l+1,mid-1]$ 与 $[mid+1,r-1]$ 这两段区间的长度都为 $3$ 的倍数。

* $l$ 和 $r$ 不可作为一个三元组的开头和结尾，考虑枚举中间点 $mid\in [l+1,r]$ 直接转移，贡献为 $f_{l,mid-1}+f_{mid,r}$。

最终答案为 $f_{1,n}$。

```cpp
#include<bits/stdc++.h>
#define sd std::
//#define int long long
#define inf 0x3f3f3f3f
#define linf 1e18
#define il inline
#define db double
#define ldb long double
#define F(i,a,b) for(int i=(a);i<=(b);i++)
#define f(i,a,b) for(int i=(a);i>=(b);i--)
#define MIN(x,y) (x<y?x:y)
#define MAX(x,y) (x>y?x:y)
#define me(x,y) memset(x,y,sizeof x)
#define pii sd pair<int,int>
#define umap(x,y) sd unordered_map<x,y>
#define pque(x) sd priority_queue<x>
#define X first
#define Y second
#define kg putchar(' ')
#define Fr(a) for(auto it:a)
#define dbg(x) sd cout<<#x<<": "<<x<<sd endl
il int read(){int w=1,c=0;char ch=getchar();for(;ch>'9'||ch<'0';ch=getchar()) if(ch=='-') w=-1;for(;ch>='0'&&ch<='9';ch=getchar()) c=(c<<3)+(c<<1)+ch-48;return w*c;}
void printt(int x){if(x>9) printt(x/10);putchar(x%10+48);}
il void print(int x){if(x<0) putchar('-'),printt(-x);else printt(x);}
il void put(int x){print(x);putchar('\n');}
il void printk(int x){print(x);kg;}
const int N=510;
int n;
int a[N];
int f[N][N];
il void solve()
{
	n=read();
	F(i,1,n) a[i]=read();
	F(len,1,n)
	{
		F(l,1,n-len+1)
		{
			int r=l+len-1;
			if((r-l+1)%3==0)//区间长度为3倍数
			{
				F(mid,l+1,r-1)//枚举中间元素
				{
					if((mid-l+1)%3!=2||(r-mid+1)%3!=2) continue;
					f[l][r]=MAX(f[l][r],a[l]+a[r]+a[mid]+f[l+1][mid-1]+f[mid+1][r-1]);
				}
			}
			F(mid,l+1,r) f[l][r]=MAX(f[l][r],f[l][mid-1]+f[mid][r]);
		}
	}
	put(f[1][n]);
}
int main()
{
	int T=1;
//	T=read();
	while(T--) solve();
    return 0;
}
```

---

### 题解 3：题解：AT_agc050_b [AGC050B] Three Coins

- 作者：wangyibo201026（UID 363006）
- 发布时间：2025-09-17 18:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h2nwuz62

注意到 $n \le 500$，考虑一些 $O(n^3)$ 的做法。

这种东西不太好贪心，我们考虑 DP，感觉线性 DP 也不太好设，恰好复杂度合适，我们尝试一下区间 DP。

一个很简单的转移是，将一个区间枚举分界点拆成两个区间转移。

但我们还需要另外一个转移，发现一次我们放 $3$ 个位置，无论我们怎么操作，这 $3$ 个位置其实是不会消失只会左右移动（只要你不作死把它干掉），发现每次放 $3$ 个位置，左右两个位置可以往左或往右移动 $3$ 的倍数步。不放钦定 DP 时左右两端点为 $3$ 个位置中的两个，枚举中间那个点，限制是两两之间距离为 $3$ 的倍数，转移即可。

## Code

Code：

```cpp
#include <bits/stdc++.h>
 
using namespace std;

#define int long long
#define fir first
#define sec second
#define mkp make_pair 
#define pb push_back
#define lep( i, l, r ) for ( int i = ( l ); i <= ( r ); ++ i )
#define rep( i, r, l ) for ( int i = ( r ); i >= ( l ); -- i )
 
typedef long long ll;
typedef long double ld;
typedef unsigned long long ull;
typedef pair < int, int > pii;
 
namespace IO{
	const int SIZE=1<<21;
  static char ibuf[SIZE],obuf[SIZE],*iS,*iT,*oS=obuf,*oT=oS+SIZE-1;
  int qr;
  char qu[55],c;
  bool f;
	#define getchar() (IO::iS==IO::iT?(IO::iT=(IO::iS=IO::ibuf)+fread(IO::ibuf,1,IO::SIZE,stdin),(IO::iS==IO::iT?EOF:*IO::iS++)):*IO::iS++)
	#define putchar(x) *IO::oS++=x,IO::oS==IO::oT?flush():0
	#define flush() fwrite(IO::obuf,1,IO::oS-IO::obuf,stdout),IO::oS=IO::obuf
	#define puts(x) IO::Puts(x)
	template<typename T>
    inline void read(T&x){
    	for(f=1,c=getchar();c<48||c>57;c=getchar())f^=c=='-';
    	for(x=0;c<=57&&c>=48;c=getchar()) x=(x<<1)+(x<<3)+(c&15); 
    	x=f?x:-x;
    }
    template<typename T>
    inline void write(T x){
      if(!x) putchar(48); if(x<0) putchar('-'),x=-x;
      while(x) qu[++qr]=x%10^48,x/=10;
      while(qr) putchar(qu[qr--]);
    }
    inline void Puts(const char*s){
    	for(int i=0;s[i];i++)
			putchar(s[i]);
		putchar('\n');
	}
	struct Flusher_{~Flusher_(){flush();}}io_flusher_;
}
using IO::read;
using IO::write;

template < class type > inline void chkmin ( type &x, type y ) { x = ( x <= y ? x : y ); }
template < class type > inline void chkmax ( type &x, type y ) { x = ( x >= y ? x : y ); }

const int N = 505;

int n;
int a[N], f[N][N];

void Solve () {
  cin >> n;
  for ( int i = 1; i <= n; i ++ ) {
    cin >> a[i];
  }
  for ( int len = 3; len <= n; len ++ ) {
    for ( int i = 1; i <= n - len + 1; i ++ ) {
      int j = i + len - 1;
      for ( int k = i + 1; k < j; k ++ ) {
        if ( ( k - i - 1 ) % 3 == 0 && ( j - k - 1 ) % 3 == 0 ) {
          f[i][j] = max ( f[i][j], a[i] + a[k] + a[j] + f[i + 1][k - 1] + f[k + 1][j - 1] );
        }
      }
      for ( int k = i; k < j; k ++ ) {
        f[i][j] = max ( f[i][j], f[i][k] + f[k + 1][j] );
      }
    }
  }
  cout << f[1][n];
}

signed main () {
#ifdef judge
  freopen ( "Code.in", "r", stdin );
  freopen ( "Code.out", "w", stdout );
  freopen ( "Code.err", "w", stderr );
#endif
  Solve ();
  return 0;
}
```

---

### 题解 4：题解：AT_agc050_b [AGC050B] Three Coins

- 作者：Take_A_Single_6（UID 305895）
- 发布时间：2025-02-13 11:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l85k753a

小巧精致的区间 dp。  
首先观察数据范围 $3\le n \le 500$，发现很适合常规的区间 dp，可以直接敲出来：  
```cpp
for(int l=2;l<=n;l++)
{
    for(int i=1,j;i<=n-l+1;i++)
    {
        j=i+l-1;
        for(int k=i;k<j;k++)
            dp[i][j]=max(dp[i][j],dp[i][k]+dp[k][j]);
    }
}
```
那么然后呢？  
我们要考察本题贡献的方式，连续加入三个或者连续去掉三个，显然只是这样过于局限，我们需要更大的性质。  
手玩一下：  
- `.o....` $\to$ `.oooo.` $\to$ `....o.`  
- `....o.` $\to$ `.oooo.` $\to$ `.o....`  

我们发现，一个圈可以任意左移或者右移 $3$ 的倍数个格子，并且由于只能对三个格子操作，所以每次一定是三个三个加贡献，加贡献的块长也一定是 $3$ 的倍数。  
那么在块长为 $3$ 的倍数时，要额外算一下：
$$ dp_{i,j}=max(dp_{i,j},a_i+a_j+a_j+dp_{i+1,k-1}+dp_{k+1,j-1}) $$  
**注意 $k-i-1$ 与 $j-k-1$ 也必须为 $3$ 的倍数！**  
完整代码如下：
```cpp
#include<bits/stdc++.h>
#define int long long
#define db double
#define maxn 1000005
#define mod 1000000007
#define fir first
#define sec second
#define pr pair<int,int>
#define pb push_back
#define mk make_pair
#define inf 10000000000000000
using namespace std;
inline int read()
{
    int SS=0,WW=1;
    char ch=getchar();
    while(ch<'0'||ch>'9')
	{
        if(ch=='-')WW=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9')
	{
        SS=(SS<<1)+(SS<<3)+(ch^48);
        ch=getchar();
    }
    return SS*WW;
}
inline void write(int XX)
{
    if(XX<0)putchar('-'),XX=-XX;
    if(XX>9)write(XX/10);
    putchar(XX%10+'0');
}
int T,n,a[maxn],dp[505][505];
signed main()
{
	n=read();
	for(int i=1;i<=n;i++)a[i]=read();
	for(int l=3;l<=n;l++)
	{
		for(int i=1,j;i<=n-l+1;i++)
		{
			j=i+l-1;
			if(l%3==0)
				for(int k=i+1;k<j;k++)
					if((k-i-1)%3==0&&(j-k-1)%3==0)dp[i][j]=max(dp[i][j],a[i]+a[j]+a[k]+dp[i+1][k-1]+dp[k+1][j-1]);
			for(int k=i;k<j;k++)dp[i][j]=max(dp[i][j],dp[i][k]+dp[k+1][j]);
		}
	}
	write(dp[1][n]);
	return 0;
}
```

---

### 题解 5：AGC050B 题解

- 作者：joke3579（UID 631791）
- 发布时间：2022-11-17 07:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4a4oxnjh

## $\text{statement}$

有 $n$ 个盒子排成一列，从左到右分别编号为 $1\sim n$。

最开始，每个盒子都是空的。你可以以任何顺序进行如下两种操作任意次：
- 选择三个**连续**的空盒子，向其中分别放入一枚硬币。
- 选择三个**连续**的放有硬币的盒子，取出其中的硬币。

操作完后，假设第 $i$ 个盒子中装有硬币，你会获得 $a_i$ 分。最终分数是你从各个盒子处获得的分数的和。

请输出最终分数的最大值。

$3\le n\le 500, \ -100\le a_i \le 100$。

## $\text{solution}$

给定一系列位置 $x_i$，我们能否知道是否可以通过一系列操作使得只有这些位置的盒子内装有硬币？答案是肯定的。

首先我们发现，我们只需要关注 $x_i\bmod 3$ 的值。这是因为我们可以通过进行如下的操作使得 $x_i$ 左右平移三个位置：

`...o`  $\to$  `oooo`  $\to$  `o...`

然后有了转化后的题意：   
给定一个初始为空的串和目标串。你可以以任何顺序进行如下两种操作任意次：
- 在串的任意位置加入 `012`、`120`、`201` 中的一种。
- 在串的任意位置移除形如 `012`、`120`、`201` 的子串。

询问是否能够构造出目标串。

可以证明一定不需要移除操作。   
如果移除操作和上一次加入操作的操作范围有交集，则这两次操作互相抵消。反之我们一定可以通过不断交换移除操作和上一次加入操作的顺序，从而最终转化到前一种情况。容易证明不存在其他情况。

因此我们只需要着眼于加入子串能构造出的所有串。我们可以递归地定义可以构造出的串：
- 空串是可以构造出的。
- 设串长度为 $n$。如果存在三个位置 $x_i < x_j < x_k$，满足 $x_j\equiv x_i + 1\pmod 3$、$x_k\equiv x_j + 1\pmod 3$，且子串 $[1,i)$、$(i,j)$、$(j,k),(k,n]$ 都是可以构造出的串，则该串是可以构造出的。

这给出了一种区间 dp 的方法。总时间复杂度 $O(n^3)$。

$\text{code : }$

```cpp
#include <bits/stdc++.h>
using namespace std;
#define rep(i,s,t) for (register int i = (s), i##_ = (t) + 1; i < i##_; ++ i)
const int N = 500 + 10;
int n, a[N], sum[N], f[N][N];

signed main() {
	ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
	cin >> n; rep(i,1,n) cin >> a[i], sum[i] = sum[i - 1] + a[i], f[i][i] = 0;
	rep(i,1,n) rep(j,i+1,n) f[i][j] = -0x3f3f3f3f;
	rep(len,2,n) {
		if (len % 3) {
			for (int l = 1, r = l + len - 1; r <= n; ++ l, ++ r) {
				rep(k,l,r - 1) f[l][r] = max(f[l][r], f[l][k] + f[k + 1][r]);
			}
		} else {
			for (int l = 1, r = l + len - 1; r <= n; ++ l, ++ r) {
				rep(k,l,r - 1) f[l][r] = max(f[l][r], f[l][k] + f[k + 1][r]);
				f[l][r] = max(f[l][r], sum[r] - sum[l - 1]);
				for (int k = l + 1; k <= r - 1; k += 3) 
					f[l][r] = max(f[l][r], f[l + 1][k - 1] + f[k + 1][r - 1] + a[l] + a[k] + a[r]);
			}
		}
	} cout << f[1][n] << '\n';
}
```

---

