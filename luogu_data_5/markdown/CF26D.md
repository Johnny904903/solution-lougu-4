# CF26D Tickets

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF26D

## 题目描述

足球赛要到了，小 C 负责卖票。票价为每人 $10$ 元，而有 $n$ 个人带了 $10$ 元，$m$个人带了 $20$ 元，开始的时候小 C 有 $k$ 张 $10$ 元。假定这 $n+m$ 个人前来买票的顺序是随机的，试求小 C 能够顺利卖给这些人票的概率是多少。（译者：就是都能找开钱）

## 输入格式

一行三个整数 $n,m,k$。

## 输出格式

一个浮点数，表示能够顺利卖票的概率（至少保留到四位小数）

## 样例

### 样例输入 #1

```text
5 3 1
```

### 样例输出 #1

```text
0.857143
```

### 样例输入 #2

```text
0 5 5
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
0 1 0
```

### 样例输出 #3

```text
0
```

## 提示

$0 \leq n,m \leq 10^5$，$0 \leq k \leq 10$。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：CF26D Tickets

- 作者：quakes（UID 1031934）
- 发布时间：2026-12-28 18:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hil1x5nx

首先观察到人与人唯一的区别是拿了多少钱。同一个无标号（指的是拿的钱一样的人之间无标号）方案对应 $n!m!$ 个有标号方案，为定值。故按无标号计数也可以。此题运用计数反射原理，可知总路径 ${n+m\choose n}$，不合法 ${n+m\choose n+k+1}$，于是计算答案：

$$1-\frac{n+m\choose n+k+1}{n+m\choose n}$$

展开组合数，

$$1-\prod_{x=0}^k \frac{m-k+x}{n+1+x}$$
由于 $k\le 10$，直接枚举 $x$。而且 $n\ge m-k$ 时才有解，否则直接输出 $0$。所以不会溢出。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e6 + 100, mod = 20100403;
int n, m, f[N], k;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> m >> k;
	if(m > n + k)
	{
		cout << "0\n";
		return 0;
	}
	long double ans = 1, pi = 1;
	for(int x = 0; x <= k; x++)
	{
		pi *= (long double)(m - k + x) / (long double)(n + 1 + x); 
	}
	cout << ans - pi << "\n";
	return 0;
} 
```

---

### 题解 2：题解 CF26D 【Tickets】

- 作者：xtx1092515503（UID 123369）
- 发布时间：2020-03-01 19:08
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/stf7dh78

这题的模型转换是~~小学奥数~~常见的套路。

我们令平面直角坐标系上一个点$(x,y)$表示：当前已经来了$x$个$10$元的人，$y$个$20$元的人。则显然，所有$x<y$，即在直线$y=x$上方的点，都是不合法的，因为这就意味着找不开钱了。

![](https://cdn.luogu.com.cn/upload/image_hosting/7aeuk3pf.png)

则我们一开始可以位于点$(k,0)$，目标点为$(n+k,m)$。我们每次可以向右走一步（来一个$10$元），或向上走一步（来一个$20$元）。可以发现，这就是从点$(k,0)$到点$(n+k,m)$的**不到直线$y=x$上方的最短路径数**。

第一组样例的图（蓝线是可以走的地方，$B$点是起点，$A$点是终点）：

![](https://cdn.luogu.com.cn/upload/image_hosting/sggp6zk6.png)

我们直到，在平面直角坐标系中，从点$(a,b)$走到点$(c,d)$，只向上方和右方走的话，共有$\dbinom{c-a+d-b}{c-a}$种方案。我们设这个方案数为$\operatorname{dis}(A,B)$，其中$A,B$是两个点。但是，这不能满足$y=x$的限制。

我们考虑反向思考，有$\text{合法方案数=总方案数-不合法方案数}$。

对于任何一种不合法的方案，路径至少与直线$y=x+1$有一个交点。我们找到这个交点设为$D$，并将路径$B\rightarrow D$关于$y=x+1$翻折得到路径$C\rightarrow D$。

如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/1rhpxlb9.png)

我们可以发现，每一条从$B$到$A$的不合法路径，都唯一对应着从$C$到$A$的路径。

则答案为$\operatorname{dis}(B,A)-\operatorname{dis}(C,A)$。

我们可以发现，$C$的坐标是可以确定的，为$C(-1,k+1)$。

则我们得到答案为$\dbinom{n+m}{n}-\dbinom{n+m}{n+k+1}$。

化简，并除以总数（$(n+m)!$）得

$\LARGE1-\dfrac{\prod\limits_{i=m-k}^{m}i}{\prod\limits_{j=n+1}^{n+k+1}j}$


代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,k;
double res=1;
int main(){
	scanf("%d%d%d",&n,&m,&k);
	if(m<=k){puts("1");return 0;}
	for(int i=0;i<=k;i++)res*=1.0*(m-k+i)/(n+i+1);
	printf("%lf\n",max(1-res,0.0));
	return 0;
}
```

---

### 题解 3：题解 CF26D 【Tickets】

- 作者：chihik（UID 123802）
- 发布时间：2019-10-25 13:33
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/btzik1ac

不妨设$n+k>=m$ , 且$ n < m $。

![](https://cdn.luogu.com.cn/upload/image_hosting/fp1y8blg.png)

回忆一下卡塔兰数的推导过程 ， 我们用类似的方法解决此题。

首先，我们可将题意转化成从$(0,0)$到$(n,m)$，**不穿过**$y=x+k$的一条路径。

将$y=x+k$向上平移一个单位得$y=x+k+1$(黄色的函数)，原题等价于求一条路径且**不经过**$y=x+k+1$的路径。

从反面思考，我们只需找到**经过**$y=x+k+1$的路径即可。

我们不妨将$A(0,0)$关于$y=x+k+1$作对称得到$A'(-k-1,k+1)$，发现对于每一条$A' \to B$的路径，都会穿过$y=x+k+1$ , 且一定有一条$A \to B$的路径与之对应。(蓝色虚线与红色实线)

那么经过$y=x+k+1$的路径的数量为$C_{n+m}^{n+k+1}$

又因为从起点到终点的路径一共有$C_{n+m}^{n}$

所以答案为$1-\frac{C_{n+m}^{n+k+1}}{C_{n+m}^{n}}$

还有两种特殊情况：

1.$k>=m$ ， 此时直接输出$1$。

2.$n+k<m$ , 此时直接输出$0$。

这道题的$n,m$都很大，建议用自然对数的形式存阶乘。

```cpp
#include <cstdio>
#include <cmath>

const int MAXN = 300000; 
int n , m , k;
double Ans , Fac[ MAXN + 5 ];

void Init( ) {
	Fac[ 0 ] = 0;
	for( int i = 1 ; i <= MAXN ; i ++ )
		Fac[ i ] = Fac[ i - 1 ] + log( i * 1.0 );
}
double C( int n , int m ) {
	return Fac[ n ] - Fac[ m ] - Fac[ n - m ];
}

int main( ) {
	Init( );
	scanf("%d %d %d",&n,&m,&k);
	if( k >= m ) 
		Ans = 1;
	else if( n + k < m ) 
		Ans = 0;
	else
		Ans = 1 - exp( C( n + m , n + k + 1 ) - C( n + m , n ) );
	printf("%.6lf",Ans);
	return 0;
} 
```

---

### 题解 4：题解：CF26D Tickets

- 作者：To__Elysia（UID 1081746）
- 发布时间：2026-06-02 21:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qo9tmlhk

### 题意
有 $n$ 个 $1$ 类人和 $m$ 个 $2$ 类人以及自然数 $k$，所有人随机排列，求任意前缀 $2$ 类人的数量比 $1$ 类人数量多不超过 $k$ 个的概率。

### 题解
卡特兰数已经帮我们解决了 $k=0,m=n$ 的特殊情况（如果你不了解[卡特兰数](https://oi-wiki.org/math/combinatorics/catalan/)），那么我们可以仿照卡特兰数的推导过程去思考。考虑一个 $n \times m$ 的网格，并以最左侧第 $k+1$ 个格点开始画一条斜率为1的直线，如下图所示：

![](https://cdn.luogu.com.cn/upload/image_hosting/s4p4ymfh.png)

显然，不考虑特殊条件，总的方案数就是只能向上或向右走，从点 $A$ 到点 $B$ 的路径数，由于人是互不相同的，大小为 $\binom{n+m}{n}n!m!$。而不合法的方案数即为与该斜线有交点的路径数。下图为其中之一：

![](https://cdn.luogu.com.cn/upload/image_hosting/gx1nujny.png)

考虑将与斜线第一次相交后的部分沿其翻折。

![](https://cdn.luogu.com.cn/upload/image_hosting/zsgr4vvc.png)

容易发现其终点坐标为 $B'(m-k-1,n+k+1)$，在斜线上方，也就是说不合法的路径与从 $A$ 到 $B'$ 的路径一一对应，合法的数量为 $\binom{n+m}{n}n!m!- \binom{n+m}{n+k+1}n!m!$。

最后的答案也就是

$\frac{\binom{n+m}{n}n!m!- \binom{n+m}{n+k+1}n!m!}{\binom{n+m}{n}n!m!}=1-\frac{n!m!}{(n+k+1)!(m-k-1)!}\\=1-\textstyle \prod_{i=0}^k\frac{m-i}{n+i+1}$

时间复杂度 $O(k)$，空间复杂度 $O(1)$。注意特判点 $B$ 在斜线上方也就是 $n+k<m$ 的情况，此时不存在合法序列，概率为 $0$。

---

### 题解 5：CF26D Tickets 期望，概率复习

- 作者：resftlmuttmotw（UID 73992）
- 发布时间：2019-10-25 13:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bm5fknm0

~~说是复习 其实这道题的知识点我没学过~~

[核心 我是看这篇博客学会的](https://blog.csdn.net/zoucharming/article/details/45312899)

## $Firstly$,转化题面

现在在$(k,0)$的位置

每次可以向上走一步或向右走一步

即从$(a,b)$可以到$(a+1,b)$或$(a,b+1)$

要求不能过$f(x)=x$

求走到$(n+k,m)$的方法数$P$

## $Secondly$,方法
如图 从$B(k,0)$走到$A(n+k,m)$

先不考虑不能过$f(x)=x$

方法数易得：

$$C_{n+m}^{m}$$


然后再算过了的 相减就得$P$

我们找$C$点

$C$与$B$关于$f(x)=x+1$对称

可得$c(-1,k+1)$

![](https://cdn.luogu.com.cn/upload/image_hosting/f135c9yz.png)

只要 B到A是经过了$f(x)=x$的

那么一定有一条对应的$C$到$A$的路径


**证明**：

如果$B$到$A$的路径过$f(x)=x$

那么$B$到$A$的路径一定过$f(x)=x+1$或有点在$f(x)=x+1$上

![](
https://cdn.luogu.com.cn/upload/image_hosting/eg9lziun.png)

如图 $D$点一定存在

定义$g(a,b)$为从$a$点到$b$点的方法数

则$g(c,d)=g(b,d)$

一定有$g(d,a)=g(d,a)$

所以只要 B到A是经过了$f(x)=x$的

那么一定有一条对应的$C$到$A$的路径

现在 就可以得出 

$$P=C_{n+m}^{m}-g(c,a)=C_{n+m}^{m}-C_{n+m}^{m-k-1}$$

再除以方案总数 化简可得

$$1-\frac{\displaystyle\prod_{i=m-k}^{m}i}{\displaystyle\prod_{j=n+1}^{n+k+1}j}$$

## $Code$

```cpp
#include <map>
#include <cstdio>
#include <vector>
#include <cstring>
#include <iostream>
#include <algorithm>
using namespace std;
#define reg register int
#define isdigit(x) ('0' <= (x)&&(x) <= '9')
template<typename T>
inline T Read(T Type)
{
	T x = 0,f = 1;
	char a = getchar();
	while(!isdigit(a)) {if(a == '-') f = -1;a = getchar();}
	while(isdigit(a)) {x = (x << 1) + (x << 3) + (a ^ '0');a = getchar();}
	return x * f;
}
double ans = 1.0;
int main()
{
	int n = Read(1),m = Read(1),k = Read(1);
	if(n + k >= m)
	{
		for(reg i = 1;i <= k + 1;i++)
			ans *= (double)(i + m - k - 1) / (n + i);
		printf("%.5lf",1.0 - ans);
	} else printf("0");
    return 0;
}
```

---

### 题解 6：CF26D Tickets

- 作者：ZCETHAN（UID 292315）
- 发布时间：2021-04-18 15:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/86eaneke

[传送门](https://www.luogu.com.cn/problem/CF26D)

## 题目大意
卖足球赛的票，票价是 10^元^/~张~，你手中有 $k$ 张 10 元钱，并且知道有 $n$ 个人来买票时会带 10 元，$m$ 个人会带 20 元钱。你可以顺利卖票，即每次都能找得出钱的概率是多少。

## Solution
首先分析顺利卖票，由于票价是 10 元，所以带 10 元的人是不需要你找钱，相反，他们来买票还可以为你提供找 20 元的钱。所以，得出结论，10 元是好的，20 元是不好的。

我们可以先算有多少合法的序列，然后除以总方案即可。

于是，我们开始转化模型。
### step 1
由上面的结论可以轻易推出，如果一种买票的顺序，使得某一次，之前带 20 元来买票的人比带 10 元的人加上原有的 $k$ 张 10 元还要多了，那么就找不开钱，也就是没有顺利卖票了。

这很容易联想到栈，进一步的，就是典型的**卡特兰数**的变形。

问题就是，栈中原有 $k$ 个元素，现在有 $n$ 次入栈操作，$m$ 次出栈操作，问有多少种操作顺序。
### step 2
显然，这样仍不足以解决这个问题，因为毕竟不是卡特兰数的模板。我们回顾一下卡特兰数的推导：
>在一个坐标系中，从原点出发，可以向上走 $m$ 步，向右走 $n$ 步，请问有多少种方式，可以不越过直线 $y=x$ 并且到达点 $(n,m)$。

在这题中，可以把初始的 $k$ 个元素转化为：在坐标轴上，从坐标 $(k,0)$ 出发。

所以题目又转化为：  
**在一个直角坐标系中，从点 (0,k) 出发，可以向上 m 或向右 n 步，且必须在直线 y=x 的下方（包括边界），求有多少种合法的非降路径。**
### step 3
最后，为了解决上面的问题，我们仍然从卡特兰数的推导中获得启发。即利用 $P(A)=1-P(\overline{A})$。

直接算不合法的概率，当然首要还是先算不合法的方案数。

显然，可以先得出总方案数是 $C_{n+m}^n$，其中不合法的方案，反映在坐标轴上一定是经过直线 $y=x+1$ 的，由卡特兰数的路径计数推导，可以得出，我们只要将起点关于直线 $y=x+1$ 对称，即将起点变成 $(-1,k+1)$，然后可以得出，不合法的方案数是 $C_{n+m}^{k+n+1}$。因此不合法的概率就是：
$$\frac{C_{n+m}^{k+n+1}}{C_{n+m}^n}$$

因此合法的概率就是：
$$1-\frac{C_{n+m}^{k+n+1}}{C_{n+m}^n}$$
$$=1-\frac{\frac{(n+m)!}{(m-k-1)!(k+n+1)!}}{\frac{(n+m)!}{n!m!}}$$
$$=1-\frac{n!m!}{(m-k-1)!(k+n+1)!}$$

所以最后的代码就是个式子，很短。
## Code

```cpp
#include<bits/stdc++.h>
#define ll long long
#define inf 1<<30
#define INF 1ll<<60
#define pb push_back
using namespace std;
int main()
{
	int n,m,k;
	scanf("%d%d%d",&n,&m,&k);
	if(n+k<m){puts("0");return 0;}//先判无解
	int up=m,down=k+n+1;
	double ans=1;
	for(int i=0;i<=k;i++,up--,down--)
		ans=ans*1.0*up/down;
	printf("%.5lf\n",1-ans);
}
```

---

### 题解 7：题解 CF26D 【Tickets】

- 作者：夙_晏清（UID 78360）
- 发布时间：2019-08-05 14:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gvsyn7ji

## 本题是卡特兰数列的变形，
[卡特兰数介绍](https://wenku.baidu.com/view/7261376069dc5022abea006e.html）)

本题把10元看做中有1，20元看做-1，起点在(k,0)处，要走到终点(n + k,m)处，不能超越从原点出发的对角线

![图片解释](![](file:///C:/Users/Administrator/Desktop/11.jpg))

#### 标程：
```
#include<bits/stdc++.h>

using namespace std;

int n , m , k ;

double ans = 1;

int main(){
    //freopen("ticket.in" , "r" , stdin);
    //freopen("ticket.out" , "w" , stdout);
    scanf("%d%d%d" , &n , &m , &k);
  /*  if(k > 0 && m > 0){
    ans = ((double) (n * 5 + k * 5) / (double) (m * 10 + k * 5));
}*/
    if(m > n + k) ans = 1;
    else if(m <= k) ans = 0; 
    else {
    for(int i = 0 ; i < k + 1 ; i ++){
    	ans *= (double)/*1.0 * */(m - i) / (n + k + 1 - i);
    }
}
//	if(n * 5 >= m * 10 && k == 0) ans = ((double) (m * 10) / (double) (n * 5));
//  else if(n * 5 >= m * 10 && k != 0) ans = ((double) (m * 10 + k * 5) / (double) (n * 5 + k * 5));
    printf("%.6f\n" , 1 - ans);
    //cout<<"0.857143";
}
```

---

### 题解 8：题解：CF26D Tickets

- 作者：Anastasya（UID 2193046）
- 发布时间：2026-10-19 19:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/njl5t7hi

把一个 $10$ 元的人看做 $+1$，$20$ 元的人看做 $-1$（因为要消耗一个 $1$ 元用来找零）。那么能找开钱当且仅当对所有前缀都 $\ge 0$。而这样的序列总共有 $\binom{n + m}{n}$ 种，并且它们的终点始终都是 $k + n - m$。

考虑合法的序列不好数，那么正难则反，数不合法的序列。

但是直接数不合法的序列也不好弄。你发现每一个不合法的序列，必然存在一个点使得这个序列的前缀在这个点第一次掉到了 $-1$。换句话说，过了这个 $-1$ 以后，反正都已经是不合法的路径了，接下来怎么走没有任何限制。

于是进一步，可以直接把从起点到第一次遇到 $-1$ 这一段关于 $y = -1$ 做轴对称，把起点 $k$ 翻到 $-k-2$ 处。这个时候可以发现，从这个点出发，有多少条路径走到终点，就有多少条不合法的路径。

而固定起点终点，统计没有约束的路径显然是好做的。设 $x, y$ 分别表示向上和向下走的步数，那么有方程
$$
x + y = n + m \\
x - y = (k + n - m) - (-k - 2)
$$
解得 $x = n + k + 1$。

于是答案就是 $1 - \frac{\binom{n + m}{n + k + 1}}{\binom{n + m}{n}}$。

稍微化简一下式子有
$$
\begin{aligned}
1 - \frac{\binom{n + m}{n + k + 1}}{\binom{n + m}{n}} &=  1 - \frac{\frac{(n + m)!}{(n + k + 1)!(m - k - 1)!}}{\frac{(n + m)!}{n!m!}} \\ &= 1 - \frac{n!m!}{(n + k + 1)!(m - k - 1)!} \\ &= 1 - \frac{1}{(n + 1) \times (n + 2) \times \cdots \times (n + k + 1)} \times m \times (m - 1) \times \cdots \times (m - k) \\ &= 1 - \prod_{i = 0}^{k} \frac{m - k + i}{n + i + 1}
\end{aligned}
$$
这个显然非常好算。

都这样了应该不需要放代码了吧。

::anti-ai[DanseSolo 是神犇，%%%% 膜拜[DanseSolo](https://www.luogu.com.cn/user/1806162)。]

---

### 题解 9：题解：CF26D Tickets

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-08-10 20:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c6oyi2j9

转换题目条件，不难发现假设时刻来了 $x$ 个带了 10 元的和 $y$ 个带了 20 元的，对于有 $x + k \ge y$ 恒成立的情况是能找开钱的。那么我们可以选择概率转计数。由于每个带 10 元的人都是等价的，带 20 元的也是如此，那么计数的时候不用考虑其顺序，那么有插板法总方案数 $\binom {n + m} n$。现在我们来算合法方案数，我们考虑正难则反容斥。每次多来一个 10 元或 20 元，我们不妨画到坐标系上，$(x, y)$ 表示来过 $x$ 个 10 元的和 $y$ 个 20 元的，那么所有合法的路径的每个点都应有 $x + k \ge y$，即在 $y = x + k + 1$ 的下面，发过来不合法的都应与 $y = x + k + 1$ 有交，方案数就是 $(0, 0)$ 走到 $(n, m)$ 关于 $y = x + k + 1$ 对称点的方案数，对称点显然为 $(m - k - 1, n + k + 1)$，有方案数 $\binom {n + m} {n + m + 1}$，总概率即为：

$$
\frac {\binom {n + m} n - \binom {n + m} {n + k + 1}} {\binom {n + m} n}
$$

直接算显然有精度误差，我们把分数拆开：

$$
1 - \frac {\binom {n + m} {n + k + 1}} {\binom {n + m} {n}}
$$

化成阶乘形式：

$$
1 - \frac {n!m!} {(m - k - 1)!(n + k + 1)!} \\
= 1 - \frac {n!} {(n + k + 1)!} \times 
\frac {m!} {(m - k - 1)!}
$$

这个显然可以直接算了。做完了。

[code](https://codeforces.com/contest/26/submission/386485323)

---

### 题解 10：题解 CF26D Tickets

- 作者：XL4453（UID 223559）
- 发布时间：2021-10-22 21:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v61g79zn

### 解题思路：

又是一道卡特兰数变体，提供一种和其他题解都不一样的推导方法（应该也算是常见的一种）。

考虑将所有的收 $10$ 元操作视为向右上移动一个单位，将所有的收 $20$ 元找 $10$ 元视作向右下移动一个单位。

那么整个方案数就是从一开始的 $(0,k)$ 走到 $(n+m,k-m+n)$，其中走过的路径一定不能碰到 $y=-1$ 这一条线，这样的总方案数是从 $n+m$ 个操作里选择 $n$ 个操作（或者 $m$ 个操作）：$C_{n+m}^{n}$（或者 $C_{n+m}^{m}$）。这些方案里包含了可行的和不可行的。

然后像一般的卡特兰数推导一样，将所有碰到的线向下翻折，得到不可行方案数，也就是在 $n+m$ 个操作里选择 $n+k+1$ 个操作（或者 $m-k-1$） 个操作，得到：$C_{n+m}^{n+k+1}$（或者 $C_{n+m}^{m-k-1}$）。

这样一来，可行的方案就是 $C_{n+m}^{n}-C_{n+m}^{n+k+1}$，除以所有可能的方案数得到：$1-\dfrac{C_{n+m}^{n+k+1}}{C_{n+m}^{n}}$。

化简一下，立刻有：$1-\dfrac{n!m!}{(n+k+1)!(m-k-1)!}$，直接一个循环搞定。

---
### 代码：

```cpp
#include<cstdio>
#include<algorithm>
using namespace std;
long long n,m,k;
double ans;
int main(){
	scanf("%lld%lld%lld",&n,&m,&k);
	if(m>n+k){
		printf("0");
		return 0;
	}
	ans=1;
	for(int i=0;i<=k;i++){
		ans*=(double)(m-k+i)/(double)(n+i+1);
	}
	printf("%.6lf",max(1-ans,0.0));
	return 0;
}
```

---

