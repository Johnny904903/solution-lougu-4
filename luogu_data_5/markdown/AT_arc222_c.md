# AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc222_c

## 题目描述

有一个 $N \times N$ 的网格，其中 $N$ 是一个不小于 $2$ 的整数。对于 $1 \leq i, j \leq N$，第 $i$ 行（自顶向下）、第 $j$ 列（自左向右）的格子标记为 $(i, j)$。

初始时，所有格子都是黑色的。对于每个格子 $(i,j)$，若要将其颜色由黑变白，需要支付 $A_{i,j}$ 的费用。

Alice 和 Bob 用这张网格和一个棋子进行游戏。游戏包含以下三个步骤：

#### 步骤 1

裁判指定棋子的初始位置。

#### 步骤 2

Alice 可以进行如下操作任意多次（也可以一次都不做）：

- 任选一个黑色格子 $(i, j)$，支付 $A_{i,j}$ 的费用，将该格子变为白色。

#### 步骤 3

将棋子放在步骤 1 中指定的起始格子。然后，从 Alice 开始，Alice 和 Bob 轮流移动棋子。

- 在 Alice 的回合，Alice 必须将棋子移动到相邻的**左侧或右侧**的格子。
- 在 Bob 的回合，Bob 必须将棋子移动到任意相邻的**上、下、左或右**方向的格子。

棋子不能被移动到网格外。

步骤 3 在 Alice 和 Bob 各自操作完 $10^{10}$ 次后立即结束。

在步骤 3 结束时，如果棋子位于白色格子上，则 Alice 获胜；如果棋子位于黑色格子上，则 Bob 获胜。在步骤 3 中，Alice 和 Bob 都会采取最优策略以追求自己的胜利。

对于每一个起始格子 $(h, w)$，求 Alice 至少需要在步骤 2 支付多少总费用，才能保证无论 Bob 如何操作，最终获胜。

给出 $T$ 组测试用例，求解每组用例的答案。

## 输入格式

输入从标准输入读取，格式如下：

> $T$  $\mathrm{case}_1$  $\mathrm{case}_2$  $\vdots$  $\mathrm{case}_T$

每组测试用例的输入格式如下：

> $N$  $A_{1,1}$ $A_{1,2}$ $\ldots$ $A_{1,N}$  
> $A_{2,1}$ $A_{2,2}$ $\ldots$ $A_{2,N}$  
> $\vdots$  
> $A_{N,1}$ $A_{N,2}$ $\ldots$ $A_{N,N}$

## 输出格式

每组测试用例输出 $N$ 行。

对于每组测试用例的第 $h$ 行，按顺序输出 $(h,1),(h,2),\ldots,(h,N)$ 作为初始格子的最小总费用，数字之间用空格分隔。

## 样例

### 样例输入 #1

```text
3
2
1 4
3 2
3
1 2 3
8 9 4
7 6 5
4
0 0 1 0
1 0 1 1
1 1 1 0
0 1 1 1
```

### 样例输出 #1

```text
3 7
7 3
25 20 25
20 25 20
25 20 25
4 3 4 3
4 4 3 5
4 3 4 3
3 4 3 5
```

## 提示

### 样例解释 1

这里对第一组测试样例做说明。

对于 $(h,w) = (1,1)$ 或 $(2,2)$，Alice 只需将 $(1,1)$ 和 $(2,2)$ 格子变为白色。

此时，每次 Bob 操作后，棋子一定在 $(1,1)$ 或 $(2,2)$。换句话说，在 Alice 和 Bob 各执行 $10^{10}$ 步后，棋子必然在 $(1,1)$ 或 $(2,2)$，因此无论怎样移动，Alice 都必赢。此时 Alice 支付的总费用为 $A_{1,1} + A_{2,2} = 1 + 2 = 3$。

对于 $(h,w) = (1,2)$ 或 $(2,1)$，可以验证 Alice 只需将 $(1,2)$ 和 $(2,1)$ 变为白色即可获胜。此时 Alice 支付的总费用为 $A_{1,2} + A_{2,1} = 4 + 3 = 7$。

### 约束条件

- $1 \leq T \leq 10^4$
- $2 \leq N \leq 500$
- $0 \leq A_{i,j} \leq 10^9$
- 所有输入都是整数。
- 所有测试用例中 $N^2$ 的总和不超过 $500^2$。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：KrisX1aoJ1e（UID 784825）
- 发布时间：2026-06-20 00:44
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/c9wopeit

# 题意简述

Alice 和 Bob 在一个 $N \times N(2 \leq N \leq 500)$ 的棋盘上 ~~van~~ 玩游戏。起初棋盘全黑，有一个格子上有一枚棋子，可以选择一些格子涂白，花费代价为对应所有格子权值之和。

随后游戏开始。Alice 先手，只允许将棋子**左移或右移一格**。Bob 后手，可以将棋子**向上、下、左、右任意一个方向移动一格**。不允许将棋子移出界。随后重复前两步，直至两人各走 $10^{10}$ 步后，游戏立即结束。**Bob 执最后一手**。

假设两人绝对聪明，请问最少花费多少代价，能**保证** Alice 获胜？

# 思路分析

## 前言

看似博弈，实则诈骗题。

首先，感谢神犇 @Exalibur 提供指导。讨论时，他表示：

“这不就[数字三角形](https://www.luogu.com.cn/problem/P1216)吗？”

足见其洞察力。我们回到问题。

## 从起点开始

$10^{10}$ 其实就是走足够多且有限步的意思。

显然不能一个格子都不涂白。那么哪些格子必须涂呢？不妨从特殊的情况考虑起来。

起始位置如果不涂白会怎样呢？Alice 无论起手向左还是向右，Bob 都可以在下一手向相反方向移动一次，之后同理。由于最后一手是 Bob 走的，故最终棋子还是落在起始位置，它是黑的，Bob 稳赢。

所以，起始位置必须涂白。

由这个小例子我们就能够开心地发现以下的小性质：只要 Alice 每次落子，落下的位子**上下左右相邻位置都必须涂白**。不然，Bob 就可以美美地把棋子移到上下左右相邻位置任意一个黑格子上，并在之后的回合里把棋子硬控在这个黑格子里，导致 Alice 最终失败。

既然确定起始位置必须是白的，Alice 就可以开始行动了。不妨假设她第一步向左走。

就第一步而言，我们的棋盘形势如下（`#` 表示必然涂白的起始位置，$1$ 表示白色，$0$ 表示黑色，$S$ 表示棋子当前位置）：

```plaintext
...
... 0 0 0 ...
... S # 0 ...
... 0 0 0 ...
... 
```

根据小性质，我们把必须涂白的格子标注好：

```plaintext
...
... 0 1 0 0 ...
... 1 S # 0 ...
... 0 1 0 0 ...
... 
```

## Bob 的操作与 Alice 的反制

假设 Bob 选择左右移动。无论他选择左移还是右移，Alice 下一手都可以 ~~反客为主~~ 右移，让棋子回到上图中 $S$ 位置。如果他只会左右移动，由于 Alice 把棋子硬控在上图 $S$ 处，又要求他执最后一手，他就只能无奈地把棋子移到白格。Alice 胜利。

那实际上 Bob 不会那么蠢。他肯定选择上下移动。不妨假设他上移：

```plaintext
...
... 0 0 0 0 ...
... 0 S 0 0 ...
... 1 0 # 0 ...
... 0 1 0 0 ...
... 
```

Alice 左移的话，我们新补上必须涂白的格子：

```plaintext
...
... 0 1 0 0 0 0 ...
... 1 S 1 0 0 0 ...
... 0 1 0 # 0 0 ...
... 0 0 1 0 0 0 ...
... 
```

如果刚刚她选择右移：

```plaintext
...
... 0 0 0 1 0 0 ...
... 0 0 1 S 1 0 ...
... 0 1 0 # 0 0 ...
... 0 0 1 0 0 0 ...
... 
```

不过，无论她决定左移还是右移，可以确定 Bob 下一手还是不会左移或者右移。他只会选择上下移动，如果继续向上，我们就重复刚才 Alice 的策略。如果他向下（以刚才 Alice 左移为例）的话：

```plaintext
...
... 0 1    0 0 0 0 ...
... 1 0    1 0 0 0 ...
... 0 S(1) 0 # 0 0 ...
... 0 0    1 0 0 0 ...
... 
```

那么，Alice 就可以将棋子向右移动，**回到**这种情形：

```plaintext
...
... 0 1 0 0 0 0 ...
... 1 0 1 0 0 0 ...
... 0 1 S # 0 0 ...
... 0 0 1 0 0 0 ...
... 
```

## 结论

多次手动模拟重复上面的策略，Alice 将把路径一直扩展，直到触及上边界与下边界。当然如果到左边界和右边界必须向边界的内部走。比如以下的一条：

```
... 0 0 1 S 1 0 0 0 ...
... 0 0 0 1 0 1 0 0 ...
... 0 0 0 0 1 0 1 0 ...
... 0 0 0 1 0 1 0 0 ...
... 0 0 1 0 1 0 0 0 ...
```

这样，我们就会惊奇地发现：这样的~~一条天路~~涂色方案，构成了**一条以“白-黑-白”为基本单元构成的路径**。不难证明，这条路径可以保证 Alice 每次先手时都可以把棋子拉回到“路径”中心的黑格上，迫使 Bob 下一手落在白格上。

问题就变成了：给定一个起点，求出这样搭建路径的最小费用。

这个基本单元每次从**上一行或下一行**上一个位置扩展而来时，必须选择整体左移或者右移一格。可以看上面这个图辅助理解。

上下移动……左移……右移……代价最值……

不就是数字金字塔嘛！（傲娇）

## 实现方案

我们设 $c_{i,j}$ 表示位置 $(i,j)$ 的两侧权值之和，以方便计算。注意**最左一列与最右一列要特判**，只能保留棋盘内的部分。

又设 $f_{up\space i,j}$ 表示从最上面一行到当前位置的最小路径构建代价。初始状态 $f_{up\space 1,j} = c_{1,j}(j = 1,2,\dots,N)$。同理设 $f_{down\space i,j}$ 表示从最下面一行到当前位置的最小路径构建代价，初始状态 $f_{down\space N,j} = c_{N,j}(j = 1,2,\dots,N)$。

不难看出，状态转移方程即为：

$$
f_{up\space i,j} = \min(f_{up\space i - 1,j - 1},f_{up\space i - 1,j + 1}) + c_{i,j}
$$

$$
f_{down\space i,j} = \min(f_{down\space i + 1,j - 1},f_{down\space i + 1,j + 1}) + c_{i,j}
$$
 
$j-1,j+1$ 代表从上一行斜左上、斜右上两个格子转移到当前 $(i,j)$。

对于 $(i,j)$ 而言，答案就是

$$
ans_{i,j} = \min(f_{up\space i,j - 1} + f_{down\space i,j - 1} - c_{i,j-1},f_{up\space i,j + 1} + f_{down\space i,j + 1} - c_{i,j+1})
$$

别忘记两部分相加时，斜向中点的 $c_{i,y}$ 被重复计算了一次，需要减去一次（$y=j-1$ 或 $y=j+1$）。

每个子问题时间复杂度 $O(N^2)$，空间复杂度 $O(N^2)$，毫无压力。

# 参考代码

```cpp
#define elif else if
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int MAXN = 505;
const ll INF = 1e18;

ll a[MAXN][MAXN],c[MAXN][MAXN],fup[MAXN][MAXN],fdown[MAXN][MAXN];

int T,n;

void init()
{
	for(int i = 1;i <= n;i++)
		for(int j = 1;j <= n;j++)
			fup[i][j] = fdown[i][j] = INF;
}

int main()
{
	cin>>T;
	while(T--)
	{
		cin>>n;
		init();
		
		for(int i = 1;i <= n;i++)
			for(int j = 1;j <= n;j++)
				cin>>a[i][j];
				
		for(int i = 1;i <= n;i++)
		{
			for(int j = 1;j <= n;j++)
			{
				if(j == 1) c[i][j] = a[i][j + 1]; //边界情况一定要小心！！！
				elif(j == n) c[i][j] = a[i][j - 1];
				else c[i][j] = a[i][j - 1] + a[i][j + 1];
			}
		}	
		
		for(int j = 1;j <= n;j++)
		{
			fup[1][j] = c[1][j];
			fdown[n][j] = c[n][j];
		}
		
		for(int i = 2;i <= n;i++)
		{
			for(int j = 1;j <= n;j++)
			{
				if(j == 1) fup[i][j] = fup[i - 1][j + 1] + c[i][j];
				elif(j == n) fup[i][j] = fup[i - 1][j - 1] + c[i][j];
				else fup[i][j] = min(fup[i - 1][j - 1],fup[i - 1][j + 1]) + c[i][j];
			}
		}
			
		for(int i = n - 1;i >= 1;i--)
		{
			for(int j = 1;j <= n;j++)
			{
				if(j == 1) fdown[i][j] = fdown[i + 1][j + 1] + c[i][j];
				elif(j == n) fdown[i][j] = fdown[i + 1][j - 1] + c[i][j];
				else fdown[i][j] = min(fdown[i + 1][j - 1],fdown[i + 1][j + 1]) + c[i][j];
			}
		}
		
		for(int i = 1;i <= n;i++)
		{
	    	for(int j = 1;j <= n;j++)
	    	{
		        ll ans = INF;
		        if(j > 1) ans = min(ans,fup[i][j - 1] + fdown[i][j - 1] - c[i][j - 1]);
		        if(j < n) ans = min(ans,fup[i][j + 1] + fdown[i][j + 1] - c[i][j + 1]);
	        	cout<<ans<<" ";
	    	}
	    	cout<<"\n";
		}
	}
	return 0;
}
```

如有错误，敬请指正！

---

### 题解 2：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-06-16 20:01
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/f3a2duk1

这题纯粹搞笑来的吧。

---

对手可以上下移动，而你只能左右移动，那么你可以在把每一行选定三个位置把对手困在里面坐牢。

显然你不能够把对手赶去一个指定的位置，不然对面反抗跟你对撞，局面僵住，最后他走到最后一步就逃出去了。

于是监狱上下的形状应当是柱状的。

仔细检查细节，容易发现你每次走完以后都得保证点是监狱的中心，因此是在初始位置的左侧或者右侧相邻点为中心修建监狱。

至于上下移动，容易发现因为先后手交换，你修建的监狱必须将中心选择左右移动一个。

于是对于每个点计算其作为中心的贡献，正着 dp 一遍反着 dp 一遍即可。

测一发样例，发现挂了。

注意到你修建的监狱，每行三格，但是事实上你每次都会把棋子固定在中心，也就是说对面每次移动都会把棋子从中心移开，最终肯定不会停留在中心，故中心可以不染色。

这个优化加上去就对了，剩下的点再取消显然不可能再限制住对方，故得到了最优的构造。

时间复杂度 $O(n^2)$。

多测要清空！

```cpp
inline void solve(){
    int n;
    cin>>n;
    for(int i=1;i<=n+1;i++)
    for(int j=1;j<=n+1;j++)
    dp1[i][j]=dp2[i][j]=0,a[i][j]=0;
    for(int i=1;i<=n;i++)
    for(int j=1;j<=n;j++)
    cin>>a[i][j];
    for(int i=1;i<=n;i++)
    for(int j=1;j<=n;j++)
    b[i][j]=a[i][j-1]+a[i][j+1];
    for(int i=1;i<=n;i++)
    for(int j=1;j<=n;j++)
    if(j==1)dp1[i][j]=b[i][j]+dp1[i-1][j+1];
    else if(j==n)dp1[i][j]=b[i][j]+dp1[i-1][j-1];
    else dp1[i][j]=b[i][j]+min(dp1[i-1][j-1],dp1[i-1][j+1]);
    for(int i=n;i;i--)
    for(int j=1;j<=n;j++)
    if(j==1)dp2[i][j]=b[i][j]+dp2[i+1][j+1];
    else if(j==n)dp2[i][j]=b[i][j]+dp2[i+1][j-1];
    else dp2[i][j]=b[i][j]+min(dp2[i+1][j-1],dp2[i+1][j+1]);
    for(int i=1;i<=n;i++,cout<<'\n')
    for(int j=1;j<=n;j++){
        int ret=1e18;
        if(j>1)ret=min(ret,dp1[i][j-1]+dp2[i][j-1]-b[i][j-1]);
        if(j<n)ret=min(ret,dp1[i][j+1]+dp2[i][j+1]-b[i][j+1]);
        cout<<ret<<' ';
    }
}
// 芙莉莲，这次的讨伐委托你非常努力啊。
// 作为奖励，从这里挑一个你喜欢的吧。

// 首饰吗……
// 要是带我去魔法店的话我会更开心的…
// 那，就这个吧。

// ……

// …怎么了？

// 没事。
```

---

### 题解 3：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-06-16 08:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e34epw1q

严格小于 B。

考虑什么时候 Bob 必输。由于 $10^{10}$ 是偶数，所以肯定是 Bob 走的时候上下右左都不能走或者是白色。

然后 Bob 如果走左右 Alice 可以反着走，于是只有上下操作是有意义的。此时 Bob 走完后 Alice 需要走一步走到上下右左都不能走或者是白色的地方，于是容易发现涂白色的策略：

```
???.#.???????
????.#.??????
?????.#.?????
????.#.??????
```

其中 `.` 是白色，`#` 是黑色，`S` 是起点，方案满足每行只有一个 `#`，每个 `#` 的上下都是 `.`。

起点需要花一步走到 `#`，于是设 $f_{i,j}$ 为考虑 $1\sim i$ 行，第 $i$ 行的 `#` 在 $(i,j)$ 的最小花费，$g_{i,j}$ 为考虑 $i \sim n$ 的情况。

转移是简单的，时间复杂度 $O(Tn^2)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=507;
int n;
int f[N][N];
int g[N][N];
int a[N][N];
inline void solve()
{
	cin>>n;
	for(int i=0;i<=n+1;i++)
		for(int j=0;j<=n+1;j++)a[i][j]=f[i][j]=g[i][j]=0;
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++)
		{
			cin>>a[i][j];
		}
	}
	for(int i=1;i<=n;i++)
	{
		f[i][1]=f[i-1][2]+a[i][2];
		f[i][n]=f[i-1][n-1]+a[i][n-1];
		for(int j=2;j<n;j++)
		{
			f[i][j]=min(f[i-1][j-1],f[i-1][j+1])+a[i][j-1]+a[i][j+1];
		}
	}
	for(int i=n;i;i--)
	{
		g[i][1]=g[i+1][2]+a[i][2];
		g[i][n]=g[i+1][n-1]+a[i][n-1];
		for(int j=2;j<n;j++)
		{
			g[i][j]=min(g[i+1][j-1],g[i+1][j+1])+a[i][j-1]+a[i][j+1];
		}
	}
	for(int i=1;i<=n;i++)
	{
		cout<<g[i][2]+f[i][2]-a[i][1]-a[i][3]<<' ';
		for(int j=2;j<n;j++)
		{
			cout<<min(g[i][j-1]+f[i][j-1]-a[i][j]-a[i][j-2],g[i][j+1]+f[i][j+1]-a[i][j]-a[i][j+2])<<' ';
		}
		cout<<g[i][n-1]+f[i][n-1]-a[i][n]-a[i][n-2]<<' ';
		cout<<'\n';
	}
	
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
}
```
:::

---

### 题解 4：[ARC222C] 2 Directions vs 4 Directions 题解

- 作者：yinbe_swsgroitfh（UID 759152）
- 发布时间：2026-07-04 14:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cp3nfn49

## 思路

首先思考如何造成必胜局面，我们可以发现，当轮到对方移动时，周围若有黑色格子，对方一定会移动到那里，然后不管你怎么走，对方都能走回来，然后对方就赢了，所以每次我们都把对方四个方向都换成白格子，对方使用左右走时我们都能走回来，所以对方唯一有用的破局手段就是向上或下走，此时我们可以向左或向右选择，然后这个时候轮到对方走，我们和上面一样，把对方四个方向都换成白格子，直到走到最上面或者最下面为止，此时我们困住了对方，构造出了必胜局面，我们如果去掉任何一个白格子，对方一定可以移动到那里，所以这已经是最优的方式了，我们可以任意构造一种观察一下，下图以 $\text{.}$ 代表黑色，以 $\text{x}$ 代表白色，以 $\text{S}$ 代表起点。 

```
. . . . . X . X . . . .
. . . . . . X . X . . .
. . . . . X . X . . . .
. . . . . . S . X . . .
. . . . . X . X . . . .
. . . . X . X . . . . .
. . . X . X . . . . . .
```

我们发现，我们可以从起点开始选择向左或向右，每次染白左右两个格子以后向左上或右上走一直走到顶（不能回头向下，因为这样一定不优）、左下或右下走一直走到底（同理不能回头），这样构造出最优解，因为我们一开始可以选择向左或向右走，所以需要两种情况都算出来取最小值。

$c_{i,j}$ 表示 $(i,j)$ 两边格子的费用和，$dp_{i,j,0}$ 表示从 $(i,j)$ 走到最上面时的最小费用，$dp_{i,j,1}$ 表示从 $(i,j)$ 走到最下面时的最小费用，那起点 $(x,y)$ 的最小费用就是 $\min(dp_{x,y-1,1}+dp_{x,y-1,0}-c_{x,y-1},dp_{x,y+1,1}+dp_{x,y+1,0}-c_{x,y+1})$，还要减一次是因为从最上面走到起点左边或右边和从最下面走到起点的左边或右边重复算了一个位置要扣掉。

## 代码

```cpp
#include<iostream>
using namespace std;
int T,n,c[505][505];
long long a[505][505],dp[505][505][2];
int main()
{
	scanf("%d",&T);
	while(T--)
	{
		scanf("%d",&n);
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				scanf("%lld",&a[i][j]);
				dp[i][j][1]=dp[i][j][0]=(1ll<<62); 
			}
		}
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				c[i][j]=0;
				if(j>1)
					c[i][j]+=a[i][j-1];
				if(j<n)
					c[i][j]+=a[i][j+1];
			}
				
		}
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				if(i==1)
					dp[i][j][0]=c[i][j];
				else
				{
					if(j>1)
						dp[i][j][0]=min(dp[i][j][0],dp[i-1][j-1][0]+c[i][j]);
					if(j<n)
						dp[i][j][0]=min(dp[i][j][0],dp[i-1][j+1][0]+c[i][j]);
				}
			}
		}
		for(int i=n;i>=1;i--)
		{
			for(int j=1;j<=n;j++)
			{
				if(i==n)
					dp[i][j][1]=c[i][j];
				else
				{
					if(j>1)
						dp[i][j][1]=min(dp[i][j][1],dp[i+1][j-1][1]+c[i][j]);
					if(j<n)
						dp[i][j][1]=min(dp[i][j][1],dp[i+1][j+1][1]+c[i][j]);					
				}
			}
		}
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				long long ans=(1ll<<62);
				if(j>1)
					ans=min(ans,dp[i][j-1][1]+dp[i][j-1][0]-c[i][j-1]);
				if(j<n)
					ans=min(ans,dp[i][j+1][1]+dp[i][j+1][0]-c[i][j+1]);
				printf("%lld ",ans);
			}
			printf("\n");
		}
	}
	return 0;
}
```
---


update on 2016-11-4 修复一处笔误。

---

### 题解 5：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：CommandSR（UID 844860）
- 发布时间：2026-09-01 15:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/95cx2wak

## Solution

考虑发现最后涂黑的格子构成的局面满足的性质。

手玩一下，假设现在棋子位于 $(i,j)$。Alice 将棋子右移，棋子就位于 $(i,j+1)$。然后 $(i,j),(i,j+2),(i+1,j+1),(i-1,j+1)$ 都是 Bob 可以到的位置，都应该涂黑。

Bob 往左或往右，Alice 就反方向走耗费 Bob 一步。

Bob 往上或往下，因为上下是对称的，所以假设走到了下面的 $(i+1,j+1)$：

- 这个时候 Alice 的策略是选择 $(i,j+1)$ 和 $(i+2,j+1)$ 中的一个移过去。我们不能直接判断 Alice 移到哪里，但是可以确定的是，下一次再走到 $(i+1,j+1)$，Alice 的选择是相同的，否则会增加代价。
- 假设移到了 $(i,j+1)$，那么 $(i-1,j+1)$ 就应该被涂黑。同样地，此时 Bob 往左或往右，Alice 就反方向走耗费 Bob 一步。Bob 往上或往下，你发现这是一个相同的子问题。

因此我们补全这个地图最左边和最右边一列，最后涂黑的格子长这样：

```
owbwbwo
obwbwwo
bwbwwwo
obwbwwo
...
```

其中 `o` 表示实际不存在的边界，`b` 表示黑色，`w` 表示白色。

具体点说就是两个中间空一格的黑色格子，每次向上或下走一格的同时向左或右走一格。

现在唯一的问题是走左还是右，可以直接 dp。

设 $f_{i,j}$ 为从上到下走，当前黑色格子是 $(i,j-2),(i,j)$ 的最小代价。$g_{i,j}$ 为从下往上走的最小代价。查询的时候前缀与后缀拼一起即可。

## Code

注意 corner，注意清空。

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define pb push_back
#define sz(x) ((int)x.size())
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
#define FIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
void ckmax(int &x,int y) {x=(x>y)?(x):(y);}
void ckmin(int &x,int y) {x=(x<y)?(x):(y);}
const int inf = 0x3f3f3f3f3f3f3f3f;
int n, a[505][505], f[505][505], g[505][505];
void sol() {
	cin >> n;
	F(i, 0, n+1) a[i][n+1] = a[n+1][i] = g[n+1][i] = f[0][i] = 0;
	F(i, 1, n) F(j, 1, n) cin >> a[i][j];
	F(i, 1, n) F(j, 2, n+1) {
		f[i][j] = inf;
		if (j >= 3) ckmin(f[i][j], f[i-1][j-1] + a[i][j] + a[i][j-2]);
		if (j <= n) ckmin(f[i][j], f[i-1][j+1] + a[i][j] + a[i][j-2]);
	}
	D(i, n, 1) F(j, 2, n+1) {
		g[i][j] = inf;
		if (j >= 3) ckmin(g[i][j], g[i+1][j-1] + a[i][j] + a[i][j-2]);
		if (j <= n) ckmin(g[i][j], g[i+1][j+1] + a[i][j] + a[i][j-2]);
	}
	F(i, 1, n) {
		F(j, 1, n) {
			if (j == 1) cout << f[i][j+2] + g[i][j+2] - a[i][j] - a[i][j+2] << ' ';
			else if (j == n) cout << f[i][j] + g[i][j] - a[i][j] - a[i][j-2] << ' ';
			else cout << min(f[i][j+2] + g[i][j+2] - a[i][j] - a[i][j+2], f[i][j] + g[i][j] - a[i][j] - a[i][j-2]) << ' ';
		}
		cout << '\n';
	}
}
signed main() {
	FIO
	int T = 1; cin >> T;
	F(_, 1, T) sol();
	return 0;
}
```

---

### 题解 6：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-06-22 21:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/502c3dox

容易发现 Alice 需要保证每一步都走到四周全是白点的位置上。因为如果有一步让 Bob 走到了黑点上，那么后面的操作 Bob 都可以走 Alice 的反方向。

我们称四周全是白点的位置为合法点。

由于 Bob 如果往左右走，Alice 总可以走反方向，所以对于 Bob 只有上下操作是有意义的。

考虑若 Bob 向上/下走了一步后，你需要保证左右至少要有一个合法点并走到那里，所以限制就变成了需要保证对于每一行都有至少一个合法点，且相邻两行间的合法点纵坐标差为 1。

画成图就是这样：

```
......#.#...
.....#.#....
......#.#...
.....#.#....
....#.#.....
```

于是我们只需要从上往下和从下往上分别对这个结构进行 DP，对于每个位置的答案就把两个 DP 值合并即可。

时间复杂度 $\mathcal O(n^2)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned ll
const int N=505;
ll a[N][N],f[N][N],g[N][N];
int n,T;
ll cr(int x,int y){
	ll res(0);
	if(y-1>0)res+=a[x][y-1];
	if(y+1<=n)res+=a[x][y+1];
	if(x+1<=n)res+=a[x+1][y];
	return res;
}
ll cl(int x,int y){
	ll res(0);
	if(y-1>0)res+=a[x][y-1];
	if(y+1<=n)res+=a[x][y+1];
	if(x-1>0)res+=a[x-1][y];
	return res;
}
ll Find(int x,int y){
	ll res=cl(x,y)+cr(x,y);
	if(y>1)res-=a[x][y-1];
	if(y<n)res-=a[x][y+1];
	return f[x][y]+g[x][y]-res;
}
void solve(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i)
		for(int j=1;j<=n;++j)
			scanf("%lld",&a[i][j]);
	for(int i=1;i<=n;++i)
		f[1][i]=cr(1,i),g[n][i]=cl(n,i);
	for(int i=2;i<=n;++i)
		for(int j=1;j<=n;++j){
			f[i][j]=1e18;
			if(j>1)f[i][j]=f[i-1][j-1]+cr(i,j)-a[i][j-1];
			if(j<n)f[i][j]=min(f[i][j],f[i-1][j+1]+cr(i,j)-a[i][j+1]);
		}
	for(int i=n-1;i;--i)
		for(int j=1;j<=n;++j){
			g[i][j]=1e18;
			if(j>1)g[i][j]=g[i+1][j-1]+cl(i,j)-a[i][j-1];
			if(j<n)g[i][j]=min(g[i][j],g[i+1][j+1]+cl(i,j)-a[i][j+1]);
		}
	for(int i=1;i<=n;++i){
		for(int j=1;j<=n;++j){
			ll res=1e18;
			if(j>1)res=Find(i,j-1);
			if(j<n)res=min(res,Find(i,j+1));
			printf("%lld ",res);
		}
		puts("");
	}
}
int main(){
	scanf("%d",&T);
	while(T--)
		solve();
	return 0;
}
```

::::

---

### 题解 7：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-06-18 13:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4vqdagk5

> 给定 $n\times n$ 的网格，初始所有格子均为黑色，将其染白的代价为 $a_{i,j}$，
>
> Alice 选择一些格子染白，随后进行 $10^{10}$ 轮游戏，每轮 Alice 和 Bob 依次行动：
>
> 1. Alice 将棋子向左或向右移动一格；
> 2. Bob 将棋子向上、下、左、右任意移动一格。
>
> 不允许越界移动，若最后棋子位于白色格子，Alice 获胜，否则 Bob 获胜。
>
> $T$ 组数据，询问如果将棋子的初始位置设为 $(h,w)$，Alice 要保证自己必胜支付的最小代价。
>
> $1\le T\le 10^4,2\le n\le 500,0\le a_{i,j}\le 10^9$。

假设 Alice 染白的格子集合为 $W$，定义 $S_t$ 表示还剩 $t$ 轮时 Alice 能保证最终落在白格上的所有起始位置，显然 $S_0=W$。

考虑如何从 $S_{t-1}$ 求 $S_t$，对于格子 $x=(i,j)$，如果要让 $x\in S_t$，那么要存在与 $x$ 横向相邻的 $c$，使得 $c$ 的所有相邻格都属于 $S_{t-1}$（满足条件的 $c$ 我们称之为**关键格**），因为 $x$ 也是 $c$ 的相邻格，所以如果 $c$ 满足条件，那么推出 $x\in S_{t-1}$，进而 $S_{t}\sube S_{t-1}\sube \cdots \sube S_0=W$。

也就是说，一个位置如果能保证经过若干轮后获胜，那么这个位置本身一定已经被染白。

考虑每个**关键格** $c=(i,j)$，当 Alice 将棋子移动到**关键格**，Bob 可以移动到 $(i,j-1),(i,j+1),(i-1,j),(i+1,j)$：

- 若 Bob 移动到 $(i,j-1)/(i,j+1)$，Alice 可以将其移回 $c$。

- 若 Bob 移动到 $(i-1,j)$，那么 Alice 只能选择 $(i-1,j-1)/(i-1,j+1)$ 作为新的**关键格**。
- 若 Bob 移动到 $(i+1,j)$，同理 Alice 只能选择 $(i+1,j-1)/(i+1,j+1)$ 作为新的**关键格**。

因为轮数很多，所以每行一定都会有**关键格**，于是**关键格**会形成一个形如 $(1,p_1),(2,p_2),\cdots,(n,p_n)$ 的序列，其中 $p_i\in [1,n]\land |p_{i+1}-p_i|=1$。

于是对于起点 $(h,w)$，我们只需要选一个代价最小的，经过 $(h,w-1)/(h,w+1)$ 的**关键格**序列即可。

**关键格**序列的代价时容易计算的，令 $val_{i,j}=[j>1]a_{i,j-1}+[j<n]a_{i,j+1}$，也就是 $(i,j)$ 成为**关键格**只算第 $i$ 行的代价，然后做前后缀 dp，$f_{i,j}$ 表示前 $i$ 行选好**关键格**且 $(i,j)$ 为**关键格**的最小代价（只用算行代价因为根据 $|p_{i+1}-p_i|=1$，$(i,j)$ 上方的格子一定被染白），$g_{i,j}$ 同理。

最后合并即可。

时间复杂度 $\mathcal{O}(Tn^2)$。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
using namespace std;
const int MAXN = 5e2 + 10;
const ll inf = 0x3f3f3f3f3f3f3f3f;

int n;
ll a[MAXN][MAXN],val[MAXN][MAXN];
ll f[MAXN][MAXN],g[MAXN][MAXN];

int main(){
    int Num;
    scanf("%d",&Num);
    while(Num--){
        scanf("%d",&n);
        FL(i,1,n) FL(j,1,n) scanf("%lld",&a[i][j]);
        FL(i,1,n) FL(j,1,n) val[i][j]=(j>1)*a[i][j-1]+(j<n)*a[i][j+1];
        FL(j,1,n) f[1][j]=val[1][j];
        FL(i,2,n)
            FL(j,1,n)
                f[i][j]=min((j>1?f[i-1][j-1]:inf),(j<n?f[i-1][j+1]:inf))+val[i][j];
        FL(j,1,n) g[n][j]=val[n][j];
        FR(i,n-1,1)
            FL(j,1,n)
                g[i][j]=min((j>1?g[i+1][j-1]:inf),(j<n?g[i+1][j+1]:inf))+val[i][j];
        FL(i,1,n)
            FL(j,1,n)
                printf("%lld%c",min((j>1?(f[i][j-1]+g[i][j-1]-val[i][j-1]):inf),(j<n?(f[i][j+1]+g[i][j+1]-val[i][j+1]):inf))," \n"[j==n]);
    }
}
```

---

### 题解 8：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：cyq32ent（UID 435347）
- 发布时间：2026-06-16 18:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l4u7zm8a

由于回合次数足够长，所以 Alice 必须预先把 Bob 可能的所有落点染成白色。Alice 可以采取以下策略：选择所有 $(i,c_i)$，其中 $|c_i-c_{i-1}|=1$；将其左侧及右侧的格子染成白色。这样，无论 Bob 如何走，Alice 都可以在下一步走到某个 $(i,c_i)$ 上。如果我们选定 $(i,c_i)$，那么我们带来的费用为 $A_{i,c_i-1}+A_{i,c_i+1}$。我们可以用 DP 预处理从任意格子到顶行的最小总费用 $V_{i,j}$，以及到底行的最小总费用 $D_{i,j}$。因此，从 $(h,w)$ 出发获胜的总的最小费用即经过 $(h,w-1)$ 或 $(h,w+1)$ 的费用最小值。

```cpp
#include<bits/stdc++.h>
using namespace std;
int N;long long a[555][555],w[555][555],v[555][555],d[555][555],mi;
int main(){
	for(int i=0;i<=505;i++)for(int j=0;j<=505;j++)v[i][j]=d[i][j]=1e18;
	int t;cin>>t;while(t--){
		for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)w[i][j]=a[i][j]=0,d[i][j]=v[i][j]=1e18;
		cin>>N;for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)cin>>a[i][j];
		for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)w[i][j]=a[i][j-1]+a[i][j+1];
		for(int i=1;i<=N;i++)v[1][i]=w[1][i];
		for(int i=2;i<=N;i++)for(int j=1;j<=N;j++)v[i][j]=w[i][j]+min({(long long)(1e18),v[i-1][j-1],v[i-1][j+1]});
		for(int i=1;i<=N;i++)d[N][i]=w[N][i];
		for(int i=N-1;i;i--)for(int j=1;j<=N;j++)d[i][j]=w[i][j]+min({(long long)(1e18),d[i+1][j-1],d[i+1][j+1]});
		for(int i=1;i<=N;i++,cout<<endl)for(int j=1;j<=N;j++){
			cout<<min(v[i][j+1]+d[i][j+1]-w[i][j+1],v[i][j-1]+d[i][j-1]-w[i][j-1])<<' ';
		}
		
	}
	return 0;
}
```

---

### 题解 9：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：Loop1st（UID 766517）
- 发布时间：2026-11-02 14:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0b1tnuyn

依旧不会青题。

首先这个 B 后手非常麻烦，我们考虑什么时候 B 最后一步一定输，相当于当前格子周围全是白格。那么现在可以转化为，先让 A 往左或往右走一步，然后 B 先手操作，A 的目标变为要求最终格子周围全是白格。

考虑刻画操作，A 是可以在左右方向上限制 B 的，如果 B 上次走的是左右方向，A 完全可以走反方向回到原地。我们显然需要把 B 经过的所有点的周围都染白， 那么现在考虑如何让 B 的轨迹周围的点尽量少，此时显然 A 一定会取消 B 的每一次左右走，当 B 往上下走时 A 有一次左右走的机会，那么最后的轨迹形如：
```
.#.
 .#.
.#.
 .#.
  .#.
```
其中 `.` 表示白色，`#` 表示经过的点，也就是每次跨越行时列会恰好相邻一格，这个结构是可以直接 DP 求出的，所以可以做到 $\mathcal{O}(n^2)$。

---

### 题解 10：题解：AT_arc222_c [ARC222C] 2 Directions vs 4 Directions

- 作者：sto___orz（UID 1004245）
- 发布时间：2026-11-01 16:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/56o1a0ez

不是，什么叫 $n \leq 500$ 但是时间复杂度是 $O(n^2)$。

首先不妨假设 Alice 会向右走，那么此时有哪些点需要被染成白色呢？当然就是与**现在** Alice 所在格子相邻的那些格子了！

那么现在，Bob 再只使用向左或者是向右走就是没有意义的了，因为 Alice 一定可以通过走相反的方向使得最后落在白色格子上。

所以 Bob 一定会向上或者向下走。如果 Bob 向上走，那么此时 Alice 就又可以选择向左走或者是向右走，然后再把与此时 Alice 所在格子相邻且还**未被染白**的点给染白。然后 Bob 再往上走，Alice 再选择往左走还是往右走，以此类推，直到走到第一行。

那么不妨记 Alice 走的格子为方点，方点的周围四个格子为圆点，每个方点只会从左上方或者右上方转移过来，然后我们就是要算合法的路径上的圆点的最小的价值之和，这显然可以 dp。

然后再像这样把下面的最小价值和也给算出来，最后合并一下。

然后输出的时候要把第一步往左走的情况和第一步往右走的情况取较小值。

时间复杂度 $O(n^2)$。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=505;
int _,n;
int a[N][N];
int dp1[N][N],dp2[N][N];
int calc(int x,int y){
	return dp1[x][y]+dp2[x][y]-a[x-1][y]-a[x+1][y]-a[x][y-1]-a[x][y+1];
} 
void work(){
	cin>>n;
	for(int i=0;i<=n+1;i++)
		for(int j=0;j<=n+1;j++) a[i][j]=0;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++) cin>>a[i][j];
	for(int i=1;i<=n;i++)
		dp1[1][i]=a[1][i-1]+a[1][i+1]+a[2][i];
	for(int i=2;i<=n;i++){
		for(int j=1;j<=n;j++){
			dp1[i][j]=1e17;
			if(j>1) dp1[i][j]=min(dp1[i][j],dp1[i-1][j-1]+a[i][j+1]+a[i+1][j]);
			if(j<n) dp1[i][j]=min(dp1[i][j],dp1[i-1][j+1]+a[i][j-1]+a[i+1][j]);
		}
	}
	for(int i=1;i<=n;i++) dp2[n][i]=a[n][i-1]+a[n][i+1]+a[n-1][i];
	for(int i=n-1;i>=1;i--){
		for(int j=1;j<=n;j++){
			dp2[i][j]=1e17;
			if(j>1) dp2[i][j]=min(dp2[i][j],dp2[i+1][j-1]+a[i][j+1]+a[i-1][j]);
			if(j<n) dp2[i][j]=min(dp2[i][j],dp2[i+1][j+1]+a[i][j-1]+a[i-1][j]);
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			int res=1e17;
			if(j>1) res=min(res,calc(i,j-1));
			if(j<n) res=min(res,calc(i,j+1));
			cout<<res<<' ';
		}
		cout<<'\n';
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>_;
	while(_--) work();
	return 0;
}

```

:::

---

