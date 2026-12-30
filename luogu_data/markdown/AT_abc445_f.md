# AT_abc445_f [ABC445F] Exactly K Steps 2

- 难度：提高+/省选−（difficulty=4）
- 标签：倍增, 矩阵加速, 矩阵乘法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc445_f

## 题目描述

有一个包含 $N$ 个顶点的有向图，顶点依次编号为 $1,2,\ldots,N$。对于任意整数对 $(i,j)$，$1\leq i,j\leq N$，都存在一条从顶点 $i$ 到顶点 $j$ 的有向边，其代价为 $C_{i,j}$。

你将获得一个正整数 $K$。对于每个 $s=1,2,\ldots,N$，需要你解决下列问题。

- 从顶点 $s$ 出发，连续走 $K$ 步（每一步按照有向边移动），最终回到顶点 $s$ 的所有路径中，找出经过的边的总代价的最小值。更正式地说，即求满足 $v_0=v_K=s$ 的整数序列 $v=(v_0,v_1,\ldots,v_K)$，其中每个 $v_i$ 满足 $1\leq v_i\leq N$，使得 $\displaystyle\sum_{i=1}^K C_{v_{i-1}, v_i}$ 取得最小值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N\ K$  
> $C_{1,1}\ C_{1,2}\ \ldots\ C_{1,N}$  
> $C_{2,1}\ C_{2,2}\ \ldots\ C_{2,N}$  
> $\vdots$  
> $C_{N,1}\ C_{N,2}\ \ldots\ C_{N,N}$

## 输出格式

输出共 $N$ 行。第 $i$ 行 ($1\leq i\leq N$) 应输出对于 $s=i$ 时要求的最小总代价。

## 样例

### 样例输入 #1

```text
4 3
3 1 4 1
5 9 2 6
5 3 5 8
9 7 9 3
```

### 样例输出 #1

```text
8
8
8
9
```

### 样例输入 #2

```text
3 1000000000
100 999 999
999 100 999
999 999 100
```

### 样例输出 #2

```text
100000000000
100000000000
100000000000
```

### 样例输入 #3

```text
10 9482
748 169 586 329 972 529 432 519 408 587
138 249 656 114 632 299 984 755 404 772
155 506 832 854 353 465 387 374 567 385
631 556 951 428 104 705 530 406 258 102
709 325 334 193 520 798 749 582 337 910
530 110 659 635 786 773 811 468 810 638
111 822 554 627 395 959 924 698 777 893
142 848 532 781 711 814 665 395 960 290
746 266 603 553 893 353 323 640 172 263
749 921 845 334 594 821 233 695 109 951
```

### 样例输出 #3

```text
1382481
1382481
1382628
1382481
1382481
1382540
1382481
1382739
1382499
1382481
```

## 提示

### 样例解释 1

对于 $s=1$，沿着路径 $1\rightarrow2\rightarrow3\rightarrow1$ 移动，总代价为 $1+2+5=8$。无法通过从顶点 $1$ 出发，经过三次边，回到 $1$ 并使总代价小于等于 $7$，因此第一行输出应为 `8`。

对于 $s=4$，沿着路径 $4\rightarrow4\rightarrow4\rightarrow4$ 移动，总代价为 $3+3+3=9$。注意可以多次经过相同的边或顶点，每经过一次，相应的代价要重复累加。

### 样例解释 2

答案可能会大于等于 $2^{32}$。

### 数据范围

- $1 \leq N \leq 100$
- $1 \leq K \leq 10^9$
- $0 \leq C_{i,j} \leq 10^9\ (1 \leq i \leq N,1 \leq j \leq N)$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-02-17 19:17
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/fiu8vc53

先考虑一个最暴力的 DP：令 $dp_{i,j,k}$ 为从 $j$ 出发，走了 $i$ 步，走到 $k$ 的最小边权和。

转移就枚举 $l$，然后从 $dp_{i,j,k}$ 转移到 $dp_{i+1,j,l}$。

~~然后交上去光荣 TLE。~~

这玩意看上去就很矩阵快速幂。

那我就矩阵快速幂一下。

然后这道题就做完啦！

不过我赛时脑抽，写了个神秘的[递归版矩阵快速幂](https://atcoder.jp/contests/abc445/submissions/73318933)……

---

### 题解 2：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-02-16 13:39
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/yqt71ke9

算是最弱的 F 题，当然还有个更弱的板子线段树 F。

看到 $K\le 10^9$，第一反应就是**倍增**。我们预处理 $f_{i,j,k}$ 表示**走 $2^k$ 步后，从 $i$ 到 $j$ 的最小代价**。

显然走 $2^k$ 步后一定可以从 $i$ 到 $j$。因为无论 $2^k-1$ 步后在哪里，这个位置都可以走到 $j$。求这个 $f_{i,j,k}$ 是简单的。

```cpp
for (int k = 1 ; k < 30 ; k++)
    for (int i = 1 ; i <= n ; i++)
    	for (int j = 1 ; j <= n ; j++)
        	for (int p = 1 ; p <= n ; p++)
        		f[i][j][k] = min(f[i][j][k], f[i][p][k - 1] + f[p][j][k - 1]);

```

之后就可以 dp 了。设 $dp_{i,j,k}$ 表示考虑 $K$ 的二进制第 $k$ 位前，从 $i$ 到 $j$ 的最小代价。

那么有两种情况：

- 当 $K$ 的二进制第 $k$ 位为 $0$ 时，$dp_{i,j,k+1}\gets dp_{i,j,k}$。
- 当 $K$ 的二进制第 $k$ 位为 $1$ 时，$dp_{i,j,k+1}\gets \min dp_{i,p,k} + f_{p,j,k}$。

```cpp
for (int i = 1 ; i <= n ; i++) dp[i][i][0] = 0;
for (int p = 0 ; p < 30 ; p++)
  	if ((k >> p) & 1) {
    	for (int i = 1 ; i <= n ; i++)
      		for (int j = 1 ; j <= n ; j++)
        		for (int k = 1 ; k <= n ; k++)
          			dp[i][j][p + 1] = min(dp[i][j][p + 1], dp[i][k][p] + f[k][j][p]);
  	} else {
    	for (int i = 1 ; i <= n ; i++)
      		for (int j = 1 ; j <= n ; j++)
    	    	dp[i][j][p + 1] = dp[i][j][p];
  	}
for (int i = 1 ; i <= n ; i++) cout << dp[i][i][30] << "\n";
```

做完了，时间复杂度 $O(N^3 \log N)$。

---

### 题解 3：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-02-16 13:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/otjvh4b3

# 题意
给定一个 $n\ (n\le 100)$ 个点用邻接矩阵给出的有向图，对于每个点 $i$ 求出从 $i$ 开始恰好走 $K\ (K\le 10^9)$ 步并回到 $i$ 的最短路。

# 做法
因为 $n\le 100$，而图又是用邻接矩阵给出的，不难想到类似 Floyd 算法的做法。

令 $f_{l,i,j}$ 表示 $i$ 到 $j$ 步数为 $l$ 的最短路（即松弛 $l-1$ 次），则有转移方程：$f_{l,i,j}=\min(f_{l-1,i,k}+g_{k,j})$（$g$ 为原图邻接矩阵）。初始化 $f_{1,i,j}=g_{i,j}$，答案就是 $f_{K,i,i}$。

和 Floyd 一样，可以滚掉第一维：$f_{i,j}=\min(f_{i,k}+g_{k,j})$。这样转移 $K$ 次。

不过这样做是 $O(Kn^3)$ 的，需要优化。注意到转移很像矩阵乘法，只不过把乘变成加，加变成 $\min$。故要求的就是这种矩阵乘法下的 $g^K$，可用矩阵快速幂优化，时间复杂度为 $O(n^3\log K)$，可过。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=105;
int n,k;
struct mat{ // 矩阵乘法，乘变成加，加变成 min
	int a[N][N];
	mat(){
		memset(a,0x3f,sizeof(a)); // 初始化为零矩阵，因为 min 的单位元是 inf，所以全部初始化为 inf。
	}
	mat(const mat&b){
		memcpy(a,b.a,sizeof(a));
	}
	mat operator*(const mat&b){
		mat c;
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				for(int k=1;k<=n;k++){
					c.a[i][k]=min(c.a[i][k],a[i][j]+b.a[j][k]);
				}
			}
		}
		return c;
	}
}x,y;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			cin>>x.a[i][j];
		}
	}
	for(int i=1;i<=n;i++)y.a[i][i]=0; // 初始化答案矩阵为单位矩阵：对角线填加法单位元 0，其它填 min 单位元 inf。
	while(k){ // 矩阵快速幂
		if(k&1)y=y*x;
		x=x*x;
		k>>=1;
	}
	for(int i=1;i<=n;i++)cout<<y.a[i][i]<<'\n'; // 输出答案
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：lzdll（UID 925129）
- 发布时间：2026-02-17 10:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/g6y0wz62

本题可以使用倍增或矩阵快速幂。这里使用倍增。

设计 $dp_{l,i,j}$ 表示从 $i$ 走 $2^l$ 步到达 $j$ 的最小值。初始状态为 $dp_{0,i,j}=a_{i,j}$，其余为无穷大。

转移类似 Floyd 的转移，先枚举 $l$，然后枚举一个中间点 $u$，然后是 $i,j$。

状态转移方程为：
$$dp_{l,i,j}=\min(dp_{l,i,j},dp_{l-1,i,u}+dp_{l-1,u,j})$$

求完这个我们开始求答案。对 $k$ 进行分解，如果第 $l$ 位为 $1$，则进行一次转移。

设计 $f_i$ 为目前为止到 $i$ 的最小值。则每一次先开一个临时数组 $g$。进行转移：

$$g_j=\min(g_j,f_i+dp_{l,i,j})$$

转移之后把 $g$ 赋回 $f$。最终输出 $f$ 数组即可。

[赛时提交记录](https://atcoder.jp/contests/abc445/submissions/73307035)。

---

### 题解 5：AT_abc445_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-02-17 19:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hnb5cfs5

$k$ 很大，因此考虑倍增。

先预处理每对起点和终点走 $2^x$ 步的最短路径，再按位处理 $k$。合并两个邻接矩阵，枚举每个中间点，取路径最小值，得到的是各自步数的和的最短路径。

[代码](https://atcoder.jp/contests/abc445/submissions/73327793)。

---

### 题解 6：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-02-16 15:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ue8cl87a

[同机房大佬发现的原题](https://www.luogu.com.cn/problem/AT_dp_r)

走流程，设 $f_k[i,j]$ 表示从 $i$ 点走到 $j$ 点，经过恰好 $k$ 步的最小代价。

首先可以暴力转移，枚举中间经过的点 $l$，则：

$$
f_k[i,j]=\min_{l\in V}\{f_{k-1}[i,l]+c[l,j]\}
$$

时间复杂度 $O(n^3k)$，跑几辈子都跑不完。

考虑知道 $f_{k_1}$ 和 $f_{k_2}$，能否转移到 $f_{k_1+k_2}$？

肯定能啊！

$$
f_{k_1+k_2}[i,j]=\min_{l\in V}\{f_{k_1}[i,l]+f_{k_2}[l,j]\}
$$

有没有发现这很像矩阵乘法？

没错！矩阵乘法换为上述转移，利用矩阵快速幂优化转移，时间复杂度降到 $O(n^3\log k)$。

走完流程，最终每个点答案为 $f_k[i,i]$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long

using namespace std;

int n;
struct node{
	ll a[105][105];
};
node mul(node a,node b){
	node c;
	memset(c.a,0x3f,sizeof(c.a));
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			for(int k=1;k<=n;k++)
				c.a[i][j]=min(c.a[i][j],a.a[i][k]+b.a[k][j]);
	return c;
}
node qpow(node a,int b){
	--b;
	node ans=a;
	while(b){
		if(b&1)ans=mul(ans,a);
		a=mul(a,a);
		b>>=1;
	}
	return ans;
}
int main(){
	int k;
	node c;
	cin>>n>>k;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			scanf("%lld",&c.a[i][j]);
	c=qpow(c,k);
	for(int i=1;i<=n;i++)
		printf("%lld\n",c.a[i][i]);
	return 0;
}
```

---

### 题解 7：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：wzawdxybl_fatsheep（UID 1675155）
- 发布时间：2026-02-18 19:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z3jmguky

### [题目传送门 (AtCoder)](https://atcoder.jp/contests/abc445/tasks/abc445_f)

考虑这样一个朴素的 DP：$f_{i,j,k}$ 表示走 $i$ 步，从 $j$ 到 $k$ 的最小花费。转移跟 Floyd 是相似的。

考虑 Floyd 的一次转移相当于给邻接矩阵在 $(\min,+)$ 半环下的矩阵乘自乘一次，于是求走 $k$ 步相当于求在 $(\min,+)$ 半环矩阵乘下的邻接矩阵的 $k$ 次方。直接矩阵快速幂就可以 $O(N^3\log K)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define il inline
typedef long long ll;
const int N = 110;
int n;
struct mat
{
	ll a[N][N];
	friend mat operator * (const mat &n1, const mat &n2)
	{
		mat n3 = (mat){{{0}}};
		memset(n3.a, 0x3f, sizeof n3.a);
		for(int i = 0;i < n;++i)
			for(int j = 0;j < n;++j)
				for(int k = 0;k < n;++k)
					n3.a[i][j] = min(n3.a[i][j], n1.a[i][k] + n2.a[k][j]);
		return n3;
	}
};
mat c;
il mat ppow(mat A, mat T, ll n)
{
	for(;n > 0;T = T * T, n >>= 1)
		if(n & 1) A = A * T;
	return A;
}
int main()
{
	int k;
	cin >> n >> k;
	for(int i = 0;i < n;++i)
		for(int j = 0;j < n;++j)
			cin >> c.a[i][j];
	c = ppow(c, c, k - 1);
	for(int i = 0;i < n;++i) cout << c.a[i][i] << "\n";
	return 0;
}

```

---

### 题解 8：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：CommandSR（UID 844860）
- 发布时间：2026-02-16 10:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1qdyel1j

## Solution

首先有一个朴素 dp，设 $f_{i,j,k}$ 为走 $i$ 步，从 $j$ 到 $k$ 的最小代价，有转移方程 $f_{a+b,i,j}=\min_k f_{a,i,k}+f_{b,k,j}$。从状态数上讲已经爆炸了。

发现上面的转移方程长的很像矩阵乘法，实际上这就是矩阵乘法替换为 $(\min,+)$ 卷积，即：

$$(f \ast_{\min,+} g)(k) = \min_{i+j = k} \big( f(i) + g(j) \big)$$

直接对输入的邻接矩阵 $u$ 用上面的运算做矩阵快速幂，答案是 $u_{i,i}$。

时间复杂度 $O(N^3\log K)$。

## Code

```cpp
const int inf = 0x3f3f3f3f3f3f3f3f;
int n, k;
struct Mat {
	int a[105][105];
	void clr() {
		memset(a, 0x3f, sizeof a);
	} 
	void rst() {
		clr(); F(i, 0, n) a[i][i] = 0;
	}
	friend Mat operator * (Mat u, Mat v) {
		Mat res; res.clr();
		F(i, 1, n) F(k, 1, n) F(j, 1, n) {
			if (u.a[i][k] != inf && v.a[k][j] != inf)
				ckmin(res.a[i][j], u.a[i][k] + v.a[k][j]);
		}
		return res;
	}
} u;
Mat mpow(Mat x, int k) {
	Mat res; res.rst();
	while (k) {
		if (k & 1) res = res * x;
		x = x * x, k >>= 1;
	} 
	return res;
}
void sol() {
	cin >> n >> k;
	u.clr();
	F(i, 1, n) F(j, 1, n) {
		cin >> u.a[i][j];
	} u = mpow(u, k);
	F(i, 1, n) cout << u.a[i][i] << '\n';
}
```

---

### 题解 9：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：allen2010（UID 643483）
- 发布时间：2026-02-16 13:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bxmhtd4o

算是板题了。

$n$ 很小，且题目给了一张完全图。我们可以考虑使用 Floyd 算法解决问题。不同之处在于，每次操作时，我们不能在原邻接矩阵上操作，而是要新开一个矩阵，这样才能保证我们能控制步数。

但题目给定的步数较大，如果一步一步模拟将会超时。不过，在执行 Floyd 算法时，我们的转移方程应该是这样的：$res_{k,u,v}=\min(res_{k,u,v},res_{k-1,u,w}+b_{w,v})$，其中 $res$ 是执行完 $k$ 步后的邻接矩阵，$b$ 是原邻接矩阵。根据动态规划的阶段划分，$res_{k,u,v}=\min(res_{k,u,v},res_{i,u,w}+res_{k-i,u,w})$ 也是成立的。于是我们可以对 $k$ 进行二进制拆分，然后用一个类似于矩阵快速幂的操作，将时间复杂度优化到 $O(n^3 \log k)$。

代码如下：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n;
using matrix = vector<vector<ll>>;
matrix mul(const matrix& a, const matrix& b)//实质上是Floyd
{
    matrix res(n,vector<ll>(n,1e18));
    for(int w=0;w<n;w++)
	{
        for(int u=0;u<n;u++)
		{
            if(a[u][w]==1e18) continue;
            for(int v=0;v<n;v++)
			{
                if(b[w][v]==1e18) continue;
                res[u][v]=min(res[u][v],a[u][w]+b[w][v]);
            }
        }
    }
    return res;
}

matrix qpow(matrix mat, ll k)
{
    matrix res(n,vector<ll>(n,1e18));
    for (int i=0;i<n;i++) res[i][i]=0;//初始时除节点本身外都不通
    while(k)
	{
        if(k&1) res=mul(res,mat);
        mat=mul(mat,mat);
        k>>=1;
    }
    return res;
}

int main()
{
    ll k;
    cin>>n>>k;
    matrix cost(n,vector<ll>(n));
    for(int i=0;i<n;i++)
	{
        for(int j=0;j<n;j++)
		{
            cin>>cost[i][j];
        }
    }
    matrix t=qpow(cost,k);
    for(int i=0;i<n;i++) cout<<t[i][i]<<endl;
    return 0;
}
```

---

### 题解 10：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：weilycoder（UID 818693）
- 发布时间：2026-02-16 21:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jw0nzwqf

这有 F 吗？

---

考虑一个 $N\times N$ 的矩阵，其第 $i$ 行第 $j$ 列的数表示点 $i$ 到点 $j$ 的代价．

假设第一次移动的代价矩阵为 $A$，第二次移动的代价矩阵为 $B$；若将连续进行两次移动的代价矩阵记作 $C$，则

$$
C_{i,j}=\min_{k=1}^{N}\left(A_{i,k}+B_{k,j}\right)
$$

发现这个形式很像矩阵乘法的形式．

因此定义上式为广义矩阵乘法，并约定本文中所有 $\times$ 符号均表示广义矩阵乘法．

记题目初始给定的代价矩阵为 $F$，则只需计算 $F^{k}$，这里

$$
F^{k} = \underbrace{F\times F\times\cdots\times F}_{k~\text{个}~F}
$$

广义矩阵乘法满足结合律，因此可以快速幂，复杂度 $\mathcal O\left(N^{3}\log k\right)$．

:::info[对结合率的简要说明]{open}
一般矩阵乘法定义在运算*加法*和*乘法*上，对应到广义矩阵乘法，是*取最小值*和*加法*．

熟知一般矩阵乘法的结合律依赖于*加法交换律*，*加法结合律*，*乘法结合律*，*乘法对加法的分配律*；由于取最小值和加法有类似的性质，因此广义矩阵乘法同样有结合律．

简单来说，矩阵乘法需要定义在环上．

:::info[具体证明]
假设 $A$ 为 $N\times M$ 的矩阵，$B$ 为 $M\times K$ 的矩阵，$C$ 为 $K\times L$ 的矩阵，则

$$
\begin{aligned}
  \left(ABC\right)_{i,j}
  &= \sum_{y=1}^{K}\left(AB\right)_{i,y}C_{y,j} \\
  &= \sum_{y=1}^{K}\left(\sum_{x=1}^{M}A_{i,x}B_{x,y}\right)C_{y,j} \\
  &= \sum_{y=1}^{K}\sum_{x=1}^{M}A_{i,x}B_{x,y}C_{y,j} \\
  &= \sum_{x=1}^{M}\sum_{y=1}^{K}A_{i,x}B_{x,y}C_{y,j} \\
  \left(A\left(BC\right)\right)_{i,j}
  &= \sum_{x=1}^{M}A_{i,x}\left(BC\right)_{x,j} \\
  &= \sum_{x=1}^{M}A_{i,x}\sum_{y=1}^{K}B_{x,y}C_{y,j} \\
  &= \sum_{x=1}^{M}\sum_{y=1}^{K}A_{i,x}\left(B_{x,y}C_{y,j}\right) \\
  &= \sum_{x=1}^{M}\sum_{y=1}^{K}A_{i,x}B_{x,y}C_{y,j} \\
\end{aligned}
$$

把 $\sum$ 全部换成 $\min$，并把 $\cdot$（乘法）全部换成 $+$ 后显然仍成立．

:::

[submission](https://atcoder.jp/contests/abc445/submissions/73314444).

---

### 题解 11：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：paulpao（UID 717437）
- 发布时间：2026-02-18 19:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/96lz9e7b

考场上读假 C 题没来得及开 F，遂来补发题解。

首先，我们定义 $dis_{i,j,k}$ 表示以 $i$ 为起点，$j$ 为终点，走了 $k$ 步的最短路，则我们要求的就是每个 $dis_{i,i,K}$。

然后像 Floyd 一样扫，则有 $dis_{i,j,k}=\operatorname{min}_{p=1}^n (dis_{i,p,k-1}+C_{p,j})$，这样求解是 $O(N^3K)$ 的，考虑优化。

观察到这个转移的式子很像矩阵乘法的定义，那么我们可以重定义一下矩阵乘法，将两个矩阵 $A,B$ 的乘积 $T$ 定义为 $T_{i,j}=\operatorname{min}_{p=1}^n (A_{i,p}+B_{p,j})$，则转移即为将原来的走 $k-1$ 步的答案矩阵乘上原始的代价矩阵，这样就将题目转化成了矩阵快速幂的板子。

考虑求 $C^K$ 即为答案。

Code:

```cpp
#include<iostream>
#define int long long
using namespace std;
int n,K;
int a[105][105],ans[105][105],tmp[105][105];
const int mod=1e9+7;
void mtime(int op){
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			tmp[i][j]=1e18;
		}
	}
	if(op==1){//底数矩阵 
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				for(int k=1;k<=n;k++){
					tmp[i][j]=min(a[i][k]+a[k][j],tmp[i][j]);
//					tmp[i][j]%=mod;
				}
			}
		}
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				a[i][j]=tmp[i][j];
			//	cout<<a[i][j]<<" ";
			}
		//	cout<<endl;
		}
	}
	else{
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				for(int k=1;k<=n;k++){
					tmp[i][j]=min(ans[i][k]+a[k][j],tmp[i][j]);
			//		cout<<ans[i][k]<<" "<<a[k][j]<<" "<<tmp[i][j]<<"\n";
	//				tmp[i][j]%=mod;
				}
			}
		}
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				ans[i][j]=tmp[i][j];
			//	cout<<ans[i][j]<<" ";
			}
		//	cout<<endl;
		}
	}
	
}
void ksm(){
	while(K){
		if(K%2==0){
			K/=2;
			mtime(1);
		}
		else{
			K--;
			mtime(114514);
		}
	}
}
signed main(){
	cin>>n>>K;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			cin>>a[i][j];
			
		}
	}
	//需要注意的是，本题的单位矩阵与普通矩阵乘法的不一样 
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			ans[i][j]=a[i][j];
		}
	//	cout<<endl;
	}
	K--;
	ksm();
	for(int i=1;i<=n;i++){
		cout<<ans[i][i]<<"\n";
	}
	return 0;
}
```

---

### 题解 12：题解：AT_abc445_f [ABC445F] Exactly K Steps 2

- 作者：jianghz（UID 928326）
- 发布时间：2026-02-16 12:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o23vmoxu

考虑这样一个问题：我们已知 $f_{i,j}$ 表示从 $i$ 开始，走 $k_A$ 步到 $j$ 的最段距离；$g_{i,j}$ 表示从 $i$ 开始，走 $k_B$ 步到 $j$ 的最段距离。求一个数组 $h_{i, j}$ 表示从 $i$ 开始，走 $k_A+k_B$ 步到 $j$ 的最段距离。

类似于 floyd 算法，$h_{i, j} = \min\limits_{k=1}^{n}\{f_{i, k} + g_{k, j}\}$。

定义 $\bigoplus$ 表示上述运算。

若把 $f, g, h$ 视为矩阵，上述过程很像对 $f$ 和 $g$ 做矩阵乘法。但是乘法变加法，加法变 $\min$。

同时，这个运算满足结合律，可以用矩阵快速幂计算。

回到原题，最终我们要求的就是 $c\bigoplus c \bigoplus \cdots \bigoplus c$，共 $k$ 个 $c$。

因为 $\bigoplus$ 运算满足结合律，所以可以使用矩阵快速幂实现。

---

### 题解 13：[ABC445F] Exactly K Steps 2

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-02-14 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wt7ly0zz

# 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc445_f)
## 思路
设 $c_{i,j}^k$ 表示从 $i$ 到 $j$ 经过 $k$ 条边答案最小值，所以 $c_{i,j}^1=C_{i,j}$。\
我们已知 $c_{i,j}^a$ 和 $c_{i,j}^b$，则 $\displaystyle c_{i,j}^{a+b}=\min_{k=1}^n c_{i,k}^a+c_{k,j}^b$。\
这很像矩阵快速幂，所以我们就可以使用类似的办法求出 $c_{i,j}^k$，答案为 $c_{i,i}^k$。\
时间复杂度 $\operatorname{O}(n^3 \log k)$。
## AC Code
``` cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
const int N = 110;
struct Mat
{
	vector<vector<int> > v;
	int n,m;
	Mat() { }
	Mat(int N) { init(N); }
	Mat(int N,int M) { init(N,M); }
	inline void init(int N,int M)
	{
		n = N; m = M; v.resize(n + 1);
		for(int i = 1;i <= n;i++)	v[i].resize(m + 1);
	}
	inline void init(int N)
	{
		init(N,N);
		for(int i = 1;i <= n;i++)	v[i][i] = 1;
	}
	inline void init(vector<int> arr)
	{
		for(int i = 1;i <= n;i++)
			for(int j = 1;j <= m;j++)
				v[i][j] = arr[m * (i - 1) + j - 1];
	}
	inline vector<int>& operator [] (int x) { return v[x]; }
};
const int inf = 2e18;
Mat operator * (Mat a,Mat b)
{
	Mat c(a.n,b.m);
	for(int i = 1;i <= a.n;i++)
		for(int j = 1;j <= b.m;j++)
			c[i][j] = inf;
	for(int i = 1;i <= a.n;i++)
		for(int k = 1;k <= a.m;k++)
		{
			if(a[i][k] == inf)	continue;
			for(int j = 1;j <= b.m;j++)
			{
				if(b[k][j] == inf)	continue;
				int val = a[i][k] + b[k][j];
				c[i][j] = min(c[i][j],val);
			}
		}
	return c;
}
Mat power(Mat a,int b)
{
	Mat ans(a.n);
	for(int i = 1;i <= a.n;i++)
		for(int j = 1;j <= a.n;j++)
			ans[i][j] = inf;
	for(int i = 1;i <= a.n;i++)	ans[i][i] = 0;
	while(b)
	{
		if(b & 1)	ans = ans * a;
		b >>= 1; a = a * a;
	}
	return ans;
}
signed main()
{
	int n = read(),k = read();
	Mat a(n,n);
	for(int i = 1;i <= n;i++)
		for(int j = 1;j <= n;j++)
			a[i][j] = read();
	a = power(a,k);
	for(int i = 1;i <= n;i++)	writeln(a[i][i]);
    return 0;
}
```
[Atcoder提交记录](https://atcoder.jp/contests/abc445/submissions/73317200)

---

