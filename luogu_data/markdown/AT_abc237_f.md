# AT_abc237_f [ABC237F] |LIS| = 3

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc237_f

## 题目描述

请计算满足以下所有条件的数列数量，结果对 $998244353$ 取模：

- 数列长度为 $N$
- 数列的每个元素是 $1$ 到 $M$ 之间的整数
- 最长递增子序列（LIS）的长度恰好为 $3$

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 5
```

### 样例输出 #1

```text
135
```

### 样例输入 #2

```text
3 4
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
111 3
```

### 样例输出 #3

```text
144980434
```

## 提示

### 注释

数列的**子序列**是指从原数列中删除 $0$ 个或多个元素后，将剩余元素按原顺序连接得到的数列。  
例如，$(10,30)$ 是 $(10,20,30)$ 的子序列，而 $(20,10)$ 不是 $(10,20,30)$ 的子序列。

数列的**最长递增子序列**是指该数列的所有**严格**单调递增子序列中长度最大的那个。

### 约束条件

- $3 \leq N \leq 1000$
- $3 \leq M \leq 10$
- 输入均为整数

### 样例解释 1

例如 $(3,4,1,5)$ 是符合条件的数列。而 $(4,4,1,5)$ 的最长递增子序列长度为 $2$，因此不符合条件。

### 样例解释 3

请确保结果对 $998244353$ 取模。

翻译由 DeepSeek R1 完成

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：I_LOVE_MATH（UID 280823）
- 发布时间：2025-01-13 16:29
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/qvwt0z57

## 题目大意

求长度为 $n$ 且最长上升子序列长度恰好为 $3$ 的序列 $a$ 的个数（$1 \leq a_i \leq m$）。

## 解题思路

不难判断这道题是一道线性 dp。

先考虑求最长上升子序列的过程：可以把线性扫描序列理解为一个不断在这个序列后加数的过程。

当最长上升子序列被更新时当且仅当加的这个数大于原最长上升子序列的最后一项。

考虑到原来的最长上升子序列最后一项可能会有多值，我们可以只保留**最小值**，使得任意能更新最长上升子序列的数都必定大于这个值。

又发现题目中只要求维护的最长上升子序列长度为 $3$，且 $a_i$ 范围很小，我们便可以在 $dp$ 中用三维分别表示长度为 $1$、$2$、$3$ 的最长上升子序列末尾最小值。

于是我们便可以设计以下的动态规划：

- 状态表示：$dp[i][x][y][z]$ 表示长度为 $i$，长度为 $1$ 的上升子序列最后一项的最小值为 $x$，为 $2$ 的为 $y$ ，为 $3$ 的为 $z$（**编码技巧：可以用 $m+1$ 表示不存在**）。
- 初始化：$dp[0][m + 1][m + 1][m + 1]=1$。
- 状态转移：原来的三个数为 $x$ 、 $y$ 、 $z$ ，现加入一个数 $j$，将第一个比 $j$ 大的数换成 $j$ 即可（注意**当且仅当 $x \leq y \leq z$ 时转移**，否则无意义）。

$$
\begin{cases}
dp[i][j][y][z]=dp[i][j][y][z] + dp[i - 1][x][y][z]\text{, $j \leq x$}\\
dp[i][x][j][z]=dp[i][x][j][z] + dp[i - 1][x][y][z]\text{, $x < j \leq y$}\\
dp[i][x][y][j]=dp[i][x][y][j] + dp[i - 1][x][y][z]\text{, $y < j \leq z$}
\end{cases}
$$

- 答案：满足 $x<y<z$ 的 $dp[n][x][y][z]$ 的和。

## 代码

```c++
#include<bits/stdc++.h>
#define endl "\n"
#define ll long long
using namespace std;

const int N = 1010, P = 998244353;

int n, m;
ll dp[N][20][20][20], ans;

int main()
{
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	dp[0][m + 1][m + 1][m + 1] = 1;
	for (int i = 1; i <= n; i++)
	{
		for (int j = 1; j <= m; j++)
		{
			for (int x = 1; x <= m + 1; x++)
			{
				for (int y = x; y <= m + 1; y++)
				{
					for (int z = y; z <= m + 1; z++)
					{
						if (j <= x)
						{
							(dp[i][j][y][z] += dp[i - 1][x][y][z]) %= P;
						}
						else if (j <= y)
						{
							(dp[i][x][j][z] += dp[i - 1][x][y][z]) %= P;
						}
						else if (j <= z)
						{
							(dp[i][x][y][j] += dp[i - 1][x][y][z]) %= P;
						}
					}
				}
			}
		}
	}
	for (int i = 1; i <= m; i++)
	{
		for (int j = i + 1; j <= m; j++)
		{
			for (int k = j + 1; k <= m; k++)
			{
				(ans += dp[n][i][j][k]) %= P;
			}
		}
	}
	cout << ans << endl;
	return 0;
}
```

---

### 题解 2：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：AmiyaCast（UID 749301）
- 发布时间：2024-11-05 12:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/pg447ty1

### DP套DP的思想

一般的 dp 套 dp 都是第二维是一个自动机

这个题我们可以采用 dp 套 dp 的思路来完成

那么怎么实现这个自动机呢？

我们考虑 LIS 的求解过程：

令 $f_i$ 代表长度为 $i$ 的 LIS 的结束位置的最小值

每次线性扫描到一个新的数字 $x$

我们把在 $f$ 数组中找到第一个大于等于 $x$ 的位置的值修改成 $x$

由于这个题限制了 LIS 为 3

我们维护的f数组的长度就只有 3 咯

自动机的状态数就是 $m^3$ 级别的

那么如何存储这个 $f$ **数组** 这个很抽象的状态呢？

其实也很简单

我们把自动机的维度开成3维就好了

令 $dp_{i, k1, k2, k3}$ 代表处理到序列的第 $i$ 位， $f$ 数组的状态是 ${k1, k2, k3}$ 的方案数

如果你了解 DP 套 DP

方程应该很有感觉（建议自己思考后看代码）

你可能会有疑问

对于 $f$ 数组没有更新的状态怎么办

我们可以回想在求LIS的时候是怎么搞得

——初始化成 $inf$

所以你理解了代码中为什么 $dp[0][m + 1][m + 1][m + 1] = 0$

由于 $f$ 数组一定是单调不减的

所以你又理解了为什么代码中递推的过程 $k2, k3$ 可以不从 $1$ 开始
#### Code:

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define ll long long
#define pii pair<ll, ll>
const ll inf = 2e18;
const double eps = 1e-9;
using namespace std;
const int mod = 998244353;
void slv(){
    ll n, m; cin >> n >> m;
    vector<vector<vector<vector<ll> > > > dp(n + 1, vector<vector<vector<ll> > >(m + 2, vector<vector<ll> >(m + 2, vector<ll>(m + 2, 0))));

    dp[0][m + 1][m + 1][m + 1] = 1;//很绝妙的启动方式
    for(int i = 0; i < n; ++i) {
        for(int k1 = 1; k1 <= m + 1; ++k1) {
            for(int k2 = k1; k2 <= m + 1; ++k2) {
                for(int k3 = k2; k3 <= m + 1; ++k3) {
                    //当前的状态是k1 k2 k3
                    //枚举下一个填什么 
                    for(int p = 1; p <= m; ++p) {
                        if(p <= k1) {
                            dp[i + 1][p][k2][k3] = (dp[i + 1][p][k2][k3] + dp[i][k1][k2][k3]) % mod;
                        } else if(p <= k2) {
                            dp[i + 1][k1][p][k3] = (dp[i + 1][k1][p][k3] + dp[i][k1][k2][k3]) % mod;
                        } else if(p <= k3) {
                            dp[i + 1][k1][k2][p] = (dp[i + 1][k1][k2][p] + dp[i][k1][k2][k3]) % mod;
                        }
                    }
                }
            }
        }
    }
    
    ll ans = 0;
    for(int k1 = 1; k1 <= m; ++k1) {
        for(int k2 = 1; k2 <= m; ++k2) {
            for(int k3 = 1; k3 <= m; ++k3) {
                ans = (ans + dp[n][k1][k2][k3]) % mod;
            }
        }
    }
    cout << ans << endl;
}

int main(){
    //ios::sync_with_stdio(0), cin.tie(0);
    int _ = 1;
    //cin >> _;
    while(_--) slv();
    return 0;
}
```

---

### 题解 3：[ABC237F] |LIS| = 3 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2023-03-31 10:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nfl4jsvx

发现就是一个简单动态规划题目。

设 $f_{i,x,y,z}$ 表示前 $i$ 个数构成的 LIS 中，长度为 1 的 LIS 结尾最小是 $x$,长度为 2 的是 $y$,长度为 $3$ 的是为 $z$ 的方案数。


如果你知道 $O(n \log n)$ 的 LIS 做法的话你应该知道满足 $x<y<z$ 这个性质。

所以只要枚举第 $i+1$ 个数时令其小于 $z$ 就可以保证不会出现长度为$x(3 < x)$的 LIS 。

这里我用的是扩散性的转移方式。


这里我就不把式子写出来了，代码中展现的十分清楚。

```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,f[1005][15][15][15],ans;
int main()
{  
    cin>>n>>m;
    f[0][m+1][m+1][m+1]=1;
    for(int i=0;i<n;i++)
    {
        for(int x=1;x<=m+1;x++)
        for(int y=1;y<=m+1;y++)
        for(int z=1;z<=m+1;z++)
        for(int j=1;j<=m;j++)
        {
        	if(j<=x)
            {
                f[i+1][j][y][z]+=f[i][x][y][z];
                f[i+1][j][y][z]%=998244353;
            }
            else if(j<=y)
            {
                f[i+1][x][j][z]+=f[i][x][y][z];
                f[i+1][x][j][z]%=998244353;
            }
            else if(j<=z)
            {
                f[i+1][x][y][j]+=f[i][x][y][z];
                f[i+1][x][y][j]%=998244353;
            }
    	}
    }
    for(int i=1;i<=m;i++)
    for(int j=i+1;j<=m;j++)
    for(int k=j+1;k<=m;k++)
    {
        ans+=f[n][i][j][k];
        ans%=998244353;
    }
    cout<<ans;
}
```

---

### 题解 4：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：SunburstFan（UID 569437）
- 发布时间：2025-01-13 15:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4hp4icdl

### F - |LIS| = 3

#### 题目大意

求以 $998244353$ 为模数，满足下列所有条件的序列数。

- 长度为 $N$。
- 每个元素都是介于 $1$ 和 $M$ 之间的整数。
- 它的最长递增子序列的长度正好是 $3$。

#### 解题思路

考虑 $1\leq m \leq 20$，且 $\text{LIS}$ 的长度为 $3$，设 $f_{i,u,v,w}$ 表示前 $i$ 个数，$\text{LIS}$ 为 ${u,v,w}$ 的序列数。

考虑状态转移：$f_{i,u,v,w} = \sum _{x=1}^{u} f_{i-1,x,v,w} + \sum _{x=u+1}^{v} f_{i-1,u,x,w}+ \sum _{x=v+1}^{w} f_{i-1,u,v,x}$。

最终答案为 $\sum _{i=1}^{m} \sum _{j=i+1}^{m} \sum _{k=j+1}^{m} f_{n,i,j,k}$。

时间复杂度为 $O(n \cdot m^4)$。

```cpp
f[0][m+1][m+1][m+1]=1;
for(int i=1;i<=n;i++)
    for(int u=1;u<=m+1;u++)
        for(int v=1;v<=m+1;v++)
            for(int w=1;w<=m+1;w++){
                for(int j=1;j<=m;j++){
                    if(j<=u){
                        (f[i][j][v][w]+=f[i-1][u][v][w])%=mod;
                    }   
                    else if(j<=v){
                        (f[i][u][j][w]+=f[i-1][u][v][w])%=mod;
                    }
                    else if(j<=w){
                        (f[i][u][v][j]+=f[i-1][u][v][w])%=mod;
                    }
                }
            }
```

---

### 题解 5：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：wangshulin（UID 798004）
- 发布时间：2024-08-08 10:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r31vye1w

# 前言
随机跳题好闪！
# 思路
Atcoder 经典 dp 题。

看到 LIS 长度只有 3，而且 $m$ 如此的小，可以想到十分直接地记录下这个 LIS 是什么，然后模拟求 LIS 的过程——每次加入一个数 $x$ 时，找到这个 LIS 中第一个大于等于 $x$ 的数，用 $x$ 替换它即可。

形式化地，我们可以定义 $f_{i,j,k,t}$ 为数组中 $i$ 个数，LIS 为 $\{j,k,t\}$ 的情况数量，枚举第 $i$ 位的数 $x$，有转移方程：
$$
f_{i,j,k,t} \gets f_{i,j,k,t}+
\begin{cases}
 f_{i-1,x,k,t} & x \le j \\
 f_{i-1,j,x,t} & j < x \le k \\
 f_{i-1,j,k,x} & k < x \le t
\end{cases}
$$

最后枚举最终的 LIS，把答案加起来就好啦！

dp 状态 $O(nm^3)$，转移 $O(m)$，总时间复杂度 $O(nm^4)$，可以通过本题。

# 代码

```cpp
#include<stdio.h>
#include<algorithm>
#define int long long
const int N=1005,M=15,MO=998244353;
int n,m,ans,f[N][M][M][M]; 
signed main(){
	scanf("%lld%lld",&n,&m);
	f[0][m+1][m+1][m+1]=1;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m+1;j++){
			for(int k=std::min(j+1,m+1);k<=m+1;k++){
				for(int t=std::min(k+1,m+1);t<=m+1;t++){
					//模拟做LIS的过程
					for(int x=1;x<=m;x++){
						if(x<=j) f[i][x][k][t]+=f[i-1][j][k][t],f[i][x][k][t]%=MO;
						else if(x<=k) f[i][j][x][t]+=f[i-1][j][k][t],f[i][j][x][t]%=MO;
						else if(x<=t) f[i][j][k][x]+=f[i-1][j][k][t],f[i][j][k][x]%=MO;
					}
				}
			}
		}
	}
	for(int i=1;i<=m;i++){
		for(int j=i+1;j<=m;j++){
			for(int k=j+1;k<=m;k++){
				ans+=f[n][i][j][k];
				ans%=MO;
			}
		}
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 6：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：KrisX1aoJ1e（UID 784825）
- 发布时间：2026-02-24 13:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sts9et5n

# 题意简述

给定 $N, M$，满足 $3 \leq N \leq 1000$ 且 $3 \leq M \leq 10$。构造一些数列，它们满足长为 $N$ 且每个元素是在 $[1, M]$ 上的整数，最长严格递增子序列长度恰好为 $3$。求所有这些数列的总数对 $998244353$ 取模的结果。

# 思路分析

同官方题解。

研究最长递增子序列时，我们有“存储最小末尾元素”的思想，因为子序列末尾元素越小，后面就越有接上并增长的可能。

由此可以得到一个推论：在数列长度由 $1$ 扩展到 $N$ 的过程中，若记长为 $k$ 的 LIS 末尾元素最小值为 $m_k$，则有 $m_1 < m_2 < m_3$。可以用反证法证明。

于是考虑暴力地转移 $m_1, m_2, m_3$ 的大小。设 $dp_{a,b,c}$ 表示 $m_1 = a, m_2 = b, m_3 = c$ 时的方案数。特别地，用 $m_k = M + 1$ 表示这个 $m_k$ 值不存在。于是可以循环 $N$ 次，每次考虑加入 $1$ 到 $M$ 中的一个数到末尾，并分析它能否取代原先的 $m_k$ 并成为新的最小值。若新状态合法就累加之前状态的数量。

最后，再暴力遍历所有 $m_1 < m_2 < m_3$ 的情形即可。时间复杂度 $O(NM^4)$。

# 参考代码

```cpp
#define rep(i,l,r) for(int (i) = (l);(i) <= (r);(i)++)
#define elif else if
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

const int mod = 998244353;
const int MAXM = 15;

int dpp[MAXM][MAXM][MAXM],dpc[MAXM][MAXM][MAXM]; //两个数组滚动一维

int n,m;

int main()
{
    cin>>n>>m;
    dpp[m + 1][m + 1][m + 1] = 1; //所有LIS都不存在合法最小末尾值本身是1种情况
    rep(_,1,n)
    {
    	memset(dpc,0,sizeof(dpc));
    	rep(a,1,m + 1) rep(b,a,m + 1) rep(c,b,m + 1)
    	{
    		int cnt = dpp[a][b][c];
    		rep(x,1,m)
    		{
    			int na = a,nb = b,nc = c;
    			if(x <= a) na = x;
    			elif(x <= b) nb = x;
    			elif(x <= c) nc = x;
    			else continue; //新值大于c，就不符合|LIS| = 3 的要求了
    			dpc[na][nb][nc] = (dpc[na][nb][nc] + cnt) % mod;
    		}
    	}
    	memcpy(dpp,dpc,sizeof(dpc));
    }
    
    int ans = 0;
    rep(a,1,m) rep(b,a + 1,m) rep(c,b + 1,m)
    {
    	ans = (ans + dpp[a][b][c]) % mod; //累加统计答案
    }
    
    cout<<ans;
    
    return 0;
}
```

如有错误，敬请指正！

---

### 题解 7：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：Atserckcn（UID 1065071）
- 发布时间：2025-02-23 18:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9w0i6x3s

## AT_abc237_f [ABC237F] |LIS| = 3 题解

[洛谷](https://www.luogu.com.cn/problem/AT_abc237_f)。

题意够简练了，不复述。

### 避坑

注意，洛谷的翻译有误，数列各项可以等于 $M$，不是 $M$​ 以下！！

而且 “最长增加部分列” 最好改为 “最长上升子序列”。

### 思路

[胖头鱼教练](https://www.luogu.com.cn/user/64302)：看题吧。

我：怎么动态维护最长上升子序列长度啊……

这时，注意到我们维护最长上升子序列长度**并不关心序列所有数是多少**。

那么我们可以把最长上升子序列长度分别是 $1$、$2$、$3$ 序列中的最大数维护出来，因为我们如果要更新最长上升子序列只看最大数。

那么想想算法。

~~这题我是从 dp 专题里看到的，所以当然是 dp 喽。~~

设 $f_{i,l1,l2,l3}$ 表示当前考虑到前 $i$ 个数，长度为 $1$ 的最大数是 $l1$，$2$ 的最大数是 $l2$，$3$ 的最大数是 $l3$ 的答案。

那么看看状态转移方程。

对于我们当前要插入的数字 $v$，考虑它可以插在哪里——

$$
\left\{
\begin{aligned}
&\ f_{i,v,l2,l3}=f_{i,v,l2,l3}+f_{i-1,l1,l2,l3}\ \ (v\le l1)&
\\ 
&\ f_{i,l1,v,l3}=f_{i,l1,v,l3}+f_{i-1,l1,l2,l3}\ \ (l1< v\le l2)&
\\ 
&\ f_{i,l1,l2,v}=f_{i,l1,l2,v}+f_{i-1,l1,l2,l3}\ \ (l2< v\le l3)&
\end{aligned}
\right.
$$

最后的答案显然是 $\sum^m_{i=1}\sum^m_{j=i+1}\sum_{k=j+1}^{m} f_{n,i,j,k}$。

AC CODE:

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ljl long long
const ljl N=1001,mod=998244353;
ljl n,m,f[N][15][15][15],ans;
int main(){
	ios::sync_with_stdio(0);
	cin>>n>>m;
	f[0][m+1][m+1][m+1]=1;
	for(ljl i=1;i<=n;++i)
	{
		for(ljl v=1;v<=m;++v)
		{
			for(ljl l1=1;l1<=m+1;++l1)
			{
				for(ljl l2=l1;l2<=m+1;++l2)
				{
					for(ljl l3=l2;l3<=m+1;++l3)
					{
						if(v<=l1)
							f[i][v][l2][l3]=(f[i][v][l2][l3]+f[i-1][l1][l2][l3])%mod;
						else
						{
							if(v<=l2)
								f[i][l1][v][l3]=(f[i][l1][v][l3]+f[i-1][l1][l2][l3])%mod;
							else
								if(v<=l3)
									f[i][l1][l2][v]=(f[i][l1][l2][v]+f[i-1][l1][l2][l3])%mod;
						}
					}
				}
			}
		}
	}
	for(ljl i=1;i<=m;++i)
		for(ljl j=1;j<=m;++j)
			for(ljl k=1;k<=m;++k)
				ans=(ans+f[n][i][j][k])%mod;
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 8：ABC237F题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-21 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1y0nw2ff

参考了官方题解，并修正了一些错误。

首先暴力显然难以通过，但观察到很多状态本质相同，且 $ m $ 很小，考虑 dp。感觉官方题解的 dp 状态设的不明不白，所以下面附上自己的理解。

设 $ dp_{i,a1,a2,a3} $ 表示长度为 $ i $ 且当前字典序最小的 LIS 由 $ a_1,a_2,a_3 $ 组成，然后枚举 $ i+1 $ 位转移，讨论第 $ i+1 $ 位的情况即可。

最后统计答案的时候将所有合法的 LIS 对应的第长度为 $ n $ 的状态累加起来显然就是答案。实现细节见代码。

状态数有 $ \mathcal{O}(nm^3) $ 种，每次需要枚举下一位转移，所以总时间复杂度 $ \mathcal{O}(nm^4) $，可以通过。

代码：

```cpp
#import <bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
typedef long long ll;
int dp[1010][22][22][22];
signed main()
{
    ll n,m;
    cin>>n>>m;
    dp[0][m+1][m+1][m+1]=1;
    for(int i=0;i<=n-1;i++)
    for(int a1=1;a1<=m+1;a1++)
    for(int a2=1;a2<=m+1;a2++)
    for(int a3=1;a3<=m+1;a3++)
    {
        for(int x=1;x<=m;x++)
        {
            if(x<=a1)     
            dp[i+1][x][a2][a3]+=dp[i][a1][a2][a3],dp[i+1][x][a2][a3]%=mod;
            else if(x<=a2)
            dp[i+1][a1][x][a3]+=dp[i][a1][a2][a3],dp[i+1][a1][x][a3]%=mod;
            else if(x<=a3)
            dp[i+1][a1][a2][x]+=dp[i][a1][a2][a3],dp[i+1][a1][a2][x]%=mod;
        }
    }
    int ans=0;
    for(int a1=1;a1<=m;a1++)
    for(int a2=a1+1;a2<=m;a2++)
    for(int a3=a2+1;a3<=m;a3++)
    ans+=dp[n][a1][a2][a3],ans%=mod;
    cout<<ans%mod;
}
```

---

### 题解 9：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：if_miao（UID 807774）
- 发布时间：2025-10-14 23:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lk8ltaaj

发现 $n,m$ 范围很小，LIS 为 $3$，可以考虑把这三个数压进状态里面。

考虑 dp 时第 $i$ 位填了 $x$ 我们需要知道些什么。长度为 $k$ 且结尾元素 $y<x$ 的上升子序列长度会变成 $k+1$。

所以设 $f_{i,j,k,t}$ 表示前 $i$ 个数，长度为 $1$ 的上升段中结尾元素最小为 $j$，长度为 $2$ 的上升段中结尾元素最小为 $k$，长度为 $3$ 的上升段中结尾元素最小为 $t$。

转移枚举新填了什么数，刷表更新状态比较简单。由于强制 LIS 为 $3$ 我们新填的数 $x$ 需满足 $x\le t$。

复杂度 $O(nm^4)$。使用了滚动数组，空间复杂度为 $O(m^3)$。

```cpp
#include <bits/stdc++.h>
#define lint __int128
#define int long long
#define Il inline
#define fi first
#define se second
#define vec vector
#define pb push_back
#define IT ::iterator
#define p_q priority_queue

using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair<int,int> pii;
typedef double db;
const int N=1e3,mod=998244353;
const db eps=1e-9,pi=acos(-1.0);

mt19937 rnd(time(0));
Il int rint(int l,int r){return rnd()%(r-l+1)+l;}

int n,m,f[2][15][15][15],g=0,ans=0;

signed main(){
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++){
    	f[0][i][m+1][m+1]=1;
	}
	for(int i=1;i<n;i++,g^=1){
		for(int j=1;j<=m;j++){
			for(int k=1;k<=m+1;k++){
				for(int t=1;t<=m+1;t++){
					f[g^1][j][k][t]=0;
				}
			}
		}
		for(int j=1;j<=m;j++){
			for(int k=1;k<=m+1;k++){
				for(int t=1;t<=m+1;t++){
					for(int x=1;x<=min(t,m);x++){
						(f[g^1][min(j,x)][x<=j?k:min(k,x)][x<=k?t:x]+=f[g][j][k][t])%=mod;
					}
				}
			}
		}
	}
	for(int i=1;i<=m;i++){
		for(int j=1;j<=m;j++){
			for(int k=1;k<=m;k++){
				ans=(ans+f[g][i][j][k])%mod;
			}
		}
	}
	cout<<ans;
    return 0;
}

```

---

### 题解 10：【题解】AT_abc237_f [ABC237F] LIS = 3

- 作者：YuYuanPQ（UID 1029900）
- 发布时间：2025-01-31 20:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fbnem3bo

注意到 $N\leq 100,M\leq 10$，而且这种序列方案的题一般是 DP，所以考虑 DP。

设 $f_{i,a,b,c}$ 表示到第 $i$ 位，最长上升子序列中的数是 $a,b,c$ 的方案数。

由于值域很小（不用担心超时）：我们可以枚举 $i$，对于第 $i$ 位，枚举 $2$ 个状态。\
好了，你可能会有问题：
> 这样不就是 $\mathcal{O}(M^6)$ 的吗？

不会，因为我们这 $2$ 个状态只有一个 $g$ 不同（只有一位不同），所以是 $\mathcal{O}(M^4)$ 的。其中，有 $g$ 的是当前的状态，没有的则是（用来转移的）第 $i-1$ 位的状态。

学过最长上升子序列的同学都知道，在长度相同的情况下，同一个位置的值越小越优。所以当 $g$ 小于前面状态的任意一位时，就可以用 $g$ 替换掉它从而更优。这种情况下才能转移，即在 $f_{i,a,b,c}$ 的基础上 $+1$。

（具体的状态转移方程见代码）

初始时，$f_{0,m+1,m+1,m+1}=1$，最后答案是所有合法状态方案数的总和。\
时间复杂度是 $\mathcal{O}(N\cdot M^4)$。

这里有个巧妙的处理方法：\
如果你直接做 DP 而不设任何初始值，那么最后输出为 $0$。\
所以，对于任意一个状态里的数（即 $a,b,c$），其值如果等于 $m+1$，代表这一位为空。（之所以要这样是为了方便转移）

## Code
[Link](https://atcoder.jp/contests/abc237/submissions/62161534)

---

### 题解 11：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：Tairitempest（UID 785784）
- 发布时间：2025-01-13 16:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k24pco5c

## [ABC237F] |LIS| = 3
还记得最长上升子序列怎么写吗？

当我们遍历到一个数字的时候，找到当前的数字可以替代的最小的一位，然后把这一位赋值为这个数字。如果存储的所有位数都比当前数字小，那么就新添一位。

记 $i$ 为当前计算的位数，$j$ 为存储最小的一位，$k$ 为存储第二小的位，$l$ 为存储第三小的位。（$j \leq k \leq l$）

想想看 $i,j,k,l$ 的情况可以从哪些情况推出来：

- $i-1,x,k,l\ (j \leq x \leq k)$
- $i-1,j,x,l\ (k \leq x \leq l)$
- $i-1,j,k,x\ (l \leq x \leq m+1)$

按该转移方程累加统计方案即可。

关于初始值：设置 $0,m+1,m+1,m+1$ 的状态为 1 即可。~~（想不到这个就会像我一样挂分。）~~

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,m,f[1010][12][12][12],ans;
int main(){
	cin>>n>>m;
	f[0][m+1][m+1][m+1]=1;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m+1;j++){
			for(int k=j;k<=m+1;k++){
				for(int l=k;l<=m+1;l++){
					for(int x=1;x<=m;x++){
						if(x<=j) f[i][x][k][l]=(f[i][x][k][l]+f[i-1][j][k][l])%998244353;
						else if(x<=k) f[i][j][x][l]=(f[i][j][x][l]+f[i-1][j][k][l])%998244353;
						else if(x<=l) f[i][j][k][x]=(f[i][j][k][x]+f[i-1][j][k][l])%998244353;
					}
				}
			}
		}
	}
	for(int x=1;x<=m;x++)
		for(int k=1;k<=m;k++)
			for(int l=1;l<=m;l++)
				ans=(ans+f[n][x][k][l])%998244353;
	cout<<ans<<endl;
	return 0;
}

```

---

### 题解 12：题解：AT_abc237_f [ABC237F] |LIS| = 3

- 作者：Claire0918（UID 660816）
- 发布时间：2024-08-09 21:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/di8yvtnj

观察数据范围，我们注意到最长上升子序列长度是极有特点的。不妨尝试 $\mathcal{O}(nm^3)$ 状态 DP。

我们设 $f_{i, p_1, p_2, p_3}$ 表示在考虑 $i$ 前缀时长度为 $k(1 \leq k \leq 3)$ 的上升子序列的最后一位的最小值为 $p_k$ 时的数列数量。

容易证明如果长度为 $k$ 的上升子序列存在，则对于任意的 $t < k$ 总有 $p_t < p_k$。

每一次枚举在数列最后加入数 $x$，分别考虑 $x$ 加入数列后 $\{p_i\}$ 的情况，使用 $f_{i, p_1, p_2, p_3}$ 更新该状态。

具体来说
+ 如果 $x \leq p_1$，则新状态为 $f_{i + 1, x, p_2, p_3}$。
+ 如果 $p_1 < x \leq p_2$，则新状态为 $f_{i + 1, p_1, x, p_3}$。
+ 如果 $p_2 < x \leq p_3$，则新状态为 $f_{i + 1, p_1, p_2, x}$。
+ 如果 $x > p_3$，则会出现长度至少为 $4$ 的上升子序列，显然不合法。

答案为 $\sum_{1 \leq p_1 < p_2 < p_3 \leq m} f_{n, p_1, p_2, p_3}$。

时间复杂度 $\mathcal{O}(nm^4)$。

可以将 $i$ 滚动掉，虽然似乎不必要。

Code：

```cpp
#include<bits/stdc++.h>
#define mem(a, v) memset(a, v, sizeof(a));

using namespace std;

const int maxm = 10 + 10, mod = 998244353;

int n, m, res = 0;
int f[2][maxm][maxm][maxm];

template<typename Tp_x, typename Tp_y>
inline int mod_add(Tp_x x, Tp_y y){
    x += y;
    return x >= mod ? x -= mod : x;
}

int main(){
    scanf("%d %d", &n, &m);
    f[0][m + 1][m + 1][m + 1] = 1;
    for (int i = 1; i <= n; i++){
        mem(f[i & 1], 0);
        for (int x = 1; x <= m + 1; x++){
            for (int y = min(x + 1, m + 1); y <= m + 1; y++){
                for (int z = min(y + 1, m + 1); z <= m + 1; z++){
                    for (int now = 1; now <= m; now++){
                        if (now <= x){
                            f[i & 1][now][y][z] = mod_add(f[i & 1][now][y][z], f[i - 1 & 1][x][y][z]);
                        }else if (now <= y){
                            f[i & 1][x][now][z] = mod_add(f[i & 1][x][now][z], f[i - 1 & 1][x][y][z]);
                        }else if (now <= z){
                            f[i & 1][x][y][now] = mod_add(f[i & 1][x][y][now], f[i - 1 & 1][x][y][z]);
                        }
                    }
                }
            }
        }
    }
    for (int i = 1; i <= m; i++){
        for (int j = i + 1; j <= m; j++){
            for (int k = j + 1; k <= m; k++){
                res = mod_add(res, f[n & 1][i][j][k]);
            }
        }
    }
    printf("%d", res);

return 0;
}
```

---

### 题解 13：AT ABC237 F

- 作者：__YSC__（UID 743183）
- 发布时间：2023-12-26 21:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pbwqqf2u

# 题目描述

求有多少个长度为 $N$，每个数都是 $[1,M]$ 中的整数，且最长上升子序列的长度为 $3$ 的序列，对 $998244353$ 取模。

# 思路

使用`DP`

- 状态：$dp_{i,a,b,c}$ 表示前 $i$ 位长度为 $1,2,3$ 的上升子序列的末尾数字最小值为 $a,b,c$ 的方案数。
- 转移：$dp_{i,a,b,c}\rightarrow dp_{i+1,a',b,c},dp_{i+1,a,b',c},dp_{i+1,a,b,c'}(a'\le a,a\le b'\le b,b\le c'\le c)$。
- 拓扑序：$i$ 从小到大，$a,b,c$ 从大到小。
- 初始状态：$dp_{0,\infty,\infty,\infty}=1$
- 目标状态：$dp_{N,a,b,c}(a\le b\le c)$

时空复杂度均为 $O(NM^3)$。

## 细节

无。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int MAXN = 1001, MAXM = 12, MOD = 998244353;

int n, m, dp[MAXN][MAXM][MAXM][MAXM], ans;

int main() {
  ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  dp[0][m + 1][m + 1][m + 1] = 1;
  for(int i = 0; i < n; ++i) {
    for(int a = 1; a <= m + 1; ++a) {
      for(int b = 1; b <= m + 1; ++b) {
        for(int c = 1; c <= m + 1; ++c) {
          for (int x = 1; x <= m; x++) {
            if(x <= a) {
              dp[i + 1][x][b][c] = (dp[i + 1][x][b][c] + dp[i][a][b][c]) % MOD;
            }else if(x <= b) {
              dp[i + 1][a][x][c] = (dp[i + 1][a][x][c] + dp[i][a][b][c]) % MOD;
            }else if (x <= c) {
              dp[i + 1][a][b][x] = (dp[i + 1][a][b][x] + dp[i][a][b][c]) % MOD;
            }
          }
        }
      }
    }
  }
  for(int a = 1; a <= m; ++a) {
    for(int b = a + 1; b <= m; ++b) {
      for(int c = b + 1; c <= m; ++c) {
        ans = (ans + dp[n][a][b][c]) % MOD;
      }
    }
  }
  cout << ans;
  return 0;
}
```

---

### 题解 14：[ABC237F] 题解

- 作者：Tang_poetry_syndrome（UID 961827）
- 发布时间：2023-11-08 11:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i2699y40

## [ABC237F] |LIS| = 3 
### 思路
一道简单 DP。  
设长度为 $3$ 的子序列 $x,y,z$ 满足单调上升，于是 $dp_{i,x,y,z}$ 为长度为 $i$，LIS 为 $x,y,z$ 的序列总数。  
每个阶段考虑新插入一个数 $q$，保证 LIS 长度为 $3$ 的同时，根据 $q$ 与 $x,y,z$ 的大小关系更新 $dp$ 的值，这里我们分类讨论：  
$dp_{i-1,j,k,l}\to\begin{cases}dp_{i,q,k,l}(q\le j)\\dp_{i,j,q,l}(j<q\le k)\\dp_{i,j,k,q}(k<q\le l)\end{cases}$  
答案即为 $\sum\limits_{i=1}^m\sum\limits_{j=i+1}^m\sum\limits_{k=j+1}^mdp_{n,i,j,k}$，时间复杂度为 $O(nm^4)$。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define f(i,j,k) for(register int i=j;i<=k;++i)
#define g(i,j,k) for(register int i=j;i>=k;--i)
#define pb push_back
#define pii pair<int,int>
#define pll pair<ll,ll>
#define mp make_pair
const int N=1e3+10,maxn=15,mod=998244353;
int n,m,dp[N][maxn][maxn][maxn],ans; 
void solve(int i,int j,int k,int l,int now)
{
	dp[i][now][k][l]+=(now<=j)?dp[i-1][j][k][l]:0;
	dp[i][j][now][l]+=(now>j&&now<=k)?dp[i-1][j][k][l]:0;
	dp[i][j][k][now]+=(now>k&&now<=l)?dp[i-1][j][k][l]:0; 
	dp[i][now][k][l]%=mod;
	dp[i][j][now][l]%=mod;
	dp[i][j][k][now]%=mod;
}
int main()
{
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>m;
	dp[0][m+1][m+1][m+1]=1;
	f(i,1,n)
	{
		f(j,1,m+1)
			f(k,1,m+1)
				f(l,1,m+1)
					f(now,1,m)
						solve(i,j,k,l,now);
	}
	f(i,1,m-2)f(j,i+1,m-1)f(k,j+1,m)ans=(ans+dp[n][i][j][k])%mod;
	cout<<ans;
	return 0;
}
```
[提交记录](https://atcoder.jp/contests/abc237/submissions/47369397)

---

### 题解 15：AT_abc237_f [ABC237F] |LIS| = 3 题解

- 作者：harmis_yz（UID 993404）
- 发布时间：2023-08-18 10:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/84x8igt0

## 分析

通过题目我们可以发现，题目里唯一难受的限制就是最长增长部分的长度。我们不妨试试将其放进状态函数里。根据 LIS 的性质，若一个长度为 $3$ 的子序列 $a_1,a_2,a_3$ 满足 LIS，则必有 $a_1 <a_2<a_3$。我们定义 $\mathit{f}_{i,x,y,z}$ 表示在前 $i$ 个数中，长度为 $1$ 的 LIS 的最小 $a_1$ 值为 $x$，长度为 $2$ 的 LIS 的最小 $a_2$ 值为 $y$，长度为 $3$ 的 LIS 的最小 $a_3$ 值为 $z$（这里的 $a_1,a_2,a_3$ 相互独立）。

考虑从 $i$ 扩散到 $i+1$，有转移方程：

$$\mathit{f}_{i+1,x,y,z}=\begin{cases}\mathit{f}_{i+1,x,y,z}+\mathit{f}_{i,x',y,z}&1 \le x \le x'\\\mathit{f}_{i+1,x,y,z}+\mathit{f}_{i,x,y',z}&1 \le y \le y'\\\mathit{f}_{i+1,x,y,z}+\mathit{f}_{i,x,y,z'}&1 \le z \le z'\end{cases}$$

这里的 $x,y,z$ 也是独立的，如果不理解，可以看看具体的代码。

我们根据性质 $x<y<z$，可以得到初始化：$\mathit{f}_{0,m+1,m+2,m+3}=1$。因为在 $i=0$ 的时候，是可取 $1$ 到 $m$ 的所有。

最后的答案，就是所有的满足 $x<y<z$ 的 $\mathit{f}_{n,x,y,z}$ 的和。

@watersun 太强啦~

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m;
const int N=1005,M=15;
const int p=998244353;
int f[N][M][M][M];
void solve(){
	cin>>n>>m;
	f[0][m+1][m+2][m+3]=1;
	for(int i=0;i<n;i++)
		for(int now_x=1;now_x<=m+3;now_x++)
			for(int now_y=now_x+1;now_y<=m+3;now_y++)
				for(int now_z=now_y+1;now_z<=m+3;now_z++)
					for(int now=1;now<=m;now++){
						if(1<=now&&now<=now_x) f[i+1][now][now_y][now_z]=(f[i+1][now][now_y][now_z]+f[i][now_x][now_y][now_z])%p;
						else if(now_x<now&&now<=now_y) f[i+1][now_x][now][now_z]=(f[i+1][now_x][now][now_z]+f[i][now_x][now_y][now_z])%p;
						else if(now_y<now&&now<=now_z) f[i+1][now_x][now_y][now]=(f[i+1][now_x][now_y][now]+f[i][now_x][now_y][now_z])%p;
	int ans=0;
	for(int x=1;x<=m;x++)
		for(int y=x+1;y<=m;y++)
			for(int z=y+1;z<=m;z++)
				ans=(ans+f[n][x][y][z])%p;
	cout<<ans;return ;
}
signed main(){
	solve();return 0;
}
```

---

### 题解 16：abc 237 f 题解

- 作者：Yan719（UID 658291）
- 发布时间：2023-03-23 14:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k0dwlnhe

# abc 237 f

## 题意

请你求出满足以下要求的序列数量，答案对 $998244353$ 取模：

- 序列长度为 $N$。

- 序列中的每个整数都是 $[1, M]$ 内的一个数。

- 序列的最长上升子序列的长度恰好为 $3$。

$1 \le N \le 1000$

$3 \le M \le 10$

## 思路

首先，我们考虑暴力：搜出所有有可能的序列，判断最长上升子序列的长度是否为 $3$，总时间复杂度为 $O(N ^ {M + 2})$，很显然，是会超时的。

所以，应该怎么优化呢？

其实可以发现，在这道题目中，组成这个长度为 $3$ 的最长上升子序列的那 $3$ 个数是很重要的。

所以，我们可以考虑从这三个数入手。

$dp_{i, a, b, c}$ 表示前 $i$ 个数中的最长上升子序列的 $3$ 个数分别为 $a, b, c$ 的方案数。

那么就有转移（扩散型）：

$$ dp_{i, a, b, c} \rightarrow \left \{
\begin{aligned}
dp_{i + 1, x, b, c} (x \le a) \\
dp_{i + 1, a, x, c} (a < x \le b) \\
dp_{i + 1, a, b, x} (b < x \le c)
\end{aligned}
\right.
$$

---

