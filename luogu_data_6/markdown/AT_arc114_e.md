# AT_arc114_e [ARC114E] Paper Cutting 2

- 难度：省选/NOI−（difficulty=6）
- 标签：概率论, 逆元
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc114_e

## 题目描述

有一张被划分为 $H \times W$ 个格子的矩形纸，其中恰好有 $2$ 个格子被涂成黑色，其余部分为白色。用 $(i, j)$ 表示第 $i$ 行第 $j$ 列的格子，黑色格子分别位于 $(h_1, w_1)$ 和 $(h_2, w_2)$。

maroon 君将对这张纸反复进行如下操作：

- 当前纸张为 $h \times w$ 的格子时，沿着格子边界且与纸张边平行的直线可以画出 $(h-1)$ 条横线和 $(w-1)$ 条竖线。从这些直线中等概率随机选择一条，并沿该直线将纸张切成两张。此时，
  - 如果两个黑色格子仍在同一张纸上，则丢弃另一张纸，继续操作；
  - 否则，操作结束。

请你求出 maroon 君在操作结束前切纸的次数的期望值，并对 $998244353$ 取模输出。

## 输入格式

输入为一行，包含六个整数：

> $H$ $W$ $h_1$ $w_1$ $h_2$ $w_2$

## 输出格式

输出一个整数，表示 maroon 君在操作结束前切纸的次数的期望值对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
2 3
2 2 1 1
```

### 样例输出 #1

```text
332748119
```

### 样例输入 #2

```text
1 5
1 2 1 3
```

### 样例输出 #2

```text
332748120
```

### 样例输入 #3

```text
2 1
2 1 1 1
```

### 样例输出 #3

```text
1
```

### 样例输入 #4

```text
10 10
3 4 5 6
```

### 样例输出 #4

```text
831078040
```

## 提示

### 注释

可以证明，所求的期望值一定是有理数。在本题的约束下，将其表示为最简分数 $\frac{P}{Q}$ 时，$Q \not\equiv 0 \pmod{998244353}$ 也成立。因此，存在唯一的整数 $R$ 满足 $R \times Q \equiv P \pmod{998244353},\ 0 \leq R < 998244353$。请输出该 $R$。

### 约束条件

- $1 \leq H, W \leq 10^5$
- $H \times W \geq 2$
- $1 \leq h_1, h_2 \leq H$
- $1 \leq w_1, w_2 \leq W$
- $(h_1, w_1) \neq (h_2, w_2)$
- 所有输入均为整数

### 样例解释 1

第一次切割时，有 $2/3$ 的概率操作结束。剩下的 $1/3$ 情况下，第二次切割操作才会结束。因此，切纸次数的期望值为 $1 \times 2/3 + 2 \times 1/3 = 4/3$。

### 样例解释 3

操作一定会在第一次切割时结束。

由 ChatGPT 4.1 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：「解题报告」[ARC114E] Paper Cutting 2

- 作者：APJifengc（UID 279652）
- 发布时间：2023-05-29 21:43
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/ew9tmv5a

首先第一件事，发现从现有的线段里选一个隔开这个东西太丑了。我们考虑转化一下题意。我们仍然在原矩形上划线，但是划完线后并不割开，而是一直在原矩形上操作。可以发现，这个操作是和原来的操作是等价的，因为我们可以看做是每次选了一条线，如果这个线已经不在当前矩形上了就重新选一个，容易发现这个操作的选中每一条线的概率是和原来相等的。

同时，发现原问题的操作次数等价于这个矩形**缩小了多少次**，那么根据期望的线性性，我们可以将期望拆为**对于每一条线，矩形的边界在某一时刻变为这一条线的概率之和**。

那么我们枚举每一条线，然后考虑选中它的概率。设上下左右分别有 $u, d, l, r$ 条可以选的线，总线段数为 $s$。假设我们枚举的是左边的第 $i$ 条线，那么不难发现每次选中其它线的概率为 $\dfrac{u+d+r+i-1}{s}$。那么某一时刻选中这条线的概率就是 $\displaystyle \sum_{j=0}^{\infty} \left(\dfrac{u+d+r+i-1}{s}\right)^j \frac{1}{s} = \frac{1}{s-(u+d+r+i-1)}$。直接对这个东西求和即可，复杂度 $O(n \log n)$ 或 $O(n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int P = 998244353;
int h, w;
int h1, h2, w1, w2;
int l, r, u, d, s;
int qpow(int a, int b) {
    int ans = 1;
    while (b) {
        if (b & 1) ans = 1ll * ans * a % P;
        a = 1ll * a * a % P;
        b >>= 1;
    }
    return ans;
}
int main() {
    scanf("%d%d%d%d%d%d", &h, &w, &h1, &w1, &h2, &w2);
    l = min(h1, h2) - 1;
    r = h - max(h1, h2);
    u = min(w1, w2) - 1;
    d = w - max(w1, w2);
    s = h + w - 2;
    int ans = 1;
    for (int i = 1; i <= l; i++) {
        ans = (ans + qpow(s - r - u - d - i + 1, P - 2)) % P;
    }
    for (int i = 1; i <= r; i++) {
        ans = (ans + qpow(s - l - u - d - i + 1, P - 2)) % P;
    }
    for (int i = 1; i <= u; i++) {
        ans = (ans + qpow(s - r - l - d - i + 1, P - 2)) % P;
    }
    for (int i = 1; i <= d; i++) {
        ans = (ans + qpow(s - r - u - l - i + 1, P - 2)) % P;
    }
    printf("%d\n", ans);
    return 0;
}
```

---

### 题解 2：ARC114E题解

- 作者：LinkWish（UID 408180）
- 发布时间：2022-12-03 19:36
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/aj61n54r

发现直接算每种情况算感觉比较不可做，所以考虑对于每一条竖着的和横着的线算单独的贡献。

一条线在操作序列中只有两种情况：被选与不被选，所以它对期望的贡献即为它被选中的概率。

一条线可以被选中的条件是：

1.在 $h_1,h_2$ 之间的任意一条横线没有被选过。

2.在 $w_1,w_2$ 之间的任意一条竖线没有被选过。

3.如图所示：

如果这是一条竖线，如果它在黄色区域内，则不造成贡献，最后再对答案加一；否则比他靠近黄色区域的线都不能被选过。横线同理，只不过倒过来了而已。
设不能在一条线之前被选走的线的个数为 $x$，则这条线的贡献即为 $\frac{1}{x}$。
![](https://cdn.luogu.com.cn/upload/image_hosting/bozpz0d3.png)

程序只给出主体部分，主要是前面一部分的模板有一些影响观感，而且给出主体已经能够辅助理解。
```cpp
//Linkwish's code
const int mod=998244353;
int n,m;
inline int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=x*res%mod;
		x=x*x%mod;
		y>>=1;
	}
	return res;
}
signed main(){
	read(n),read(m);
	int x,y,_x,_y;
	read(x),read(y),read(_x),read(_y);
	int ans=0,l=max(x,_x)-min(x,_x)+max(y,_y)-min(y,_y);
	for(int i=1;i<n;i++){
		if(i<min(x,_x))ans=(ans+qpow(min(x,_x)-i+l,mod-2))%mod;
		else if(i>=max(x,_x))ans=(ans+qpow(i-max(x,_x)+1+l,mod-2))%mod;
	}
	for(int i=1;i<m;i++){
		if(i<min(y,_y))ans=(ans+qpow(min(y,_y)-i+l,mod-2))%mod;
		else if(i>=max(y,_y))ans=(ans+qpow(i-max(y,_y)+1+l,mod-2))%mod;
	}
	writeln((ans+1)%mod);
	return 0;
}
```

---

### 题解 3：ARC114E Paper Cutting 2 题解

- 作者：fangzichang（UID 678087）
- 发布时间：2024-09-05 14:57
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ouvu3h98

和题比唐氏系列！所以我咋这都能写挂。  

---
给出一个我觉得简单的思考方法。  
注意到整个过程中有 $(h+w-2)$ 条线可能被切到，其中 $cnt=(|x_1-x_2|+|y_1-y_2|)$ 条线切割后两个黑色点会分开，游戏结束。  
根据期望的线性性，最终切的刀数的期望，就等于网格内部每条线被切到的概率的和。按照算贡献的思路理解也行。  

考虑对每条线计算它被切到的概率。  
考虑所有的可能到达的状态，对于每条线 $x$ 分别考虑，将所有状态分成两类：一类状态中 $x$ 还可能被切到，二类状态中 $x$ 处在边缘或已经被去掉了，并且钦定所有的结束状态属于第二类。  
显然初始状态对于任意 $x$ 属于一类状态，且二类状态不可能变回一类状态。因为任意合法的切割方案都以二类状态结束，所以切割过程中必然存在一步使这条线的状态变化；其他操作对这条线没有任何影响。  
考虑这一步可能是怎样的：可能是切完游戏就结束了，根据前面的推论知道有 $cnt$ 种方案；可能是切到了 $x$，有 $1$ 种方案；可能是切完之后 $x$ 被去掉了，如果你没有一眼数出来，不妨画个图。  
![](https://cdn.luogu.com.cn/upload/image_hosting/n6x4u366.png)  
红线是 $x$，绿线是切了会导致 $x$ 被去掉的线。  
可以发现，以两个黑点为顶点画一个矩形，则矩形四个方向上的线分别独立，计算时数一下这个方向上在 $x$ 之前的线数量即可。假设有 $i$ 条这样的线，那么 $x$ 被切到的概率就是 $\frac{1}{cnt+i+1}$。  

代码 be like：  
```cpp
int n,m,x,y,a,b,ct;
int q_pow(int a,int b=mod-2){int res=1;for(;b;b>>=1,a=a*1ll*a%mod)if(b&1)res=res*1ll*a%mod;return res;}
int calc(int a,int b,int c,int d){
	int res=1;
	for(int i=0;i<max({a,b,c,d});i++)
		res=(res+q_pow(i+ct+1)*1ll*((i<a)+(i<b)+(i<c)+(i<d)))%mod;
	return res;
}
int main(){
	cin(n,m,x,y,a,b),ct=abs(x-a)+abs(y-b),
	print(calc(n-max(x,a),min(x,a)-1,m-max(y,b),min(y,b)-1)),putchar(endl);
	return 0;
}
```

---

### 题解 4：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：Purslane（UID 120947）
- 发布时间：2025-01-13 09:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/mpv0mj28

# Solution

下文设矩形规模是 $n \times m$。显然一共有 $n+m-2$ 条线。

**我们可以将问题等效为：将这 $n+m-2$ 随机排列，按顺序枚举，判断是否能切割，能切就切，求期望切割次数**。

对于能将 $(x_1,y_1)$ 和 $(x_2,y_2)$ 分开的线段，显然最多被操作一次。对于其他线段，相当于给出了**如果它排在另外 $k$ 条线之后就能产生贡献**，其概率为 $\frac{1}{k+1}$。

直接累加求和即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define ffor(i,a,b) for(int i=(a);i<=(b);i++)
#define roff(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int MOD=998244353;
int n,m,x,y,xx,yy,ans=1; 
int qpow(int base,int p) {
	int ans=1;
	while(p) {
		if(p&1) ans=ans*base%MOD;
		base=base*base%MOD,p>>=1;
	}
	return ans;
}
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>m>>x>>y>>xx>>yy;
	int ot=abs(x-xx)+abs(y-yy);
	ffor(i,1,min(x,xx)-1) ans=(ans+qpow(ot+i,MOD-2))%MOD;
	ffor(i,1,n-max(x,xx)) ans=(ans+qpow(ot+i,MOD-2))%MOD;
	ffor(i,1,min(y,yy)-1) ans=(ans+qpow(ot+i,MOD-2))%MOD;
	ffor(i,1,m-max(y,yy)) ans=(ans+qpow(ot+i,MOD-2))%MOD;
	cout<<ans;
	return 0;
}
```

---

### 题解 5：Solution：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-01-11 11:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3xs1qori

题目的过程等价于：

> 等概率随机一个 $H+W-2$ 条网格线的排列。从前往后遍历每条网格线，如果能剪当前的网格线就剪。

考虑每次操作不只从合法的网格线中选取，而是从所有网格线中等概率选取。如果选到的不合法就不算贡献重新选。同时维护一个序列，如果当前选到的格线没有在序列中出现过就将其加到序列的末端，即使这条格线不合法。容易发现这个过程与原问题等价，而序列每次增加的格线都是在剩下的格线中等概率选取的，所以每个排列是等概率的。

于是对于某条格线，如果除了自己，还有 $a$ 条格线使得割了它们中的任意一个就不可能再割自己了，那么这条格线在排列中一定要在这 $a$ 条格线的前面才会有贡献，概率为 $\frac 1{a+1}$。将每条格线被割的概率加起来就是答案。

---

### 题解 6：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：Eric998（UID 678534）
- 发布时间：2026-03-26 16:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k451l41n

被自己的菜深刻震惊了。

先将答案转化为每条线被切的概率。然后发现对于一条特定的线，它能被切当且仅当它比 会导致游戏结束的线 和 会导致它被丢弃的线 更早被切，记这些线的个数为 $C$。

考虑任何一个时刻选线都是在剩余中完全均匀随机的，所以它被切的概率恰好就是 $\frac{1}{C+1}$。对这个值求和即可。

---

### 题解 7：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：ybc2027_sutongyan（UID 948757）
- 发布时间：2026-09-17 17:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o7vnd1wk

可以先完成：[AT_agc049_a Erasing Vertices](https://www.luogu.com.cn/problem/AT_agc049_a)

### 一个 trick
$$
E(X)=\sum_{i=1}^n x_i p_i
$$
上面是期望的定义式。对于这种题目，每次切纸对答案步数的贡献都固定为 $1$，所以上面的式子可以变成：
$$
E(X)=\sum_{i=1}^n p_i
$$
所以现在的问题变成了求每条线被选中的概率之和。
### 思路
定义线 $i$ 为第 $i$ 行与第 $i+1$ 行之间的线，$j$ 为第 $j$ 列和第 $j+1$ 列之间的线。

一条线不被选中只有两种情况：

1. 操作已经结束了，它还没有被选过。
2. 操作还没有结束，但它被分到了不含两个黑格的那张纸上。

考虑对于每一条线，求出有多少根线选了会使这根线不能再选（包括它自己）。

假设这样的线有 $len$ 根。在第一次切到这些线中的某一条之前，它们地位相同，所以目标线最先被切到的概率是 $\frac{1}{len}$。

我们用 $len_i$ 表示可以影响到线 $i$ 的线数量，$len_j$ 表示可以影响到线 $j$ 的线的数量。

最终的答案就是：
$$
\sum_{i=1}^{H-1}\frac{1}{len_i}+\sum_{j=1}^{W-1}\frac{1}{len_j}
$$

现在需要计算 $len_i$ 和 $len_j$。

考虑第一种情况，只要选中了两个黑点之间的线，操作就会结束，所以 $len_i$ 和 $len_j$ 的基础是两个黑点之间的切割线总数。

对于第二种情况，我们再分成两种情况讨论。
1. 若当前线在两黑点之间，会影响的就是两黑点之间线的数量。
2. 否则，就是两黑点之间线的数量加上这条线距离最近的黑点的距离。
### code
```cpp
#include<bits/stdc++.h>
#define int long long
//#define lc p<<1
//#define rc p<<1|1
#define endl putchar('\n')
#define psp putchar(' ')
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
const int mod=998244353;
const int N=1e5+5;
int read(){
	int x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')x=(x<<3)+(x<<1)+c-'0',c=getchar();
	return x*f;
}
void print(int x){
	if(x<0)putchar('-'),x=-x;
	if(x<10){putchar(x+'0');return;}
	print(x/10);
	putchar(x%10+'0');
}
void putstr(string s){
	for(int i=0;i<s.size();i++)putchar(s[i]);
}
int lowbit(int x){
	return x&-x;
}
int n,m,k;
int T;
//x 表示 x~x+1 中间的线
int cutx[N];
int cuty[N];
int depx[N];
int depy[N];
int depxx[N];
int depyy[N];
int canx;
int cany;
int poww(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=(res*a)%mod;
		a=(a*a)%mod;
		b>>=1;
	}
	return res;
}
signed main(){
	//ios::sync_with_stdio(0);
	n=read(),m=read();
	int x=read(),y=read();
	int xx=read(),yy=read();
	for(int i=min(x,xx);i<=max(x,xx)-1;i++)cutx[i]=1,canx++;
	for(int i=min(y,yy);i<=max(y,yy)-1;i++)cuty[i]=1,cany++;
	for(int i=max(x,xx);i<n;i++)depx[i]=depx[i-1]+1;
	for(int i=max(y,yy);i<m;i++)depy[i]=depy[i-1]+1;
	for(int i=min(x,xx)-1;i>=1;i--)depxx[i]=depxx[i+1]+1;
	for(int i=min(y,yy)-1;i>=1;i--)depyy[i]=depyy[i+1]+1;
	int res=0;
	for(int i=1;i<n;i++)(res+=poww(max(depx[i],depxx[i])+canx+cany,mod-2))%=mod;
	for(int i=1;i<m;i++)(res+=poww(max(depy[i],depyy[i])+canx+cany,mod-2))%=mod;
	print(res%mod);
}
```

---

### 题解 8：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-09-17 16:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cjm2avtb

考虑将裁边个数的期望转成裁每条边的概率之和。

则成功裁从内往外数第 $i$ 条边的概率为：
- 把两个点裁掉后的边个数 $D=|h_1-h_2|+|w_1-w_2|$ 需要在该边之后；
- 内层 $i-1$ 条边需要在该边之后；

即 $D+i-1+1$ 条边内，该边需要最先裁掉，概率为 $\frac{1}{D+i}$。

则答案即为 $\sum \frac{1}{D+i}+1$，注意有四个方向。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
int l[4];
int qpow(int x, int y) {
	int res = 1;
	while(y) {
		if(y & 1) res = (res * x) % mod;
		x = (x * x) % mod;
		y >>= 1;
	}
	return res;
}
signed main() {
	int h, w, a, b, c, d, ans = 0;
	cin >> h >> w >> a >> b >> c >> d;
	l[0] = min(a, c) - 1, l[1] = h - max(a, c), l[2] = min(b, d) - 1, l[3] = w - max(b, d);
	ans = 1;
	for(int i = 0; i <= 3; i++) {
		for(int j = 1; j <= l[i]; j++) {
			ans = (ans + qpow(j + abs(a - c) + abs(b - d), mod - 2) % mod) % mod;
		}
	}
	cout << ans;
}
```
:::

---

### 题解 9：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：_Cheems（UID 514283）
- 发布时间：2025-02-26 21:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8yfd3j1u

题意：一张 $n\times m$ 的网格纸，$(x_1,y_1),(x_2,y_2)$ 是黑色其它白色。每次沿格线平行于边缘剪一刀，假如分开了两个黑色格子就结束，否则进入有黑色格子的部分继续进行，求期望次数。$n,m\le 10^5$。

原题这个切换纸的过程很烦，考虑换一个等价的随机方式。

trick：允许非法操作出现，但不算入期望。

在本题体现为等概率地选取任意一条线，假如是非法（即之前已经被剪掉了）就不算入操作次数。容易发现，一条合法线的概率与原先的随机方法一样！

由期望线性性，拆开来计算每条线合法的概率，记 $cnt$ 为剪掉后这条线非法的线数量，注意包括剪开两个黑色格子的线，概率即为 $\frac 1{cnt}$。

$O(n)$。
#### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
const int mod = 998244353;
int n, m, a, b, x, y, yyc, lby, _yyc, _lby, ans, cnt;

inline int qstp(int a, int k) {int res = 1; for(; k; a = a * a % mod, k >>= 1) if(k & 1) res = res * a % mod; return res;}
signed main(){
	cin >> n >> m >> a >> b >> x >> y;
	yyc = min(a, x) - 1, lby = max(a, x);
	_yyc = min(b, y) - 1, _lby = max(b, y);
	cnt = lby - yyc + _lby - _yyc - 2; 
	for(int i = 1; i <= yyc; ++i) ans = (ans + qstp(yyc - i + 1 + cnt, mod - 2)) % mod;
	for(int i = lby; i < n; ++i) ans = (ans + qstp(i - lby + 1 + cnt, mod - 2)) % mod;
	
	for(int i = 1; i <= _yyc; ++i) ans = (ans + qstp(_yyc - i + 1 + cnt, mod - 2)) % mod;
	for(int i = _lby; i < m; ++i) ans = (ans + qstp(i - _lby + 1 + cnt, mod - 2)) % mod;
	cout << (ans + 1) % mod;
	return 0;
}
```

---

### 题解 10：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：freoepn（UID 347471）
- 发布时间：2025-01-11 22:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9jue5jfb

只要算出每条线被选中的概率就能计算出操作次数的期望，当一条线没有被选中，则一定是两黑点被分开或这条线被隔离出去，能满足这两个条件的线可以简单计算出来，考虑这条线和能使得这条线不能选中的线的相对顺序，只有在这条线在最前的时候才能被选上，设加上这条线有 $n$ 条线，则有 $\frac{1}{n}$ 期望被选，求和即可。


```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
int qpow(int x, int y) {
  int ans = 1, p = x;
  while (y) {
    if (y & 1) {
      ans = (ans * p) % mod;
    }
    p = (p * p) % mod;
    y >>= 1;
  }
  return ans;
}
signed main() {
  ios::sync_with_stdio(0);
  cin.tie(0);
  int n, m, x, y, xx, yy, num = 0, ans = 1;
  cin >> n >> m >> x >> y >> xx >> yy;
  num = abs(x - xx) + abs(y - yy);
  for (int i = 1; i < n; i++) {
    if (i < min(x, xx)) ans = (ans + qpow(num + min(x, xx) - i, mod - 2)) % mod;
    if (i >= max(x, xx)) ans = (ans + qpow(num +  i -max(x, xx) + 1, mod - 2)) % mod;
  }
  for (int i = 1; i < m; i++) {
    if (i < min(y, yy)) ans = (ans + qpow(num + min(y, yy) - i, mod - 2)) % mod;
    if (i >= max(y, yy)) ans = (ans +  qpow(num + i -max(y, yy) + 1, mod - 2)) % mod;
  }
  cout << ans;
  return 0;
}
```

---

### 题解 11：ARC114E Paper Cutting 2 题解

- 作者：dspt（UID 282929）
- 发布时间：2024-08-17 16:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y3z70y1r

题目中如果两个黑点没有被分开，网格会被扔掉一半，这个非常麻烦。

我们考虑并不扔掉另一半，而是把它考虑成一个缩小的边界，每次选到了边界的外的割线不产生贡献。

这样的好处在于：**上下左右独立**了。我们可以对上下左右分别计算贡献。

![](https://cdn.luogu.com.cn/upload/image_hosting/9yk5rjns.png)

那么产生贡献的什么？应该是**前缀最值**。假设我们统计图中下侧的贡献，那么产生贡献的割线就需要满足 $y$ 是前缀最小值。我们令每条割线只能选一次（选两次后面那次必然没贡献）。假设选了 $t$ 条不同的割线，考虑第 $i$ 条割线的贡献，它是最值的概率就是 $\frac 1i$，于是这 $t$ 条的贡献就是 $f_t=\sum_{i=1}^t\frac1i$。

我们再枚举每个方向的不同的割线在终止之前割了几条，设该方向总共有 $a$ 条，割了 $x(x>0)$ 条，共有 $b$ 条终止割线，则概率是 $\frac b{a+b-x}\prod_{i=0}^{x-1}\frac{a-i}{a+b-i}$。所以贡献就是 $\sum_{x=1}^a\frac b{a+b-x}f_x\prod_{i=0}^{x-1}\frac{a-i}{a+b-i}$，其实概率可以递推计算，那么一个方向就可以在 $O(n)$ 的时间复杂度内计算出期望。四个方向相加再加一就是答案。

---

### 题解 12：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：ini2015_____（UID 1423269）
- 发布时间：2025-11-15 12:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v09nbw8b

非常厉害的 trick！

考虑转化这个问题，我们把一共 $n+m-2$ 条直线进行一个排列，然后把一个排列对应到我们选择的方案上面，我们从左到右扫描这个序列，扫描到一条直线时，如果这条直线当前合法就进行这次操作。

把贡献算到直线上面，对于一条直线，其合法等价于前面没有会使它不合法的直线，假设有 $k$ 条，相当于在 $k+1$ 条直线里面这一条直线是第一名，概率是 $\frac 1 {k+1}$，对于所有直线把贡献加在一起就可以了。

```
const int mod=998244353;
int fpow(int a,int b,int p=mod){
	int res=1;
	for(;b;b>>=1,a=1ll*a*a%p)if(b&1)res=1ll*res*a%p;
	return res;
}
const int N=2e5+5,inf=1e9+7;
int n,m,x_1,y_1,x_2,y_2;
int main(){
	n=read(),m=read();
	x_1=read(),y_1=read();
	x_2=read(),y_2=read();
	int d=abs(x_1-x_2)+abs(y_1-y_2);
	int ans=1;
	for(int i=1;i<=min(x_1,x_2)-1;i++)(ans+=fpow(d+i,mod-2))%=mod; 
	for(int i=1;i<=n-max(x_1,x_2);i++)(ans+=fpow(d+i,mod-2))%=mod; 
	for(int i=1;i<=min(y_1,y_2)-1;i++)(ans+=fpow(d+i,mod-2))%=mod; 
	for(int i=1;i<=m-max(y_1,y_2);i++)(ans+=fpow(d+i,mod-2))%=mod; 
	printf("%d\n",ans);
	return 0;
}
//  Think twice,code once
```

---

### 题解 13：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：hunengbuwuneng（UID 1039934）
- 发布时间：2025-09-26 16:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9lb3wl02

## [AT_arc114_e [ARC114E] Paper Cutting 2](https://www.luogu.com.cn/problem/AT_arc114_e)

## 日志

2025.9.26 初稿。

## 题意

给你一张纸，上面标了两个黑点，每次可以按整数距离去除一段边缘（上下左右），如果把黑点去除则结束，问切除次数期望。

## 思路

乍一看是一道不简单的题，毕竟每条边都有可能被去除，但是当一些边去除后则也会一起砍掉，不可贡献答案了。
唯一的思路就是 dp 暴力，只得就此作罢。

但如果我们转念一想就会发现一些性质：

> 对于每一条除黑点之间的边，被砍除的贡献与更靠近边缘和其他方向的边无关。

这个性质很简单，不管边缘和其他方向的边砍不砍，都可以继续砍当前边。

所以只需要关注靠近黑点的**同向边**及**黑点内部边**会不会被提前砍掉。

那么答案就是在这些边加上自己随机取出自己的概率就可以了。

## 细节处理及实现

值得注意的是，由于肯定要砍黑点内部边，直接答案加一即可。

## 代码

```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define debug(a) cout<<#a<<"="<<a<<"\n";
using namespace std;
const long long N=1e4+7,M=998244353;
long long n,m,sx,sy,ex,ey,s,ans=1;
long long qupow(long long a,long long b,long long p){
	long long s=1;
	a%=p;
	while(b){
		if(b%2==1) s=(a*s)%p;
		a*=a;
		b>>=1;
		a%=p;
	}
	return s;
}
int main(){
    cin>>n>>m>>sx>>sy>>ex>>ey;
	if(sx>ex) swap(sx,ex);
	if(sy>ey) swap(sy,ey);
	s=(ex-sx)+(ey-sy);
	long long a=sx-1,b=n-ex,c=sy-1,d=m-ey;
	rep(i,1,max({a,b,c,d})){
		ans=(ans+qupow((s+i),M-2,M)*((i<=a)+(i<=b)+(i<=c)+(i<=d))%M)%M;
	}
	cout<<ans;
    return 0;
}
```

## 结语

~~竟然没用 LaTaX~~

---

### 题解 14：题解：AT_arc114_e [ARC114E] Paper Cutting 2

- 作者：流水行船CCD（UID 377153）
- 发布时间：2025-02-06 10:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ubxzmwra

根据期望的不知道什么性，切割次数的期望 = 每条线段被切到的概率之和。

讨论线段的概率。

- 该线段区分开黑点：每一种合法方案最终一定由这些线段结尾，这些线段被选到的概率之和就是 $1$，平均一下每一条线段被选中概率为 $\frac{1}{\operatorname{Index}}$，其中 $\operatorname{Index} = x2 - x1 + y2 - y1$，就是这些线段的条数。

- 该线段不分开黑点：它能被选当且仅当在它的内侧没有线段被选且能区分开黑点的线段都没有被选。换句话说，就是它是它内侧的线段（包括它本身）及能区分开黑点的线段中第一个被选中的，至于它外侧的线段和其他方向的线段和它根本没有关系，无论怎么选都不会影响它的选择。因此概率为 $\frac{1}{x + \operatorname{Index}}$，其中 $x$ 为内侧线段（包括它本身）的条数。

![](https://cdn.luogu.com.cn/upload/image_hosting/xkdhz7dt.png)

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define CONSTEXPR14 constexpr
namespace OY {template <uint32_t P, bool IsPrime, typename = typename std::enable_if<(P > 1 && P < uint32_t(1) << 31)>::type>struct StaticModInt32 {using mint = StaticModInt32<P, IsPrime>;using mod_type = uint32_t;mod_type m_val;static constexpr mod_type _reduce_norm(int32_t x) { return x < 0 ? x + mod() : x; }static constexpr mod_type _mul(mod_type a, mod_type b) { return uint64_t(a) * b % mod(); }constexpr StaticModInt32() = default;template <typename Tp, typename std::enable_if<std::is_signed<Tp>::value>::type * = nullptr>constexpr StaticModInt32(Tp val) : m_val(_reduce_norm(val % int32_t(mod()))) {}template <typename Tp, typename std::enable_if<std::is_unsigned<Tp>::value>::type * = nullptr>constexpr StaticModInt32(Tp val) : m_val(val % mod()) {}static CONSTEXPR14 mint raw(mod_type val) {mint res{};res.m_val = val;return res;}static constexpr mod_type mod() { return P; }constexpr mod_type val() const { return m_val; }CONSTEXPR14 mint pow(uint64_t n) const {mod_type res = 1, b = m_val;while (n) {if (n & 1) res = _mul(res, b);b = _mul(b, b), n >>= 1;}return raw(res);}CONSTEXPR14 mint inv() const {if constexpr (IsPrime)return inv_Fermat();else return inv_exgcd();}CONSTEXPR14 mint inv_exgcd() const {mod_type x = mod(), y = m_val, m0 = 0, m1 = 1;while (y) {mod_type z = x / y;x -= y * z, m0 -= m1 * z, std::swap(x, y), std::swap(m0, m1);}if (m0 >= mod()) m0 += mod() / x;return raw(m0);}constexpr mint inv_Fermat() const { return pow(mod() - 2); }CONSTEXPR14 mint &operator++() {if (++m_val == mod()) m_val = 0;return *this;}CONSTEXPR14 mint &operator--() {if (!m_val) m_val = mod();m_val--;return *this;}CONSTEXPR14 mint operator++(int) {mint old(*this);++*this;return old;}CONSTEXPR14 mint operator--(int) {mint old(*this);--*this;return old;}CONSTEXPR14 mint &operator+=(const mint &rhs) {m_val += rhs.m_val;if (m_val >= mod()) m_val -= mod();return *this;}CONSTEXPR14 mint &operator-=(const mint &rhs) {m_val += mod() - rhs.m_val;if (m_val >= mod()) m_val -= mod();return *this;}CONSTEXPR14 mint &operator*=(const mint &rhs) {m_val = _mul(m_val, rhs.m_val);return *this;}CONSTEXPR14 mint &operator/=(const mint &rhs) { return *this *= rhs.inv(); }constexpr mint operator+() const { return *this; }constexpr mint operator-() const { return raw(m_val ? mod() - m_val : 0); }constexpr bool operator==(const mint &rhs) const { return m_val == rhs.m_val; }constexpr bool operator!=(const mint &rhs) const { return m_val != rhs.m_val; }constexpr bool operator<(const mint &rhs) const { return m_val < rhs.m_val; }constexpr bool operator>(const mint &rhs) const { return m_val > rhs.m_val; }constexpr bool operator<=(const mint &rhs) const { return m_val <= rhs.m_val; }constexpr bool operator>=(const mint &rhs) const { return m_val >= rhs.m_val; }template <typename Tp>constexpr explicit operator Tp() const { return Tp(m_val); }friend CONSTEXPR14 mint operator+(const mint &a, const mint &b) { return mint(a) += b; }friend CONSTEXPR14 mint operator-(const mint &a, const mint &b) { return mint(a) -= b; }friend CONSTEXPR14 mint operator*(const mint &a, const mint &b) { return mint(a) *= b; }friend CONSTEXPR14 mint operator/(const mint &a, const mint &b) { return mint(a) /= b; }};template <typename Istream, uint32_t P, bool IsPrime>Istream &operator>>(Istream &is, StaticModInt32<P, IsPrime> &x) { return is >> x.m_val; }template <typename Ostream, uint32_t P, bool IsPrime>Ostream &operator<<(Ostream &os, const StaticModInt32<P, IsPrime> &x) { return os << x.val(); }}
//using mint998244353 = StaticModInt32<998244353, true>;using mint1000000007 = StaticModInt32<1000000007, true>;
namespace fast_IO{
    #define IOSIZE (1<<20)
    char ibuf[IOSIZE],obuf[IOSIZE];char*p1=ibuf,*p2=ibuf,*p3=obuf;
    #ifdef ONLINE_JUDGE
    #define putchar(x)((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
    #endif
    #define isdigit(ch)(ch>47&&ch<58)
    #define isspace(ch)(ch<33)
    template	<typename T>inline T    read(){T s=0;int w=1;char ch;while(ch=getchar(),!isdigit(ch)and(ch!=EOF))if(ch=='-')w=-1;if(ch==EOF)return false;while(isdigit(ch))s=s*1+ch-48,ch=getchar();return s*w;}template<typename T>inline bool read(T&s){s=0;int w=1;char ch;while(ch=getchar(),!isdigit(ch)and(ch!=EOF))if(ch=='-')w=-1;if(ch==EOF)return false;while(isdigit(ch))s=s*10+ch-48,ch=getchar();return s*=w,true;}template<typename T>inline void print(T x){if(x<0)putchar('-'),x=-x;if(x>9)print(x/10);putchar(x%10+48);}inline bool read(char&s){while(s=getchar(),isspace(s));return true;}inline bool read(char*s){char ch;while(ch=getchar(),isspace(ch));if(ch==EOF)return false;while(!isspace(ch))*s++=ch,ch=getchar();*s='\000';return true;}inline void print(char x){putchar(x);}inline void print(char*x){while(*x)putchar(*x++);}inline void print(const char*x){for(int i=0;x[i];i++)putchar(x[i]);}inline bool read(std::string&s){s="";char ch;while(ch=getchar(),isspace(ch));if(ch==EOF)return false;while(!isspace(ch))s+=ch,ch=getchar();return true;}inline void print(std::string x){for(int i=0,n=x.size();i<n;i++)putchar(x[i]);}inline bool read(bool&b){char ch;while(ch=getchar(),isspace(ch));b=ch^48;return true;}inline void print(bool b){putchar(b+48);}template<typename T,typename...T1>inline int read(T&a,T1&...other){return read(a)+read(other...);}template<typename T,typename...T1>inline void print(T a,T1...other){print(a),print(other...);}struct Fast_IO{~Fast_IO(){fwrite(obuf,p3-obuf,1,stdout);}}jyt;template<typename T>Fast_IO&operator>>(Fast_IO&jyt,T&b){return read(b),jyt;}template<typename T>Fast_IO&operator<<(Fast_IO&jyt,T b){return print(b),jyt;}
    struct IO{static const int S=1<<21;char buf[S],obuf[S],*p1,*p2;int st[105],Top;~IO(){clear();}inline void clear(){fwrite(obuf,1,Top,stdout);Top=0;}inline void pc(const char c){Top==S&&(clear(),0);obuf[Top++]=c;}inline char gc(){return p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++;}IO&operator>>(char&x){while(x=gc(),x==' '||x=='\n');return*this;}template<typename T>IO&operator>>(T&x){x=0;bool f=0;char ch=gc();while(ch<'0'||ch>'9'){if(ch=='-')f^=1;ch=gc();}while(ch>='0'&&ch<='9')x=(x<<3)+(x<<1)+ch-'0',ch=gc();f?x=-x:0;return*this;}IO&operator<<(const char c){pc(c);return*this;}template<typename T>IO&operator<<(T x){if(x<0)pc('-'),x=-x;do{st[++st[0]]=x%10,x/=10;}while(x);while(st[0]){pc('0'+st[st[0]--]);}return*this;}}ld;
} using namespace fast_IO;
#define ll long long
#define ull unsigned long long
#define REP(i, l, r) for (int i = l; i <= r; ++i)
#define PER(i, l, r) for (int i = l; i >= r; --i)
#define rep(i, l, r) for (int i = l; i < r ; ++i)
#define per(i, l, r) for (int i = l; i > r ; --i)
#define pf(x) (1ll * (x) * (x))
#define bitcount(x) __builtin_popcount(x)
#define albit(x) ((1 << (x)) - 1)
#define mkbit(x) (1 << (x - 1))
#define gtbit(x, id) (((x) >> (id - 1)) & 1)
// #define ld cin
// #define jyt cout
// #define int long long
const int N = 2e5 + 7;
const int inf = 1e9 + 7;
const ll linf = 1e18 + 7;
const int P = 998244353;
namespace MG42 {
    using mint = OY::StaticModInt32<998244353, true>;
    int n, m, x1, y1, x2, y2, Index;
    mint fac[N], inv[N];
    inline mint qpow(mint x, long long y) {
        mint Res = 1;
        while (y) {
            if (y & 1) Res *= x;
            x *= x, y >>= 1;
        } return Res;
    } 
    inline mint C(int x, int y) {return fac[x] * inv[y] * inv[x - y];}
    signed main() { fac[0] = inv[0] = 1;
        ld >> n >> m >> x1 >> y1 >> x2 >> y2, --n, --m;
        if (x1 > x2) swap(x1, x2); if (y1 > y2) swap(y1, y2);
        REP(i, 1, 200000) fac[i] = fac[i - 1] * i;
        inv[200000] = qpow(fac[200000], P - 2);
        PER(i, 200000, 1) inv[i - 1] = inv[i] * i;
        mint Ans = 0;
        REP(i, 1, n) {
            if (i < x1) Ans += qpow(x1 - i + x2 - x1 + y2 - y1, P - 2);
            else if (i < x2) Ans += qpow(x2 - x1 + y2 - y1, P - 2);
            else Ans += qpow(i - x2 + x2 - x1 + y2 - y1 + 1, P - 2);
        }
        REP(i, 1, m) {
            if (i < y1) Ans += qpow(y1 - i + x2 - x1 + y2 - y1, P - 2);
            else if (i < y2) Ans += qpow(x2 - x1 + y2 - y1, P - 2);
            else Ans += qpow(i - y2 + x2 - x1 + y2 - y1 + 1, P - 2);
        } cout << Ans << '\n';
        return 0; 
    }
}
signed main() {
//	freopen("std.in", "r", stdin);
//	freopen("user.out", "w", stdout);
//	ios::sync_with_stdio(false);
//	cin.tie(0), cout.tie(0);
    MG42::main();
    return 0;
}
```

---

