# AT_arc097_c [ARC097E] Sorted and Sorted

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc097_c

## 题目描述

有 $2N$ 个球排成一列，其中白球和黑球各 $N$ 个，每个球上写有 $1$ 到 $N$ 的整数，每个数字各出现一次。第 $i$ 个球上写的数字为 $a_i$，颜色为 $c_i$。当 $c_i = \texttt{W}$ 时表示该球为白色，当 $c_i = \texttt{B}$ 时表示该球为黑色。

高桥君有如下目标：

- 对于任意满足 $1 \leq i < j \leq N$ 的整数对 $(i, j)$，写有 $i$ 的白球必须在写有 $j$ 的白球的左侧。
- 对于任意满足 $1 \leq i < j \leq N$ 的整数对 $(i, j)$，写有 $i$ 的黑球必须在写有 $j$ 的黑球的左侧。

为达成目标，高桥君可以进行如下操作：

- 交换相邻的两个球。

请你求出，为达成目标所需的最小操作次数。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $c_1$ $a_1$ $c_2$ $a_2$ $\cdots$ $c_{2N}$ $a_{2N}$

## 输出格式

输出达成目标所需的最小操作次数。

## 样例

### 样例输入 #1

```text
3
B 1
W 2
B 3
W 1
W 3
B 2
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
4
B 4
W 4
B 3
W 3
B 2
W 2
B 1
W 1
```

### 样例输出 #2

```text
18
```

### 样例输入 #3

```text
9
W 3
B 1
B 4
W 1
B 5
W 9
W 2
B 6
W 5
B 3
W 8
B 9
W 7
B 2
B 8
W 4
W 6
B 7
```

### 样例输出 #3

```text
41
```

## 提示

### 限制

- $1 \leq N \leq 2000$
- $1 \leq a_i \leq N$
- $c_i = \texttt{W}$ 或 $c_i = \texttt{B}$
- 若 $i \neq j$，则 $(a_i, c_i) \neq (a_j, c_j)$

### 样例解释 1

例如如下操作可以在 $4$ 次内完成目标：
- 交换黑色 $3$ 和白色 $1$
- 交换白色 $1$ 和白色 $2$
- 交换黑色 $3$ 和白色 $3$
- 交换黑色 $3$ 和黑色 $2$

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc097_c [ARC097E] Sorted and Sorted

- 作者：chinazhanghaoxun（UID 684848）
- 发布时间：2026-05-31 11:45
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/mix0hoai

# ARC097E Sorted and Sorted - Solution

## 题意

有 $2n$ 个球排成一排，其中白球 $n$ 个，黑球 $n$ 个。每个球上有一个 $1$ 到 $n$ 之间的整数，且每个数字恰好出现在一个白球和一个黑球上。

每次操作可以交换相邻两个球的位置。问最少需要多少次操作，可以使得最终序列中：

+ 所有白球上的数字按照 $1,2,\dots ,n$ 的顺序出现
+ 所有黑球上的数字按照 $1,2,\dots ,n$ 的顺序出现

## 分析

最终序列中，要求每种颜色的球内部数字升序。同色球内部升序所需的最少交换次数固定，就等于这个颜色内部数字的逆序对数量 $res$。所以可以忽略相同颜色之间的操作次数，代价就来自于不同颜色球之间的相对顺序，只考虑黑白球之间的交换次数。

考虑最终序列中，白球和黑球各 $n$ 个，总长度 $2n$。我们按照最终序列从左到右依次决定每个位置放什么颜色的球。

设 $f[i][j]$ 表示已经升序放置了前 $i$ 个白球和前 $j$ 个黑球时，产生的最小异色交换数。考虑 $f[i][j]$ 可以从 $f[i-1][j]$ 和 $f[i][j-1]$ 转移过来，即这一步放白球或者黑球。

### 放置白球的代价

如果选择放置白球，那么此时前 $j$ 个黑球是已经放在第 $i$ 个白球的前面的，所以这样操作的代价就是前 $j$ 个黑球的位置在第 $i$ 个白球的前面的数量，因为这样的黑球一定需要和第 $i$ 个白球进行一次交换。

所以转移方程式为：
$$
f[i][j]=f[i-1][j]+gw[i][j]
$$
其中 $gw[i][j]$ 表示前 $j$ 个黑球的位置在第 $i$ 个白球的后面的数量，记 $posw[i]$ 表示数字 $i$ 的白球在原始序列中的位置，$posb[i]$ 表示数字 $i$ 的黑球在原始序列中的位置，有
$$
gw[i][j] = \sum_{k=1}^{j} [posb[k] > posw[i]]
$$
因此 $gw[i][j]$ 可以由 $gw[i][j-1]$ 递推得出。考虑第 $i$ 个白球与第 $j$ 个黑球的相对位置关系，若黑球在白球后面，就要贡献一次操作，反之无贡献。

因此 $gw$ 的递推式为：
$$
gw[i][j] = gw[i][j-1] + [posw[i] < posb[j]]
$$

### 放置黑球的代价

同理，放置黑球 $j$ 时，已经放置了前 $i$ 个白球和前 $j-1$ 个白球，转移方程：

$$
f[i][j] = f[i][j-1] + gb[i][j]
$$

$gb$ 的递推式为：
$$
gb[i][j] = gb[i-1][j] + [posw[i] > posb[j]]
$$

## 转移

由于取最小值，则初始化 $f$ 为极大值，边界 $f[0][0] = 0$。

$$
f[i][j] =
\begin{cases}
f[i-1][j] + gw[i][j], & i \ge 1,\ j = 0 \\[4pt]
f[i][j-1] + gb[i][j], & i = 0,\ j \ge 1 \\[4pt]
\min(f[i-1][j] + gw[i][j],\ f[i][j-1] + gb[i][j]), & i \ge 1,\ j \ge 1
\end{cases}
$$

最终答案为：
$$
ans = res + f[n][n]
$$

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=2005;
int n,w[2*N],f[N][N],gw[N][N],gb[N][N],posw[N],posb[N],res;

int main(){
	cin>>n;
	for(int i=1;i<=2*n;i++){
		char c;
		cin>>c>>w[i];
		if(c=='W') posw[w[i]]=i;
		else posb[w[i]]=i;
	}
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			if(posw[i]>posw[j])
				res++;
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			if(posb[i]>posb[j])
				res++;
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			gw[i][j]=gw[i][j-1]+(posw[i]<posb[j]);
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			gb[i][j]=gb[i-1][j]+(posw[i]>posb[j]);
		}
	}
	memset(f,0x3f,sizeof(f));
	f[0][0]=0;
	for(int i=0;i<=n;i++){
		for(int j=0;j<=n;j++){
			if(i==0 && j==0) continue;
			if(i==0) f[i][j]=f[i][j-1]+gb[i][j];
			else if(j==0) f[i][j]=f[i-1][j]+gw[i][j];
			else f[i][j]=min(f[i-1][j]+gw[i][j],f[i][j-1]+gb[i][j]); 
		}
	}
	cout<<f[n][n]+res;
	return 0;
}
```

---

### 题解 2：题解 AT4132 【[ARC097C] Sorted and Sorted】

- 作者：幻影星坚强（UID 111728）
- 发布时间：2020-11-30 15:29
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/c0gg02io

我们发现最后的答案为相对位置发生改变了的球的对数之和。

很明显有个$O(n^2)$的dp，$dp[i][j]$表示放了数字为$1~i$的白球，$1~j$的黑球的最小答案，$ww[i][j],wb[i][j]$分别表示放了数字为$1~i$的白球，$1~j$的黑球，加一个数字为$i+1$的白球与加一个数字为$j+1$的黑球所产生的贡献，有dp方程:

$dp[i][j] = min(dp[i - 1][j] + ww[i - 1][j], dp[i][j - 1] + wb[i][j - 1])$

现在问题是怎么求出$ww$与$wb$

如果在没有放黑球的情况下继续放白球，那么他产生的贡献就是加上这个数字后原序列增加的逆序对个数，在没有放白球的情况下放黑球也同理。

假如在放了$i$个白球，$j$个黑球的情况下再放一个白球，可以通过放了$i$个白球，$j-1$个黑球的情况下再放一个白球，如果新加进来的这个白球原来比最后一个加进来的黑球位置靠后，那么最后的这个黑球由于放在新加的白球之前，所以相对位置在此情况会多增加1。放了$i$个白球，$j$个黑球的情况下再放一个黑球同理。于是我们便能$O(n^2)$进行预处理。

```
#include <iostream>
#include <cstdio>
using namespace std;
const int N = 2010;
int n;
char s[2];
int col[N << 1], num[N << 1];
int posb[N], posw[N];
long long dp[N][N], wb[N][N], ww[N][N];
int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= 2 * n; ++ i)
	{
		scanf("%s%d", s, &num[i]);
		if(s[0] == 'B')
		col[i] = 1;
	}
	for (int i = 1; i <= 2 * n; ++ i)
	{
		if(col[i] == 1)
		posb[num[i]] = i;
		else
		posw[num[i]] = i;
	}
	for (int i = 0; i < n; ++ i)
	{
		for (int j = 1; j <= i; ++ j)
		{
			ww[i][0] += (posw[j] > posw[i + 1]);
			wb[0][i] += (posb[j] > posb[i + 1]);
		}
	}
	for (int i = 0; i <= n; ++ i)
	{
		for (int j = 1; j <= n; ++ j)
		{
			wb[j][i] += wb[j - 1][i] + (posw[j] > posb[i + 1]);
			ww[i][j] += ww[i][j - 1] + (posb[j] > posw[i + 1]);
		}
	}
	for (int i = 0; i <= n; ++ i)
	{
		for (int j = 0; j <= n; ++ j)
		{
			dp[i][j] = 1e9 * (!(i == 0 && j == 0));
			if(i)
			dp[i][j] = min(dp[i - 1][j] + ww[i - 1][j], dp[i][j]);
			if(j)
			dp[i][j] = min(dp[i][j - 1] + wb[i][j - 1], dp[i][j]);
		}
	}
	printf("%lld", dp[n][n]);
}
```

---

### 题解 3：ARC097E

- 作者：NatsuYume_（UID 740322）
- 发布时间：2023-09-18 20:00
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/48faamo5

套路题。想要做类似的还可以做做 P6116。

对于不断交换两个数的操作，容易发现确定开始位置 $s$ 和最终位置 $t$，操作次数固定为 $|s-t|$。所以可以考虑对答案序列进行 dp。

容易想到设 $dp_{i,j}$ 为当前已经放好了前 $i$ 个白色和 $j$ 个黑色，最少需要多少次操作。则有状态转移方程：

$$dp_{i,j}=\min(dp_{i-1,j}+pos(i,0)-(i+j),dp_{i,j-1}+pos(j,1)-(i+j))$$

其中 $pos(i,0/1)$ 表示第 $i$ 小的白/黑色球进行前面操作后坐在的位置。

然后观察此方程是否有后效性。容易发现，当前面的数固定时，$pos(i,0/1)$ 也是固定的。故方程无后效性。

进一步地，可以将 $pos(x,0/1)$ 拆成其初始位置再分别加上移到它前面的黑/白球的数量。$O(n^2)$ 预处理。最后 $O(n^2)$ dp 即可。

code：

```cpp
int n,m,e[N],c[N],d[N][2],cst[N][N][2],dp[N][N];
void Yorushika(){
	scanf("%d",&n);
	rep(i,1,n*2){
		char op[3];
		int x;
		scanf("%s%d",op,&x);
		c[i]=op[0]=='B';
		e[i]=x;
		d[x][c[i]]=i;
	}
	rep(i,1,n){
		rep(j,1,n*2){
			cst[j][i][0]=cst[j][i-1][0];
			cst[j][i][1]=cst[j][i-1][1];
		}
		rep(j,1,d[i][0]){
			cst[j][i][0]++;
		}
		rep(j,1,d[i][1]){
			cst[j][i][1]++;
		}
	}
	mems(dp,0x3f);
	dp[0][0]=0;
	rep(i,1,n*2){
		rep(j,max(i-n,0),min(i,n)){
			int k=i-j;
			if(j)
				dp[j][k]=min(dp[j][k],dp[j-1][k]+d[j][0]+cst[d[j][0]][j-1][0]+cst[d[j][0]][k][1]-i);
			if(k)
				dp[j][k]=min(dp[j][k],dp[j][k-1]+d[k][1]+cst[d[k][1]][k-1][1]+cst[d[k][1]][j][0]-i);
		}
	}
	printf("%d\n",dp[n][n]);
}
signed main(){
	int t=1;
	//	scanf("%d",&t);
	while(t--)
		Yorushika();
}
```

---

### 题解 4：DP+偏序 AT4132题解

- 作者：Prean（UID 160839）
- 发布时间：2022-08-18 18:19
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/wfykzbsw

感觉挺一眼的啊？

众所周知如果序列 $i$ 要通过相邻两项交换变成 $p_i$，那么交换次数就是 $\sum_{i<j}[p_i>p_j]$，或者说线段 $(i,p_i)$ 相交的对数。

于是一个很 naive 的想法就是枚举最终序列的黑白状态，但是这样显然行不通。

一看数据范围，$n=2000$，是不是能在上面做点手脚。

容易发现黑色球的序列和白色球的序列是单调的，所以只需要知道某个球前面有几个黑球几个白球以及这个球是什么颜色就能知道这个球的位置和权值应该是多少。

于是考虑 DP，设 $dp[n][m]$ 表示前 $n$ 个黑球和前 $m$ 个白球的线段最多有几个相交，容易发现就是 $i$ 比自己小 $p_i$ 比自己大的。

这个数线段非常容易，因为 $n$ 只有 $2000$ 所以可以直接暴力做二维偏序。

然后基本上就做完了，复杂度 $O(n^2)$，需要注意一些细节。
```cpp
#include<cstdio>
#include<cctype>
const int M=2005;
int n,S1[M][M*2],S2[M][M*2],dp[M][M],p1[M],p2[M];
inline char read_c(){
	char s;while(!isalpha(s=getchar()));return s;
}
inline int read(){
	int n(0);char s;while(!isdigit(s=getchar()));while(n=n*10+(s&15),isdigit(s=getchar()));return n;
}
inline int min(const int&a,const int&b){
	return a>b?b:a;
}
signed main(){
	n=read();
	for(int i=1;i<=n*2;++i){
		bool typ=read_c()=='W';(typ?p1:p2)[read()]=i;
	}
	for(int i=1;i<=n;++i)++S1[i][p1[i]],++S2[i][p2[i]];
	for(int i=1;i<=n;++i)for(int j=1;j<=n*2;++j)S1[i][j]+=S1[i-1][j],S2[i][j]+=S2[i-1][j];
	for(int i=1;i<=n;++i)for(int j=1;j<=n*2;++j)S1[i][j]+=S1[i][j-1],S2[i][j]+=S2[i][j-1];
	for(int i=0;i<=n;++i)for(int j=0;j<=n;++j){
		const int&w1=(j?dp[i][j-1]+(i-S1[i][p2[j]-1])+(j?j-1-S2[j-1][p2[j]-1]:0):1e9);
		const int&w2=(i?dp[i-1][j]+(i?i-1-S1[i-1][p1[i]-1]:0)+(j-S2[j][p1[i]-1]):1e9);
		dp[i][j]=!i&&!j?0:min(w1,w2);
	}
	printf("%d",dp[n][n]);
}
```

---

### 题解 5：ARC097E 题解

- 作者：Inzaghi_Luo（UID 820992）
- 发布时间：2024-09-28 18:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rwfblxhc

### 分析
对于这种交换求最小步数的题目，我们只用关心初始和最终状态即可。而我们知道最后两个颜色都是有序的，因此只用看如何把它们合并起来即可。数据范围一眼就是 DP 做，不然不会这么小。

设 $f[i][j]$ 代表放了 $i$ 个黑球和 $j$ 个白球的最小代价。转移比较简单，只是需要维护一下每一个球放的时候会有几个球跑到它前面，预处理一下就可以了。$pls$ 是同颜色的，$oth$ 是异颜色的。
### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN = 2005;
int a[MAXN << 1], wz[MAXN][2], f[MAXN][MAXN], pls[MAXN][2], oth[MAXN][MAXN][2];
int main(){
	int n;
	scanf("%d", &n);
	char ch[3];
	for(int i = 1;i <= 2 * n;i++){
		scanf("%s%d", ch, &a[i]);
		if(ch[0] == 'B') wz[a[i]][0] = i;
		else wz[a[i]][1] = i;
	}
	for(int k = 0;k < 2;k++){
		for(int i = 1;i <= n;i++){
			for(int j = 1;j < i;j++){
				if(wz[j][k] > wz[i][k]) pls[i][k]++;
			}
		}
	}
	for(int k = 0;k < 2;k++){
		for(int i = 1;i <= n;i++){
			for(int j = 1;j <= n;j++){
				oth[i][j][k] = oth[i][j - 1][k];
				if(wz[j][k ^ 1] > wz[i][k]) oth[i][j][k]++;
			}
		}
	}
	for(int i = 0;i <= n;i++){
		for(int j = 0;j <= n;j++){
			if(!i && !j) continue;
			if(!i){
				f[i][j] = f[i][j - 1] + abs(wz[j][1] + pls[j][1] + oth[j][i][1] - i - j);
			}
			else if(!j){
				f[i][j] = f[i - 1][j] + abs(wz[i][0] + pls[i][0] + oth[i][j][0] - i - j);
			}
			else{
				f[i][j] = min(f[i][j - 1] + abs(wz[j][1] + pls[j][1] + oth[j][i][1] - i - j), f[i - 1][j] + abs(wz[i][0] + pls[i][0] + oth[i][j][0] - i - j));
			}
		}
	}
	printf("%d", f[n][n]);
	return 0;
}
```

---

### 题解 6：[绝世好题] AT4132 [ARC097C] Sorted and Sorted

- 作者：Yansuan_HCl（UID 120324）
- 发布时间：2022-09-22 23:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pb5b5xox

## 想法

### Hint 1

有一个重要的转化：交换所需的次数等于**重排后原下标的逆序对数**。（可以把重排后的序列看成需要按照下标排序的序列）这样，抽象的交换操作就转化为具体的逆序对数。

### Hint 2
记颜色为 $i$ 的黑球下标 $b_i$，白球为 $w_i$。**以黑球为主体统计**，则颜色为 $i$ 的黑球构成的**下标逆序对**可能是：

- 和黑球构成的；
- 和重排后值较小而下标较大的白球构成的；
- 和重排后值较大而下标较小的白球构成的。

### Hint 3

考虑**按颜色从小到大依次放入**，这样可以通过“放入和未放入”判断大小关系。

## 题解

把同色球的逆序对单独处理，不影响答案。此后，一个黑球的逆序对默认为和其他白球的。

可以 dp. 设 $f(i,j)$ 为第 $i$ 个黑球放在第 $i+j$ 个位置（即有 $j$ 个白球）。有 $f(i,j) \gets \min\{f(i,j-1),f(i-1,j)+g(i,j)\}$，其中 $g(i,j)$ 为把第 $i$ 个黑球放在第 $i+j$ 个位置产生的逆序对数。

$g(i,j)$ 可以 $O(n^2)$ 预处理。

## 代码

```cpp
const int N = 4005;
int n;
char c[N]; int a[N];

int f[N][N], g[N][N];
int pB[N], pW[N];

int main() {
    rd(n);
    U (i, 1, n * 2) {
        scanf("%c%d\n", c + i, a + i);
        if (c[i] == 'B') pB[a[i]] = i;
        else pW[a[i]] = i;
    }
    
    // 排序后，原下标的逆序对数
    // 计算每个黑球的贡献
    // 考虑把第 i 个黑球放在 i + j
    // 会和：
    // - 黑数字大于 i, 下标小于 
    // - 黑数字小于 i, 下标大于
    // - 白数字大于 j, 下标小于
    // - 白数字小于等于 j, 下标大于
    // 大力预处理？

    U (i, 1, n) {
        int cnt = 0;
        U (j, 1, n) cnt += pW[j] < pB[i];
        U (j, 0, n) {
            g[i][j] = cnt;
            cnt -= pW[j + 1] < pB[i];
            cnt += pW[j + 1] > pB[i];
        }
    }

    ms(f, 0x3f);
    U (i, 0, n) f[0][i] = 0;
    int ans = 0;
    U (i, 1, n)
        U (j, 1, i - 1)
            ans += (pB[i] < pB[j]) + (pW[i] < pW[j]);
    U (i, 1, n) U (j, 0, n) {
        int x = j ? f[i][j - 1] : 0x3f3f3f3f, y = f[i - 1][j] + g[i][j];
        f[i][j] = min(x, y);
    }

    printf("%d", ans + f[n][n]);
}
```

---

### 题解 7：题解：AT_arc097_c [ARC097E] Sorted and Sorted

- 作者：banglee（UID 681292）
- 发布时间：2026-07-17 07:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vapqt83n

模拟赛 T6。

## Part 1

暴力。

考虑枚举最终序列中哪些位置放白球。

一共有 $C^N_{2N}$ 种排列方式。确定颜色顺序后，每个位置对应的具体球也就确定了。最少相邻交换次数就是所得序列的逆序对数量，这里可以 $O(N^2)$ 计算。

时间复杂度为 $O(C^N_{2N} N^2)$。

~~原本想放暴力代码的但是没保存不见了。~~

## Part 2

暴力的瓶颈在于，许多的排列方式都有着相同的前缀。例如，只要确定了前 $i$ 个白球和前 $j$ 个黑球，后面可以选择的球就是完全相同的，所以没有必要区分之前用的是哪种排列方式。

考虑 dp。我们定义 $dp[i][j]$ 表示将前 $i$ 个白球和前 $j$ 个黑球放入最终序列前 $i+j$ 个位置时，需要的最少交换次数。

当状态为 $(i,j)$ 时，下一步就有两种选择，在下一个位置放白球或黑球。

放 $W_{i+1}$ 时，新增的白黑逆序对数为

$$
f_W(i+1,j)=|\{k\le j:\operatorname{pos}_B[k]>\operatorname{pos}_W[i+1]\}|+|\{k>j:\operatorname{pos}_B[k]<\operatorname{pos}_W[i+1]\}|
$$

前一项是已放入的黑球中原位置在 $W_{i+1}$ 右边的，后一项是未放入的黑球中原位置在 $W_{i+1}$ 左边的。放 $B_{j+1}$ 时的代价同理。

我们发现同色球之间的逆序对与排列方式无关，所以单独预处理即可；白黑之间的逆序对由 dp 最小化。转移方程为 $dp[i][j]=\min(dp[i-1][j]+f_W(i,j),dp[i][j-1]+f_B(j,i))$，暴力计算每次就是 $O(N)$。

时间复杂度为 $O(N^3)$。

:::info[$O(N^3)$ 代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,b[2005],pw[2005],pb[2005],dp[2005][2005];
char a[2005];
inline int cal1(int i,int j) {
	int cnt=0;
	for (int k=1;k<pw[i];k++) {
		if (a[k]=='W') {
			if (b[k]>i) cnt++;
		}
		else {
			if (b[k]>j) cnt++;
		}
	}
	return cnt;
}
inline int cal2(int i,int j) {
	int cnt=0;
	for (int k=1;k<pb[j];k++) {
		if (a[k]=='W') {
			if (b[k]>i) cnt++;
		}
		else {
			if (b[k]>j) cnt++;
		}
	}
	return cnt;
}
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n;
	for (int i=1;i<=2*n;i++) {
		cin>>a[i]>>b[i];
		if (a[i]=='W') pw[b[i]]=i;
		else pb[b[i]]=i;
	}
	memset(dp,0x3f,sizeof(dp));
	dp[0][0]=0;
	for (int i=0;i<=n;i++)
		for (int j=0;j<=n;j++) {
			if (i==0 && j==0) continue;
			if (i>0) dp[i][j]=min(dp[i][j],dp[i-1][j]+cal1(i,j));
			if (j>0) dp[i][j]=min(dp[i][j],dp[i][j-1]+cal2(i,j));
		}
	cout<<dp[n][n];
	return 0;
}
```
:::

## Part 3

我们发现 $O(N^3)$ 的做法的瓶颈在于每一次都要重新计算一遍代价。考虑预处理。

对于固定的 $i+1$，我们观察 $f_W(i+1,j)$ 关于 $j$ 的变化：从 $j-1$ 到 $j$，$B_j$ 由“未放入”变为“已放入”，

$$
f_W(i+1,j)=f_W(i+1,j-1)+
\begin{cases}
+1&\operatorname{pos}_B[j]>\operatorname{pos}_W[i+1]\\
-1&\operatorname{pos}_B[j]<\operatorname{pos}_W[i+1]
\end{cases}
$$

注意边界 $f_W(i+1,0)=|\{k:\operatorname{pos}_B[k]<\operatorname{pos}_W[i+1]\}|$。

对于每个 $i+1$，递推一遍是 $O(N)$ 的，全部预处理 $O(N^2)$，$f_B$ 同理。这样每次转移就是 $O(1)$。

时间复杂度降为 $O(N^2)$。

:::info[$O(N^2)$ 代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=2005;
int n,pw[maxn],pb[maxn],dp[maxn][maxn];
int sumw[maxn][maxn],sumb[maxn][maxn];
int cntw[maxn],cntb[maxn];
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n;
	for (int i=1;i<=2*n;i++) {
		char c;
		int x;
		cin>>c>>x;
		if (c=='W') pw[x]=i;
		else pb[x]=i;
	}
	for (int i=1;i<=n;i++) {
		int cnt=0;
		for (int j=1;j<=n;j++) {
			if (pw[j]<pw[i] && j>i) cnt++;
			sumb[i][j]=sumb[i][j-1]+(pb[j]<pw[i]);
		}
		cntw[i]=cnt;
	}
	for (int i=1;i<=n;i++) {
		int cnt=0;
		for (int j=1;j<=n;j++) {
			if (pb[j]<pb[i] && j>i) cnt++;
			sumw[i][j]=sumw[i][j-1]+(pw[j]<pb[i]);
		}
		cntb[i]=cnt;
	}
	memset(dp,0x3f,sizeof(dp));
	dp[0][0]=0;
	for (int i=0;i<=n;i++)
		for (int j=0;j<=n;j++) {
			if (i==0 && j==0) continue;
			if (i>0) dp[i][j]=min(dp[i][j],dp[i-1][j]+cntw[i]+(sumb[i][n]-sumb[i][j]));
			if (j>0) dp[i][j]=min(dp[i][j],dp[i][j-1]+cntb[j]+(sumw[j][n]-sumw[j][i]));
		}
	cout<<dp[n][n];
	return 0;
}
```
:::

---

### 题解 8：题解：AT_arc097_c [ARC097E] Sorted and Sorted

- 作者：OrangeJuice9（UID 936554）
- 发布时间：2026-05-14 11:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dkei9nua

### 思路
一个朴素动归啊。  
我们设 $dp_{i,j}$ 为当前已经放了前 $i$ 个白色，前 $j$ 个黑色并且有序的最小花费。  
因为同种颜色的逆序对一定会交换，所以我们不妨把它看作放元素。  
这样比它大的会被它挤到后面去，做到最后就可以满足题面要求。  
我们设 $sumb_{i,j}$ 为在 $i$ 号位置前面，有多少个黑色的数小于等于 $j$。  
这样我们就可以把它看成一个二维前缀和来实现，再用同样的方法维护一下 $sumw$ 即可。  
那这两个数组有什么用呢？  
我们在转移 $dp_{i,j}$ 时，一定是从 $dp_{i,j-1}$ 或 $dp_{i-1,j}$ 之中转移过来。  
新转移的数一定时放到现在维护序列的最后面，这样答案就与距离相关。  
但是这个数有可能会被之前放入的向后挤。所以我们可以使用这两个数组来维护被向后挤了多少次。  
剩余细节情况代码。

### code
```cpp
#include<bits/stdc++.h>
//#define int long long
using namespace std;
int n,a[4002],sumb[4002][2002],sumw[4002][2002],dp[2002][2002],visw[2002],visb[2002]; //前i个数，有多少个<=j的数  
char c[4002];
//dp[i][j]:前i个白，前j个黑 
signed main()
{
	cin>>n;
	n*=2;
	for(int i=1;i<=n;i++)
	{
		cin>>c[i]>>a[i];
		if(c[i]=='W') sumw[i][a[i]]++,visw[a[i]]=i;
		else sumb[i][a[i]]++,visb[a[i]]=i;
		for(int j=1;j<=n/2;j++)
		{
			sumw[i][j]+=sumw[i-1][j]+sumw[i][j-1]-sumw[i-1][j-1];
			sumb[i][j]+=sumb[i-1][j]+sumb[i][j-1]-sumb[i-1][j-1];
		}
	}
	for(int i=0;i<=n/2;i++)
		for(int j=0;j<=n/2;j++)
		{
			dp[i][j]=1e9;
			if(i!=0) dp[i][j]=dp[i-1][j]+visw[i]-sumw[visw[i]][i]-sumb[visw[i]][j];
			if(j!=0) dp[i][j]=min(dp[i][j],dp[i][j-1]+visb[j]-sumb[visb[j]][j]-sumw[visb[j]][i]);
			if(i==j&&j==0) dp[i][j]=0;
//			cout<<i<<" "<<j<<" "<<dp[i][j]<<"\n";
		}
	cout<<dp[n/2][n/2];
	return 0;
}
```

---

### 题解 9：题解：AT_arc097_c [ARC097E] Sorted and Sorted

- 作者：ChenZaiZe001（UID 932104）
- 发布时间：2026-02-28 14:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iuxio615

## 题意描述
有 $N$ 个白球、$N$ 个黑球排成一排，分别编号 $1\sim N$。初始时第 $i$ 个位置是颜色为 $c_i$、编号为 $a_i$ 的球（$\texttt W$ 表示白球，$\texttt B$ 表示黑球）。

求至少**交换相邻两球**多少次，使所有白球编号递增，黑球编号递增。

$N\le2000$。

## 题解
如果只有一种颜色的球，想要排序是简单的。编号为 $i,j$ 的两个球会交换位置当且仅当 $i<j$ 且 $i$ 在原序列中的位置比 $j$ 靠后。这就是经典的逆序对问题。

对于两种颜色的问题，我们可以类比**选择排序**的过程。每次我们可以选择还没被选的编号最小的白球或黑球，放入最终序列的末尾，并统计有多少球**在排序后序列中位于当前球之前，但在原序列中位于当前球之后**。这就是二维偏序模型，设 $cnt_{\texttt W/\texttt B,i,j}$ 表示原序列在位置 $i$ 之后（含），有多少个编号小于等于 $j$ 的白/黑球。则有转移：
$$cnt_{color,i,j}=cnt_{color,i+1,j}+[c_i=color\land a_i\le j]$$
设编号为 $i$ 的白/黑球在原序列中的位置为 $pos_{\texttt W/\texttt B,i}$。设 $f_{i,j}$ 表示编号为 $1\sim i$ 的白球和编号为 $1\sim j$ 的黑球已经排好序，此时的最小交换次数。

若这一步放的是编号为 $i$ 的白球（方便起见设 $p=pos_{\texttt W,i}$），则在原序列中位于当前球之后的、编号在 $[1,i-1]$ 的白球和编号在 $[1,j]$ 的黑球都贡献 $1$：
$$f_{i-1,j}+cnt_{\texttt W,p,i-1}+cnt_{\texttt B,p,j}\to f_{i,j}$$
若这一步放的是编号为 $j$ 的黑球（方便起见设 $p=pos_{\texttt B,j}$），则在原序列中位于当前球之后的、编号在 $[1,i]$ 的白球和编号在 $[1,j-1]$ 的黑球都贡献 $1$：
$$f_{i,j-1}+cnt_{\texttt W,p,i}+cnt_{\texttt B,p,j-1}\to f_{i,j}$$
最终取两者的较小值。

初始状态 $f_{0,0}=0$，答案为 $f_{N,N}$。

时间复杂度 $O(N^2)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[4010],pos[2][2010],cnt[2][4010][2010],f[2010][2010];
char c[4010];
int main(){
	while(~scanf("%d",&n)){
		for(int i=1;i<=2*n;i++){
			scanf("%s%d",&c[i],&a[i]);
			if(c[i]=='W') pos[0][a[i]]=i;
			else pos[1][a[i]]=i;
		}
		memset(cnt,0,sizeof(cnt));
		for(int i=2*n;i>=1;i--)
			for(int j=1;j<=n;j++){
				cnt[0][i][j]=cnt[0][i+1][j]+(c[i]=='W'&&a[i]<=j);
				cnt[1][i][j]=cnt[1][i+1][j]+(c[i]=='B'&&a[i]<=j);
			}
		memset(f,0x3f,sizeof(f));
		f[0][0]=0;
		for(int i=0;i<=n;i++)
			for(int j=0;j<=n;j++){
				if(i) f[i][j]=min(f[i][j],f[i-1][j]+cnt[0][pos[0][i]][i-1]+cnt[1][pos[0][i]][j]);
				if(j) f[i][j]=min(f[i][j],f[i][j-1]+cnt[0][pos[1][j]][i]+cnt[1][pos[1][j]][j-1]);
			}
		printf("%d\n",f[n][n]);
	}
}
```

---

### 题解 10：AT4132 [ARC097C] Sorted and Sorted

- 作者：loveJY（UID 76990）
- 发布时间：2020-11-30 10:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xim03jh8

AT4132 [ARC097C] Sorted and Sorted

主要是难以发现是dp

因为我们放入的黑白球一定是权值单调递增的,所以说

$f_{i,j}$表示放入了前i个白球,前j个黑球的最小代价

然后转移考虑放入第i个白球和第j个黑球的取min

$$f_{i,j}=min{f_{i-1,j}+costw_{i-1,j},f_{i,j-1}+costb_{i,j-1}}$$

这样我们要预处理后面那个数组....就是放入白球和黑球在这个状态下的代价的增量

costw?

发现是挺难的...不能直接计算

因为我们要考虑的是所有都排好之后的代价(不会超过$n^2$),显然这里就不能很劣....比方说直接位置相减

因为你想我们dp相当于dp出原序列一个操作顺序,而我们要的就是按照这个操作顺序一定能得到一组合法的构造解

所以说拆成这一步就是考虑在之前基础上再放上一个球

$$costw_{i,j}=costw_{i,.j-1}+pb_{j}>pw_{i+1}$$

$$costb_{i,j}=costw_{i-1,j}+pb_{j+1}<pw_{i}$$

而这样我们初值$costw_{i,0}$怎么搞啊

发现其实就是逆序对增量...注意是增量,因为我们的定义就是放入$i+1$额外代价

下面是代码

code:

```cpp

#include<bits/stdc++.h>
using namespace std;
const int MAXN = 2006;
char s[MAXN];
int n, a[MAXN * 2], pw[MAXN * 2], pb[MAXN * 2], N, c[MAXN * 2];
int cost1[MAXN][MAXN], cost2[MAXN][MAXN];
int f[MAXN][MAXN];
inline void init1() {
	for(int i = 0; i < n; ++i) {
		for(int j = i + 1; j <= n; ++j) {
			cost1[i][0] += (pw[j] < pw[i + 1]);
		}
	}
	for(int j = 0; j < n; ++j) {
		for(int i = j + 1; i <= n; ++i) {
			cost2[0][j] += (pb[j + 1] > pb[i]);
		}
	}
	return;
}

inline void init() {
	init1();
	for(int i = 0; i < n; ++i) {
		for(int j = 1; j <= n; ++j) {
			cost1[i][j] = cost1[i][j - 1] + (pw[i + 1] < pb[j]);
		}
	}
	for(int j = 0; j < n; ++j) {
		for(int i = 1; i <= n; ++i) {
			cost2[i][j] = cost2[i - 1][j] + (pw[i] > pb[j + 1]);
		}
	}
	return ;
}

inline void solve() {
	memset(f, 0x3f3f3f3f, sizeof(f));
	f[0][0] = 0;
	for(int i = 0; i <= n; ++i) {
		for(int j = 0; j <= n; ++j) {
			if(i)
				f[i][j] = min(f[i - 1][j] + cost1[i - 1][j], f[i][j]);
			if(j)
				f[i][j] = min(f[i][j - 1] + cost2[i][j - 1], f[i][j]);
		}
	}
	printf("%d\n", f[n][n]);
	return ;
}

int main() {
	scanf("%d", &n);
	N = 2 * n;
	for(int i = 1; i <= N; ++i) {
		scanf("%s", s);
		c[i] = s[0] == 'B' ? 0 : 1;
		scanf("%d", &a[i]);
		if(c[i] == 0)pb[a[i]] = i;
		else pw[a[i]] = i;
	}
	init();//预处理cost数组
	solve();//dp
	return 0;
}



```

---

