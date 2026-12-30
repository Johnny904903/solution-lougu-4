# AT_abc282_g [ABC282G] Similar Permutation

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc282_g

## 题目描述

将 $ (1,2,\ldots,N) $ 的排列，以下简称为排列。

对于两个排列 $ A=(A_1,A_2,\ldots,A_N),B=(B_1,B_2,\ldots,B_N) $，定义它们的**相似度**为满足以下条件的 $ 1 $ 到 $ N-1 $ 之间的整数 $ i $ 的个数：

- $ (A_{i+1}-A_i)(B_{i+1}-B_i) > 0 $

请你求出所有相似度为 $ K $ 的排列对 $ (A,B) $ 的个数，并对素数 $ P $ 取模后输出。

## 输入格式

输入为标准输入，格式如下：

> $ N $ $ K $ $ P $

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 1 282282277
```

### 样例输出 #1

```text
16
```

### 样例输入 #2

```text
50 25 998244353
```

### 样例输出 #2

```text
131276976
```

## 提示

### 限制条件

- $ 2 \leq N \leq 100 $
- $ 0 \leq K \leq N-1 $
- $ 10^8 \leq P \leq 10^9 $
- $ P $ 是素数
- 输入均为整数

### 样例解释 1

例如，满足条件的一个排列对如下：
- $ A=(1,2,3) $
- $ B=(1,3,2) $
在这个例子中，$ (A_2 - A_1)(B_2 - B_1) > 0,\ (A_3 - A_2)(B_3 - B_2) < 0 $，因此 $ A $ 和 $ B $ 的相似度为 $ 1 $。

### 样例解释 2

请对个数取 $ P $ 的余数后输出。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_abc282_g 题解

- 作者：ktq_cpp（UID 454955）
- 发布时间：2023-01-05 12:54
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/xpiwi483

这道题相当于 [AT_dp_T](https://www.luogu.com.cn/problem/AT_dp_t) 的强化版，如果没做过的话可以先去看一看那道题。

首先我们不难可以列出方程 $dp[i][j][a][b]$ 表示在排列 $A$ 中第 $i$ 个数的排排名从小到大为 $a$ 以及在排列 $B$ 中第 $i$ 个数的排名从小到大为 $b$ 此时相似度为 $j$ 的方案数。

不难能想出转移方程：

$dp[i][j][a][b]=\sum^{i-1}_{x=a}\sum^{b-1}_{y=1} dp[i-1][j][x][y]+\sum^{a-1}_{x=1}\sum^{i-1}_{y=b} dp[i-1][j][x][y]$

$dp[i][j][a][b]=\sum^{a-1}_{x=1}\sum^{b-1}_{y=1}dp[i-1][j-1][x][y]+\sum^{i-1}_{x=a}\sum^{i-1}_{y=a}dp[i-1][j-1][x][y]$

二维前缀和优化即可

```cpp
#include<bits/stdc++.h>
#define int long long
#define repe(i,l,r) for(int (i)=l;(i)<=r;(i)++)
#define rep(i,n) for(int (i)=1;(i)<=n;(i)++)
#define FOR(i,r,l) for(int (i)=r;(i)>=l;(i)--)
#define INF 0x3f3f3f
#define pii pair<int,int>
#define mpr make_pair
#define pb push_back
#define ALL(v) (v).begin(),(v).end()
#define rsort(v) sort(ALL(v),greater<int>())
#define lb(v,x) (int)(lower_bound(ALL(v),x)-v.begin())
#define ub(v,x) (int)(upper_bound(ALL(v),x)-v.begin())
#define uni(v) v.resize(unique(ALL(v))-v.begin())
using namespace std;
int read(){int sum=0,f=1;char c;c=getchar();while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}while(c>='0'&&c<='9'){sum=(sum<<1)+(sum<<3)+(c-'0');c=getchar();}return sum*f;}
void out(int x){if(x<0){x=-x;putchar('-');}if(x>=10)out(x/10);putchar(x%10+'0');}
template <typename T>void die(T s){cout<<s<<endl;exit(0);}
int fast(int a,int b,int P){int res=1;if(P<=0){while(b){if(b&1)res=res*a;a=a*a;b>>=1;}}else{while(b){if(b&1)res=res*a%P;a=a*a%P;b>>=1;}}return res;}
template <typename T>void chkmax(T& a,T b){if(a<b)a=b;return;}
template <typename T>void chkmin(T& a,T b){if(a>b)a=b;return;}
const int N=105;
int dp[N][N][N][N],n,m,P;
int sum[N][N],ans;
signed main(){
	n=read(),m=read(),P=read();
	dp[1][0][1][1]=1;
	for(int i=2;i<=n;i++){
		for(int j=0;j<i-1;j++){
			memset(sum,0,sizeof(sum));
			for(int a=1;a<i;a++){
				for(int b=1;b<i;b++){
					sum[a][b]=(sum[a][b-1]+sum[a-1][b]-sum[a-1][b-1]+dp[i-1][j][a][b])%P;
					sum[a][b]=(sum[a][b]+P)%P;
				}
			}
			for(int a=1;a<=i;a++){
				for(int b=1;b<=i;b++){
					dp[i][j][a][b]=(dp[i][j][a][b]+sum[i-1][b-1]-sum[a-1][b-1]+sum[a-1][i-1]-sum[a-1][b-1])%P;
					dp[i][j][a][b]=(dp[i][j][a][b]+P)%P;
				}
			}
			for(int a=1;a<=i;a++){
				for(int b=1;b<=i;b++){
					dp[i][j+1][a][b]=(dp[i][j+1][a][b]+sum[a-1][b-1]+sum[i-1][i-1]-sum[a-1][i-1]-sum[i-1][b-1]+sum[a-1][b-1])%P;
					dp[i][j+1][a][b]=(dp[i][j+1][a][b]+P)%P;
				}
			}
		}
	}
	rep(i,n){
		rep(j,n){
			ans=(ans+dp[n][m][i][j])%P;
		}
	}
	out(ans);
	return 0;
}

```

---

### 题解 2：题解：AT_abc282_g [ABC282G] Similar Permutation

- 作者：szm2023（UID 1095891）
- 发布时间：2025-08-20 17:11
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/1wlmxd9l

# AT\_abc282\_g \[ABC282G] Similar Permutation 题解

一维版：[at\_dp\_t](https://www.luogu.com.cn/problem/AT_dp_t)

~~做完这道题可以秒了~~

## 题解

求方案数，显然 dp。

考虑设 $dp_{i,l,j,k}$ 表示填第 $i$ 个位置，在 $A$ 排列里填的数为目前第 $j$ 大，在 $B$ 排列里填的数为目前第 $k$ 大，目前相似度为 $l$。

考虑转移。

- 贡献相似度&#x20;

  $A,B$ 排列的第 $i$ 位都小于 $i-1$ 位：

  $\sum_{a=1}^{j-1}\sum_{b=1}^{k-1} dp_{i-1,l-1,a,b}$

  $A,B$ 排列的第 $i$ 位都大于 $i-1$ 位：

  $\sum_{a=j}^{i-1}\sum_{b=k}^{i-1} dp_{i-1,l-1,a,b}$

  **注意**：这里第二种情况的 $a,b$ 要从 $j,k$ 开始。就像跑步时你超过了第二名，你就是第二名。

- 同理，不贡献相似度的方案也很好转移&#x20;

  $A$ 排列 $i$ 位大于 $i-1$ 位，$B$ 排列 $i$ 位小于 $i-1$ 位：

  $\sum_{a=j}^{i-1}\sum_{b=1}^{k-1} dp_{i-1,l,a,b}$

  $A$ 排列 $i$ 位小于 $i-1$ 位，$B$ 排列 $i$ 位大于 $i-1$ 位：

  $\sum_{a=1}^{j-1}\sum_{b=k}^{i-1} dp_{i-1,l,a,b}$

累和即可，时间复杂度 $O(n^{6})$。

考虑优化。由于可能转移的位置肯定都是一个连续的块，且是它们之和，可以**二维前缀和**优化。复杂度 $O(n^{4})$。

## 代码

```cpp
//先加再模可真是好习惯呢喵 
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int maxn=105;
ll dp[maxn][maxn][maxn][maxn];
ll sum[maxn][maxn][maxn][maxn]; 
ll ans;
int n,k,mod;
int val(int i,int l,int lx,int ly,int rx,int ry){
return (sum[i][l][rx][ry]-sum[i][l][rx][ly-1]-sum[i][l][lx-1][ry]+sum[i][l][lx-1][ly-1]+mod)%mod;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k>>mod;
	dp[1][0][1][1]=1;
	sum[1][0][1][1]=1;
	for(int i=2;i<=n;i++){
		for(int l=0;l<=k;l++){
			//四种转移 
			for(int j=1;j<=i;j++){
				for(int k=1;k<=i;k++){
					if(l!=0) dp[i][l][j][k]=(dp[i][l][j][k]+val(i-1,l-1,1,1,j-1,k-1)+mod)%mod;
					if(l!=0) dp[i][l][j][k]=(dp[i][l][j][k]+val(i-1,l-1,j,k,i-1,i-1)+mod)%mod;
					dp[i][l][j][k]=(dp[i][l][j][k]+val(i-1,l,j,1,i-1,k-1)+mod)%mod;
					dp[i][l][j][k]=(dp[i][l][j][k]+val(i-1,l,1,k,j-1,i-1)+mod)%mod;
				}
			}
			//维护前缀和 
			for(int j=1;j<=i;j++){
				for(int k=1;k<=i;k++){
					sum[i][l][j][k]=(sum[i][l][j-1][k]+sum[i][l][j][k-1]-sum[i][l][j-1][k-1]+dp[i][l][j][k]+mod)%mod;
				}
			}
		}
	}
	//统计答案 
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			ans=(ans+dp[n][k][i][j]+mod)%mod;
		}
	}
	cout<<ans;
	return 0;
}

```

---

### 题解 3：题解：AT_abc282_g [ABC282G] Similar Permutation

- 作者：belot（UID 1062683）
- 发布时间：2025-02-04 17:07
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zwa5ylyp

# [Similar Permutation](https://www.luogu.com.cn/problem/AT_abc282_g)

观察题面，这是一道有关排列计数的问题。而对于排列问题，可以按照位置或值的具体值或相对值来 dp。而此题需要知道相邻位置两项的大小关系，则可以对每一个位置依次考虑其值在序列中的排名，即其相对的值。假设当前 dp 到位置 $i$，观察整个排列中的位置 $[1, i]$ 的部分离散化后的结果，就是一个 $[1, i]$ 的排列，而离散化后的值也就是其原先从小到大的排名。此时从排列 $[1, i-1]$（相对位置，即离散化后的）转移过来。通过加入位置 $i$ 的数，把 $[1, i-1]$ 的排列扩充到 $[1, i]$。按照大小顺序，把位置 $i$ 的数插在排列 $[1, i-1]$ 的 $i$ 个空隙中的任意一个。此时，如果事先记录下了位置 $i-1$ 的数在排列 $[1, i-1]$ 的相对位置，就容易知道两者的大小关系。而题中问了两个排列，则可以记录两者的相对位置。设 $dp_{i, j, k, l}$ 表示做到位置 $i$，$a_i$ 在 $[1, i]$ 的相对位置为 $j$，$b_i$ 在 $[1, i]$ 的相对位置为 $k$，相似度为 $l$ 的方案数。则有转移 $dp_{i, j, k, l}=\sum_{1\leq j'<j, 1\leq k'<k} dp_{i-1, j', k', l-1}+\sum_{1\leq j'<j, k\leq k'\leq i} dp_{i-1, j', k
', l}+\sum_{j\leq j'\leq i, 1\leq k'<k} dp_{i-1, j', k', l}+\sum_{j\leq j'\leq i, k\leq k'\leq i} dp_{i-1, j', k', l-1}$。这个式子再使用前缀和优化即可。时间复杂度 $O(n^3k)$。

```cpp
#define L(i, j, k) for (int i=(j); i<=(k); ++i)
const int N=110;
int n, kn, mod, dp[N][N][N][N];
signed main() {
	rd(n, kn, mod);
	dp[1][1][1][0]=1;
	L(i, 2, n) {
		L(j, 1, i) L(k, 1, i) L(l, 0, i-1) {
			if (l) dp[i][j][k][l]=((ll)dp[i][j][k][l]+dp[i-1][j-1][k-1][l-1]+dp[i-1][i-1][i-1][l-1]-dp[i-1][j-1][i-1][l-1]-dp[i-1][i-1][k-1][l-1]+dp[i-1][j-1][k-1][l-1])%mod;
			dp[i][j][k][l]=((ll)dp[i][j][k][l]+dp[i-1][j-1][i-1][l]-dp[i-1][j-1][k-1][l]+dp[i-1][i-1][k-1][l]-dp[i-1][j-1][k-1][l])%mod;
		}
		L(j, 1, i) L(k, 1, i) L(l, 0, i-1) dp[i][j][k][l]=(dp[i][j][k][l]+dp[i][j][k-1][l])%mod;
		L(j, 1, i) L(k, 1, i) L(l, 0, i-1) dp[i][j][k][l]=(dp[i][j][k][l]+dp[i][j-1][k][l])%mod;
	}
	printf("%d\n", (dp[n][n][n][kn]+mod)%mod);
	return 0;
}
```

---

### 题解 4：题解：AT_abc282_g [ABC282G] Similar Permutation

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-11-17 23:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/tnmtigoz

算是一种插入 DP 吧。

***

先考虑一维版本 [AT_dp_t](https://www.luogu.com.cn/problem/AT_dp_t)。我们设 $f_{i,j}$ 表示填完前 $i$ 个数，末尾的数是填的数中第几小的。转移时枚举第 $i+1$ 位置放的数是前 $i+1$ 第几小就行。关于正确性，我们将转移路径提取出来，每条可还原出一个不重的排列。

本题是二维版本，将前缀和优化改成二维前缀和优化就行了。

```cpp
/*

		2025.11.17

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
const int MAXN=105;
int n,k,ans,f[MAXN][MAXN][MAXN][MAXN],mod,s[MAXN][MAXN][MAXN][MAXN];
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n>>k>>mod;
	f[1][0][1][1]=1;
	for(int i=2;i<=n;i++){
		for(int _=0;_<=i;_++){
			for(int j=1;j<i;j++){
				for(int k=1;k<i;k++)s[i-1][_][j][k]=(s[i-1][_][j][k-1]+f[i-1][_][j][k])%mod;
				for(int k=1;k<i;k++)s[i-1][_][j][k]=(s[i-1][_][j][k]+s[i-1][_][j-1][k])%mod;
			}
			for(int j=1;j<=i;j++){
				for(int k=1;k<=i;k++){
					//< <
					f[i][_+1][j][k]=(f[i][_+1][j][k]+s[i-1][_][i-1][i-1]-s[i-1][_][i-1][k-1]-s[i-1][_][j-1][i-1]+s[i-1][_][j-1][k-1])%mod;
					//< >
					f[i][_][j][k]=(f[i][_][j][k]+s[i-1][_][i-1][k-1]-s[i-1][_][j-1][k-1])%mod;
					//> <
					f[i][_][j][k]=(f[i][_][j][k]+s[i-1][_][j-1][i-1]-s[i-1][_][j-1][k-1])%mod;
					//> >
					f[i][_+1][j][k]=(f[i][_+1][j][k]+s[i-1][_][j-1][k-1])%mod;
				}
			}
		}
	}
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)ans=(ans+f[n][k][i][j])%mod;
	cout<<(ans+mod)%mod;
	return 0;
}

```

---

### 题解 5：题解：AT_abc282_g [ABC282G] Similar Permutation

- 作者：_xxxxx_（UID 664034）
- 发布时间：2025-09-24 14:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/45vrdnec

读完题之后可以知道这是一道排列计数的题，因此可以想一想这类题的套路。

再仔细想想可以发现只有相邻的两个数才会有贡献，并且只与**相对大小**有关。

如果你做过 AT_dp_t 的话你应该可以秒了，没做过也没有关系。接着我们可以自然的想到 dp 状态。

$dp_{i,x,y,j}$ 表示第 $i$ 位，$A$ 这一位放的是已经放入的数中相对大小为 $x$ 的数，$B$ 这一位放的是已经放入的数中相对大小为 $y$ 的数，造成了 $j$ 的相似度。因为只关心相对大小，因此这样设定状态不会算重并且第 $1 \sim i$ 位为 $1 \sim i$ 的一个排列。

分讨四种情况 dp 转移方程也就不难写出。

但是注意到直接转移是 $O(n^4k)$ 的，可以使用前缀和优化去掉一个 $n$。

```cpp
#include <bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb emplace_back
const int N = 1e2 + 10, M = N * 67, inf = 0x3f3f3f3f3f3f3f3f;
using namespace std;
typedef pair<int, int> pii;
inline int read()
{
    int s = 0, w = 1;
    char ch = getchar();
    while(ch < '0' || ch > '9'){if(ch == '-'){w = -1;} ch = getchar();}
    while(ch >= '0' && ch <= '9'){s = (s << 3) + (s << 1) + (ch ^ 48), ch = getchar();}
    return s * w;
}
int n, k, mod;
int dp[N][N][N][N];
int sum[N][N][N];
signed main()
{
	n = read(), k = read(), mod = read();
    dp[1][1][1][0] = 1, sum[1][1][0] = 1;
    for(int i = 2; i <= n; i++)
    {
        for(int j = 0; j <= k; j++)
        {
            for(int x = 1; x <= i; x++)
            {
                for(int y = 1; y <= i; y++)
                {
                    // << >< <> >>
                    dp[i][x][y][j] = sum[x - 1][y - 1][j - 1];
                    (dp[i][x][y][j] += (sum[i - 1][y - 1][j] - sum[x - 1][y - 1][j] + mod) % mod) %= mod;
                    (dp[i][x][y][j] += (sum[x - 1][i - 1][j] - sum[x - 1][y - 1][j] + mod) % mod) %= mod;
                    (dp[i][x][y][j] += (sum[i - 1][i - 1][j - 1] - sum[i - 1][y - 1][j - 1] - sum[x - 1][i - 1][j - 1] + sum[x - 1][y - 1][j - 1] + mod + mod) % mod) %= mod;
                }
            }
        }
        for(int j = 0; j <= k; j++) for(int x = 1; x <= i; x++) for(int y = 1; y <= i; y++)
        {
            sum[x][y][j] = (dp[i][x][y][j] + sum[x - 1][y][j] + sum[x][y - 1][j] - sum[x - 1][y - 1][j] + mod) % mod;
        }
    }
    printf("%lld\n", sum[n][n][k]);
    return 0;
}
/*
dp[i][x][y][k] : 第 i 位，a 这一位放的是相对大小为 x 的数，b 同 a，造成了 k 的相似度
*/
```

---

### 题解 6：题解：AT_abc282_g [ABC282G] Similar Permutation

- 作者：ask_silently（UID 690160）
- 发布时间：2024-08-19 14:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nuxyh9hg

## [题目传送门](https://www.luogu.com.cn/problem/AT_abc282_g)

# 状态分析

呃，先根据 ~~题目难度与题目标签~~ 数据范围判断出这是一道 DP，于是开始思考状态。

- 题目让我们自己构造排列，所以当前枚举的位置 $i$ 肯定不能少。

- 题目给出条件 $(A_{i+1}-A_i)(B_{i+1}-B_i)>0$，所以我们要知道两个排列相邻两数的大小关系，于是我们要知道两个排列当前位置填了什么数，所以再增加两维 $a,b$。

- 题目中还有一个条件是相似度必须为 $K$，所以第四维就是相似度 $k$。

至此，我们得到了 $dp$ 数组的状态，$dp_{i,k,a,b}$ 为当前已经构造了前 $i$ 个数的排列，相似度为 $k$，其中 $A$ 排列与 $B$ 排列的第 $i$ 位分别为 $a,b$。

# 转移分析

根据 $(A_{i+1}-A_i)(B_{i+1}-B_i)>0$ 可知，如果要使当前位置 $i$ 能造成贡献的话，则 $A,B$ 两个排列中后一个位置都大于前一个位置，或都小于前一个位置。为了确保我们得到的是排列，我们将 $A$ 排列前 $i-1$ 位大于等于 $a$ 的数都加上 $1$，对 $B$ 数组也执行此操作。于是可以得到：

$$dp_{i,k,a_1,b_1}=\sum\limits_{a_2=1}^{a_1-1} \sum\limits_{b_2=1}^{b_2-1} dp_{i-1,k-1,a_2,b_2}+\sum\limits_{a_2=a_1}^{i-1} \sum\limits_{b_2=b_1}^{i-1} dp_{i-1,k-1,a_2,b_2}$$

而如果要使当前位置 $i$ 不能造成贡献的话，则 $A,B$ 两个排列的前后关系不同，所以我们可以得到：

$$dp_{i,k,a_1,b_1}=\sum\limits_{a_2=1}^{a_1-1} \sum\limits_{b_2=b_1}^{i-1} dp_{i-1,k-1,a_2,b_2}+\sum\limits_{a_2=a_1}^{i-1} \sum\limits_{b_2=1}^{b_1-1} dp_{i-1,k-1,a_2,b_2}$$

所以我们就可以得到一个 $O(n^6)$ 的做法，此做法不难优化，只需要 ~~再次观看题目标签~~ 使用二维前缀和优化即可。

# ACcode
一定要注意取模啊，大前缀和减去小前缀和有可能是负数，所以要再次加上 $mod$，我就因为这个调了好久【手动无奈】


```cpp
#include <bits/stdc++.h>
using namespace std;

const int N=102;

int n,k,mod;
int sum[N][N][N][N],dp[N][N][N][N];

inline int read(){
	int t=0,f=1;
	register char c=getchar();
	while(c<'0'||c>'9') f=(c=='-')?(-1):(f);
	while(c>='0'&&c<='9') t=(t<<3)+(t<<1)+(c^48),c=getchar();
	return t*f;
}

signed main(){
	n=read(),k=read(),mod=read();
	dp[1][0][1][1]=sum[1][0][1][1]=1;
	for(int i=2;i<=n;i++){
		for(int j=0;j<=k;j++){
			for(int a=1;a<=i;a++){
				for(int b=1;b<=i;b++){
					dp[i][j][a][b]=((dp[i][j][a][b]+sum[i-1][j-1][a-1][b-1])%mod+mod)%mod;
					dp[i][j][a][b]=((dp[i][j][a][b]+sum[i-1][j][a-1][i-1]-sum[i-1][j][a-1][b-1])%mod+mod)%mod;
					dp[i][j][a][b]=((dp[i][j][a][b]+sum[i-1][j][i-1][b-1]-sum[i-1][j][a-1][b-1])%mod+mod)%mod;
					dp[i][j][a][b]=(((dp[i][j][a][b]+sum[i-1][j-1][i-1][i-1]-sum[i-1][j-1][a-1][i-1]-sum[i-1][j-1][i-1][b-1])%mod+sum[i-1][j-1][a-1][b-1])%mod+mod)%mod;
					sum[i][j][a][b]=(((sum[i][j][a-1][b]+sum[i][j][a][b-1]-sum[i][j][a-1][b-1])%mod+mod)%mod+dp[i][j][a][b])%mod;
				}
			}
		}
	}
	cout<<sum[n][k][n][n];
	return 0;
}

```

---

### 题解 7：[ABC282G] Similar Permutation

- 作者：JWRuixi（UID 317495）
- 发布时间：2023-07-14 14:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jdr13rxp

~~/bx /bx /bx ?~~

### 题意

给定 $n,k,p$，求有多少排列对 $(A,B)$ 满足：恰有 $k$ 个 $i$，使得 $(A_{i+1}-A_i)(B_{i+1}-B_i)>0$；答案对 $p$ 取模。

### 分析

考虑我们要满足的是大小关系的限制，钦定一个点在全局的大小是复杂的，但是只关心它与当前存在的点的关系是 trivial 的，所以我们考虑插入式 dp。

设 $f_{i,j,x,y}$ 表示考虑到第 $i$ 个点，$A_i$ 在 $A_{1 \dots i}$ 中的排名为 $x$，$B_i$ 在 $B_{1 \dots i}$ 中的排名为 $y$，有 $j$ 个满足上述条件的点。转移就枚举下一个点是满足条件，还是不满足条件，那么就可以枚举它要插在哪儿，有：

$$f_{i,j,x,y}=\sum\limits_{(dx<x,dy<y)\lor (dx\ge x,dy\ge y)}f_{i-1,j-1,dx,dy}$$

$$f_{i,j,x,y}=\sum\limits_{(dx<x,dy\ge y)\lor (dx\ge x,dy<y)}f_{i-1,j,dx,dy}$$

显然的优化是二维前缀和、滚动数组，考虑到这样 dp 常数很小，且时限较宽，所以复杂度 $\mathcal O(n^4)$ 可过。

### Code

提交记录：<https://atcoder.jp/contests/abc282/submissions/43535866>。

---

