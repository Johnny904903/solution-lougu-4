# AT_abc442_f [ABC442F] Diagonal Separation 2

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc442_f

## 题目描述

有一个 $N$ 行 $N$ 列的网格。从上往下第 $i$ 行、从左往右第 $j$ 列的方格记为 $(i, j)$。

网格中的每个方格都被涂成白色或黑色。网格的信息由 $N$ 个字符串 $S_1, S_2, \dots, S_N$ 给出。如果 $S_i$ 的第 $j$ 个字符是 `.`，则方格 $(i, j)$ 为白色；如果 $S_i$ 的第 $j$ 个字符是 `#`，则方格 $(i, j)$ 为黑色。

你需要对某些方格进行重新涂色，使得以下两个条件均满足：

1. 对于每一行，都满足以下条件：
   存在一个整数 $k$ ($0 \le k \le N$)，使得该行最左侧的 $k$ 个方格被涂成白色，而该行其余方格被涂成黑色。
2. 对于每一列，都满足以下条件：
   存在一个整数 $k$ ($0 \le k \le N$)，使得该列最上方的 $k$ 个方格被涂成白色，而该列其余方格被涂成黑色。

求满足上述条件所需重新涂色的方格的最小数量。

## 输入格式

输入从标准输入按以下格式给出：
> $N$
> 
> $S_1$
> 
> $S_2$
> 
> $\vdots$
> 
> $S_N$

**限制条件**
- $1 \le N \le 5000$
- $N$ 是整数。
- $S_i$ 是长度为 $N$ 的字符串，由 `.` 和 `#` 组成。

## 输出格式

打印答案。

## 样例

### 样例输入 #1

```text
3
..#
#.#
.#.
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5
..#.#
#..##
###.#
.###.
#....
```

### 样例输出 #2

```text
9
```

## 提示

**样例 1 解释**

你可以通过将方格 $(2,1)$ 重新涂成白色，并将方格 $(3,3)$ 重新涂成黑色来满足条件。

## 题解（共 30 篇，已抓取 30 篇）

### 题解 1：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：#SUSPENDED#（UID 1124371）
- 发布时间：2026-01-25 16:28
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/bt8itq45

## 前言
赛时该死的 ABC 网络给我卡没了，结果导致我在赛后一分钟 F 题 AC 了，不过比赛已经结束了，为此感到十分不幸。

为了弥补不幸，本五年级蒟蒻还是又来写一篇题解来安慰一下我吧。

## 题目大意
一读题就发现应该不难，可谓最简单的 F 题。

题目就是说有一个 $n \times n$ 的方格，每个格子要么是 `.`，要么是 `#`。现在需要让你把一些方格的颜色替换成另一个颜色（重新涂色），但是必须保证每一行的前一连续的部分是一个颜色，后一部分都是另一个颜色。此外，列也一样。

## 解题思路
我们为了快速计算修改代价，因此可以用前缀和来预处理每一行的操作参数：

- 这里用 $pre_{i,j}$ 来表示在第 $i$ 行中前 $j$ 个格子中原本是 `.` 的数量（`.` 也可以说是白色）。
- $s_i$ 表示第 $i$ 行中原本是 `.` 的总数。（当然如果你不想要的话也可以写 $pre_{i,n}$ 进行替换，这里只是为了方便）。
我们可以使用一下代码来进行计算：
```cpp
for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++) pre[i][j]=pre[i][j-1]+(c[i][j]=='.');
		s[i]=pre[i][n];
	}
```
这里没什么难点就不详细讲了，就是普通的前缀和。

那么我们求出了这两个参数以后，后面计算我们需要的花费就很简单了。

设对于第 $i$ 行，中间进行分段的点为 $j$，则：

- 在前 $j$ 个格子中，初始为黑色的需要改成白色：$j - pre_{i,j}$。
- 后 $n - j$ 个格子中，初始为白色的需要改成黑色：$s_i - pre_{i,j}$。

所以总花费为 $(j − pre_{i,j}) + (s_i−pre_{i,j})$，将该式简化可得 $j + s_i − 2 \times pre_{i,j}$。这里为了后边的讲解，我们将总花费设为 $x$。

接下来就可以开始考虑动态规划。

众所周知，由于我们的行分界点一定是非递减的的，因此第 $i - 1$ 行的分界点 $k$ 必须满足 $k \le j$。

因此不难推导出状态转移方程：

$$dp_{i,j} = \min_{0 \le k \le j} dp_{i-1,k} + x$$

然而我们发现，直接计算是 $O(n^3)$ 是一定会超时的，就算对于 $5000$ 也会，因此我们接下来考虑优化。

注意到对于固定的 $i$，我们需要对每个 $j$ 求 $dp_{ i - 1,0 \cdots j}$ 的最小值。因此我们不难发现可以预处理一下前缀最小值。这里前缀最小值的数组为 $d$。因此方程推导：

$$d_i = \min_{0 \le k \le j} dp_{i-1,k}$$

因此我们的 $dp$ 数组新的状态转移方程也就得来了：
$$dp_{i,j} = d_j + x$$

具体内部的实现我在这里总结了一下：

- 对于每一行 $i$，我们可以先计算这一行所有 $j$ 的 总花费，记作 $p_j$。
- 从上到下计算 $d$ 数组：$d_j = \min(d_{j-1}, dp_{i-1,j})$。
- 更新 $dp_{i,j} = d_j + p_j$。这里的 $p_j$ 其实跟刚才的 $x$ 含义一模一样。

然后要注意 $dp$ 数组的初始化。先可以初始化第 $1$ 行，$dp_{1,i}=(i - pre_{1,i}) + (s_1 - pre_{1,i})$。

最后的答案也就是：

$$ans = \min_{0 \le j \le n} dp_{n,j}$$

这样我们就简单高效的解决了问题，代码时间复杂度为 $O(n^2)$，不会超时。

## Code
代码：
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5010,INF=1e18;
int n;
char c[N][N];
int pre[N][N],s[N];
int dp[N][N];
int p[N];
int d[N];
int ans=INF;
signed main()
{
    cin>>n;
    for(int i=1;i<=n;i++)
    {
    	for(int j=1;j<=n;j++) cin>>c[i][j];
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++) pre[i][j]=pre[i][j-1]+(c[i][j]=='.');
		s[i]=pre[i][n];
	}
	for(int i=0;i<=n;i++)
	{
		dp[1][i]=(i-pre[1][i])+(s[1]-pre[1][i]);
	}
	for(int i=2;i<=n;i++)
	{
		for(int j=0;j<=n;j++) p[j]=(j-pre[i][j])+(s[i]-pre[i][j]);
		d[n]=dp[i-1][n];
		for(int j=n-1;j>=0;j--) d[j]=min(d[j+1],dp[i-1][j]);
		for(int j=0;j<=n;j++) dp[i][j]=d[j]+p[j];
	}
	for(int j=0;j<=n;j++)
	{
		if(dp[n][j]<ans) ans=dp[n][j];
	}
	cout<<ans;
 	return 0;
}

```
具体的上面思路已经讲的很清楚了，就不写注释了。

[提交记录](https://atcoder.jp/contests/abc442/submissions/72733872)

## end
感谢大家的阅读，我也是写的应该很清楚了，花费了很多心思。纪念一下第一次过 F 题。

希望管理大大过。

---

### 题解 2：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：tokitsukaze（UID 236937）
- 发布时间：2026-01-25 14:24
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/j73s0s3s

**分享一种比较有趣（？）的思考方向。**

### Solution

题意相当于是求一条从左下到右上的阶梯状折线，满足左上半部分是白色，右下半部分是黑色，使得修改次数最少。

我们从折线角度考虑。会发现：从左下角出发，往上走一格，这个点往右的一行所有格子必须全是黑色；往右走一格，这个点往上的一列所有格子必须全是白色。

举个例子：

左下角开始，往右移动一格，往上移动一格，往上移动一格，往右移动一格，往上移动一格。

画一画图大概长这样：

```
???      .??      .??      .??      ..?      ..#
???  ->  .??  ->  .??  ->  .##  ->  .##  ->  .##
???      .??      .##      .##      .##      .##
```

所以只要预处理出：每个点上面一列全修改成白色的最少次数；右边一行全修改成黑色的的最少次数。然后从左下开始做 dp 即可。

最后取答案的时候要注意，最后折线的位置可能是第 $n+1$ 列或者第 $0$ 行。

时间复杂度 $O(n^2)$。

### Code

[AC记录](https://atcoder.jp/contests/abc442/submissions/72713353)

:::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int INF=0x3f3f3f3f;
const ll LLINF=0x3f3f3f3f3f3f3f3fLL;
const int MAX=5000+10;
char mp[MAX][MAX];
int w[MAX][MAX],b[MAX][MAX],dp[MAX][MAX];
int main()
{
	int n,i,j,ans;
	scanf("%d",&n);
	for(i=1;i<=n;i++) scanf("%s",mp[i]+1);
	memset(w,0,sizeof w);
	for(j=1;j<=n;j++)
	{
		for(i=1;i<=n;i++)
		{
			w[i][j]=w[i-1][j]+(mp[i][j]=='#');
		}
	}
	memset(b,0,sizeof b);
	for(i=1;i<=n;i++)
	{
		for(j=n;j;j--)
		{
			b[i][j]=b[i][j+1]+(mp[i][j]=='.');
		}
	}
	memset(dp,0x3f,sizeof dp);
	dp[n][1]=0;
	for(i=n;i;i--)
	{
		for(j=1;j<=n;j++)
		{
			dp[i][j+1]=min(dp[i][j+1],dp[i][j]+w[i][j]);
			dp[i-1][j]=min(dp[i-1][j],dp[i][j]+b[i][j]);
		}
	}
	ans=INF;
	for(i=0;i<=n+1;i++) ans=min(ans,dp[i][n+1]);
	for(j=0;j<=n+1;j++) ans=min(ans,dp[0][j]);
	printf("%d\n",ans);
	return 0;
}
```
:::

---

### 题解 3：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Yore_Snow（UID 820097）
- 发布时间：2026-01-25 20:46
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/k9uj88ff

### 题目描述：
有一个 $n\times n$ 的网格图，每个格子要么是白色，要么是黑色。  
现在要重新涂色，使得满足一下条件：
+ 每一行：白色格子都在左边，黑色格子都在右边；
+ 每一列：白色格子都在上面，黑色格子都在下面。  
问：最少需要重新涂多少个格子？

例如：
```
..#
.##
###
```
就是一个满足要求的网格图。
```
.##
..#
###
```
则是一个不满足要求的网格图，因为第二行白色格子不在上面。

### 思路：
原问题：最少改多少个格子？  
我们可以用动态规划的思想。  

`dp[i][j]` 表示对于第 $i$ 行，第一个是黑色的列数是 $j$ 的最少重新涂色的次数。

仔细观察网格图，发现：
```
.##
..#
###
```
上面这个网格图是不满足要求的，所以可以得出结论：  
第 $i$ 行的第一个黑色格子的位置 $\le$ 第 $i-1$ 行的第一个黑色格子的位置。  

步骤：  
1. 输入，将黑色格子当作 `1`，将白色格子当作 `0`。
2. **倒着枚举列**，计算前 $i-1$ 行的次数。
3. 如果当前的 $j$ 为第一个黑色，那么枚举 $1$ 到 $j-1$，如果有黑色，需要重涂的次数加一，枚举 $j$ 到 $n$，如果有白色，重涂的次数加一。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long LL;
const int N = 5010;
int n;
int dp[N][N];
int a[N][N];
int b[N][N];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin >> n;
	for (int i = 1;i <= n;i++){
		for (int j = 1;j <= n;j++){
			char c;
			cin >> c;
			if (c == '.'){
				a[i][j] = 0;
			}else{
				a[i][j] = 1;
			}
		}
	}
	for (int i = 1;i <= n;i++){
		int ans = dp[i-1][n+1];
		for (int j = n+1;j >= 1;j--){
			ans = min(ans,dp[i-1][j]);
			int t = 0;
			for (int k = 1;k < j;k++){
				if (a[i][k] == 1) t++;
			}
			for (int k = j;k <= n;k++){
				if (a[i][k] == 0) t++;
			}
			dp[i][j] = ans + t;
		}
	}
	int ans = INT_MAX;
	for (int i = 1;i <= n+1;i++){
		ans = min(ans,dp[n][i]);
	}
	cout << ans <<endl;
	return 0;
}
```

显然上面代码超时，使用前缀和优化。  
前缀和记录每行的黑色格子。  
所以记录时不需要两个循环了。
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long LL;
const int N = 5010;
int n;
int dp[N][N];
int a[N][N];
int b[N][N];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin >> n;
	for (int i = 1;i <= n;i++){
		for (int j = 1;j <= n;j++){
			char c;
			cin >> c;
			if (c == '.'){
				a[i][j] = 0;
			}else{
				a[i][j] = 1;
			}
			b[i][j] = b[i][j-1] + a[i][j];//前缀和
		}
	}
	for (int i = 1;i <= n;i++){
		int ans = dp[i-1][n+1];//直接记录上一行n+1位置
		for (int j = n+1;j >= 1;j--){
			ans = min(ans,dp[i-1][j]);
			int t = 0;
			t = b[i][j-1] + (n-j+1-(b[i][n]-b[i][j-1]));
			dp[i][j] = ans + t;
		}
	}
	int ans = INT_MAX;
	for (int i = 1;i <= n+1;i++){
		ans = min(ans,dp[n][i]); // 最后答案
	}
	cout << ans <<endl;
	return 0;
}
```

---

### 题解 4：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-01-25 11:26
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/qfzrsaty

比 E 简单。

这能放 F？

我们把问题拆成单行来考虑。对于每一行，一定满足开头全为 `.`，结尾全为 `#`。即 $\texttt{.} \texttt{.} \texttt{.} \dots \texttt{\#}\texttt{\#}\texttt{\#}$。对于行之间，这一行第一个 `#` 的位置必须早于上一行第一个 `#` 的位置（可以相同）。否则，列就不能满足题目要求。

定义 $f_{i,j}$ 为第 $i$ 行第 $j$ 列为第 $i$ 行最后一个 `.` 的位置的情况下第 $1$ 至 $i$ 行一共需要的修改数量。$minn_{i,j}$ 表示 $f_{i,j}$ 到 $f_{i,N}$ 的最小值。转移时 $f_{i,j}$ 就由 $sum_{i-1,j}$ 加上这一行需要修改的数量得到。这一行修改的数量可以用前缀和求出。具体地，可以维护每行前 $i$ 个位置有多少个 `#`，后 $i$ 个位置有多少个 `.`。注意数组尽量少开，因为这道题略微卡空间。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=5005;
const int inf=2e9+2; 
int n;
char c[N][N];
int f[N][N];//第i行最后一个白的位置修改数量
int minn[N][N];//后缀最小值
int wq[N][N];//前面白的数量（含）
int wh[N][N];//后面白的数量（含）
int bq[N][N];//前面黑的数量（含）
int bh[N][N];//后面黑的数量（含）
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%s",c[i]+1);
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			wq[i][j]=wq[i][j-1]+(c[i][j]=='.');
			bq[i][j]=bq[i][j-1]+(c[i][j]=='#');
		}
		for(int j=n;j;j--){
			wh[i][j]=wh[i][j+1]+(c[i][j]=='.');
			bh[i][j]=bh[i][j+1]+(c[i][j]=='#');
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=0;j<=n;j++){
			f[i][j]=minn[i-1][j]+bq[i][j]+wh[i][j+1];
		}
		minn[i][n+1]=inf;
		for(int j=n;j>=0;j--){
			minn[i][j]=min(minn[i][j+1],f[i][j]);
		}
	}
	printf("%d\n",minn[n][0]);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc442/submissions/72699759)。

---

### 题解 5：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Judging_zhu（UID 784175）
- 发布时间：2026-01-25 08:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/c7v7j2tn

### 问题简述
我们有一个 $N \times N$ 的网格，每个格子初始是白色或黑色。我们要重新涂色一些格子，使得满足以下条件：
- 每行从左到右先是连续的白色，然后是连续的黑色
- 每列从上到下先是连续的白色，然后是连续的黑色

其实相当于白色和黑色区域是一个单调递减的梯形或矩形。

问最少需要重新涂色多少个格子。
### 思路
我们令一个数组 $d_{i,j}$ 为第 $i$ 行如果有 $j$ 个白格子，那么所需要的操作次数。

容易知道 $d_{i,j}$ 为前 $j$ 个中初始是黑色的数量加上后 $n-j$ 个中初始是白色的数量。

然后我们设 $dp_{i,j}$ 为处理完前 $i$ 行，且第 $i$ 行的白色格子数是 $j$ 时的最小操作数。

由此，我们可以推出一个结论：
$$
dp_{i,j}=d_{i,j}+\min{dp_{i-1,k} | j \le k \le n}
$$
最后，我们用以个数组把 $dp_{i-1,k}$ 的最小值初始化一下就好了。
### AC code
```cpp
#include<bits/stdc++.h>
#define int long long
#define PII pair<int,int>
#define endl "\n"
using namespace std;
const int N=5e3+5;
const int INF=0x3f3f3f3f;
const double EPS=1e-6;
const int mod=1e9+7;
int s[N],d[N][N],dp[N][N],g[N][N];
char a[N][N];
void solve(){
	int n;
	cin>>n;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			char c;
			cin>>c;
			if(c=='.')s[i]++;
			a[i][j]=c;
		}
	}
	for(int i=1;i<=n;i++){
		int x;
		x=0;
		d[i][0]=s[i];
		for(int j=1;j<=n;j++){
			if(a[i][j]=='.')x++;
			d[i][j]=(j-x)+(s[i]-x);
		}
	}
	for(int i=0;i<=n;i++)dp[n][i]=d[n][i];
	g[n][0]=dp[n][0];
	for(int i=1;i<=n;i++)g[n][i]=min(dp[n][i],g[n][i-1]);
	for(int i=n-1;i>=1;i--){
		for(int j=0;j<=n;j++)
			dp[i][j]=d[i][j]+g[i+1][j];
		g[i][0]=dp[i][0]; 
		for(int j=1;j<=n;j++)
			g[i][j]=min(dp[i][j],g[i][j-1]);
	}
	int Min=2e9;
	for(int i=0;i<=n;i++)Min=min(Min,dp[1][i]);
	cout<<Min;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 6：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Star_F（UID 1014580）
- 发布时间：2026-01-25 08:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/geggz456

我们假设第 $i$ 行的前 $k_i$ 个为白色。那么由于列的限制，$(i-1,k_i)$ 这个点也必须为白色，也就是说 $k_{i-1}\ge k_i$，只有这样才能保证 $(i-1,k_i)$ 为白色。

所以问题转换为，求出一个序列满足 $k_1 \ge k_2 \ge \cdots \ge k_n$。于是我们设 $f_{i,j}$ 表示已经确定完前 $i$ 个数，且第 $i$ 个数为 $j$ 的最小花费。转移如下：

$$
f_{i,j}=\min_{j\le k\le n} f_{i-1,k} + W_{i,j}
$$

其中 $W_{i,j}$ 表示 将第 $i$ 行的前 $j$ 个格子涂白、其余格子涂黑时，单次所需的操作次数。

时间复杂度 $\mathcal{O}(n^3)$，考虑优化。我们发现转移的形式是一个后缀最小值于是我们直接维护一个后缀最小值的数组 $\mathcal{O}(1)$ 转移，$W_{i,j}$ 的计算可以由 $W_{i,j-1}$ 简单计算，时间复杂度 $\mathcal{O}(n^2)$。

代码里使用滚动数组压缩掉了第一维，并且直接复用 $f$ 为后缀最小值数组，很精简。

## 代码：

```cpp
namespace Star_F{
    const int N = 5005;
    int n, dp[N];
    string S;
    void Main(){
        cin >> n;
        for (int i = 0; i < n; i++){
            cin >> S;
            if (i > 0)
                for (int j = n - 1; j >= 0; j--)
                    dp[j] = min(dp[j], dp[j + 1]);
            int cnt = 0;
            for (char c : S) cnt += (c == '.');
            int c1 = 0, c2 = 0;
            for (int j = 0; j <= n; j++){
                dp[j] += c1 + cnt - c2;
                if (j < n){
                    if (S[j] == '#') c1++;
                    else c2++;
                }
            }
        }
        for (int i = 1; i <= n; i++) dp[0] = min(dp[0], dp[i]);
        cout << dp[0] << endl;
    }
}
```

---

### 题解 7：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Ethan812820（UID 1112010）
- 发布时间：2026-01-25 15:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lf4ufkkr

可以发现最终矩阵满足两个要求：

- 每一行的白色是一段前缀，黑色是一段后缀；
- 每一行黑色的数量单调不降。

考虑DP。设 $dp_{i,j}$ 表示第 $i$ 行的第 $j$ 个及以后方块为黑色时，前 $i$ 行的最小代价。如果该行全白则 $j=n+1$。可以得到 $dp_{i,j}= \displaystyle (\min _ {k=j} ^ {n+1} dp_{i-1,k})+g_{i,j}$,其中 $g_{i,j}$ 表示将第 $i$ 行变成前 $j-1$ 个为白其余为黑的代价。  
对于 $g_{i,j}$，我们只需找到第 $i$ 行前 $j-1$ 个格子中黑色的数量和其余格子中白色的数量即可。可以使用前后缀和或扫描线。  
DP转移部分可以使用后缀min优化。  
[AC记录](https://atcoder.jp/contests/abc442/submissions/72703437)

---

### 题解 8：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：angsaide（UID 1837536）
- 发布时间：2026-01-25 12:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/sx7zexn1

# F 题题解

前言：比 E 简单

题意：有一个 $N$ 行 $N$ 列的网格。方格 $(i,j)$ 为白色(.)或黑色(#)。需重新涂色满足：

1. 每行存在整数 $k$（$0 \leq k \leq N$），前 $k$ 个方格白，其余为黑；
2. 每列存在整数 $k$（$0 \leq k \leq N$），前 $k$ 个方格白，其余为黑。
   
   求最少修改次数。

思路：第一眼能看出核心是处理行列约束，用 $dp$ + 前缀和优化。

每行合法状态是选分界点 $j$（前 $j$ 个白，后 $N-j$ 个黑），先预处理每行每个 $j$ 的修改成本：前 $j$ 个黑格（需改为白）数量 $s_{i,j}$（前缀和），后 $N-j$ 个白格（需改为黑）数量 $N-j - (s_{i,N} - s_{i,j})$，总成本为两者之和。

不妨设 $f_{i,j}$ 表示前 $i$ 行、第 $i$ 行分界点为 $j$ 的最小成本，转移时逆序遍历 $j$ 维护前缀最小值 $minn = \min_{k \geq j} f_{i-1,k}$，则 $f_{i,j} = minn + $ 该行 $j$ 的成本，最后取 $f_{N,j}$ 的最小值。

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
char a[5005][5005];
int s[5005][5005],f[5005][5005];
int main(){
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)
    {
       scanf("%s",a[i]+1);
    }
    for(int i=1;i<=n;i++)
   {
        for(int j=1;j<=n;j++)
       {
            s[i][j]=s[i][j-1]+(a[i][j]=='#'?1:0);
       }
   }
    memset(f,0x3f,sizeof(f));
    f[0][n]=0;
    for(int i=1;i<=n;i++)
   {
        int minn=1e9;
        for(int j=n;j>=0;j--)
       {
            minn=min(minn,f[i-1][j]);
            f[i][j]=min(f[i][j],minn+s[i][j]+(n-j-(s[i][n]-s[i][j])));
        }
    }
    int ans=1e11;
    for(int i=0;i<=n;i++)
    {
      ans=min(ans,f[n][i]);
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 9：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：tuntunQwQ（UID 1360328）
- 发布时间：2026-01-24 22:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9dg5sbkx

设第 $i$ 行最终有 $w_i$ 个白色块，容易发现 $w_1\ge w_2\ge\dots\ge w_n$。

考虑 dp，设 $dp_{i,j}$ 表示考虑前 $i$ 行，第 $i$ 行第一个黑块在第 $j$ 列的最大与原矩阵匹配成功的块的个数。最终答案即为 $n^2-\max_{j=1}^n{dp_{n,j}}$。

我们记录 $prew_{i,j}$ 和 $preb_{i,j}$ 表示 $(i,j)$ 左边的白或黑块数量。$cnt_i$ 表示第 $i$ 行黑块的数量。那么转移方程为 $dp_{i,j}=prew_{i,j}+cnt_i-preb_{i,j}+\max_{k=j}^n{dp_{i-1,k}}$。

$\max_{k=j}^n{dp_{i-1,k}}$ 可以通过前缀和快速求出。时间复杂度 $O(n^2)$

代码如下，可供参考：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5005;
int ans,n;string s[N];
int cnt[N],prew[N][N],preb[N][N],dp[N][N],g[N];
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=0;i<n;i++)cin>>s[i];
    for(int i=0;i<n;i++){
        cnt[i]=0;
        for(int j=0;j<n;j++){
            bool b=0;
            if(s[i][j]=='.')b=1;
            else cnt[i]++;
            prew[i][j+1]=prew[i][j]+b;
            preb[i][j+1]=preb[i][j]+(b^1);
        }
    }
    for(int i=0;i<n;i++){
        if(i){
            g[n+1]=0;
            for(int j=n;j>=0;j--)g[j]=max(g[j+1],dp[i-1][j]);
        }
        for(int j=0;j<=n;j++)dp[i][j]=prew[i][j]+cnt[i]-preb[i][j]+g[j];
    }
    for(int i=0;i<=n;i++) ans=max(ans,dp[n-1][i]);
    cout<<n*n-ans;
    return 0;
}
```

---

### 题解 10：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Shellchen（UID 935896）
- 发布时间：2026-01-25 18:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cbywppmr

注意到，满足题目条件的染色方式一定满足：

设第 $i$ 行将前 $a_i$ 个格子染成了白色，其余格子染成了黑色，则对于所有 $1 \le i < n$，$a_i \ge a_{i+1}$。

于是一眼 DP。

定义 $dp_{i,j}$ 表示：已经染完了前 $i$ 行，第 $i$ 行将前 $j$ 个格子染成了白色，其余格子染成了黑色。

则有：

$$
dp_{i,j}=\min_{k \ge j} dp_{i-1,k}+c_{i,j}
$$

其中 $c_{i,j}$ 表示将第 $i$ 行前 $j$ 个格子染成白色，其余染成黑色的代价。

~~看到这我的第一反应：线段树优化 DP？~~

用前缀和优化即可。

具体地，转移时从后往前扫一遍，每次更新后缀 $k$ 个 DP 值的最小值，然后计算答案即可。$c_{i,j}$ 也可以在在转移过程中计算。

完结撒花。

:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10,mod=1e9+7;
int dp[2][5010]; 
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		string s;
		cin>>s;
		s=' '+s;
		int c=0;
		for(int j=1;j<=n;j++) if(s[j]=='#') c++;
		int mn=1e18;
		for(int j=n;j>=0;j--)
		{
			mn=min(mn,dp[(i&1)^1][j]);
			dp[i&1][j]=mn+c;
			if(s[j]=='#') c--;
			else c++;
		}
	}
	int s=1e18;
	for(int i=0;i<=n;i++) s=min(s,dp[n&1][i]);
	cout<<s;
    return 0;
}
```
:::

---

### 题解 11：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：KaedeTwilight（UID 1037841）
- 发布时间：2026-01-25 18:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z2xbxqkm

# 前言
前一题一直没调出来，还好这题救了我一命。

# 思路
考虑题目的条件。它的意思就是每一列的最上方、每一行的最左侧都是白点，注意到其等价于对于非第一行的每一行的白点，它们一定集中在最左侧且不多于上一行的白点数。

考虑动态规划，记 $dp_{i,j}$ 表示处理到第 $i$ 行，前 $j$ 个点为白点的最少转换次数,
则有 $dp_{i,j}=\min^{n}_{k=j}dp_{i-1,k}+sum_{1,i,j}+sum_{0,i,n}-sum_{0,i,j}$，其中 $sum_{0,i,j}$ 表示第 $i$ 行前 $j$ 列中白点数量，$sum_{1,i,j}$ 表示第 $i$ 行前 $j$ 列中黑点数量，将 $\min^{n}_{k=j}dp_{i-1,k}$ 在循环时处理掉并将 $sum$ 数组前缀和预处理即可。答案即 $\min^{n}_{i=0}dp_{n,i}$，时间复杂度 $O(N^{2})$，可以通过本题。

详情见代码。

# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,sum1[5001][5001],sum0[5001][5001],dp[5001],minn[5001],ans=INT_MAX;
char c;
int main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++)
		{
			cin>>c;
			sum1[i][j]=sum1[i][j-1],sum0[i][j]=sum0[i][j-1];
			if(c=='#')
			{
				sum1[i][j]++;
			}
			else
			{
				sum0[i][j]++;
			}
		}
	}
	minn[n+1]=INT_MAX;
	for(int i=1;i<=n;i++)
	{
		for(int j=0;j<=n;j++)
		{
			dp[j]=minn[j]+sum1[i][j]+sum0[i][n]-sum0[i][j];
			minn[j]=INT_MAX;
		}
		for(int j=n;j>=0;j--)
		{
			minn[j]=min(minn[j+1],dp[j]);
		}	
	}
	cout<<minn[0];
	return 0;
} 
```

---

### 题解 12：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：YHW12345（UID 1494377）
- 发布时间：2026-01-25 13:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/njutg419

## 题目描述  
有 $N\times N$ 的一个网格，已经被涂成了黑色 `#` 和白色 `.`，现在要满足以下条件：

1. 对于每一行，保证左边是若干格白色，剩下右边全部黑色；  
2. 对于每一列，保证左边是若干格白色，剩下右边全部黑色。

问满足以上条件需要修改最少多少次颜色。
## 思路  
$N\le 5000$，直接枚举不可行，考虑动态规划。  
先定义 $dp_{i,j}$ 为处理完前 $i$ 行，且第 $i$ 行有 $j$ 个白色格子的最小修改次数。  
接着考虑转移，对于每一行 $i$，设 $a_{i,j}$ 表示第 $i$ 行前 $j$ 个格子中黑色格子的数量，$b_{i,j}$ 表示第 $i$ 行从第 $j$ 个位置到行尾的格子中白色格子的数量，则
$$dp_{i,j}=\min\limits_{k\ge j}dp_{i,k}+a_{i,j}+b_{i,j}$$
其中 $0\le i,j\le n$。  
边界条件：对于所有 $j$，有 $dp_{0,j}=0$。  
最终答案即为 $\min\limits_{0\le j\le n}dp_{n,j}$。  
[submission](https://atcoder.jp/contests/abc442/submissions/72748457)  
```cpp
#include<bits/stdc++.h>
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
using namespace std;
const int maxn=5005;
char s[maxn][maxn];
int a[maxn][maxn],b[maxn][maxn],dp[maxn][maxn],n,ans=inf;
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)cin>>s[i][j];
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++)a[i][j]=a[i][j-1]+(s[i][j]=='#');
		for(int j=n;j>=0;j--)b[i][j]=b[i][j+1]+(s[i][j]=='.');
	}
	memset(dp,0x3f,sizeof(dp));
	for(int i=0;i<=n;i++)dp[0][i]=0;
	for(int i=1;i<=n;i++){
		int cnt=dp[i-1][n];
		for(int j=n;j>=0;j--){
			cnt=min(dp[i-1][j],cnt);
			dp[i][j]=cnt+a[i][j]+b[i][j+1];//注意为b[i][j+1]，从第j+1个格子开始应为黑色
		}
	}
	for(int i=0;i<=n;i++)ans=min(ans,dp[n][i]);
	cout<<ans;
}
```

---

### 题解 13：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：CommandSR（UID 844860）
- 发布时间：2026-01-25 10:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wyzzuwq4

## Solution

我们发现最后所有的白色的块构成一个形如这样的东西：

```
....#
....#
...##
.####
```

满足了白块构成每一行的前缀，同时构成每一列的前缀。

直接对着这个 dp，设 $f_{i,j}$ 表示考虑到第 $i$ 行，当前这一行前 $j$ 个是白色，后面全是黑色的最小代价。

转移方程 $f_{i,j}=\min_{k=j}^{n}f_{i-1,k}+val_{i,j}$。

这样保证了每一行的白色数量都是递减的，直接做是 $O(n^3)$。

前半部分记后缀最小值优化，后半部分 $val_{i,j}$ 用前缀和优化计算。时间复杂度 $O(n^2)$。

## Code

```cpp
const int N = 5005;
int n, f[N][N], g[N][N], s[N][N];
char a[N][N];
void mian() {
	cin >> n;
	F(i, 1, n) {
		F(j, 1, n) {
			cin >> a[i][j];
			s[i][j] = s[i][j-1];
			if (a[i][j] == '#') ++s[i][j];
		}
	}
	F(i, 1, n) {
		F(j, 0, n) f[i][j] = g[i-1][j] + s[i][j] + (n-j-(s[i][n]-s[i][j]));
		g[i][n+1] = n*n;
		D(j, n, 0) g[i][j] = min(g[i][j+1], f[i][j]);
	} 
	cout << g[n][0] << '\n';
}
```

---

### 题解 14：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：pbds_（UID 1820333）
- 发布时间：2026-01-24 22:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qb2mmoy7

首先转化一下条件，发现这题就是要求每行的白色格子都是从最左边起连续的一段，并且从上到下每行的白色格子数量单调不增。由于 $n\le5000$，可以 $O(n^2)$ DP。

设 $f_{i,j}$ 表示现在考虑到第 $i$ 行，前 $j$ 个格子被涂白需要修改的最小方案数，那么状态转移方程为：

$$f_{i,j}=(\min_{k=j}^n f_{i-1,k})+c_{i,j}$$

其中 $c_{i,j}$ 表示把第 $i$ 行前 $j$ 个格子涂白其他格子涂黑所需的修改次数，很明显可以前缀和预处理，这个 $\min$ 也可以对每行线性预处理，于是就做完了，时间复杂度 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
short pr[5005][5005];
int f[5005][5005];
int main(){
    ios::sync_with_stdio(0);cin.tie(0);
    int n;
    cin>>n;
    char a;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++)cin>>a,pr[i][j]=pr[i][j-1]+(a=='#');
    }
    memset(f,0x3f,sizeof(f));
    for(int i=0;i<=n;i++)f[0][i]=0;
    for(int i=1;i<=n;i++){
        int mn=0x3f3f3f3f;
        for(int j=n;j>=0;j--){
            mn=min(mn,f[i-1][j]);
            f[i][j]=mn+pr[i][j]+(n-j-pr[i][n]+pr[i][j]);
        }
    }
    int ans=0x3f3f3f3f;
    for(int i=0;i<=n;i++)ans=min(ans,f[n][i]);
    cout<<ans;
}
```

---

### 题解 15：ABC442F - Diagonal Separation 2

- 作者：Dtw_（UID 938933）
- 发布时间：2026-01-25 08:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/umqo6nst

你需要构造一个序列 $p$，然后使得这个序列非升。

然后对于第 $i$ 行来说，前 $p_i$ 个就都需要涂成白的，后面全黑。

所以你就可以设 $f(i, j)$ 表示第 $i$ 行，$p_i = j$ 此时的最小花费。

转移有：

$$f(i, j) = \min_{k = j}^n \{f(i - 1, k)\} + val(i, j)$$

其中 $val(i, j)$ 表示的是第 $i$ 行把前 $j$ 个全涂白，后面全涂黑的代价。

$val$ 可以前后缀和预处理，然后再维护一个后缀 $\min$ 即可。

### Code
```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 5e3 + 10, inf = 0x3f3f3f3f;

int n, f[N][N], dp[N][N];
int a[N][N], s[N][N], g[N][N];

int main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    cin >> n;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            char c; cin >> c;
            a[i][j] = (c == '#');
            s[i][j] = s[i][j - 1] + a[i][j];
        }
        for (int j = n; j >= 1; j--)
            g[i][j] = g[i][j + 1] + (1 - a[i][j]);
    }
    memset(f, 0x3f, sizeof f);
    memset(dp, 0x3f, sizeof dp);
    f[0][0] = 0;
    for (int i = 0; i <= n; i++) dp[0][i] = 0;
    for (int i = 1; i <= n; i++) {
        for (int j = n; j >= 0; j--) {
            f[i][j] = dp[i - 1][j] + s[i][j] + g[i][j + 1];
            dp[i][j] = f[i][j];
            dp[i][j] = min(dp[i][j + 1], dp[i][j]);
        }
    }
    cout << dp[n][0];
    return 0;
}
```

---

### 题解 16：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-01-26 08:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bzd9680f

注意到每一行一定是一些 `.` 跟着一些 `#`，且每一行 `.` 个数不增。

因为有不增的限制所以考虑 DP（为了方便以下从第 $n$ 行到第 $1$ 行转移，这样变成不减）。定义 $f_{i,j}$ 表示考虑到第 $i$ 行，第 $i$ 行被改成 $j$ 个 `.`，$n-j$ 个 `#` 的形式的最小修改次数。

于是列出转移方程：
$$f_{i,j}=w_{i,j}+\min_{k=0}^{j}f_k$$

其中 $w_{i,j}$ 是第 $i$ 行改为 $j$ 个 `.`，$n-j$ 个 `#` 的最小修改次数。该转移方程是 $O(n^3)$ 的，使用前缀最小值可优化为 $O(n^2)$。

要求出 $w_{i,j}$，可先预处理出第 $i$ 行的 `#` 的个数的前缀和 $s_{i,j}$。接下来，第 $i$ 行前 $j$ 个字符中 `#`，要改为 `.`，其余字符中 `.` 要改为 `#`，故答案为 $s_{i,j}+n-j-(s_{i,n}-s_{i,j})$。

于是在 $O(n^2)$ 的时间复杂度内解决这道题。

:::success[code]
```
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=5005;
int n,sum[N][N],z[N][N],f[N][N],s[N][N];
char a[N][N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>*(char(*)[2147483647])(a[i]+1); // 输入
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++)sum[i][j]=sum[i][j-1]+(a[i][j]&1); // 求前缀和
	}
	for(int i=1;i<=n;i++){
		for(int j=0;j<=n;j++)z[i][j]=sum[i][j]+n-j-(sum[i][n]-sum[i][j]); // 求出第 i 行改为 j 个 . n-j 个 # 的方案数
	}
	memset(s,0x3f,sizeof(s));
	memset(s[n+1],0,sizeof(s[n+1]));
	for(int i=n;i>=1;i--){
		for(int j=0;j<=n;j++){
			f[i][j]=s[i+1][j]+z[i][j]; // 转移
			if(j)s[i][j]=min(s[i][j-1],f[i][j]); // 边转移边算前缀最小值
			else s[i][j]=f[i][j];
		}
	}
	cout<<s[1][n]; // 输出答案
	return 0;
}
```
:::

---

### 题解 17：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：__youzimo2014__（UID 1013950）
- 发布时间：2026-01-25 16:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/02lbfqbu

题目要求简单来说就是改一些方格的颜色，使得每一行左边若干个是白色，右边若干个是黑色，且每一行的白色数量小于等于上一行。

那么我们可以定义 $dp_{i, j}$ 为要是的前 $i$ 行，第 $i$ 行左边**恰好**有 $j$ 个白色格子需要修改的最少格子（其实不恰好也可以，只不过当时为了方便选择了定义强制）。

转移方程非常的简单，我们只需要上一行不小于 $j$ 的转移后加上本行的贡献，非常容易对每一行的黑、白格数量作前缀和求出。

我们可以进一步求出后缀 $\min$ 来优化算法，时间复杂度 $O(n^2)$。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 5005;
char s[N][N]; 
int w[N][N], b[N][N];
int dp[N][N];
int g[N][N];

int main() {
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            cin >> s[i][j];
            w[i][j] = w[i][j - 1] + (s[i][j] == '.');
            b[i][j] = b[i][j - 1] + (s[i][j] == '#');
        }
    }
    memset(dp, 0x3f, sizeof(dp));
    memset(g, 0x3f, sizeof(g));
    for (int i = 0; i <= n; i++) {
        dp[0][i] = 0;
        g[0][i] = 0;
    }
    for (int i = 1; i <= n; i++) {
        dp[i][0] = g[i - 1][0] + w[i][n];
        for (int j = 1; j <= n; j++) {
            dp[i][j] = min(dp[i][j], g[i - 1][j] + b[i][j] + w[i][n] - w[i][j]);
        }
        for (int j = n; j >= 0; j--) {
            g[i][j] = min(g[i][j + 1], dp[i][j]);
        }
    }
    cout << g[n][0] << endl;
    return 0;
}
```

---

### 题解 18：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-01-25 15:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b946s0re

其实实际上就是每一行白色前缀的长度是不递减的。

简单套路题。

考虑从上往下去 Dp。首先，我们先做个前缀和。这样对第 $i$ 行，想知道填 $j$ 前缀的白色，可以 $O(1)$ 算。

转移大概是：$f_{i,j}$ 表示选到第 $i$ 行，目前填了前缀 $j$ 的白色。

转移就是 $f_{i,j} = \min\limits_{k=j}^n f_{i-1,k} + x$。$x$ 就是这一行的贡献。

显然 $j$ 可以倒着遍历，然后前缀和秒了。

---

### 题解 19：AT_abc442_f [ABC442F] Diagonal Separation 2 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2026-01-25 13:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/maszbhyb

[题目传送门](https://www.luogu.com.cn/problem/AT_abc442_f)
## 思路
下文中令白色格子 $s_{i, j} = 0$，黑色格子 $s_{i, j} = 1$。

首先发现一个性质。设 $r_i$ 为第 $i$ 行中最后一个白色格子，那么：
$$
r_i \le \max_{j = 1} ^ {i - 1}r_j
$$
即 $r$ 均非递增序列。

考虑 DP。设 $dp_{i, j}$ 代表前 $i$ 行中，第 $i$ 行最后一个白色格子为 $j$ 时所需要修改的最小格子数。那可以得出：
$$
dp_{i, j} = \min_{k = j}^n \{dp_{i - 1, k}\} + \sum_{t = 1}^j [s_{i, t} \neq 0] + \sum_{t = j + 1}^n [s_{i, t} \neq 1]
$$
即前 $i - 1$ 行中合法的方案中的最小值加上第 $i$ 行所需的花费。其中 $\sum \limits_{t = 1}^j [s_{i, t} \neq 0] + \sum \limits_{t = j + 1}^n [s_{i, t} \neq 1]$ 可以预处理。而 $\min \limits_{k = j}^n \{dp_{i - 1, k}\}$ 可以用后缀最小值动态维护。综上，时间复杂度为 $\mathcal{O}(n^2)$。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 5005;

int n;
int pre[N][N], dp[N][N], minn[N][N];
char s[N][N];

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; i++)
		scanf("%s", s[i] + 1);
	for (int i = 1; i <= n; i++)
	{
		for (int j = 1; j <= n; j++)
			pre[i][0] += (s[i][j] != '#');
		for (int j = 1; j <= n; j++)
			pre[i][j] = pre[i][j - 1] + (s[i][j] == '#') - (s[i][j] == '.');
	}
	for (int i = 1; i <= n; i++)
	{
		for (int j = 0; j <= n; j++)
			dp[i][j] = minn[i - 1][j] + pre[i][j];
		minn[i][n + 1] = 1e9;
		for (int j = n; j >= 0; j--)
			minn[i][j] = min(minn[i][j + 1], dp[i][j]);
	}
	printf("%d\n", minn[n][0]);
	return 0;
}
```

---

### 题解 20：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：signed_long_long（UID 741314）
- 发布时间：2026-01-25 12:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tobher8b

这没绿吧，黄差不多了⋯⋯
# 题目解法
我们可以把第二个条件转化为：第一个条件的 $k$ 单调不增。

所以可以有 dp 转移方程：
$$f_{i,j}=\min_{k=j}^n f_{i-1,k}+s_{i,j}+d_{i,j}$$
其中，$s_{i,j}=\sum_{k=1}^j[a_{i,k}=1],d_{i,j}=\sum_{k=j}^n[a_{i,k}=0]$。

但是现在的时间复杂度是 $O(n^3)$ 的，会 T。考虑优化。

可以反向枚举 $j$，在枚举过程中顺便把最小值给求了。

时间复杂度 $O(n^2)$，能过。


```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5005;
char ch[N][N];
int f[N][N],n;
//第i行前n个
int s[N][N]; 
int d[N][N];
int main(){
	memset(f,0x3f,sizeof f);
	cin>>n;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			cin>>ch[i][j];
			s[i][j]=s[i][j-1]+(ch[i][j]=='#');
		}
		for(int j=n;j>=1;j--){
			d[i][j]=d[i][j+1]+(ch[i][j]=='.');
		}
	}
	for(int j=0;j<=n;j++) f[0][j]=0;
	for(int i=1;i<=n;i++){
		int minn=INT_MAX;
		for(int j=n;j>=0;j--){
			minn=min(minn,f[i-1][j]+s[i][j]+d[i][j+1]);
			f[i][j]=min(f[i][j],minn);
		}
	}
	int ans=INT_MAX;
	for(int j=0;j<=n;j++) ans=min(ans,f[n][j]);
	cout<<ans;
	return 0;
}
```

---

### 题解 21：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：cbcyh（UID 1597658）
- 发布时间：2026-01-25 12:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iy6wxuqw

## 题意
给定一个棋盘，要求给棋盘重新染色，使得：
- 每一行都有一个前缀全是白色格子，其他格子是黑色。
- 每一列都有一个前缀全是黑色格子，其他各自是白色。

## 思路
直接上 dp。  
令 $f_{i,j}$ 表示考虑前 $i$ 行，上一行的的最后一个白色格子位置大于等于 $j$，最少的染色次数。  
转移：$f_{i,j} \leftarrow \min{f_{i-1,j}+c_j,f_{i,k}}(k > j)$。  
这里 $c_j$ 表示第 $i$ 行最后一个白色格子为 $j$ 的最小染色次数。  
$c_j$ 也非常好求，直接给出式子：  
$c_j \leftarrow j-v_j+v_n-v_j$。这里 $v_j$ 表示第 $i$ 行前 $j$ 列有多少个白色格子。$j-v_j$ 求的就是前 $j$ 列一共有多少个黑色格子，$v_n-v_j$ 表示第 $j$ 个格子后面有多少个白色格子。  
## 时间复杂度
输入和 dp 都是 $\mathcal{O}(N^2)$。
## 代码
[AC link](https://atcoder.jp/contests/abc442/submissions/72709421)
```
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define unll unsigned long long
#define bint __int128
#define set_q priority_queue
#define unmp unordered_map
mt19937_64 mrand((unll) std::chrono::steady_clock::now().time_since_epoch().count());

inline ll in () {
	ll x = 0; bool p = false; char ch = getchar();
	while (ch < '0' || ch > '9') {p |= ch == '-'; ch = getchar();}
	while (ch >= '0' && ch <= '9') {x = x * 10 + ch - '0'; ch = getchar();}
	return p ? -x : x;
}

const ll p = 1000000007, inf = 1ll << 60ll, infless = -(1ll << 60ll);

inline ll quickpow (const ll &a, const ll &n) {
	ll res = 1ll, t = a;
	for (ll y = n; y > 0; y >>= 1) {
		if (y & 1) {
			res *= t;
			res %= p;
		}
		t *= t;
		t %= p;
	}
	return res;
}

const int N = 5010, M = 520;

int test, n, v[N], c[N], d[N];
char s[N][N];
ll ans = 0ll, f[N];

inline void solve () {
	ans = 0ll;
	//solve clear !
	n = in();
	for (int i = 1; i <= n; i++) {
		scanf("%s", s[i] + 1);
		v[0] = 0;
		for (int j = 1; j <= n; j++) {
			v[j] = v[j - 1] + (s[i][j] == '.');
		}
		for (int j = 0; j <= n; j++) {
			c[j] = j - v[j] + v[n] - v[j];
		}
		ll res = inf;
		for (int j = n; j >= 0; j--) {
			res = min(res, 1ll * f[j] + c[j]);
			f[j] = res;
		}
	}
	ans = f[0];
	printf("%lld\n", f[0]);
	return;
}

int main() {
	for (test = 1; test--; solve());
	return 0;
}
```

---

### 题解 22：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Exscallop64_（UID 732034）
- 发布时间：2026-01-25 12:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ndu4tljs

## 题目简述

给定一个 $n \times n$ 的网格，令 $a_{i,j}$ 为第 $i$ 行第 $j$ 列上的颜色，若为 `.` 则为白色，`#` 则为黑色。你可以任意执行以下操作：更改一个格子的颜色。你需要最小化操作次数，以使该网格满足：

+ 对于任意满足 $1 \le i \le n$ 的 $i$，存在 $0 \le k \le n$ 的 $k$ 满足第 $i$ 行前 $k$ 个格子为白色，其余为黑色。

+ 对于任意满足 $1 \le j \le n$ 的 $j$，存在 $0 \le k \le n$ 的 $k$ 满足第 $j$ 列上 $k$ 个格子为白色，其余为黑色。

## 思路

可以显然的发现，最后白色的区域一定是在左上角形成类似三角形的连通块，例如：

```cpp
....#
...##
...##
.####
#####
``````

由此，令 $c_i$ 为最后第 $i$ 行前 $c_i$ 个格子为白色，其余格子为黑色，那么一定有 $c_1 \ge c_2 \ge \dots \ge c_n$，我们不妨进行 DP。

令 $dp_{i,j}$ 为考虑完前 $i$ 行，$c_i = j$ 时的最小操作数，则有转移 $dp_{i,j} = (\min\limits_{k=j}^{n} dp_{i-1,k}) + \sum\limits_{k=1}^{j} [a_{i,k}=$`#`$] + \sum\limits_{k=j+1}^{n} [a_{i,k}=$`.`$]$，这样状态数是 $O(n^2)$，每次转移花费 $O(n)$，总复杂度 $O(n^3)$，如何优化？

注意到后两个求和式可以用前缀和与后缀和预处理，瓶颈在于第一个式子，而 $\min\limits_{k=j}^{n}$ 又是一个后缀形式的转移。

故我们可以使用前后缀和优化至 $O(n^2)$，实现上可以压掉第一维，枚举 $j$ 时可以从后往前，注意 $c_i$ 可以为 $0$。

```cpp
#include<bits/stdc++.h>

using namespace std;

using ll = long long;
using pii = pair<int, int>;

const int MAXN = 5e3 + 5, INF = 1e9;

int n, dp[MAXN], pre[MAXN];
char a[MAXN][MAXN];

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n;
  for(int i = 1; i <= n; i++){
    for(int j = 1; j <= n; j++){
      cin >> a[i][j];
    }
  }
  for(int i = 1; i <= n; i++){
    for(int j = 1; j <= n; j++) pre[j] = pre[j - 1] + (a[i][j] == '#');
    for(int j = n, mn = INF, sum = 0; j >= 0; j--){
      mn = min(mn, dp[j]);
      dp[j] = mn + pre[j] + sum;
      sum += a[i][j] == '.';
    }
  }
  cout << *min_element(dp, dp + 1 + n);
  return 0;
}
``````

---

### 题解 23：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Ashankamiko（UID 1101262）
- 发布时间：2026-01-25 12:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vtgw7cp0

首次 AC F！！
### 题意
有一张 $N \times N$ 的地图，`.` 为白色，`#` 为黑色，求最少需要修改几个格子的颜色才能使这张图满足：
1. 对于每一行，总有一个位置，满足这个位置左边的所有格子都是白色，右边都是黑色。
2. 对于每一列，总有一个位置，满足这个位置上面的所有格子都是白色，下面都是黑色。
## 思路
发现一个规律：假设当前我们选择了位置 $k$ 划分白黑两色，为了满足要求，必须使上面的所有行选择的 $k$ 都不在这一行所选 $k$ 的前面，那么这个问题就简单了。

预处理 $cnt$ 数组，$cnt_{i,j}$ 为在第 $i$ 行，$j$ 左边有多少个位置为白色。

假设选择位置 $k$ 为分界线，则所需代价为 $i - cnt_{i,k}+cnt_{i,n}-cnt_{i,k}=i+cnt_{i,n}-cnt_{i,k} \times 2$，然后加上染上面的最小代价就行，所以得到状态转移方程：$dp_{i,j}=j+cnt_{i,n}-cnt_{i,j} \times 2+minx_j$，其中 $minx_j$ 为 $dp_{i-1,j}$ 到 $dp_{i-1,n}$ 的最小值。

## AC 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
string maps[5005];
int n, dp[5005][5005], cnt[5005][5005], ans = LLONG_MAX, minx[5005];
signed main() {
	ios;
	in >> n;
	for (int i = 1; i <= n; i++) {
		in >> maps[i];
		maps[i] = " " + maps[i]; //为了方便访问cnt的下标在前面加一个字符
		for (int j = 1; j <= n; j++)
			cnt[i][j] = cnt[i][j - 1] + (maps[i][j] == '.');
	}
	for (int i = 1; i <= n; i++) {
		memset(minx, 0x3f, sizeof(minx));
		for (int j = n; j >= 0; j--)
			minx[j] = min(minx[j + 1], dp[i - 1][j]); //处理后缀最小值
		for (int j = 0; j <= n; j++)
			dp[i][j] = minx[j] + j + cnt[i][n] - (cnt[i][j] << 1); //dp[i][j]=之前的代价+处理这一行的代价
	}
	for (int i = 0; i <= n; i++)
		ans = min(ans, dp[n][i]);
	out << ans;
	return 0;
}
```

---

### 题解 24：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：MonKeySort_ZYczc（UID 1524111）
- 发布时间：2026-01-25 11:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gq3rydba

放 F 还以为多难，然后发现比 E 都简单。  
感谢这题 F，ABC 第一次 AC ABCDEF。
## 思路流程  
转换一下题意，也就是对于每一层只有最左边的一些格子是白色的，右边全是黑色的，而且白色格子数小于等于上一行。  
考虑 DP，设 $dp_{i,j}$ 为第 $i$ 层前 $j$ 个是白色的，前 $i-1$ 层都处理好的最小操作数。  
那么第 $i$ 层前 $j$ 个是白色的所需要的操作数是好算的，这里直接设为 $x_{i,j}$，那么有  
$$
dp_{i,j}=\min_{k=j}^n dp_{i-1,k}+x_{i,j}
$$
。  
这玩意是 $O(n^3)$ 的，但注意到 $\min_{k=j}^n dp_{i-1,k}$ 可以后缀 $\min$ 算，然后做完了。  
时间复杂度 $O(n^2)$。  
## 代码实现
写了滚动数组。我也布吉岛为什么我要这么写。  
[Link](https://atcoder.jp/contests/abc442/submissions/72722993)。

---

### 题解 25：AT_abc442_f

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-25 11:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ikwbgo3r

## 做法

首先可以发现，对于所谓合法的网格。

1. 它从每一列来看，是被分成了完整的两部分，其中上半部分是白色，下半部分是黑色。
2. 它从列与列直接来看，右边的列黑色部分一定可以严格覆盖左边部分。

所以问题就变成了，令一个序列单调不减的最小代价。

用前缀和统计一下每一列黑色和白色的情况，维护一个函数可以 $O(1)$ 的计算出将第 $j$ 列的 $[1,j]$ 变成白色 $[j+1,n]$ 变成黑色的最小代价。

然后直接 DP 转移即可。

> $dp_{i,j}$ 表示第 $i$ 列，下半部分有 $j$ 个黑色，且之前的全部转移情况都合法的最小代价。

因为当前状态可以从之前 $j$ 不大于自己的状态转移而来，所以在处理一个前缀最小值即可。

::::success[赛时代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5050;
int n;
char a[N][N];
int dp[N][N];//第i列高度为j的最小修改
int s[N][N];
int lst[N];
int w(int j,int i)
{
    int x=s[n-i][j];
    int y=i-(s[n][j]-s[n-i][j]);
    return x+y;
}
signed main()
{
    ios::sync_with_stdio(0);
    cout.tie(0);
    cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=n;j++)
        {
            char c;
            cin>>c;
            a[i][j]=c;
            if(c=='#')s[i][j]++;
        }
    }
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=n;j++)
        {
            s[i][j]+=s[i-1][j];
        }
    }
    int ans=n*n;
    for(int i=1;i<=n;i++)
    {
        for(int j=0;j<=n;j++)
        {
            dp[i][j]=lst[j]+w(i,j);
        }
        memset(lst,0x3f,sizeof lst);
        lst[0]=dp[i][0];
        if(i==n)ans=min(ans,dp[i][0]);
        for(int j=1;j<=n;j++)
        {
            if(i==n)ans=min(ans,dp[i][j]);
            lst[j]=min(lst[j-1],dp[i][j]);
        }
    }
    cout<<ans;
    return 0;
}
```
::::

---

### 题解 26：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：lrbkdgw（UID 1137587）
- 发布时间：2026-01-25 10:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jr96p9az

发现：假设第 $i$ 行的前 $k_i$ 个为白色，其余为黑色，那么因为每一列的限制条件，$k_i$ 一定是单调不增的。

那么，设 $dp_{i,j}$ 表示第 $i$ 行的前 $j$ 个为白色，其余为黑色时，前 $i$ 行的最小涂色数量，然后再用 $x_{i,j}$ 记录第 $i$ 行前 $j$ 个方格中白色格子的数量，容易得到转移方程

$$
dp_{i,j}=x_{i,n}-2x_{i,j}+\min_{p>j} dp_{i-1,p}
$$

其中 $dp$ 和 $x$ 的第一维可以滚掉，然后直接转移即可。

需要注意 $k_i=0$ 的情况。

:::success[Code]

[提交记录](https://atcoder.jp/contests/abc442/submissions/72721733)

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=5005;
ll n,ans=1e18;
ll dp[N];
ll qz[N];
int main(){

    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(ll i=1;i<=n;i++)
    {
        string s;
        cin>>s;s='#'+s;
        qz[0]=0;
        for(ll j=1;j<=n;j++)
        {
            if(s[j]=='.')qz[j]=qz[j-1]+1;
            else qz[j]=qz[j-1];
        }
        ll res=1e18;
        for(ll j=n;j>=0;j--)
        {
            res=min(res,dp[j]);
            dp[j]=res+j-qz[j]+qz[n]-qz[j];
        }
        // for(ll j=0;j<=n;j++)cout<<dp[j]<<' ';
        // cout<<'\n';
    }
    for(ll i=0;i<=n;i++)ans=min(ans,dp[i]);
    cout<<ans;

    return 0;
}
```

:::

---

### 题解 27：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-01-25 09:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/allyt3qu

# 01 Problem
给定一个 $N\times N$ 的网格，求至少经过多少个网格的颜色修改，才能使每一行的和每一列的前 $k$ 个都是白格，其余都是黑格。每行的 $k$ 可以不同。
# 02 Solution
该题很容易想到行和列分开考虑，对于每一行先考虑最少，然后考虑列，但这种贪心做法是假的，不会找到最优解。

所以我们考虑整体考虑。我们可以从列的角度思考行的条件，注意到如果有 $i<j$，则第 $i$ 列的 $k$ 一定大于等于第 $j$ 行的 $k$，即对于列， $k$ 单调不减。证明也十分直观，若第 $i$ 列的 $k$ 一定小于第 $j$ 行的 $k$，那行数大于 $k_i$ 小于 $k_j$ 的行一定左边有 $i$ 这个位置的空缺，但却有 $j$ 这个位置的多余。

有了这个性质之后做法也就水到渠成了，设 $dp_{j,k}$ 表示第 $j$ 列前 $k$ 个取白色，其余取黑色的最小答案。则转移为
$$
dp_{j,k}=\min_{p=k}^{n}{dp_{j-1,p}}+c
$$
其中 $c$ 为改好当前行所需代价。这个可以使用前缀和统计前 $k$ 个有多少个黑色加上后 $n-k$ 个有多少个白色。于是我们就得到了初版代码。
```cpp
#include<iostream>
#include<cstring>
using namespace std;
const int N=5005;
int n;
bool a[N][N];
int col[N][N];
int dp[N][N];
int cost(int j,int k){
	return k-col[k][j]+col[n][j]-col[k][j];
}
int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		string s;
		cin>>s;
		for(int j=0;j<n;j++){
			if(s[j]=='.')	a[i][j+1]=true;
			else	a[i][j+1]=false;
		}//true白   false黑
	}
	for(int j=1;j<=n;j++){
		for(int i=1;i<=n;i++)	col[i][j]=col[i-1][j]+a[i][j];
	}//前缀和
	memset(dp,0x3f,sizeof(0x3f));
	for(int k=0;k<=n;k++)	dp[1][k]=cost(1,k);//初始化
	for(int j=2;j<=n;j++){
		for(int k=0;k<=n;k++){//注意k可以为0，即全黑
			int minn=1e9;
			for(int pre=k;pre<=n;pre++){
				minn=min(minn,dp[j-1][pre]);
			}//按式子转移
			dp[j][k]=minn+cost(j,k);
		} 
	}
	int ans=1e9;
	for(int i=0;i<=n;i++)	ans=min(ans,dp[n][i]);
	cout<<ans;
  //最后一行取多少都可以
	return 0;
}
```
时间复杂度 $\mathcal{O}(n^3)$。考虑优化，注意到最小值是时间瓶颈，却重复计算的非常多，于是便可以逆序遍历 $k$，最小值就可以重复使用了。
```cpp
#include<iostream>
#include<cstring>
using namespace std;
const int N=5005;
int n;
bool a[N][N];
int col[N][N],dp[N][N];
int cost(int j,int k){
	return k-col[k][j]+col[n][j]-col[k][j];
}
int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		string s;
		cin>>s;
		for(int j=0;j<n;j++){
			if(s[j]=='.')	a[i][j+1]=true;
			else	a[i][j+1]=false;
		}
	}
	for(int j=1;j<=n;j++){
		for(int i=1;i<=n;i++)	col[i][j]=col[i-1][j]+a[i][j];
	}
	memset(dp,0x3f,sizeof(0x3f));
	for(int k=0;k<=n;k++)	dp[1][k]=cost(1,k);
	for(int j=2;j<=n;j++){
		int minn=1e9;
		for(int k=n;k>=0;k--){
			minn=min(minn,dp[j-1][k]);
			dp[j][k]=minn+cost(j,k);
		} 
	}
	int ans=1e9;
	for(int i=0;i<=n;i++)	ans=min(ans,dp[n][i]);
	cout<<ans;
	return 0;
}
```

---

### 题解 28：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-01-25 09:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rqpuoq76

这次 F 咋这么简单。

## 思路
不难发现每一行的 $k$ 是单调不严格递减的，于是考虑 dp。  
设 $dp_{i,j}$ 表示染到第 $i$ 行，第 $i$ 行前 $j$ 个是白色的最小染色次数，则有：
$$dp_{i,j}=\min_{k=j}^ndp_{i-1,k}+\operatorname{get}(i,j)$$
其中 $\operatorname{get}(i,j)$ 为第 $i$ 行把前 $j$ 个染白、剩下的染黑的最小染色数，可以用前缀和求出。时间复杂度 $O(n^3)$，需要优化。

不难发现 $\min_{k=j}^ndp_{i-1,k}$ 在 dp 时会被重复计算，所以设 $mn_{i,j}=\min_{k=j}^n dp_{i,j}$，也就相当于 $mn_{i,j}=\min(mn_{i,j+1},dp_{i,j})$，转移就变成了：
$$dp_{i,j}=mn_{i-1,j}+\operatorname{get}(i,j)$$
时间复杂度 $O(n^2)$，可以通过本题。
## 代码
```cpp
int main()
{
	n=read();
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++)
		{
			char c;c=getchar();
			sum[i][j]=sum[i][j-1]+(c=='#');
		}getchar();
	}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n+1;j++)
			dp[i][j]=mn[i][j]=INF;
	for(int j=n;j>=0;j--) dp[1][j]=get(1,j),mn[1][j]=min(dp[1][j],mn[1][j+1]);
	for(int i=2;i<=n;i++)
		for(int j=n;j>=0;j--)//注意是0
			dp[i][j]=mn[i-1][j]+get(i,j),
			mn[i][j]=min(dp[i][j],mn[i][j+1]);
	cout<<mn[n][0];
	return 0;
}
```

---

### 题解 29：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：kaikai_qwq（UID 1106246）
- 发布时间：2026-01-25 09:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ifeoti39

### 思路

设 $a_i$ 表示第 $i$ 行前 $a_i$ 个为白，后面为黑，容易发现当 $a_1\ge a_2\ge a_3\ge \dots \ge a_n$ 时，才满足条件 $2$。

于是，开始我们愉快的 DP。

$dp_{i, j}$ 表示前 $i$ 行，第 $i$ 行 $a_i$ 为 $j$ 的最小修改数，然后 $cnt1_{i, j}$ 表示第 $i$ 行前 $j$ 个中黑色个数，$cnt2_{i, j}$ 表示第 $i$ 行 $j\sim n$ 的位置中白色的个数，这两个可以预处理出来，则：

$$
dp_{i, j} = \min_{k = j}^{n} dp_{i - 1, k} + cnt1_{i, j} + cnt2_{i, j + 1}
$$

$\min_{k = j}^{n} dp_{i - 1, k}$ 是后缀最小值，可以每行 DP 完记录出来。

答案为 $\min_{j = 0}^{n} dp_{n, j}$。

时间复杂度：$O(n ^ 2)$。

注意 $j$ 从 $0$ 循环到 $n$，因为可以全部都为黑。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN = 5010;
int dp[MAXN][MAXN];
int n;
char a[MAXN][MAXN];
int Min[MAXN];
int cnt1[MAXN][MAXN], cnt2[MAXN][MAXN]; 
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			cin >> a[i][j]; 
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++)
			cnt1[i][j] = cnt1[i][j - 1] + (a[i][j] == '#');
		for (int j = n; j >= 1; j--) 
			cnt2[i][j] = cnt2[i][j + 1] + (a[i][j] == '.');//预处理 cnt1 和 cnt2
	}
	for (int j = 0; j <= n; j++)
		dp[1][j] = cnt1[1][j] + cnt2[1][j + 1];//先处理出 i = 1 的情况
	Min[n + 1] = INT_MAX;
	for (int j = n; j >= 0; j--)
		Min[j] = min(Min[j + 1], dp[1][j]);//记得更新后缀最小值
	for (int i = 2; i <= n; i++) {
		for (int j = 0; j <= n; j++)
			dp[i][j] = Min[j] + cnt1[i][j] + cnt2[i][j + 1];
		for (int j = n; j >= 0; j--)
			Min[j] = min(Min[j + 1], dp[i][j]);//更新后缀最小值
	}
	int ans = INT_MAX;
	for (int i = 0; i <= n; i++) ans = min(ans, dp[n][i]);
	cout << ans;
	return 0;
}
```

---

### 题解 30：题解：AT_abc442_f [ABC442F] Diagonal Separation 2

- 作者：Snowday（UID 999304）
- 发布时间：2026-01-25 19:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/49isvgha

我们考虑修改完的地图一定如下，红色代表白色。
![](https://cdn.luogu.com.cn/upload/image_hosting/v61g2lou.png)

就是一个倒着的阶梯状分割线，分割线左边是白色，右边是黑色。

我们考虑动态规划，设 $dp[i][j]$ 表示，使第 $i$ 行，前 $j$ 个是白色，后 $n-j$ 个是黑色，并且前 $i-1$ 行也满足题目约束所需的最小代价。

我们拆解一下代价，发现可以分成两部分。一部分是使前 $i-1$ 行都合法的代价，另一部分是使第 $i$ 行合法的代价。

先考虑后一部分，因为这是一个倒阶梯状，我们设第 $i$ 行保留白色的个数是 $a_i$，我们发现 $a_i$ 是不升的。我们假设第 $i$ 行前 $j$ 个是白色，那么 $dp[i][j]=
\min_{k=j}^{n} (dp[i - 1][k]) + cost$。我们发现只需要维护一个后缀最值即可。设 $mn[j]$ 表示 $\min_{i=j}^{n} dp[i][j]$，那么 $mn[n] =dp[i][n]$，其余 $mn[j]=min(mn[j+1],dp[i][j])$。每次查询就是 $mn[j]$ 即可。

然后考虑前一部分，这个相对简单一点，我们只需要把第 $i$ 行前 $j$ 个点中，所有黑色点全部变成白色点。把后 $n-j$ 个点中，所有白色点变成黑色点。代价就是前 $j$ 个点中黑色点的数量，加上后 $n-j$ 个点中白色点的数量。至于怎么维护也很简单，我们用一个二维前缀和数组，维护黑色或者白色点的数量，注意细节就行，我代码里有。

代码如下。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define _for(i,a,b) for(int i = (a) ; i <= (b) ; i ++)
#define for_(i,a,b) for(int i = (a) ; i >= (b) ; i --)
#define ls k << 1
#define rs k << 1 | 1
const int inf = 1e9;
int n,ans = inf;
const int maxn = 5e3 + 10;
int dp[maxn][maxn];
int a[maxn][maxn];
int sum[maxn][maxn];
int min_dp[maxn];
int get_pay(int i,int j){ 
	int tmp1 = sum[i][j] - sum[i - 1][j];//前j个黑点数量 
	int tmp2 = sum[i][n] - sum[i - 1][n] - tmp1;//后n-j个黑点数量 
	int tmp3 = (n - j) - tmp2;//后n-j个白点数量 
	return tmp1 + tmp3;
}
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	memset(dp,0x3f,sizeof dp);
	cin >> n;
	_for(i , 0 , n) dp[0][i] = 0;
	_for(i , 1 , n){
		string s;
		cin >> s;
		_for(j , 1 , n) {
			if(s[j - 1] == '#') a[i][j] = 1;
		}
	}
	_for(i , 1 , n){
		_for(j , 1 , n) {
			sum[i][j] = sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1] + a[i][j];
		}
	}	
	_for(i , 1 , n){
		_for(j , 0 , n){
			int tmp = get_pay(i,j);
			if(i == 1) dp[i][j] = tmp;
			else dp[i][j] = min_dp[j] + tmp;
		}
		min_dp[n] = dp[i][n];
		for_(j , n - 1 , 0) min_dp[j] = min(dp[i][j],min_dp[j + 1]);
	} 
	cout << min_dp[0];
	return 0;
}
```

---

