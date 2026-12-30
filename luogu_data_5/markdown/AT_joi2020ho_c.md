# AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2020ho_c

## 题目描述

JOI 君生活的 IOI 国有一个著名的湖泊，今天一场集邮大会在湖边举行。

绕湖一圈总共有 $N$ 种邮票可以收集，编号分别为 $1...N$ ，收集点绕湖顺时针排列。湖的周长为 $L$，第 $i$ 张邮票 $(1\le i\le N)$ 的收集点在距离出发点顺时针走 $X_i$ 米的位置。

参赛者在比赛开始的时候要站在出发点的位置，当大会开始时，参赛者可以绕湖顺时针或者逆时针移动，参赛者能够得到第 $i$ 张邮票 $(1\le i\le N)$ 当且仅当他到达收集点的时间在比赛开始时的 $T_i$ 秒以内（含）。

JOI 君也是集邮大会的参与者。他的移动速度是每秒钟 $1$ 米，你可以认为只有移动才会消耗时间。

请你计算他最多能收集到多少种邮票。

## 输入格式

第一行两个正整数 $N,L$，表示邮票种类和湖泊周长。

接下来一行 $N$ 个数，分别为 $X_1,X_2,...,X_N$，表示各种类邮票的收集位置。

接下来一行 $N$ 个数，分别为 $T_1,T_2,...,T_N$，表示各种类邮票的最晚可收集时间。

## 输出格式

输出一行一个整数，表示最多能收集到多少种种类的邮票。

**样例 $1$ 解释**

JOI 君可以通过下述策略收集到 $4$ 种邮票：

1. 逆时针走 $2$ 米，此时只过了 $2$ 秒，可以收集到第 $6$ 种邮票。
2. 逆时针走 $2$ 米，此时只过了 $4$ 秒，可以收集到第 $5$ 种邮票。
3. 顺时针走 $7$ 米，此时只过了 $11$ 秒，可以收集到第 $1$ 种邮票。
4. 顺时针走 $1$ 米，此时已经过了 $12$ 秒，无法收集到第 $2$ 种邮票。
5. 顺时针走 $3$ 米，此时只过了 $15$ 秒，可以收集到第 $3$ 种邮票。

JOI 君没有办法收集到 $5$ 种或更多邮票，所以答案是 $4$ 。

## 样例

### 样例输入 #1

```text
6 25
3 4 7 17 21 23
11 7 17 10 8 10
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5 20
4 5 8 13 17
18 23 15 7 10
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
4 19
3 7 12 14
2 0 5 4
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
10 87
9 23 33 38 42 44 45 62 67 78
15 91 7 27 31 53 12 91 89 46
```

### 样例输出 #4

```text
5
```

## 提示

对于 $100\%$ 的数据，保证 $1\le N\le200,2\le L\le10^9,1\le X_i<L,X_i<X_{i+1},0\le T_i\le10^9$ 。

|子任务编号|分值|特殊限制|
|:-:|:-:|:-:|
|$1$|$5$|$N\le12,L\le200,T_i\le200$|
|$2$|$10$|$N\le15$|
|$3$|$10$|$L\le200,T_i\le200$|
|$4$|$75$|无|

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

- 作者：wendywan（UID 1357680）
- 发布时间：2025-10-30 11:37
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/rimt4273

# 题解：AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

[喵](https://www.luogu.com.cn/problem/AT_joi2020ho_c)。

[喵喵](https://atcoder.jp/contests/joi2020ho/tasks/joi2020ho_c)。

知识点：动规。

---

# $\textup{Description}$

给定环形以及 $N$ 种邮票各自收集点，每个点还有最晚到达时间限制，问最多收集量。

:::info[如果你是来寻求 hack 的]
```
input:
12 13
1 2 3 4 5 6 7 8 9 10 11 12
0 200 200 200 200 200 200 200 200 200 200 200

output:
11
```

注意边界。

:::

---

# $\textup{Solution}$

考虑区间 dp。

容易想到，集邮的时候只会改变至多一次方向，所以后面转移的时候时间计算不需要考虑其他方向。

又考虑到时间比较大，没法放到状态里面。

于是有**状态定义**：$dp_{l, r, m, 0/1}$ 表示区间 $[1, l] \cup [r, N]$ 已经处理完了，当前收集了 $m$ 个邮票，在区间的哪个端点的最小时间。

~~别管定义怪怪的但是我改着改着就成这样了。~~

考虑**转移**，分 $2 \times 2$ 种情况讨论。

+ 当前在左端点：

  + 向右走，取 $l + 1$ 号邮票，即 $a_l \to a_{l + 1}$。
 
    用时：$a_{l + 1} - a_l$。

  + 从左边绕圈去右边的 $r - 1$，即 $a_l \to 0 \to L \to a_{r-1}$。
 
    用时：$a_l + ( L - a_{r-1} )$。

+ 同理，当前如果在右端点：

  + 向左走，去 $r - 1$。
  + 往右绕圈也同上。

此处的用时为判断一下当前邮票时间超时就不要累加 $m$。

**答案**：即枚举一下找最大的 $m$ 满足时间不为 $inf$。

注意这题边界（包括观察我的代码 $l,r$）巨恶心，调了 $3$ 小时，难受。

---

:::success[$\textup{Code}$]

[喵喵喵](https://atcoder.jp/contests/joi2020ho/submissions/70548322)。

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN = 205;
const int inf = 0x3f3f3f3f3f3f3f3f;
int N, L;
int a[MAXN], t[MAXN];
int dp[MAXN][MAXN][MAXN][2];
signed main(){
    cin >> N >> L;
    for( int i = 1; i <= N; i ++ ) cin >> a[i];
    for( int i = 1; i <= N; i ++ ) cin >> t[i];

    a[0] = 0, a[N + 1] = L;
    memset( dp, 0x3f, sizeof dp );
    dp[0][N + 1][0][0] = 0;
    dp[0][N + 1][0][1] = 0;//初始化

    for( int l = 0; l <= N; l ++ ){
        for( int r = N + 1; r > l + 1; r -- ){//枚举区间
            for( int m = 0; m <= l + ( N + 1 - r ); m ++ ){//枚举买的个数
                int tim = dp[l][r][m][0] + ( a[l + 1] - a[l] );
                dp[l + 1][r][m + ( tim <= t[l + 1] )][0] = min( dp[l + 1][r][m + ( tim <= t[l + 1] )][0], tim );
                tim = dp[l][r][m][0] + a[l] + ( L - a[r - 1] );
                dp[l][r - 1][m + ( tim <= t[r - 1] )][1] = min( dp[l][r - 1][m + ( tim <= t[r - 1] )][1], tim );

                tim = dp[l][r][m][1] + ( a[r] - a[r - 1] );
                dp[l][r - 1][m + ( tim <= t[r - 1] )][1] = min( dp[l][r - 1][m + ( tim <= t[r - 1] )][1], tim );
                tim = dp[l][r][m][1] + a[l + 1] + ( L - a[r] );
                dp[l + 1][r][m + ( tim <= t[l + 1] )][0] = min( dp[l + 1][r][m + ( tim <= t[l + 1] )][0], tim );
            }//四种情况讨论
        }
    }
    int ans = 0;
    for( int m = 1; m <= N; m ++ ){
        for( int l = 0; l <= N; l ++ ){
            for( int r = N + 1; r >= 1; r -- ){
                if( l > r ) continue;
                if( dp[l][r][m][0] < inf || dp[l][r][m][1] < inf ){
                    ans = m;
                    break;
                }
            }
            if( ans == m ) break;
        }
        if( ans != m ) break;
    }
    cout << ans;
    return 0;
}
```

:::

---

# $\textup{Last}$

审核管理员辛苦了，如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出或着[私信我](https://www.luogu.com.cn/chat?uid=1357680)，我会一定解答并且修改本题解。

如果您觉得本文写的还不错，那可以留个赞吗?

QWQ。

谢谢你看到这里~

---

### 题解 2：题解：AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

- 作者：wqc2011（UID 739650）
- 发布时间：2025-10-30 11:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lenh2kfy

[传送门](https://www.luogu.com.cn/problem/AT_joi2020ho_c)
### 背景
~~调了 2 个小时的代码，结果发现思路萎了。~~
### 思路
这是一道 DP。
##### 状态定义
$dp_{i,j,k,0}$：表示从起点逆时针**最远走到**了第 $i$ 个点，顺时针**最远走到**了第 $j$ 个点，现在已经集了 $k$ 种邮票，当前在顺时针走到的第 $i$ 个点，还是在逆时针走到的第 $j$ 个点，所花费的最小时间。

有点难理解，所以我们举个例子，见下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/vlk6a7pz.png)

其中点 0 为起点，上图表示的即为 $dp_{2,3,k,0}$ 的状态，是从起点出发，最远顺时针走到了第 3 个点（即 3 号点），最远逆时针走到了第 2 个点（即 8 号点），0 表示现在在逆时针的第 2 个点（即 8 号点），如果是 1 则表示现在在顺时针的第 3 个点（即 3 号点）。

##### 转移
既然了解清楚了 dp 定义，显然可以得出暴力转移式，$dp_{i,j,k,0}$ 可以从 $dp_{i - 1,j,k,0/1}$ 和 $dp_{i,j - 1,k,0/1}$ 转移过来。

当然，如果走到这的时间还没有超时，这里转移过来的 $k$ 要加 $1$。

##### 答案和初始化
除了 $dp_{0,0,0,0} = dp_{0,0,0,1} = 0$，所有的 $dp$ 都设成 $inf$。

如果一个 $dp_{i,j,k,0/1}$ 不是极大值，则 $ans = \max(ans,k)$。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 205;
const int inf = 1e9;
const int hs = 131;// 或 1331
//unsigned long long 
//cout << fixed << setprecision(3)
//cout << setw(5) << 
//continue
int dp[maxn][maxn][maxn][2], a[maxn], t[maxn];
signed main(){
    //freopen("a.in", "r", stdin);
    //freopen("a.out", "w", stdout);
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int n, len, ans = 0;
    cin >> n >> len;
    for(int i = 1;i <= n;i++) cin >> a[i];
    // for(int i = 1;i <= n;i++) cout << i << ' ' << a[i] << endl;
    for(int i = 1;i <= n;i++) cin >> t[i];
    memset(dp, 0x3f, sizeof(dp));
    dp[0][0][0][0] = dp[0][0][0][1] = 0;
    a[n + 1] = len, a[0] = 0;
    for(int k = 1;k <= n;k++){
    	for(int i = 0;i <= k;i++){
    		int j = k - i;
    		for(int f = 0;f < k;f++){
    			if(i != 0){
    				int sum = dp[i - 1][j][f][0] + a[n - i + 2] - a[n - i + 1];
                    // sum 为从上一个状态走过来的时间
    				if(sum <= t[n - i + 1]) dp[i][j][f + 1][0] = min(dp[i][j][f + 1][0], sum);
    				else dp[i][j][f][0] = min(dp[i][j][f][0], sum);
                    // 如果 sum 没有超过当前点的集邮时间，集邮数量就加一，否则不加
    				sum = dp[i - 1][j][f][1] + len - a[n - i + 1] + a[j];
    				if(sum <= t[n - i + 1]) dp[i][j][f + 1][0] = min(dp[i][j][f + 1][0], sum);
    				else dp[i][j][f][0] = min(dp[i][j][f][0], sum);
    			}
    			if(j != 0){
    				int sum = dp[i][j - 1][f][0] + len - a[n - i + 1] + a[j];
    				if(sum <= t[j]) dp[i][j][f + 1][1] = min(dp[i][j][f + 1][1], sum);
    				else dp[i][j][f][1] = min(dp[i][j][f][1], sum);
    				sum = dp[i][j - 1][f][1] + a[j] - a[j - 1];
    				if(sum <= t[j]) dp[i][j][f + 1][1] = min(dp[i][j][f + 1][1], sum);
    				else dp[i][j][f][1] = min(dp[i][j][f][1], sum);
    			}
    		}
    		for(int f = 0;f <= k;f++){
    			// cout << i << ' ' << j << ' ' << f << ' ' << dp[i][j][f][0] << ' ' << dp[i][j][f][1] << endl;
    			if(dp[i][j][f][0] < inf || dp[i][j][f][1] < inf) ans = max(ans, f);//求答案
    		}
    	}
    }
    cout << ans;
    return 0;
}

```
感谢阅读！

---

### 题解 3：题解：AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

- 作者：SMHBD_（UID 1878774）
- 发布时间：2025-10-30 10:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qcqrz6p0

## 前言
一道 DP 大运，可能我的转移有些复杂，大家了解一下状态，转移最好还是自己写吧（或许有更简单的转移）。~~被大运撞飞~~。
## 思考
假设主人公已经经过了一段区间的点，那他肯定最终会停留在这个区间的两端（如果不是在两端那说明他到了两端之后又往回走了，这不优）。
## 状态定义
一个四位状态，$d_{i,j,k,0/1}$ 表示主人公已经经过了 $1\sim i,j\sim n$ 号点，集到了 $k$ 张邮票，此时停留在 $i$ 还是 $j$ 的最少耗时。
## 转移
由 $i-1,j$ 和 $i,j+1$ 转移而来，判断一下新到的点能不能集到邮票，之后就是大力转移。还是看代码吧。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=205;
long long n,m,a[maxn],b[maxn],d[maxn][maxn][maxn][2],ans;
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=n;i++)cin>>b[i];
    memset(d,0x3f,sizeof(d));
    d[1][n+1][0][0]=a[1];
    d[1][n+1][0][1]=a[1]*2;
    if(a[1]<=b[1])
    {
        d[1][n+1][1][0]=a[1];
        d[1][n+1][1][1]=a[1]*2;
    }
    d[0][n][0][1]=m-a[n];
    d[0][n][0][0]=(m-a[n])*2;
    if(m-a[n]<=b[n])
    {
        d[0][n][1][1]=m-a[n];
        d[0][n][1][0]=(m-a[n])*2;
    }
    a[n+1]=m;
    for(long long i=0;i<=n;i++)
    for(long long j=n+1;j>i;j--)
    for(long long k=0;k<=n;k++)
    {
        long long s=a[i]+m-a[j];
        if(i>0)d[i][j][k][0]=min(d[i][j][k][0],min(d[i-1][j][k][0]+a[i]-a[i-1],d[i-1][j][k][1]+s));
        if(j<=n)d[i][j][k][0]=min(d[i][j][k][0],min(d[i][j+1][k][0]+s,d[i][j+1][k][1]+a[j+1]-a[j])+s);
        if(i>0&&d[i-1][j][k-1][0]+a[i]-a[i-1]<=b[i])d[i][j][k][0]=min(d[i][j][k][0],d[i-1][j][k-1][0]+a[i]-a[i-1]);
        if(i>0&&d[i-1][j][k-1][1]+s<=b[i])d[i][j][k][0]=min(d[i][j][k][0],d[i-1][j][k-1][1]+s);
        if(j<=n&&d[i][j+1][k-1][0]+s<=b[j])d[i][j][k][0]=min(d[i][j][k][0],d[i][j+1][k-1][0]+s*2);
        if(j<=n&&d[i][j+1][k-1][1]+a[j+1]-a[j]<=b[j])d[i][j][k][0]=min(d[i][j][k][0],d[i][j+1][k-1][1]+a[j+1]-a[j]+s);
        if(i>0)d[i][j][k][1]=min(d[i][j][k][1],min(d[i-1][j][k][0]+a[i]-a[i-1],d[i-1][j][k][1]+s)+s);
        if(j<=n)d[i][j][k][1]=min(d[i][j][k][1],min(d[i][j+1][k][0]+s,d[i][j+1][k][1]+a[j+1]-a[j]));
        if(i>0&&d[i-1][j][k-1][0]+a[i]-a[i-1]<=b[i])d[i][j][k][1]=min(d[i][j][k][1],d[i-1][j][k-1][0]+a[i]-a[i-1]+s);
        if(i>0&&d[i-1][j][k-1][1]+s<=b[i])d[i][j][k][1]=min(d[i][j][k][1],d[i-1][j][k-1][1]+s*2);
        if(j<=n&&d[i][j+1][k-1][0]+s<=b[j])d[i][j][k][1]=min(d[i][j][k][1],d[i][j+1][k-1][0]+s);
        if(j<=n&&d[i][j+1][k-1][1]+a[j+1]-a[j]<=b[j])d[i][j][k][1]=min(d[i][j][k][1],d[i][j+1][k-1][1]+a[j+1]-a[j]);
        if(d[i][j][k][0]<d[0][0][0][0]||d[i][j][k][1]<d[0][0][0][0])ans=max(ans,k);
    }
    cout<<ans;
}
/*
!(^w^)?
*/
```
好运。

---

### 题解 4：题解：AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

- 作者：__2009（UID 767748）
- 发布时间：2024-04-07 17:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/veck0jib

### Topic
第一行三个正整数，$n,L$ 。  
接下来一行 $n$ 个数，分别为 $X_1,X_2 , _\cdots ,X_n$ 表示各种类邮票的收集位置。

接下来一行 $n$ 个数，分别为 $T_1,T_2 , _\cdots ,T_n$ 表示各种类邮票的最晚可收集时间。  
他每秒能走一米，问最多能收集到多少种种类的邮票。  

### Solution
首先看到数据范围 $n\leq200$ 说明可以跑 $O(n^3)$ 。根据这个思维导向,以及题目中路线的成环,我们可以考虑拆环成链的区间dp思维。  
考虑状态 $f[i][j][k][0/1]$ 表示左边跑到第 $i$ 个集票点，右边跑到第 $j$ 个集票点，已经集到了 $k$ 个，现在往左/右。

这里有一个转化很关键,可以发现k是我们最后需要求的,但却放在了状态里,原因是时间比较大,如果把时间作为维度需要离散化,且转移麻烦,而数量k范围 小,变化也容易计算。  

那么转移也不难想:  
对于最后在左端点停留的情况,记 $tmp=f[l][r][k][0]$ ,位置数组为 $a[ ]$。  

原本停在左端点,这次继续往左边走,显然走到新的物品需要花费 $tmp+a[n-l+1]-a[n-l]$ ,  
原本停在左端点,这次往右边走,显然走到新的物品需要花费 $tmp+L-a[n-l+1]+a[r+l]$ 。 

对于最后在右端点停留的情况,记 $tmp=f[l][r][k][1]$ ,位置数组为 $a[ ]$。 

原本停在右端点,这次继续往右边走,显然走到新的物品需要花费 $tmp+a[r+1]-a[r]$ ,  
原本停在右端点,这次往左边走,显然走到新的物品需要花费 $tmp+L-a[n-l]+a[r]$ 。

然后就可以推出答案了，为 $f[i][j][k][0/1]$ 中 $f[i][j][k][0/1]$ 不为 $INF$ 的中的 $k$ 的最大值

状态转移有点长，就不打了，看我代码吧。
### Code
```cpp
#include<iostream>
#include<string.h>
using namespace std;
const int maxn=400;
long long f[maxn][maxn][maxn][2];
int x[maxn],t[maxn];
int n,l;
int ans;
int mt;
int main(){
	cin>>n>>l;
	for(int i=1;i<=n;i++)cin>>x[i];x[n+1]=l;
	for(int i=1;i<=n;i++)cin>>t[i],mt=max(mt,t[i]);
	memset(f,0x3f,sizeof f);
	f[0][0][0][0]=f[0][0][0][1]=0;
	for(int ll=0;ll<n;ll++){
		for(int i=0,j=ll;i<=ll;i++,j--){
			for(int k=0;k<=i+j;k++){
//其实：https://atcoder.jp/contests/joi2020ho/submissions/52140276
				f[i+1][j][k+(f[i][j][k][0]+(x[i+1]-x[i])<=t[i+1])][0]=min(f[i+1][j][k+(f[i][j][k][0]+(x[i+1]-x[i])<=t[i+1])][0],f[i][j][k][0]+(x[i+1]-x[i]));
				f[i][j+1][k+(f[i][j][k][0]+(l+x[i]-x[n-j])<=t[n-j])][1]=min(f[i][j+1][k+(f[i][j][k][0]+(l+x[i]-x[n-j])<=t[n-j])][1],f[i][j][k][0]+(l+x[i]-x[n-j]));
				f[i+1][j][k+(f[i][j][k][1]+(l+x[i+1]-x[n-j+1])<=t[i+1])][0]=min(f[i+1][j][k+(f[i][j][k][1]+(l+x[i+1]-x[n-j+1])<=t[i+1])][0],f[i][j][k][1]+(l+x[i+1]-x[n-j+1]));
				f[i][j+1][k+(f[i][j][k][1]+(x[n-j+1]-x[n-j])<=t[n-j])][1]=min(f[i][j+1][k+(f[i][j][k][1]+(x[n-j+1]-x[n-j])<=t[n-j])][1],f[i][j][k][1]+(x[n-j+1]-x[n-j]));
			}
		}
	}
	for(int i=0;i<=n;i++){
		for(int j=0;j<=n;j++){
			for(int k=0;k<=n;k++){
				if(min(f[i][j][k][0],f[i][j][k][1])<=mt){
					ans=max(ans,k);
				}
			}
		}
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 5：题解：AT_joi2020ho_c スタンプラリー 3 (Collecting Stamps 3)

- 作者：NegetiveEdgeWeight（UID 1210193）
- 发布时间：2026-05-22 20:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bjhlzezc

设计 dp 状态 $f_{len,i,k,p}$ 表示现在访问了 $len$ 个收集点（注意是访问了不是收集了），顺时针访问了 $i$ 个（即逆时针访问了 $i-k$ 个），收集了 $k$ 个邮票，现在在原点的顺时针方向（$p=1$）还是逆时针方向（$p=0$）的最小耗时。

为了方便破环成链。然后枚举收集顺时针还是逆时针的第一个没有访问的点，按照当前的时间和收集点的需求时间来更新 dp 状态。

:::success[Code]
代码中用了滚动数组。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define For(a,b,c) for(int a=(int)b;a<=(int)(c);a++)
#define msinf(a) memset(a,0x3f,sizeof (a))
#define inf 0x3f3f3f3f
constexpr int N=205;
// dp[len%2][顺时针访问数][已收集邮票数][当前停留在顺时针(0)还是逆时针(1)端点]
int n,l,x[N],tim[N],dp[2][N][N][2];
// 将环形坐标展开为一维绝对坐标：逆时针移动相当于向负半轴走（减去周长 l）
#define getpos(i,j,p) ((p)==0?x[(i)]:x[n-(j)+1]-l)
int main(){
	cin>>n>>l;
	For(i,1,n) cin>>x[i];
	For(i,1,n) cin>>tim[i];
	x[0]=0,x[n+1]=l;
	msinf(dp);
	dp[0][0][0][0]=0;
	For(len,0,n-1){ // 滚动数组的第一维：枚举当前已经访问的总点数
		int cur=len&1,nxt=cur^1;
		msinf(dp[nxt]); // 清空滚动数组的下一层
		For(i,0,len){ // i 为顺时针访问的点数
			int j=len-i; // j 为逆时针访问的点数
			For(k,0,len){ // k 为目前已经在规定时间内收集到的邮票数
				For(p,0,1){ // p 标记当前最后一步是停在顺时针(0)还是逆时针(1)端点
					int t=dp[cur][i][k][p];
					if(t>=inf) continue; // 不合法状态直接跳过
					// 策略1：下一步移动到顺时针方向的下一个未访问点 (i+1)
					int d=abs(getpos(i+1,j,0)-getpos(i,j,p)),nt=t+d,nk=k+(nt<=tim[i+1]?1:0);
					dp[nxt][i+1][nk][0]=min(dp[nxt][i+1][nk][0],nt); // 更新顺时针端点新状态的最小耗时
					// 策略2：下一步移动到逆时针方向的下一个未访问点 (n-j)
					d=abs(getpos(i,j+1,1)-getpos(i,j,p));
					nt=t+d;
					nk=k+(nt<=tim[n-j]?1:0);
					dp[nxt][i][nk][1]=min(dp[nxt][i][nk][1],nt); // 更新逆时针端点新状态的最小耗时
				}
			}
		}
	}
	int ans=0;
	// 在走完全程的所有合法状态中，寻找收集数 k 的最大值
	For(i,0,n) For(k,0,n) For(p,0,1) if(dp[n&1][i][k][p]<inf) ans=max(ans,k);
	cout<<ans;
	return 0;
}
```
:::
:::info[AI 使用说明]
Gemini 3.1 Pro 为代码添加注释。保证经过人工审查。
:::

---

### 题解 6：AT_joi2020ho_c 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2024-11-22 19:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o6f26vmq

断环成链，$f_{l,r,i,0/1}$ 表示选择了 $[l,r]$，选了 $i$ 个点的最小时间。转移是枚举往左转移或者往右转移（扩展 $1$ 个，视情况看能否增加选择点数），转移部分是简单的。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 405, inf = 0x3f3f3f3f;
int n, m, a[N], f[2][N][205][2], t[N], ans, val, L;
inline void chkmin(int &x, int y){
    if(x > y) x = y;
}
inline void chkmax(int &x, int y){
    if(x < y) x = y;
}
int main(){
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    memset(f, 0x3f, sizeof(f));
    scanf("%d%d", &n, &L);
    for(int i = n + 1; i <= n * 2; i++){
        scanf("%d", &a[i]);
    }
    for(int i = n + 1; i <= n * 2; i++){
        scanf("%d", &t[i]);
    }
    for(int i = n - 1; ~i; i--){
        a[i] = a[n + i + 1] - L;
        t[i] = t[n + i + 1];
    }
    // for(int i = 0; i <= 2 * n; i++){
    //     printf("%d %d\n", a[i], t[i]);
    // }
    m = 2 * n;
    f[0][n][0][0] = f[0][n][0][1] = 0;
    for(int i = 0; i < n; i++){
        for(int l = 0, r = l + i; l <= n; l++, r++){
            for(int j = 0, pos, nj; j <= n; j++){
                for(int p : {0, 1}){
                    if((val = f[0][l][j][p]) == inf) continue ;
                    pos = !p ? a[l] : a[r];
                    nj = j + (t[l - 1] >= val + pos - a[l - 1]);
                    chkmin(f[1][l - 1][nj][0], val + pos - a[l - 1]);
                    nj = j + (t[r + 1] >= val + a[r + 1] - pos);
                    chkmin(f[1][l][nj][1], val + a[r + 1] - pos);
                }
            }
        }
        for(int l = 0, r = i + 1; l <= n; l++, r++){
            for(int j = 0; j <= n; j++){
                for(int p : {0, 1}){
                    f[0][l][j][p] = f[1][l][j][p];
                    if(f[1][l][j][p] ^ inf){
                        chkmax(ans, j);
                        // printf("f[%d][%d][%d][%d] = %d\n", l, r, j, p, f[1][l][j][p]);
                    }
                    f[1][l][j][p] = inf;
                }
            }
        }
    }
    printf("%d\n", ans);
    return 0;
}
```

---

