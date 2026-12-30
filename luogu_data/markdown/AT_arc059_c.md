# AT_arc059_c [ARC059E] キャンディーとN人の子供

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc059_c

## 题目描述

AtCoder 幼儿园里有 $N$ 个小朋友，编号 $1\sim N$，Evi 先生要把 $C$ 颗糖果分给他们。

小朋友可以得到任意多颗糖果。如果第 $i$ 个小朋友得到了 $a$ 颗糖，那么他会得到 $x_i^a$ 的愉悦度，其中 $x_i$ 是第 $i$ 个小朋友的兴奋度。幼儿园活跃指数定义为 $N$         个小朋友愉悦度的乘积。

令 $f(x_1,x_2,\cdots,x_N)$ 表示所有分糖果的方案对应的幼儿园活跃指数的和。

现在给出 $A_i,B_i(1\le i\le N)$，求 $\sum_{x_1=A_1}^{B_1} \sum_{x_2=A_2}^{B_2} \cdots \sum_{x_N=A_N}^{B_N} f(x_1,x_2,...,x_N)$，对 $10 ^ 9 + 7$ 取模。

## 输入格式

$N,C$

$A_1,A_2,\cdots,A_N$

$B_1,B_2,\cdots,B_N$

## 输出格式

一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
2 3
1 1
1 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
1 2
1
3
```

### 样例输出 #2

```text
14
```

### 样例输入 #3

```text
2 3
1 1
2 2
```

### 样例输出 #3

```text
66
```

### 样例输入 #4

```text
4 8
3 1 4 1
3 1 4 1
```

### 样例输出 #4

```text
421749
```

### 样例输入 #5

```text
3 100
7 6 5
9 9 9
```

### 样例输出 #5

```text
139123417
```

## 提示

### 样例解释

第一组测试样例满足 $A_i =B_i$ 的部分分设置要求。

我们只需要考虑当两个孩子的兴奋度都为 $1$ 时的幼儿园活动水平之和（即 $f(1,1)$）。

- 若第 $1$ 个孩子分得 $0$ 颗糖，第 $2$ 个孩子分得 $3$ 颗糖，则活动水平为 $1^0 \times 1^3 = 1$。  
- 若第 $1$ 个孩子分得 $1$ 颗糖，第 $2$ 个孩子分得 $2$ 颗糖，则活动水平为 $1^1 \times 1^2 = 1$。  
- 若第 $1$ 个孩子分得 $2$ 颗糖，第 $2$ 个孩子分得 $1$ 颗糖，则活动水平为 $1^2 \times 1^1 = 1$。  
- 若第 $1$ 个孩子分得 $3$ 颗糖，第 $2$ 个孩子分得 $0$ 颗糖，则活动水平为 $1^3 \times 1^0 = 1$。

因此，$f(1,1) = 1 + 1 + 1 + 1 = 4$，并且所有 $f$ 的总和也是 $4$。

---

第二组测试样例，因为这里只有一个孩子，所以孩子 $1$ 的愉悦度本身就是幼儿园的活动水平。  

由于分配 $2$ 颗糖果的唯一方式是将两颗糖都给孩子 $1$，因此该情况下的活动水平就是 $f$ 的值。

- 当孩子 $1$ 的愉悦度为 $1$ 时，$f(1)=1^2=1$。  
- 当孩子 $1$ 的愉悦度为 $2$ 时，$f(2)=2^2=4$。  
- 当孩子 $1$ 的愉悦度为 $3$ 时，$f(3)=3^2=9$。

因此，答案为 $1+4+9=14$。

---

对于第三组测试样例，有 $f(1,1)=4$，$f(1,2)=15$，$f(2,1)=15$，$f(2,2)=32$，因此答案为 $4+15+15+32=66$。



### 数据范围

对于 $50\%$ 的数据：$1 \le N,C \le 400$，$1\le A_i=B_i \le 400$。

对于 $100\%$ 的数据：$1 \le N,C \le 400$，$1\le A_i\le B_i \le 400$。

翻译提供者：XHRlyb_2001

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc059_c [ARC059E] キャンディーとN人の子供

- 作者：zyn0309（UID 864310）
- 发布时间：2026-04-03 08:54
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/mfik4k4n

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_arc059_c)

这个是蓝题吗？

## 思路
定义 $dp_{i,j}$ 为选择了前 $i$ 个数，用了 $j$ 个糖果，转移如下：

$$
dp_{i,j}=\sum_{k=0}^j dp_{i-1,j-k}\times \left ( \sum_{p=a_i}^{b_i} p^k \right)
$$
其中 $k$ 是在枚举这次的糖果数，$p$ 是在枚举 $x_i$。

显然后面那个求和可以前缀和优化，时间复杂度 $O(n^3)$。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=410,mod=1e9+7;
inline int add(int a,int b){return ((a+=b)>=mod)?(a-mod):a;}
inline int norm(int a,int b){return ((a-=b)<0)?(a+mod):a;}
inline int qpow(int a,int b){
	int res=1;
	while(b){
	  if(b&1)res=1ull*res*a%mod;
	  a=1ull*a*a%mod;
	  b>>=1; 
	}
	return res;
}
int n,m,a[N],b[N],dp[2][N],sum[N][N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;++i)cin>>a[i];
	for(int i=1;i<=n;++i)cin>>b[i];
	for(int i=0;i<=m;++i)
	for(int j=1;j<=400;++j)
	  sum[i][j]=add(sum[i][j-1],qpow(j,i));
	int opt=0;
	dp[opt][0]=1;
	for(int i=1;i<=n;++i){
	  opt^=1;
	  memset(dp[opt],0,sizeof(dp[opt]));
	  for(int j=0;j<=m;++j)
	  for(int k=0;j+k<=m;++k)
		dp[opt][j+k]=add(dp[opt][j+k],1ull*norm(sum[k][b[i]],sum[k][a[i]-1])*dp[!opt][j]%mod);
	}
	cout<<dp[opt][m]<<"\n";
	return 0;
}
```

---

### 题解 2：题解：AT_arc059_c [ARC059E] キャンディーとN人の子供

- 作者：chu_yh（UID 1271341）
- 发布时间：2025-07-15 21:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/xdvmh8y6

~~学长最好了~~。这句忽略。写一篇自认为启发性较高的题解，细讲了一下式子的推导。

### 题意简述

给你所有的 $A_i,B_i(1\le i\le n)$ 和 $C$，要求 $\sum_{i=1}^na_i=C$，让你求出下面式子的解（应该都知道题干中的 $f(x_1,x_2,\cdots,x_n)$ 就是 $\prod_{i=1}^nx_i^{a_i}$ 吧）:

$$\sum_{x_1=A_1}^{B_1}\sum_{x_2=A_2}^{B_2}\cdots\sum_{x_n=A_n}^{B_n}\prod_{i=1}^nx_i^{a_i}$$

### 思考过程

发现它丑爆了，暴力枚举显然不对，肯定得把它转化一下。根据乘法分配律我们可以把式子拆成这样：
$$
\sum_{x_1=A_1}^{B_1}\sum_{x_2=A_2}^{B_2}\cdots\sum_{x_{n-1}=A_{n-1}}^{B_{n-1}}\prod_{i=1}^{n-1}x_i^{a_i}\sum_{x_n=A_n}^{B_n}x_n^{a_n}
$$
发现什么没有？没错，照这样拆下去，式子最终会变成这样：
$$
\prod_{i=1}^{n}\sum_{x_=A_i}^{B_i}x^{a_i}
$$
这样便好看多了。考虑用计数 DP 来计算该答案。

我们设 $f_{i,j}$ 表示**共给前 $i$ 个小朋友发了 $j$ 颗糖的答案**。然后推出下面式子（想这种状态有“考虑前 $i$ 个啥啥啥”的应该去考虑从 $i-1$ 的状态推到 $i$ 的状态）：
$$
f_{i,j}=\sum_{k=0}^{j}f_{i-1,j-k}\times\sum_{x=A_i}^{B_i}x^k
$$
还是解释一下上面的式子。枚举**给第 $i$ 个小朋友发的糖的数量** $k$，乘上 $\sum_{x=A_i}^{B_i}x^{a_i}$ 就能从 $f_{i-1,j-k}$ 推到 $f_{i,j}$。

其中 $\sum_{x=A_i}^{B_i}x^{a_i}$ 容易想到用**前缀和**的思想 $O(n^2)$ 预处理出来。预处理代码如下：

```cpp
#define For(I,L,R) for(int I=L;I<=R;I++)
For(i,1,400) g[i][0]=1ll;//初始化
For(i,1,400) For(j,1,400) g[i][j]=g[i][j-1]*i%mod;
//此时g[i][j] = i^j mod (1e9+7) 
For(i,1,400) For(j,0,400) (g[i][j]+=g[i-1][j])%=mod;
//此时g[i][j] = \sum_{k=1~i} k^j , 前缀和思想
```

容易看出，整个 DP 的复杂度为 $O(n^3)$，而 $n=400$ 可以通过。

### 核心代码

```cpp
f[0][0]=1;//一定要初始化!!!
For(i,1,n) For(j,0,m) For(k,0,j)
  (f[i][j]+=(f[i-1][j-k]*((g[r[i]][k]-g[l[i]-1][k]+mod)%mod)))%=mod;
printf("%lld",f[n][m]);
```

---

### 题解 3：题解：AT_arc059_c [ARC059E] キャンディーとN人の子供

- 作者：piantouqu（UID 591869）
- 发布时间：2026-04-03 10:08
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/d70j6xss

~~感觉不难~~。

$N,C,V\le400$，可以考虑比较暴力的东西。

设 $f_{i,j}$ 为枚举到第 $i$ 个人，一共给了 $j$ 颗糖，$w_{i,j}=\sum_{k=a_i}^{b_i}k^j$，那么有转移式 $f_{i,j}=\sum_{k=0}^j f_{i-1,k}\times w_{i,j-k}$。总的复杂度是 $O(N^3)$。

## code

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define dep(i,r,l) for(int i=(r);i>=(l);i--)
using namespace std;
const int N=400+15,mod=1e9+7;

int n,c,a[N],b[N];
int f[N][N];
int p[N][N];

void add(int&x,int y){x+=y;if(x>=mod) x-=mod;}

signed main(){
    std::ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n>>c;
    rep(i,1,400) p[i][0]=1;
    rep(i,1,400) rep(j,1,c) p[i][j]=1ll*p[i][j-1]*i%mod;
    rep(i,1,n) cin>>a[i];
    rep(i,1,n) cin>>b[i];
    f[0][0]=1;
    rep(i,1,n) rep(j,0,c){
        int w=0;
        rep(k,a[i],b[i]) add(w,p[k][j]);
        rep(k,j,c) add(f[i][k],1ll*f[i-1][k-j]*w%mod);//这里调换了一下顺序，使得 w[i][j] 只会求一次。
    }
    cout<<f[n][c];
    return 0;
}
```

---

### 题解 4：题解：AT_arc059_c [ARC059E] キャンディーとN人の子供

- 作者：fzitb7912（UID 1238611）
- 发布时间：2024-10-16 16:32
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/per7c77n

题解摘自 [CSP2024 前做题情况](https://www.luogu.com.cn/article/3yyu431w)。

## 分析

考虑 DP。

发现数据范围不大，定义状态函数 $f_{i,j}$ 表示前 $i$ 个小朋友，一共得到 $j$ 颗糖的愉悦度。那么有：$f_{i,j}=\sum\limits_{k=0}^{j}(f_{i-1,j-k}\times \sum\limits_{w=a_i}^{b_i}w^k)$。

观察式子，发现 $\sum\limits_{w=a_i}^{b_i}w^k$ 可以通过前缀和预处理出来。令 $s_{i,j}=\sum\limits_{k=0}^{i}k^j$。那么转移方程可以写成：$f_{i,j}=\sum\limits_{k=0}^{j}(f_{i-1,j-k}\times (s_{b_i,k}-s_{a_i-1,k}))$。时间复杂度 $O(n^3)$。

## 代码

```cpp
  	for(re int j=0;j<N;++j)
  	for(re int i=1;i<N;++i) s[i][j]=(s[i-1][j]+qmi(i,j,p))%p;
  	f[0][0]=1;
  	for(re int i=1;i<=n;++i)
  	for(re int j=0;j<=m;++j)
  	for(re int k=0;k<=j;++k) f[i][j]=(f[i][j]+f[i-1][j-k]*((s[b[i]][k]-s[a[i]-1][k])%p+p)%p)%p;
  	printf("%lld\n",f[n][m]);
```

---

### 题解 5：ARC059C

- 作者：AsunderSquall（UID 70132）
- 发布时间：2021-05-05 20:07
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/bo1rr45c

提供一个复杂度 $O(n^2 \log n)$ 但是并不会跑得更快（~~而且一定跑得更慢~~）的算法   
~~而且是嘴巴的没去写过~~  
~~其实只是来水题解的~~


首先我们来考虑 $O(n^3)$ 做法。  
假如 $\{x_i\}$ 已经确定了，怎么计算。  
设 $f_{i,j}$ 表示考虑前 $i$ 个 $a$，并且总和为 $j$ 的时候，前 $i$ 个的乘积。那么可以简单地列出转移方程。  
$$f_{i,j}=\sum_{k=0}^j f_{i-1,j-k}\cdot x_i^k$$  

然后我们把 $x_i^k$ 替换成 $\sum _{l=a_i}^{b_i} l^k$ 就是正确答案。  
因为考虑你每一位选的 $x$ 是互相独立的，然后每一位选的 $a$ 也是独立的，所以这样就是正确答案。  

代码：  
```cpp
int n,c;
int a[N],b[N];
int p[N][N],s[N][N],f[N][N],S[N][N];
signed main()
{
	rd(n);rd(c);
	for (int i=1;i<=n;i++) rd(a[i]);
	for (int i=1;i<=n;i++) rd(b[i]);
	for (int i=1;i<=400;i++) {int t=1;for (int j=0;j<=c;j++) {p[i][j]=t;t=t*i%mod;}}
	for (int k=0;k<=c;k++) for (int i=1;i<=400;i++) s[i][k]=(s[i-1][k]+p[i][k])%mod;
	for (int k=0;k<=c;k++) for (int i=1;i<=n;i++) S[i][k]=s[b[i]][k]-s[a[i]-1][k];
	f[0][0]=1;
	for (int i=1;i<=n;i++) for (int j=0;j<=c;j++) for (int k=0;k<=j;k++) f[i][j]=(f[i][j]+f[i-1][j-k]*S[i][k])%mod;
	cout<<(f[n][c]+mod)%mod<<endl;
}
```

我们发现 `for (int i=1;i<=n;i++) for (int j=0;j<=c;j++) for (int k=0;k<=j;k++) f[i][j]=(f[i][j]+f[i-1][j-k]*S[i][k])%mod;`  
这个是复杂度瓶颈，然后发现这是个卷积形式。  
那么我们用 MTT 或者三模 NTT 之类的就能降低复杂度。  
~~但是显然会跑得更慢~~

---

### 题解 6：题解 AT2021 【キャンディーとN人の子供 / Children and Candies】

- 作者：Sangber（UID 87839）
- 发布时间：2019-09-29 16:30
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/n9uk5i1y

### 前言
今天练习赛出了这道题，由于我太菜没有在考场上做出来。  
翻了题解后，感觉题解讲的并不是十分直观，所以自己写一篇。

----
### 题目大意
~~太长了，不讲了。~~  
数据范围：  
$1\leq N\leq 400$  
$1\leq C\leq 400$  
$1\leq A_i,B_i\leq 400$

----
### 解题思路
考虑 $\text{DP}$（至于为什么是 $\text{DP}$ 。。。靠经验吧）  
设 $f[i][j]$ 表示当前 $\text{DP}$ 到了第 $i$ 个人，已经发了 $j$ 个糖果的答案。  
那么转移方程为：  
$$f[i][j]=\sum_{k=0}^jf[i-1][j-k]\left( \sum_{x=A_i}^{B_i}x^k \right)$$
这样来理解：  
我们枚举一个 $k\ (0 \leq k \leq j)$，表示我们当前这个人也就是第 $i$ 个人分到了 $k$ 个糖果。  
我们需要在之前的 $i-1$ 个人的答案中都乘上当前这个人的贡献：$\sum\limits_{x=A_i}^{B_i}x^k$。  
这就是转移方程的意义。  
此外我们加一个前缀和优化就可以达到 $O(n^3)$ 的复杂度。

----
### 细节注意事项
+ 注意取模的问题，减法记得加一个模数再去模
+ 中间运算记得用 $\text{long long}$

----
### 参考代码
```cpp
/*--------------------------------
  Author: The Ace Bee
  Blog: www.cnblogs.com/zsbzsb
  This code is made by The Ace Bee
--------------------------------*/
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdlib>
#include <cstdio>
#include <cctype>
#include <cmath>
#include <ctime>
#define rg register
using namespace std;
template < typename T > inline void read(T& s) {
	s = 0; int f = 0; char c = getchar();
	while (!isdigit(c)) f |= (c == '-'), c = getchar();
	while (isdigit(c)) s = s * 10 + (c ^ 48), c = getchar();
	s = f ? -s : s;
}

typedef long long LL;
const int p = 1000000007;
const int _ = 410;

int n, c, a[_], b[_];
LL pw[_][_], f[_][_];

int main() {
	read(n), read(c);
	for (rg int i = 1; i <= n; ++i) read(a[i]);
	for (rg int i = 1; i <= n; ++i) read(b[i]);

	for (rg int i = 1; i < _; ++i) pw[i][0] = 1ll;
	for (rg int i = 1; i < _; ++i)
		for (rg int j = 1; j < _; ++j)
			pw[i][j] = 1ll * pw[i][j - 1] * i % p;
	
	for (rg int i = 1; i < _; ++i)
		for (rg int j = 0; j < _; ++j)
			pw[i][j] = (pw[i][j] + pw[i - 1][j]) % p;

	f[0][0] = 1;
	for (rg int i = 1; i <= n; ++i)
		for (rg int j = 0; j <= c; ++j)
			for (rg int k = 0; k <= j; ++k)
				f[i][j] = (f[i][j] + 1ll * f[i - 1][j - k] * (pw[b[i]][k] - pw[a[i] - 1][k] + p) % p) % p;

	printf("%lld\n", f[n][c]);
	
	return 0;
}
```
**完结撒花$qwq$**

---

### 题解 7：题解：AT_arc059_c [ARC059E] キャンディーとN人の子供

- 作者：nxd_oxm（UID 820888）
- 发布时间：2024-11-19 13:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/949ohgme

定义 $g(x_1,x_2,...,x_i,c)$ 为所有分 $c$ 颗糖果的方案对应的幼儿园活跃指数的和。答案即为
$$\sum_{x_1=A_1}^{B_1} \sum_{x_2=A_2}^{B_2} \cdots \sum_{x_N=A_N}^{B_N} g(x_1,x_2,...,x_N,C)$$

----

可以发现，我们能将
$$\sum_{x_1=A_1}^{B_1} \sum_{x_2=A_2}^{B_2} \cdots \sum_{x_i=A_i}^{B_i} g(x_1,x_2,...,x_i,c)$$
拆成
$$\bigg(\sum_{lst=0}^{c} \sum_{x_1=A_1}^{B_1} \sum_{x_2=A_2}^{B_2} \cdots \sum_{x_{i-1}=A_{i-1}}^{B_{i-1}} g(x_1,x_2,...,x_{i-1},lst) \bigg) \times \sum_{x_i=A_i}^{B_i} (x_i)^{c-lst}$$

于是，定义 $pr_{i,j,k}= \sum_{w=i}^{j} w^k$，$f_{i,j}$ 为前 $i$ 个小朋友分 $j$ 颗糖，转移同上，即：

$$\bigg(\sum_{lst=0}^{c}f_{i-1,lst} \bigg) \times pr_{A_i,B_i,lst-c}$$

$pr_{i,j,k}$ 预处理即可，复杂度 $\mathcal{O}(W^2N)$。[code](https://atcoder.jp/contests/arc059/submissions/58920101)。

---

### 题解 8：题解 AT2021 【キャンディーとN人の子供 / Children and Candies】

- 作者：henry_y（UID 36526）
- 发布时间：2018-09-15 14:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/nb2j9416

[可以选择在我的博客观看](https://www.cnblogs.com/henry-1202/p/atcoder_training.html)

## 总结：dp+前缀和优化

好像不是特别难的样子...不过一大堆sigma我一开始看着有点萌币

其实就是当你这个人拿了x个糖果之后呢，前面的方案也就要相应的乘上$\sum_{i=a[i]}^{b[i]} i^m$，所以这个转移是$O(n^4)$的

不过因为$ai,bi$都是固定的所以直接前缀和优化一下就行了

数据也就$400$，$O(n^3)$能过了

但是注意转移时的取模，我之前没搞好$wa$了好几个点...

```
#include <bits/stdc++.h>

using namespace std ; 

#define N 500
#define ll long long
const ll mod = 1e9+7 ; 

ll n , m ;
ll a[ N ] , b[ N ] ;
ll sum[ N ][ N ] , l[ N ][ N ] ;
ll f[ N ][ N ] ;
//f[ i ][ j ]前i个人一共分了j个糖果 
//l[ i ][ j ]储存i的j次方
//sum[ i ][ j ]对l维护前缀和 

int main() {
	scanf( "%lld%lld" , &n ,&m ) ;
	for( int i = 1 ; i <= n ; i ++ ) {
		scanf( "%lld" , &a[ i ] ) ;
	}
	for( int i = 1 ; i <= n ; i ++ ) {
		scanf( "%lld" , &b[ i ] ) ;
	}
	for( int i = 1 ; i < N ; i ++ ) {
		l[ i ][ 0 ] = 1 ;
		for( int j = 1 ; j < N ; j ++ ) {
			l[ i ][ j ] = l[ i ][ j - 1 ] * i  ;
			l[ i ][ j ] %= mod ;
		}
	}
	for( int i = 1 ; i < N ; i ++ ){
		for( int j = 0 ; j < N ; j ++ ) {
			sum[ i ][ j ] += sum[ i - 1 ][ j ] + l[ i ][ j ] ;
			sum[ i ][ j ] %= mod ;
		}
	} 
	f[ 0 ][ 0 ] = 1 ;
	for( int i = 1 ; i <= n ; i ++ ) {
		for( int j = 0 ; j <= m ; j ++ ) {
			for( int k = 0 ; k <= j ; k ++ ) {
				f[ i ][ j ] = ( f[ i ][ j ] % mod + ( 1ll * f[ i - 1 ][ j - k ] *( ( sum[ b[ i ] ][ k ] - sum[ a[ i ] - 1 ][ k ] ) % mod )  + mod ) % mod + mod ) % mod  ;
			}
		} 
	} 
	printf( "%lld\n" , f[ n ][ m ] ) ;
	return 0 ;
} 
```

---

### 题解 9：题解：AT_arc059_c [ARC059E] キャンディーとN人の子供

- 作者：Leaper_lyc（UID 623557）
- 发布时间：2024-07-01 13:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z9ouwegj

### 解题思路
关注到题目数据范围仅有 $400$，推测复杂度大概 $O(n^3)$，考虑 dp。

设 $f_{i,j}$ 表示前 $i$ 个人一共分到 $j$ 颗糖的答案。

枚举第 $i$ 个人有 $k$ 颗，则前 $i-1$ 人一共有 $j-k$ 颗。也就是说 $f_{i,j}$ 是由 $f_{i-1,j-k}$ 转移到的。 

得出状态转移方程：

$$
f_{i,j}=\sum\limits_{k=0}^j f_{i-1,j-k}(\sum\limits_{x={A_i}}^{B_i}x^k)
$$

两个 $\sum$ 均可以用前缀和优化掉。

时间复杂度：$O(n^3)$。

代码：

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
#define int long long
const int _ = 405;
const int mod = 1e9 + 7;
int n, c;
int a[_], b[_];
int f[_][_];
int p[_][_];
signed main() {
    cin >> n >> c;
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 1; i <= n; i++) cin >> b[i];
    for (int i = 1; i < _; i++) {
        p[i][0] = 1;
        for (int j = 1; j < _; j++)
            p[i][j] = p[i][j - 1] * i % mod;
    }
    for (int i = 1; i < _; i++)
        for (int j = 0; j < _; j++)
            p[i][j] = (p[i][j] + p[i - 1][j]) % mod;
    f[0][0] = 1;
	for (int i = 1; i <= n; i++)
		for (int j = 0; j <= c; j++)
			for (int k = 0; k <= j; k++)
				f[i][j] = (f[i][j] + 1ll * f[i - 1][j - k] * (p[b[i]][k] - p[a[i] - 1][k] + mod) % mod) % mod;
    cout << f[n][c];
}
```

---

### 题解 10：题解 AT2021 【キャンディーとN人の子供 / Children and Candies】

- 作者：Ancers（UID 201897）
- 发布时间：2019-09-29 16:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/anlkbezl

### 题目
[传送门](https://www.luogu.org/problem/AT2021)
### 题解
机房大佬好像有非常简单易懂的题解但是我不懂（雾  
然后乱想了一下有了一点思路
是个DP  
用f[k][n]表示把n个糖果分给k个孩子所得到的x[i]^a[i]的乘积的和（显然就是答案），  
f[k-1][n-m]表示把n-m个糖果分给k-1个孩子得到的结果，也就是说给了第k个孩子m个糖果。  
考虑转移，情况有两种：  
1.a[i]==b[i]的情况，f[k][n] += f[k-1][n-m] * (a[i]^m)。  
2.a[i]!=b[i]的情况，f[k][n] += f[k-1][n-m] * (a[i]^m + (a[i]+1)^m + ... + b[i]^m);  
关键点是在如何处理这一部分：(a[i]^m + (a[i]+1)^m + ... + b[i]^m);  
这里提供一种可行的 效率可观的 求法  
sum[i]表示a^i+(a+1)^i+(a+2)^i+……+b^i;
```cpp
void calc(int a,int b){
	memset(sum,0,sizeof(sum));
	for (int i(a);i<=b;++i){
		ll t=1;
		for (int j(0);j<=c;++j){
			sum[j]=sum[j]+t,sum[j]%=mod;//如果只是看看不懂的话建议手动模拟
			t=t*i%mod;//每一次操作t的幂数都+1
		}
	}
}
```
### 代码
```cpp
#include <cstdio>
#include <cstring>
#define ll long long
using namespace std;
inline int read(){
	int x=0,f=1;char c=getchar();
	while (c<'0'||c>'9') {if (c=='-') f=-1;c=getchar();}
	while (c>='0'&&c<='9') {x=(x<<1)+(x<<3)+(c^48);c=getchar();}
	return x*f;
}
const int mod(1e9+7),maxn(405);
int n,c;
ll sum[maxn],f[maxn][maxn];
int a[maxn],b[maxn];
void init(){
	n=read(),c=read();
	for (int i(1);i<=n;++i) a[i]=read();
	for (int i(1);i<=n;++i) b[i]=read();
	f[0][0]=1;
}

void calc(int a,int b){
	memset(sum,0,sizeof(sum));
	for (int i(a);i<=b;++i){
		ll t=1;
		for (int j(0);j<=c;++j){
			sum[j]=sum[j]+t,sum[j]%=mod;
			t=t*i%mod;
		}
	}
}

signed main(){
	init();
	for (int i(1);i<=n;++i){
		calc(a[i],b[i]);
		for (int j(0);j<=c;++j)
			for (int k(0);k<=j;++k)
				f[i][j]=(f[i][j]+f[i-1][j-k]*sum[k])%mod;
	}
	printf("%d\n",f[n][c]);					 
	return 0; 
}

```

---

