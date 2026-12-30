# AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc419_e

## 题目描述

给定一个长度为 $N$ 的整数序列 $A = (A_1, A_2, \ldots, A_N)$。

你的目标是反复执行如下操作，使得对于 $A$ 的每一个长度为 $L$ 的连续子数组，其元素和都是 $M$ 的倍数。

- 选择一个整数 $i$，其中 $1 \leq i \leq N$，并将 $A_i$ 的值增加 $1$。

请你求出在达成目标前，最少需要执行多少次操作。

## 输入格式

输入从标准输入读取，格式如下：

> $N$ $M$ $L$
>
> $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 5 3
4 2 1 3
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
7 10 4
7 0 9 1 6 4 2
```

### 样例输出 #2

```text
10
```

## 提示

### 样例解释 1

通过选择 $i = 2$ 执行一次操作，选择 $i = 3$ 执行两次操作，选择 $i = 4$ 执行一次操作，总共进行了四次操作后，可以得到 $A = (4, 3, 3, 4)$，此时每个长度为 $3$ 的连续子数组的元素和都是 $5$ 的倍数。

### 数据范围

- $1 \leq N, M \leq 500$
- $1 \leq L \leq N$
- $0 \leq A_i < M$
- 所有输入值均为整数。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：AT_abc419_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-08-17 15:20
- 点赞：24
- 原文链接：https://www.luogu.com.cn/article/avzlv298

这个 E 还挺好玩的喵。

题目就是说，给定一个长度为 $n$ 的序列 $a$，你可以执行若干次操作，指定 $a$ 中某一个数值并将其 $+1$。现在要求 $a$ 中所有长度为 $L$ 的连续段的和均为 $m$ 的倍数。问最少需要执行多少次操作。

首先考虑转化问题。

第一步，$a_1 + a_2 + \dots + a_L$ 的和肯定是需要通过不断增加其数值使它变成 $m$ 的倍数的。

但是保证了第一个长度为 $L$ 的连续段还不够，后面所有的都需要保证。

思考一下，第一个连续段 $a_1 + a_2 + \dots + a_L$ 和第二个连续段 $a_2 + a_3 + \dots + a_{L+1}$ 的差别，仅仅是减去了 $a_1$ 又加上了 $a_{L+1}$。而由于第一个连续段的和是 $m$ 的倍数，为了让第二个连续段的和也成为 $m$ 的倍数，只需要保证 $a_1$ 和 $a_{L+1}$ 的差为 $m$ 的倍数即可。推广一下，要求 $a$ 中所有 $a_x$ 和 $a_{x+L}$ 的差都为 $m$ 的倍数。即，要求它们对 $m$ 同余。

按照上面这种分裂的方法，可以把整个数组分成 $L$ 个集合，其中第 $i$ 个集合的所有数的**下标**对 $L$ 取模为 $i$（特别的，令第 $L$ 个集合的所有数的下标对 $L$ 取模为 $0$）。每个集合的所有数同余。因此，只要固定了每个集合的余数分别是多少，那么整个的代价就都可以计算出来了。

由于 $n,m,L$ 的范围都只有 $500$，特别小，不妨预处理一下，计算出当每个集合分别为每种余数的情况下，代价分别是多少。这里记 $s_{i,j}$ 表示第 $i$ 个集合所有数对 $m$ 的余数都是 $j$ 的情况下要求花费的最小代价。这里的时间复杂度看似为 $O(n^3)$，实际为 $O(n^2)$，因为所有集合的大小之和也只有 $n$。总之，这里的时间复杂度是可以轻松承受的。

那么这样就只需要考虑前 $L$ 个数的和必须为 $m$ 的倍数（即，对 $m$ 取余为 $0$）了。

这里考虑用 DP 解决。定义 $dp_{i,j}$ 表示当前考虑了前 $i$ 个数，并且此时这前 $i$ 个数变化后的和对 $m$ 取余为 $j$。最终要求的答案就是 $dp_{L,0}$。

接下来思考如何转移。这里采取**扩散型**。首先枚举 $i$ 以及 $j$（这里的 $j$ 表示前 $i-1$ 个数变化后对 $m$ 取余的值），还有当前位置经过变化后对 $m$ 的余数 $w$。转移方程 $dp_{i,(j+w)\bmod m} = \min( dp_{i,(j+w)\bmod m} , dp_{i-1,j} + s_{i,w} )$。为什么要加上 $s_{i,w}$？因为固定了 $a_i$ 变化后对 $m$ 取余的值，就已经固定了第 $i$ 个集合的所有变化方案，因此可以直接利用之前预处理的东西来转移。

DP 的时间复杂度为 $O(n^3)$。

到了这里整个题目就已经结束了，最后给大家贴上赛时代码：

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define pii pair<int,int>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 505;
int n,m,L,a[N],s[N][N],dp[N][N];
int min(int x,int y){return (x<y?x:y);}
int max(int x,int y){return (x>y?x:y);}
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int main(){
    n=read(),m=read(),L=read();
    for(int i=1;i<=n;i++)a[i]=read();
    for(int st=1;st<=L;st++)for(int f=0;f<m;f++)
        for(int i=st;i<=n;i+=L)s[st][f]+=(f-a[i]+m)%m;
    memset(dp,0x3f,sizeof(dp));dp[0][0]=0;
    for(int i=1;i<=L;i++)for(int j=0;j<m;j++)for(int w=0;w<m;w++)
        dp[i][(j+w)%m]=min(dp[i][(j+w)%m],dp[i-1][j]+s[i][w]);
    cout<<dp[L][0]<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，还麻烦你点一个小小的赞，真是太感谢了喵！

---

### 题解 2：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：沃若（UID 55572）
- 发布时间：2025-08-25 14:33
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ads67n3t

## ABC 419 E - Subarray Sum Divisibility

### 题目大意

给定一个长度为 $N$ 的整数数组。每次操作可以任选其中一个数，将其加一。

求最小操作次数，使得每个长度为 $L$ 的子段和都能被 $M$ 整除。

### 题目标签

- 动态规划

### 题解

如果有

$$\left( \sum_{i=k}^{k+L-1} a_i \right) \equiv \left( \sum_{j=k+1}^{k+L} a_j \right) \pmod M$$

我们发现，去掉其中求和的公共部分，可以得到 $a_k \equiv a_{k+L} \pmod M$。

这一结论说明，我们可以将所有的位置，按下标对 $L$ 取模的结果分为 $L$ 类，每类位置的数对 $M$ 取模的值必须相同。

如果我们再保证前 $L$ 个数的和能被 $M$ 整除，就能让每个长度为 $L$ 的子段和都能被 $M$ 整除。

于是我们可以先预处理出将所有下标对 $L$ 取模结果为 $i$ 的数，对 $M$ 取模的值变成 $j$ 的最小操作次数 $V_{i, j}$。这部分需要 $O(N \cdot M)$ 的复杂度。

接着我们设 $dp_{i, j}$ 表示在刚才的前提下，使前 $i$ 个数的和对 $M$ 取模为 $j$ 的最小操作次数。可以写出转移方程：

$$dp_{i + 1, \left( (j + k) \mod M \right)} = \min_{j=0}^{M-1} \min_{k=0}^{M-1} dp_{i,j} + V_{i+1,k}$$

使用刷表法计算即可。

时间复杂度：$O(N \cdot M + L \cdot M^2)$。

额外空间复杂度：$O(L \cdot M)$。

### 参考代码

```cpp
#include <bits/stdc++.h>

using namespace std;

int n, m, l;
int a[505];
int val[505][505];
int dp[505][505];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m >> l;
	for (int i = 1; i <= n; i++)
		cin >> a[i], a[i] %= m;
	for (int i = 1; i <= l; i++)
		for (int j = 0; j < m; j++)
			for (int k = i; k <= n; k += l)
				val[i][j] += (j + m - a[k]) % m;
	memset(dp, 0x3f, sizeof(dp));
	dp[0][0] = 0;
	for (int i = 0; i < l; i++)
		for (int j = 0; j < m; j++)
			for (int k = 0; k < m; k++)
				dp[i + 1][(j + k) % m] = min(dp[i + 1][(j + k) % m], dp[i][j] + val[i + 1][k]);
	cout << dp[l][0] << '\n';
	return 0;
}
```

整场比赛题解：[AtCoder Beginner Contest 419 题解 (A~F)](https://www.luogu.com.cn/article/o5k3zkxu)。

---

### 题解 3：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-08-26 21:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qahq04yt

蚌埠住了，什么时候搬的题，才看到。

---

首先下标模 $L$ 意义下同余的点值必须在模 $M$ 意义下相等是显然的，你移动这个窗口模拟一遍就可以发现。

同时每个数字通过操作使得模 $M$ 后得到某一个值的代价显然也是易于预处理的。

于是就可以得到要将模 $L$ 相同的某些位置全部变成某个数字的代价。

这样问题就变成了，要用最小的代价往数列中填数，每个位置填某个数字都有已知的代价，问最后填出来的数列和是 $M$ 倍数的情况下，应付出的最小代价是多少。

这个是个很显然的 dp 吧，用一个背包状物即可。

时间复杂度 $O(LM^2)$，做完了。

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int read(){
    int sum=0,fish=1;
    char c=getchar();
    while((c<'0'||c>'9')&&c!='-')c=getchar();
    if(c=='-')fish=-1,c=getchar();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=getchar();
    return sum*fish;
}
void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
int a[505];
int f[505][505];
int dp[505][505];
void solve(){
    int n,m,l;
    cin>>n>>m>>l;
    for(int i=1;i<=n;i++)cin>>a[i],a[i]%=m;
    for(int i=1;i<=n;i++){
        for(int j=0;j<m;j++)
        f[i%l][j]+=(j+m-a[i])%m;
    }
    memset(dp,0x3f,sizeof dp);
    dp[0][0]=0;
    for(int i=1;i<=l;i++)
    for(int j=0;j<m;j++)
    for(int k=0;k<m;k++)
    dp[i][(j+k)%m]=min(dp[i][(j+k)%m],dp[i-1][k]+f[i%l][j]);
    cout<<dp[l][0];
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 你注意到快读并没有什么用，。
```

建议评绿吧？

---

### 题解 4：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：Wxb2010（UID 1415227）
- 发布时间：2025-08-26 11:48
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3zrvwmyr

## 前言

[题目传送门](https://atcoder.jp/contests/abc419/tasks/abc419_e)，[官方题解](https://atcoder.jp/contests/abc419/editorial/13669)，[更低复杂度的官方题解](https://atcoder.jp/contests/abc419/editorial/13677)。

这篇题解中，会先讲解 $O(LM^2)$ 的做法，再讨论 $O(NM)$ 的做法。

下文出现的变量，默认有属于**自然数集**的限制。

## 题意

给定一个长为 $N$ 的序列，一次操作可以给其中一个数 $+1$ ，问使其所有长为 $L$ 的连续子序列之和都是 $M$ 的倍数的最小操作数。

## 解题思路

设原序列为 $A$，操作结束后的序列为 $B$。

先根据题意几个式子看一下（在此贴出前两个）：

$$(\sum_{i=1}^{i\le L}B_i)\bmod M=0$$

$$(\sum_{i=2}^{i\le L+1}B_i)\bmod M=0$$

发现两个式子仅有两个数不同，作差得到：

$$(B_1-B_{L+1})\bmod M=0$$

对所有式子进行处理，可以得到：

$$\forall (i\le L)\land (j\times L+i\le N)，(B_i- B_{j\times L+i})\bmod M=0 $$

也即是说，$B$ 序列中，下标模 $L$ 同余的，原数模 $M$ 同余。为了方便，对于模 $L$ 同余的下标，称它们为**强关联下标**（每个下标都是其本身的强关联下标）。

由此，我们有这样一个思路：对于一个下标 $i\le L$，枚举 $B_i$ 的取值，考虑其所有强关联下标 $j$ 由 $A_j$ 改为 $B_j$ 所需的操作数，统计到同一个预处理数组中。可以结合代码理解：

::::info[参考代码]{open}
```cpp
for(int i=1;i<=n;i++){//cost 即是预处理数组 
	int p=i%l;//意味着后面下标中将会出现 0 
	A[i]=read();
	for(int j=0;j<A[i];j++) cost[p][j]+=j-A[i]+m;
    //操作数的取值有属于自然数的限制 
	for(int j=A[i];j<m;j++) cost[p][j]+=j-A[i];
}
```
::::

预处理结束后，我们就只用考虑前 $L$ 个下标之间的限制，仅有一个限制：

$$(\sum_{i=1}^{i\le L}B_i)\bmod M=0$$

由于下标对 $L$ 求余过，不妨认为下标 $L$ 为下标 $0$，那么改写过来即是：

$$(\sum_{i=0}^{i<L}B_i)\bmod M=0$$

结合预处理，可知这样一个方案的操作数（下称花费）是：

$$\sum_{i=0}^{i<L}cost_{i,B_i}$$

容易想到 dp，设 $dp_{i,j}$ 为考虑了下标 $\le i$ 的部分（下标从 $0$ 开始），$(\sum_{k=0}^{k\le i}B_k)\bmod M=j$ 的最小花费，转移方程：

$$dp_{i,(j+k)\bmod M} \xleftarrow{checkmin} dp_{i-1,j}+cost_{i,k}$$

$dp$ 数组先初始化为无穷大，然后 $dp_{-1,0}\xleftarrow{}0$，最终得到的 $dp_{L-1,0}$ 即为答案。

由于出现了负数作为下标，我们可以使用滚动数组来避免此问题，代码如下：

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 505

int n,m,l,cost[N][N];
int dp[N],A[N],H[N];

inline int read(){
	int a=0;char ch=getchar();
	while(!isdigit(ch)) ch=getchar();
	while(isdigit(ch)) a=10*a+ch-'0',ch=getchar();
	return a;
}

inline void checkmin(int &a,int b){a=min(a,b);}

int main(){
	n=read(),m=read(),l=read();
	for(int i=1;i<=n;i++){
		int p=i%l;
		A[i]=read();
		for(int j=0;j<A[i];j++) cost[p][j]+=j-A[i]+m;
		for(int j=A[i];j<m;j++) cost[p][j]+=j-A[i];
	}
	memset(dp,0x3f,sizeof(dp)),dp[0]=0;
	for(int i=0;i<l;i++){
		memset(H,0x3f,sizeof(H));
		for(int j=0;j<m;j++){
			for(int k=0;k<m;k++){
				int c=j+k;(c>=m)&&(c-=m);//相当于取模 
				checkmin(H[c],dp[j]+cost[i][k]);
			}
		}
		for(int j=0;j<m;j++) dp[j]=H[j];
	}
	printf("%d",dp[0]);
	return 0;
} 
```
::::

预处理部分的时间复杂度为 $O(NM)$，dp 转移部分的时间复杂度为 $O(LM^2)$，总时间复杂度为 $O(LM^2)$。

## 更低的时间复杂度

事实上，由于 $cost$ 的值有一定性质，我们可以做到 $O(NM)$ 的时间复杂度。观察预处理部分的代码：
```cpp
int p=i%l;
A[i]=read();
for(int j=0;j<A[i];j++) cost[p][j]+=j-A[i]+m;
for(int j=A[i];j<m;j++) cost[p][j]+=j-A[i];
```
发现 $j<A_i$ 时，$cost_{p,j}$ 要多加上一个 $M$，尝试总结（其中 $p$ 与 $i$ 为强关联下标，$p<L$）：

$$cost_{p,j}=\sum_{i}j-A_i+[j<A_i]\times M$$

基于上式，设 $siz_p=\sum_{i}1$，$t=\sum_{i}[j<A_i]$，$c=\sum_{i}A_i$，则：

$$cost_{p,j}=siz_p\times j-c+t\times M$$

对于一个固定的 $p$，随着 $j$ 的增长，$t$ 单调不增，$siz_p$ 和 $c$ 都是定值，视 $cost_{p,j}$ 为一个关于 $j$ 的函数，那么，在平面直角坐标系中，$t$ 的取值随 $j$ 变化，使函数分段，每一段内都是一个一次函数。

那么，在转移的时候，我们只需要在分段的点上去使用 $cost$ 数组转移，其余部分可以利用 $siz$ 快速转移，

由于 $t$ 至多有 $siz$ 种取值，即只用特殊转移 $siz$ 处，

又 $\sum_{p<L}siz_p=N$，故只用特殊转移 $N$ 处，每处按原方法转移，时间复杂度 $O(NM)$。

快速转移部分，由于模意义下数轴会形成一个环，需要破环成链，那么对于所有 $0\le j<2\times M$，进行如下转移：

$$dp_{i,(j+1)\bmod M} \xleftarrow{checkmin} dp_{i,j\bmod M}+siz_i$$

注意应先进行特殊转移，利用特殊转移的结果来快速转移，事实上，快速转移可以看作对特殊转移中使用的 $cost$ 数组的一种延续，这是基于一次函数的。

总时间复杂度降至 $O(NM)$。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 505

int n,m,l,cost[N][N];
int dp[N],A[N],H[N];
vector<int>sp[N];//special，存特殊点 

inline int read(){
	int a=0;char ch=getchar();
	while(!isdigit(ch)) ch=getchar();
	while(isdigit(ch)) a=10*a+ch-'0',ch=getchar();
	return a;
}

inline void checkmin(int &a,int b){a=min(a,b);}

int main(){
	n=read(),m=read(),l=read();
	for(int i=1;i<=n;i++){
		int p=i%l;
		A[i]=read(),sp[p].push_back(A[i]);
		for(int j=0;j<A[i];j++) cost[p][j]+=j-A[i]+m;
		for(int j=A[i];j<m;j++) cost[p][j]+=j-A[i];
	}
	memset(dp,0x3f,sizeof(dp)),dp[0]=0;
	for(int i=0;i<l;i++){
		memset(H,0x3f,sizeof(H));
		int siz=sp[i].size();
		for(int j=0;j<m;j++){
			for(auto &v:sp[i]){
				checkmin(H[(v+j)%m],dp[j]+cost[i][v]);
			}
		}
		for(int j=0;j<2*m;j++){ 
			checkmin(H[(j+1)%m],H[j%m]+siz); 
		}
		for(int j=0;j<m;j++) dp[j]=H[j];
	}
	printf("%d",dp[0]);
	return 0;
} 
```
::::

## 总结

遇到一些和数学有一定关系的题目，要先推一些式子，不要和蒟蒻一样在那里毫无根据乱想用什么算法，导致后面式子推出来了但差 30 秒调好代码。

做优化的时候，注意挖掘性质，这一点需要多加练习。

---

### 题解 5：[ABC419E] Subarray Sum Divisibility 题解

- 作者：yinbe_swsgroitfh（UID 759152）
- 发布时间：2025-08-19 23:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/94njj0if

## 题目

有一个长度为 $n$ 的整数数列 $a$，你可以执行以下操作：

- 选择一个整数 $i$ 满足 $1\le i\le n$，$a_{i}\leftarrow a_{i}+1$。

求最少的操作次数使得所有长度为 $l$ 的字串满都足和为 $m$ 的倍数。

### 数据范围

首先有一个结论：对于所有的 $i$ 满足 $1\le i\le l$，$a_{i+kl}\equiv a_{i}\pmod m$，证明很简单，已知 $\sum\limits_{i=1}^{l}a_{i}\equiv \sum\limits_{i=2}^{l+1}a_{i}\pmod m$，所以 $\sum\limits_{i=1}^{l}a_{i}-\sum\limits_{i=2}^{l}a_{i}\equiv \sum\limits_{i=2}^{l+1}a_{i}-\sum\limits_{i=2}^{l}a_{i}\pmod m$，即 $a_{1}\equiv a_{l+1}\pmod m$，然后其他同理得证。

所以我们可以按照下标模 $l$ 的余数分组，每组内必须要调整到满足模 $m$ 的余数相等，我们可以提前预处理组内统一修改成模 $m$ 为固定数所需的操作次数，然后 $dp_{i,s}$ 表示前 $i-1$ 组的和模 $m$ 的余数变为 $s$ 所需的最小操作次数，默认 $dp_{0,0}=0$，然后枚举 $i$ 和 $s$ 直接转移即可，类似背包，最后答案就是 $dp_{l,0}$。

## 代码

```cpp
#include<iostream>
#include<vector>
#include<cstring>
using namespace std;
int n,m,l,a[505],cost[505][505],dp[505][505];
vector<int>v[505];
int main()
{
	memset(dp,0x3f,sizeof(dp));
	scanf("%d%d%d",&n,&m,&l);
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&a[i]);
		v[i%l].push_back(a[i]);
	}	
	if(l>n)
	{
		printf("0");
		return 0;
	}
	for(int r=0;r<l;r++)
	{
		for(int goal=0;goal<m;goal++)
		{
			int sum=0;
			for(int x:v[r])
				sum+=(goal-x+m)%m;
			cost[r][goal]=sum;
		}
	}
	dp[0][0]=0;
	for(int r=0;r<l;r++)
	{
		for(int s=0;s<m;s++)
		{
			if(dp[r][s]==0x3f3f3f3f)
				continue;
			for(int c=0;c<m;c++)
			{
				int now=(s+c)%m;
				dp[r+1][now]=min(dp[r+1][now],dp[r][s]+cost[r][c]);
			}
		}
	}
	printf("%d",dp[l][0]);
	return 0;
}
```

---

### 题解 6：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：panxz2009（UID 169326）
- 发布时间：2025-08-17 09:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ifzzl8mn

考察这个长度为 $L$ 的子区间，容易发现当这个区间从 $[i,i+L-1]$ 移动到 $[i+1,i+L]$ 时，要使区间和仍然为 $M$ 的倍数，必须满足 $a_{i+L}$ 与 $a_i$ 模 $M$ 同余。这启发我们将数列中的数字按照其下标模 $L$ 的值进行分组，每一组中的数必须模 $M$ 同余。

考虑 dp。设 $f_{i,j}$ 表示操作到下标模 $L$ 值为 $i$ 的组，使得数列中区间 $[1,i]$ 的数之和模 $M$ 为 $j$ 的最小操作数。写出转移：
$$
f_{i,j}=\min(\min_{k=0}^{j}(f_{i-1,k}+cost_{i,j-k}),\min_{k=j+1}^{M-1}(f_{i-1,k}+cost_{i,j+M-k}))
$$
其中 $cost_{i,j}$ 表示将下标模 $L$ 值为 $i$ 的组中的数均修改为模 $M$ 为 $j$ 的最小操作数。简单预处理即可。
```cpp
#include <bits/stdc++.h>
#define ll long long
#define int long long
#define ull unsigned long long
using namespace std;
const int maxn = 510, inf = 1e18;
int n, m, l, a[maxn], cost[maxn][maxn], f[maxn][maxn];
signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n >> m >> l;
	for(int i = 1; i <= n; i++) cin >> a[i];
	for(int i = 1; i <= n; i++) {
		for(int r = 0; r < m; r++) {
			cost[i % l][r] += (r - a[i] % m);
			if(a[i] % m > r) cost[i % l][r] += m; 
		}
	}
	for(int j = 0; j < m; j++) f[0][j] = cost[0][j];
	for(int i = 1; i < l; i++) {
		for(int j = 0; j < m; j++) {
			f[i][j] = inf;
			for(int k = 0; k < m; k++) {
				int p = (k <= j ? j - k : j - k + m);
				f[i][j] = min(f[i][j], f[i - 1][k] + cost[i][p]);
			}
		}
	}
	cout << f[l - 1][0] << "\n";
	return 0;
}

```

---

### 题解 7：题解：[ABC419E] Subarray Sum Divisibility

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-08-17 22:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tldsvwew

设操作后的 $A$ 数组为 $B$，显然有 $\sum_{i=x}^{x+l-1} B_i = \sum_{i=x+1}^{x+l} B_i$。其中 $x \le n - l$。  
即 $B_x = B_{x+l}$，所以 $B_x = B_{((x-1) \bmod l)+1}$。

于是设 $C_{i,j}$ 表示将所有满足 $((x-1) \bmod L)+1=i$ 的 $A_x$ 全部改成 $j$ 的最小操作数。显然这可以在 $O(l\cdot M \cdot \frac N l) = O(NM)$ 的复杂度中跑出来。

之后发现 $N, M \le 500$，合理猜测是 dp。

**状态**：设 $dp_{i, j}$ 表示考虑第 $i$ 个数，$\sum_{i=1}^i B_i \equiv j \pmod M$ 的最小操作数。

**初始化**：$dp_{1, i} \gets C_{1, i}$。

**转移**：考虑 $dp_{i, j}$，可从 $0$ 至 $M - 1$ 中转移，取最小值。于是得到：$dp_{i, j} \gets \min^{M-1}_{k=0} dp_{i-1, k}+C_{i, (j-k) \bmod M}$。

**答案**：$dp_{L, 0}$。因为要和为 $M$ 倍数。

时间复杂度 $O(NM+LM^2)$。为方便起见，代码里的数组下标均从 $0$ 开始。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int n, m, l;
int a[510];
ll dp[510][510], c[510][510];

int main() {
	cin >> n >> m >> l;
	for (int i = 0 ; i < n ; i++)
		cin >> a[i];
	for (int i = 0 ; i < l ; i++)
		for (int j = 0 ; j < m ; j++)
			for (int k = i ; k < n ; k += l)
				c[i][j] += (j - a[k] + m) % m;
	memset(dp, 127, sizeof(dp));
	for (int i = 0 ; i < m ; i++)
		dp[0][i] = c[0][i];
	for (int i = 1 ; i < l ; i++)
		for (int j = 0 ; j < m ; j++)
			for (int k = 0 ; k < m ; k++)
				dp[i][j] = min(dp[i][j], dp[i - 1][k] + c[i][(j - k + m) % m]);
	cout << dp[l - 1][0] << endl;
	return 0;
}
```

---

### 题解 8：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：x1hegud1（UID 729338）
- 发布时间：2025-08-27 20:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o44h8vyj

# [ABC419E] Subarray Sum Divisibility 题解

## 题目描述

给定一个长度为 $N$ 的整数序列 $A = (A_1, A_2, \dots, A_N)$。

你的目标是重复执行操作，使得序列 $A$ 中每一个长度为 $L$ 的连续子数组的和都是 $M$ 的倍数。每次操作可以选择一个整数 $i$（$1 \le i \le N$），并将 $A_i$ 的值增加 $1$。

求实现目标所需的最少操作次数。

## 解题思路

我们可以发现这个问题其实类似滑动窗口。可以发现一个性质：对于位置 $i$ $(1 \le i \le N-L)$ ，必须有 $A_i \equiv A_{i+L} \pmod M$ 。那么序列其实是由长度为 $L$ 的周期组成的，且每个周期内相同位置的数在模 $M$ 意义下相等。

所以我们只需要确定前 $L$ 个数在模 $M$ 下的值，整个序列的模 $M$ 的值也就确定了。那么就只需要即让 $\sum_{i=1}^{L} A_i \equiv 0 \pmod M$ 即可。

那显然就是一个背包：

1. **预处理代价**：首先计算代价数组 $cst_{i,j}$，表示将下标模 $L$ 余 $i$ 的所有数都调整到模 $M$ 余 $j$ 所需的最小操作次数,直接暴力算就行。这一步时间复杂度为 $O(N \times M)$。

2. **背包**：定义 $dp_{i,j}$ 表示考虑前 $i$ 个组（即前 $i$ 个模 $L$ 的余数类），这些组的和模 $M$ 为 $j$ 的最小代价，其实是一个分组背包。状态转移方程为：

   $$dp_{i,j} = \min_{0 \leq k < M} \left\{ dp_{i-1,\,(j-k) \bmod M} + cst_{i,k} \right\}$$

   初始化 $dp_{0,0} = 0$，其余为无穷大。最终答案为 $dp_{L,0}$。

动态规划部分的时间复杂度为 $O(L \times M^2)$ 。
## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
#define maxn 510
using namespace std;
int n,m,l;
int a[maxn];
int cst[maxn][maxn];//表示把下标%l相同的数改为%m余j的最小代价
int dp[maxn][maxn];
signed main(){
	cin >> n >> m >> l;
	for(int i = 1;i <= n;i++){
		cin >> a[i];
	}
	for(int i = 1;i <= l;i++){
		for(int k = 0;k < m;k++){
		    for(int j = i;j <= n;j += l){
				if(a[j] % m > k){//算代价
					cst[i][k] += (m - (a[j] % m) + k); 
				}else{
					cst[i][k] += (k - a[j] % m);
				}
			}	
		}
	}
	memset(dp,0x3f,sizeof(dp));
	dp[0][0] = 0;
	for(int i = 1;i <= l;i++){//背包
		for(int j = 0;j <= m;j++){
			for(int k = 0;k < m;k++){
				dp[i][j] = min(dp[i][j],dp[i - 1][((j - k) + m) % m] + cst[i][k]);
			}
		}
	}
	cout << dp[l][0] << endl;
}
```

---

### 题解 9：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：DarkShadow（UID 561833）
- 发布时间：2025-08-17 09:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0l2qdft5

## 题目大意：

给出一个数组，每次操作可以把一个位置上的数增加 $1$，使每个长度为 $L$ 的子数组和都是 $M$ 的倍数，求最少操作次数。

## 思路分析：

首先可以发现，如果从 $i,i+1$ 开始的长度为 $L$ 的子数组的和都是 $M$ 的倍数，说明第 $i,i+l$ 个数对 $M$ 取模后相等。所以我们做完所有操作后，位置对 $L$ 取模相等的这些数对 $M$ 取模一定相等。

所以问题就转化成了让所有位置对 $L$ 取模的数相等，同时前 $L$ 个数相加是 $M$ 的倍数。

首先预处理出 $v_{i,j}$ 表示把所有位置对 $L$ 取模等于 $i$ 的这些数都变成 $j$ 的操作次数，然后再设 $f_{i,j}$ 表示考虑到第 $i$ 个位置，当前和对 $M$ 取模等于 $j$ 的最小代价。最后的答案就是 $f_{L+1,0}$。

## 完整代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=505;
int n,m,l,d[N],v[N][N],dp[N][N];
const int INF=0x7fffffff;
int main(){
	scanf("%d%d%d",&n,&m,&l);
	for(int i=1;i<=n;i++)
		scanf("%d",&d[i]);
	for(int i=1;i<=l;i++)
		for(int j=0;j<m;j++)
			for(int k=i;k<=n;k+=l)
				v[i][j]+=(j-d[k]+m)%m;
	for(int i=1;i<=l+1;i++)
		for(int j=0;j<m;j++)
			dp[i][j]=INF;
	dp[1][0]=0;
	for(int i=1;i<=l;i++)
		for(int j=0;j<m;j++){
			if(dp[i][j]==INF)  continue;
			for(int k=0;k<m;k++)
				dp[i+1][(j+k)%m]=min(dp[i+1][(j+k)%m],dp[i][j]+v[i][k]);
		}
	printf("%d",dp[l+1][0]);
	return 0;
}
```

---

### 题解 10：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-08-25 16:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qx516wvu

## 思路

把题目中的条件抽象一下，便可变成这样：

$$
\displaystyle\sum_{i=k}^{L+k-1} A_i \equiv \displaystyle\sum_{j=k+1}^{L+k} A_j (\bmod\ M)
$$

再化简一下，得：

$$
A_k \equiv A_{k+L} (\bmod\ M)
$$

在满足上面的式子的前提下，我们只需再满足 $\displaystyle\sum_{i=1}^{L} A_i$ 能被 $M$ 整除即可满足题目要求。

于是，我们便可预处理出将所有下标对 $L$ 取模结果为 $i$ 的数变为对 $M$ 取模为 $j$ 的数的最小操作次数 $B_{i,j}$。

接着，我们便可进行 DP。设 $dp_{i,j}$ 为使前 $i$ 个数的和对 $M$ 取模为 $j$ 的最小操作次数。

状态转移方程如下：

$$
dp_{i+1,(j+k)\bmod M} = \min_{j=0}^{M-1} \min_{k=0}^{M-1} dp_{i,j}+B_{i+1,k}
$$

答案为 $dp_{l,0}$。

时间复杂度：$O(LM^2)$，可以通过。

## 代码

[AC 记录](https://atcoder.jp/contests/abc419/submissions/68588178)

```cpp
#include<iostream>
#include<cstring>
using namespace std;

int a[510],b[510][510],dp[510][510];

int main(){
	int n,m,l;
	cin>>n>>m>>l;
	for(int i = 1; i <= n; i++){
		cin>>a[i];
	}
	for(int i = 1; i <= l; i++){
		for(int j = 0; j < m; j++){
			for(int k = i; k <= n; k += l){
				b[i][j] += (j+m-a[k])%m;
			}
		}
	}
	memset(dp,0x3f,sizeof dp);
	dp[0][0] = 0;
	for(int i = 0; i < n; i++){
		for(int j = 0; j < m; j++){
			for(int k = 0; k < m; k++){
				dp[i+1][(j+k)%m] = min(dp[i+1][(j+k)%m],dp[i][j]+b[i+1][k]);
			}
		}
	}
	cout<<dp[l][0];
	return 0;
}
```

---

### 题解 11：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：AnotherDream（UID 1208546）
- 发布时间：2025-08-25 16:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ta7w8cqj

[题目传送门](https://www.luogu.com.cn/problem/AT_abc419_e)

## 题意简述
给你一个序列，每次可以将一个数加 $1$，求让所有长度为 $L$ 的子段是 $M$ 的倍数的最小代价。
## 思路
首先我们要知道 $A_i\equiv A_{i+L}\pmod M$，因为两个子段同余，中间的部分一样，两边一定同余。

我们可以把所有同余的看成一条链，维护出这让一条链所有数同余于任意一个数的最小代价 $cost$。  
我们令 $dp_{i,j}$ 表示使前 $i$ 个链的和除以 $M$ 的余数为 $j$ 的时候的最小代价。

然后转移方程显然是 $dp_{i,(a+b)\bmod m}=dp_{i-1,a}+cost_{i-1,b}$，然后取最小值。

然后答案显然是 $dp_{L,0}$。
## 代码

``` cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int INF = 0x3f3f3f3f3f3f3f3f;
const int N = 5e2 + 10;
int n,m,l;
vector<int> orz[N];
int a[N],dp[N][N],ccf[N][N];
signed main() {
	cin>>n>>m>>l;
	for(int i=1;i<=n;i++) {
		cin>>a[i];
		orz[i%l].push_back(a[i]);//维护链
	}
	for(int i=0;i<l;i++) {
		for(int j=0;j<m;j++) {
			int tot=0;
			for(int qwq:orz[i]) {
				tot+=(j-qwq+m)%m;
			}
			ccf[i][j]=tot;//维护代价
		}
	}
	memset(dp,0x3f,sizeof(dp));//取min要把答案设成INF
	dp[0][0]=0;
	for(int i=0;i<l;i++) {
		for(int j=0;j<m;j++) {
			for(int k=0;k<m;k++) {
				int aaaaa=(j+k)%m;
				dp[i+1][aaaaa]=min(dp[i+1][aaaaa],dp[i][j]+ccf[i][k]);//状态转移
			}
		}
	}
	cout<<dp[l][0]<<endl;//答案
	return 0;
}

```

---

### 题解 12：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-08-27 14:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s1qflucm

一道十分有意思的题。

做题首先看数据范围，$N,M\le 500$，这或许具有非常强提示性，告诉我们可用 $O(N^3)$（默认 $N,M$ 同阶）的 DP 通过（而不是神秘贪心）。

初看此题或许毫无思路，定长区间和被固定数整除可能没有什么美好的性质。因此我们不妨进行简单推导。我们模拟一下这个“滑动窗口”的过程，发现每次把 $a_i$ 换成 $a_{i+L}$。注意到这是个不错的性质，这样我们可以按下标模 $L$ 的值将 $a$ 序列分组。这样，我们只需维持每组在模 $M$ 意义上同余，再使这 $L$ 组余数和为 $M$ 倍数即可。注意到这可以用背包 DP 轻松搞定，转移是 $O(M^2)$ 的，总时间复杂度 $O(NM^2)$。

::::success[Code（附笑料）]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,l,a[502];
long long f[502][502];
long long sum=0;
int main()
{cin>>n>>m>>l;
 for(int i=1;i<=n;i++) cin>>a[i];
 for(int i=0;i<=n;i++)
 {for(int j=0;j<=m;j++)
  f[i][j]=1e18;
 }
 f[0][0]=0;
 for(int i=1;i<=l;i++)
 {for(int j=0;j<m;j++)
  {for(int k=0;k<m;k++)
   {long long ys=(j-k+m)%m,cnt=0;
    for(int ll=i;ll<=n;ll+=l)
    cnt+=(ys-a[ll]+m)%m;
    f[i][j]=min(f[i][j],f[i-1][k]+cnt);
   }
  }
 }
 cout<<f[l][0];
}
```
注意看这幅赛时纪录图：

![](https://cdn.luogu.com.cn/upload/image_hosting/cm7w9afx.png)

---

### 题解 13：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-08-27 09:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6b3ag71s

为方便描述，以下说的相加相减相等，均在模 $M$ 意义下进行,下标从 $0$ 开始

有结论：

如果 $a_{[0,L)}$ 都确定，那么整个序列都会确定。（模意义下）

考虑 $a_{L}$ 的值，通过容易发现会和 $a_{0}$ 一样，同理可得剩下的数。

同时我们发现 $a_i=a_{i \bmod L}$，按考虑照下标的余数分组成 $S_i$，考虑将 $S_i$ 中的数全部变成相同的数 $k$ 的话贡献为 $f(i,k)=\sum_{j\in S_i}(k-a_j)$。

考虑 DP，设 $dp_{i,j}$ 为前 $i$ 组目前总和为 $j$ 的最小代价。

$$dp_{i,j}=\min_{k=0}^{m-1}f(i,k)+dp_{i-1,j-k}$$

这是好做的。

---

### 题解 14：题解：AT_abc419_e [ABC419E] Subarray Sum Divisibility

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-08-26 10:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/370m9bkm

## Solution AT_abc419_e

### Idea

首先说明：下列运算全部在模 $m$ 的意义下进行。

结论：如果 $i+l\le n$，则 $a_{i}\equiv a_{i+l}$。

证明：考虑 $\sum\limits_{j=i}^{i+l-1}a_j\bmod m=0$，则 $\sum\limits_{j=i+1}^{i+l} a_j\equiv 0\equiv \sum\limits_{j=i}^{i+l-1}a_j$。

我们两边减掉 $\sum\limits_{j=i+1}^{i+l-1}a_j$，得出 $a_{i}\equiv a_{i+l}$。

然后就简单了。我们设 $dp_{i,j}$ 为模 $l$ 为 $[0,i]$ 的位置都确定了填几的情况下和模 $m$ 的值为 $j$，那么 $dp_{i,j}=\sum\limits_{k=0}^{m-1}(dp_{i-1,k}+\sum\limits_{p=lx+i}(j-k-a_p))$。

### Code

```
#include<bits/stdc++.h>
using namespace std;
const int N=505;
#define ll long long
ll dp[N][N];
int n,a[N],m,l;
int main(){
	scanf("%d%d%d",&n,&m,&l);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
	}
	memset(dp,0x3f,sizeof dp);
	dp[0][0]=0;
	for(int i=1;i<=l;i++){
		for(int j=0;j<m;j++){
			for(int k=0;k<m;k++){
				ll to=(j-k+m)%m;
				ll sum=0;
				for(int p=i;p<=n;p+=l){
					sum+=(to-a[p]+m)%m;
				} 
				dp[i][j]=min(dp[i][j],dp[i-1][k]+sum);
			}
		}
	}
	printf("%lld",dp[l][0]);
	return 0;
}
```

---

### 题解 15：AT_abc419_e 题解

- 作者：wwqwq（UID 669919）
- 发布时间：2025-08-17 16:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5lc96ia4

设操作结束后的序列为 $B=(B_1,B_2,...,B_n)$。首先可以注意到，如果 $i = j + L$，那么 $B_i \equiv B_j \pmod M$。很好证明，根据题意，$B_i+B_{i+1}+...+B_{j-1} \equiv 0 \pmod M$，$B_{i+1}+B_{i+2}+...+B_j \equiv 0 \pmod M$，两式相减，得 $B_i-B_j \equiv 0 \pmod M$，移项就能得到 $B_i \equiv B_j \pmod M$。

所以先设 $f_{i,j}$ 为前 $i$ 个数中与 $i$ 模 $L$ 同余的所有数都改为对 $M$ 取模为 $j$ 的数的最少操作次数，递推方程：

$$f_{i,j}=f_{i-L,j}+\operatorname {cg(A_i,j)}$$

其中 $\operatorname {cg(A_i,j)}$ 的意思是将 $A_i$ 改为对 $M$ 取模为 $j$ 的数的最少操作次数。

为了满足题意，还有一个条件，就是存在一个长度为 $L$ 的连续子数组和为 $M$ 的倍数。可以用分组背包，详见代码。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long
#define endl '\n'

int n, m, l, a[505], q[505], f[505][505], g[505][505];
void init() {
	for (int i = 0; i < 505; i++)
		for (int j = 0; j < 505; j++)
			g[i][j] = 2147483647;
}
int cg(int x, int y) {
	x %= m; y %= m;
	if (x <= y) return (y - x);
	return (y + m - x);
}

signed main() {
	std::ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
	cin >> n >> m >> l;
	for (int i = 1; i <= n; i++) cin >> a[i], q[i] = q[i - 1] + a[i];
	init();
	f[0][0] = 0;
	for (int i = 1; i <= n; i++)
		for (int j = 0; j < m; j++) {
			if (i <= l) f[i][j] = cg(a[i], j);
			else f[i][j] = f[i - l][j] + cg(a[i], j); 
		}
	g[0][0] = 0;
	for (int i = 1; i <= l; i++)
		for (int j = 0; j < m; j++)
			for (int k = 0; k < m; k++)
				g[i][j] = min(g[i][j], g[i - 1][(j - k + m) % m] + f[n - (l - i)][k]);
	cout << g[l][0] << endl;
	return 0;
}
```

---

